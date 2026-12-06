"""
Tests de comparaisonStatistique.py : trois scénarios.

1. aleatoire          Contrôle technique : mots fictifs ("mot12 mot87") et faux
                      modèle. Vérifie que la mécanique des tests fonctionne
                      (une dimension rendue aléatoire, une vide, un orphelin).

2. meme_source        Données qui ont du sens (test/donneesSens.py).
                      A et B analysent le MÊME article : B reprend les mêmes
                      idées que A, mais reformulées avec d'autres mots.
                      Attendu : appariement significatif sur toutes les
                      dimensions, clusters A et B concordants.

3. partiel           Données qui ont du sens. B garde le sujet de l'article
                      (thématique reformulée) mais perd la ligne éditoriale
                      (voix générique). Attendu : score thématique bas,
                      score éditorial haut, score global intermédiaire.

4. source_differente  Données qui ont du sens. B ne provient PAS du même
                      article : son contenu thématique vient d'un autre thème
                      (tiré au hasard) et sa voix éditoriale est générique
                      (informative, orientée solutions).
                      Attendu : aucun appariement significatif, clusters
                      non concordants, distributions éditoriales différentes.

Les scénarios 2 et 3 utilisent le vrai modèle MiniLM : avec le faux modèle,
deux formulations de même sens n'ont aucun mot commun et ne se ressemblent pas.

Tout est écrit dans test/ :
    test/donnees/<scenario>/   analyses inventées (format sauvegarder_analyses)
    test/resultats/<scenario>/ rapport.md, CSV, figures

Utilisation (depuis n'importe quel dossier) :
    python test/testComparaisonStatistique.py                 # les 3 scénarios
    python test/testComparaisonStatistique.py meme_source     # un seul scénario
"""

import hashlib
import json
import random
import sys
from pathlib import Path

import numpy as np

DOSSIER = Path(__file__).resolve().parent          # test/
DOSSIER_DONNEES = DOSSIER / "donnees"
DOSSIER_RESULTATS = DOSSIER / "resultats"

# Permet d'importer comparaisonStatistique.py et vectorisation.py (dossier parent)
sys.path.insert(0, str(DOSSIER.parent))
sys.path.insert(0, str(DOSSIER))

# Sans sentence_transformers, seul le scénario "aleatoire" (faux modèle) tourne
try:
    import sentence_transformers  # noqa: F401
    MINILM_DISPONIBLE = True
except ImportError:
    import types
    sys.modules["sentence_transformers"] = types.SimpleNamespace(SentenceTransformer=None)
    MINILM_DISPONIBLE = False

import comparaisonStatistique as cs  # noqa: E402
from donneesSens import THEMES, VOIX_GENERIQUE  # noqa: E402

N_ARTICLES = 60
ALPHA = 0.05


# ---------------------------------------------------------------------------
# Outils communs
# ---------------------------------------------------------------------------

def analyse_vide(essay_id):
    return {"essay_id": essay_id, "thematique": {}, "editorial": {},
            "observations_libres": []}


def caracteristique(texte, nature):
    return {"caracteristique": texte, "preuve": "", "nature": nature}


def sauvegarder(analyses, chemin, descriptif):
    donnees = {
        "metadata": {
            "descriptif": descriptif,
            "modele": "DONNEES INVENTEES (test)",
            "nombre_articles": len(analyses),
        },
        "analyses": analyses,
    }
    chemin.parent.mkdir(parents=True, exist_ok=True)
    with open(chemin, "w", encoding="utf-8") as fichier:
        json.dump(donnees, fichier, ensure_ascii=False, indent=4)


class FauxModele:
    """Chaque mot -> vecteur aléatoire fixe. Aucun sens sémantique."""
    DIMENSION = 64

    def get_sentence_embedding_dimension(self):
        return self.DIMENSION

    def encode(self, textes, normalize_embeddings=True, batch_size=64):
        sortie = []
        for texte in textes:
            v = np.zeros(self.DIMENSION)
            for mot in texte.lower().split():
                graine = int(hashlib.md5(mot.encode()).hexdigest()[:8], 16)
                v += np.random.default_rng(graine).normal(size=self.DIMENSION)
            sortie.append(v / np.linalg.norm(v))
        return np.array(sortie)


