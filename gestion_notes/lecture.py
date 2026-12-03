"""Lecture d'un fichier de notes au format CSV.

Format attendu : une ligne par étudiant, séparateur point-virgule.
"""
import csv


def lire_csv(chemin):
    """Renvoie un dictionnaire {nom: [notes]}."""
    etudiants = {}

    with open(chemin, encoding="utf-8", newline="") as f:
        for numero, ligne in enumerate(csv.reader(f, delimiter=";"), start=1):
            if not ligne or ligne[0].startswith("#"):
                continue

            nom, *notes = ligne
            nom = nom.strip()

            if not nom:
                raise ValueError(
                    f"{chemin}: ligne {numero}: nom d'étudiant manquant"
                )

            valeurs = []
            for note in notes:
                if not note.strip():
                    continue
                try:
                    valeurs.append(float(note.replace(",", ".")))
                except ValueError as erreur:
                    raise ValueError(
                        f"{chemin}: ligne {numero}: note invalide "
                        f"pour {nom}: {note!r}"
                    ) from erreur

            etudiants[nom] = valeurs

    return etudiants
