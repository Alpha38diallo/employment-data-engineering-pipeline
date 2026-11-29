from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

# ==========================
# CONFIGURATION
# ==========================

BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = BASE_DIR / "data" / "processed" / "NIVEAU.csv"
OUTPUT_DIR = BASE_DIR / "dashboard" / "assets"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

LAST_PERIOD = "T3 2026"
START_PERIOD = "T3 2015"
SOURCE = "Source : INSEE"

# Palette commune à tous les graphiques
COLORS = {
    "Agriculture": "#8c6d31",
    "Industrie": "#003f5c",
    "Construction": "#7a5195",
    "Tertiaire marchand": "#ff7c43",
    "Tertiaire non marchand": "#2f9e8f",
    "Salariés": "#2E86DE",
    "Non salariés": "#E67E22",
}

plt.style.use("ggplot")

# ==========================
# CHARGEMENT
# ==========================

df = pd.read_csv(INPUT_FILE)
df = df.drop_duplicates(subset=["Intitule"], keep="first")
date_columns = list(df.columns[4:])


def get_series(label):
    rows = df[df["Intitule"] == label]
    if rows.empty:
        raise ValueError(f"Indicateur introuvable : {label}")
    if len(rows) > 1:
        raise ValueError(f"Indicateur présent plusieurs fois : {label}")
    return rows.iloc[0][date_columns].astype(float)


def fmt_fr(value):
    """Format français : 13336 -> 13 336"""
    return f"{value:,.0f}".replace(",", " ")


def save(fig, filename):
    fig.text(0.01, 0.01, SOURCE, fontsize=8, color="gray")
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    fig.savefig(OUTPUT_DIR / filename, dpi=300)
    plt.close(fig)
    print(f"✅ {filename} créé")


print("✅ Données chargées")

# ==========================
# DONNÉES T3 2026
# ==========================

sector_values = {
    name: get_series(name)[LAST_PERIOD]
    for name in [
        "Agriculture",
        "Industrie",
        "Construction",
        "Tertiaire marchand",
        "Tertiaire non marchand",
    ]
}
sector_values = dict(sorted(sector_values.items(), key=lambda x: x[1], reverse=True))
names = list(sector_values.keys())
values = list(sector_values.values())

# ===================================================
# 1. BARRES - GRANDS SECTEURS
# ===================================================

fig, ax = plt.subplots(figsize=(10, 6))
bars = ax.barh(names, values, color="#4c78a8")
ax.invert_yaxis()
ax.set_title("Répartition de l'emploi par grands secteurs - T3 2026",
             fontsize=14, fontweight="bold")
ax.set_xlabel("Emploi (milliers)")

for bar in bars:
    ax.text(bar.get_width(), bar.get_y() + bar.get_height() / 2,
            " " + fmt_fr(bar.get_width()), va="center")

save(fig, "repartition_2026.png")

# ===================================================
# 2. CAMEMBERT - GRANDS SECTEURS
# ===================================================

fig, ax = plt.subplots(figsize=(9, 9))
ax.pie(
    values,
    labels=names,
    colors=[COLORS[n] for n in names],
    autopct="%1.1f%%",
    startangle=90,
    pctdistance=0.7,
    labeldistance=1.1,
)
ax.set_title("Part des grands secteurs dans l'emploi - T3 2026",
             fontsize=14, fontweight="bold")

save(fig, "repartition_secteurs_pie.png")

# ===================================================
# 3. SALARIÉS VS NON SALARIÉS
# ===================================================

# "Ensemble" est le libellé utilisé ici pour les salariés : à vérifier dans le fichier INSEE
salaries = get_series("Ensemble")[LAST_PERIOD]
non_salaries = get_series("Emploi non salarié")[LAST_PERIOD]
total = get_series("Emploi total (salarié et non salarié)")[LAST_PERIOD]

if abs(salaries + non_salaries - total) > 1:
    print("⚠️ Salariés + non-salariés ≠ emploi total : vérifier les séries")

fig, ax = plt.subplots(figsize=(8, 8))
ax.pie(
    [salaries, non_salaries],
    labels=["Salariés", "Non salariés"],
    colors=[COLORS["Salariés"], COLORS["Non salariés"]],
    autopct="%1.1f%%",
    startangle=90,
)
ax.set_title("Structure de l'emploi en France - T3 2026",
             fontsize=14, fontweight="bold")

save(fig, "salaries_vs_nonsalaries.png")

# ===================================================
# 4. INDUSTRIE VS TERTIAIRE MARCHAND
# ===================================================

industrie = get_series("Industrie")
tertiaire = get_series("Tertiaire marchand")
labels = industrie.index.tolist()
x = list(range(len(labels)))

fig, ax = plt.subplots(figsize=(14, 6))
ax.plot(x, industrie.values, label="Industrie",
        linewidth=3, color=COLORS["Industrie"])
ax.plot(x, tertiaire.values, label="Tertiaire marchand",
        linewidth=3, color=COLORS["Tertiaire marchand"])
ax.set_title("Transformation de l'économie française : Industrie vs Tertiaire",
             fontsize=14, fontweight="bold")
ax.set_ylabel("Emploi (milliers)")
ax.legend()
ax.set_xticks(x[::20], labels[::20], rotation=45)
ax.grid(alpha=0.3)

save(fig, "industrie_vs_tertiaire.png")

# ===================================================
# 5. CROISSANCE DE L'EMPLOI DEPUIS 2015
# ===================================================

emploi = get_series("Emploi total (salarié et non salarié)").loc[START_PERIOD:]
croissance = (emploi / emploi.iloc[0] - 1) * 100
labels = croissance.index.tolist()
x = list(range(len(labels)))

fig, ax = plt.subplots(figsize=(14, 6))
ax.plot(x, croissance.values, color="#27AE60", linewidth=3)
ax.axhline(0, color="black", linestyle="--")
ax.set_title("Croissance de l'emploi total depuis 2015 (%)",
             fontsize=14, fontweight="bold")
ax.set_ylabel("Variation (%)")
ax.set_xticks(x[::4], labels[::4], rotation=45)
ax.grid(alpha=0.3)

save(fig, "croissance_emploi_2015_2026.png")

print("\n🎉 Tous les graphiques ont été générés")
print(f"📁 Dossier : {OUTPUT_DIR}")