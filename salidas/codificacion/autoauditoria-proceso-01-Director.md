# Autoauditoría del proceso — tras Frame 1 del Director

> **Procedencia (reconciliación 2026-12-18):** este documento se produjo en el hilo paralelo de codificación
> (`claude/project-thread-63djoq`, "Codificar entrevistas e informes", detenido el 15). Se incorpora aquí, al
> hilo único de codificación, porque sus hallazgos son válidos y alimentan la reunión con Ignacio. Sus decisiones
> quedan connotadas en el memo (M-11, M-12). El `codificacion-Director.csv` canónico es el de ESTE hilo (38
> tramos: 35 P + 3 E portados desde aquí); el CSV de 31 tramos del hilo paralelo queda superado.

**Fecha:** 2026-12-15 · **Insumo:** `codificacion-Director.csv` (31 tramos, anclas verificadas) contra libro v1.
**Para qué:** antes de seguir al siguiente bloque, registrar lo aprendido que conviene incorporar —por
**saturación** o por **nueva cita**—, y lo que debería ajustarse en el libro/método (insumo para la reunión con
Ignacio). No fusiona ni cambia el libro por sí solo: **propone**.

## 1. La lectura keying/fabrication NO se sostiene por categoría (hallazgo para agenda Ignacio, punto 5)
El libro v1 fijó, tentativamente, **C2 = keying** y **C1/C3/C4/C5 = fabrication**. El Director lo desmiente:
- **C2** sí operó como *keying* (reciprocidad; escucha → confianza/aprendizaje). Confirma.
- **C5** apareció en **las dos caras**: *fabrication* (participación de fachada, talleres "armados" sin consultar,
  T169) y *keying* (acogida de iniciativas, apelación de la sanción, definición de participación genuina;
  T165/T171/T189).
- **C1** igual: *fabrication* (despotismo ilustrado, T5) pero con *keying*/reconocimiento (apelación, T189;
  "lo puse a regañadientes… pero lo puse", T113).

> **Recomendación:** que la v2 **no fije keying/fabrication a priori por categoría**; se determina en **Frame 3
> por patrón de tramo**. La asimetría es por tramo, no por código.

## 2. "Escucha" es un eje transversal, no propiedad de una categoría
El acto "escuchar" ancla tramos en C1, C2 y C3 por igual. Cabe pensar la **escucha como el hilo** y las 5 EPA
como **modos** de esa escucha. Candidato a **nota metodológica** (eventual meta-código), NO a fusión sin decisión.

## 3. Patrón emergente fuerte: la autocrítica adultocéntrica (el participante hace su propia *fabrication*)
El Director **nombra su propio marco/sesgo**: "todo por los alumnos, pero sin alumnos" (T5); "a regañadientes…
cómo se me ocurría darle la palabra a mocosos" (T113); "los talleres los diseñaste tú… no les preguntaste a
ninguno de los chicos" (T169). El *strip* y la *fabrication* los produce **el mismo hablante**. Es exactamente el
giro de M-07 (reportar la operación / "hacerse cargo"), no solo la barrera.

> **Código emergente candidato (provisional, no fusionado):** `EM1 · lucidez del marco / autocrítica
> adultocéntrica` — el adulto que nombra el encuadre desde el cual decide/escucha. Lo registro aparte y lo
> **rastreo en las otras fuentes** para ver si satura. Decisión de incorporarlo: de los investigadores.

## 4. Saturación (temprana, una sola fuente)
- **Densas:** C2 (10 tramos) y C5 (8). La escucha→confianza/aprendizaje y el eje centro/márgenes–armado/propuesto
  ya rinden mucho en el Director.
- **Fina:** C4 (2). El Director habla sobre todo de **identidad institucional** ("lo cañino"), que **NO es C4**
  (infancia↔escuela) y por eso no se codificó. Vigilar si C4 satura con otras fuentes o si su definición
  operacional necesita ajuste; la identidad institucional podría ser otro emergente o quedar fuera de alcance.

## 5. Citas nuevas dignas de Resultados (confirmadas verbatim en fuente canónica)
- La cita prototípica de C1 (PPTX s.6) **aparece textual** en la Definitiva: "uno hace todo por los alumnos, pero
  sin alumnos" (T5). Ancla sólida.
- Fuertes y nuevas: T107 "al que me escucha" y "si no tienes la capacidad para dar un consejo, vas a tener la
  capacidad para escucharlo"; T171 (definición de participación genuina: proponer, no solo asistir a lo armado);
  T213 "los tiempos para dialogar… casi no existen… por la extra rigidez del curriculum… el simce" (ancla
  prototípica C3); T63 "escuchar a una cabra una hora".

## 6. Unidad de análisis y decisión sobre E
Varios sentidos viven en el **intercambio E–P** (p.ej. la caracterización del estudiante se co-construye
T87–T97). Codificar los turnos de **E** (investigador-tallerista) donde tocan escucha/voz —decisión de Esteban—
evita perder ese sentido dialógico; a la vez **intensifica la reflexividad** (doble rol, "personal front"). En el
Director quedaron 3 tramos E (T70, T90, T178), todos marcados `hablante=E` e `INFERIDO` con nota de reflexividad.

## 7. Ajustes menores de método
- Las Definitivas **no traen timestamp** → se cita por **turno (T-N)**, no [MM:SS]. La columna `ubicacion` del
  libro v1 se resuelve como turno en estas Definitivas.
- `verify_anchors.py` se corre con `--col strip` (la columna de ancla literal del esquema del proyecto).

## 8. Memo (pepe-grillo)
Esteban fijó que, si surge **reflexión demasiado abierta de E**, va al **memo** fechada **13 de noviembre de 2024**
(iteración de resultados → recodificación 2025), citable a posteriori por **cristalización**. En el Director **no
apareció** reflexión-meta de ese tipo (los turnos E son dato del 2018), así que **nada va a memo por ahora**.
Ofrezco connotar con pepe-grillo las decisiones del punto 1 (keying/fabrication por tramo) y/o del punto 3
(emergente `EM1`), si se adoptan.

## Recomendación operativa para el siguiente bloque
Seguir con Orientadora → Mafalda → Profesor Jefe → Docente Convivencia aplicando: (a) mismos criterios y blindaje;
(b) `hallazgo` mayormente en `—` hasta Frame 3; (c) turnos E codificados solo donde tocan escucha/voz; (d)
**rastrear `EM1`** (autocrítica adultocéntrica) para decidir, con dato de varias fuentes, si se incorpora al libro.
