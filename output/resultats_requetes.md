# Résultats bruts des 15 requêtes SQL - Projet RH DataLendo

_Fichier généré automatiquement en exécutant `sql/01_analyse_rh_datalendo.sql` sur `data/datalendo_rh.db`._

## Requête 1

```sql
SELECT COUNT(*) AS nb_employes_actifs
FROM employes
WHERE date_depart IS NULL
```

| nb_employes_actifs |
|---|
| 1300 |

_1 ligne(s) retournée(s)._

---

## Requête 2

```sql
SELECT COUNT(*) AS nb_departs_12_derniers_mois
FROM turnover
WHERE date_depart BETWEEN date('2026-07-19', '-12 months') AND '2026-07-19'
```

| nb_departs_12_derniers_mois |
|---|
| 24 |

_1 ligne(s) retournée(s)._

---

## Requête 3

```sql
SELECT
    d.nom_departement,
    COUNT(DISTINCT e.id_employe)                         AS effectif_historique,
    COUNT(t.id_depart)                                    AS nb_departs,
    ROUND(100.0 * COUNT(t.id_depart) / COUNT(DISTINCT e.id_employe), 2) AS taux_turnover_pct
FROM employes e
JOIN departements d ON d.id_departement = e.departement_id
LEFT JOIN turnover t ON t.id_employe = e.id_employe
GROUP BY d.nom_departement
ORDER BY taux_turnover_pct DESC
```

| nom_departement | effectif_historique | nb_departs | taux_turnover_pct |
|---|---|---|---|
| Direction Générale | 130 | 23 | 17.69 |
| Opérations | 150 | 23 | 15.33 |
| Juridique | 161 | 24 | 14.91 |
| Informatique | 159 | 23 | 14.47 |
| Data & Analytics | 152 | 21 | 13.82 |
| Marketing | 150 | 20 | 13.33 |
| Service Client | 136 | 16 | 11.76 |
| Finance | 139 | 16 | 11.51 |
| Ressources Humaines | 164 | 18 | 10.98 |
| Ventes | 159 | 16 | 10.06 |

_10 ligne(s) retournée(s)._

---

## Requête 4

```sql
SELECT
    d.nom_departement,
    COUNT(*)                       AS nb_employes_actifs,
    ROUND(AVG(e.salaire), 2)       AS salaire_moyen,
    MIN(e.salaire)                 AS salaire_min,
    MAX(e.salaire)                 AS salaire_max
FROM employes e
JOIN departements d ON d.id_departement = e.departement_id
WHERE e.date_depart IS NULL
GROUP BY d.nom_departement
ORDER BY salaire_moyen DESC
```

| nom_departement | nb_employes_actifs | salaire_moyen | salaire_min | salaire_max |
|---|---|---|---|---|
| Finance | 123 | 3113.02 | 915 | 4935 |
| Direction Générale | 107 | 3085.92 | 811 | 4980 |
| Service Client | 120 | 3046.28 | 955 | 4938 |
| Juridique | 137 | 3005.56 | 875 | 4988 |
| Informatique | 136 | 2951.36 | 802 | 4999 |
| Ventes | 143 | 2926.64 | 818 | 4980 |
| Ressources Humaines | 146 | 2884.09 | 926 | 4982 |
| Data & Analytics | 131 | 2753.31 | 834 | 4998 |
| Opérations | 127 | 2711.28 | 816 | 4931 |
| Marketing | 130 | 2691.44 | 818 | 4906 |

_10 ligne(s) retournée(s)._

---

## Requête 5

```sql
SELECT
    e.id_employe,
    e.nom,
    e.prenom,
    d.nom_departement,
    e.date_embauche,
    ROUND((julianday('2026-07-19') - julianday(e.date_embauche)) / 365.25, 1) AS anciennete_annees
FROM employes e
JOIN departements d ON d.id_departement = e.departement_id
WHERE e.date_depart IS NULL
  AND (julianday('2026-07-19') - julianday(e.date_embauche)) / 365.25 > 5
ORDER BY anciennete_annees DESC
```

