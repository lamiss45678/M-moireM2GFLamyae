import os
import pandas as pd

# --- Configuration ---
# Dossier où se trouvent tes fichiers CSV
#folder_path = "C:\Users\HP\Desktop\Projet_regression\2019-12-12"
folder_path = r"/Users/lamyae/Desktop/projet_regression /2025/06"


# Liste des noms de colonnes à supprimer
columns_to_remove = ["Blurb","country","creator","currency_symbol","disable_communication","currency_trailing_code","friends","id","is_backing","location","photo","permisssions","slug","source_url","spotlight","staff_pick","urls","usd_type"]   

# Suffixe pour enregistrer les nouveaux fichiers sans écraser les originaux
output_suffix = "_modifie"

# --- Traitement ---
# Parcours de tous les fichiers dans le dossier
for filename in os.listdir(folder_path):
    if filename.endswith(".csv"):
        file_path = os.path.join(folder_path, filename)
        print(f"Traitement de : {filename}")

        # Lire le fichier CSV
        df = pd.read_csv(file_path)

        # Supprimer les colonnes (si elles existent)
        df = df.drop(columns=[col for col in columns_to_remove if col in df.columns])

        # Créer un nouveau nom de fichier
        new_filename = filename.replace(".csv", f"{output_suffix}.csv")
        new_file_path = os.path.join(folder_path, new_filename)

        # Enregistrer le fichier modifié
        df.to_csv(new_file_path, index=False)
        print(f"Fichier sauvegardé : {new_filename}")

print("Traitement terminé.")