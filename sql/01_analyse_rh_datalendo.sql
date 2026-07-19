-- ============================================================================
-- Projet RH Analytics - DataLendo
-- 15 requetes SQL repondant aux questions business du service RH
-- Dialecte : SQLite (fonctions date : julianday, strftime, date)
-- Date de reference utilisee pour les calculs d'anciennete : 2026-07-19
-- ============================================================================


-- ----------------------------------------------------------------------------
-- Q1. Combien d'employes sont actuellement actifs ?
-- Hypothese : un employe est "actif" si date_depart est NULL.
-- ----------------------------------------------------------------------------
SELECT COUNT(*) AS nb_employes_actifs
FROM employes
WHERE date_depart IS NULL;


-- ----------------------------------------------------------------------------
-- Q2. Combien de departs avons-nous eu sur les 12 derniers mois ?
-- Fenetre : [2025-07-19 ; 2026-07-19]
-- ----------------------------------------------------------------------------
SELECT COUNT(*) AS nb_departs_12_derniers_mois
FROM turnover
WHERE date_depart BETWEEN date('2026-07-19', '-12 months') AND '2026-07-19';


-- ----------------------------------------------------------------------------
-- Q3. Quels departements ont le turnover le plus eleve ?
-- Taux de turnover = nb de departs / nb total d'employes ayant appartenu
-- au departement (actifs + partis), en %.
-- ----------------------------------------------------------------------------
SELECT
    d.nom_departement,
    COUNT(DISTINCT e.id_employe)                         AS effectif_historique,
    COUNT(t.id_depart)                                    AS nb_departs,
    ROUND(100.0 * COUNT(t.id_depart) / COUNT(DISTINCT e.id_employe), 2) AS taux_turnover_pct
FROM employes e
JOIN departements d ON d.id_departement = e.departement_id
LEFT JOIN turnover t ON t.id_employe = e.id_employe
GROUP BY d.nom_departement
ORDER BY taux_turnover_pct DESC;


-- ----------------------------------------------------------------------------
-- Q4. Quel est le salaire moyen par departement ?
-- Calcule sur les employes actuellement actifs (masse salariale courante).
-- ----------------------------------------------------------------------------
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
ORDER BY salaire_moyen DESC;


-- ----------------------------------------------------------------------------
-- Q5. Quels employes ont plus de 5 ans d'anciennete ?
-- Restreint aux employes actifs ; anciennete = date de reference - date_embauche.
-- ----------------------------------------------------------------------------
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
ORDER BY anciennete_annees DESC;


-- ----------------------------------------------------------------------------
-- Q6. Classez les departements par performance moyenne trimestrielle.
-- Moyenne de tous les scores d'evaluation trimestriels, par departement.
-- ----------------------------------------------------------------------------
SELECT
    d.nom_departement,
    COUNT(p.id_performance)      AS nb_evaluations,
    ROUND(AVG(p.score), 2)       AS score_moyen_trimestriel
FROM performances p
JOIN employes e ON e.id_employe = p.id_employe
JOIN departements d ON d.id_departement = e.departement_id
GROUP BY d.nom_departement
ORDER BY score_moyen_trimestriel DESC;


-- ----------------------------------------------------------------------------
-- Q7. Identifier les 10 meilleurs employes sur les 3 derniers trimestres.
-- Les 3 derniers trimestres = les 3 dates d'evaluation les plus recentes du jeu de donnees.
-- ----------------------------------------------------------------------------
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
LIMIT 10;


-- ----------------------------------------------------------------------------
-- Q8. Identifier les employes les moins performants et leur departement.
-- Base sur le score moyen toutes evaluations confondues (top 10 des plus faibles).
-- ----------------------------------------------------------------------------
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
LIMIT 10;


-- ----------------------------------------------------------------------------
-- Q9. Calculer la retention moyenne par cohorte d'embauche.
-- Cohorte = annee d'embauche. Retention = % de la cohorte toujours actif.
-- ----------------------------------------------------------------------------
SELECT
    strftime('%Y', date_embauche)                                          AS cohorte_embauche,
    COUNT(*)                                                               AS effectif_cohorte,
    SUM(CASE WHEN date_depart IS NULL THEN 1 ELSE 0 END)                   AS toujours_actifs,
    COUNT(*) - SUM(CASE WHEN date_depart IS NULL THEN 1 ELSE 0 END)        AS partis,
    ROUND(100.0 * SUM(CASE WHEN date_depart IS NULL THEN 1 ELSE 0 END) / COUNT(*), 2) AS taux_retention_pct
FROM employes
GROUP BY cohorte_embauche
ORDER BY cohorte_embauche;


-- ----------------------------------------------------------------------------
-- Q10. Quels departements recrutent le plus souvent ?
-- Nombre total d'embauches historiques par departement (actifs + partis).
-- ----------------------------------------------------------------------------
SELECT
    d.nom_departement,
    COUNT(*) AS nb_recrutements_total
FROM employes e
JOIN departements d ON d.id_departement = e.departement_id
GROUP BY d.nom_departement
ORDER BY nb_recrutements_total DESC;

-- Bonus : tendance de recrutement par annee et departement
SELECT
    d.nom_departement,
    strftime('%Y', e.date_embauche) AS annee_embauche,
    COUNT(*) AS nb_recrutements
FROM employes e
JOIN departements d ON d.id_departement = e.departement_id
GROUP BY d.nom_departement, annee_embauche
ORDER BY d.nom_departement, annee_embauche;


-- ----------------------------------------------------------------------------
-- Q11. Quelle proportion des departs est volontaire vs involontaire ?
-- ----------------------------------------------------------------------------
SELECT
    type_depart,
    COUNT(*) AS nb_departs,
    ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM turnover), 2) AS pourcentage
FROM turnover
GROUP BY type_depart
ORDER BY nb_departs DESC;


-- ----------------------------------------------------------------------------
-- Q12. Quelle est la distribution des postes par anciennete ?
-- Restreint aux employes actifs, tranches d'anciennete standard.
-- ----------------------------------------------------------------------------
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
ORDER BY poste, tranche_anciennete;


-- ----------------------------------------------------------------------------
-- Q13. Quels employes n'ont pas encore recu de feedback cette annee ?
-- Hypothese : les evaluations du jeu de donnees s'arretent en 2024 (aucune donnee
-- 2025/2026 disponible) -> "cette annee" = derniere annee couverte par les
-- donnees de performance (2024).
-- ----------------------------------------------------------------------------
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
ORDER BY d.nom_departement, e.nom;


-- ----------------------------------------------------------------------------
-- Q14. Segmentez les employes par niveau de performance : faible / moyen / eleve.
-- Seuils definis sur les terciles de la distribution des scores moyens
-- (p33 ~ 73, p67 ~ 76) : < 73 = Faible ; [73-77[ = Moyen ; >= 77 = Eleve.
-- ----------------------------------------------------------------------------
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
ORDER BY score_moyen DESC;

-- Bonus : repartition du nombre d'employes par categorie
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
GROUP BY categorie_performance;


-- ----------------------------------------------------------------------------
-- Q15. Generer un tableau resume avec KPIs par departement et par cohorte.
-- ----------------------------------------------------------------------------

-- 15a. KPIs par departement
-- Note : la jointure avec performances demultiplie les lignes par employe (12 evals/employe) ;
-- on utilise donc COUNT(DISTINCT ... id_employe) plutot que SUM/COUNT bruts pour eviter
-- de gonfler les effectifs par ce facteur 12.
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
ORDER BY d.nom_departement;

-- 15b. KPIs par cohorte d'embauche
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
ORDER BY cohorte_embauche;