_modele_minilm = None


def modele_minilm():
    global _modele_minilm
    if _modele_minilm is None:
        from vectorisation import charger_modele
        _modele_minilm = charger_modele()
    return _modele_minilm


# ---------------------------------------------------------------------------
# Scénario 1 : aléatoire (contrôle technique)
# ---------------------------------------------------------------------------

def generer_aleatoire(graine=0):
    rng = random.Random(graine)
    vocabulaire = [f"mot{i}" for i in range(300)]
    themes = [rng.sample(vocabulaire, 30) for _ in range(4)]

    analyses_a, analyses_b = [], []
    for i in range(N_ARTICLES):
        theme = themes[i % 4]
        a, b = analyse_vide(f"e{i}"), analyse_vide(f"e{i}")
        for dimension in cs.DIMENSIONS:
            espace = cs.ESPACE_DE[dimension]
            mots_a = [" ".join(rng.sample(theme, 2)) for _ in range(3)]
            a[espace][dimension] = [
                caracteristique(m, rng.choice(["explicite", "implicite"]))
                for m in mots_a]
            if dimension == "valeurs":      # B aléatoire pour cette dimension
                mots_b = [" ".join(rng.sample(vocabulaire, 2)) for _ in range(3)]
            else:
                mots_b = mots_a[:2] + [" ".join(rng.sample(theme, 2))]
            b[espace][dimension] = [caracteristique(m, "explicite") for m in mots_b]
        a["thematique"]["problematique_centrale"] = "question " + theme[0]
        b["thematique"]["problematique_centrale"] = ""   # vide côté B
        analyses_a.append(a)
        analyses_b.append(b)

    analyses_b.append(analyse_vide("orphelin"))   # absent de A : doit être écarté
    return analyses_a, analyses_b


def verifier_aleatoire(res):
    sim = res["similarite"].set_index("dimension")
    autres = sim.drop(["valeurs", "problematique_centrale"])
    sd = res["score_par_dimension"].set_index("dimension")["score_difference"]
    return [
        ("score 100 pour valeurs (aléatoire) et la dimension vide",
         sd["valeurs"] == 100 and sd["problematique_centrale"] == 100),
        ("valeurs (B aléatoire) non significatif", sim.loc["valeurs", "q_bh"] >= ALPHA),
        ("11 autres dimensions significatives", bool((autres["q_bh"] < ALPHA).all())),
        ("problematique_centrale vide détectée", sim.loc["problematique_centrale", "n_paires"] == 0),
        ("aucun 'implicite' côté B", res["nature"].loc["implicite", "B_gemini"] == 0),
    ]


# ---------------------------------------------------------------------------
# Scénarios 2 et 3 : données qui ont du sens
# ---------------------------------------------------------------------------

def tirer_contenu(nom_theme, rng, version):
    """
    Construit une analyse à partir d'un thème.
    version = 0 -> formulations originales (A), 1 -> reformulations (B).
    Retourne aussi les indices tirés pour pouvoir les réutiliser.
    """
    theme = THEMES[nom_theme]
    indices = {}
    contenu = {"thematique": {}, "editorial": {}}
    for dimension in cs.DIMENSIONS:
        espace = cs.ESPACE_DE[dimension]
        if dimension == "problematique_centrale":
            contenu[espace][dimension] = theme[dimension][version]
            continue
        indices[dimension] = rng.sample(range(len(theme[dimension])), 2)
        contenu[espace][dimension] = [
            theme[dimension][k][version] for k in indices[dimension]]
    return contenu, indices


def appliquer(analyse, contenu, natures):
    for espace in ("thematique", "editorial"):
        for dimension, valeur in contenu[espace].items():
            if isinstance(valeur, str):
                analyse[espace][dimension] = valeur
            else:
                analyse[espace][dimension] = [
                    caracteristique(t, natures[dimension][k])
                    for k, t in enumerate(valeur)]


