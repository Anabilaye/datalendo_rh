# -*- coding: utf-8 -*-
import os
from docx import Document
from docx.shared import Pt, Inches, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.enum.section import WD_SECTION

BASE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(BASE)
CHARTS = os.path.join(ROOT, "output", "charts")
OUT_DOCX = os.path.join(ROOT, "Insights_RH_DataLendo.docx")

NAVY = RGBColor(0x0D, 0x36, 0x6B)
BLUE = RGBColor(0x2A, 0x78, 0xD6)
GREEN = RGBColor(0x00, 0x83, 0x00)
ORANGE = RGBColor(0xEB, 0x68, 0x34)
RED = RGBColor(0xE3, 0x49, 0x48)
CRITICAL = RGBColor(0xD0, 0x3B, 0x3B)
GOOD_TXT = RGBColor(0x00, 0x63, 0x00)
INK = RGBColor(0x0B, 0x0B, 0x0B)
INK_SEC = RGBColor(0x52, 0x51, 0x4E)
MUTED = RGBColor(0x89, 0x87, 0x81)
LIGHT_BG = RGBColor(0xF0, 0xEF, 0xEC)
LIGHT_BLUE_BG = "EAF2FC"
LIGHT_RED_BG = "FBE8E7"
LIGHT_GREEN_BG = "EAF7EC"
HEADER_BG = "0D366B"
ROW_ALT_BG = "F4F6FA"

FONT = "Segoe UI"

doc = Document()

# ---- base style ----
normal = doc.styles["Normal"]
normal.font.name = FONT
normal.font.size = Pt(11)
normal.font.color.rgb = INK
rPr = normal.element.get_or_add_rPr()
rFonts = rPr.find(qn('w:rFonts'))
if rFonts is None:
    rFonts = OxmlElement('w:rFonts')
    rPr.append(rFonts)
rFonts.set(qn('w:eastAsia'), FONT)

sections = doc.sections
for sec in sections:
    sec.page_width = Cm(21.0)
    sec.page_height = Cm(29.7)
    sec.left_margin = Cm(2.2)
    sec.right_margin = Cm(2.2)
    sec.top_margin = Cm(1.8)
    sec.bottom_margin = Cm(1.8)


def shade_cell(cell, hex_color):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), hex_color)
    tcPr.append(shd)


def set_cell_border(cell, color="D9D9D9", sz=4):
    tcPr = cell._tc.get_or_add_tcPr()
    borders = OxmlElement('w:tcBorders')
    for edge in ("top", "left", "bottom", "right"):
        el = OxmlElement(f'w:{edge}')
        el.set(qn('w:val'), 'single')
        el.set(qn('w:sz'), str(sz))
        el.set(qn('w:color'), color)
        borders.append(el)
    tcPr.append(borders)


def add_page_number_footer(section, label="DataLendo — Insights RH"):
    footer = section.footer
    p = footer.paragraphs[0]
    p.text = ""
    run = p.add_run(label + "   |   Page ")
    run.font.size = Pt(9)
    run.font.color.rgb = MUTED
    run.font.name = FONT
    fld_begin = OxmlElement('w:fldChar')
    fld_begin.set(qn('w:fldCharType'), 'begin')
    instr = OxmlElement('w:instrText')
    instr.set(qn('xml:space'), 'preserve')
    instr.text = "PAGE"
    fld_sep = OxmlElement('w:fldChar')
    fld_sep.set(qn('w:fldCharType'), 'separate')
    fld_end = OxmlElement('w:fldChar')
    fld_end.set(qn('w:fldCharType'), 'end')
    run2 = p.add_run()
    run2._r.append(fld_begin)
    run2._r.append(instr)
    run2._r.append(fld_sep)
    run2._r.append(fld_end)
    run2.font.size = Pt(9)
    run2.font.color.rgb = MUTED
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT


