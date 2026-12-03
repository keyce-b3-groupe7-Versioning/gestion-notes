"""Ligne de commande : python -m gestion_notes donnees/exemple.csv"""
import argparse
import sys

from .classement import classer
from .export import exporter_csv, exporter_json
from .lecture import lire_csv
from .notes import admis, mention
from .stats import ecart, mediane, taux_reussite


def main(argv=None):
    parser = argparse.ArgumentParser(prog="gestion_notes", description="Classement d'une promotion")
    parser.add_argument("fichier", help="fichier CSV de notes (nom;note1;note2;...)")
    parser.add_argument("--export", metavar="FICHIER", help="exporter le classement en CSV")
    parser.add_argument(
        "--tri",
        choices=["nom", "moyenne"],
        default="moyenne",
        help="ordre d'affichage du classement",
    )
    parser.add_argument("--json", metavar="FICHIER", help="exporter le classement en JSON")
    args = parser.parse_args(argv)

    try:
        etudiants = lire_csv(args.fichier)
    except FileNotFoundError:
        print(f"Erreur : fichier introuvable : {args.fichier}", file=sys.stderr)
        sys.exit(1)

    etudiants_sans_notes = [
        nom for nom, notes in etudiants.items() if not notes
    ]

    for nom in etudiants_sans_notes:
        print(f"Attention : {nom} n'a aucune note et sera ignoré du classement.")

    etudiants_avec_notes = {
        nom: notes for nom, notes in etudiants.items() if notes
    }

    lignes = classer(etudiants_avec_notes)
    if not lignes:
        print("Erreur : aucun étudiant n'a de note.", file=sys.stderr)
        sys.exit(1)

    if args.tri == "nom":
        lignes = sorted(lignes, key=lambda ligne: ligne[1])

    for rang, nom, moy in lignes:
        resultat = "Admis" if admis(moy) else "Ajourné"
        print(f"{rang:>3}  {nom:<12} {moy:6.2f}  {mention(moy):<11} {resultat}")

    moyennes = [moy for _, _, moy in lignes]
    print()
    print(f"Moyenne de la promotion : {sum(moyennes) / len(moyennes):.2f}")
    print(f"Médiane : {mediane(moyennes):.2f}")
    print(f"Écart : {ecart(moyennes):.2f}")
    print(f"Taux de réussite : {taux_reussite(moyennes)} %")

    if args.export:
        exporter_csv(lignes, args.export)
        print(f"Classement exporté dans {args.export}")
    if args.json:
        exporter_json(lignes, args.json)
        print(f"Classement exporté en JSON dans {args.json}")


if __name__ == "__main__":
    main()
