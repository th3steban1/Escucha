#!/usr/bin/env python3
"""Verificador de asidero para Code-to-Code.

Comprueba que cada 'ancla' del CSV de codificación sea subcadena LITERAL de la
transcripción de origen. Es el cortafuegos contra citas alucinadas: ninguna
etiqueta vale si su cita no existe en el texto.

Uso:
    python3 verify_anchors.py <csv_codificacion> <transcripcion.txt> [--col ancla]

- <csv_codificacion>: el CSV que produce Code-to-Code (una fila por fragmento).
- <transcripcion.txt>: el documento plano que se codificó.
- --col: nombre de la columna de cita literal (por defecto 'ancla').

Normalización: se comparan en una forma tolerante a espacios y a variantes
tipográficas de comillas/guiones/elipsis, pero NO al contenido. Imprime cada
falla con su fila y termina con 'fallas:N'. Código de salida 0 si N==0, si no 1.
"""
import sys, csv, re, unicodedata, argparse

def norm(s: str) -> str:
    if s is None:
        return ""
    s = unicodedata.normalize("NFC", s)
    # unificar comillas, guiones y elipsis a una forma canónica
    trans = {
        "‘": "'", "’": "'", "“": '"', "”": '"',
        "–": "-", "—": "-", "…": "...", " ": " ",
    }
    for a, b in trans.items():
        s = s.replace(a, b)
    s = s.lower()
    s = re.sub(r"\s+", " ", s).strip()
    return s

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csv_path")
    ap.add_argument("txt_path")
    ap.add_argument("--col", default="ancla")
    args = ap.parse_args()

    with open(args.txt_path, encoding="utf-8") as f:
        source = norm(f.read())

    fallas = 0
    total = 0
    with open(args.csv_path, encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        if args.col not in (reader.fieldnames or []):
            print(f"ERROR: la columna '{args.col}' no está en el CSV. "
                  f"Columnas: {reader.fieldnames}")
            sys.exit(2)
        for i, row in enumerate(reader, start=2):  # fila 1 = encabezado
            anchor = (row.get(args.col) or "").strip()
            if not anchor:
                continue
            total += 1
            if norm(anchor) not in source:
                fallas += 1
                doc = row.get("documento", "")
                turno = row.get("turno", "")
                print(f"FALLA fila {i} [{doc} {turno}]: {anchor[:90]!r}")

    print(f"anclas:{total} fallas:{fallas}")
    sys.exit(0 if fallas == 0 else 1)

if __name__ == "__main__":
    main()
