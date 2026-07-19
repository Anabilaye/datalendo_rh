import sqlite3
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm

BASE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(BASE)
DB_PATH = os.path.join(BASE, "datalendo_rh.db")
CHART_DIR = os.path.join(ROOT, "output", "charts")
os.makedirs(CHART_DIR, exist_ok=True)

# ---- Palette (validated default palette, dataviz skill) ----
BLUE = "#2a78d6"
GREEN = "#008300"
MAGENTA = "#e87ba4"
YELLOW = "#eda100"
AQUA = "#1baf7a"
ORANGE = "#eb6834"
VIOLET = "#4a3aa7"
RED = "#e34948"

GOOD = "#0ca30c"
WARNING = "#fab219"
SERIOUS = "#ec835a"
CRITICAL = "#d03b3b"

INK_PRIMARY = "#0b0b0b"
INK_SECONDARY = "#52514e"
INK_MUTED = "#898781"
GRIDLINE = "#e1e0d9"
BASELINE = "#c3c2b7"
SURFACE = "#fcfcfb"

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Segoe UI", "Arial", "DejaVu Sans"],
    "text.color": INK_PRIMARY,
    "axes.edgecolor": BASELINE,
    "axes.labelcolor": INK_SECONDARY,
    "xtick.color": INK_MUTED,
    "ytick.color": INK_PRIMARY,
    "figure.facecolor": SURFACE,
    "axes.facecolor": SURFACE,
    "savefig.facecolor": SURFACE,
})

conn = sqlite3.connect(DB_PATH)
cur = conn.cursor()


def clean_axes(ax, hide_x=False):
    for spine in ["top", "right", "left"]:
        ax.spines[spine].set_visible(False)
    ax.spines["bottom"].set_color(BASELINE)
    if hide_x:
        ax.get_xaxis().set_visible(False)


def add_title(fig, title, subtitle=None):
    fig.suptitle(title, x=0.02, y=0.99, ha="left", fontsize=15, fontweight="bold",
                 color=INK_PRIMARY)
    if subtitle:
        fig.text(0.02, 0.935, subtitle, ha="left", fontsize=10, color=INK_SECONDARY)


# ============================================================================
# Chart 1 — Turnover par departement (bar horizontal, sequential blue,
# top outlier highlighted in critical red = emphasis form)
# ============================================================================
cur.execute("""
SELECT d.nom_departement,
       ROUND(100.0 * COUNT(t.id_depart) / COUNT(DISTINCT e.id_employe), 2) AS taux
FROM employes e
JOIN departements d ON d.id_departement = e.departement_id
LEFT JOIN turnover t ON t.id_employe = e.id_employe
GROUP BY d.nom_departement
ORDER BY taux ASC
""")
rows = cur.fetchall()
depts = [r[0] for r in rows]
vals = [r[1] for r in rows]
max_idx = vals.index(max(vals))

fig, ax = plt.subplots(figsize=(9, 5.2), dpi=200)
colors = [CRITICAL if i == max_idx else BLUE for i in range(len(vals))]
bars = ax.barh(depts, vals, color=colors, height=0.62, zorder=3)
for bar, v in zip(bars, vals):
    ax.text(v + 0.35, bar.get_y() + bar.get_height() / 2, f"{v:.1f} %",
            va="center", ha="left", fontsize=10.5, color=INK_PRIMARY, fontweight="medium")
ax.set_xlim(0, max(vals) * 1.18)
ax.xaxis.grid(True, color=GRIDLINE, linewidth=0.8, zorder=0)
ax.set_axisbelow(True)
clean_axes(ax, hide_x=True)
add_title(fig, "Taux de turnover par département",
          "Départs / effectif historique total (actifs + partis) — %")
plt.tight_layout(rect=[0, 0, 1, 0.88])
plt.savefig(os.path.join(CHART_DIR, "turnover_par_departement.png"), bbox_inches="tight")
plt.close()

# ============================================================================
# Chart 2 — Salaire moyen par departement (actifs)
# ============================================================================
cur.execute("""
SELECT d.nom_departement, ROUND(AVG(e.salaire),0)
FROM employes e JOIN departements d ON d.id_departement = e.departement_id
WHERE e.date_depart IS NULL
GROUP BY d.nom_departement
ORDER BY 2 ASC
""")
rows = cur.fetchall()
depts = [r[0] for r in rows]
vals = [r[1] for r in rows]

