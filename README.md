# Pipeline de données : emploi en France

Ce projet télécharge, transforme et visualise les séries de l'emploi en France publiées par l'**INSEE**. Il produit cinq graphiques sur la répartition sectorielle, la structure de l'emploi (salariés et non-salariés) et son évolution depuis 2015.

## Sources

- **INSEE** : séries trimestrielles de l'emploi par grand secteur d'activité et par statut.
- Dernière période disponible : **T3 2026**.

Le fichier utilisé pour les graphiques est `data/processed/NIVEAU.csv`, qui contient les niveaux d'emploi en milliers de personnes.

## Graphiques

### 1. Répartition de l'emploi par grands secteurs (T3 2026)

![Répartition de l'emploi par grands secteurs](dashboard/assets/repartition_2026.png)

Le tertiaire marchand et le tertiaire non marchand concentrent la grande majorité des emplois. L'industrie arrive ensuite, loin devant la construction et l'agriculture.

### 2. Part des grands secteurs dans l'emploi (T3 2026)

![Part des grands secteurs](dashboard/assets/repartition_secteurs_pie.png)

Les parts sont calculées à partir des cinq grands secteurs représentés.

### 3. Structure de l'emploi : salariés et non-salariés (T3 2026)

![Salariés et non-salariés](dashboard/assets/salaries_vs_nonsalaries.png)

La très grande majorité des actifs occupés sont salariés.

### 4. Industrie et tertiaire marchand depuis 1970

![Industrie vs tertiaire marchand](dashboard/assets/industrie_vs_tertiaire.png)

L'emploi industriel recule depuis le début des années 1970, tandis que le tertiaire marchand progresse presque sans interruption.

### 5. Croissance de l'emploi total depuis 2015

![Croissance de l'emploi](dashboard/assets/croissance_emploi_2015_2026.png)

Variation en pourcentage de l'emploi total par rapport au T3 2015. Le creux de 2020 correspond à la crise sanitaire.

## Installation

Prérequis : Python 3.11 ou supérieur.

```bash
python3 -m venv venv
source venv/bin/activate        # Windows : venv\Scripts\activate
pip install pandas matplotlib
```

## Utilisation

Depuis la racine du projet :

```bash
python analysis/create_charts.py
```

Les graphiques sont enregistrés dans `dashboard/assets/`.

## Structure du projet

```
.
├── analysis/
│   └── create_charts.py     # génération des graphiques
├── data/
│   └── processed/
│       ├── NIVEAU.csv       # niveaux d'emploi (INSEE)
│       └── ...              # autres séries (glissements, méthodologie, révisions)
├── dashboard/
│   └── assets/              # graphiques générés
└── README.md
```

## Notes méthodologiques

- Les valeurs sont exprimées en **milliers de personnes**.
- Le « tertiaire marchand » exclut les administrations publiques ; le « tertiaire non marchand » les inclut.
- Les parts du camembert sont calculées à partir des cinq grands secteurs. Avant de les présenter comme une part de l'emploi total, vérifier que ces secteurs couvrent bien l'ensemble de l'emploi.
- Le script contrôle que salariés + non-salariés correspond à l'emploi total et affiche un avertissement sinon.
- Les dernières données trimestrielles peuvent être révisées par l'INSEE, voir `data/processed/Révisions.csv`.
- Le libellé « Construction » apparaît deux fois dans le fichier source (valeurs identiques) ; le doublon est supprimé au chargement.

## Auteur

Alpha Diallo : [github.com/Alpha38diallo](https://github.com/Alpha38diallo)