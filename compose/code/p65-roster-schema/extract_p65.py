#!/usr/bin/env python3
"""Extrae EXACTAMENTE los bloques del pase 65, por anclas de inicio y fin explicitas.

Motivo (65-L7): un extractor por conmutacion de patron (awk on/off) sobre-captura
cuando la cabecera que sigue al bloque no es la que apaga. En la primera corrida de
esta puerta el bloque Global del pase 65 iba seguido de '#### Pase 52', que no
apagaba, y el extractor se llevo 2.000+ lineas de pases ajenos: la puerta denuncio
defectos que NO eran de este pase. El remedio es anclar INICIO y FIN, y ASERTAR EL
TAMANO de lo extraido.
"""
import io, sys

SPANS = [
    ("agents/top.md",          "## Pase 65 (2026-12-23)",               "## Pase 64 (2026-12-22)"),
    ("agents/trending.md",     "## 2026-12-23 — pase 65",               "## 2026-12-22 — pase 64"),
    ("repos/foundations.md",   "## Pase 65 (2026-12-23)",               "## Pase 64 (2026-12-22)"),
    ("repos/trending.md",      "## 🆕 Pase 65 (2026-12-23)",            "## 🆕 Pase 64 (2026-12-22)"),
    ("verticals/solutions.md", "## Pase 65 (2026-12-23)",               "## Pase 64 (2026-12-22)"),
    ("compose/patterns.md",    "## Recetas del pase 65 (2026-12-23)",   "## Recetas del pase 64 (2026-12-22)"),
    ("intel/trends.md",        "## T451 ",                              "## T441 "),
    ("intel/market.md",        "## 🗂️ Qué cambió el 2026-12-23 — pase 65", "## 🗂️ Qué cambió el 2026-12-22 — pase 64"),
    ("intel/market.md",        "#### 🆕 Pase 65 (2026-12-23) — North America", "#### 🆕 Pase 64 (2026-12-22) — North America"),
    ("intel/market.md",        "#### 🆕 Pase 65 (2026-12-23) — EMEA",    "#### 🆕 Pase 64 (2026-12-22) — EMEA"),
    ("intel/market.md",        "#### 🆕 Pase 65 (2026-12-23) — APAC",    "#### 🆕 Pase 64 (2026-12-22) — APAC"),
    ("intel/market.md",        "#### 🆕 Pase 65 (2026-12-23) — LATAM",   "#### 🆕 Pase 64 (2026-12-22) — LATAM"),
    ("intel/market.md",        "#### 🆕 Pase 65 (2026-12-23) — Global",  "#### 🧭 Pase 52 (2026-12-18) — Global"),
]

def main():
    out, report = [], []
    for path, start, end in SPANS:
        L = io.open(path, encoding="utf-8").read().split("\n")
        s = [i for i, l in enumerate(L) if l.startswith(start)]
        e = [i for i, l in enumerate(L) if l.startswith(end)]
        if len(s) != 1:
            print("  ❌ ancla de INICIO no unica (%d) en %s: %r" % (len(s), path, start)); return 2
        if len(e) != 1:
            print("  ❌ ancla de FIN no unica (%d) en %s: %r" % (len(e), path, end)); return 2
        if not s[0] < e[0]:
            print("  ❌ INICIO no precede a FIN en %s (%d vs %d)" % (path, s[0]+1, e[0]+1)); return 2
        blk = L[s[0]:e[0]]
        report.append((path, start[:46], s[0]+1, e[0]+1, len(blk)))
        out.extend(blk)
    for path, st, a, b, n in report:
        print("  ✅ %-22s %-46s L%-6d→L%-6d %4d lineas" % (path, st, a, b, n))
    total = len(out)
    # ASERCION DE TAMANO: el pase 65 escribio ~500-900 lineas. Fuera de rango = extractor roto.
    if not (400 <= total <= 1000):
        print("  ❌ TAMANO FUERA DE RANGO: %d lineas (esperado 400-1000) -> extractor roto" % total); return 2
    print("  ✅ asercion de tamano: %d lineas en [400,1000]" % total)
    io.open(sys.argv[1], "w", encoding="utf-8").write("\n".join(out) + "\n")
    return 0

sys.exit(main())
