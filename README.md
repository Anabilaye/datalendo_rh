# Projet RH Analytics – DataLendo

Analyse SQL des effectifs, du turnover et de la performance du service RH de DataLendo, à partir de 4 tables sources (employés, départements, performances, turnover). Le projet répond à 15 questions business posées par le management RH.

## Structure du dépôt

```
.
├── README.md                          <- ce fichier
├── Insights_RH_DataLendo.md           <- synthèse des résultats + recommandations RH
├── SQL - Analyse RH DataLendo.docx    <- brief original du projet
├── data/
│   ├── employes.csv                   <- données source (1 500 lignes)
│   ├── departements.csv               <- données source (10 lignes)
│   ├── performances.csv               <- données source (18 000 lignes)
│   ├── turnover.csv                   <- données source (200 lignes)
│   ├── build_db.py                    <- charge les 4 CSV dans une base SQLite + contrôles qualité
│   ├── build_enriched_dataset.py      <- génère le dataset enrichi (output/employes_enrichi.csv)
│   ├── run_analysis.py                <- exécute sql/01_analyse_rh_datalendo.sql et exporte les résultats
│   └── datalendo_rh.db                <- base SQLite générée (reproductible via build_db.py)
├── sql/
│   ├── 00_schema.sql                  <- création des 4 tables
│   └── 01_analyse_rh_datalendo.sql    <- les 15 requêtes SQL (+ 3 requêtes bonus)
└── output/
    ├── employes_enrichi.csv           <- dataset enrichi (livrable)
    └── resultats_requetes.md          <- résultats bruts de toutes les requêtes SQL
```

## Les 4 tables sources

| Table | Grain | Colonnes clés | Volumétrie |
|---|---|---|---|
| `employes` | 1 ligne / employé | `id_employe`, `poste`, `departement_id`, `date_embauche`, `date_depart` (NULL si actif), `salaire` | 1 500 |
| `departements` | 1 ligne / département | `id_departement`, `nom_departement`, `manager`, `budget` | 10 |
| `performances` | 1 ligne / évaluation trimestrielle | `id_employe`, `date_evaluation`, `score` (0-100), `objectifs_atteints` | 18 000 (12 évaluations/employé, 2022-2024) |
| `turnover` | 1 ligne / départ | `id_employe`, `date_depart`, `type_depart` (volontaire/involontaire), `anciennete` | 200 |

Contrôles qualité effectués (`data/build_db.py`) : correspondance parfaite entre `employes.date_depart` renseignée et présence dans `turnover` (0 incohérence dans les deux sens), pas de doublons de clé primaire, plages de dates cohérentes.

## Comment reproduire l'analyse

Prérequis : Python 3.11+ avec `pandas` (le module `sqlite3` est natif).

```bash
cd data
python build_db.py                 # crée datalendo_rh.db à partir des 4 CSV
python run_analysis.py             # exécute les 15 requêtes SQL, exporte output/resultats_requetes.md
python build_enriched_dataset.py   # exporte output/employes_enrichi.csv
```

Les requêtes SQL elles-mêmes (`sql/01_analyse_rh_datalendo.sql`) sont écrites en SQLite standard et peuvent être rejouées telles quelles dans n'importe quel client SQLite pointant vers `data/datalendo_rh.db`, ou adaptées à PostgreSQL/MySQL moyennant l'équivalent des fonctions de date (`julianday`, `strftime` → `EXTRACT`/`DATEDIFF` selon le moteur).

## Dataset enrichi (`output/employes_enrichi.csv`)

Une ligne par employé (1 500 lignes), avec les colonnes dérivées suivantes ajoutées aux colonnes sources :

