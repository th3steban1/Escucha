# Handoff de sesión — 2026-12-14

Traspaso de **esta sesión** (no del proyecto completo). Rama: `claude/tender-maxwell-uph75k`
(repo `th3steban1/Escucha`). Todo lo de abajo está **commiteado y pusheado** en esa rama.

## En qué avanzó la sesión
1. **Auditoría de las 2 últimas entrevistas** (quedó auditado el corpus de 6 entrevistas / 5 participantes):
   - Profesor Jefe I — 9 comentarios in situ. Diarización impecable; SIN crudo PinPoint (auditada solo por
     estructura + cotejo). 0 críticos.
   - Profesor Jefe II — 7 comentarios. CON crudo PinPoint; reconstrucción de alta calidad. 0 críticos.
2. **Ficha de Pötschulat (2026)** con `/fichaje-plural` → fuente metodológica del motor goffmaniano.
3. **Documento metodológico** de la adaptación goffmaniana de `/code-to-code` (autónomo, no ejecutable).
4. **Agenda de cristalización con Ignacio** (7 puntos de anclaje goffmaniano abiertos, con la cita a
   capturar en cada uno).
5. **Informes de prácticas incorporados** como corpus principal desde el Drive (1 materializado, 2
   registrados).

## Qué se decidió
- **M-02** (en `memorandum.md`, connotado con `/pepe-grillo`): hacer una reunión de **cristalización con
  Ignacio**; giro de un encuadre de *tensiones* a uno que *reporta la operación* (hacerse cargo); las 2
  entrevistas de 2024 **no corren** en el corpus pero gatillaron la recodificación 2025; el corpus es lo
  principal y estas reflexiones son secundarias. **Estado abierto** (se cierra tras la reunión).
  - Un punto quedó **"por confirmar"**: si el "cambio de títulos" reformula las 5 categorías EPA o solo el
    modo de reportarlas.
- **Corpus principal = 6 entrevistas + informes de prácticas** (no solo triangulación). Resuelve los puntos
  2 y 4 de la agenda.
- **Libro de códigos** = recodificación EPA de 5 categorías. **Motor** = Transcript Frame Analysis
  (Pötschulat). Anonimización y formato E:/P: quedaron como **no bloqueantes**.

## Dónde están los archivos (rama `claude/tender-maxwell-uph75k`)
- `insumos/entrevistas/auditadas/Entrevista-Profesor-Jefe-I-AUDITADA.docx`
- `insumos/entrevistas/auditadas/Entrevista-Profesor-Jefe-II-AUDITADA.docx`
- `insumos/entrevistas/diccionario-transcripcion.md` (registro de auditorías + notas de método, actualizado)
- `insumos/fichas/ficha-Potschulat-2026.md`
- `insumos/code-to-code-escucha-goffmaniano.md`
- `insumos/congreso/agenda-cristalizacion-ignacio.md`
- `insumos/informes-practicas/README.md` (manifiesto con IDs de Drive)
- `insumos/informes-practicas/proyecto-de-practica.md` (texto materializado)
- `memorandum.md` (entrada M-02)
- `HANDOFF.md` (este archivo)

## Commits de la sesión (más reciente primero)
```
dd5768d  Handoff de sesión + informes de prácticas (corpus principal) desde Drive
0a6f1f8  Corpus principal = 6 entrevistas + informes de prácticas; cierre de puntos 2 y 4 (M-02)
a5cf911  Memorándum M-02: cristalizar con Ignacio (giro de tensiones -> reportar la operación)
64017d4  Code-to-code goffmaniano (doc metodológico) + agenda de cristalización con Ignacio
d55d201  Ficha Pötschulat (2026) con fichaje-plural: fuente metodológica del motor goffmaniano
c420000  Auditoría Profesor Jefe Parte II: docx con 7 comentarios in situ + diccionario
0633414  Auditoría Profesor Jefe Parte I: docx con 9 comentarios in situ + diccionario
```

## Qué queda pendiente (para la próxima sesión)
- Validar el punto "por confirmar" de M-02.
- Ingestar el texto de los 2 informes restantes (Informe Final de Práctica 1.6 MB; Informe_Lo_Cañas 85.6 MB
  — solo texto, no el binario). IDs en `insumos/informes-practicas/README.md`.
- Reunión de cristalización con Ignacio → volcar citas y cerrar M-02.
- Verificaciones "con audio" del diccionario (solo el usuario).
- Luego: correr `/code-to-code` con la especificación goffmaniana (empezar por el Director).

## Nota de alineación (por qué este handoff)
La rama está derivada y desalineada: `ESTADO-PROYECTO.md` NO refleja lo de esta sesión (habría que
regenerarlo). Además, en el Drive existen versiones **Definitivas** de las entrevistas (subcarpeta
"Transcripciones Entrevista") que pueden diferir de las **AUDITADAS** del repo: decidir cuál es la canónica
antes de codificar.
