# Insights RH – DataLendo
### Synthèse des résultats et recommandations

**Date de l'analyse :** 19/07/2026
**Périmètre :** 1 500 employés (actifs + historiques), 10 départements, 18 000 évaluations trimestrielles (2022-2024), 200 départs enregistrés.

---

## 1. Résumé exécutif

L'effectif actif de DataLendo s'élève à **1 300 employés**, réparti sur 10 départements dont les tailles vont de 107 (Direction Générale) à 146 (Ressources Humaines) actifs. Le turnover global (historique) tourne autour de **13-14 %**, avec une **Direction Générale nettement au-dessus de la moyenne (17,7 %)** — signal à traiter en priorité. La performance moyenne est stable et homogène entre départements (~74/100), mais l'analyse par employé révèle un tiers de l'effectif (528 personnes) en catégorie "Faible" performance, à comparer avec un tiers en "Élevé" (433) — une distribution qui mérite un vrai plan d'action managérial plutôt qu'un simple constat statistique. Aucun employé actif n'est en défaut de feedback sur l'année la plus récente couverte par les données (2024), ce qui est positif pour le processus d'évaluation.

---

## 2. Effectifs et turnover

| Indicateur | Valeur |
|---|---|
| Employés actuellement actifs (Q1) | **1 300** |
| Départs sur les 12 derniers mois (Q2, fenêtre 19/07/2025 → 19/07/2026) | **24** |
| Total de départs enregistrés (historique) | 200 |
| Répartition volontaire / involontaire (Q11) | 49,5 % volontaire (99) / 50,5 % involontaire (101) |

**Turnover par département (Q3)** – nombre de départs rapporté à l'effectif total ayant appartenu au département (actifs + partis) :

| Département | Effectif historique | Départs | Taux de turnover |
|---|---|---|---|
| Direction Générale | 130 | 23 | **17,69 %** |
| Opérations | 150 | 23 | 15,33 % |
| Juridique | 161 | 24 | 14,91 % |
| Informatique | 159 | 23 | 14,47 % |
| Data & Analytics | 152 | 21 | 13,82 % |
| Marketing | 150 | 20 | 13,33 % |
| Service Client | 136 | 16 | 11,76 % |
| Finance | 139 | 16 | 11,51 % |
| Ressources Humaines | 164 | 18 | 10,98 % |
| Ventes | 159 | 16 | **10,06 %** |

**Lecture :** l'écart entre le département le plus touché (Direction Générale, 17,7 %) et le moins touché (Ventes, 10,1 %) est de près de 8 points. La proportion quasi égale de départs volontaires/involontaires (50/50) suggère que la moitié du turnover est subie par l'entreprise (fin de contrat, licenciement, non-renouvellement) plutôt que choisie. Le fichier `turnover.csv` ne renseigne que la nature du départ (`type_depart`), sans motif détaillé (ex. "meilleure offre", "restructuration") — un champ à ajouter en collecte pour affiner ce diagnostic.

---

## 3. Rémunération

**Salaire moyen par département, employés actifs (Q4) :**

| Département | Effectif actif | Salaire moyen | Min | Max |
|---|---|---|---|---|
| Finance | 123 | **3 113 €** | 915 | 4 935 |
| Direction Générale | 107 | 3 086 € | 811 | 4 980 |
| Service Client | 120 | 3 046 € | 955 | 4 938 |
| Juridique | 137 | 3 006 € | 875 | 4 988 |
| Informatique | 136 | 2 951 € | 802 | 4 999 |
| Ventes | 143 | 2 927 € | 818 | 4 980 |
| Ressources Humaines | 146 | 2 884 € | 926 | 4 982 |
| Data & Analytics | 131 | 2 753 € | 834 | 4 998 |
| Opérations | 127 | 2 711 € | 816 | 4 931 |
| Marketing | 130 | **2 691 €** | 818 | 4 906 |

