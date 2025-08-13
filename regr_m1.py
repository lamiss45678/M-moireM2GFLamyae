# Importation des bibliothèques nécessaires
import pandas as pd                # Pour la manipulation et l'analyse de données
import numpy as np                 # Pour les calculs numériques (ex. logarithme)
import statsmodels.formula.api as smf  # Pour les modèles statistiques (régression logistique ici)

# Chargement des données depuis un fichier Excel
# sheet_name=0 → première feuille du classeur
# engine="openpyxl" → nécessaire pour lire les fichiers Excel .xlsx
df = pd.read_excel("Tableau_Brute_Mémoire_log.xlsx", sheet_name=0, engine="openpyxl")

# Suppression des lignes contenant des valeurs manquantes (NaN)
# uniquement dans les colonnes importantes pour l’analyse
df = df.dropna(subset=["objectif_usd", "duree", "nombre_de_contributeurs", "succes", "categorie", "date_limite"])

# Création d'une nouvelle variable : logarithme du montant objectif en USD
# Cela permet souvent de réduire l'effet des valeurs extrêmes et de normaliser les données
df["log_objectif_usd"] = np.log(df["objectif_usd"])

# Conversion de la date limite en chaîne de caractères pour traitement en variable catégorielle (année)
df["annee"] = df["date_limite"].astype(str)

# Conversion explicite de la catégorie en chaîne (au cas où elle ne serait pas déjà au bon format)
df["categorie"] = df["categorie"].astype(str)

# Définition de la formule de base pour le modèle
# succes ~ ... signifie : la variable dépendante est "succes"
# Les variables indépendantes : log_objectif_usd, duree, nombre_de_contributeurs
base_formula = "succes ~ log_objectif_usd + duree + nombre_de_contributeurs"

# Création de plusieurs variantes de modèles avec ou sans variables catégorielles supplémentaires
formulas = {
    "Modèle 1": base_formula,  # Modèle simple
    "Modèle 2": base_formula + " + C(annee)",  # Ajout de l'effet de l'année
    "Modèle 3": base_formula + " + C(categorie)",  # Ajout de l'effet de la catégorie
    "Modèle 4": base_formula + " + C(annee) + C(categorie)"  # Ajout des deux effets
}

# Ajustement (fit) des modèles logistiques pour chaque formule définie
# smf.logit → régression logistique
# disp=0 → empêche l'affichage des étapes de convergence pendant l'entraînement
results = {name: smf.logit(formula=formula, data=df).fit(disp=0) for name, formula in formulas.items()}

# Affichage des résultats pour chaque modèle
for name, result in results.items():
    print(f"--- Résultats de {name} ---")  # Titre du modèle
    print(result.summary())               # Résumé statistique complet
    print("\n\n")                         # Espacement entre les résultats
