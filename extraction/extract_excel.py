import pandas as pd
import os

# Chemin du fichier Excel
file_path = "data/raw/T3_2026_ETE.xlsx"

# Dossier de sortie
output_dir = "data/processed"
os.makedirs(output_dir, exist_ok=True)

# Lecture du classeur
excel_file = pd.ExcelFile(file_path)

print("\n=== FEUILLES DISPONIBLES ===")
print(excel_file.sheet_names)

# Export de chaque feuille
for sheet in excel_file.sheet_names:
    df = pd.read_excel(file_path, sheet_name=sheet)

    print(f"\nFeuille : {sheet}")
    print(f"Lignes : {df.shape[0]}")
    print(f"Colonnes : {df.shape[1]}")

    output_file = os.path.join(
        output_dir,
        f"{sheet.replace(' ', '_').replace('/', '_')}.csv"
    )

    df.to_csv(output_file, index=False)

print("\n✅ Toutes les feuilles ont été exportées.")