def add_heading(text, level=1, color=NAVY, size=None, space_before=18, space_after=8):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    run.font.bold = True
    run.font.name = FONT
    run.font.color.rgb = color
    sizes = {1: 20, 2: 15, 3: 12.5}
    run.font.size = Pt(size or sizes.get(level, 12))
    if level == 1:
        pPr = p._p.get_or_add_pPr()
        bottom = OxmlElement('w:pBdr')
        b = OxmlElement('w:bottom')
        b.set(qn('w:val'), 'single')
        b.set(qn('w:sz'), '10')
        b.set(qn('w:color'), '2A78D6')
        b.set(qn('w:space'), '4')
        bottom.append(b)
        pPr.append(bottom)
    return p


def add_para(text, size=11, color=INK, bold=False, italic=False, space_after=8, align=None):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.15
    if align:
        p.alignment = align
    run = p.add_run(text)
    run.font.size = Pt(size)
    run.font.color.rgb = color
    run.font.bold = bold
    run.font.italic = italic
    run.font.name = FONT
    return p


def add_bullets(items, size=11, color=INK, bullet_color=BLUE):
    for item in items:
        p = doc.add_paragraph(style="List Bullet")
        p.paragraph_format.space_after = Pt(5)
        p.paragraph_format.line_spacing = 1.12
        for run in p.runs:
            run.font.size = Pt(size)
            run.font.name = FONT
        if not p.runs:
            run = p.add_run(item)
        else:
            p.runs[0].text = item
        for run in p.runs:
            run.font.size = Pt(size)
            run.font.color.rgb = color
            run.font.name = FONT


def add_callout(title, text, bg="EAF2FC", title_color=NAVY):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = tbl.rows[0].cells[0]
    shade_cell(cell, bg)
    set_cell_border(cell, color="D9D9D9", sz=4)
    cell.text = ""
    p1 = cell.paragraphs[0]
    p1.paragraph_format.space_before = Pt(6)
    r1 = p1.add_run(title)
    r1.font.bold = True
    r1.font.size = Pt(11.5)
    r1.font.color.rgb = title_color
    r1.font.name = FONT
    p2 = cell.add_paragraph()
    p2.paragraph_format.space_after = Pt(6)
    r2 = p2.add_run(text)
    r2.font.size = Pt(10.5)
    r2.font.color.rgb = INK
    r2.font.name = FONT
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return tbl


def add_image(path, width=6.3):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run()
    run.add_picture(os.path.join(CHARTS, path), width=Inches(width))
    p.paragraph_format.space_after = Pt(10)


def add_table(headers, rows, col_widths=None, highlight_col=None, highlight_fn=None,
              header_bg=HEADER_BG):
    tbl = doc.add_table(rows=1, cols=len(headers))
    tbl.style = "Table Grid"
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    hdr_cells = tbl.rows[0].cells
    for i, h in enumerate(headers):
        hdr_cells[i].text = ""
        p = hdr_cells[i].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER if i > 0 else WD_ALIGN_PARAGRAPH.LEFT
        r = p.add_run(h)
        r.font.bold = True
        r.font.size = Pt(10.5)
        r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        r.font.name = FONT
        shade_cell(hdr_cells[i], header_bg)
        hdr_cells[i].vertical_alignment = WD_ALIGN_VERTICAL.CENTER
    for r_idx, row in enumerate(rows):
        cells = tbl.add_row().cells
        for c_idx, val in enumerate(row):
            cells[c_idx].text = ""
            p = cells[c_idx].paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if c_idx > 0 else WD_ALIGN_PARAGRAPH.LEFT
            r = p.add_run(str(val))
            r.font.size = Pt(10.2)
            r.font.name = FONT
            r.font.color.rgb = INK
            if r_idx % 2 == 1:
                shade_cell(cells[c_idx], ROW_ALT_BG)
            if highlight_col is not None and c_idx == highlight_col and highlight_fn:
                col_rgb = highlight_fn(val)
                if col_rgb:
                    r.font.bold = True
                    r.font.color.rgb = col_rgb
            cells[c_idx].vertical_alignment = WD_ALIGN_VERTICAL.CENTER
    if col_widths:
        for row in tbl.rows:
            for i, w in enumerate(col_widths):
                row.cells[i].width = Inches(w)
    doc.add_paragraph().paragraph_format.space_after = Pt(4)
    return tbl