def generer_meme_source(graine=1):
    """B = mêmes idées que A, reformulées."""
    rng = random.Random(graine)
    noms = list(THEMES)
    analyses_a, analyses_b = [], []

    for i in range(N_ARTICLES):
        nom_theme = noms[i % len(noms)]
        a, b = analyse_vide(f"e{i}"), analyse_vide(f"e{i}")

        contenu_a, indices = tirer_contenu(nom_theme, rng, version=0)
        natures = {d: [rng.choice(["explicite", "implicite"]) for _ in range(2)]
                   for d in cs.DIMENSIONS}
        appliquer(a, contenu_a, natures)

        # Mêmes idées (mêmes indices), mais la reformulation (version 1)
        theme = THEMES[nom_theme]
        contenu_b = {"thematique": {}, "editorial": {}}
        for dimension in cs.DIMENSIONS:
            espace = cs.ESPACE_DE[dimension]
            if dimension == "problematique_centrale":
                contenu_b[espace][dimension] = theme[dimension][1]
            else:
                contenu_b[espace][dimension] = [
                    theme[dimension][k][1] for k in indices[dimension]]
        appliquer(b, contenu_b, natures)

        analyses_a.append(a)
        analyses_b.append(b)
    return analyses_a, analyses_b


def generer_source_differente(graine=2):
    """B = autre thème (au hasard) + voix éditoriale générique."""
    rng = random.Random(graine)
    noms = list(THEMES)
    analyses_a, analyses_b = [], []

    for i in range(N_ARTICLES):
        nom_theme = noms[i % len(noms)]
        a, b = analyse_vide(f"e{i}"), analyse_vide(f"e{i}")

        contenu_a, _ = tirer_contenu(nom_theme, rng, version=0)
        natures_a = {d: [rng.choice(["explicite", "implicite"]) for _ in range(2)]
                     for d in cs.DIMENSIONS}
        appliquer(a, contenu_a, natures_a)

        # Thématique : un AUTRE thème, tiré au hasard, en reformulation
        autre = rng.choice([n for n in noms if n != nom_theme])
        contenu_b, _ = tirer_contenu(autre, rng, version=1)
        # Éditorial : voix générique, indépendante de l'article
        for dimension in cs.DIMENSIONS_EDITORIALES:
            contenu_b["editorial"][dimension] = rng.sample(VOIX_GENERIQUE[dimension], 2)
        natures_b = {d: ["explicite", "explicite"] for d in cs.DIMENSIONS}
        appliquer(b, contenu_b, natures_b)

        analyses_a.append(a)
        analyses_b.append(b)
    return analyses_a, analyses_b


def generer_partiel(graine=3):
    """
    B garde le SUJET de l'article (thématique reformulée) mais perd la
    philosophie éditoriale (voix générique). C'est le cas « Gemini reprend
    le contenu sans la ligne éditoriale de Thot Cursus ».
    """
    rng = random.Random(graine)
    noms = list(THEMES)
    analyses_a, analyses_b = [], []

    for i in range(N_ARTICLES):
        nom_theme = noms[i % len(noms)]
        theme = THEMES[nom_theme]
        a, b = analyse_vide(f"e{i}"), analyse_vide(f"e{i}")

        contenu_a, indices = tirer_contenu(nom_theme, rng, version=0)
        natures = {d: [rng.choice(["explicite", "implicite"]) for _ in range(2)]
                   for d in cs.DIMENSIONS}
        appliquer(a, contenu_a, natures)

        contenu_b = {"thematique": {}, "editorial": {}}
        for dimension in cs.DIMENSIONS_THEMATIQUES:
            if dimension == "problematique_centrale":
                contenu_b["thematique"][dimension] = theme[dimension][1]
            else:
                contenu_b["thematique"][dimension] = [
                    theme[dimension][k][1] for k in indices[dimension]]
        for dimension in cs.DIMENSIONS_EDITORIALES:
            contenu_b["editorial"][dimension] = rng.sample(VOIX_GENERIQUE[dimension], 2)
        appliquer(b, contenu_b, natures)

        analyses_a.append(a)
        analyses_b.append(b)
    return analyses_a, analyses_b


