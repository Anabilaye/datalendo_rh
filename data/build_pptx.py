import os
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn

BASE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(BASE)
CHARTS = os.path.join(ROOT, "output", "charts")
OUT_PPTX = os.path.join(ROOT, "Presentation_RH_DataLendo.pptx")

# ---- Palette ----
NAVY = RGBColor(0x0D, 0x36, 0x6B)       # sequential blue step 700 - structural chrome
NAVY_DARK = RGBColor(0x08, 0x22, 0x45)
BLUE = RGBColor(0x2A, 0x78, 0xD6)
GREEN = RGBColor(0x00, 0x83, 0x00)
ORANGE = RGBColor(0xEB, 0x68, 0x34)
RED = RGBColor(0xE3, 0x49, 0x48)
GOOD = RGBColor(0x0C, 0xA3, 0x0C)
WARNING = RGBColor(0xFA, 0xB2, 0x19)
SERIOUS = RGBColor(0xEC, 0x83, 0x5A)
CRITICAL = RGBColor(0xD0, 0x3B, 0x3B)

INK = RGBColor(0x0B, 0x0B, 0x0B)
INK_SEC = RGBColor(0x52, 0x51, 0x4E)
MUTED = RGBColor(0x89, 0x87, 0x81)
GRIDLINE = RGBColor(0xE1, 0xE0, 0xD9)
SURFACE = RGBColor(0xFC, 0xFC, 0xFB)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)

FONT = "Segoe UI"

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]

SW, SH = 13.333, 7.5


def add_slide():
    return prs.slides.add_slide(BLANK)


def set_bg(slide, color):
    bg = slide.background
    bg.fill.solid()
    bg.fill.fore_color.rgb = color


def strip_style(shape):
    el = shape._element
    style = el.find(qn("p:style"))
    if style is not None:
        el.remove(style)


def add_rect(slide, x, y, w, h, color, line=False):
    shp = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    shp.fill.solid()
    shp.fill.fore_color.rgb = color
    if line:
        shp.line.color.rgb = color
        shp.line.width = Pt(0.5)
    else:
        shp.line.fill.background()
    shp.shadow.inherit = False
    strip_style(shp)
    return shp


def add_text(slide, x, y, w, h, text, size=18, color=INK, bold=False, italic=False,
             align=PP_ALIGN.LEFT, font=FONT, anchor=MSO_ANCHOR.TOP, line_spacing=1.0,
             wrap=True):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = wrap
    tf.vertical_anchor = anchor
    tf.margin_left = 0
    tf.margin_right = 0
    tf.margin_top = 0
    tf.margin_bottom = 0
    lines = text.split("\n")
    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = line
        p.alignment = align
        p.line_spacing = line_spacing
        for run in p.runs:
            run.font.size = Pt(size)
            run.font.color.rgb = color
            run.font.bold = bold
            run.font.italic = italic
            run.font.name = font
    return tb


def add_bullets(slide, x, y, w, h, items, size=15, color=INK, font=FONT,
                 bullet_color=BLUE, space_after=10, bold_lead=None):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = 0
    tf.margin_right = 0
    tf.margin_top = 0
    tf.margin_bottom = 0
    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(space_after)
        p.line_spacing = 1.08
        pPr = p._p.get_or_add_pPr()
        pPr.set("marL", str(Inches(0.28)))
        pPr.set("indent", str(-Inches(0.28)))
        run_bullet = p.add_run()
        run_bullet.text = "▸  "
        run_bullet.font.size = Pt(size)
        run_bullet.font.color.rgb = bullet_color
        run_bullet.font.bold = True
        run_bullet.font.name = font
        run = p.add_run()
        run.text = item
        run.font.size = Pt(size)
        run.font.color.rgb = color
        run.font.name = font
    return tb


def header(slide, kicker, title, num, total=14):
    add_rect(slide, 0, 0, SW, 1.05, NAVY)
    add_rect(slide, 0, 1.05, SW, 0.045, BLUE)
    add_text(slide, 0.55, 0.13, 11, 0.32, kicker.upper(), size=11.5, color=RGBColor(0x9E, 0xC5, 0xF4),
              bold=True)
    add_text(slide, 0.55, 0.40, 11.8, 0.6, title, size=24, color=WHITE, bold=True)
    # footer
    add_text(slide, 0.55, SH - 0.42, 6, 0.3, "DataLendo — Analyse RH & Performance", size=9.5, color=MUTED)
    add_text(slide, SW - 1.6, SH - 0.42, 1.1, 0.3, f"{num} / {total}", size=9.5, color=MUTED,
              align=PP_ALIGN.RIGHT)


