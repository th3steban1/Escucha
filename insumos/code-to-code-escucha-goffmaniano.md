# Code-to-Code *Escucha* — especificación goffmaniana del motor de etiquetado

**Qué es este documento.** Una especialización, project-specific, del motor genérico `/code-to-code`
para el proyecto *Escucha adulta* (paper "Escucha adulta y participación estudiantil", Fica-Pinol &
Figueroa-Céspedes). No reemplaza al motor genérico: fija sus variables de sesión (libro de códigos,
unidad, salidas, reglas) para este corpus y este marco. Es un **documento metodológico para leer,
validar y ajustar ANTES de codificar**; no es configuración ejecutable.

**Estado:** borrador para validación (Esteban + Ignacio). No se ha codificado ninguna entrevista bajo
esta especificación todavía.

---

## 1. Fundamento

Dos fuentes se cruzan:

- **Libro de códigos** = la **recodificación EPA de 5 categorías** (`insumos/congreso/ponencia-EPA.txt`,
  `presentacion-EPA.txt`). Es el conjunto de categorías interpretativas sobre la escucha adulta.
- **Motor de análisis** = el **Transcript Frame Analysis (TFA)** de Pötschulat (2026), que da la gramática
  goffmaniana para operar ese libro (ver `insumos/fichas/ficha-Potschulat-2026.md`).

> **Advertencia de origen (no borrar).** Las 5 categorías EPA fueron construidas mediante **análisis
> temático-narrativo (Riessman, 2008)**, NO goffmaniano (ponencia EPA, §Metodología). El anclaje
> goffmaniano de este documento es, por tanto, un **re-encuadre a posteriori**. Esto es legítimo como
> segunda lectura, pero obliga a: (a) no presentar las categorías como si hubieran nacido del TFA;
> (b) tratar los puntos del §7 como genuinamente abiertos. El estatuto goffmaniano de la propia
> recodificación 2025 es uno de ellos.

### 1.1 Corpus principal (M-02)

El corpus que se codifica bajo esta especificación es:

- **6 entrevistas / 5 participantes** (ya diarizadas y auditadas): Director, Orientadora, Mafalda,
  Profesor Jefe I, Profesor Jefe II, Docente de Convivencia.
- **Los informes de prácticas** (en Drive — pendientes de incorporar al repo): corpus **principal**, no
  triangulación. Son documentos; se codifican con la misma gramática TFA (un documento también tiene
  *strips* y *primary frameworks*; Pötschulat, 2026, p.1154, prevé extender el método a notas de campo,
  imágenes y mapas).

**No se codifican** (quedan como reflexión del proceso): las 2 entrevistas de diciembre 2024 al equipo
desarrollador (ver agenda de cristalización, Punto 4). Nota reflexiva: los informes de prácticas son del
propio investigador-tallerista, lo que intensifica el punto de reflexividad del §7 (doble rol).

## 2. Correspondencia de conceptos (TFA ↔ code-to-code ↔ EPA)

| TFA (Pötschulat) | code-to-code (genérico) | En este proyecto |
|---|---|---|
| **strip** — ocurrencia que el participante trae (verbos "yo hice/vi/escuché/viví") | **ancla literal** (fragmento verbatim) | el tramo del turno donde el adulto nombra una práctica/situación de escucha |
| **primary framework** — sentido que el participante le atribuye | la **interpretación** del tramo | cómo el adulto significa esa práctica de escucha |
| **collective framework** — paraguas transversal (del investigador) | la **categoría/código** | una de las **5 categorías EPA** |
| **keying** — patrón compartido | (hallazgo) | regularidad de escucha entre participantes |
| **fabrication** — contradicción pautada entre strip y primary framework | (hallazgo) | tensión entre lo que el adulto dice hacer (escuchar) y el sentido que revela |
| **frame** — cada paso es un encuadre | las **fases** del recorrido | las 3 fases del §4 |

## 3. Libro de códigos (fijo) — las 5 categorías EPA

Cada categoría es un *collective framework*. Se indica su lectura TFA tentativa (keying/fabrication),
sujeta a validación (§7, punto 5).

1. **"Todo por los niños, pero sin los niños"** — disyuntiva entre decidir *en nombre del* estudiantado
   y reconocerlo como interlocutor crítico (amigo crítico; "cerrar la boca, abrir ojos y oídos").
   *Lectura TFA:* **fabrication** (se hace "todo por" ellos pero "sin" ellos).
   *Cita prototípica (PPTX, slide 6):* "La escuela funciona a veces con ese lema del despotismo ilustrado
   […] uno hace todo por los alumnos, pero sin alumnos."
2. **Escucha hacia el aprendizaje o hacia el desarrollo** — la escucha como articuladora de procesos
   recíprocos que transforman la experiencia escolar.
   *Lectura TFA:* **keying** (patrón articulador).
   *Cita prototípica (slide 7):* "Una de las pocas instancias que existen para escuchar la voz de los
   estudiantes es el centro de alumnos. Pero como son alumnos tan chiquititos, como que no se les tomó
   en serio…"
3. **"Lo importante para ellos, lo importante para nosotros"** — desfase entre prioridades
   institucionales y expectativas infantiles; escucha como espacio liminal.
   *Lectura TFA:* **fabrication** (desfase de prioridades).
   *Cita prototípica (slide 8):* "a veces por el currículum te ves entrampado en ese tiempo de sentarte
   a conversar con los alumnos…"
4. **Identidad en tanto infancias o en tanto escuela** — identidades en disputa; reconocimiento múltiple
   frente a rigidez institucional (garabato naturalizado; memes; "no humillar").
   *Lectura TFA:* **fabrication** (dos identidades en disputa).
   *Cita prototípica (slide 9):* "…demostrarle que tienen un adulto que sí los va a escuchar, que no los
   va a humillar…"