**Lecture :** écart de ~420 € (15 %) entre Finance (le mieux rémunéré) et Marketing (le moins bien rémunéré). Les fourchettes min/max sont très larges dans tous les départements (souvent 800 à 5 000 €), ce qui traduit une forte dispersion interne — probablement liée au poste (Analyste, Manager, RH, Finance, Développeur) plus qu'au département. Une analyse croisée poste × département serait utile pour vérifier l'équité salariale à poste égal.

---

## 4. Ancienneté et rétention

- **656 employés actifs** ont plus de 5 ans d'ancienneté (Q5), soit **~50 % de l'effectif actif** — signe d'une base de collaborateurs expérimentés conséquente.
- **Distribution des postes par ancienneté (Q12)**, sur les actifs : toutes les fonctions (Analyste, Développeur, Finance, Manager, RH) suivent la même tendance — une minorité de moins de 3 ans (~20 personnes/poste), et une majorité au-delà de 3 ans, avec la tranche "5 ans et +" la plus fournie partout (entre 115 et 140 personnes selon le poste). Le renouvellement des postes est donc globalement lent et homogène.

**Rétention par cohorte d'embauche (Q9) :**

| Cohorte | Effectif | Toujours actifs | Partis | Taux de rétention |
|---|---|---|---|---|
| 2019 | 280 | 245 | 35 | 87,50 % |
| 2020 | 288 | 246 | 42 | 85,42 % |
| 2021 | 331 | 293 | 38 | **88,52 %** |
| 2022 | 317 | 271 | 46 | 85,49 % |
| 2023 | 284 | 245 | 39 | 86,27 % |

**Lecture :** la rétention est stable dans le temps (85-89 %), sans dégradation nette sur les cohortes les plus récentes — un point rassurant qui indique que le problème de turnover (section 2) est plus lié au département/à la fonction qu'à l'ancienneté d'entrée.

---

## 5. Performance

**Performance moyenne trimestrielle par département (Q6)** — écart très resserré, de 73,8 (Marketing) à 74,9 (Opérations) sur 100 : les départements sont globalement homogènes en performance, le classement n'est pas un signal fort en soi (moins de 1,5 point d'écart).

**Top 10 des 3 derniers trimestres (Q7)** — menés par Nom_493 (Direction Générale, 98,3), Nom_1156 (RH, 97,3) et Nom_1009 (Data & Analytics, 96,0). Liste complète disponible dans `output/resultats_requetes.md` (Requête 7) et `sql/01_analyse_rh_datalendo.sql`.

**Bottom 10 (Q8)** — le score le plus bas est Nom_1309 (Informatique, 59,4), suivi de Nom_582 (Informatique, 62,0). À noter : Informatique concentre 2 des 3 scores les plus faibles de l'entreprise.

**Segmentation par niveau de performance (Q14), sur l'ensemble des 1 500 employés (seuils basés sur les terciles de la distribution : <73 Faible, 73-77 Moyen, ≥77 Élevé) :**

| Catégorie | Nombre d'employés | % |
|---|---|---|
| Faible | 528 | 35,2 % |
| Moyen | 539 | 35,9 % |
| Élevé | 433 | 28,9 % |

**Lecture :** la segmentation est volontairement calibrée pour produire des groupes de taille comparable (méthode par tercile) — elle sert à prioriser l'accompagnement managérial, pas à indiquer une crise de performance généralisée (le score moyen réel varie de 59 à 88 sur 100, une fourchette resserrée).

---

## 6. Recrutement

**Recrutements historiques totaux par département (Q10) :**

Ressources Humaines (164) > Juridique (161) > Ventes (159) = Informatique (159) > Data & Analytics (152) > Opérations (150) = Marketing (150) > Finance (139) > Service Client (136) > Direction Générale (130).

La tendance annuelle (2019-2023) ne montre pas de département en forte accélération ou décélération : les volumes de recrutement par département et par année oscillent entre 18 et 47 embauches/an sans tendance directionnelle claire (détail dans `output/resultats_requetes.md`, Requête 11).

---

## 7. Feedback

**Employés actifs sans feedback en 2024 (Q13) : 0.**

Tous les employés actifs ont reçu au moins une évaluation en 2024 (dernière année couverte par les données de performance). Le processus d'évaluation trimestriel semble donc appliqué de façon systématique, sans angle mort détecté sur le périmètre analysé.

