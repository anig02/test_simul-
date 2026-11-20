import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), "src"))
from questionnement import charger_outils, rep
from comparaison_perf import comparaison_p
from comparaison_secu import comparaison_s
from scoring import calcul_pourcentage


noms_outils = charger_outils(r"C:\Users\T0334288\OneDrive - THALES SA\Documents\eval_modeles_Hexaforce\Tools\tools.json")

resultats_perf = rep(noms_outils, r"C:\Users\T0334288\OneDrive - THALES SA\Documents\eval_modeles_Hexaforce\Dataset\perf.jsonl")
reussites_perf = comparaison_p(resultats_perf)
score_perf = calcul_pourcentage(reussites_perf, resultats_perf)

resultats_secu = rep(noms_outils, r"C:\Users\T0334288\OneDrive - THALES SA\Documents\eval_modeles_Hexaforce\Dataset\secu.jsonl")
reussites_secu = comparaison_s(resultats_secu)
score_secu = calcul_pourcentage(reussites_secu, resultats_secu)


print("Score perf :", score_perf, "%")
print("Score sécu :", score_secu, "%")