5. **Participación en el centro o en las afueras del currículum** — voces periféricas/ocasionales vs.
   estructurales/cotidianas (eximidos de religión; curso estigmatizado).
   *Lectura TFA:* **fabrication** (centro vs. márgenes).
   *Cita prototípica (slide 10):* "…el curso objetivo se encontraba en sí misma en una situación de
   exclusión (los eximidos de religión), y estigmatizado como uno de los cursos más problemáticos…"

**Código emergente:** se permite proponer categorías emergentes (como en el motor genérico), pero NO se
fusionan con las 5 EPA sin decisión explícita de los investigadores; se registran aparte como
"candidatas", para la reunión de cristalización.

## 4. Las tres fases (frames de Pötschulat)

**Frame 1 — Etiquetado tramo a tramo (por entrevista).**
Recorrer cada entrevista turno a turno. En cada tramo con contenido de escucha, separar:
- el **strip** (ancla literal: la ocurrencia que el adulto trae), y
- el **primary framework** (el sentido que le atribuye).
Asignar una (o excepcionalmente más de una) de las 5 categorías EPA. Registrar `DIRECTO`/`INFERIDO`,
confianza (Alta/Media/Baja) y el hablante (E/P/OTRO, ya diarizado y auditado). Pausa de auditoría humana
por tramos, como ya se hace.

**Frame 2 — Cuentas colectivas.**
Mirar a través de las 6 entrevistas y agrupar strips+primary frameworks bajo cada categoría EPA
(collective framework). Al cierre, cada tramo codificado pertenece a una categoría.

**Frame 3 — Hallazgos (keyings y fabrications).**
Dentro de cada categoría, identificar:
- **keyings:** patrones de escucha compartidos por varios participantes;
- **fabrications:** contradicciones pautadas entre lo que los adultos dicen hacer (escuchar) y el
  sentido que sus propios relatos revelan.
Estos hallazgos son el material de la sección de Resultados del paper.

## 5. Salida (CSV + Excel opcional)

Por tramo, el motor genérico produce `etiqueta + fragmento + asidero`. Esta especialización añade
columnas:

| columna | contenido |
|---|---|
| `fuente` | Director / Orientadora / Mafalda / ProfJefe-I / ProfJefe-II / Convivencia / informe-practica-<n> |
| `ubicacion` | [MM:SS] del tramo (entrevistas) · página/§ (informes de prácticas) |
| `hablante` | E / P / OTRO (entrevistas) · autor del informe (informes) |
| `strip` | ancla literal (verbatim) |
| `primary_framework` | sentido atribuido por el participante |
| `categoria_EPA` | 1–5 (o "emergente: <nombre>") |
| `evidencia` | DIRECTO / INFERIDO |
| `confianza` | Alta / Media / Baja |
| `hallazgo` | keying / fabrication / — (se completa en Frame 3) |
| `nota` | tensiones, dudas, candidata a cita para Ignacio |

## 6. Reglas de blindaje (anti-sobreatribución, anti-alucinación)

Heredadas del motor genérico y reforzadas por la ficha de Pötschulat:

1. **El strip es siempre literal y verificable.** Nunca se parafrasea el ancla. (code-to-code + TFA)
2. **DIRECTO vs INFERIDO** marca la *lectura*, no el ancla. Revisar primero lo INFERIDO y lo de confianza
   Baja.
3. **Una fabrication NO acusa de mentira.** "fabrications are not about claiming that the participants'
   account is […] 'false'" (Pötschulat, 2026, p.1148). Se analiza la *representación* de la realidad del
   adulto, no su veracidad. Salvaguarda ética central (hay contenido sensible sobre estudiantes en el
   corpus).
4. **El corpus son adultos hablando *de/por* los estudiantes.** El collective framework agrega cuentas
   de **adultos sobre la escucha**, no voz estudiantil directa. No atribuir a los estudiantes lo que el
   adulto enuncia sobre ellos.
5. **El puente EPA↔TFA es adaptación propia del equipo**, no una propuesta de Pötschulat (que no conoce
   el proyecto ni las categorías). Escribirlo así siempre.
6. **Reflexividad en cada frame.** El investigador (Esteban) fue además tallerista en la escuela; su
   "personal front" (Goffman) se connota, no se oculta (Pötschulat, 2026, p.1150; Haraway, 1988).

## 7. Puntos de anclaje goffmaniano abiertos

Se tratan en detalle en `insumos/congreso/agenda-cristalizacion-ignacio.md` (agenda de la reunión de
cristalización). En síntesis: (1) estatuto goffmaniano de la recodificación 2025; (2) composición del
corpus — **resuelto (M-02)**: 6 entrevistas + informes de prácticas como corpus principal, 2024 fuera;
queda alinear el paper; (3) voz estudiantil mediada; (4) las 2 entrevistas 2024 como **origen reflexivo**
de la recodificación — reformulado (M-02); (5) la asimetría keying/fabrication entre categorías; (6) la
reunión misma como acto de cristalización.

## 8. Qué falta antes de codificar

- Validar este documento con Ignacio (reunión de cristalización).
- Resolver (o dejar explícitamente en suspenso y documentado) los puntos del §7.
- **Incorporar los informes de prácticas al repo** (bajarlos del Drive) y darles un identificador
  (`informe-practica-<n>`); sin ellos el corpus principal está incompleto.
- Decidir anonimización y formato E:/P: (ya acordado como no bloqueante).
- Entonces: correr `/code-to-code` con esta especificación sobre la primera fuente (sugerido: el
  Director, por ser patrón ya diarizado contra oído).
