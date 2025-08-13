import pandas as pd
import numpy as np

# Charger le fichier Excel
fichier = r"C:\Users\HP\Desktop\Projet_regression\Tableau_Brute_Mémoire_US.xlsx"
df = pd.read_excel(fichier)

# Ajouter la colonne 'log_objectif_usd'
# On met NaN si la valeur est <= 0 pour éviter une erreur
df['log_objectif_usd'] = df['objectif_usd'].apply(lambda x: np.log(x) if pd.notnull(x) and x > 0 else np.nan)

# Sauvegarder dans un nouveau fichier
nouveau_fichier = r"C:\Users\HP\Desktop\Projet_regression\Tableau_Brute_Mémoire_log.xlsx"
df.to_excel(nouveau_fichier, index=False)

print("Colonne 'log_objectif_usd' ajoutée et fichier sauvegardé :", nouveau_fichier)
