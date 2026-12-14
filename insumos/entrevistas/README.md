# Entrevistas — insumos para /code-to-code

6 entrevistas / 5 participantes (Profesor Jefe en dos sesiones). Entrevistador: Esteban (masculino), el mismo
en todas. Rectificadas por humano, pero **sin separación entrevistador/entrevistado** (salvo el
Director). Duración aprox. 1 h c/u. Tema: evaluación del taller de participación y cómo la escuela
captura la participación estudiantil.

| Archivo | Participante | Género voz | Diarizada | Riesgo | Nota |
|---|---|---|---|---|---|
| `P-director.docx` | Director | M | **Sí** (E:/P:, auditada contra oído humano) | — | Patrón oro. No pasa por AI Studio. |
| `P-mafalda.docx` | Mafalda | F | **Sí** (AI Studio) → **AUDITADA** | estándar | labels con nombre; crudo muy pobre |
| `P-orientadora.docx` | Orientadora | F | **Sí** (AI Studio) → **AUDITADA** | estándar | "tía Jimita/Jimena" |
| `P-profjefe-I.docx` | Profesor Jefe (sesión I) | M | No | **ALTO** | grabada en clases: voces de estudiantes |
| `P-profjefe-II.docx` | Profesor Jefe (sesión II) | M | No | **ALTO** | grabada en clases: voces de estudiantes |

## Flujo
1. **Diarizar** las 4 sin separar con AI Studio (Gemini) usando `prompt-diarizacion-aistudio.md`.
2. El autor devuelve las versiones diarizadas + el **crudo de PinPoint** (con timestamps) + audio si hay.
3. **Auditar** cada una con la skill `/audit-interview-transcription` (diarizada vs. crudo).
4. Con las 5 auditadas, desbloquear `/code-to-code` (ver ESTADO-PROYECTO.md).

## Subcarpetas
- `aistudio/` — diarizadas de AI Studio (insumo de auditoría).
- `crudo-pinpoint/` — crudos de PinPoint con timestamps (árbitro de la auditoría).
- `auditadas/` — `.docx` finales con comentarios Word anclados.
- `diccionario-transcripcion.md` — diccionario acumulativo (consultar al inicio de cada auditoría).

Nota: los audios (`.mp3`) NO se versionan (pesados); quedan fuera del repo.

## Pendiente de recuperar del autor
- Crudo de PinPoint + audio de Mafalda y Profesor Jefe I/II (para auditarlas).
- Orientadora: cerrar con audio los 4 hallazgos críticos marcados en el `.docx` (Sarai, Antonia, Lluvince, Alex/Dani).