def add_picture_fit(slide, path, x, y, w, h):
    from PIL import Image
    im = Image.open(path)
    iw, ih = im.size
    ar_img = iw / ih
    ar_box = w / h
    if ar_img > ar_box:
        new_w = w
        new_h = w / ar_img
    else:
        new_h = h
        new_w = h * ar_img
    px = x + (w - new_w) / 2
    py = y + (h - new_h) / 2
    slide.shapes.add_picture(path, Inches(px), Inches(py), Inches(new_w), Inches(new_h))


def stat_tile(slide, x, y, w, h, value, label, accent=BLUE, value_size=30):
    tile = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    tile.fill.solid()
    tile.fill.fore_color.rgb = WHITE
    tile.line.color.rgb = GRIDLINE
    tile.line.width = Pt(1)
    tile.shadow.inherit = False
    strip_style(tile)
    add_rect(slide, x, y, 0.07, h, accent)
    add_text(slide, x + 0.25, y + 0.16, w - 0.4, h - 0.7, value, size=value_size, color=INK, bold=True)
    add_text(slide, x + 0.25, y + h - 0.5, w - 0.4, 0.45, label, size=11.5, color=INK_SEC)


TOTAL_SLIDES = 14

# ============================================================================
# SLIDE 1 — Titre
# ============================================================================
s = add_slide()
set_bg(s, NAVY)
add_rect(s, 0, 4.35, SW, 0.05, BLUE)
add_text(s, 0.9, 2.0, 11.5, 0.5, "PROJET RH ANALYTICS", size=15, color=RGBColor(0x9E, 0xC5, 0xF4),
         bold=True)
add_text(s, 0.9, 2.45, 11.5, 0.75, "Analyse RH & Performance", size=40, color=WHITE, bold=True)
add_text(s, 0.9, 3.25, 11.5, 0.75, "DataLendo", size=40, color=BLUE, bold=True)
add_text(s, 0.9, 4.55, 11, 0.5, "Effectifs, turnover, rémunération et performance — présentation à la Direction",
         size=16, color=RGBColor(0xC3, 0xC2, 0xB7))
add_text(s, 0.9, 6.7, 8, 0.4, "19 juillet 2026", size=12, color=RGBColor(0xC3, 0xC2, 0xB7))
add_text(s, 0.9, 7.0, 8, 0.4, "Direction des Ressources Humaines", size=12, color=RGBColor(0xC3, 0xC2, 0xB7))

# ============================================================================
# SLIDE 2 — Contexte & méthodologie
# ============================================================================
s = add_slide()
set_bg(s, SURFACE)
header(s, "Contexte", "Périmètre de l'analyse", 2, TOTAL_SLIDES)
add_text(s, 0.55, 1.45, 6.0, 0.4, "Données analysées", size=15, color=NAVY, bold=True)
add_bullets(s, 0.55, 1.95, 6.0, 3.5, [
    "1 500 employés (actifs et historiques) sur 10 départements",
    "18 000 évaluations de performance trimestrielles (2022-2024)",
    "200 départs enregistrés, avec type (volontaire / involontaire)",
    "Données de rémunération, dates d'embauche et de départ",
], size=14.5)
add_text(s, 6.95, 1.45, 5.9, 0.4, "Objectif", size=15, color=NAVY, bold=True)
add_bullets(s, 6.95, 1.95, 5.9, 3.5, [
    "Répondre à 15 questions business posées par le service RH",
    "Identifier les leviers de rétention, d'équité salariale et de performance",
    "Fournir un plan de recommandations actionnable pour la Direction",
], size=14.5)
add_rect(s, 0.55, 5.55, 12.25, 1.35, RGBColor(0xF0, 0xEF, 0xEC))
add_text(s, 0.85, 5.72, 11.7, 0.35, "Date de référence retenue pour les calculs : 19/07/2026", size=13,
         color=INK, bold=True)
