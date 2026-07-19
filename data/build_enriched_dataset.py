import sqlite3
import os
import pandas as pd

BASE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(BASE)
DB_PATH = os.path.join(BASE, "datalendo_rh.db")
OUT_PATH = os.path.join(ROOT, "output", "employes_enrichi.csv")

REF_DATE = "2026-07-19"

conn = sqlite3.connect(DB_PATH)

query = f"""
SELECT
    e.id_employe,
    e.nom,
    e.prenom,
    e.poste,
    e.departement_id,
    d.nom_departement,
    e.date_embauche,
    e.date_depart,
    e.salaire,
    CASE WHEN e.date_depart IS NULL THEN 'Actif' ELSE 'Parti' END AS statut,
    t.type_depart,
    ROUND(
        (julianday(COALESCE(e.date_depart, '{REF_DATE}')) - julianday(e.date_embauche)) / 365.25,
        2
    ) AS anciennete_annees,
    strftime('%Y', e.date_embauche) AS cohorte_embauche,
    perf.score_moyen,
    perf.nb_evaluations,
    perf.dernier_score,
    CASE
        WHEN perf.score_moyen IS NULL THEN NULL
        WHEN perf.score_moyen < 73 THEN 'Faible'
        WHEN perf.score_moyen < 77 THEN 'Moyen'
        ELSE 'Eleve'
    END AS categorie_performance
FROM employes e
JOIN departements d ON d.id_departement = e.departement_id
LEFT JOIN turnover t ON t.id_employe = e.id_employe
LEFT JOIN (
    SELECT
        id_employe,
        ROUND(AVG(score), 2) AS score_moyen,
        COUNT(*) AS nb_evaluations,
        (SELECT score FROM performances p2
         WHERE p2.id_employe = p1.id_employe
         ORDER BY date_evaluation DESC LIMIT 1) AS dernier_score
    FROM performances p1
    GROUP BY id_employe
) perf ON perf.id_employe = e.id_employe
ORDER BY e.id_employe;
"""

df = pd.read_sql_query(query, conn)
conn.close()

df.to_csv(OUT_PATH, index=False, encoding="utf-8-sig")
print(f"Dataset enrichi exporte : {OUT_PATH}")
print(f"Lignes : {len(df)}, colonnes : {list(df.columns)}")
print(df.head(5).to_string())
print("\nRepartition statut:\n", df['statut'].value_counts())
print("\nRepartition categorie_performance:\n", df['categorie_performance'].value_counts())
