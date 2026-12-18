"""Barrido de C14 y C15 sobre los ocho ficheros de contenido.

Reglas, escritas antes de contar (deuda: toda cuenta lleva criterio):

  C14 (ausencia sin sus dos listas) — dispara en una línea que AFIRMA una
  ausencia y no trae en la misma línea ni lista de rutas ni lista de idiomas
  ni marca de frontera de palabra.

  C15 (cantidad sin unidad o sin autor) — dispara en una línea que trae una
  CANTIDAD de crédito/importe/tope y no nombra a su AUTOR (regulador u
  obligado). Una cantidad cuyo autor no consta no es comprobable.

Uso: python3 scan_p56.py [--files f1 f2 ...]
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

FILES = ("agents/top.md", "agents/trending.md", "repos/foundations.md",
         "repos/trending.md", "verticals/solutions.md", "intel/market.md",
         "intel/trends.md", "compose/patterns.md")

ABSENCE = re.compile(
    r"(no hay|no existe|sin licencia|sin conceder|ausencia|no apareci|"
    r"cuenta = 0|total_count`? = \*{0,2}0|virgen|cero filas|= \*{0,2}0\b)", re.I)
NAMED = re.compile(r"`[^`]+`")
ABSENCE_EVIDENCE = re.compile(
    r"(rutas?|idioma|LICEN[CS]E|COPYING|`-w`|frontera de palabra|token|"
    r"grafía|`search/|ls-remote|probe_paths|probe_languages)", re.I)

QUANTITY = re.compile(
    r"(£\s?\d|\$\s?\d|R\$\s?\d|₦\s?\d|\d+\s?(kWh|AUD|USD|GBP|BRL|€)|"
    r"\d+\s?(?:,\d+)?\s?(?:euros?|libras|reales))", re.I)
DUTY_WORD = re.compile(
    r"(crédito|credit|importe|compensaci|tope|saldo|reembols|multa|tarifa)", re.I)
AUTHOR = re.compile(
    r"(Ofgem|ANEEL|AER|AEMC|PUCT|PUCSL|NERC|NERSA|BNetzA|CONTRAN|regulador|"
    r"obligado|suministrador|distribuidora|comercializadora|licencia SLC|"
    r"SLC\b|16 TAC|NERR|REN \d|por calendario|autor)", re.I)


def scan(root: Path, files=FILES) -> dict:
    res = {"C14": [], "C15": []}
    for rel in files:
        p = root / rel
        if not p.exists():
            continue
        for n, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
            if (ABSENCE.search(line) and NAMED.search(line)
                    and not ABSENCE_EVIDENCE.search(line)):
                res["C14"].append((rel, n, line.strip()[:120]))
            if QUANTITY.search(line) and DUTY_WORD.search(line) \
                    and not AUTHOR.search(line):
                res["C15"].append((rel, n, line.strip()[:120]))
    return res


POSITIVE_CONTROL = (
    "`tinguar/cnel-ficha` figura sin licencia",           # C14 debe disparar
    "el crédito de emergencia son 20 kWh de saldo",      # C15 debe disparar
)


def _positive_control() -> tuple[int, int]:
    """Un cero que no va acompañado de un disparo demostrado no es un cero.

    Medido en este mismo pase: `scan_p56.py` informó `total_defectos = 0`
    sobre 4,1 MB de corpus porque la raíz estaba un nivel por encima. Un cero
    por error de ruta es indistinguible de un corpus limpio, así que el barrido
    se niega a informar hasta que el control dispare.
    """
    c14 = sum(1 for l in POSITIVE_CONTROL
              if ABSENCE.search(l) and NAMED.search(l)
              and not ABSENCE_EVIDENCE.search(l))
    c15 = sum(1 for l in POSITIVE_CONTROL
              if QUANTITY.search(l) and DUTY_WORD.search(l) and not AUTHOR.search(l))
    return c14, c15


def main() -> int:
    root = Path(__file__).resolve().parents[3]
    args = sys.argv[1:]
    files = tuple(args[args.index("--files") + 1:]) if "--files" in args else FILES
    pc14, pc15 = _positive_control()
    print(f"control positivo: C14={pc14} C15={pc15} (ambos deben ser >= 1)")
    if not (pc14 and pc15):
        print("ABORTADO: el control positivo no dispara; un cero no sería un cero")
        return 2
    print(f"raíz = {root}  (existe agents/top.md: {(root / 'agents/top.md').exists()})")
    res = scan(root, files)
    for check in ("C14", "C15"):
        print(f"{check}: {len(res[check])} disparos")
        for rel, n, txt in res[check][:6]:
            print(f"   {rel}:{n}  {txt}")
    print(f"total_defectos = {len(res['C14']) + len(res['C15'])}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