add_text(s, 0.85, 6.1, 11.7, 0.7,
         "Méthodologie, hypothèses et limites détaillées dans le README et le document Insights joints "
         "(définition d'un employé actif, seuils de segmentation de performance, périmètre du turnover, etc.).",
         size=12, color=INK_SEC)

# ============================================================================
# SLIDE 3 — Executive summary (KPI tiles)
# ============================================================================
s = add_slide()
set_bg(s, SURFACE)
header(s, "Synthèse", "Chiffres clés", 3, TOTAL_SLIDES)
tiles = [
    ("1 300", "Employés actifs", BLUE),
    ("13,3 %", "Taux de turnover global", ORANGE),
    ("24", "Départs sur 12 mois", RED),
    ("74,5 / 100", "Score de performance moyen", GREEN),
    ("86,7 %", "Taux de rétention global", BLUE),
    ("50 %", "Effectifs actifs avec 5+ ans d'ancienneté", GREEN),
]
cols = 3
tw, th = 3.85, 1.95
gx, gy = 0.35, 0.3
x0, y0 = 0.55, 1.55
for i, (val, lbl, acc) in enumerate(tiles):
    r, c = divmod(i, cols)
    x = x0 + c * (tw + gx)
    y = y0 + r * (th + gy)
    stat_tile(s, x, y, tw, th, val, lbl, accent=acc)
add_text(s, 0.55, 5.95, 12.2, 0.9,
         "L'effectif est stable et majoritairement expérimenté. Le point de vigilance principal est la "
         "concentration du turnover sur la Direction Générale (17,7 %), analysée en détail dans les slides suivantes.",
         size=13, color=INK_SEC, italic=True)

# ============================================================================
# SLIDE 4 — Turnover par département
# ============================================================================
s = add_slide()
set_bg(s, SURFACE)
header(s, "Effectifs & Turnover", "Turnover par département", 4, TOTAL_SLIDES)
add_picture_fit(s, os.path.join(CHARTS, "turnover_par_departement.png"), 0.4, 1.3, 8.6, 5.6)
add_text(s, 9.25, 1.6, 3.55, 0.4, "Constat", size=15, color=NAVY, bold=True)
add_bullets(s, 9.25, 2.1, 3.55, 3.0, [
    "Direction Générale à 17,7 %, ~8 points au-dessus de Ventes (10,1 %, le plus bas)",
    "Opérations, Juridique et Informatique également au-dessus de 14 %",
], size=13)
add_rect(s, 9.25, 4.7, 3.55, 1.9, RGBColor(0xFB, 0xE8, 0xE7))
add_text(s, 9.45, 4.88, 3.2, 0.35, "Action prioritaire", size=12.5, color=CRITICAL, bold=True)
add_text(s, 9.45, 5.25, 3.2, 1.2,
         "Auditer les départs de la Direction Générale et instaurer des entretiens de sortie systématiques.",
         size=12.5, color=INK)

# ============================================================================
# SLIDE 5 — Type de départ
# ============================================================================
s = add_slide()
set_bg(s, SURFACE)
header(s, "Effectifs & Turnover", "Nature des départs", 5, TOTAL_SLIDES)
add_picture_fit(s, os.path.join(CHARTS, "type_depart.png"), 0.8, 1.9, 11.7, 2.3)
add_text(s, 0.8, 4.6, 11.7, 0.4, "Lecture", size=15, color=NAVY, bold=True)
add_bullets(s, 0.8, 5.1, 11.7, 2.0, [
    "Quasi 50/50 entre départs volontaires (99) et involontaires (101) sur les 200 départs enregistrés",
    "La moitié du turnover est donc subie par l'entreprise, pas seulement choisie par les collaborateurs",
    "Le fichier source ne détaille pas le motif exact — un champ à ajouter à la collecte pour affiner ce diagnostic",
], size=14)

