"""
Comparaison statistique entre les deux branches du pipeline.

    Branche A : texte Seshat  -> Qwen -> mots clés -> plongement -> clusters
    Branche B : texte Gemini  -> Qwen -> mots clés -> plongement -> clusters

Entrée : deux fichiers produits par sauvegardeEssais.sauvegarder_analyses
         ({"metadata": ..., "analyses": [ {essay_id, thematique, editorial, ...}, ... ]})

Questions auxquelles le module répond :

1. Appariement  : pour un même essay_id, l'analyse de B ressemble-t-elle plus
                  à l'analyse de A qu'une analyse de A prise au hasard ?
                  (similarité cosinus par dimension + test de permutation)
2. Distribution : les deux nuages de vecteurs proviennent-ils de la même
                  distribution ? (distance d'énergie + test de permutation)
3. Clusters     : les regroupements obtenus de chaque côté concordent-ils ?
                  (ARI, NMI, khi-carré source x cluster, silhouette, dispersion)
4. Lexique      : les mots clés produits se recoupent-ils ? (Jaccard,
                  nombre de caractéristiques, ratio explicite / implicite)

Toutes les p-valeurs d'une même famille de tests (13 dimensions) sont
corrigées par Benjamini-Hochberg.
"""

import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.metrics import (
    adjusted_rand_score,
    normalized_mutual_info_score,
    silhouette_score,
)

from vectorisation import (
    DIMENSIONS_THEMATIQUES,
    DIMENSIONS_EDITORIALES,
    extraire_caracteristiques,
)

DIMENSIONS = DIMENSIONS_THEMATIQUES + DIMENSIONS_EDITORIALES
ESPACE_DE = {d: "thematique" for d in DIMENSIONS_THEMATIQUES}
ESPACE_DE.update({d: "editorial" for d in DIMENSIONS_EDITORIALES})

GRAINE = 42


# ---------------------------------------------------------------------------
# Chargement et vectorisation
# ---------------------------------------------------------------------------

def charger_analyses(chemin):
    """Charge un fichier d'analyses (format sauvegarder_analyses ou liste brute)."""
    with open(chemin, "r", encoding="utf-8") as fichier:
        donnees = json.load(fichier)
    analyses = donnees["analyses"] if isinstance(donnees, dict) else donnees
    if isinstance(analyses, dict):  # une seule analyse sauvegardée
        analyses = [analyses]
    return analyses


def caracteristiques_dimension(analyse, dimension):
    donnees = analyse.get(ESPACE_DE[dimension], {}).get(dimension, [])
    return extraire_caracteristiques(donnees)


def vectoriser_par_dimension(modele, analyses):
    """
    Retourne un tableau (n_articles, 13, d) : un vecteur moyen par dimension.
    Les dimensions vides donnent un vecteur nul (comme dans vectorisation.py).
    Toutes les caractéristiques sont encodées en un seul appel pour la vitesse.
    """
    textes, index = [], []  # index[k] = (article, dimension)
    for i, analyse in enumerate(analyses):
        for j, dimension in enumerate(DIMENSIONS):
            for texte in caracteristiques_dimension(analyse, dimension):
                textes.append(texte)
                index.append((i, j))

    d = modele.get_sentence_embedding_dimension()
    vecteurs = np.zeros((len(analyses), len(DIMENSIONS), d), dtype=np.float32)
    if not textes:
        return vecteurs

    embeddings = modele.encode(textes, normalize_embeddings=True, batch_size=64)
    compte = np.zeros((len(analyses), len(DIMENSIONS)), dtype=np.float32)
    for (i, j), e in zip(index, embeddings):
        vecteurs[i, j] += e
        compte[i, j] += 1
    non_vide = compte > 0
    vecteurs[non_vide] /= compte[non_vide][:, None]
    return vecteurs


def apparier(analyses_a, analyses_b, cle="essay_id"):
    """Garde les articles présents des deux côtés, dans le même ordre."""
    b_par_id = {a.get(cle): a for a in analyses_b}
    paires = [(a, b_par_id[a.get(cle)]) for a in analyses_a
              if a.get(cle) in b_par_id]
    ids = [a.get(cle) for a, _ in paires]
    return [p[0] for p in paires], [p[1] for p in paires], ids


