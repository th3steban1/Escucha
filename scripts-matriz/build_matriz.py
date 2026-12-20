#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Construye la matriz Excel del proyecto 'Escucha adulta' a partir de las 9 CSV de codificación."""
import csv, glob, os, collections
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.table import Table, TableStyleInfo
from openpyxl.utils import get_column_letter

DATADIR = "/home/user/escucha/salidas/codificacion"
OUT = "/home/user/escucha/salidas/matriz/matriz-codificacion-escucha-adulta.xlsx"

ORDER = ["Director","Orientadora","Mafalda","ProfJefe","Convivencia",
         "InformeFinal","InformeTaller","NotaCampo01","NotaCampo02"]
DISPLAY = {
    "Director":"Director","Orientadora":"Orientadora","Mafalda":"Docente (Mafalda)",
    "ProfJefe":"Profesor Jefe","Convivencia":"Docente de Convivencia",
    "InformeFinal":"Informe Final (investigador)","InformeTaller":"Informe Taller Lo Cañas",
    "NotaCampo01":"Nota de campo 01","NotaCampo02":"Nota de campo 02",
}
CATS = ["C1","C2","C3","C4","C5"]
CAT_TITLE = {
    "C1":"C1 · Todo por los niños, pero sin los niños",
    "C2":"C2 · Escucha hacia el aprendizaje o hacia el desarrollo",
    "C3":"C3 · Lo importante para ellos, lo importante para nosotros",
    "C4":"C4 · Identidad en tanto infancias o en tanto escuela",
    "C5":"C5 · Participación en el centro o en las afueras del currículum",
}

# ---- cargar filas ----
rows = []
for f in sorted(glob.glob(os.path.join(DATADIR, "codificacion-*.csv"))):
    with open(f, newline='', encoding='utf-8') as fh:
        for d in csv.DictReader(fh):
            rows.append(d)

def cat_of(d):
    c = d["categoria_EPA"].strip()
    return c.split()[0][:2] if c else "—"

# ordenar por fuente (ORDER) y mantener orden original dentro de cada fuente
idx = {s:i for i,s in enumerate(ORDER)}
rows.sort(key=lambda d: idx.get(d["fuente"], 99))

# ---- estilos ----
FONT = "Arial"
HEAD_FILL = PatternFill("solid", fgColor="1F3A5F")
HEAD_FONT = Font(name=FONT, bold=True, color="FFFFFF", size=10)
TITLE_FONT = Font(name=FONT, bold=True, size=14, color="1F3A5F")
SUB_FONT = Font(name=FONT, italic=True, size=10, color="555555")
CELL_FONT = Font(name=FONT, size=10)
WRAP = Alignment(wrap_text=True, vertical="top")
TOPL = Alignment(vertical="top", horizontal="left")
CENTER = Alignment(vertical="center", horizontal="center", wrap_text=True)
thin = Side(style="thin", color="D0D0D0")
BORDER = Border(left=thin, right=thin, top=thin, bottom=thin)
CAT_FILL = {"C1":"FCE4D6","C2":"E2EFDA","C3":"FFF2CC","C4":"DDEBF7","C5":"EAD1F0"}
BANDA = PatternFill("solid", fgColor="F3F6FA")

wb = Workbook()

# =======================================================================
# HOJA 1 · MATRIZ  (todos los tramos, todas las columnas)
# =======================================================================
ws = wb.active
ws.title = "Matriz"
COLS = [
    ("fuente","Fuente",16),("turno","Turno",10),("ubicacion","Ubicación",16),
    ("hablante","Habl.",7),("strip","Cita literal (ancla / strip)",60),
    ("primary_framework","Sentido atribuido (primary framework)",44),
    ("categoria_EPA","Categoría EPA",13),("subcodigo","Subcódigo",11),
    ("evidencia","Evidencia",11),("confianza","Confianza",10),
    ("hallazgo","Hallazgo (Frame 3)",14),("nota","Nota analítica",52),
]
ws.append([c[1] for c in COLS])
for j,(_,_,w) in enumerate(COLS,1):
    cell = ws.cell(row=1,column=j)
    cell.fill=HEAD_FILL; cell.font=HEAD_FONT; cell.alignment=CENTER; cell.border=BORDER
    ws.column_dimensions[get_column_letter(j)].width=w