# ============================================================================
# SLIDE 6 — Rémunération
# ============================================================================
s = add_slide()
set_bg(s, SURFACE)
header(s, "Rémunération", "Salaire moyen par département", 6, TOTAL_SLIDES)
add_picture_fit(s, os.path.join(CHARTS, "salaire_par_departement.png"), 0.4, 1.3, 8.6, 5.6)
add_text(s, 9.25, 1.6, 3.55, 0.4, "Constat", size=15, color=NAVY, bold=True)
add_bullets(s, 9.25, 2.1, 3.55, 3.0, [
    "Finance (3 113 €) et Direction Générale (3 086 €) en tête",
    "Marketing (2 691 €) et Opérations (2 711 €) en retrait",
    "Écart de ~420 € (15 %) entre le plus et le moins rémunéré",
], size=13)
add_rect(s, 9.25, 4.7, 3.55, 1.9, RGBColor(0xEA, 0xF2, 0xFC))
add_text(s, 9.45, 4.88, 3.2, 0.35, "Recommandation", size=12.5, color=NAVY, bold=True)
add_text(s, 9.45, 5.25, 3.2, 1.3,
         "Revue de la grille salariale par poste (indépendamment du département) pour vérifier l'équité à "
         "poste égal.", size=12.5, color=INK)

# ============================================================================
# SLIDE 7 — Ancienneté & rétention
# ============================================================================
s = add_slide()
set_bg(s, SURFACE)
header(s, "Ancienneté & Rétention", "Rétention par cohorte d'embauche", 7, TOTAL_SLIDES)
add_picture_fit(s, os.path.join(CHARTS, "retention_par_cohorte.png"), 0.4, 1.3, 8.6, 5.4)
add_text(s, 9.25, 1.6, 3.55, 0.4, "Constat", size=15, color=NAVY, bold=True)
add_bullets(s, 9.25, 2.1, 3.55, 3.2, [
    "Rétention stable dans le temps : 85 % à 89 % selon la cohorte, sans dégradation récente",
    "656 employés actifs (50 % de l'effectif) ont plus de 5 ans d'ancienneté",
], size=13)
add_rect(s, 9.25, 4.55, 3.55, 2.0, RGBColor(0xEA, 0xF7, 0xEC))
add_text(s, 9.45, 4.73, 3.2, 0.35, "Bonne nouvelle", size=12.5, color=GREEN, bold=True)
add_text(s, 9.45, 5.1, 3.2, 1.3,
         "Le turnover n'est pas un problème d'onboarding : il est structurel à certains départements, pas lié "
         "à l'ancienneté d'entrée.", size=12.5, color=INK)

# ============================================================================
# SLIDE 8 — Performance par département
# ============================================================================
s = add_slide()
set_bg(s, SURFACE)
header(s, "Performance", "Score de performance par département", 8, TOTAL_SLIDES)
add_picture_fit(s, os.path.join(CHARTS, "performance_par_departement.png"), 0.4, 1.3, 8.6, 5.6)
add_text(s, 9.25, 1.6, 3.55, 0.4, "Constat", size=15, color=NAVY, bold=True)
add_bullets(s, 9.25, 2.1, 3.55, 3.2, [
    "Écart resserré entre départements : 73,8 à 74,9 / 100 — le classement seul n'est pas un signal fort",
    "Informatique : département le plus bas en moyenne, et concentre 2 des 3 scores individuels les plus faibles",
], size=13)
add_rect(s, 9.25, 4.85, 3.55, 1.75, RGBColor(0xFB, 0xE8, 0xE7))
add_text(s, 9.45, 5.02, 3.2, 0.35, "À investiguer", size=12.5, color=CRITICAL, bold=True)
add_text(s, 9.45, 5.38, 3.2, 1.1, "Informatique : hétérogénéité interne probable (quelques profils en "
         "difficulté plutôt qu'un problème d'équipe).", size=12, color=INK)

# ============================================================================
# SLIDE 9 — Segmentation performance
# ============================================================================
s = add_slide()
set_bg(s, SURFACE)
header(s, "Performance", "Segmentation par niveau de performance", 9, TOTAL_SLIDES)
add_picture_fit(s, os.path.join(CHARTS, "segmentation_performance.png"), 0.8, 1.8, 11.7, 2.1)
add_text(s, 0.8, 4.3, 11.7, 0.4, "Lecture", size=15, color=NAVY, bold=True)
add_bullets(s, 0.8, 4.8, 11.7, 2.2, [
    "Segmentation calibrée sur les terciles de la distribution réelle des scores moyens (méthode statistique, "
    "pas un jugement métier absolu) — trois groupes de taille comparable",
    "528 employés en catégorie \"Faible\" justifient un accompagnement managérial ciblé, en priorité sur les "
    "départements à turnover élevé (Direction Générale, Informatique)",
], size=14)

