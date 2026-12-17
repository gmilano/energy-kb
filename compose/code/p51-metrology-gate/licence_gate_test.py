"""Arnés de p51-metrology-gate. Fixtures = bytes REALES leídos en el pase 51.

    python3 -I licence_gate_test.py      # PASS=.. FAIL=0, exit 0
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from licence_gate import (  # noqa: E402
    ABSENT, AS_FULL_TEXT, BY_REFERENCE, COPYLEFT, EICHFRIST_YEARS, IN_ARTEFACT,
    NO_DERIVATIVES, NO_GRANT, PERMISSIVE, classify, digest, normalise,
    retention_binds_before_expiry, years_of_blind_window,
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


def read(name):
    with open(os.path.join(FIX, name), "rb") as fh:
        return fh.read()


# ---------------------------------------------------------------- 1. la cita
raw = read("transparenzsoftware_LICENSE.txt")
check("transparenz bytes", len(raw), 673)
check("transparenz sha256_12", digest(raw), "f28621746ab3")
f = classify(raw.decode("utf-8"))
check("transparenz veredicto", f.verdict, PERMISSIVE)
check("transparenz CÓMO", f.how, BY_REFERENCE)
check("transparenz spdx", f.spdx, "Apache-2.0")
check("transparenz se puede usar", f.may_use(), True)
check("transparenz se puede adaptar", f.may_adapt_and_redistribute(), True)

# La prueba de que la normalización NO rescata una cita: comparada con el
# canónico de Apache (11.360 B leídos de ocmf-kit), no se parece en nada.
canon = read("ocmf-kit_LICENSE_apache_canonical.txt")
check("canónico Apache bytes", len(canon), 11360)
check("la cita NO es el canónico", normalise(raw.decode()) == normalise(canon.decode()), False)
check("y ni normalizada se acerca", len(normalise(raw.decode())) * 4 < len(normalise(canon.decode())), True)
fc = classify(canon.decode("utf-8"))
check("canónico veredicto", fc.verdict, PERMISSIVE)
check("canónico CÓMO", fc.how, AS_FULL_TEXT)

# ------------------------------------------------- 2. la prohibición de obra derivada
spec = read("ocmf_spec_license_section.md").decode("utf-8")
g = classify(spec, found_in_artefact=True)
check("OCMF veredicto", g.verdict, NO_DERIVATIVES)
check("OCMF CÓMO", g.how, IN_ARTEFACT)
check("OCMF spdx", g.spdx, "CC-BY-ND-4.0")
check("OCMF: implementar SÍ", g.may_use(), True)
check("OCMF: publicar variante NO", g.may_adapt_and_redistribute(), False)

# La tesis del módulo, fijada: el mismo byte, dos respuestas.
check("un byte, dos veredictos", (g.may_use(), g.may_adapt_and_redistribute()), (True, False))

# -------------------------------------------------------------- 3. MIT y Fair Source
mit = read("ocmf-js_LICENSE_mit.txt").decode("utf-8")
m = classify(mit)
check("ocmf-js veredicto", m.verdict, PERMISSIVE)
check("ocmf-js spdx", m.spdx, "MIT")

fair = read("amsreader_LICENSE_fairsource.txt").decode("utf-8")
fs = classify(fair)
check("amsreader NO es open source", fs.verdict, NO_GRANT)
check("amsreader se puede adaptar", fs.may_adapt_and_redistribute(), False)

# ------------------------------------------------------------- 4. la ausencia real
a = classify(None)
check("ausencia veredicto", a.verdict, NO_GRANT)
check("ausencia CÓMO", a.how, ABSENT)
check("ausencia: nada se puede", a.may_use(), False)

# ------------------------------------------- 5. los relojes cruzados del plano
# El tope de 5 años del § 31(2) Nr. 4 MessEG contra la Anlage 7 MessEV.
check("Ladepunkt son 8 años", EICHFRIST_YEARS["6.7 Ladepunkt / Elektrofahrzeug"], 8)
check("tope muerde en ladepunkto", retention_binds_before_expiry("6.7 Ladepunkt / Elektrofahrzeug"), True)
check("ventana ciega ladepunkt", round(years_of_blind_window("6.7 Ladepunkt / Elektrofahrzeug"), 2), 3.0)
check("tope muerde en inducción", retention_binds_before_expiry("6.1 Induktionszähler"), True)
check("ventana ciega inducción", round(years_of_blind_window("6.1 Induktionszähler"), 2), 11.0)
# Y donde NO muerde, que es la mitad que prueba que el modelo no es un sí constante.
check("NO muerde en gleichstrom 4a", retention_binds_before_expiry("6.4 Gleichstromzähler"), False)
check("ventana ciega gleichstrom", years_of_blind_window("6.4 Gleichstromzähler"), 0.0)

print(f"PASS={P} FAIL={F}")
sys.exit(1 if F else 0)
