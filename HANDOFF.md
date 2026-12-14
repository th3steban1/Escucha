# Handoff — proyecto Escucha · sesión 2026-12-14

**Propósito de este documento.** Traspaso de estado para alinear el proyecto. Esta sesión trabajó sobre la
rama `claude/tender-maxwell-uph75k`, que **se derivó y no está del todo actualizada** respecto del estado
real del proyecto (Drive incluido). Este handoff es una **vista derivada** del memorándum y del trabajo de
la sesión; la fuente de verdad de las decisiones es `memorandum.md`.

**Rama:** `claude/tender-maxwell-uph75k` (repo `th3steban1/Escucha`). Todos los entregables de abajo están
commiteados y pusheados ahí.

---

## 1. Qué es el proyecto (una línea)
Paper "Escucha adulta y participación estudiantil" (Fica-Pinol & Figueroa-Céspedes): estudio de caso
cualitativo sobre la **escucha adulta** en una autoevaluación escolar inclusiva (Colegio Lo Cañas). Fase
actual: preparar el corpus y el motor de codificación antes de etiquetar.

## 2. Corpus (estado real acordado esta sesión)
**Corpus PRINCIPAL = entrevistas + informes de prácticas.**

### 2.1 Entrevistas — 6 entrevistas / 5 participantes (todas auditadas esta sesión)
| Entrevista | Diarización | Auditoría | Árbitro | Críticos |
|---|---|---|---|---|
| Director | patrón (E/P contra oído) | — (patrón) | oído humano | — |
| Orientadora | AI Studio | ✅ `auditadas/Entrevista-Orientadora-AUDITADA.docx` | crudo PinPoint | 4 |
| Mafalda | AI Studio | ✅ `auditadas/Entrevista-Mafalda-AUDITADA.docx` | crudo PinPoint | 0 |
| Docente Convivencia | AI Studio | ✅ `auditadas/Entrevista-Docente-Convivencia-AUDITADA.docx` | crudo PinPoint | 1 |
| Profesor Jefe I | AI Studio | ✅ `auditadas/Entrevista-Profesor-Jefe-I-AUDITADA.docx` | SIN crudo (solo estructura) | 0 |
| Profesor Jefe II | AI Studio | ✅ `auditadas/Entrevista-Profesor-Jefe-II-AUDITADA.docx` | crudo PinPoint | 0 |

Las 2 entrevistas de 2024 (equipo desarrollador) **no corren** en el corpus (ver M-02).

### 2.2 Informes de prácticas (corpus principal; en Drive)
Carpeta Drive: https://drive.google.com/drive/folders/1RQyfVTkZUTN_D2l1QL14AW8zkXCeopQH
- ✅ **Proyecto de Práctica** (2018) → texto materializado en `insumos/informes-practicas/proyecto-de-practica.md`
- ⏳ **Informe Final de Práctica Profesional** (1.6 MB, id `1qsVVFfZBRl_9rAjCvTa2FfSR63Wh_4k-`) → falta ingestar texto
- ⚠️ **Informe_Lo_Cañas** (85.6 MB, id `1zVvPJJ6QJPSjIUZXSfCdugblnxp5ahvy`) → demasiado pesado para git; ingestar solo texto o dejar como referencia

## 3. Libro de códigos y motor de análisis
- **Libro de códigos** = recodificación **EPA de 5 categorías** (fuente: `insumos/congreso/ponencia-EPA.txt`,
  `presentacion-EPA.txt`). Nació de análisis temático-narrativo (Riessman), NO goffmaniano.
- **Motor** = adaptación goffmaniana de `/code-to-code` basada en el **Transcript Frame Analysis** de
  Pötschulat (2026). Documento metodológico autónomo: `insumos/code-to-code-escucha-goffmaniano.md`.
  Correspondencia: strip ≈ ancla literal; primary framework ≈ sentido atribuido; collective framework ≈
  categoría EPA; keying = patrón; fabrication = contradicción pautada; 3 frames = 3 fases.
