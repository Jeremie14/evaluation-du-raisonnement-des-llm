
import json
from pathlib import Path
from datetime import datetime

def sauvegarder_analyses(analyses, chemin, fichier, descriptif):
    """
    Sauvegarde les analyses dans un nouveau fichier JSON.
    Ne remplace jamais un fichier existant.
    """

   # dossier = Path(dossier)
#dossier.mkdir(parents=True, exist_ok=True)

    # Préparer les métadonnées
    donnees = {
        "metadata": {
            "descriptif": descriptif,
            "modele": "Qwen/Qwen2.5-1.5B-Instruct",
            "version_prompt": 1,
            "date_creation": datetime.now().isoformat(),
            "nombre_articles": len(analyses)
        },
        "analyses": analyses
    }



    while True:

        try:
            with open(chemin, "x", encoding="utf-8") as fichier:
                json.dump(
                    donnees,
                    fichier,
                    ensure_ascii=False,
                    indent=4
                )
            break

        except FileExistsError:
            compteur += 1

    print(f"Fichier sauvegardé : {chemin}")
    print(f"Nombre d'analyses : {len(analyses)}")

    return chemin