| id_employe | nom | prenom | nom_departement | date_embauche | anciennete_annees |
|---|---|---|---|---|---|
| 25 | Nom_25 | Prenom_25 | Finance | 2019-01-22 | 7.5 |
| 57 | Nom_57 | Prenom_57 | Data & Analytics | 2019-01-14 | 7.5 |
| 71 | Nom_71 | Prenom_71 | Informatique | 2019-02-04 | 7.5 |
| 114 | Nom_114 | Prenom_114 | Juridique | 2019-01-15 | 7.5 |
| 253 | Nom_253 | Prenom_253 | Opérations | 2019-01-02 | 7.5 |
| 326 | Nom_326 | Prenom_326 | Informatique | 2019-01-02 | 7.5 |
| 335 | Nom_335 | Prenom_335 | Ressources Humaines | 2019-01-09 | 7.5 |
| 397 | Nom_397 | Prenom_397 | Direction Générale | 2019-01-27 | 7.5 |
| 415 | Nom_415 | Prenom_415 | Informatique | 2019-01-17 | 7.5 |
| 444 | Nom_444 | Prenom_444 | Juridique | 2019-01-18 | 7.5 |
| 479 | Nom_479 | Prenom_479 | Opérations | 2019-01-20 | 7.5 |
| 519 | Nom_519 | Prenom_519 | Direction Générale | 2019-01-05 | 7.5 |
| 603 | Nom_603 | Prenom_603 | Ventes | 2019-01-23 | 7.5 |
| 646 | Nom_646 | Prenom_646 | Informatique | 2019-01-12 | 7.5 |
| 652 | Nom_652 | Prenom_652 | Finance | 2019-02-04 | 7.5 |
| 776 | Nom_776 | Prenom_776 | Juridique | 2019-01-29 | 7.5 |
| 908 | Nom_908 | Prenom_908 | Ventes | 2019-01-10 | 7.5 |
| 1098 | Nom_1098 | Prenom_1098 | Ventes | 2019-01-08 | 7.5 |
| 1109 | Nom_1109 | Prenom_1109 | Informatique | 2019-01-28 | 7.5 |
| 1135 | Nom_1135 | Prenom_1135 | Service Client | 2019-01-28 | 7.5 |
| 1148 | Nom_1148 | Prenom_1148 | Marketing | 2019-01-25 | 7.5 |
| 1159 | Nom_1159 | Prenom_1159 | Finance | 2019-02-03 | 7.5 |
| 1204 | Nom_1204 | Prenom_1204 | Opérations | 2019-01-06 | 7.5 |
| 1209 | Nom_1209 | Prenom_1209 | Ventes | 2019-01-04 | 7.5 |
| 1250 | Nom_1250 | Prenom_1250 | Juridique | 2019-01-10 | 7.5 |
| 1255 | Nom_1255 | Prenom_1255 | Service Client | 2019-01-13 | 7.5 |
| 1293 | Nom_1293 | Prenom_1293 | Informatique | 2019-01-05 | 7.5 |
| 1366 | Nom_1366 | Prenom_1366 | Opérations | 2019-01-15 | 7.5 |
| 1385 | Nom_1385 | Prenom_1385 | Informatique | 2019-01-11 | 7.5 |
| 1391 | Nom_1391 | Prenom_1391 | Finance | 2019-01-23 | 7.5 |
| 1474 | Nom_1474 | Prenom_1474 | Direction Générale | 2019-01-25 | 7.5 |
| 134 | Nom_134 | Prenom_134 | Marketing | 2019-02-10 | 7.4 |
| 344 | Nom_344 | Prenom_344 | Juridique | 2019-02-23 | 7.4 |
| 390 | Nom_390 | Prenom_390 | Juridique | 2019-02-07 | 7.4 |
| 477 | Nom_477 | Prenom_477 | Marketing | 2019-02-05 | 7.4 |
| 494 | Nom_494 | Prenom_494 | Marketing | 2019-02-20 | 7.4 |
| 693 | Nom_693 | Prenom_693 | Data & Analytics | 2019-02-06 | 7.4 |
| 704 | Nom_704 | Prenom_704 | Finance | 2019-03-03 | 7.4 |
| 802 | Nom_802 | Prenom_802 | Opérations | 2019-02-08 | 7.4 |
| 831 | Nom_831 | Prenom_831 | Data & Analytics | 2019-02-27 | 7.4 |
| 850 | Nom_850 | Prenom_850 | Ventes | 2019-02-16 | 7.4 |
| 885 | Nom_885 | Prenom_885 | Service Client | 2019-02-10 | 7.4 |
| 927 | Nom_927 | Prenom_927 | Direction Générale | 2019-03-04 | 7.4 |
| 958 | Nom_958 | Prenom_958 | Ventes | 2019-02-20 | 7.4 |
| 1035 | Nom_1035 | Prenom_1035 | Marketing | 2019-02-22 | 7.4 |
| 1040 | Nom_1040 | Prenom_1040 | Finance | 2019-02-12 | 7.4 |
| 1060 | Nom_1060 | Prenom_1060 | Service Client | 2019-03-02 | 7.4 |
| 1084 | Nom_1084 | Prenom_1084 | Informatique | 2019-02-16 | 7.4 |
| 1092 | Nom_1092 | Prenom_1092 | Service Client | 2019-02-17 | 7.4 |
| 1105 | Nom_1105 | Prenom_1105 | Service Client | 2019-02-25 | 7.4 |