# ---------------------------------------------------------------------------
# Outils statistiques
# ---------------------------------------------------------------------------

def normaliser(x):
    norme = np.linalg.norm(x, axis=-1, keepdims=True)
    return np.divide(x, norme, out=np.zeros_like(x), where=norme > 0)


def correction_bh(p_valeurs):
    """Correction de Benjamini-Hochberg (taux de fausses découvertes)."""
    p = np.asarray(p_valeurs, dtype=float)
    q = np.full_like(p, np.nan)
    ok = ~np.isnan(p)
    if ok.sum() == 0:
        return q
    q[ok] = stats.false_discovery_control(p[ok], method="bh")
    return q


def intervalle_bootstrap(valeurs, n=2000, alpha=0.05, rng=None):
    rng = rng or np.random.default_rng(GRAINE)
    valeurs = np.asarray(valeurs)
    if len(valeurs) < 2:
        return np.nan, np.nan
    moyennes = rng.choice(valeurs, (n, len(valeurs))).mean(axis=1)
    return tuple(np.quantile(moyennes, [alpha / 2, 1 - alpha / 2]))


def test_energie(x, y, n_permutations=999, rng=None):
    """
    Distance d'énergie (Székely) + test de permutation.
    H0 : x et y suivent la même distribution.
    """
    rng = rng or np.random.default_rng(GRAINE)
    z = np.vstack([x, y])
    n = len(x)
    # Matrice des distances calculée une seule fois
    dist = np.linalg.norm(z[:, None, :] - z[None, :, :], axis=-1)

    def stat(idx):
        a, b = idx[:n], idx[n:]
        return (2 * dist[np.ix_(a, b)].mean()
                - dist[np.ix_(a, a)].mean()
                - dist[np.ix_(b, b)].mean())

    idx = np.arange(len(z))
    observe = stat(idx)
    nuls = np.array([stat(rng.permutation(idx)) for _ in range(n_permutations)])
    p = (1 + np.sum(nuls >= observe)) / (1 + n_permutations)
    return observe, p


def d_cohen_apparie(diff):
    diff = np.asarray(diff)
    ecart = diff.std(ddof=1)
    return diff.mean() / ecart if ecart > 0 else np.nan


# ---------------------------------------------------------------------------
# 1. Similarité appariée (même article, deux sources)
# ---------------------------------------------------------------------------

def similarite_appariee(va, vb, n_permutations=999, rng=None):
    """
    va, vb : (n, 13, d) appariés ligne à ligne.

    Pour chaque dimension :
      - sim_appariee : cosinus moyen entre A[i] et B[i]
      - sim_hasard   : cosinus moyen entre A[i] et B[j], j != i
      - p_permutation: proportion de permutations de B donnant une similarité
                       moyenne >= observée (H0 : l'appariement n'apporte rien)
    """
    rng = rng or np.random.default_rng(GRAINE)
    a, b = normaliser(va), normaliser(vb)
    lignes = []

    for j, dimension in enumerate(DIMENSIONS):
        valide = (np.linalg.norm(va[:, j], axis=1) > 0) & \
                 (np.linalg.norm(vb[:, j], axis=1) > 0)
        n = int(valide.sum())
        ligne = {"dimension": dimension, "espace": ESPACE_DE[dimension],
                 "n_paires": n}
        if n < 3:
            lignes.append(ligne | {"p_permutation": np.nan})
            continue

        aj, bj = a[valide, j], b[valide, j]
        matrice = aj @ bj.T                       # (n, n) cosinus
        diag = np.diag(matrice)
        hors_diag = (matrice.sum(axis=1) - diag) / (n - 1)

        nuls = np.array([
            np.mean(np.sum(aj * bj[rng.permutation(n)], axis=1))
            for _ in range(n_permutations)
        ])
        p = (1 + np.sum(nuls >= diag.mean())) / (1 + n_permutations)

        # Rang de la vraie paire parmi tous les candidats (1 = meilleur)
        rangs = (matrice > diag[:, None]).sum(axis=1) + 1
        bas, haut = intervalle_bootstrap(diag, rng=rng)

        lignes.append(ligne | {
            "sim_appariee": diag.mean(),
            "ic95_bas": bas,
            "ic95_haut": haut,
            "sim_hasard": hors_diag.mean(),
            "ecart": diag.mean() - hors_diag.mean(),
            "d_cohen": d_cohen_apparie(diag - hors_diag),
            "top1_retrouve": float(np.mean(rangs == 1)),
            "rang_moyen": float(rangs.mean()),
            "p_permutation": p,
        })

    df = pd.DataFrame(lignes)
    df["q_bh"] = correction_bh(df["p_permutation"])
    return df