for i,d in enumerate(rows,2):
    disp_fuente = DISPLAY.get(d["fuente"], d["fuente"])
    vals=[disp_fuente,d["turno"],d["ubicacion"],d["hablante"],d["strip"],
          d["primary_framework"],d["categoria_EPA"],d["subcodigo"],
          d["evidencia"],d["confianza"],d["hallazgo"],d["nota"]]
    for j,v in enumerate(vals,1):
        cell=ws.cell(row=i,column=j,value=v)
        cell.font=CELL_FONT; cell.alignment=WRAP; cell.border=BORDER
    # coloreo tenue de la columna categoría
    c = cat_of(d)
    if c in CAT_FILL:
        ws.cell(row=i,column=7).fill=PatternFill("solid",fgColor=CAT_FILL[c])
ws.freeze_panes="A2"
ws.sheet_view.showGridLines=False

# =======================================================================
# HOJA 2 · FILTROS  (tabla con autofiltro para rastrear citas por cat/código)
# =======================================================================
wf = wb.create_sheet("Filtros")
FCOLS = [
    ("Categoría EPA","categoria_EPA",14),("Subcódigo","subcodigo",11),
    ("Fuente","fuente",22),("Habl.","hablante",7),("Ubicación","ubicacion",15),
    ("Evidencia","evidencia",11),("Confianza","confianza",11),
    ("Cita literal","strip",70),("Sentido atribuido","primary_framework",46),
]
wf.append([c[0] for c in FCOLS])
# ordenar para filtrado: por categoría, subcódigo, fuente
frows = sorted(rows, key=lambda d:(cat_of(d), d["subcodigo"], idx.get(d["fuente"],99)))
for d in frows:
    wf.append([d["categoria_EPA"],d["subcodigo"],DISPLAY.get(d["fuente"],d["fuente"]),
               d["hablante"],d["ubicacion"],d["evidencia"],d["confianza"],
               d["strip"],d["primary_framework"]])
nF=len(frows)+1
for j,(_,_,w) in enumerate(FCOLS,1):
    wf.column_dimensions[get_column_letter(j)].width=w
    h=wf.cell(row=1,column=j); h.font=HEAD_FONT; h.alignment=CENTER
for i in range(2,nF+1):
    for j in range(1,len(FCOLS)+1):
        c=wf.cell(row=i,column=j); c.font=CELL_FONT; c.alignment=WRAP; c.border=BORDER
ref=f"A1:{get_column_letter(len(FCOLS))}{nF}"
tab=Table(displayName="TablaCitas", ref=ref)
tab.tableStyleInfo=TableStyleInfo(name="TableStyleMedium2", showRowStripes=True,
                                  showColumnStripes=False, showFirstColumn=False, showLastColumn=False)
wf.add_table(tab)
wf.freeze_panes="A2"
wf.sheet_view.showGridLines=False
# nota de uso
wf.cell(row=nF+2,column=1,
    value="Usa las flechas de filtro en la fila de encabezado para rastrear citas por Categoría, Subcódigo, Fuente, Evidencia o Confianza.")
wf.cell(row=nF+2,column=1).font=SUB_FONT