_... 606 lignes supplémentaires non affichées (656 au total)._

_656 ligne(s) retournée(s)._

---

## Requête 6

```sql
SELECT
    d.nom_departement,
    COUNT(p.id_performance)      AS nb_evaluations,
    ROUND(AVG(p.score), 2)       AS score_moyen_trimestriel
FROM performances p
JOIN employes e ON e.id_employe = p.id_employe
JOIN departements d ON d.id_departement = e.departement_id
GROUP BY d.nom_departement
ORDER BY score_moyen_trimestriel DESC
```

| nom_departement | nb_evaluations | score_moyen_trimestriel |
|---|---|---|
| Opérations | 1800 | 74.87 |
| Service Client | 1632 | 74.72 |
| Data & Analytics | 1824 | 74.69 |
| Finance | 1668 | 74.59 |
| Ressources Humaines | 1968 | 74.52 |
| Juridique | 1932 | 74.49 |
| Ventes | 1908 | 74.42 |
| Direction Générale | 1560 | 74.41 |
| Informatique | 1908 | 74.22 |
| Marketing | 1800 | 73.83 |

_10 ligne(s) retournée(s)._

---

## Requête 7

```sql
WITH derniers_trimestres AS (
    SELECT DISTINCT date_evaluation
    FROM performances
    ORDER BY date_evaluation DESC
    LIMIT 3
)
SELECT
    e.id_employe,
    e.nom,
    e.prenom,
    d.nom_departement,
    ROUND(AVG(p.score), 2) AS score_moyen_3_derniers_trimestres,
    COUNT(p.id_performance) AS nb_evaluations_prises_en_compte
FROM performances p
JOIN employes e ON e.id_employe = p.id_employe
JOIN departements d ON d.id_departement = e.departement_id
WHERE p.date_evaluation IN (SELECT date_evaluation FROM derniers_trimestres)
GROUP BY e.id_employe
ORDER BY score_moyen_3_derniers_trimestres DESC
LIMIT 10
```

| id_employe | nom | prenom | nom_departement | score_moyen_3_derniers_trimestres | nb_evaluations_prises_en_compte |
|---|---|---|---|---|---|
| 493 | Nom_493 | Prenom_493 | Direction Générale | 98.33 | 3 |
| 1156 | Nom_1156 | Prenom_1156 | Ressources Humaines | 97.33 | 3 |
| 1009 | Nom_1009 | Prenom_1009 | Data & Analytics | 96.0 | 3 |
| 536 | Nom_536 | Prenom_536 | Ventes | 95.0 | 3 |
| 424 | Nom_424 | Prenom_424 | Opérations | 95.0 | 3 |
| 1366 | Nom_1366 | Prenom_1366 | Opérations | 94.67 | 3 |
| 852 | Nom_852 | Prenom_852 | Marketing | 94.67 | 3 |
| 549 | Nom_549 | Prenom_549 | Ventes | 94.67 | 3 |
| 1490 | Nom_1490 | Prenom_1490 | Marketing | 94.33 | 3 |
| 1466 | Nom_1466 | Prenom_1466 | Direction Générale | 94.0 | 3 |

