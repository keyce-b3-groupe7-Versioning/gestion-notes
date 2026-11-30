"""Calcul des moyennes et des mentions."""


def moyenne(notes, coefficients=None):
    """Moyenne sur 20, pondérée par des coefficients si on en donne."""
    if not notes:
        raise ValueError("Aucune note : impossible de calculer la moyenne")
    if coefficients is None:
        coefficients = [1] * len(notes)
    if len(coefficients) != len(notes):
        raise ValueError("Il faut autant de coefficients que de notes")
    total = sum(n * c for n, c in zip(notes, coefficients, strict=True))
    return round(total / sum(coefficients), 2)


def mention(m):
    """Mention correspondant à une moyenne sur 20."""
    if m < 10:
        return "Ajourné"
    if m < 12:
        return "Passable"
    if m < 14:
        return "Assez bien"
    if m < 16:
        return "Bien"
    if m >= 18:
        return "Excellent"
    return "Très bien"


def admis(m):
    """Un étudiant est admis à partir de 10 de moyenne."""
    return m >= 10