# ============================================================================
# SLIDE 10 — Recrutement
# ============================================================================
s = add_slide()
set_bg(s, SURFACE)
header(s, "Recrutement", "Volume de recrutement par département", 10, TOTAL_SLIDES)
add_picture_fit(s, os.path.join(CHARTS, "recrutements_par_departement.png"), 0.4, 1.3, 8.6, 5.6)
add_text(s, 9.25, 1.6, 3.55, 0.4, "Constat", size=15, color=NAVY, bold=True)
add_bullets(s, 9.25, 2.1, 3.55, 3.5, [
    "Ressources Humaines (164) et Juridique (161) recrutent le plus sur la période 2019-2023",
    "Direction Générale (130) et Service Client (136) recrutent le moins",
    "Aucune tendance annuelle marquée d'accélération ou de ralentissement par département",
], size=13)

# ============================================================================
# SLIDE 11 — Tableau de bord KPI par département
# ============================================================================
s = add_slide()
set_bg(s, SURFACE)
header(s, "Tableau de bord", "KPIs par département", 11, TOTAL_SLIDES)

kpi_rows = [
    ("Département", "Effectif\nactif", "Salaire\nmoyen", "Score\nmoyen", "Taux\nturnover"),
    ("Finance", "123", "3 113 €", "74,59", "11,5 %"),
    ("Direction Générale", "107", "3 086 €", "74,41", "17,7 %"),
    ("Service Client", "120", "3 046 €", "74,72", "11,8 %"),
    ("Juridique", "137", "3 006 €", "74,49", "14,9 %"),
    ("Informatique", "136", "2 951 €", "74,22", "14,5 %"),
    ("Ventes", "143", "2 927 €", "74,42", "10,1 %"),
    ("Ressources Humaines", "146", "2 884 €", "74,52", "11,0 %"),
    ("Data & Analytics", "131", "2 753 €", "74,69", "13,8 %"),
    ("Opérations", "127", "2 711 €", "74,87", "15,3 %"),
    ("Marketing", "130", "2 691 €", "73,83", "13,3 %"),
]
rows, cols = len(kpi_rows), 5
tbl_x, tbl_y, tbl_w, tbl_h = 0.55, 1.35, 12.25, 5.7
gtbl = s.shapes.add_table(rows, cols, Inches(tbl_x), Inches(tbl_y), Inches(tbl_w), Inches(tbl_h))
table = gtbl.table
col_widths = [4.05, 2.05, 2.05, 2.05, 2.05]
for i, cw in enumerate(col_widths):
    table.columns[i].width = Inches(cw)

turnover_col_vals = [17.7, 11.5, 11.8, 14.9, 14.5, 10.1, 11.0, 13.8, 15.3, 13.3]

for r_idx, row_data in enumerate(kpi_rows):
    table.rows[r_idx].height = Inches(0.34 if r_idx == 0 else 0.52)
    for c_idx, val in enumerate(row_data):
        cell = table.cell(r_idx, c_idx)
        cell.text = val
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        cell.margin_left = Inches(0.12)
        cell.margin_right = Inches(0.08)
        cell.margin_top = Inches(0.02)
        cell.margin_bottom = Inches(0.02)
        if r_idx == 0:
            cell.fill.solid()
            cell.fill.fore_color.rgb = NAVY
        else:
            cell.fill.solid()
            cell.fill.fore_color.rgb = WHITE if r_idx % 2 else RGBColor(0xF4, 0xF6, 0xFA)
        for para in cell.text_frame.paragraphs:
            para.alignment = PP_ALIGN.LEFT if c_idx == 0 else PP_ALIGN.CENTER
            for run in para.runs:
                run.font.name = FONT
                if r_idx == 0:
                    run.font.color.rgb = WHITE
                    run.font.bold = True
                    run.font.size = Pt(11.5)
                else:
                    run.font.size = Pt(12.5)
                    run.font.color.rgb = INK
                    if c_idx == 4:
                        run.font.bold = True
                        tv = turnover_col_vals[r_idx - 1]
                        run.font.color.rgb = CRITICAL if tv >= 15 else (INK if tv < 12 else WARNING)

