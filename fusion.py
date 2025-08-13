import os
import pandas as pd

# --- Configuration ---
# Dossier se trouvent les CSV à fusionner
folder_path = "/Users/lamyae/Desktop/projet_regression/2025/05"

# Nom du fichier de sortie
output_file = "fusion5_finale.csv"

# --- Fusion ---
# Liste pour stocker chaque DataFrame
dfs = []

# Parcours des fichiers dans le dossier
for filename in os.listdir(folder_path):
    if filename.endswith(".csv"):
        file_path = os.path.join(folder_path, filename)
        print(f"Ajout de : {filename}")

        # Lire le fichier CSV
        df = pd.read_csv(file_path)
        dfs.append(df)

# Concaténer toutes les DataFrames
fusion = pd.concat(dfs, ignore_index=True)

# Enregistrer le fichier fusionné
output_path = os.path.join(folder_path, output_file)
fusion.to_csv(output_path, index=False)

print(f"Fichier fusionné créé : {output_file}")