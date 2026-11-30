from gestion_notes.__main__ import main


def test_avertissement_etudiant_sans_note(tmp_path, capsys):
    fichier = tmp_path / "notes.csv"
    fichier.write_text("Abena;12;14\nGaston;\n", encoding="utf-8")

    main([str(fichier)])

    sortie = capsys.readouterr().out

    assert "Gaston" in sortie
    assert "aucune note" in sortie.lower()
    assert "Abena" in sortie
