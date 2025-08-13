# Importation des bibliothèques nécessaires
import pandas as pd                # Pour la manipulation et l'analyse de données
import numpy as np                 # Pour les calculs mathématiques (ex : logarithmes)
import statsmodels.formula.api as smf  # Pour l'estimation de modèles statistiques (régression logistique ici)

# Chargement des données depuis un fichier Excel (.xlsx)
# sheet_name=0 → lit la première feuille
# engine="openpyxl" → nécessaire pour lire les fichiers Excel modernes
df = pd.read_excel("Tableau_Brute_Mémoire_log.xlsx", sheet_name=0, engine="openpyxl")

# Suppression des lignes avec valeurs manquantes (NaN) uniquement dans les colonnes importantes
df = df.dropna(subset=[
    "objectif_usd", 
    "duree", 
    "nombre_de_contributeurs", 
    "succes", 
    "categorie", 
    "date_limite", 
    "localisation_geographique"
])

# Création d'une nouvelle colonne : logarithme du montant objectif en USD
# (utile pour réduire l'impact des valeurs extrêmes et linéariser la relation)
df["log_objectif_usd"] = np.log(df["objectif_usd"])

# Création d'une variable binaire (dummy) pour indiquer si le projet est localisé aux États-Unis
# 1 si localisation_geographique == "US", 0 sinon
df["US_dummy"] = (df["localisation_geographique"] == "US").astype(int)

# Conversion de la date limite en chaîne de caractères
# (sera utilisée comme variable catégorielle dans certains modèles)
df["annee"] = df["date_limite"].astype(str)

# Conversion explicite de la catégorie en texte
df["categorie"] = df["categorie"].astype(str)

# Formule de base pour la régression logistique
# succes ~ ... signifie que la variable à expliquer est "succes"
# Les variables explicatives : log_objectif_usd, duree, nombre_de_contributeurs, US_dummy
base_formula = "succes ~ log_objectif_usd + duree + nombre_de_contributeurs + US_dummy"

# Création de variantes de modèles :
# C(annee) et C(categorie) → variables traitées comme qualitatives (facteurs)
formulas = {
    "Modèle 1": base_formula,  # Modèle simple
    "Modèle 2": base_formula + " + C(annee)",  # Effet de l'année
    "Modèle 3": base_formula + " + C(categorie)",  # Effet de la catégorie
    "Modèle 4": base_formula + " + C(annee) + C(categorie)"  # Effets combinés
}

# Estimation des modèles logistiques pour chaque formule
# disp=0 → supprime l'affichage des étapes de convergence
results = {
    name: smf.logit(formula=formula, data=df).fit(disp=0) 
    for name, formula in formulas.items()
}

# Affichage des résultats pour chaque modèle
for name, result in results.items():
    print(f"--- Résultats de {name} ---")  # Nom du modèle
    print(result.summary())               # Résumé statistique
    print("\n\n")                         # Espacement entre les sorties
