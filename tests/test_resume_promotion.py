from gestion_notes.stats import resume_promotion


def test_resume_promotion():
    resultat = resume_promotion({
        "Abena": [12, 14],
        "Bella": [16, 18],
    })

    assert resultat["nombre_etudiants"] == 2
    assert resultat["moyenne_generale"] == 15
    assert resultat["meilleure_moyenne"] == 17


def test_resume_promotion_vide():
    resultat = resume_promotion({})

    assert resultat["nombre_etudiants"] == 0
    assert resultat["moyenne_generale"] == 0
    assert resultat["meilleure_moyenne"] == 0
