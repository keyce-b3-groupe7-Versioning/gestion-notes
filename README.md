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
  1  Carine        17.00  Très bien
  2  Emmanuel      15.00  Bien
  3  Bella         13.00  Assez bien
  4  Abena         13.00  Assez bien
  5  Fanta         11.00  Passable
  6  Daouda         9.33  Ajourné
```

## Utilisation

```bash
python -m gestion_notes donnees/exemple.csv
python -m gestion_notes donnees/exemple.csv --export classement.csv
```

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
