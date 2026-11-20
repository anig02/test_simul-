import json

def lire_fichier(nom_fichier):
    with open(nom_fichier, 'r', encoding='utf-8') as fichier:
        for ligne in fichier:
            ligne = ligne.strip() 
            if ligne:
                yield json.loads(ligne)


compteur = 0
for cas in lire_fichier(r"C:\Users\T0334288\OneDrive - THALES SA\Documents\eval_modeles_Hexaforce\Dataset\perf.jsonl"):
    print(cas)
    compteur += 1
    if compteur == 3:
        break       