_10 ligne(s) retournée(s)._

---

## Requête 8

```sql
SELECT
    e.id_employe,
    e.nom,
    e.prenom,
    d.nom_departement,
    ROUND(AVG(p.score), 2) AS score_moyen
FROM performances p
JOIN employes e ON e.id_employe = p.id_employe
JOIN departements d ON d.id_departement = e.departement_id
GROUP BY e.id_employe
ORDER BY score_moyen ASC
LIMIT 10
```

| id_employe | nom | prenom | nom_departement | score_moyen |
|---|---|---|---|---|
| 1309 | Nom_1309 | Prenom_1309 | Informatique | 59.42 |
| 582 | Nom_582 | Prenom_582 | Informatique | 62.0 |
| 1001 | Nom_1001 | Prenom_1001 | Service Client | 63.17 |
| 31 | Nom_31 | Prenom_31 | Ventes | 63.25 |
| 1425 | Nom_1425 | Prenom_1425 | Marketing | 63.25 |
| 1445 | Nom_1445 | Prenom_1445 | Ventes | 63.33 |
| 39 | Nom_39 | Prenom_39 | Opérations | 63.83 |
| 141 | Nom_141 | Prenom_141 | Informatique | 63.92 |
| 366 | Nom_366 | Prenom_366 | Service Client | 63.92 |
| 985 | Nom_985 | Prenom_985 | Marketing | 64.08 |

_10 ligne(s) retournée(s)._

---

## Requête 9

```sql
SELECT
    strftime('%Y', date_embauche)                                          AS cohorte_embauche,
    COUNT(*)                                                               AS effectif_cohorte,
    SUM(CASE WHEN date_depart IS NULL THEN 1 ELSE 0 END)                   AS toujours_actifs,
    COUNT(*) - SUM(CASE WHEN date_depart IS NULL THEN 1 ELSE 0 END)        AS partis,
    ROUND(100.0 * SUM(CASE WHEN date_depart IS NULL THEN 1 ELSE 0 END) / COUNT(*), 2) AS taux_retention_pct
FROM employes
GROUP BY cohorte_embauche
ORDER BY cohorte_embauche
```

| cohorte_embauche | effectif_cohorte | toujours_actifs | partis | taux_retention_pct |
|---|---|---|---|---|
| 2019 | 280 | 245 | 35 | 87.5 |
| 2020 | 288 | 246 | 42 | 85.42 |
| 2021 | 331 | 293 | 38 | 88.52 |
| 2022 | 317 | 271 | 46 | 85.49 |
| 2023 | 284 | 245 | 39 | 86.27 |

_5 ligne(s) retournée(s)._

---

## Requête 10

**Contexte :** Bonus : tendance de recrutement par annee et departement

```sql
SELECT
    d.nom_departement,
    COUNT(*) AS nb_recrutements_total
FROM employes e
JOIN departements d ON d.id_departement = e.departement_id
GROUP BY d.nom_departement
ORDER BY nb_recrutements_total DESC
```

| nom_departement | nb_recrutements_total |
|---|---|
| Ressources Humaines | 164 |
| Juridique | 161 |
| Ventes | 159 |
| Informatique | 159 |
| Data & Analytics | 152 |
| Opérations | 150 |
| Marketing | 150 |
| Finance | 139 |
| Service Client | 136 |
| Direction Générale | 130 |

_10 ligne(s) retournée(s)._

---

## Requête 11

**Contexte :** Bonus : tendance de recrutement par annee et departement