fig, ax = plt.subplots(figsize=(9, 5.2), dpi=200)
bars = ax.barh(depts, vals, color=BLUE, height=0.62, zorder=3)
for bar, v in zip(bars, vals):
    ax.text(v + 40, bar.get_y() + bar.get_height() / 2, f"{v:,.0f} €".replace(",", " "),
            va="center", ha="left", fontsize=10.5, color=INK_PRIMARY)
ax.set_xlim(0, max(vals) * 1.18)
ax.xaxis.grid(True, color=GRIDLINE, linewidth=0.8, zorder=0)
ax.set_axisbelow(True)
clean_axes(ax, hide_x=True)
add_title(fig, "Salaire moyen par département (employés actifs)")
plt.tight_layout(rect=[0, 0, 1, 0.90])
plt.savefig(os.path.join(CHART_DIR, "salaire_par_departement.png"), bbox_inches="tight")
plt.close()

# ============================================================================
# Chart 3 — Retention par cohorte (line chart)
# ============================================================================
cur.execute("""
SELECT strftime('%Y', date_embauche) AS cohorte,
       ROUND(100.0 * SUM(CASE WHEN date_depart IS NULL THEN 1 ELSE 0 END) / COUNT(*), 2)
FROM employes GROUP BY cohorte ORDER BY cohorte
""")
rows = cur.fetchall()
years = [r[0] for r in rows]
vals = [r[1] for r in rows]

fig, ax = plt.subplots(figsize=(9, 5.0), dpi=200)
ax.plot(years, vals, color=BLUE, linewidth=2.5, marker="o", markersize=8,
        markerfacecolor=BLUE, markeredgecolor=SURFACE, markeredgewidth=1.5, zorder=3)
for x, v in zip(years, vals):
    ax.annotate(f"{v:.1f} %", (x, v), textcoords="offset points", xytext=(0, 12),
                ha="center", fontsize=10.5, color=INK_PRIMARY, fontweight="medium")
ax.set_ylim(78, 93)
ax.yaxis.grid(True, color=GRIDLINE, linewidth=0.8, zorder=0)
ax.set_axisbelow(True)
clean_axes(ax)
add_title(fig, "Taux de rétention par cohorte d'embauche",
          "Part de la cohorte toujours active à date de référence (19/07/2026)")
plt.tight_layout(rect=[0, 0, 1, 0.87])
plt.savefig(os.path.join(CHART_DIR, "retention_par_cohorte.png"), bbox_inches="tight")
plt.close()

# ============================================================================
# Chart 4 — Segmentation performance (100% stacked horizontal bar, status colors)
# ============================================================================
cur.execute("""
SELECT categorie_performance, COUNT(*) FROM (
    SELECT e.id_employe,
        CASE WHEN AVG(p.score) < 73 THEN 'Faible'
             WHEN AVG(p.score) < 77 THEN 'Moyen'
             ELSE 'Eleve' END AS categorie_performance
    FROM performances p JOIN employes e ON e.id_employe = p.id_employe
    GROUP BY e.id_employe
) GROUP BY categorie_performance
""")
data = dict(cur.fetchall())
total = sum(data.values())
order = ["Faible", "Moyen", "Eleve"]
labels = {"Faible": "Faible", "Moyen": "Moyen", "Eleve": "Élevé"}
colors_map = {"Faible": SERIOUS, "Moyen": WARNING, "Eleve": GOOD}

fig, ax = plt.subplots(figsize=(9, 2.3), dpi=200)
left = 0
for cat in order:
    v = data[cat]
    pct = 100 * v / total
    ax.barh([0], [pct], left=left, color=colors_map[cat], height=0.55,
            edgecolor=SURFACE, linewidth=2, zorder=3)
    ax.text(left + pct / 2, 0, f"{labels[cat]}\n{v} ({pct:.1f} %)", va="center", ha="center",
            fontsize=11, color="white" if cat != "Moyen" else INK_PRIMARY, fontweight="bold")
    left += pct
ax.set_xlim(0, 100)
ax.set_ylim(-0.38, 0.38)
ax.axis("off")
add_title(fig, "Segmentation des employés par niveau de performance")
plt.tight_layout(rect=[0, 0, 1, 0.78])
plt.savefig(os.path.join(CHART_DIR, "segmentation_performance.png"), bbox_inches="tight")
plt.close()