# ============================================================================
# COUVERTURE
# ============================================================================
for _ in range(4):
    doc.add_paragraph()

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("PROJET RH ANALYTICS")
r.font.size = Pt(14)
r.font.bold = True
r.font.color.rgb = BLUE
r.font.name = FONT

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(10)
r = p.add_run("Insights RH – DataLendo")
r.font.size = Pt(32)
r.font.bold = True
r.font.color.rgb = NAVY
r.font.name = FONT

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(6)
r = p.add_run("Synthèse des résultats et recommandations")
r.font.size = Pt(16)
r.font.color.rgb = INK_SEC
r.font.name = FONT

for _ in range(10):
    doc.add_paragraph()

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("Date de l'analyse : 19 juillet 2026")
r.font.size = Pt(11)
r.font.color.rgb = INK_SEC
r.font.name = FONT

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("Périmètre : 1 500 employés, 10 départements, 18 000 évaluations trimestrielles, 200 départs")
r.font.size = Pt(11)
r.font.color.rgb = INK_SEC
r.font.name = FONT

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = p.add_run("Service Ressources Humaines")
r.font.size = Pt(11)
r.font.color.rgb = MUTED
r.font.name = FONT

doc.add_page_break()
add_page_number_footer(sections[0])

# ============================================================================
# 1. RESUME EXECUTIF
# ============================================================================
add_heading("1. Résumé exécutif", level=1)
add_para(
    "L'effectif actif de DataLendo s'élève à 1 300 employés, réparti sur 10 départements dont les tailles "
    "vont de 107 (Direction Générale) à 146 (Ressources Humaines) actifs. Le turnover global (historique) "
    "tourne autour de 13-14 %, avec une Direction Générale nettement au-dessus de la moyenne (17,7 %) — "
    "signal à traiter en priorité.",
    size=11.5)
add_para(
    "La performance moyenne est stable et homogène entre départements (~74/100), mais l'analyse par employé "
    "révèle un tiers de l'effectif (528 personnes) en catégorie \"Faible\" performance, à comparer avec un "
    "tiers en \"Élevé\" (433) — une distribution qui mérite un vrai plan d'action managérial plutôt qu'un "
    "simple constat statistique. Aucun employé actif n'est en défaut de feedback sur l'année la plus récente "
    "couverte par les données (2024), ce qui est positif pour le processus d'évaluation.",
    size=11.5)

add_table(
    ["Indicateur clé", "Valeur"],
    [
        ["Employés actuellement actifs", "1 300"],
        ["Départs sur les 12 derniers mois", "24"],
        ["Taux de turnover global (historique)", "13,3 %"],
        ["Score de performance moyen", "74,5 / 100"],
        ["Taux de rétention global", "86,7 %"],
        ["Effectifs actifs avec 5 ans et + d'ancienneté", "656 (50 %)"],
    ],
    col_widths=[4.3, 2.0],
)

# ============================================================================
# 2. EFFECTIFS ET TURNOVER
# ============================================================================
add_heading("2. Effectifs et turnover", level=1)

add_table(
    ["Indicateur", "Valeur"],
    [
        ["Employés actuellement actifs (Q1)", "1 300"],
        ["Départs sur les 12 derniers mois (Q2, 19/07/2025 → 19/07/2026)", "24"],
        ["Total de départs enregistrés (historique)", "200"],
        ["Répartition volontaire / involontaire (Q11)", "49,5 % / 50,5 %"],
    ],
    col_widths=[4.8, 1.8],
)

add_heading("Turnover par département (Q3)", level=2)
add_para("Nombre de départs rapporté à l'effectif total ayant appartenu au département (actifs + partis).",
         size=10.5, color=INK_SEC, italic=True, space_after=6)

add_image("turnover_par_departement.png", width=6.3)

add_table(
    ["Département", "Effectif historique", "Départs", "Taux de turnover"],
    [
        ["Direction Générale", "130", "23", "17,69 %"],
        ["Opérations", "150", "23", "15,33 %"],
        ["Juridique", "161", "24", "14,91 %"],
        ["Informatique", "159", "23", "14,47 %"],
        ["Data & Analytics", "152", "21", "13,82 %"],
        ["Marketing", "150", "20", "13,33 %"],
        ["Service Client", "136", "16", "11,76 %"],
        ["Finance", "139", "16", "11,51 %"],
        ["Ressources Humaines", "164", "18", "10,98 %"],
        ["Ventes", "159", "16", "10,06 %"],
    ],
    col_widths=[2.7, 1.6, 1.2, 1.6],
    highlight_col=3,
    highlight_fn=lambda v: CRITICAL if float(v.replace("%", "").replace(",", ".")) >= 15 else None,
)