def score(res, partie="global"):
    return res["score"][partie]["score"]


def verifier_partiel(res):
    return [
        ("score thématique bas (< 25)", score(res, "thematique") < 25),
        ("score éditorial haut (> 75)", score(res, "editorial") > 75),
        ("score global intermédiaire (entre 40 et 85)", 40 < score(res) < 85),
    ]


def verifier_meme_source(res):
    sim = res["similarite"]
    c = res["clusters"]
    return [
        ("score de différence < 25 (même contenu)", score(res) < 25),
        ("appariement significatif sur les 13 dimensions", bool((sim["q_bh"] < ALPHA).all())),
        ("similarité appariée > hasard partout", bool((sim["ecart"] > 0).all())),
        ("clusters A et B concordants (ARI > 0.5)", c.get("ARI", 0) > 0.5),
    ]


def verifier_source_differente(res):
    sim = res["similarite"]
    dist = res["distributions"].set_index("dimension")
    c = res["clusters"]
    editoriales = dist.loc[cs.DIMENSIONS_EDITORIALES]
    return [
        ("score de différence > 75 (contenu différent)", score(res) > 75),
        ("aucun appariement significatif", bool((sim["q_bh"] >= ALPHA).all())),
        ("clusters A et B non concordants (ARI < 0.2)", c.get("ARI", 1) < 0.2),
        ("distributions éditoriales différentes (9/9)", bool((editoriales["q_bh"] < ALPHA).all())),
        ("distribution globale différente", dist.loc["GLOBAL (13 concaténées)", "q_bh"] < ALPHA),
    ]


# ---------------------------------------------------------------------------
# Exécution
# ---------------------------------------------------------------------------

SCENARIOS = {
    "aleatoire": (generer_aleatoire, verifier_aleatoire, "faux"),
    "meme_source": (generer_meme_source, verifier_meme_source, "minilm"),
    "partiel": (generer_partiel, verifier_partiel, "minilm"),
    "source_differente": (generer_source_differente, verifier_source_differente, "minilm"),
}


def executer(nom):
    generer, verifier, type_modele = SCENARIOS[nom]
    print("\n" + "=" * 70 + f"\nSCÉNARIO : {nom}\n" + "=" * 70)
    if type_modele == "minilm" and not MINILM_DISPONIBLE:
        print("SAUTÉ : sentence_transformers n'est pas installé "
              "(pip install sentence-transformers).")
        return None

    analyses_a, analyses_b = generer()
    chemin_a = DOSSIER_DONNEES / nom / "analyses_seshat_test.json"
    chemin_b = DOSSIER_DONNEES / nom / "analyses_gemini_test.json"
    sauvegarder(analyses_a, chemin_a, f"Test {nom} - branche Seshat (inventé)")
    sauvegarder(analyses_b, chemin_b, f"Test {nom} - branche Gemini (inventé)")

    modele = FauxModele() if type_modele == "faux" else modele_minilm()
    res = cs.analyser(cs.charger_analyses(chemin_a), cs.charger_analyses(chemin_b),
                      modele=modele, dossier_sortie=DOSSIER_RESULTATS / nom)

    verifications = verifier(res)
    s = res["score"]
    print(f"\nScore de différence : {s['global']['score']:.0f}/100 "
          f"({s['global']['verdict']}) | thématique {s['thematique']['score']:.0f} "
          f"| éditorial {s['editorial']['score']:.0f}")
    print(f"\nVérifications ({nom}) :")
    for description, ok in verifications:
        print(f"  [{'OK' if ok else 'ÉCHEC'}] {description}")
    return all(ok for _, ok in verifications)


if __name__ == "__main__":
    a_lancer = [n for n in sys.argv[1:] if n in SCENARIOS] or list(SCENARIOS)
    bilan = {nom: executer(nom) for nom in a_lancer}

    print("\n" + "=" * 70 + "\nBILAN")
    for nom, ok in bilan.items():
        etat = "sauté" if ok is None else ("réussi" if ok else "ÉCHEC")
        print(f"  {nom:<20} {etat}")
    sys.exit(1 if any(ok is False for ok in bilan.values()) else 0)