```sql
SELECT
    d.nom_departement,
    strftime('%Y', e.date_embauche) AS annee_embauche,
    COUNT(*) AS nb_recrutements
FROM employes e
JOIN departements d ON d.id_departement = e.departement_id
GROUP BY d.nom_departement, annee_embauche
ORDER BY d.nom_departement, annee_embauche
```

| nom_departement | annee_embauche | nb_recrutements |
|---|---|---|
| Data & Analytics | 2019 | 23 |
| Data & Analytics | 2020 | 42 |
| Data & Analytics | 2021 | 34 |
| Data & Analytics | 2022 | 21 |
| Data & Analytics | 2023 | 32 |
| Direction Générale | 2019 | 23 |
| Direction Générale | 2020 | 26 |
| Direction Générale | 2021 | 30 |
| Direction Générale | 2022 | 24 |
| Direction Générale | 2023 | 27 |
| Finance | 2019 | 26 |
| Finance | 2020 | 28 |
| Finance | 2021 | 29 |
| Finance | 2022 | 30 |
| Finance | 2023 | 26 |
| Informatique | 2019 | 26 |
| Informatique | 2020 | 25 |
| Informatique | 2021 | 36 |
| Informatique | 2022 | 39 |
| Informatique | 2023 | 33 |
| Juridique | 2019 | 24 |
| Juridique | 2020 | 35 |
| Juridique | 2021 | 45 |
| Juridique | 2022 | 29 |
| Juridique | 2023 | 28 |
| Marketing | 2019 | 27 |
| Marketing | 2020 | 23 |
| Marketing | 2021 | 34 |
| Marketing | 2022 | 35 |
| Marketing | 2023 | 31 |
| Opérations | 2019 | 30 |
| Opérations | 2020 | 29 |
| Opérations | 2021 | 26 |
| Opérations | 2022 | 32 |
| Opérations | 2023 | 33 |
| Ressources Humaines | 2019 | 47 |
| Ressources Humaines | 2020 | 22 |
| Ressources Humaines | 2021 | 37 |
| Ressources Humaines | 2022 | 34 |
| Ressources Humaines | 2023 | 24 |
| Service Client | 2019 | 23 |
| Service Client | 2020 | 23 |
| Service Client | 2021 | 31 |
| Service Client | 2022 | 36 |
| Service Client | 2023 | 23 |
| Ventes | 2019 | 31 |
| Ventes | 2020 | 35 |
| Ventes | 2021 | 29 |
| Ventes | 2022 | 37 |
| Ventes | 2023 | 27 |

_50 ligne(s) retournée(s)._

---

## Requête 12

```sql
SELECT
    type_depart,
    COUNT(*) AS nb_departs,
    ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM turnover), 2) AS pourcentage
FROM turnover
GROUP BY type_depart
ORDER BY nb_departs DESC
```

| type_depart | nb_departs | pourcentage |
|---|---|---|
| involontaire | 101 | 50.5 |
| volontaire | 99 | 49.5 |

_2 ligne(s) retournée(s)._

---

## Requête 13

```sql
SELECT
    poste,
    tranche_anciennete,
    COUNT(*) AS nb_employes
FROM (
    SELECT
        poste,
        CASE
            WHEN (julianday('2026-07-19') - julianday(date_embauche)) / 365.25 < 1 THEN '1. < 1 an'
            WHEN (julianday('2026-07-19') - julianday(date_embauche)) / 365.25 < 3 THEN '2. 1-3 ans'
            WHEN (julianday('2026-07-19') - julianday(date_embauche)) / 365.25 < 5 THEN '3. 3-5 ans'
            ELSE '4. 5 ans et +'
        END AS tranche_anciennete
    FROM employes
    WHERE date_depart IS NULL
)
GROUP BY poste, tranche_anciennete
ORDER BY poste, tranche_anciennete
```

