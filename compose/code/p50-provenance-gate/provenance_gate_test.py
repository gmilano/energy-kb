"""Arnés de p50-provenance-gate. Fixtures = texto REAL de 4 espejos del MaStRV.

    python3 -I provenance_gate_test.py      # PASS=.. FAIL=0, exit 0
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from provenance_gate import (  # noqa: E402
    CITABLE, NO_PROVENANCE, STALE, UNDATED,
    Clock, Mirror, MirrorGate, RetentionRegime,
    digest, mastrv_regime, normalise, verdict,
)

P = F = 0
FIX = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fixtures")


def check(label, got, want):
    global P, F
    if got == want:
        P += 1
    else:
        F += 1
        print(f"  FAIL {label}\n    got : {got!r}\n    want: {want!r}")


def load(name):
    with open(os.path.join(FIX, f"mastrv_s9_{name}.md"), encoding="utf-8") as fh:
        return fh.read()


# El sello REAL de la versión vigente medida en este pase.
CURRENT = "Art. 1 V v. 8.10.2026 I Nr. 291"
STALE_2021 = "Art. 9a G v. 16.7.2021 I 3026"

# --- 1. El normalizador -----------------------------------------------------
check("normalise colapsa espacio", normalise("a\n\n  b"), "a b")
check("normalise quita comentario", normalise("a<!-- x -->b"), "ab")
check("normalise desescapa ordinal", normalise("27\\. April"), "27. April")
check("normalise quita enfasis", normalise("**x** *y*"), "x y")
check("normalise es idempotente",
      normalise(normalise("a\n<!--c-->\n**b**")), normalise("a\n<!--c-->\n**b**"))

# --- 2. Convergencia sobre texto REAL ---------------------------------------
texts = {n: load(n) for n in ("bundestag", "gfki", "legalize", "florian")}
digs = {n: digest(t) for n, t in texts.items()}
check("4 espejos reales convergen", len(set(digs.values())), 1)
check("el digest es el medido en el pase", list(set(digs.values()))[0], "9ded8835b96f")
check("el texto normalizado mide 1744 B",
      len(normalise(texts["gfki"])), 1744)

# --- 3. Los marcadores sustantivos del plano, en LOS CUATRO -----------------
for n, t in texts.items():
    check(f"{n}: plazo de 2 anios presente", "von zwei Jahren" in normalise(t), True)
    check(f"{n}: plazo de 3 meses presente", "drei Monaten" in normalise(t), True)
    check(f"{n}: Bundesarchiv presente", "Bundesarchiv" in normalise(t), True)
    check(f"{n}: RGPD art.17 NO citado", "Artikel 17" in normalise(t), False)

# --- 4. El gate: acuerdo NO es vigencia (la tesis del pase) -----------------
gate = MirrorGate(current_stand=CURRENT)
gate.add(Mirror("bundestag/gesetze", texts["bundestag"], stand=STALE_2021,
                quelle=None, doknr=None))
gate.add(Mirror("Gesetze-fuer-KI/bundesrecht", texts["gfki"], stand=CURRENT,
                quelle="https://www.gesetze-im-internet.de/mastrv/",
                doknr="BJNR084210017"))
gate.add(Mirror("legalize-dev/legalize-de", texts["legalize"], stand=CURRENT,
                doknr="BJNR084210017"))
gate.add(Mirror("FlorianKirmaier/deutsche-gesetze", texts["florian"], stand=CURRENT,
                quelle="https://www.gesetze-im-internet.de/mastrv/",
                doknr="BJNR084210017"))

check("converge", gate.converges(), True)
check("pero NO implica vigencia", gate.convergence_implies_currency(), False)
check("citables = 3", sorted(gate.citable()), sorted([
    "Gesetze-fuer-KI/bundesrecht", "legalize-dev/legalize-de",
    "FlorianKirmaier/deutsche-gesetze"]))
check("bundestag sin provenance", gate.verdicts()["bundestag/gesetze"], NO_PROVENANCE)

# --- 5. La clase PELIGROSA: sin sello de version ----------------------------
undated = Mirror("kmein/gesetze", texts["gfki"], doknr="BJNR084210017", stand=None)
check("sin stand => UNDATED", verdict(undated, CURRENT), UNDATED)
g2 = MirrorGate(CURRENT).add(undated)
check("UNDATED se reporta aparte", g2.undetectably_stale(), ["kmein/gesetze"])
check("UNDATED no es citable", g2.citable(), [])
check("un espejo caducado que LO DICE no es UNDATED",
      verdict(Mirror("x", "t", doknr="d", stand=STALE_2021), CURRENT), STALE)
check("sin provenance gana al sello",
      verdict(Mirror("x", "t", stand=CURRENT), CURRENT), NO_PROVENANCE)
check("basta quelle para tener provenance",
      Mirror("x", "t", quelle="http://a").has_provenance, True)
check("basta doknr para tener provenance",
      Mirror("x", "t", doknr="BJNR1").has_provenance, True)

# --- 6. Un espejo DIVERGENTE rompe la convergencia y NADA MAS ---------------
g3 = MirrorGate(CURRENT)
g3.add(Mirror("a", texts["gfki"], doknr="d", stand=CURRENT))
g3.add(Mirror("b", texts["gfki"] + " texto intruso", doknr="d", stand=CURRENT))
check("divergencia detectada", g3.converges(), False)
check("pero ambos siguen siendo citables", len(g3.citable()), 2)

# --- 7. El regimen de retencion --------------------------------------------
r = mastrv_regime()
check("tres relojes acotados", len(r.bounded()), 3)
check("un limbo SIN reloj", len(r.unbounded()), 1)
check("=> no hay SLA acotado", r.slo_months(), None)
check("la supresion NO destruye", r.destroys_data(), False)
check("oponerse ALARGA la retencion", r.objection_extends_retention(), True)
check("art.17 no citado", r.erasure_article_cited, False)
check("art.89 si citado", r.archiving_derogation_cited, True)
check("custodio nombrado", "Bundesarchiv" in r.archive_recipient, True)

# Si se quita el limbo sin reloj, SI hay SLA, y es el de 24 meses.
r2 = RetentionRegime(archive_offer_required=True)
r2.add(Clock("baja_por_oficio", 3, "x")).add(Clock("baja_tras_oposicion", 24, "y"))
check("sin limbo abierto hay SLA", r2.slo_months(), 24)
check("sin oferta de archivo SI destruye",
      RetentionRegime(archive_offer_required=False).destroys_data(), True)
# La inversion necesita AMBOS relojes nombrados: no se infiere de uno.
r3 = RetentionRegime().add(Clock("baja_por_oficio", 3, "x"))
check("inversion no se infiere de un solo reloj",
      r3.objection_extends_retention(), False)

print(f"PASS={P} FAIL={F}")
sys.exit(1 if F else 0)