---

## 8. Tableau de bord KPI

### Par département (Q15a)

| Département | Effectif actif | Salaire moyen | Score moyen | Taux turnover |
|---|---|---|---|---|
| Data & Analytics | 131 | 2 753 € | 74,69 | 13,82 % |
| Direction Générale | 107 | 3 086 € | 74,41 | 17,69 % |
| Finance | 123 | 3 113 € | 74,59 | 11,51 % |
| Informatique | 136 | 2 951 € | 74,22 | 14,47 % |
| Juridique | 137 | 3 006 € | 74,49 | 14,91 % |
| Marketing | 130 | 2 691 € | 73,83 | 13,33 % |
| Opérations | 127 | 2 711 € | 74,87 | 15,33 % |
| Ressources Humaines | 146 | 2 884 € | 74,52 | 10,98 % |
| Service Client | 120 | 3 046 € | 74,72 | 11,76 % |
| Ventes | 143 | 2 927 € | 74,42 | 10,06 % |

### Par cohorte d'embauche (Q15b)

| Cohorte | Effectif | Taux rétention | Salaire moyen (actifs) | Score moyen |
|---|---|---|---|---|
| 2019 | 280 | 87,50 % | 2 851 € | 74,29 |
| 2020 | 288 | 85,42 % | 3 029 € | 74,14 |
| 2021 | 331 | 88,52 % | 2 843 € | 74,39 |
| 2022 | 317 | 85,49 % | 2 862 € | 75,00 |
| 2023 | 284 | 86,27 % | 2 997 € | 74,50 |

---

## 9. Recommandations RH

1. **Auditer le turnover de la Direction Générale (17,7 %)** en priorité : mettre en place un recueil systématique du motif de départ (actuellement absent des données, seul le type volontaire/involontaire est connu) et des entretiens de sortie pour distinguer départs choisis (mobilité, retraite) de départs subis.
2. **Investiguer la performance en Informatique** : le département concentre les scores individuels les plus bas (2 des 3 plus faibles de l'entreprise) malgré une performance moyenne dans la norme — un signe possible de forte hétérogénéité interne (quelques profils en difficulté plutôt qu'un problème d'équipe).
3. **Rééquilibrer les écarts salariaux inter-départements** (Finance à 3 113 € vs Marketing à 2 691 €, soit +15 %) via une revue de la grille salariale par poste, indépendamment du département.
4. **Mettre en place un accompagnement ciblé pour les 528 employés en catégorie "Faible" performance**, avec un focus managérial sur Informatique et les départements à turnover élevé (le désengagement precède souvent le départ).
5. **Capitaliser sur la stabilité de la rétention par cohorte (85-89 %)** : le sujet turnover n'est pas un problème d'intégration des nouvelles recrues, mais plutôt structurel à certains départements/postes — orienter les actions en conséquence plutôt que sur l'onboarding.
6. **Maintenir la discipline du cycle d'évaluation trimestriel** (0 employé actif sans feedback en 2024) : bonne pratique à documenter et à surveiller dans le temps.

---

## 10. Hypothèses et limites (à lire avec le README)

- Un employé est considéré **actif** si `date_depart IS NULL`. 36 lignes du fichier `employes.csv` portent une `date_depart` postérieure à la date de référence (19/07/2026) — traitées comme "Parti" par simplification ; voir README pour le détail de cette anomalie de données.
- Les données de performance s'arrêtent en 2024 : la question sur le feedback "cette année" a été interprétée comme portant sur 2024 (dernière année disponible), et non sur 2026.
- Les seuils de segmentation de performance (Faible/Moyen/Élevé) sont calibrés sur les terciles de la distribution réelle des scores moyens (1 500 employés), pas sur une échelle absolue métier — à recalibrer si l'entreprise a ses propres seuils RH.
- Le "salaire moyen par département" (Q4) est calculé sur les employés **actifs uniquement** ; les salaires des employés partis ne sont pas inclus dans cette moyenne.

Détail méthodologique complet : voir [README.md](README.md).