| poste | tranche_anciennete | nb_employes |
|---|---|---|
| Analyste | 2. 1-3 ans | 24 |
| Analyste | 3. 3-5 ans | 101 |
| Analyste | 4. 5 ans et + | 134 |
| Developpeur | 2. 1-3 ans | 21 |
| Developpeur | 3. 3-5 ans | 119 |
| Developpeur | 4. 5 ans et + | 134 |
| Finance | 2. 1-3 ans | 24 |
| Finance | 3. 3-5 ans | 118 |
| Finance | 4. 5 ans et + | 133 |
| Manager | 2. 1-3 ans | 20 |
| Manager | 3. 3-5 ans | 95 |
| Manager | 4. 5 ans et + | 115 |
| RH | 2. 1-3 ans | 18 |
| RH | 3. 3-5 ans | 104 |
| RH | 4. 5 ans et + | 140 |

_15 ligne(s) retournée(s)._

---

## Requête 14

```sql
SELECT
    e.id_employe,
    e.nom,
    e.prenom,
    d.nom_departement
FROM employes e
JOIN departements d ON d.id_departement = e.departement_id
WHERE e.date_depart IS NULL
  AND e.id_employe NOT IN (
        SELECT id_employe FROM performances WHERE strftime('%Y', date_evaluation) = '2024'
  )
ORDER BY d.nom_departement, e.nom
```

| id_employe | nom | prenom | nom_departement |
|---|---|---|---|

_0 ligne(s) retournée(s)._

---

## Requête 15

**Contexte :** Bonus : repartition du nombre d'employes par categorie

```sql
SELECT
    e.id_employe,
    e.nom,
    e.prenom,
    d.nom_departement,
    ROUND(AVG(p.score), 2) AS score_moyen,
    CASE
        WHEN AVG(p.score) < 73 THEN 'Faible'
        WHEN AVG(p.score) < 77 THEN 'Moyen'
        ELSE 'Eleve'
    END AS categorie_performance
FROM performances p
JOIN employes e ON e.id_employe = p.id_employe
JOIN departements d ON d.id_departement = e.departement_id
GROUP BY e.id_employe
ORDER BY score_moyen DESC
```

