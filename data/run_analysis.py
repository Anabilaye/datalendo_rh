import sqlite3
import os
import re

BASE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(BASE)
DB_PATH = os.path.join(BASE, "datalendo_rh.db")
SQL_PATH = os.path.join(ROOT, "sql", "01_analyse_rh_datalendo.sql")
OUT_PATH = os.path.join(ROOT, "output", "resultats_requetes.md")

conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()

with open(SQL_PATH, encoding="utf-8") as f:
    sql_text = f.read()

# Split into blocks by the "-- ---...---" separators, keep track of leading comment titles
blocks = re.split(r"\n(?=-- -{5,})", sql_text)

results = []
for block in blocks:
    block = block.strip()
    if not block:
        continue
    # extract title lines (comments) before first SQL statement
    lines = block.split("\n")
    title_lines = [l for l in lines if l.strip().startswith("--")]
    title = " ".join(l.strip("- ").strip() for l in title_lines if l.strip().strip("-").strip())
    # Extract SQL statements (non-comment lines), there may be multiple statements separated by ;
    sql_only = "\n".join(l for l in lines if not l.strip().startswith("--"))
    statements = [s.strip() for s in sql_only.split(";") if s.strip()]
    for stmt in statements:
        try:
            cur.execute(stmt)
            cols = [d[0] for d in cur.description] if cur.description else []
            rows = cur.fetchall()
            results.append((title, stmt, cols, rows))
        except Exception as e:
            results.append((title, stmt, ["ERREUR"], [(str(e),)]))

with open(OUT_PATH, "w", encoding="utf-8") as out:
    out.write("# Résultats bruts des 15 requêtes SQL - Projet RH DataLendo\n\n")
    out.write("_Fichier généré automatiquement en exécutant `sql/01_analyse_rh_datalendo.sql` sur `data/datalendo_rh.db`._\n\n")
    for i, (title, stmt, cols, rows) in enumerate(results, 1):
        out.write(f"## Requête {i}\n\n")
        if title:
            out.write(f"**Contexte :** {title}\n\n")
        out.write("```sql\n" + stmt.strip() + "\n```\n\n")
        if cols:
            out.write("| " + " | ".join(cols) + " |\n")
            out.write("|" + "---|" * len(cols) + "\n")
            for row in rows[:50]:
                out.write("| " + " | ".join("" if v is None else str(v) for v in row) + " |\n")
            if len(rows) > 50:
                out.write(f"\n_... {len(rows)-50} lignes supplémentaires non affichées ({len(rows)} au total)._\n")
        out.write(f"\n_{len(rows)} ligne(s) retournée(s)._\n\n---\n\n")

print(f"Résultats écrits dans {OUT_PATH}")
print(f"Nombre de requêtes exécutées : {len(results)}")
conn.close()