# ============================================================================
# Chart 5 — Type de depart (100% stacked horizontal bar, categorical)
# ============================================================================
cur.execute("SELECT type_depart, COUNT(*) FROM turnover GROUP BY type_depart")
data = dict(cur.fetchall())
total = sum(data.values())
order = ["volontaire", "involontaire"]
labels = {"volontaire": "Volontaire", "involontaire": "Involontaire"}
colors_map = {"volontaire": BLUE, "involontaire": ORANGE}

fig, ax = plt.subplots(figsize=(9, 2.3), dpi=200)
left = 0
for cat in order:
    v = data[cat]
    pct = 100 * v / total
    ax.barh([0], [pct], left=left, color=colors_map[cat], height=0.55,
            edgecolor=SURFACE, linewidth=2, zorder=3)
    ax.text(left + pct / 2, 0, f"{labels[cat]}\n{v} ({pct:.1f} %)", va="center", ha="center",
            fontsize=11, color="white", fontweight="bold")
    left += pct
ax.set_xlim(0, 100)
ax.set_ylim(-0.38, 0.38)
ax.axis("off")
add_title(fig, "Répartition des départs : volontaire vs involontaire")
plt.tight_layout(rect=[0, 0, 1, 0.78])
plt.savefig(os.path.join(CHART_DIR, "type_depart.png"), bbox_inches="tight")
plt.close()

# ============================================================================
# Chart 6 — Recrutements totaux par departement
# ============================================================================
cur.execute("""
SELECT d.nom_departement, COUNT(*) FROM employes e
JOIN departements d ON d.id_departement = e.departement_id
GROUP BY d.nom_departement ORDER BY 2 ASC
""")
rows = cur.fetchall()
depts = [r[0] for r in rows]
vals = [r[1] for r in rows]

fig, ax = plt.subplots(figsize=(9, 5.2), dpi=200)
bars = ax.barh(depts, vals, color=BLUE, height=0.62, zorder=3)
for bar, v in zip(bars, vals):
    ax.text(v + 2, bar.get_y() + bar.get_height() / 2, f"{v}",
            va="center", ha="left", fontsize=10.5, color=INK_PRIMARY)
ax.set_xlim(0, max(vals) * 1.15)
ax.xaxis.grid(True, color=GRIDLINE, linewidth=0.8, zorder=0)
ax.set_axisbelow(True)
clean_axes(ax, hide_x=True)
add_title(fig, "Recrutements historiques totaux par département")
plt.tight_layout(rect=[0, 0, 1, 0.90])
plt.savefig(os.path.join(CHART_DIR, "recrutements_par_departement.png"), bbox_inches="tight")
plt.close()

# ============================================================================
# Chart 7 — Performance moyenne par departement (resserre, emphasis form)
# ============================================================================
cur.execute("""
SELECT d.nom_departement, ROUND(AVG(p.score),2) FROM performances p
JOIN employes e ON e.id_employe = p.id_employe
JOIN departements d ON d.id_departement = e.departement_id
GROUP BY d.nom_departement ORDER BY 2 ASC
""")
rows = cur.fetchall()
depts = [r[0] for r in rows]
vals = [r[1] for r in rows]
min_idx = vals.index(min(vals))
max_idx = vals.index(max(vals))

fig, ax = plt.subplots(figsize=(9, 5.2), dpi=200)
colors = [BLUE] * len(vals)
colors[min_idx] = SERIOUS
colors[max_idx] = GOOD
bars = ax.barh(depts, vals, color=colors, height=0.62, zorder=3)
for bar, v in zip(bars, vals):
    ax.text(v + 0.3, bar.get_y() + bar.get_height() / 2, f"{v:.1f}",
            va="center", ha="left", fontsize=10.5, color=INK_PRIMARY)
ax.set_xlim(70, max(vals) * 1.06)
ax.xaxis.grid(True, color=GRIDLINE, linewidth=0.8, zorder=0)
ax.set_axisbelow(True)
clean_axes(ax, hide_x=True)
add_title(fig, "Score de performance moyen par département",
          "Échelle 0-100 — écart resserré entre départements (moins de 1,5 point)")
plt.tight_layout(rect=[0, 0, 1, 0.87])
plt.savefig(os.path.join(CHART_DIR, "performance_par_departement.png"), bbox_inches="tight")
plt.close()

conn.close()
print("Graphiques generes dans", CHART_DIR)
for f in sorted(os.listdir(CHART_DIR)):
    print(" -", f)