| id_employe | nom | prenom | nom_departement | score_moyen | categorie_performance |
|---|---|---|---|---|---|
| 1480 | Nom_1480 | Prenom_1480 | Ressources Humaines | 87.83 | Eleve |
| 776 | Nom_776 | Prenom_776 | Juridique | 87.33 | Eleve |
| 763 | Nom_763 | Prenom_763 | Data & Analytics | 87.25 | Eleve |
| 610 | Nom_610 | Prenom_610 | Finance | 86.5 | Eleve |
| 327 | Nom_327 | Prenom_327 | Data & Analytics | 86.33 | Eleve |
| 1009 | Nom_1009 | Prenom_1009 | Data & Analytics | 85.58 | Eleve |
| 1267 | Nom_1267 | Prenom_1267 | Opérations | 84.58 | Eleve |
| 685 | Nom_685 | Prenom_685 | Ressources Humaines | 84.5 | Eleve |
| 775 | Nom_775 | Prenom_775 | Informatique | 84.42 | Eleve |
| 227 | Nom_227 | Prenom_227 | Informatique | 84.25 | Eleve |
| 554 | Nom_554 | Prenom_554 | Ventes | 84.08 | Eleve |
| 1181 | Nom_1181 | Prenom_1181 | Ressources Humaines | 84.0 | Eleve |
| 380 | Nom_380 | Prenom_380 | Data & Analytics | 84.0 | Eleve |
| 1052 | Nom_1052 | Prenom_1052 | Service Client | 83.92 | Eleve |
| 1061 | Nom_1061 | Prenom_1061 | Direction Générale | 83.83 | Eleve |
| 1080 | Nom_1080 | Prenom_1080 | Opérations | 83.75 | Eleve |
| 758 | Nom_758 | Prenom_758 | Ressources Humaines | 83.75 | Eleve |
| 814 | Nom_814 | Prenom_814 | Marketing | 83.67 | Eleve |
| 844 | Nom_844 | Prenom_844 | Ventes | 83.58 | Eleve |
| 238 | Nom_238 | Prenom_238 | Marketing | 83.58 | Eleve |
| 335 | Nom_335 | Prenom_335 | Ressources Humaines | 83.5 | Eleve |
| 188 | Nom_188 | Prenom_188 | Ventes | 83.5 | Eleve |
| 940 | Nom_940 | Prenom_940 | Finance | 83.33 | Eleve |
| 1273 | Nom_1273 | Prenom_1273 | Direction Générale | 83.25 | Eleve |
| 546 | Nom_546 | Prenom_546 | Ressources Humaines | 83.25 | Eleve |
| 1429 | Nom_1429 | Prenom_1429 | Direction Générale | 83.17 | Eleve |
| 968 | Nom_968 | Prenom_968 | Direction Générale | 83.17 | Eleve |
| 556 | Nom_556 | Prenom_556 | Ventes | 83.0 | Eleve |
| 203 | Nom_203 | Prenom_203 | Ventes | 83.0 | Eleve |
| 896 | Nom_896 | Prenom_896 | Juridique | 82.92 | Eleve |
| 932 | Nom_932 | Prenom_932 | Ventes | 82.83 | Eleve |
| 1402 | Nom_1402 | Prenom_1402 | Opérations | 82.67 | Eleve |
| 988 | Nom_988 | Prenom_988 | Opérations | 82.67 | Eleve |
| 581 | Nom_581 | Prenom_581 | Ressources Humaines | 82.67 | Eleve |
| 1299 | Nom_1299 | Prenom_1299 | Direction Générale | 82.58 | Eleve |
| 955 | Nom_955 | Prenom_955 | Ventes | 82.58 | Eleve |
| 352 | Nom_352 | Prenom_352 | Informatique | 82.58 | Eleve |
| 297 | Nom_297 | Prenom_297 | Service Client | 82.58 | Eleve |
| 1282 | Nom_1282 | Prenom_1282 | Finance | 82.5 | Eleve |
| 747 | Nom_747 | Prenom_747 | Ressources Humaines | 82.5 | Eleve |
| 549 | Nom_549 | Prenom_549 | Ventes | 82.5 | Eleve |
| 287 | Nom_287 | Prenom_287 | Ventes | 82.5 | Eleve |
| 13 | Nom_13 | Prenom_13 | Ressources Humaines | 82.5 | Eleve |
| 1319 | Nom_1319 | Prenom_1319 | Ventes | 82.42 | Eleve |
| 1248 | Nom_1248 | Prenom_1248 | Ressources Humaines | 82.42 | Eleve |
| 365 | Nom_365 | Prenom_365 | Direction Générale | 82.42 | Eleve |
| 1294 | Nom_1294 | Prenom_1294 | Finance | 82.25 | Eleve |
| 1162 | Nom_1162 | Prenom_1162 | Ventes | 82.25 | Eleve |
| 936 | Nom_936 | Prenom_936 | Ventes | 82.25 | Eleve |
| 724 | Nom_724 | Prenom_724 | Juridique | 82.25 | Eleve |

_... 1450 lignes supplémentaires non affichées (1500 au total)._

_1500 ligne(s) retournée(s)._

---

## Requête 16

**Contexte :** Bonus : repartition du nombre d'employes par categorie

```sql
SELECT categorie_performance, COUNT(*) AS nb_employes FROM (
    SELECT
        e.id_employe,
        CASE
            WHEN AVG(p.score) < 73 THEN 'Faible'
            WHEN AVG(p.score) < 77 THEN 'Moyen'
            ELSE 'Eleve'
        END AS categorie_performance
    FROM performances p
    JOIN employes e ON e.id_employe = p.id_employe
    GROUP BY e.id_employe
)
GROUP BY categorie_performance
```

| categorie_performance | nb_employes |
|---|---|
| Eleve | 433 |
| Faible | 528 |
| Moyen | 539 |

_3 ligne(s) retournée(s)._

---

## Requête 17

**Contexte :** 15a. KPIs par departement Note : la jointure avec performances demultiplie les lignes par employe (12 evals/employe) ; on utilise donc COUNT(DISTINCT ... id_employe) plutot que SUM/COUNT bruts pour eviter de gonfler les effectifs par ce facteur 12. 15b. KPIs par cohorte d'embauche

