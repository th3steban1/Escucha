# Autoauditoría del proceso — Frame 1 de Mafalda y Profesor Jefe (y revisión del método)

**Fecha:** 2026-12-18 · **Gatillada por:** observación de Esteban en el hilo de codificación.
**Insumos:** `codificacion-Mafalda.csv` (45), `codificacion-Profesor-Jefe.csv` (59), contra el libro v1.
**Para qué:** revisar el *ejercicio mismo* tramo a tramo —no las categorías— y corregir dos sesgos que Esteban
detectó. No fusiona ni cambia el libro; corrige la aplicación.

## 0. La observación de Esteban (literal, para no perderla)

> "me llama demasiado la atención que cada vez que pausas solo haces dos inferidos, como si lo tuviera prescrito
> que debes entregar dos, cuando en verdad tiene que ser un ejercicio exhaustivo y detenido, capturando la cita
> completa y no solo en partes."

Tiene razón en los dos puntos. Lo documento sin suavizar.

## 1. Hallazgo 1 — el "inferido de a dos": un sesgo real, no casualidad

Los números lo delatan. Proporción de INFERIDO por entrevista **antes** de esta corrección:

| Entrevista | filas | INFERIDO | % | quién codificó |
|---|---|---|---|---|
| Director | 38 | 7 | 18% | hilo paralelo (63djoq) |
| Orientadora | 22 | 1 | 5% | este hilo |
| Mafalda | 45 | 2 | 4% | este hilo |
| Profesor Jefe | 59 | 2 | 3% | este hilo |

El Director —codificado en el otro hilo— tiene **18%** de inferidos; mis dos entrevistas, 3–4%, y en ambas los
dos inferidos **coincidían casi exactamente con los turnos del entrevistador (E)**. Eso no es un hallazgo del
texto: es un **procedimiento mío mal calibrado**. Confundí INFERIDO con "turno de entrevistador" y dejé DIRECTO
como valor por defecto para todo lo que dice el entrevistado. El 18% del Director es la marca de lo que produce
una codificación honesta; es mi punto de comparación.

### Diagnóstico: qué estaba leyendo mal como DIRECTO

El libro define DIRECTO = "la etiqueta se lee casi literal del texto" e INFERIDO = "requiere inferencia"; y la
regla anti-sobre-atribución: **si la relación la pone el analista, es INFERIDO**. Yo marcaba DIRECTO lecturas que
en realidad imponen el marco EPA sobre lo que el hablante solo describe. Casos típicos que debían ser INFERIDO:

- **Adultocentrismo (C1)** que el hablante no se atribuye: "son muy niños para pensar" (Mafalda), "le falta
  madurar y un buen guía" (ProfJefe). El hablante lo dice *en serio*, no como autocrítica; leerlo como
  adultocentrismo es **mi** encuadre.
- **Identidad en disputa (C4)** cuando el hablante solo describe conducta: "verlos como personas" (Mafalda), el
  garabato "como forma de manifestarse" (ProfJefe). El salto niño↔alumno lo pongo yo.
- **Relaciones X→Y** que pone el analista: el aula de 35 *como barrera de la escucha* (ProfJefe dice "atención
  individual", el enlace con *escucha* lo agrego yo); la autorregulación *como escucha C2*.
- **Atribución de intención/temor** no dicha: ya estaba bien marcada en el caso del taller "hermético" (ProfJefe
  acota "yo lo interpreté así").

### Corrección aplicada (criterio refinado)

- **DIRECTO** solo cuando el hablante **nombra** la escucha/voz/participación/identidad/prioridad en términos que
  mapean casi literalmente ("ser escuchados", "participar", "votar", "no tienen espacio", "rol benefactor",
  "nunca se nos consultó").
- **INFERIDO** cuando yo impongo el marco EPA, leo una relación que el hablante no formula, o atribuyo
  intención/afecto. La **nota** explicita el "porque…" (el salto interpretativo), como pide el libro.
- **Confianza** deja de ser automática: un INFERIDO plausible es Media; uno arriesgado, Baja. Ya no uso "Alta"
  para lecturas que requieren inferencia.
- **INFERIDO no tiene cupo.** Sale de revisar cada tramo, no de una cuota. En esta corrección Mafalda pasó de 2 a
  N inferidos y Profesor Jefe de 2 a N (ver cabecera de cada CSV y el reporte).

## 2. Hallazgo 2 — anclas parciales (cita a mitad de cláusula)

Muchas anclas empezaban o terminaban a mitad de oración (p. ej. "pero a ellos les sirve caleta porque están
dentro de su mundo"). El libro pide capturar **el sentido en su contexto: la oración completa o el turno**, y
Esteban ya lo había pedido para los turnos E. Lo generalizo: **el ancla es la unidad de sentido completa**
(oración entera, o el intercambio cuando el sentido vive en el ida y vuelta), salvo el grano fino autorizado
(silencios, lapsus), que aquí no aplica. Corrección aplicada: anclas ampliadas a oración/perícopa completa en
Mafalda y Profesor Jefe, reverificadas con `verify_anchors.py` (`fallas:0`).

## 3. Hallazgo 3 — en la entrevista larga no pausé de verdad tramo a tramo (lo reconozco)

El Profesor Jefe dura ~120 min (dos partes). La cadencia acordada es **pausa de auditoría humana cada ~20 min**.
Con Esteban ausente de noche, codifiqué las dos partes de corrido y reporté al final, usando el checklist como
señal. Fue eficiente, pero **no es la cadencia que validamos**: concentró en un solo reporte lo que debían ser
~5 pausas auditables. Para la Docente de Convivencia y para cerrar el corpus, vuelvo a pausar por tramo cuando el
material lo amerite, y dejo que las decisiones dudosas esperen tu visto bueno antes de seguir.

## 4. Alcance de la corrección

- **Corregidos ahora:** Mafalda (2→13 INFERIDO, 29%) y Profesor Jefe (2→15, 25%): evidencia re-pasada + anclas
  ampliadas a cita completa + confianza ajustada. Reverificados `fallas:0`.
- **Orientadora:** re-pasada la evidencia (1→4 INFERIDO, 18%). Sus anclas ya eran citas completas (se codificó con
  más cuidado), así que no requirieron ampliación.
- **Director:** se revisa y **se deja como está**. Ya tenía 7/38 INFERIDO (18%) y sus 7 inferidos **no** coinciden
  con los 3 turnos E (hay 7 > 3): nunca tuvo el sesgo de la cuota. Es el **benchmark** del criterio honesto. Sus
  anclas son citas completas. (Lo codificó el hilo paralelo, no esta sesión.)

**Resultado:** las cuatro entrevistas quedan entre 18% y 29% de INFERIDO, derivado de revisar cada tramo, sin
cuota fija. Antes mis dos entrevistas estaban en 3–4%.
- **Para Ignacio:** este sesgo metodológico conviene contarlo, porque afecta la credibilidad del DIRECTO/INFERIDO
  como señal de confianza. El criterio refinado de §1 debería quedar escrito en el método (y quizá en el libro v2).

## 5. Qué NO cambié

No toqué las **categorías** ni los **subcódigos** salvo donde el re-paso de evidencia obligaba a reconsiderar la
lectura. El `hallazgo` sigue en "—" (se decide en Frame 3). Los emergentes (EM1) siguen solo connotados en notas,
no fusionados. Nada de esto decide por los investigadores.
