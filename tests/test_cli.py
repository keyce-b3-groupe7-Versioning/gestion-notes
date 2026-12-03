import pytest

from gestion_notes.__main__ import main


def test_avertissement_etudiant_sans_note(tmp_path, capsys):
    fichier = tmp_path / "notes.csv"
    fichier.write_text("Abena;12;14\nGaston;\n", encoding="utf-8")

    main([str(fichier)])

    sortie = capsys.readouterr().out

    assert "Gaston" in sortie
    assert "aucune note" in sortie.lower()
    assert "Abena" in sortie


def test_affiche_admis_et_ajourne(capsys):
    main(["donnees/exemple.csv"])
    lignes = capsys.readouterr().out.strip().splitlines()
    daouda = [ligne for ligne in lignes if "Daouda" in ligne]
    carine = [ligne for ligne in lignes if "Carine" in ligne]
    assert len(daouda) == 1 and daouda[0].count("Ajourné") == 2
    assert len(carine) == 1 and carine[0].endswith("Admis")


def test_tri_par_nom(capsys):
    main(["donnees/exemple.csv", "--tri", "nom"])
    sortie = capsys.readouterr().out
    assert sortie.index("Abena") < sortie.index("Bella") < sortie.index("Carine")


def test_fichier_introuvable(tmp_path, capsys):
    chemin = tmp_path / "inexistant.csv"
    with pytest.raises(SystemExit) as exc:
        main([str(chemin)])
    assert exc.value.code == 1
    assert "introuvable" in capsys.readouterr().err


def test_aucun_etudiant_avec_notes(tmp_path, capsys):
    fichier = tmp_path / "notes.csv"
    fichier.write_text("Ali;\nBob;\n", encoding="utf-8")
    with pytest.raises(SystemExit) as exc:
        main([str(fichier)])
    assert exc.value.code == 1
    assert "aucun étudiant" in capsys.readouterr().err.lower()