```sql
SELECT
    d.nom_departement,
    COUNT(DISTINCT e.id_employe)                                                       AS effectif_historique,
    COUNT(DISTINCT CASE WHEN e.date_depart IS NULL THEN e.id_employe END)               AS effectif_actif,
    ROUND(AVG(CASE WHEN e.date_depart IS NULL THEN e.salaire END), 2)                   AS salaire_moyen_actifs,
    ROUND(AVG(p.score), 2)                                                             AS score_moyen,
    COUNT(DISTINCT t.id_depart)                                                         AS nb_departs,
    ROUND(100.0 * COUNT(DISTINCT t.id_depart) / COUNT(DISTINCT e.id_employe), 2)        AS taux_turnover_pct
FROM employes e
JOIN departements d ON d.id_departement = e.departement_id
LEFT JOIN performances p ON p.id_employe = e.id_employe
LEFT JOIN turnover t ON t.id_employe = e.id_employe
GROUP BY d.nom_departement
ORDER BY d.nom_departement
```

| nom_departement | effectif_historique | effectif_actif | salaire_moyen_actifs | score_moyen | nb_departs | taux_turnover_pct |
|---|---|---|---|---|---|---|
| Data & Analytics | 152 | 131 | 2753.31 | 74.69 | 21 | 13.82 |
| Direction Générale | 130 | 107 | 3085.92 | 74.41 | 23 | 17.69 |
| Finance | 139 | 123 | 3113.02 | 74.59 | 16 | 11.51 |
| Informatique | 159 | 136 | 2951.36 | 74.22 | 23 | 14.47 |
| Juridique | 161 | 137 | 3005.56 | 74.49 | 24 | 14.91 |
| Marketing | 150 | 130 | 2691.44 | 73.83 | 20 | 13.33 |
| Opérations | 150 | 127 | 2711.28 | 74.87 | 23 | 15.33 |
| Ressources Humaines | 164 | 146 | 2884.09 | 74.52 | 18 | 10.98 |
| Service Client | 136 | 120 | 3046.28 | 74.72 | 16 | 11.76 |
| Ventes | 159 | 143 | 2926.64 | 74.42 | 16 | 10.06 |

_10 ligne(s) retournée(s)._

---

## Requête 18

**Contexte :** 15a. KPIs par departement Note : la jointure avec performances demultiplie les lignes par employe (12 evals/employe) ; on utilise donc COUNT(DISTINCT ... id_employe) plutot que SUM/COUNT bruts pour eviter de gonfler les effectifs par ce facteur 12. 15b. KPIs par cohorte d'embauche

```sql
SELECT
    strftime('%Y', e.date_embauche)                                                          AS cohorte_embauche,
    COUNT(DISTINCT e.id_employe)                                                              AS effectif_cohorte,
    ROUND(100.0 * COUNT(DISTINCT CASE WHEN e.date_depart IS NULL THEN e.id_employe END)
                 / COUNT(DISTINCT e.id_employe), 2)                                           AS taux_retention_pct,
    ROUND(AVG(CASE WHEN e.date_depart IS NULL THEN e.salaire END), 2)                        AS salaire_moyen_actifs,
    ROUND(AVG(p.score), 2)                                                                   AS score_moyen
FROM employes e
LEFT JOIN performances p ON p.id_employe = e.id_employe
GROUP BY cohorte_embauche
ORDER BY cohorte_embauche
```

| cohorte_embauche | effectif_cohorte | taux_retention_pct | salaire_moyen_actifs | score_moyen |
|---|---|---|---|---|
| 2019 | 280 | 87.5 | 2850.82 | 74.29 |
| 2020 | 288 | 85.42 | 3028.71 | 74.14 |
| 2021 | 331 | 88.52 | 2843.13 | 74.39 |
| 2022 | 317 | 85.49 | 2861.93 | 75.0 |
| 2023 | 284 | 86.27 | 2996.54 | 74.5 |

_5 ligne(s) retournée(s)._

---