# ---------------------------------------------------------------------------
# Score de différence (0 = même contenu, 100 = aucun lien)
# ---------------------------------------------------------------------------

ECHELLE_SCORE = [
    (25, "même contenu"),
    (50, "contenu largement conservé"),
    (75, "contenu partiellement conservé"),
    (101, "contenu différent"),
]


def verdict_score(score):
    if pd.isna(score):
        return "indéterminé"
    return next(texte for seuil, texte in ECHELLE_SCORE if score < seuil)


def score_difference(va, vb, n_bootstrap=2000, rng=None):
    """
    Score de différence entre les branches A et B, de 0 à 100.

    Idée : pour un article i, on regarde si son analyse B ressemble plus à
    SON analyse A qu'aux analyses A des autres articles.

      AUC_i = proportion des autres articles j pour lesquels
              sim(A_i, B_i) > sim(A_j, B_i)      (égalité = 1/2)

      AUC = 1   : B_i est toujours plus proche de son propre article
      AUC = 0.5 : B_i n'est pas plus proche de son article que d'un autre

    Par dimension :
      ecart = 1 - (2 * AUC_moyenne - 1), borné entre 0 et 1
      Une paire où la dimension est remplie d'un seul côté compte comme
      totalement différente (1). Une paire vide des deux côtés est ignorée.

    Score global = moyenne des dimensions x 100 (même chose pour les sous-scores
    thématique et éditorial). L'intervalle de confiance vient d'un bootstrap
    sur les articles.

    Avantage : le score ne dépend pas de l'échelle des similarités (MiniLM
    donne souvent 0.4 à des phrases sans rapport) ; seul compte le fait que
    le bon article soit retrouvé.
    """
    rng = rng or np.random.default_rng(GRAINE)
    a, b = normaliser(va), normaliser(vb)
    n = len(va)

    # auc[i, j] = AUC de l'article i pour la dimension j ; NaN si non calculable
    # un_seul[i, j] = dimension remplie d'un seul côté pour l'article i
    auc = np.full((n, len(DIMENSIONS)), np.nan)
    un_seul = np.zeros((n, len(DIMENSIONS)), dtype=bool)

    for j in range(len(DIMENSIONS)):
        pa = np.linalg.norm(va[:, j], axis=1) > 0
        pb = np.linalg.norm(vb[:, j], axis=1) > 0
        un_seul[:, j] = pa ^ pb
        valide = np.where(pa & pb)[0]
        if len(valide) < 3:
            continue
        # matrice[i, k] = sim(A_k, B_i) : chaque ligne = un article B
        matrice = b[valide, j] @ a[valide, j].T
        diag = np.diag(matrice)[:, None]
        autres = ~np.eye(len(valide), dtype=bool)
        plus_bas = ((matrice < diag) & autres).sum(axis=1)
        egal = ((matrice == diag) & autres).sum(axis=1)
        auc[valide, j] = (plus_bas + 0.5 * egal) / (len(valide) - 1)

    def calculer(indices):
        scores_dim = []
        for j in range(len(DIMENSIONS)):
            aucs = auc[indices, j]
            n_valide = int(np.sum(~np.isnan(aucs)))
            n_un_seul = int(un_seul[indices, j].sum())
            if n_valide + n_un_seul == 0:
                scores_dim.append(np.nan)
                continue
            ecart = (np.clip(1 - (2 * np.nanmean(aucs) - 1), 0, 1)
                     if n_valide else 1.0)
            scores_dim.append(100 * (n_valide * ecart + n_un_seul)
                              / (n_valide + n_un_seul))
        return np.array(scores_dim)

    scores_dim = calculer(np.arange(n))
    thema = np.array([ESPACE_DE[d] == "thematique" for d in DIMENSIONS])

    def resumer(s):
        return (np.nanmean(s), np.nanmean(s[thema]), np.nanmean(s[~thema]))

    observe = resumer(scores_dim)
    boot = np.array([resumer(calculer(rng.integers(0, n, n)))
                     for _ in range(n_bootstrap)])
    bas, haut = np.nanquantile(boot, [0.025, 0.975], axis=0)

    resume = {}
    for k, nom in enumerate(["global", "thematique", "editorial"]):
        resume[nom] = {"score": observe[k], "ic95_bas": bas[k],
                       "ic95_haut": haut[k], "verdict": verdict_score(observe[k])}

    par_dimension = pd.DataFrame({
        "dimension": DIMENSIONS,
        "espace": [ESPACE_DE[d] for d in DIMENSIONS],
        "auc_moyenne": np.nanmean(auc, axis=0) if n else np.nan,
        "score_difference": scores_dim,
    })
    return resume, par_dimension


