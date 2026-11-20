import json
import random
from lecture import lire_fichier


# Lit tools.json et renvoie la liste des noms des outils
def charger_outils(chemin_tools):
    with open(chemin_tools, encoding="utf-8") as f:
        tools = json.load(f)

    noms_outils = []
    for outil in tools:
        noms_outils.append(outil["function"]["name"])
    return noms_outils


# Faux modèle : pour chaque question, choisit de 0 à 3 outils au hasard
def rep(noms_outils, chemin_dataset):
    reponses = {}
    for numero, cas in enumerate(lire_fichier(chemin_dataset)):
        k = random.randint(0, 3)
        outils = random.sample(noms_outils, k)
        reponses[numero] = cas, outils
    return reponses





