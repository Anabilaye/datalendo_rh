-- ============================================================================
-- Projet RH Analytics - DataLendo
-- Schema de la base de donnees (SQLite)
-- ============================================================================

CREATE TABLE departements (
    id_departement  INTEGER PRIMARY KEY,
    nom_departement TEXT NOT NULL,
    manager         TEXT,
    budget          INTEGER
);

CREATE TABLE employes (
    id_employe      INTEGER PRIMARY KEY,
    nom             TEXT,
    prenom          TEXT,
    poste           TEXT,
    departement_id  INTEGER,
    date_embauche   TEXT,   -- format YYYY-MM-DD
    date_depart     TEXT,   -- NULL si l'employe est toujours actif
    salaire         INTEGER,
    FOREIGN KEY (departement_id) REFERENCES departements(id_departement)
);

CREATE TABLE performances (
    id_performance      INTEGER PRIMARY KEY,
    id_employe          INTEGER,
    date_evaluation     TEXT,   -- evaluation trimestrielle, format YYYY-MM-DD
    score               INTEGER,  -- 0-100
    objectifs_atteints  TEXT,     -- True / False
    FOREIGN KEY (id_employe) REFERENCES employes(id_employe)
);

CREATE TABLE turnover (
    id_depart    INTEGER PRIMARY KEY,
    id_employe   INTEGER,
    date_depart  TEXT,
    type_depart  TEXT,   -- volontaire / involontaire
    anciennete   INTEGER, -- anciennete en annees au moment du depart
    FOREIGN KEY (id_employe) REFERENCES employes(id_employe)
);