# ============================================================================
# SLIDE 12 — Recommandations
# ============================================================================
s = add_slide()
set_bg(s, SURFACE)
header(s, "Plan d'action", "Recommandations RH", 12, TOTAL_SLIDES)
recos = [
    ("1", "Auditer le turnover de la Direction Générale (17,7 %)", CRITICAL,
     "Croiser avec des entretiens de sortie pour distinguer départs choisis et subis."),
    ("2", "Investiguer la performance en Informatique", ORANGE,
     "2 des 3 scores individuels les plus faibles de l'entreprise s'y concentrent."),
    ("3", "Rééquilibrer les écarts salariaux inter-départements (jusqu'à 15 %)", BLUE,
     "Revue de la grille salariale par poste, indépendamment du département."),
    ("4", "Accompagner les 528 employés en catégorie \"Faible\" performance", GREEN,
     "Prioriser les départements à turnover élevé, où le désengagement précède souvent le départ."),
    ("5", "Ne pas sur-investir sur l'onboarding", NAVY,
     "La rétention par cohorte est stable (85-89 %) : le sujet est structurel, pas lié à l'intégration."),
    ("6", "Maintenir la discipline du cycle d'évaluation trimestriel", GREEN,
     "0 employé actif sans feedback en 2024 — bonne pratique à documenter et à surveiller."),
]
y = 1.35
row_h = 0.98
for num, title, color, desc in recos:
    add_rect(s, 0.55, y, 0.55, 0.55, color)
    add_text(s, 0.55, y, 0.55, 0.55, num, size=20, color=WHITE, bold=True, align=PP_ALIGN.CENTER,
              anchor=MSO_ANCHOR.MIDDLE)
    add_text(s, 1.3, y - 0.02, 11.4, 0.4, title, size=15, color=INK, bold=True)
    add_text(s, 1.3, y + 0.38, 11.4, 0.4, desc, size=12, color=INK_SEC)
    y += row_h

# ============================================================================
# SLIDE 13 — Limites & prochaines étapes
# ============================================================================
s = add_slide()
set_bg(s, SURFACE)
header(s, "Conclusion", "Limites des données & prochaines étapes", 13, TOTAL_SLIDES)
add_text(s, 0.55, 1.45, 6.0, 0.4, "Limites connues", size=15, color=NAVY, bold=True)
add_bullets(s, 0.55, 1.95, 6.0, 3.6, [
    "Pas de motif de départ détaillé (uniquement volontaire/involontaire)",
    "Données de performance limitées à 2022-2024",
    "Seuils de segmentation de performance statistiques, pas des seuils métier officiels",
], size=14)
add_text(s, 6.95, 1.45, 5.9, 0.4, "Prochaines étapes proposées", size=15, color=NAVY, bold=True)
add_bullets(s, 6.95, 1.95, 5.9, 3.6, [
    "Lancer les entretiens de sortie ciblés sur la Direction Générale",
    "Ajouter un champ \"motif de départ\" détaillé à la collecte RH",
    "Revue de la grille salariale par poste (comité rémunération)",
    "Point de suivi trimestriel des KPIs avec la Direction",
], size=14)
add_rect(s, 0.55, 5.75, 12.25, 1.15, RGBColor(0xF0, 0xEF, 0xEC))
add_text(s, 0.85, 5.95, 11.7, 0.8,
         "Livrables techniques disponibles : scripts SQL complets, dataset enrichi, document Insights et "
         "README méthodologique.", size=13, color=INK)

# ============================================================================
# SLIDE 14 — Merci
# ============================================================================
s = add_slide()
set_bg(s, NAVY)
add_rect(s, 0, 3.55, SW, 0.05, BLUE)
add_text(s, 0.9, 3.0, 11.5, 0.9, "Merci", size=44, color=WHITE, bold=True)
add_text(s, 0.9, 3.85, 11.5, 0.5, "Questions & discussion", size=18, color=RGBColor(0xC3, 0xC2, 0xB7))
add_text(s, 0.9, 6.9, 8, 0.4, "Service RH — DataLendo", size=12, color=RGBColor(0xC3, 0xC2, 0xB7))

prs.save(OUT_PPTX)
print("Presentation enregistree :", OUT_PPTX)
print("Nombre de slides :", len(prs.slides.__iter__.__self__._sldIdLst))