# =======================================================================
# HOJA 3 · CATEGORÍAS  (definición · movimiento goffmaniano · 3 ejemplos)
# =======================================================================
DEFS = {
"C1": ("Disyuntiva entre decidir en nombre del estudiantado y reconocerlo como interlocutor crítico "
       "(«amigo crítico»). Lógica del «despotismo ilustrado» escolar: se actúa PARA el estudiante "
       "prescindiendo de su palabra.",
       "Collective framework que agrupa relatos donde la acción benevolente del adulto (strip) convive "
       "con la ausencia del estudiante como interlocutor (primary framework). Lectura tentativa: "
       "FABRICATION — contradicción pautada «todo por / sin». No acusa de mentira: analiza cómo el adulto "
       "re-presenta su propia escucha."),
"C2": ("La escucha adulta como articuladora de procesos recíprocos entre aprendizaje y desarrollo, que "
       "transforman la experiencia escolar.",
       "Collective framework del patrón articulador: strips donde la escucha produce reciprocidad (el "
       "adulto aprende del estudiante y viceversa). Lectura tentativa: KEYING — única categoría leída como "
       "patrón compartido; su cara negativa es la escucha subvalorada por edad (C2c)."),
"C3": ("Desfase entre prioridades institucionales y expectativas infantiles; la escucha como espacio "
       "liminal donde se negocian sentidos.",
       "Collective framework de la tensión de agendas: lo que el currículum / la institución prioriza "
       "(strip) frente al sentido que el adulto reconoce en lo que importa al estudiante (primary "
       "framework). Lectura tentativa: FABRICATION — desfase pautado de prioridades."),
"C4": ("Identidades en disputa (lo infantil ↔ lo escolar); la escucha adulta abre reconocimiento múltiple "
       "frente a la rigidez institucional.",
       "Collective framework de la disputa identitaria: strips donde el estudiante es nombrado desde dos "
       "marcos (niño/a vs. alumno/a) y el adulto significa el reconocimiento o la humillación. Lectura "
       "tentativa: FABRICATION — dos identidades que no cierran. Regla de corpus mediado: el adulto habla "
       "DE la identidad del estudiante."),
"C5": ("Integra participación central / marginal del currículum con su carácter ordinario / extraordinario; "
       "las voces suelen quedar periféricas y ocasionales, pero la escucha genuina puede volverlas "
       "estructurales y cotidianas.",
       "Collective framework del lugar de la voz: strips sobre dónde (centro/márgenes) y cuándo (ordinario/"
       "extraordinario) ocurre la participación, y el sentido que el adulto le da. Lectura tentativa: "
       "FABRICATION — tensión centro↔márgenes / ordinario↔extraordinario."),
}
# 3 ejemplos por categoría: (tipo, fuente_display, ubicacion, cita, lectura)
EJ = {
"C1":[
 ("Convergente","Director","P2 · apertura",
  "«uno hace todo por los alumnos, pero sin alumnos»",
  "Realiza el frame en su forma prototípica: el propio Director nombra la contradicción del despotismo "
  "ilustrado. Las dos lecturas investigadoras coinciden en leerlo como fabrication."),
 ("Divergente","Informe Final (investigador)","¶10",
  "«combatir esta mirada subalterna que al estudiantado se la ha etiquetado desde el adultocentrismo, "
  "teniendo en cuenta que yo mismo soy un adulto»",
  "Invierte la lectura por defecto: el adulto nombra y se incluye en el marco adultocéntrico para "
  "revertirlo (lucidez del marco, EM1). Abre la disputa: ¿basta nombrarlo para salir de C1?"),
 ("Mixto","Docente de Convivencia","[13:44]",
  "«yo lo entrevisto y levanto también un relato de lo que él señala y hago seguimiento … y ahí ellos se "
  "sienten de algún modo que están siendo controlados, no se sienten así a la deriva»",
  "Sostiene las dos caras a la vez: la escucha tiene forma de atención al niño y función de control "
  "(escucha-vigilancia, M-09). Irreductible a tutela pura o a cuidado puro."),
],
"C2":[
 ("Convergente","Profesor Jefe","P1 [25:25]",
  "«aparte de yo darle a entender mis problemas, ellos a su vez me dan a entender a mí sus problemas, y yo "
  "así también puedo entender por qué actuaste así en equis momento»",
  "Reciprocidad escucha↔comprensión enunciada por el propio adulto: keying nítido. Ambas posiciones "
  "lo leen como el patrón articulador de C2."),
 ("Divergente","Profesor Jefe","P2 [04:20]",
  "«el tema de la edad es bastante significativo … tienes personas con más de tres décadas de diferencia "
  "con los alumnos, la barrera comunicacional es muy distinta»",
  "La cara contraria al keying: la edad como barrera que subvalora y bloquea la reciprocidad (C2c). "
  "Tensiona la lectura optimista de la categoría."),
 ("Mixto","Director","L213",
  "«Me siento confiado en Lo Cañas, porque me escuchan … al que me escucha, y eso ¿por qué?, porque hemos "
  "personalizado las estrategias»",
  "El adulto aplica a sí mismo la escucha recíproca: a la vez escucha que vincula (C2a) y escucha que lo "
  "desarrolla a él (C2b). Reúne las dos subfiguras sin cerrar en una."),
],
"C3":[
 ("Convergente","Orientadora","[12:00]",
  "«a veces por el currículum te ves entrampado en ese tiempo de sentarte a conversar con los alumnos»",
  "Ancla casi prototípica: el tiempo/currículum como barrera a la escucha. Lectura convergente de ambos "
  "investigadores como desfase de agendas (fabrication)."),
 ("Divergente","Profesor Jefe","P2 [23:11]",
  "«estoy súper decepcionado del sistema … en el fondo estoy trabajando para el beneficio del Estado»",
  "Radicaliza el desfase: la prioridad no es ni el estudiante ni el aprendizaje, sino el Estado (JEC como "
  "guardería). Invierte el tono: de barrera lamentada a denuncia del sistema (EM1)."),
 ("Mixto","Director","P6",
  "«tenemos el recurso tiempo, pero no tenemos el recurso humano»",
  "Dos caras a la vez: el deseo de escuchar y la barrera estructural que lo impide. No resuelve si la falla "
  "es de voluntad o de recursos; reúne ambas posiciones."),
],
"C4":[
 ("Convergente","Docente (Mafalda)","[10:00]",
  "«me dio pena que ellos se sintieran menoscabados por los profes, que los humillaran, que no iban a ser "
  "nadie en la vida. Eso me afectó»",
  "Prototipo de C4c: la humillación docente como negación identitaria. Convergente: ambas lecturas la ven "
  "como no-reconocimiento (fabrication identitaria)."),
 ("Divergente","Docente de Convivencia","[45:38]",
  "«yo tengo más prejuicios en ese sentido, así que para mí me era más difícil que para ellos; ellos lo veía "
  "yo que lo asumían con mucha naturalidad»",
  "Invierte la jerarquía: los niños reconocen mejor que el adulto, que nombra su propio prejuicio etario "
  "(EM1). Tensiona la idea de que el reconocimiento lo abre el adulto."),
 ("Mixto","Orientadora","[07:15]",
  "«yo no le puedo corregir esa falta de ortografía al niño, porque es su creación. Si yo invado su espacio, "
  "no estoy respetando su individualidad»",
  "Sostiene norma escolar y reconocimiento identitario en el mismo gesto: la adulta suspende la corrección "
  "(norma) para respetar la individualidad (identidad). Las dos caras conviven."),
],
"C5":[
 ("Convergente","Docente (Mafalda)","[22:58]",
  "«habiendo una biblioteca que está muy bien complementada, no se utilice … cuando más se necesitaba que "
  "los niños … tengan un espacio más tranquilo, está cerrado»",
  "Prototipo de C5c: el espacio negado a los eximidos de religión (curso excluido). Convergente: participación "
  "confinada al margen."),
 ("Divergente","Docente (Mafalda)","[01:22]",
  "«estar también en silencio las veces que se necesitó. Traté de participar poco para que ellos tuvieran su "
  "espacio»",
  "Invierte el lugar de la voz: el adulto se retira para que la participación sea del centro de los "
  "estudiantes (EM1). La voz pasa de margen a centro por descentramiento adulto."),
 ("Mixto","Informe Taller Lo Cañas","¶12",
  "«se señalan como unidos o bien, como un equipo; pero al momento de realizar actividades … se tendían "
  "excluir algunas opiniones, a no respetar los turnos de habla o restarse de las actividades»",
  "Dos caras simultáneas: discurso de unión y exclusión efectiva de la voz. Reúne la lectura que celebra la "
  "participación y la que la audita."),
],
}

