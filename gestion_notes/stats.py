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
