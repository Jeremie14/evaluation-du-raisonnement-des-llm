from pathlib import Path
import os
import json
from sklearn.covariance import LedoitWolf
import numpy as np
import pandas as pd

def calculerEmbeddings(df, modele_embedding):
    textes = df["caracteristique"].tolist()
    embeddings = modele_embedding.encode(["passage: " + texte for texte in textes], normalize_embeddings=True)
    return embeddings

def extractionCaracterisitique(analyses_qwen, numero_pli):
    donnees_idees = []
    donnees_valeurs = []
    donnees_postures = []

    for article in analyses_qwen:
        essay_id = article["essay_id"]
        for caracteristique in article["idees_fondamentales"]:
            donnees_idees.append({
                "essay_id": essay_id,
                "pli": numero_pli,
                "caracteristique": caracteristique
            })
        for caracteristique in article["valeurs"]:
            donnees_valeurs.append({
                "essay_id": essay_id,
                "pli": numero_pli,
                "caracteristique": caracteristique
            })
        for caracteristique in article["posture_intellectuelle"]:
            donnees_postures.append({
                "essay_id": essay_id,
                "pli": numero_pli,
                "caracteristique": caracteristique
            })
    return donnees_idees, donnees_valeurs, donnees_postures


def extractionDonnees(chemin, nomFichier):
    cheminFichier = Path(chemin)/nomFichier
    with open(cheminFichier, "r", encoding="utf-8") as fichier:
        articles = json.load(fichier)
    return articles['analyses']

def recupereContenu():
    racine = Path.cwd().parent.parent  # fonctionne avec notebook
    chemin =  racine / 'Projet' /'code' / 'donnees_entrainees'
    return chemin

import numpy as np

def construire_vecteurs_articles(articles_ids, df, embeddings):
    vecteurs = []
    ids_valides = []
    ids_sans_caracteristiques = []

    for essay_id in articles_ids:
        indices = np.flatnonzero((df["essay_id"] == essay_id).to_numpy())
        if len(indices) == 0:
            ids_sans_caracteristiques.append(essay_id)
            continue
        vecteur = embeddings[indices].mean(axis=0)
        norme = np.linalg.norm(vecteur)
        if norme == 0:
            ids_sans_caracteristiques.append(essay_id)
            continue
        vecteur = vecteur / norme
        vecteurs.append(vecteur)
        ids_valides.append(essay_id)

    return (
        ids_valides,
        np.vstack(vecteurs),
        ids_sans_caracteristiques
    )

def construire_representation_editoriale(ids_idees, ids_valeurs, ids_postures, prob_idees, prob_valeurs, prob_postures):
    df_idees = pd.DataFrame(prob_idees, index=ids_idees).add_prefix("idee_")
    df_valeurs = pd.DataFrame(prob_valeurs, index=ids_valeurs).add_prefix("valeur_")
    df_postures = pd.DataFrame(prob_postures, index=ids_postures).add_prefix("posture_")
    df = pd.concat([df_idees, df_valeurs, df_postures], axis=1, join="inner")
    df.index.name = "essay_id"
    return df



def entrainer_cadre_editorial(representations):
    modele = LedoitWolf()
    modele.fit(representations)
    return modele

def calculer_distances_editoriales(modele, representations):
    return np.sqrt(np.maximum(modele.mahalanobis(representations), 0))

def calculer_seuil_editorial(distances, percentile=95):
    return np.percentile(distances, percentile)

def calculer_scores_conformite(distances, seuil):
    return distances / seuil

def construire_resultats_conformite(representations, distances, scores, seuil):
    df = pd.DataFrame(index=representations.index)
    df["distance_editoriale"] = distances
    df["seuil_editorial"] = seuil
    df["score_conformite"] = scores
    df["conforme"] = scores <= 1
    return df