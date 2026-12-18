"""Arnés del p52-complaint-clock. Controles POSITIVOS y NEGATIVOS.

Regla de esta casa (deuda 14): el arnés tiene que PROBAR QUE LA COMPROBACIÓN
NUEVA DISPARA, y tiene que fijar también el caso en que NO muerde, para que el
modelo no sea un «sí» constante.

    python3 -I complaint_clock_test.py
"""
from __future__ import annotations

import pathlib
import sys

# `python3 -I` implica `-P`: el directorio del script NO entra en sys.path.
# Se añade explícitamente y SÓLO él, que es lo que el aislamiento pretende.
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

from complaint_clock import (  # noqa: E402
    ABSENT, AS_FULL_TEXT, BY_DELEGATION, COPYLEFT, CONSUMER, DELEGATION_CIRCULAR,
    EXPIRY_IS_SILENT, EXPIRY_IS_TRIGGER, MIT_BYTE_FLOOR, NO_GRANT, PERMISSIVE,
    PROPRIETARY, RAW_404_SHA12, REGULATOR, CLOCKS, Clock, Grant, Repo,
    addressee_decides_deliverable, is_raw_404_body, sha12,
)

FIX = pathlib.Path(__file__).parent / "fixtures"
PASS = FAIL = 0


def check(label: str, got, want) -> None:
    global PASS, FAIL
    if got == want:
        PASS += 1
    else:
        FAIL += 1
        print(f"  FAIL  {label}\n        got  {got!r}\n        want {want!r}")


def load(name: str) -> bytes:
    return (FIX / name).read_bytes()


# ---------------------------------------------------------------------------
print("— fixtures: procedencia por bytes y digest (deuda 3 de automotive) —")
EXPECTED = {
    "chatwoot_LICENSE_mit_with_carveout.txt": (1581, "602d38a80831"),
    "chatwoot_enterprise_LICENSE_proprietary.txt": (2207, "4c7b8e19559f"),
    "opencomplaintnetwork_LICENSE_mit_master.txt": (1074, "59a578736b59"),
    "sambodhan_LICENSE_mit_variant_title.txt": (1083, "491fb631e19c"),
    "raw_404_body_control.txt": (14, "d5558cd419c8"),
    "peppermint_license_circular_carveout_head.txt": (868, "9b8f23aa90b2"),
}
for name, (nbytes, digest) in EXPECTED.items():
    data = load(name)
    check(f"{name} bytes", len(data), nbytes)
    check(f"{name} sha256_12", sha12(data), digest)

# ---------------------------------------------------------------------------
print("— causa nº 7: GRANT_BY_DELEGATION dispara, y dice a dónde delega —")
cw = Grant("LICENSE", load("chatwoot_LICENSE_mit_with_carveout.txt"),
           api_field="NOASSERTION")
check("chatwoot notation", cw.notation(), BY_DELEGATION)
check("chatwoot delega a", cw.delegated_to, "enterprise/LICENSE")
check("chatwoot NO es circular", DELEGATION_CIRCULAR in cw.attributes, False)
check("chatwoot cuerpo = MIT", cw.verdict(), PERMISSIVE)
check("chatwoot la API discrepa", cw.api_disagrees(), True)

print("— la variante patológica: delegación CIRCULAR (atributo, no causa nº 8) —")
pep = Grant("license", load("peppermint_license_circular_carveout_head.txt"),
            api_field="NOASSERTION")
check("peppermint notation", pep.notation(), BY_DELEGATION)
check("peppermint ES circular", DELEGATION_CIRCULAR in pep.attributes, True)
check("peppermint cuerpo = copyleft", pep.verdict(), COPYLEFT)

print("— CONTROL NEGATIVO: un MIT liso NO debe disparar la delegación —")
ocn = Grant("LICENSE", load("opencomplaintnetwork_LICENSE_mit_master.txt"),
            api_field="MIT")
check("MIT liso notation", ocn.notation(), AS_FULL_TEXT)
check("MIT liso no delega", ocn.delegated_to, None)
check("MIT liso sin atributos", ocn.attributes, [])
check("MIT liso: la API acierta", ocn.api_disagrees(), False)

print("— CONTROL NEGATIVO: variante de TÍTULO del MIT no cambia el veredicto —")
samb = Grant("LICENSE", load("sambodhan_LICENSE_mit_variant_title.txt"), api_field="MIT")
check("MIT 'The MIT License (MIT)'", samb.verdict(), PERMISSIVE)
check("MIT variante: banda sólo-suelo", samb.mit_band_ok(), True)
check("MIT 1083 B > 1086? no se rechaza", samb.nbytes >= MIT_BYTE_FLOOR, True)