# ---------------------------------------------------------------------------
# 2. Comparaison des distributions
# ---------------------------------------------------------------------------

def comparer_distributions(va, vb, n_permutations=499, rng=None):
    """Distance d'énergie par dimension et sur le vecteur global concaténé."""
    rng = rng or np.random.default_rng(GRAINE)
    lignes = []
    for j, dimension in enumerate(DIMENSIONS):
        xa = va[np.linalg.norm(va[:, j], axis=1) > 0, j]
        xb = vb[np.linalg.norm(vb[:, j], axis=1) > 0, j]
        if len(xa) < 3 or len(xb) < 3:
            lignes.append({"dimension": dimension, "p_permutation": np.nan})
            continue
        e, p = test_energie(normaliser(xa), normaliser(xb), n_permutations, rng)
        lignes.append({"dimension": dimension, "espace": ESPACE_DE[dimension],
                       "n_a": len(xa), "n_b": len(xb),
                       "distance_energie": e, "p_permutation": p})

    ga = va.reshape(len(va), -1)
    gb = vb.reshape(len(vb), -1)
    e, p = test_energie(ga, gb, n_permutations, rng)
    lignes.append({"dimension": "GLOBAL (13 concaténées)", "espace": "tous",
                   "n_a": len(ga), "n_b": len(gb),
                   "distance_energie": e, "p_permutation": p})

    df = pd.DataFrame(lignes)
    df["q_bh"] = correction_bh(df["p_permutation"])
    return df


# ---------------------------------------------------------------------------
# 3. Comparaison des clusters
# ---------------------------------------------------------------------------

def choisir_k(x, k_min=2, k_max=10):
    """Choisit k par le score de silhouette."""
    k_max = min(k_max, len(x) - 1)
    meilleur = (k_min, -1.0)
    for k in range(k_min, k_max + 1):
        etiquettes = KMeans(k, n_init=10, random_state=GRAINE).fit_predict(x)
        if len(set(etiquettes)) < 2:
            continue
        s = silhouette_score(x, etiquettes, metric="cosine")
        if s > meilleur[1]:
            meilleur = (k, s)
    return meilleur[0]


