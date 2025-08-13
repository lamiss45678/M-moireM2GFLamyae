import pandas as pd


fichier = r"C:\Users\HP\Desktop\Projet_regression\Tableau_Brute_Mémoire.xlsx"
df = pd.read_excel(fichier)


df['US_dummy'] = df['localisation_geographique'].apply(lambda x: 1 if 'US' in str(x) else 0)


nouveau_fichier = r"C:\Users\HP\Desktop\Projet_regression\Tableau_Brute_Mémoire_US.xlsx"
df.to_excel(nouveau_fichier, index=False)

print("Colonne 'US_dummy' ajoutée et nouveau fichier créé :", nouveau_fichier)
