# gestion-notes

**Site du projet :** https://keyce-b3-groupe7-versioning.github.io/gestion-notes/

**Dernière version :** https://github.com/keyce-b3-groupe7-Versioning/gestion-notes/releases/latest

Petit outil en Python qui calcule les moyennes, les mentions et le classement d'une promotion à partir d'un fichier CSV.

C'est le dépôt de départ du TP final du cours « Versionning avec Git et GitHub » (Bachelor 3, KEYCE). Le code est volontairement simple : ce qui compte dans ce TP, c'est la façon dont votre équipe le fait évoluer avec Git et GitHub.

## Installation

Prérequis : **Git**, **Python 3.10 ou plus** et, pour contribuer, **GitHub CLI** (`gh`).

### Windows (Git Bash)

```bash
git clone https://github.com/keyce-b3-groupe7-Versioning/gestion-notes.git
cd gestion-notes
python -m venv .venv
source .venv/Scripts/activate
pip install -e ".[dev]"
```

Installer Python depuis python.org en cochant « Add python.exe to PATH ». Si `python` ouvre le Microsoft Store, désactiver les alias dans Paramètres → Applications → Paramètres avancés des applications → Alias d'exécution d'application.

### Linux

```bash
git clone https://github.com/keyce-b3-groupe7-Versioning/gestion-notes.git
cd gestion-notes
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

Sur Debian ou Ubuntu, installer d'abord `python3-venv` : `sudo apt install python3-venv`.

### macOS

```bash
git clone https://github.com/keyce-b3-groupe7-Versioning/gestion-notes.git
cd gestion-notes
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

Python 3 s'installe avec Homebrew : `brew install python`.

### Vérifier l'installation

```bash
pytest
ruff check .
```

### Exemple de sortie

```text
$ python -m gestion_notes donnees/exemple.csv
  1  Carine        17.00  Très bien   Admis
  2  Emmanuel      15.00  Bien        Admis
  3  Abena         13.00  Assez bien  Admis
  4  Bella         13.00  Assez bien  Admis
  5  Fanta         11.00  Passable    Admis
  6  Daouda         9.33  Ajourné     Ajourné

Moyenne de la promotion : 13.05
Médiane : 13.00
Écart : 7.67
Taux de réussite : 83.3 %
```

Les étudiants à égalité sont classés par ordre alphabétique.

## Utilisation

```bash
python -m gestion_notes donnees/exemple.csv
python -m gestion_notes donnees/exemple.csv --tri nom
python -m gestion_notes donnees/exemple.csv --export sortie/classement.csv
python -m gestion_notes donnees/exemple.csv --json sortie/classement.json
```

| Option | Effet |
|---|---|
| --tri nom ou --tri moyenne | ordre d'affichage du classement (par défaut : moyenne) |
| --export FICHIER | exporte le classement en CSV |
| --json FICHIER | exporte le classement en JSON |

Le dossier de sortie est créé s'il n'existe pas. Si le fichier de notes est introuvable, ou si aucun étudiant n'a de note, le programme affiche un message clair et s'arrête avec le code 1.

## Tests

```bash
pytest
ruff check .
```

## Organisation du dépôt

| Dossier | Contenu |
|---|---|
| `gestion_notes/` | le code (notes, classement, statistiques, lecture et export CSV) |
| `tests/` | les tests pytest |
| `donnees/` | un fichier de notes d'exemple |
| `site/` | le modèle de la page GitHub Pages du projet |
| `outils/` | création des labels, milestones et issues ; génération du site |

## Pour l'équipe

1. Complétez `EQUIPE.md`.
2. Créez les labels, milestones et issues : `python outils/initialiser_github.py --repo <organisation>/<depot>`.
3. Lisez l'énoncé du TP : les règles de branches, de commits et de revue y sont décrites.
4. Activez les hooks partagés une fois après le clonage : `git config core.hooksPath .githooks`
5. Règles de contribution : voir `CONTRIBUTING.md`. Documentation et journal des incidents : voir le wiki. Suivi des tâches : tableau Projects de l'organisation.

## Format du fichier CSV

- Une ligne par étudiant : le nom, puis ses notes sur 20.
- Séparateur : le point-virgule (;).
- Pas de ligne d'en-tête : les lignes qui commencent par # sont des commentaires et sont ignorées.
- Une note peut avoir une virgule décimale (12,5). Une case vide est ignorée.
- Un étudiant sans aucune note est ignoré, avec un avertissement.

Exemple (donnees/exemple.csv) :

    # nom;notes sur 20
    Abena;12;14;13
    Bella;14;12;13