add_para(
    "L'écart entre le département le plus touché (Direction Générale, 17,7 %) et le moins touché (Ventes, "
    "10,1 %) est de près de 8 points. La proportion quasi égale de départs volontaires/involontaires (50/50) "
    "suggère que la moitié du turnover est subie par l'entreprise plutôt que choisie. Le fichier turnover.csv "
    "ne renseigne que la nature du départ (type_depart), sans motif détaillé — un champ à ajouter en collecte "
    "pour affiner ce diagnostic.", size=11)

add_image("type_depart.png", width=6.3)

# ============================================================================
# 3. REMUNERATION
# ============================================================================
add_heading("3. Rémunération", level=1)
add_para("Salaire moyen par département, employés actifs (Q4).", size=10.5, color=INK_SEC, italic=True,
         space_after=6)
add_image("salaire_par_departement.png", width=6.3)

add_table(
    ["Département", "Effectif actif", "Salaire moyen", "Min", "Max"],
    [
        ["Finance", "123", "3 113 €", "915", "4 935"],
        ["Direction Générale", "107", "3 086 €", "811", "4 980"],
        ["Service Client", "120", "3 046 €", "955", "4 938"],
        ["Juridique", "137", "3 006 €", "875", "4 988"],
        ["Informatique", "136", "2 951 €", "802", "4 999"],
        ["Ventes", "143", "2 927 €", "818", "4 980"],
        ["Ressources Humaines", "146", "2 884 €", "926", "4 982"],
        ["Data & Analytics", "131", "2 753 €", "834", "4 998"],
        ["Opérations", "127", "2 711 €", "816", "4 931"],
        ["Marketing", "130", "2 691 €", "818", "4 906"],
    ],
    col_widths=[2.5, 1.3, 1.4, 1.0, 1.0],
)

add_para(
    "Écart de ~420 € (15 %) entre Finance (le mieux rémunéré) et Marketing (le moins bien rémunéré). Les "
    "fourchettes min/max sont très larges dans tous les départements (souvent 800 à 5 000 €), ce qui traduit "
    "une forte dispersion interne — probablement liée au poste plus qu'au département. Une analyse croisée "
    "poste × département serait utile pour vérifier l'équité salariale à poste égal.", size=11)

# ============================================================================
# 4. ANCIENNETE ET RETENTION
# ============================================================================
add_heading("4. Ancienneté et rétention", level=1)
add_bullets([
    "656 employés actifs ont plus de 5 ans d'ancienneté (Q5), soit ~50 % de l'effectif actif — signe d'une "
    "base de collaborateurs expérimentés conséquente.",
    "Distribution des postes par ancienneté (Q12) : toutes les fonctions suivent la même tendance — une "
    "minorité de moins de 3 ans, une majorité au-delà de 3 ans, la tranche \"5 ans et +\" étant la plus "
    "fournie partout.",
], size=11)

add_heading("Rétention par cohorte d'embauche (Q9)", level=2)
add_image("retention_par_cohorte.png", width=6.3)

add_table(
    ["Cohorte", "Effectif", "Toujours actifs", "Partis", "Taux de rétention"],
    [
        ["2019", "280", "245", "35", "87,50 %"],
        ["2020", "288", "246", "42", "85,42 %"],
        ["2021", "331", "293", "38", "88,52 %"],
        ["2022", "317", "271", "46", "85,49 %"],
        ["2023", "284", "245", "39", "86,27 %"],
    ],
    col_widths=[1.3, 1.2, 1.6, 1.1, 1.6],
)

add_callout(
    "Lecture",
    "La rétention est stable dans le temps (85-89 %), sans dégradation nette sur les cohortes les plus "
    "récentes — un point rassurant qui indique que le problème de turnover est plus lié au département/à la "
    "fonction qu'à l'ancienneté d'entrée.",
    bg=LIGHT_GREEN_BG, title_color=GOOD_TXT,
)