wc = wb.create_sheet("Categorías")
wc.sheet_view.showGridLines=False
wc.column_dimensions["A"].width=15
wc.column_dimensions["B"].width=30
wc.column_dimensions["C"].width=16
wc.column_dimensions["D"].width=62
wc.column_dimensions["E"].width=58
r=1
t=wc.cell(row=r,column=1,value="Las 5 categorías como collective frameworks goffmanianos"); t.font=TITLE_FONT
r+=1
s=wc.cell(row=r,column=1,value="Definición operacional (EPA) · movimiento de los códigos (relectura goffmaniana / TFA Pötschulat) · "
  "3 ejemplos paradigmáticos de la variabilidad de la categoría. Convergente = realiza el frame en su forma "
  "prototípica (ambos investigadores coinciden); Divergente = tensiona o invierte la lectura por defecto; "
  "Mixto = sostiene las dos caras a la vez (reúne ambas posiciones).")
s.font=SUB_FONT; s.alignment=WRAP; wc.merge_cells(start_row=r,start_column=1,end_row=r,end_column=5)
wc.row_dimensions[r].height=46
r+=2
for c in CATS:
    fill=PatternFill("solid",fgColor=CAT_FILL[c])
    # título de la categoría
    tc=wc.cell(row=r,column=1,value=CAT_TITLE[c]); tc.font=Font(name=FONT,bold=True,size=12,color="1F3A5F")
    wc.merge_cells(start_row=r,start_column=1,end_row=r,end_column=5)
    for col in range(1,6): wc.cell(row=r,column=col).fill=fill
    r+=1
    defi,mov=DEFS[c]
    lab=wc.cell(row=r,column=1,value="Definición operacional (EPA)"); lab.font=Font(name=FONT,bold=True,size=10)
    lab.alignment=TOPL
    v=wc.cell(row=r,column=2,value=defi); v.font=CELL_FONT; v.alignment=WRAP
    wc.merge_cells(start_row=r,start_column=2,end_row=r,end_column=5); wc.row_dimensions[r].height=46
    r+=1
    lab=wc.cell(row=r,column=1,value="Movimiento goffmaniano de los códigos"); lab.font=Font(name=FONT,bold=True,size=10)
    lab.alignment=TOPL
    v=wc.cell(row=r,column=2,value=mov); v.font=CELL_FONT; v.alignment=WRAP
    wc.merge_cells(start_row=r,start_column=2,end_row=r,end_column=5); wc.row_dimensions[r].height=72
    r+=1
    # encabezado de ejemplos
    hdrs=["Tipo","Fuente","Ubicación","Cita paradigmática (idea completa)","Lectura"]
    for j,h in enumerate(hdrs,1):
        hc=wc.cell(row=r,column=j,value=h); hc.fill=HEAD_FILL; hc.font=HEAD_FONT; hc.alignment=CENTER; hc.border=BORDER
    r+=1
    for tipo,fuente,ub,cita,lect in EJ[c]:
        wc.cell(row=r,column=1,value=tipo).font=Font(name=FONT,bold=True,size=10)
        wc.cell(row=r,column=2,value=fuente).font=CELL_FONT
        wc.cell(row=r,column=3,value=ub).font=CELL_FONT
        wc.cell(row=r,column=4,value=cita).font=Font(name=FONT,size=10,italic=True)
        wc.cell(row=r,column=5,value=lect).font=CELL_FONT
        for j in range(1,6):
            cc=wc.cell(row=r,column=j); cc.alignment=WRAP; cc.border=BORDER
        wc.row_dimensions[r].height=78
        r+=1
    r+=1  # espacio entre categorías