- **Ficha de la fuente metodológica:** `insumos/fichas/ficha-Potschulat-2026.md` (dictamen: CONTRIBUYENTE
  REAL ALTO).

## 4. Decisiones connotadas (memorandum.md)
- **M-01** (2026-12-13): reanclar "escucha adulta" como objeto + fundamentar el relato retrospectivo
  (perezhivanie + frames de Goffman). Cerrado.
- **M-02** (2026-12-14): cristalizar con Ignacio; de un *giro de tensiones* a uno que *reporta la operación*
  (hacerse cargo); las 2024 no corren pero gatillaron la recod 2025; corpus = principal, reflexiones =
  secundarias. **Estado abierto** (se cierra tras la reunión). Un punto marcado "por confirmar" (ver §6).

## 5. Entregables producidos esta sesión (todos en la rama)
- 2 docx auditados nuevos: Profesor Jefe I y II (`insumos/entrevistas/auditadas/`).
- `insumos/entrevistas/diccionario-transcripcion.md` actualizado (registro de las 6 auditorías + notas de método).
- `insumos/fichas/ficha-Potschulat-2026.md` (fichaje-plural).
- `insumos/code-to-code-escucha-goffmaniano.md` (documento metodológico autónomo).
- `insumos/congreso/agenda-cristalizacion-ignacio.md` (7 puntos para la reunión).
- `insumos/informes-practicas/` (manifiesto + Proyecto de Práctica materializado).
- `memorandum.md` (entrada M-02).

## 6. Pendientes y decisiones abiertas
**Decisiones del usuario pendientes:**
1. **Validar el punto "por confirmar" de M-02:** ¿el "cambio de títulos" = reformular las 5 categorías EPA
   hacia un registro de "operación/hacerse cargo", o se mantienen los títulos y cambia el modo de reportar?
2. **Anonimización** (acordado como no bloqueante): criterio único para nombres reales acumulados (Luis
   Mansilla, Pato, Nicole, Hugo, Bastián, Martín). Aplicable sobre los docx auditados.
3. **Formato E:/P:** (no bloqueante): unificar Mafalda (quedó Esteban:/Mafalda:) al resto (E:/P:).

**Tareas técnicas pendientes:**
- Ingestar texto de los 2 informes restantes (Informe Final de Práctica; texto de Lo_Cañas).
- Verificaciones "con audio" acumuladas en el diccionario (solo el usuario, de oído).
- Reunión de cristalización con Ignacio → volcar citas a la agenda y al documento metodológico; cerrar M-02.

## 7. Alineación de la rama (lo que este handoff ayuda a resolver)
Esta rama está derivada y desalineada en al menos estos puntos; conviene reconciliar:
- **`ESTADO-PROYECTO.md`** del repo quedó desactualizado: no refleja las 6 auditorías, la ficha, el
  documento metodológico ni M-02. Debería regenerarse desde este handoff + `memorandum.md`.
- **Drive vs repo (transcripciones):** en Drive hay versiones **Definitivas** (subcarpeta "Transcripciones
  Entrevista": Director, Orientadora, Mafalda, Profesor Jefe, Docente Convivencia) que pueden diferir de las
  **AUDITADAS** del repo. Hay que decidir cuál es la canónica para codificar (sugerencia: las auditadas del
  repo, con las correcciones ya marcadas, salvo que las Definitivas ya incorporen esas correcciones).
- **Informes de prácticas:** recién incorporados como corpus principal; faltan 2 por ingestar.

## 8. Próximo paso sugerido
Tras cerrar §6.1 y la reunión con Ignacio: correr `/code-to-code` con la especificación goffmaniana sobre
la primera fuente (sugerido: el **Director**, patrón ya diarizado contra oído), en modo tramo a tramo con
pausa de auditoría humana.

---
*Vista derivada generada por pepe-grillo el 2026-12-14. Fuente de verdad de decisiones: `memorandum.md`.*