# ============================================================================
# 5. PERFORMANCE
# ============================================================================
add_heading("5. Performance", level=1)
add_para("Performance moyenne trimestrielle par département (Q6) — écart resserré, de 73,8 (Marketing) à "
         "74,9 (Opérations) sur 100.", size=10.5, color=INK_SEC, italic=True, space_after=6)
add_image("performance_par_departement.png", width=6.3)

add_para(
    "Top 10 des 3 derniers trimestres (Q7) — menés par Nom_493 (Direction Générale, 98,3), Nom_1156 (RH, "
    "97,3) et Nom_1009 (Data & Analytics, 96,0). Liste complète dans output/resultats_requetes.md (Requête 7).",
    size=11)
add_para(
    "Bottom 10 (Q8) — le score le plus bas est Nom_1309 (Informatique, 59,4), suivi de Nom_582 (Informatique, "
    "62,0). Informatique concentre 2 des 3 scores les plus faibles de l'entreprise.", size=11)

add_heading("Segmentation par niveau de performance (Q14)", level=2)
add_para("Seuils basés sur les terciles de la distribution : < 73 Faible, 73-77 Moyen, ≥ 77 Élevé.",
         size=10.5, color=INK_SEC, italic=True, space_after=6)
add_image("segmentation_performance.png", width=6.3)

add_table(
    ["Catégorie", "Nombre d'employés", "%"],
    [["Faible", "528", "35,2 %"], ["Moyen", "539", "35,9 %"], ["Élevé", "433", "28,9 %"]],
    col_widths=[2.0, 2.2, 1.5],
)

add_para(
    "La segmentation est volontairement calibrée pour produire des groupes de taille comparable (méthode "
    "par tercile) — elle sert à prioriser l'accompagnement managérial, pas à indiquer une crise de "
    "performance généralisée (le score moyen réel varie de 59 à 88 sur 100, une fourchette resserrée).",
    size=11)

# ============================================================================
# 6. RECRUTEMENT
# ============================================================================
add_heading("6. Recrutement", level=1)
add_image("recrutements_par_departement.png", width=6.3)
add_para(
    "Ressources Humaines (164) et Juridique (161) recrutent le plus sur la période 2019-2023 ; Direction "
    "Générale (130) et Service Client (136) recrutent le moins. La tendance annuelle ne montre pas de "
    "département en forte accélération ou décélération (détail dans output/resultats_requetes.md, Requête "
    "11).", size=11)

# ============================================================================
# 7. FEEDBACK
# ============================================================================
add_heading("7. Feedback", level=1)
add_callout(
    "Employés actifs sans feedback en 2024 (Q13) : 0",
    "Tous les employés actifs ont reçu au moins une évaluation en 2024 (dernière année couverte par les "
    "données de performance). Le processus d'évaluation trimestriel semble donc appliqué de façon "
    "systématique, sans angle mort détecté sur le périmètre analysé.",
    bg=LIGHT_GREEN_BG, title_color=GOOD_TXT,
)

# ============================================================================
# 8. TABLEAU DE BORD KPI
# ============================================================================
add_heading("8. Tableau de bord KPI", level=1)
add_heading("Par département (Q15a)", level=2)
add_table(
    ["Département", "Effectif actif", "Salaire moyen", "Score moyen", "Taux turnover"],
    [
        ["Data & Analytics", "131", "2 753 €", "74,69", "13,82 %"],
        ["Direction Générale", "107", "3 086 €", "74,41", "17,69 %"],
        ["Finance", "123", "3 113 €", "74,59", "11,51 %"],
        ["Informatique", "136", "2 951 €", "74,22", "14,47 %"],
        ["Juridique", "137", "3 006 €", "74,49", "14,91 %"],
        ["Marketing", "130", "2 691 €", "73,83", "13,33 %"],
        ["Opérations", "127", "2 711 €", "74,87", "15,33 %"],
        ["Ressources Humaines", "146", "2 884 €", "74,52", "10,98 %"],
        ["Service Client", "120", "3 046 €", "74,72", "11,76 %"],
        ["Ventes", "143", "2 927 €", "74,42", "10,06 %"],
    ],
    col_widths=[2.5, 1.3, 1.4, 1.2, 1.3],
    highlight_col=4,
    highlight_fn=lambda v: CRITICAL if float(v.replace("%", "").replace(",", ".")) >= 15 else None,
)