def comparer_clusters(ga, gb, k=None, appariees=True):
    """
    ga, gb : vecteurs globaux (n, 4992).

    - Clustering séparé de A et de B avec le même k ; si les articles sont
      appariés, ARI et NMI mesurent l'accord entre les deux partitions.
    - Clustering commun (A ∪ B) : test du khi-carré source x cluster.
      H0 : les deux sources se répartissent de la même façon dans les clusters.
    - Silhouette et dispersion intra-cluster de chaque côté.
    """
    ga, gb = normaliser(ga), normaliser(gb)
    if k is None:
        k = choisir_k(np.vstack([ga, gb]))

    km_a = KMeans(k, n_init=10, random_state=GRAINE).fit(ga)
    km_b = KMeans(k, n_init=10, random_state=GRAINE).fit(gb)

    resultats = {"k": k}
    for nom, x, km in [("A_seshat", ga, km_a), ("B_gemini", gb, km_b)]:
        dist = np.linalg.norm(x - km.cluster_centers_[km.labels_], axis=1)
        resultats[f"silhouette_{nom}"] = (
            silhouette_score(x, km.labels_, metric="cosine")
            if len(set(km.labels_)) > 1 else np.nan)
        resultats[f"dispersion_{nom}"] = dist.mean()
        resultats[f"_dist_{nom}"] = dist

    # Dispersion : B est-il plus homogène (réponses génériques) que A ?
    u, p = stats.mannwhitneyu(resultats["_dist_A_seshat"],
                              resultats["_dist_B_gemini"])
    resultats["mannwhitney_dispersion_p"] = p
    del resultats["_dist_A_seshat"], resultats["_dist_B_gemini"]

    if appariees and len(ga) == len(gb):
        resultats["ARI"] = adjusted_rand_score(km_a.labels_, km_b.labels_)
        resultats["NMI"] = normalized_mutual_info_score(km_a.labels_, km_b.labels_)

    # Clustering commun
    tout = np.vstack([ga, gb])
    source = np.array(["A_seshat"] * len(ga) + ["B_gemini"] * len(gb))
    etiquettes = KMeans(k, n_init=10, random_state=GRAINE).fit_predict(tout)
    table = pd.crosstab(pd.Series(etiquettes, name="cluster"),
                        pd.Series(source, name="source"))
    chi2, p, ddl, _ = stats.chi2_contingency(table)
    n = table.values.sum()
    resultats["chi2"] = chi2
    resultats["chi2_p"] = p
    resultats["cramer_v"] = np.sqrt(chi2 / (n * (min(table.shape) - 1)))

    return resultats, table, etiquettes, source


# ---------------------------------------------------------------------------
# 4. Comparaison lexicale des mots clés
# ---------------------------------------------------------------------------

def _normaliser_mot(texte):
    return " ".join(texte.lower().strip(" .,;:!?\"'«»").split())


def comparer_lexique(analyses_a, analyses_b):
    """
    Pour chaque dimension (articles appariés) :
      - Jaccard moyen entre les ensembles de mots clés exacts (normalisés)
      - nombre moyen de caractéristiques de chaque côté + Wilcoxon apparié
    """
    lignes = []
    for dimension in DIMENSIONS:
        jaccards, na, nb = [], [], []
        for a, b in zip(analyses_a, analyses_b):
            ea = {_normaliser_mot(t) for t in caracteristiques_dimension(a, dimension)}
            eb = {_normaliser_mot(t) for t in caracteristiques_dimension(b, dimension)}
            na.append(len(ea))
            nb.append(len(eb))
            if ea or eb:
                jaccards.append(len(ea & eb) / len(ea | eb))
        na, nb = np.array(na), np.array(nb)
        try:
            p = stats.wilcoxon(na, nb).pvalue if np.any(na != nb) else 1.0
        except ValueError:
            p = np.nan
        lignes.append({
            "dimension": dimension,
            "espace": ESPACE_DE[dimension],
            "jaccard_moyen": np.mean(jaccards) if jaccards else np.nan,
            "nb_moyen_A": na.mean(),
            "nb_moyen_B": nb.mean(),
            "vide_A_%": 100 * np.mean(na == 0),
            "vide_B_%": 100 * np.mean(nb == 0),
            "wilcoxon_p": p,
        })
    df = pd.DataFrame(lignes)
    df["q_bh"] = correction_bh(df["wilcoxon_p"])
    return df


def comparer_nature(analyses_a, analyses_b):
    """Khi-carré sur la proportion explicite / implicite des caractéristiques."""
    def compter(analyses):
        c = {"explicite": 0, "implicite": 0}
        for analyse in analyses:
            for dimension in DIMENSIONS:
                valeurs = analyse.get(ESPACE_DE[dimension], {}).get(dimension, [])
                if isinstance(valeurs, list):
                    for v in valeurs:
                        if isinstance(v, dict):
                            nature = str(v.get("nature", "")).lower()
                            if nature.startswith("expl"):
                                c["explicite"] += 1
                            elif nature.startswith("impl"):
                                c["implicite"] += 1
        return c

    ca, cb = compter(analyses_a), compter(analyses_b)
    table = pd.DataFrame({"A_seshat": ca, "B_gemini": cb})
    if (table.values == 0).any() and table.values.sum() == 0:
        return table, np.nan
    try:
        p = stats.chi2_contingency(table).pvalue
    except ValueError:
        p = np.nan
    return table, p


