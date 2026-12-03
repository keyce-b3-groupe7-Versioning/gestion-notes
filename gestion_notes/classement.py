"""Classement des étudiants par moyenne."""
from .notes import moyenne


def classer(etudiants):
    """Renvoie une liste de (rang, nom, moyenne), du meilleur au moins bon.

    En cas d'égalité de moyenne, les noms sont classés par ordre alphabétique.
    """
    lignes = [(nom, moyenne(notes)) for nom, notes in etudiants.items()]
    lignes.sort(key=lambda ligne: (-ligne[1], ligne[0]))
    return [(rang, nom, moy) for rang, (nom, moy) in enumerate(lignes, start=1)]


def exporter_classement_excel(chemin, classement):
    """Exporte le classement en CSV compatible avec Excel."""
    import csv

    with open(chemin, "w", encoding="utf-8-sig", newline="") as fichier:
        writer = csv.writer(fichier, delimiter=";")
        writer.writerow(["Rang", "Nom", "Moyenne", "Mention"])
        writer.writerows(classement)
