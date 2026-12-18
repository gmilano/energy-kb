"""Barrido de C14, C15 (HEREDADOS del pase 56, sin reescribir) y C16 (nuevo).

Reglas, escritas antes de contar (deuda: toda cuenta lleva criterio):

  C14 (ausencia sin sus dos listas) — HEREDADO del pase 56 textualmente.
  C15 (cantidad sin unidad o sin autor) — HEREDADO del pase 56 textualmente.

  C16 (veredicto de ausencia con RAMA VACÍA) — NUEVO en el pase 57. Dispara en
  una línea que AFIRMA una ausencia "en N rutas sobre la rama R" donde R está
  VACÍA o no aparece. NO dispara cuando la línea CITA esa frase (guillemets « »
  o comillas): corregido en este mismo pase, porque C16 mordió dos veces el
  texto que NARRA el fallo en vez del veredicto que lo comete. Un ejemplo citado
  no es un veredicto emitido. Nació de un fallo real medido en este pase:
  `laporte-0/EV_Charging_RAG_Assistant` responde `git ls-remote` con rc=0 y CERO
  refs -- un repositorio VIVO y VACÍO -- de modo que la sonda de 8 rutas
  construyó ocho URL con la rama vacía y publicó un `NO_GRANT` sin valor.
  rc=0 significa ALCANZABLE, no "tiene contenido".

Uso: python3 scan_p57.py [--files f1 f2 ...] [--autotest]
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

FILES = ("agents/top.md", "agents/trending.md", "repos/foundations.md",
         "repos/trending.md", "verticals/solutions.md", "intel/market.md",
         "intel/trends.md", "compose/patterns.md")

# ---- HEREDADO del pase 56, sin tocar --------------------------------------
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

# ---- NUEVO en el pase 57 ---------------------------------------------------
# Afirma "ausente en N rutas sobre la rama X". Captura X para juzgar si está vacía.
ABSENCE_ON_BRANCH = re.compile(
    r"ausente en\s+(\d+)\s+rutas?\s+sobre\s+la\s+rama\s*(?P<br>`[^`]*`|\S*)", re.I)
# Una CITA no es un VEREDICTO. Medido en el pase 57: C16 disparó 2 veces sobre
# prosa que describe el fallo entre guillemets, 0 veces sobre un veredicto real.
QUOTATION = re.compile(r"[«»]|\*«|»\*")


def _branch_is_empty(raw: str) -> bool:
    """Una rama vacía es: nada, comillas vacías, o sólo puntuación."""
    if raw is None:
        return True
    cleaned = raw.strip().strip("`").strip()
    cleaned = cleaned.rstrip(".,;:*)")
    return cleaned == ""


def scan(root: Path, files=FILES) -> dict:
    res = {"C14": [], "C15": [], "C16": []}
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
            if not QUOTATION.search(line):
                for m in ABSENCE_ON_BRANCH.finditer(line):
                    if _branch_is_empty(m.group("br")):
                        res["C16"].append((rel, n, line.strip()[:120]))
    return res


# Un cero que no va acompañado de un disparo demostrado no es un cero.
# Los dos primeros controles se HEREDAN del pase 56 (nominación 4: heredar el
# control positivo, no reinventarlo); el tercero y el cuarto son de C16.
POSITIVE_CONTROL = (
    "`tinguar/cnel-ficha` figura sin licencia",            # C14 debe disparar
    "el crédito de emergencia son 20 kWh de saldo",        # C15 debe disparar
    "`NO_GRANT`: ausente en 8 rutas sobre la rama ``",     # C16 debe disparar
    "`NO_GRANT`: ausente en 8 rutas sobre la rama",        # C16 debe disparar
)
# Controles NEGATIVOS de C16: una rama nombrada NO debe disparar.
NEGATIVE_CONTROL_C16 = (
    "`NO_GRANT`: ausente en 8 rutas sobre la rama `main`",
    "`NO_GRANT`: ausente en 8 rutas sobre la rama `vi-assets`",
    "`NO_GRANT`: ausente en 8 rutas sobre la rama `2.3.0/release/core`",
    # Los dos que C16 mordió a su propio autor en el pase 57: son CITAS.
    "la sonda imprimió *«ausente en 8 rutas sobre la rama ``»*, ocho URL sin sentido",
    "el instrumento dijo «ausente en 8 rutas sobre la rama » y no valía",
)


def _fires(line: str) -> dict:
    out = {"C14": 0, "C15": 0, "C16": 0}
    if ABSENCE.search(line) and NAMED.search(line) and not ABSENCE_EVIDENCE.search(line):
        out["C14"] = 1
    if QUANTITY.search(line) and DUTY_WORD.search(line) and not AUTHOR.search(line):
        out["C15"] = 1
    if not QUOTATION.search(line):
        for m in ABSENCE_ON_BRANCH.finditer(line):
            if _branch_is_empty(m.group("br")):
                out["C16"] = 1
    return out


def _autotest() -> int:
    bad = 0
    print("--- autotest ---")
    for line in POSITIVE_CONTROL:
        f = _fires(line)
        hit = sum(f.values())
        print(f"  FIRE esperado  {str(f):<34} {'OK' if hit else 'FALLO'}  | {line[:54]}")
        bad += 0 if hit else 1
    for line in NEGATIVE_CONTROL_C16:
        f = _fires(line)
        print(f"  SILENCIO C16   C16={f['C16']}  {'OK' if not f['C16'] else 'FALLO'}"
              f"                     | {line[:54]}")
        bad += f["C16"]
    print(f"--- autotest: {bad} fallos ---")
    return bad


def main() -> int:
    root = Path(__file__).resolve().parents[3]
    args = sys.argv[1:]
    if "--autotest" in args:
        return 1 if _autotest() else 0
    files = tuple(args[args.index("--files") + 1:]) if "--files" in args else FILES
    pc = {k: 0 for k in ("C14", "C15", "C16")}
    for line in POSITIVE_CONTROL:
        for k, v in _fires(line).items():
            pc[k] += v
    print(f"control positivo: {pc} (los tres deben ser >= 1)")
    if not all(pc.values()):
        print("ABORTADO: el control positivo no dispara; un cero no sería un cero")
        return 2
    print(f"raíz = {root}  (existe agents/top.md: {(root / 'agents/top.md').exists()})")
    res = scan(root, files)
    for check in ("C14", "C15", "C16"):
        print(f"{check}: {len(res[check])} disparos")
        for rel, n, txt in res[check][:6]:
            print(f"   {rel}:{n}  {txt}")
    print(f"total_defectos = {sum(len(v) for v in res.values())}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
