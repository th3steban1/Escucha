# Salidas de /code-to-code — proyecto "Escucha adulta"

- `ESQUEMA-DE-SESION.md` — configuración de la sesión (Fase 0): objetivo, libro v1, unidad, columnas, blindaje.
- `codificacion-<Fuente>.csv` — una fila por tramo codificado (Frame 1). Ancla literal verificada con
  `scripts/verify_anchors.py <csv> <transcripcion.txt> --col strip` (debe dar `fallas:0`).
- El `hallazgo` (keying/fabrication) es TENTATIVO hasta Frame 3; la asignación TFA del libro v1 está por validar
  con Ignacio.

**Estado:** Frame 1 del **Director** listo para auditoría humana (30 tramos, anclas verificadas). El resto del
corpus se codifica tras la auditoría del Director.