# =======================================================================
# HOJA 4 · SATURACIÓN  (matriz categoría × fuente, con totales)
# =======================================================================
by=collections.defaultdict(lambda: collections.Counter())
for d in rows:
    by[d["fuente"]][cat_of(d)]+=1
wsat=wb.create_sheet("Saturación")
wsat.sheet_view.showGridLines=False
wsat.cell(row=1,column=1,value="Saturación de cada frame por fuente (n.º de tramos codificados)").font=TITLE_FONT
wsat.merge_cells("A1:L1")
# encabezado
hdr=["Frame"]+[DISPLAY[s] for s in ORDER]+["Total","% del corpus"]
for j,h in enumerate(hdr,1):
    c=wsat.cell(row=3,column=j,value=h); c.fill=HEAD_FILL; c.font=HEAD_FONT; c.alignment=CENTER; c.border=BORDER
total_corpus=len(rows)
for i,cat in enumerate(CATS,4):
    wsat.cell(row=i,column=1,value=CAT_TITLE[cat].split(" · ")[0]+" · "+CAT_TITLE[cat].split(" · ")[1]).font=Font(name=FONT,bold=True,size=10)
    wsat.cell(row=i,column=1).fill=PatternFill("solid",fgColor=CAT_FILL[cat])
    for j,s in enumerate(ORDER,2):
        v=by[s][cat]
        cell=wsat.cell(row=i,column=j,value=v); cell.alignment=CENTER; cell.border=BORDER; cell.font=CELL_FONT
    # total y porcentaje por fórmula
    colfirst=get_column_letter(2); collast=get_column_letter(1+len(ORDER))
    tcell=wsat.cell(row=i,column=2+len(ORDER))
    tcell.value=f"=SUM({colfirst}{i}:{collast}{i})"; tcell.alignment=CENTER; tcell.border=BORDER
    tcell.font=Font(name=FONT,bold=True,size=10)
    pcell=wsat.cell(row=i,column=3+len(ORDER))
    totcol=get_column_letter(2+len(ORDER))
    pcell.value=f"={totcol}{i}/{total_corpus}"; pcell.number_format="0.0%"; pcell.alignment=CENTER; pcell.border=BORDER; pcell.font=CELL_FONT
