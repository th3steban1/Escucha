# Entrevistas — insumos para /code-to-code

5 entrevistas / 4 participantes (Profesor Jefe en dos sesiones). Entrevistador masculino, el mismo
en todas. Rectificadas por humano, pero **sin separación entrevistador/entrevistado** (salvo el
Director). Duración aprox. 1 h c/u. Tema: evaluación del taller de participación y cómo la escuela
captura la participación estudiantil.

| Archivo | Participante | Género voz | Diarizada | Riesgo | Nota |
|---|---|---|---|---|---|
| `P-director.docx` | Director | M | **Sí** (E:/P:, auditada contra oído humano) | — | Patrón oro. No pasa por AI Studio. |
| `P-mafalda.docx` | Mafalda | F | No | estándar | — |
| `P-orientadora.docx` | Orientadora | F | No | estándar | "tía Jimita/Jimena" |
| `P-profjefe-I.docx` | Profesor Jefe (sesión I) | M | No | **ALTO** | grabada en clases: voces de estudiantes |
| `P-profjefe-II.docx` | Profesor Jefe (sesión II) | M | No | **ALTO** | grabada en clases: voces de estudiantes |

## Flujo
1. **Diarizar** las 4 sin separar con AI Studio (Gemini) usando `prompt-diarizacion-aistudio.md`.
2. El autor devuelve las versiones diarizadas + el **crudo de PinPoint** (con timestamps) + audio si hay.
3. **Auditar** cada una con la skill `/audit-interview-transcription` (diarizada vs. crudo).
4. Con las 5 auditadas, desbloquear `/code-to-code` (ver ESTADO-PROYECTO.md).

## Pendiente de recuperar del autor
- Crudo de PinPoint de cada entrevista (con timestamps).
- Audio, si está disponible, para resolver dudas de la auditoría.
