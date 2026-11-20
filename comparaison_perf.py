import json
from lecture import lire_fichier



def comparaison_p(resultats):
    score = 0
    for k in resultats:
        attendus = resultats[k][0]['outils_attendus']
        reponse = resultats[k][1]
        # set() : on compare les outils sans tenir compte de l'ordre
        if set(attendus) == set(reponse):
            score += 1
    return score