print("— la banda MIT no tiene techo (corrección de automotive p1091) —")
check("1083 B dentro de banda", samb.mit_band_ok(), True)
check("banda no aplica a un AGPL", pep.mit_band_ok(), None)

print("— el cuerpo del 404 de raw: se caza por DIGESTO, no por longitud —")
c404 = load("raw_404_body_control.txt")
check("404 reconocido", is_raw_404_body(c404), True)
check("404 digest fijado", sha12(c404), RAW_404_SHA12)
check("404 ⇒ ABSENT", Grant("LICENSE", c404).notation(), ABSENT)
check("404 ⇒ NO_GRANT", Grant("LICENSE", c404).verdict(), NO_GRANT)
print("  CONTROL NEGATIVO: 14 B que NO son el 404 no deben confundirse")
check("otros 14 B no son 404", is_raw_404_body(b"Copyright 2026"), False)

print("— el fichero delegado: propietario por asientos —")
ent = Grant("enterprise/LICENSE", load("chatwoot_enterprise_LICENSE_proprietary.txt"))
check("enterprise verdict", ent.verdict(), PROPRIETARY)
check("enterprise notation", ent.notation(), AS_FULL_TEXT)

# ---------------------------------------------------------------------------
print("— LA TESIS: el veredicto es propiedad del PAR (ruta, uso) —")
repo = Repo("chatwoot/chatwoot", "develop", {
    "": cw,                       # la concesión general
    "enterprise/": ent,           # el recorte
})
check("app/models/x.rb ⇒ MIT", repo.verdict_for_path("app/models/x.rb"), PERMISSIVE)
check("enterprise/app/y.rb ⇒ propietario",
      repo.verdict_for_path("enterprise/app/y.rb"), PROPRIETARY)
check("un escalar NO describe este repo", repo.is_uniform(), False)
print("  CONTROL NEGATIVO: un repo de una sola concesión SÍ es uniforme")
check("repo uniforme", Repo("x/y", "master", {"": ocn}).is_uniform(), True)

# ---------------------------------------------------------------------------
print("— el reloj: el DESTINATARIO decide el entregable —")
groups = addressee_decides_deliverable(CLOCKS)
check("hay exactamente dos entregables", len(groups), 2)
reg = [g for k, g in groups.items() if "regulador" in k][0]
con = [g for k, g in groups.items() if "persona" in k][0]
check("NA entero va al regulador", sorted(reg),
      ["NA/US-OR", "NA/US-TN", "NA/US-TX", "NA/US-UT"])
check("las otras tres regiones, a la persona", sorted(con),
      ["APAC/IN", "EMEA/DE", "EMEA/UK", "LATAM/BR"])
check("ninguna región mezcla destinatarios",
      len({c.addressee for c in CLOCKS if c.region == "NA"}), 1)

print("— el silencio como llave de la instancia siguiente —")
check("DE: el vencimiento abre la Schlichtung",
      [c for c in CLOCKS if c.jurisdiction == "DE"][0].silence_opens_next_instance(), True)
check("IN: el vencimiento abre el Ombudsman",
      [c for c in CLOCKS if c.jurisdiction == "IN"][0].silence_opens_next_instance(), True)
print("  CONTROL NEGATIVO: en NA el vencimiento NO abre instancia")
check("US-TX: silencio sin llave",
      [c for c in CLOCKS if c.jurisdiction == "US-TX"][0].silence_opens_next_instance(), False)
check("todos los NA son EXPIRY_IS_SILENT",
      {c.on_expiry for c in CLOCKS if c.region == "NA"}, {EXPIRY_IS_SILENT})

print("— control de unidades: días hábiles y naturales no se suman —")
check("BR cuenta en hábiles",
      [c for c in CLOCKS if c.jurisdiction == "BR"][0].business_days, True)
check("DE cuenta en naturales",
      [c for c in CLOCKS if c.jurisdiction == "DE"][0].business_days, False)
print("  CONTROL NEGATIVO: no existe un reloj mixto en la tabla")
check("ningún reloj sin cita", [c for c in CLOCKS if not c.cite], [])

# ---------------------------------------------------------------------------
print()
print(f"PASS={PASS} FAIL={FAIL}")
sys.exit(1 if FAIL else 0)
