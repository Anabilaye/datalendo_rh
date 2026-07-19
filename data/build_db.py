import sqlite3
import csv
import os

BASE = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE, "datalendo_rh.db")

if os.path.exists(DB_PATH):
    os.remove(DB_PATH)

conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()

cur.executescript("""
CREATE TABLE departements (
    id_departement INTEGER PRIMARY KEY,
    nom_departement TEXT,
    manager TEXT,
    budget INTEGER
);

CREATE TABLE employes (
    id_employe INTEGER PRIMARY KEY,
    nom TEXT,
    prenom TEXT,
    poste TEXT,
    departement_id INTEGER,
    date_embauche TEXT,
    date_depart TEXT,
    salaire INTEGER,
    FOREIGN KEY (departement_id) REFERENCES departements(id_departement)
);

CREATE TABLE performances (
    id_performance INTEGER PRIMARY KEY,
    id_employe INTEGER,
    date_evaluation TEXT,
    score INTEGER,
    objectifs_atteints TEXT,
    FOREIGN KEY (id_employe) REFERENCES employes(id_employe)
);

CREATE TABLE turnover (
    id_depart INTEGER PRIMARY KEY,
    id_employe INTEGER,
    date_depart TEXT,
    type_depart TEXT,
    anciennete INTEGER,
    FOREIGN KEY (id_employe) REFERENCES employes(id_employe)
);
""")

def load_csv(path, table, cols):
    with open(path, newline='', encoding='utf-8-sig') as f:
        reader = csv.DictReader(f)
        rows = []
        for r in reader:
            rows.append(tuple(r[c] if r[c] != '' else None for c in cols))
        placeholders = ",".join(["?"] * len(cols))
        cur.executemany(f"INSERT INTO {table} ({','.join(cols)}) VALUES ({placeholders})", rows)
        print(f"{table}: {len(rows)} lignes chargees")

load_csv(os.path.join(BASE, "departements.csv"), "departements",
          ["id_departement","nom_departement","manager","budget"])
load_csv(os.path.join(BASE, "employes.csv"), "employes",
          ["id_employe","nom","prenom","poste","departement_id","date_embauche","date_depart","salaire"])
load_csv(os.path.join(BASE, "performances.csv"), "performances",
          ["id_performance","id_employe","date_evaluation","score","objectifs_atteints"])
load_csv(os.path.join(BASE, "turnover.csv"), "turnover",
          ["id_depart","id_employe","date_depart","type_depart","anciennete"])

conn.commit()

# Data quality checks
print("\n--- Controles qualite ---")
cur.execute("SELECT COUNT(*) FROM employes")
print("Total employes:", cur.fetchone()[0])
cur.execute("SELECT COUNT(*) FROM employes WHERE date_depart IS NOT NULL")
print("Employes avec date_depart renseignee:", cur.fetchone()[0])
cur.execute("SELECT COUNT(*) FROM turnover")
print("Total lignes turnover:", cur.fetchone()[0])
cur.execute("SELECT COUNT(DISTINCT id_employe) FROM turnover")
print("Employes distincts dans turnover:", cur.fetchone()[0])
cur.execute("""
SELECT COUNT(*) FROM employes e
JOIN turnover t ON e.id_employe = t.id_employe
WHERE e.date_depart IS NULL
""")
print("Incoherences (dans turnover mais sans date_depart dans employes):", cur.fetchone()[0])
cur.execute("""
SELECT COUNT(*) FROM employes e
WHERE e.date_depart IS NOT NULL
AND e.id_employe NOT IN (SELECT id_employe FROM turnover)
""")
print("Incoherences (date_depart renseignee mais absent de turnover):", cur.fetchone()[0])
cur.execute("SELECT MIN(date_embauche), MAX(date_embauche) FROM employes")
print("Plage date_embauche:", cur.fetchone())
cur.execute("SELECT MIN(date_depart), MAX(date_depart) FROM employes WHERE date_depart IS NOT NULL")
print("Plage date_depart:", cur.fetchone())
cur.execute("SELECT MIN(date_evaluation), MAX(date_evaluation) FROM performances")
print("Plage date_evaluation:", cur.fetchone())
cur.execute("SELECT DISTINCT poste FROM employes")
print("Postes distincts:", [r[0] for r in cur.fetchall()])
cur.execute("SELECT DISTINCT type_depart FROM turnover")
print("Types depart distincts:", [r[0] for r in cur.fetchall()])

conn.close()
print("\nBase de donnees creee:", DB_PATH)