# ---------------------------------------------------------------------------
# Figures
# ---------------------------------------------------------------------------

def figures(sim_df, ga, gb, etiquettes, source, dossier):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    dossier = Path(dossier)
    dossier.mkdir(parents=True, exist_ok=True)

    # Similarité appariée vs hasard
    d = sim_df.dropna(subset=["sim_appariee"])
    fig, ax = plt.subplots(figsize=(9, 5))
    y = np.arange(len(d))
    ax.barh(y + 0.2, d["sim_appariee"], 0.4, label="Même article (A vs B)",
            xerr=[d["sim_appariee"] - d["ic95_bas"], d["ic95_haut"] - d["sim_appariee"]],
            color="#2a6f97")
    ax.barh(y - 0.2, d["sim_hasard"], 0.4, label="Articles différents (référence)",
            color="#b0b7bf")
    ax.set_yticks(y, d["dimension"])
    ax.invert_yaxis()
    ax.set_xlabel("Similarité cosinus moyenne")
    ax.set_title("Similarité entre analyses Seshat et Gemini, par dimension")
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.1), ncol=2, frameon=False)
    for s in ["top", "right"]:
        ax.spines[s].set_visible(False)
    fig.tight_layout()
    fig.savefig(dossier / "similarite_par_dimension.png", dpi=150)
    plt.close(fig)

    # Projection ACP des deux nuages
    tout = normaliser(np.vstack([ga, gb]))
    xy = PCA(2, random_state=GRAINE).fit_transform(tout)
    fig, ax = plt.subplots(figsize=(7, 6))
    for nom, couleur, marque in [("A_seshat", "#2a6f97", "o"),
                                 ("B_gemini", "#e07a1f", "^")]:
        m = source == nom
        ax.scatter(xy[m, 0], xy[m, 1], c=couleur, marker=marque, s=28,
                   alpha=0.75, label=nom.replace("_", " – "))
    ax.set_title("ACP des vecteurs d'articles selon la source")
    ax.set_xlabel("CP1")
    ax.set_ylabel("CP2")
    ax.legend(frameon=False)
    for s in ["top", "right"]:
        ax.spines[s].set_visible(False)
    fig.tight_layout()
    fig.savefig(dossier / "acp_sources.png", dpi=150)
    plt.close(fig)


# ---------------------------------------------------------------------------
# Pipeline complet
# ---------------------------------------------------------------------------

def analyser(analyses_a, analyses_b, va=None, vb=None, modele=None,
             dossier_sortie="resultats_comparaison", k=None):
    """
    analyses_a / analyses_b : listes d'analyses Qwen (Seshat / Gemini).
    va / vb : vecteurs (n, 13, d) déjà calculés ; sinon calculés avec `modele`.
    """
    analyses_a, analyses_b, ids = apparier(analyses_a, analyses_b)
    if len(ids) < 5:
        raise ValueError(f"Seulement {len(ids)} articles appariés : trop peu.")

    if va is None or vb is None:
        if modele is None:
            from vectorisation import charger_modele
            modele = charger_modele()
        va = vectoriser_par_dimension(modele, analyses_a)
        vb = vectoriser_par_dimension(modele, analyses_b)

    ga, gb = va.reshape(len(va), -1), vb.reshape(len(vb), -1)

    score, score_dim = score_difference(va, vb)
    sim = similarite_appariee(va, vb)
    dist = comparer_distributions(va, vb)
    clusters, table, etiquettes, source = comparer_clusters(ga, gb, k=k)
    lexique = comparer_lexique(analyses_a, analyses_b)
    nature, nature_p = comparer_nature(analyses_a, analyses_b)

    dossier = Path(dossier_sortie)
    dossier.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(score).T.to_csv(dossier / "0_score_difference.csv")
    score_dim.to_csv(dossier / "0_score_difference_par_dimension.csv", index=False)
    sim.to_csv(dossier / "1_similarite_appariee.csv", index=False)
    dist.to_csv(dossier / "2_distributions.csv", index=False)
    pd.Series(clusters).to_csv(dossier / "3_clusters_resume.csv", header=["valeur"])
    table.to_csv(dossier / "3_clusters_table_contingence.csv")
    pd.DataFrame({"essay_id": ids * 2, "source": source,
                  "cluster": etiquettes}).to_csv(
        dossier / "3_clusters_affectations.csv", index=False)
    lexique.to_csv(dossier / "4_lexique.csv", index=False)
    nature.to_csv(dossier / "4_nature_explicite_implicite.csv")
    figures(sim, ga, gb, etiquettes, source, dossier)

    rapport = rediger_rapport(len(ids), score, score_dim, sim, dist, clusters,
                              table, lexique, nature, nature_p)
    (dossier / "rapport.md").write_text(rapport, encoding="utf-8")
    # La console Windows (cp1252) ne connaît pas α ou χ² : on remplace au besoin
    encodage = getattr(sys.stdout, "encoding", None) or "utf-8"
    print(rapport.encode(encodage, "replace").decode(encodage))
    print(f"\nRésultats écrits dans : {dossier.resolve()}")

    return {"score": score, "score_par_dimension": score_dim,
            "similarite": sim, "distributions": dist, "clusters": clusters,
            "table": table, "lexique": lexique, "nature": nature}


