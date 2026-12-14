# Esquema de sesión — /code-to-code · proyecto "Escucha adulta"

**Fecha de inicio:** 2026-12-14 · **Motor:** code-to-code (genérico) especializado goffmanianamente (TFA, Pötschulat 2026).

## Configuración (Fase 0)

1. **Objetivo / objeto.** Desarrollar la sección de Resultados del paper "Escucha adulta y participación
   estudiantil" codificando los **sentidos/marcos adultos sobre la escucha** (no la escucha en acto). El corpus
   son **adultos hablando de/por los estudiantes**; la asignación es de cuentas adultas, no de voz estudiantil directa.
2. **Libro de códigos.** DADO: `salidas/libro-codificacion/libro-codificacion-v1.md` (v1, borrador por validar con
   Ignacio). 5 categorías EPA como *collective frameworks* (C1–C5). Modo **híbrido/abductivo**: se permiten códigos
   emergentes, registrados aparte, sin fusionarse a las 5 EPA sin decisión de los investigadores.
3. **Unidad / granularidad del tramo.** El *tramo* = fragmento de sentido completo (oración/turno, o el intercambio
   si el sentido vive en el ida y vuelta). No se codifica palabra suelta. Modo de grano fino (silencios/lapsus): NO.
4. **Corpus (orden).** Entrevistas Definitivas del Drive (canónicas, M-08): Director → Orientadora → Mafalda →
   Profesor Jefe → Docente Convivencia; luego informes de prácticas. 2 entrevistas 2024: FUERA (M-07).
5. **Hablante.** Se codifica **P** (el participante adulto). Las intervenciones **E** (entrevistador = Esteban,
   investigador-tallerista) por defecto **no se codifican** como cuenta del corpus; su doble rol se connota por
   reflexividad (regla de blindaje §6). → Decisión abierta a Esteban: ¿codificar también tramos sustantivos de E?
6. **Salida.** Un CSV por fuente en `salidas/code-to-code/` (append, retomable); verificación de asidero con
   `scripts/verify_anchors.py --col strip`. Excel de vista: opcional al cierre.
7. **Lectura TFA (keying/fabrication).** TENTATIVA (libro v1 §5, M-08). Se completa/afina en Frame 3.

## Columnas del CSV

`documento` · `turno` (T-N; las Definitivas no traen timestamp → se cita por turno) · `hablante` (E/P/OTRO) ·
`strip` (ancla literal, subcadena exacta — verificada) · `primary_framework` (sentido atribuido por el adulto) ·
`categoria_EPA` (C1–C5 o "emergente: <nombre>") · `subcodigo` (Cxa/Cxb… candidatos) · `evidencia` (DIRECTO/INFERIDO,
aplica a la LECTURA) · `confianza` (Alta/Media/Baja) · `hallazgo` (keying/fabrication/— ; tentativo hasta Frame 3) ·
`nota`.

## Reglas de blindaje (resumen)

1. El `strip` es siempre literal y verificable (nunca parafraseado).
2. DIRECTO/INFERIDO marca la lectura, no el ancla. Revisar primero lo INFERIDO y lo de confianza Baja.
3. Una *fabrication* NO acusa de mentira (Pötschulat 2026, p.1148): se analiza la representación del adulto.
4. El corpus son adultos hablando de/por los estudiantes: no atribuir al estudiante lo que el adulto enuncia.
5. El puente EPA↔TFA es adaptación propia del equipo, no de Pötschulat.
6. Reflexividad: el doble rol de Esteban (investigador-tallerista) se connota, no se oculta.

## Nota de procedencia del dato

Las Definitivas se bajaron de la subcarpeta Drive "Transcripciones Entrevista" y se materializaron a `.txt` con
extracción de texto de los `.docx` (python-docx). El archivo del Director llega como **"Entrevista Director.docx"**
(no rotulado "Definitiva"; modificado 2025-01-06) → confirmar con Esteban que es la versión canónica.