| Colonne | Calcul |
|---|---|
| `nom_departement` | Jointure avec `departements` |
| `statut` | `Actif` si `date_depart IS NULL`, sinon `Parti` |
| `type_depart` | Repris de `turnover` (NULL si actif) |
| `anciennete_annees` | `(date_depart ou date de référence − date_embauche) / 365.25`, arrondi à 2 décimales |
| `cohorte_embauche` | Année de `date_embauche` (ex. `2021`) |
| `score_moyen` | Moyenne de tous les scores de `performances` pour l'employé |
| `nb_evaluations` | Nombre d'évaluations reçues |
| `dernier_score` | Score de l'évaluation la plus récente |
| `categorie_performance` | `Faible` (score_moyen < 73) / `Moyen` (73-77) / `Eleve` (≥ 77) — voir méthodologie ci-dessous |

## Méthodologie et hypothèses

Ces choix ont un impact direct sur les chiffres publiés dans `Insights_RH_DataLendo.md` — à ajuster si le service RH a ses propres définitions.

- **Date de référence** utilisée pour tous les calculs d'ancienneté "à aujourd'hui" : **19/07/2026**.
- **Employé actif** = `date_depart IS NULL`. Le jeu de données contient 36 employés avec une `date_depart` future (postérieure au 19/07/2026), traités comme "Parti" par simplification — probable artefact de génération de données synthétiques plutôt qu'un cas réel de démission planifiée. À surveiller si ce dataset évolue.
- **Turnover par département (Q3)** = nombre de départs du département / effectif total ayant appartenu au département (actifs + partis confondus), pas seulement l'effectif actuel — sinon un département qui aurait complètement renouvelé son équipe afficherait un taux supérieur à 100 %.
- **Salaire moyen par département (Q4)** calculé sur les employés **actifs uniquement** (photographie de la masse salariale actuelle, pas historique).
- **Cohorte d'embauche (Q9, Q15b)** = année civile de `date_embauche`.
- **"3 derniers trimestres" (Q7)** = les 3 dates d'évaluation les plus récentes présentes dans `performances` (2024-04-01, 2024-07-01, 2024-10-01), pas une fenêtre glissante calendaire.
- **"Cette année" pour le feedback (Q13)** = 2024, dernière année couverte par les données de performance (aucune donnée 2025/2026 n'existe dans `performances`).
- **Segmentation de performance (Q14)** : seuils `< 73` Faible / `73-77` Moyen / `≥ 77` Élevé, calibrés sur les **terciles** (p33 ≈ 73, p67 ≈ 76) de la distribution réelle des scores moyens par employé (distribution resserrée : moyenne 74,5, écart-type 4,2, min 59,4, max 87,8). Ce ne sont pas des seuils métier officiels de DataLendo.
- **Piège technique évité** : dans les requêtes agrégeant à la fois `employes` et `performances` (Q15/`15a`/`15b`), la jointure avec `performances` démultiplie chaque employé en 12 lignes (une par évaluation trimestrielle). Les comptages d'effectifs utilisent donc `COUNT(DISTINCT id_employe)` (ou `COUNT(DISTINCT CASE WHEN ... END)`) plutôt que `SUM(CASE ...)`, qui aurait gonflé les effectifs par un facteur ~12.

## Limites connues

- Le fichier `turnover.csv` ne contient pas de motif de départ détaillé (uniquement `type_depart` : volontaire/involontaire) — le brief original mentionnait une "raison" qui n'est finalement pas présente dans les données livrées.
- Les données de performance couvrent 2022-2024 uniquement ; toute question portant sur "l'année en cours" (2026) est donc nécessairement répondue par rapport à 2024.
- Les identités (`nom`, `prenom`) sont anonymisées/générées (`Nom_1`, `Prenom_1`, ...) — aucune donnée personnelle réelle n'est utilisée.

## Livrables

1. **Scripts SQL complets** : [sql/00_schema.sql](sql/00_schema.sql), [sql/01_analyse_rh_datalendo.sql](sql/01_analyse_rh_datalendo.sql)
2. **Dataset enrichi** : [output/employes_enrichi.csv](output/employes_enrichi.csv)
3. **Document Insights** : [Insights_RH_DataLendo.md](Insights_RH_DataLendo.md)
4. **README** : ce fichier
5. Résultats bruts de chaque requête (annexe technique) : [output/resultats_requetes.md](output/resultats_requetes.md)
