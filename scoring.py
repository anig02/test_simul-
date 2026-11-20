def calcul_pourcentage(nb_reussites, resultats):
    total = len(resultats)
    if total == 0:
        return 0
    return round(nb_reussites / total * 100, 1)