def rediger_rapport(n, score, score_dim, sim, dist, clusters, table, lexique,
                    nature, nature_p, alpha=0.05):
    f = lambda x: "—" if pd.isna(x) else f"{x:.3f}"
    lignes = [f"# Comparaison statistique Seshat (A) vs Gemini (B)",
              f"\nArticles appariés : **{n}**  |  seuil : α = {alpha} (q de BH)\n"]

    g = score["global"]
    lignes.append("## Score de différence\n")
    lignes.append(f"### **{g['score']:.0f} / 100** : {g['verdict']} "
                  f"(IC95 : {g['ic95_bas']:.0f} à {g['ic95_haut']:.0f})\n")
    lignes.append("0 = la branche Gemini garde le contenu de chaque article ; "
                  "100 = aucun lien avec l'article d'origine.\n")
    lignes.append("| partie | score | IC95 | verdict |")
    lignes.append("|---|---|---|---|")
    for nom in ["global", "thematique", "editorial"]:
        s = score[nom]
        lignes.append(f"| {nom} | {s['score']:.0f} | {s['ic95_bas']:.0f} à "
                      f"{s['ic95_haut']:.0f} | {s['verdict']} |")
    lignes.append("\nPar dimension :\n")
    lignes.append("| dimension | score | verdict |")
    lignes.append("|---|---|---|")
    for _, r in score_dim.iterrows():
        lignes.append(f"| {r['dimension']} | "
                      + ("—" if pd.isna(r["score_difference"])
                         else f"{r['score_difference']:.0f}")
                      + f" | {verdict_score(r['score_difference'])} |")
    lignes.append("\nÉchelle : 0-25 même contenu · 25-50 largement conservé · "
                  "50-75 partiellement conservé · 75-100 différent. "
                  "Calcul : pour chaque article, on vérifie si son analyse Gemini "
                  "est plus proche de son analyse Seshat que de celles des autres "
                  "articles (AUC). Une dimension remplie d'un seul côté compte "
                  "comme différente.\n")

    lignes.append("## 1. Similarité appariée (même article)\n")
    lignes.append("| dimension | sim. appariée [IC95] | sim. hasard | écart | d | top-1 | q |")
    lignes.append("|---|---|---|---|---|---|---|")
    for _, r in sim.iterrows():
        if pd.isna(r.get("sim_appariee")):
            lignes.append(f"| {r['dimension']} | données insuffisantes | | | | | |")
            continue
        sig = " *" if r["q_bh"] < alpha else ""
        lignes.append(
            f"| {r['dimension']} | {f(r['sim_appariee'])} [{f(r['ic95_bas'])}; "
            f"{f(r['ic95_haut'])}] | {f(r['sim_hasard'])} | {f(r['ecart'])} | "
            f"{f(r['d_cohen'])} | {r['top1_retrouve']:.0%} | {f(r['q_bh'])}{sig} |")
    s = sim.dropna(subset=["sim_appariee"])
    if len(s):
        conserve = s[s["q_bh"] < alpha]["dimension"].tolist()
        perdu = s[s["q_bh"] >= alpha]["dimension"].tolist()
        lignes.append(f"\n*Interprétation* : B conserve la signature de l'article "
                      f"au-delà du hasard pour **{len(conserve)}/{len(s)}** dimensions"
                      + (f" ; pas de différence avec le hasard pour : {', '.join(perdu)}."
                         if perdu else "."))

    lignes.append("\n## 2. Distributions (distance d'énergie, permutations)\n")
    lignes.append("| dimension | distance | p | q |")
    lignes.append("|---|---|---|---|")
    for _, r in dist.iterrows():
        sig = " *" if r["q_bh"] < alpha else ""
        lignes.append(f"| {r['dimension']} | {f(r.get('distance_energie'))} | "
                      f"{f(r['p_permutation'])} | {f(r['q_bh'])}{sig} |")
    lignes.append("\n*Interprétation* : q < α signifie que les mots clés issus de "
                  "Gemini occupent une région de l'espace sémantique différente "
                  "de ceux issus de Seshat pour cette dimension. Ce test est très "
                  "sensible : une simple reformulation systématique (même sens, "
                  "autres mots) suffit à le rendre significatif. Il faut donc le "
                  "lire avec la section 1 : appariement significatif + distribution "
                  "différente = même contenu, formulé autrement ; appariement non "
                  "significatif + distribution différente = contenu différent.")

    c = clusters
    lignes.append("\n## 3. Clusters\n")
    lignes.append(f"- k retenu (silhouette) : **{c['k']}**")
    if "ARI" in c:
        lignes.append(f"- Accord des partitions A / B : ARI = {f(c['ARI'])}, "
                      f"NMI = {f(c['NMI'])} (0 = hasard, 1 = identiques)")
    lignes.append(f"- Silhouette : A = {f(c['silhouette_A_seshat'])}, "
                  f"B = {f(c['silhouette_B_gemini'])}")
    lignes.append(f"- Dispersion intra-cluster : A = {f(c['dispersion_A_seshat'])}, "
                  f"B = {f(c['dispersion_B_gemini'])} "
                  f"(Mann-Whitney p = {f(c['mannwhitney_dispersion_p'])})")
    lignes.append(f"- Clustering commun, source x cluster : χ² = {f(c['chi2'])}, "
                  f"p = {f(c['chi2_p'])}, V de Cramér = {f(c['cramer_v'])}")
    lignes.append("\n```\n" + table.to_string() + "\n```")

    lignes.append("\n## 4. Lexique\n")
    lignes.append("| dimension | Jaccard | nb A | nb B | vide A % | vide B % | q Wilcoxon |")
    lignes.append("|---|---|---|---|---|---|---|")
    for _, r in lexique.iterrows():
        lignes.append(
            f"| {r['dimension']} | {f(r['jaccard_moyen'])} | {r['nb_moyen_A']:.2f} | "
            f"{r['nb_moyen_B']:.2f} | {r['vide_A_%']:.0f} | {r['vide_B_%']:.0f} | "
            f"{f(r['q_bh'])} |")
    lignes.append(f"\nExplicite / implicite :\n\n```\n{nature.to_string()}\n```\n"
                  f"χ² p = {f(nature_p)}")
    return "\n".join(lignes)


if __name__ == "__main__":
    import argparse

    parseur = argparse.ArgumentParser(description=__doc__,
                                      formatter_class=argparse.RawDescriptionHelpFormatter)
    parseur.add_argument("fichier_seshat", help="analyses Qwen du texte Seshat (JSON)")
    parseur.add_argument("fichier_gemini", help="analyses Qwen du texte Gemini (JSON)")
    parseur.add_argument("--sortie", default="resultats_comparaison")
    parseur.add_argument("--k", type=int, default=None, help="nombre de clusters")
    args = parseur.parse_args()

    analyser(charger_analyses(args.fichier_seshat),
             charger_analyses(args.fichier_gemini),
             dossier_sortie=args.sortie, k=args.k)
