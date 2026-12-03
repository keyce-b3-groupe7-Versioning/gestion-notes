from gestion_notes.stats import ecart, mediane, taux_reussite


def test_ecart():
    assert ecart([8, 12, 17]) == 9


def test_mediane():
    assert mediane([12, 8, 17]) == 12
    assert mediane([8, 10, 12, 14]) == 11


def test_taux_reussite():
    assert taux_reussite([8, 12, 15, 9]) == 50.0


def test_statistiques_liste_vide():
    assert taux_reussite([]) == 0.0
    assert mediane([]) == 0.0
    assert ecart([]) == 0.0