# fila de totales por fuente
trow=4+len(CATS)
wsat.cell(row=trow,column=1,value="Total tramos").font=Font(name=FONT,bold=True,size=10)
for j,s in enumerate(ORDER,2):
    col=get_column_letter(j)
    cell=wsat.cell(row=trow,column=j,value=f"=SUM({col}4:{col}{3+len(CATS)})")
    cell.alignment=CENTER; cell.border=BORDER; cell.font=Font(name=FONT,bold=True,size=10)
gt=wsat.cell(row=trow,column=2+len(ORDER))
gt.value=f"=SUM(B{trow}:{get_column_letter(1+len(ORDER))}{trow})"; gt.alignment=CENTER; gt.border=BORDER
gt.font=Font(name=FONT,bold=True,size=10)
wsat.column_dimensions["A"].width=42
for j in range(2,2+len(ORDER)): wsat.column_dimensions[get_column_letter(j)].width=13
wsat.column_dimensions[get_column_letter(2+len(ORDER))].width=9
wsat.column_dimensions[get_column_letter(3+len(ORDER))].width=13
# nota
nrow=trow+2
wsat.cell(row=nrow,column=1,value=("C5 (participación) es el frame más saturado del corpus y C3 (desfase de prioridades) "
  "el menos. La saturación se distribuye de forma desigual por fuente: los docentes de aula (Profesor Jefe, "
  "Mafalda, Convivencia) concentran C5 y C2; el Informe Final del investigador concentra C1/C4 (lucidez del marco)."))
wsat.cell(row=nrow,column=1).font=SUB_FONT; wsat.cell(row=nrow,column=1).alignment=WRAP
wsat.merge_cells(start_row=nrow,start_column=1,end_row=nrow,end_column=2+len(ORDER))
wsat.row_dimensions[nrow].height=60

print("Categorías y Saturación OK.")
print("OUTPATH", OUT)
wb.save(OUT)
