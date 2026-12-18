"""Barrido del pase 58: HEREDA C14, C15, C16 del pase 57 sin reescribirlos
(deuda 14) y anade C17 (nuevo).

  C14, C15 -- heredados del pase 56 via pase 57, textualmente.
  C16      -- heredado del pase 57, textualmente (ausencia con rama vacia).

  C17 (veredicto de ausencia que no declara haber probado VARIANTES DE CAJA)
  -- NUEVO en el pase 58. Dispara en una linea que AFIRMA una ausencia "en N
  rutas" sin declarar en ninguna parte de la misma linea que las variantes de
  mayusculas/minusculas se probaron. Nacio de un fallo REAL medido hoy:
  `raw.githubusercontent.com` ES SENSIBLE A LA CAJA --
  `NYCOpportunity/ACCESS-NYC-Rules` sirve `readme.md` con 200 y `README.md` con
  404, misma rama, mismo minuto. Toda sonda de los pases 42-57 probo SOLO rutas
  en mayusculas, luego sus `NO_GRANT` no son prueba de ausencia.

  Como C8 en `automotive` pase 48, C17 mide NOTACION, no verdad: el corpus
  historico nunca prometio llevar esta declaracion. Por eso su resultado se
  reporta como INFO y se APORTIONA en voz alta (deuda 9), distinguiendo los
  disparos que son del INSTRUMENTO de los que son del CORPUS.

  Igual que C16, una CITA no es un VEREDICTO: C17 no dispara sobre prosa que
  NARRA el defecto entre guillemets.

Uso: python3 scan_p58.py [--files f1 f2 ...] [--autotest]
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "p57-credit-refund"))
import scan_p57 as inherited  # noqa: E402  (C14, C15, C16 intactos)

FILES = inherited.FILES

# ---- NUEVO en el pase 58 ---------------------------------------------------
ABSENCE_ON_PATHS = re.compile(r"ausente en\s+(\d+)\s+rutas?", re.I)
# La declaracion que C17 exige, en cualquiera de sus formas aceptadas.
CASE_DECLARED = re.compile(
    r"(min[uú]sculas|may[uú]sculas|variantes de caja|case[- ]sensitive|"
    r"sensible a (la )?(caja|may[uú]sculas))", re.I)
QUOTATION = inherited.QUOTATION


def c17_fires(line: str) -> bool:
    """True si la linea emite un veredicto de ausencia sin declarar la caja.

    AMBITO DE CELDA, no de linea (corregido en este mismo pase): el corpus
    escribe sus veredictos en celdas de tabla, y una cita en una celda VECINA
    no debe suprimir el veredicto de otra celda. Medido: 17 de 23 apariciones
    de "ausente en N rutas" viven en lineas que llevan guillemets en OTRA
    celda. Es el mismo error de ambito que C8 en `automotive` p1091, una
    escala por debajo.
    """
    cells = line.split("|") if "|" in line else [line]
    # La declaracion de caja vale para TODA la fila: se declara una vez.
    if CASE_DECLARED.search(line):
        return False
    for cell in cells:
        if not ABSENCE_ON_PATHS.search(cell):
            continue
        if QUOTATION.search(cell):      # esta celda narra, no dictamina
            continue
        return True
    return False


def scan(root: Path, files=FILES) -> dict:
    base = inherited.scan(root, files)
    out = {"heredado": base, "C17": []}
    for rel in files:
        p = root / rel
        if not p.exists():
            continue
        for n, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
            if c17_fires(line):
                out["C17"].append((rel, n, line.strip()[:110]))
    return out


def _autotest() -> int:
    """Controles POSITIVOS heredados + seis variantes del control nuevo."""
    cases = [
        # (linea, debe_disparar_C17)
        ("NO_GRANT: ausente en 8 rutas sobre la rama `main`", True),
        ("NO_GRANT confirmado: ausente en 25 rutas (mayusculas, minusculas y mixtas)", False),
        ("ausente en 15 rutas, incluidas minúsculas, sobre la rama `master`", False),
        ("la sonda dijo «ausente en 8 rutas» y por eso no vale", False),
        ("ausente en 10 rutas de entrada habituales sobre la rama `main`", True),
        ("ausente en 25 rutas (mayúsculas, minúsculas y mixtas) sobre la rama `main`", False),
        ("no hay filas", False),
        ("ausente en 3 rutas; sonda sensible a la caja", False),
    ]
    bad = 0
    print("--- autotest C17 ---")
    for line, want in cases:
        got = c17_fires(line)
        ok = "OK  " if got == want else "FALLO"
        if got != want:
            bad += 1
        print(f"  {ok} esperado={want!s:5} obtenido={got!s:5} :: {line[:72]}")
    print(f"--- autotest C17: {bad} fallos sobre {len(cases)} controles ---")
    return bad


def main() -> int:
    args = sys.argv[1:]
    if "--autotest" in args:
        return _autotest()
    root = Path(__file__).resolve().parents[3]
    res = scan(root)
    tot = 0
    for rel, n, line in res["C17"]:
        print(f"C17 {rel}:{n}: {line}")
        tot += 1
    print(f"\nC17 (INFO, mide NOTACION): {tot} disparos")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