add_heading("Par cohorte d'embauche (Q15b)", level=2)
add_table(
    ["Cohorte", "Effectif", "Taux rétention", "Salaire moyen (actifs)", "Score moyen"],
    [
        ["2019", "280", "87,50 %", "2 851 €", "74,29"],
        ["2020", "288", "85,42 %", "3 029 €", "74,14"],
        ["2021", "331", "88,52 %", "2 843 €", "74,39"],
        ["2022", "317", "85,49 %", "2 862 €", "75,00"],
        ["2023", "284", "86,27 %", "2 997 €", "74,50"],
    ],
    col_widths=[1.3, 1.2, 1.5, 1.9, 1.3],
)

# ============================================================================
# 9. RECOMMANDATIONS
# ============================================================================
doc.add_page_break()
add_heading("9. Recommandations RH", level=1)

recos = [
    ("1", "Auditer le turnover de la Direction Générale (17,7 %) en priorité",
     "Mettre en place un recueil systématique du motif de départ (actuellement absent des données, seul le "
     "type volontaire/involontaire est connu) et des entretiens de sortie pour distinguer départs choisis "
     "(mobilité, retraite) de départs subis.", RED),
    ("2", "Investiguer la performance en Informatique",
     "Le département concentre les scores individuels les plus bas (2 des 3 plus faibles de l'entreprise) "
     "malgré une performance moyenne dans la norme — un signe possible de forte hétérogénéité interne.",
     ORANGE),
    ("3", "Rééquilibrer les écarts salariaux inter-départements",
     "Finance à 3 113 € vs Marketing à 2 691 €, soit +15 % : revue de la grille salariale par poste, "
     "indépendamment du département.", BLUE),
    ("4", "Mettre en place un accompagnement ciblé pour les 528 employés en catégorie \"Faible\" performance",
     "Focus managérial sur Informatique et les départements à turnover élevé (le désengagement précède "
     "souvent le départ).", GREEN),
    ("5", "Capitaliser sur la stabilité de la rétention par cohorte (85-89 %)",
     "Le sujet turnover n'est pas un problème d'intégration des nouvelles recrues, mais plutôt structurel à "
     "certains départements/postes — orienter les actions en conséquence.", NAVY),
    ("6", "Maintenir la discipline du cycle d'évaluation trimestriel",
     "0 employé actif sans feedback en 2024 : bonne pratique à documenter et à surveiller dans le temps.",
     GREEN),
]
for num, title, desc, color in recos:
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run(f"{num}.  {title}")
    r.font.bold = True
    r.font.size = Pt(12)
    r.font.color.rgb = color
    r.font.name = FONT
    add_para(desc, size=10.8, color=INK_SEC, space_after=4)

# ============================================================================
# 10. HYPOTHESES ET LIMITES
# ============================================================================
add_heading("10. Hypothèses et limites", level=1)
add_bullets([
    "Un employé est considéré actif si date_depart IS NULL. 36 lignes du fichier employes.csv portent une "
    "date_depart postérieure à la date de référence (19/07/2026) — traitées comme \"Parti\" par "
    "simplification.",
    "Les données de performance s'arrêtent en 2024 : la question sur le feedback \"cette année\" a été "
    "interprétée comme portant sur 2024 (dernière année disponible), et non sur 2026.",
    "Les seuils de segmentation de performance (Faible/Moyen/Élevé) sont calibrés sur les terciles de la "
    "distribution réelle des scores moyens, pas sur une échelle absolue métier.",
    "Le \"salaire moyen par département\" (Q4) est calculé sur les employés actifs uniquement ; les salaires "
    "des employés partis ne sont pas inclus dans cette moyenne.",
], size=10.8)

add_para("Détail méthodologique complet : voir README.md (scripts SQL, schéma des tables, méthodologie de "
         "construction du dataset enrichi).", size=10.5, italic=True, color=INK_SEC)

doc.save(OUT_DOCX)
print("Document Word enregistre :", OUT_DOCX)
