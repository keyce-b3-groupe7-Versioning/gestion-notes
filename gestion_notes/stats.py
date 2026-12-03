"""Statistiques simples sur une liste de notes."""


def ecart(notes):
    """Écart entre la meilleure et la moins bonne note."""
    if not notes:
        return 0.0
    return max(notes) - min(notes)


def mediane(notes):
    """Valeur du milieu de la liste triée (moyenne des deux du milieu si la taille est paire)."""
    if not notes:
        return 0.0
    triees = sorted(notes)
    milieu = len(triees) // 2
    if len(triees) % 2:
        return triees[milieu]
    return (triees[milieu - 1] + triees[milieu]) / 2


def taux_reussite(moyennes):
    """Part des moyennes supérieures ou égales à 10, en pourcentage."""
    if not moyennes:
        return 0.0
    admis = [m for m in moyennes if m >= 10]
    return round(100 * len(admis) / len(moyennes), 1)


def resume_promotion(etudiants):
    """Calcule un résumé statistique de la promotion."""
    moyennes = [
        sum(notes) / len(notes)
        for notes in etudiants.values()
        if notes
    ]

    if not moyennes:
        return {
            "nombre_etudiants": len(etudiants),
            "moyenne_generale": 0.0,
            "meilleure_moyenne": 0.0,
        }

    return {
        "nombre_etudiants": len(etudiants),
        "moyenne_generale": sum(moyennes) / len(moyennes),
        "meilleure_moyenne": max(moyennes),
    }
