import pandas as pd
import os

# Lecture du fichier exporté
df = pd.read_csv("data/processed/NIVEAU.csv")

# Colonnes d'identification
id_columns = ["A17", "A38", "A88", "Intitule"]

# Toutes les colonnes trimestrielles
date_columns = [col for col in df.columns if col not in id_columns]

# Transformation wide -> long
df_long = pd.melt(
    df,
    id_vars=id_columns,
    value_vars=date_columns,
    var_name="quarter",
    value_name="employment_level"
)

# Suppression des lignes sans valeur
df_long = df_long.dropna(subset=["employment_level"])

# Renommage
df_long = df_long.rename(
    columns={
        "A17": "sector_code_a17",
        "A38": "sector_code_a38",
        "A88": "sector_code_a88",
        "Intitule": "sector_name"
    }
)

# Création du dossier exports
os.makedirs("data/exports", exist_ok=True)

# Sauvegarde
output_file = "data/exports/employment_levels.csv"

df_long.to_csv(output_file, index=False)

print("\n✅ Transformation terminée")
print(f"Lignes générées : {len(df_long):,}")
print(f"Colonnes : {len(df_long.columns)}")

print("\nAperçu :")
print(df_long.head())