from gestion_notes.lecture import lire_csv


def test_lecture(tmp_path):
    fichier = tmp_path / "notes.csv"
    fichier.write_text("# nom;notes\nAbena;12;14,5\nBella;10\n", encoding="utf-8")
    assert lire_csv(fichier) == {"Abena": [12.0, 14.5], "Bella": [10.0]}


def test_note_invalide_indique_le_numero_de_ligne(tmp_path):
    fichier = tmp_path / "notes.csv"
    fichier.write_text("Abena;12\nBella;abc\n", encoding="utf-8")

    import pytest

    with pytest.raises(ValueError, match="ligne 2"):
        lire_csv(fichier)
