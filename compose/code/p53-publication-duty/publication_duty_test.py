"""Controles del p53-publication-duty. `python3 -I publication_duty_test.py`

Cada control declara si debe DISPARAR o CALLAR, y el criterio está en el
docstring ANTES de la cuenta (nominación nº 2 del `pase 52`).
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from publication_duty import (
    Read, Grant, Repo, CountingRule, PublishedSeries, SERIES,
    DATABASE_RIGHT, PERMISSIVE, COPYLEFT, NO_GRANT, BY_REFERENCE, AS_FULL_TEXT,
    ABSENT, ABSENT_BODY_SHA12, MIT_BAND, addressee_census, comparable_census,
    word_boundary_census,
)

P = F = 0
def ck(name, got, want):
    global P, F
    if got == want:
        P += 1
    else:
        F += 1
        print(f"  FAIL {name}: got {got!r} want {want!r}")

# --- fixtures medidas en el pase 53, con bytes y digestos reales -------------
r_mcp   = Read("LICENSE", 200, 1070, "42501667035e")
r_quant = Read("LICENSE", 200, 1067, "81dfe0b57f47")
r_seb   = Read("LICENSE", 200, 1258, "1383f43990d6")
r_odbl  = Read("LICENSE", 200, 25278, "607680718977")
r_ckan  = Read("LICENSE.txt", 200, 2504, "843897bdf5db")
r_404   = Read("LICENSE", 404, 14, ABSENT_BODY_SHA12)

# 1. El cuerpo de ausencia es una ausencia, venga con el código que venga.
ck("404 es ausencia", r_404.is_absence, True)
ck("200 real no es ausencia", r_mcp.is_absence, False)
ck("200 con cuerpo de ausencia (pagina blanda) ES ausencia",
   Read("LICENSE", 200, 14, ABSENT_BODY_SHA12).is_absence, True)

# 2. CAUSA Nº 8: el objeto de la concesion es el DATO, no el programa.
g_odbl = Grant("LICENSE", COPYLEFT, AS_FULL_TEXT, r_odbl, subject="data")
ck("ODbL => DATABASE_RIGHT", g_odbl.cause, DATABASE_RIGHT)
g_cc0 = Grant("LICENSE", PERMISSIVE, ABSENT, None, subject="data")
ck("CC0 sobre datos => MISMA causa, no la n9", g_cc0.cause, DATABASE_RIGHT)
g_mit = Grant("LICENSE", PERMISSIVE, AS_FULL_TEXT, r_mcp, subject="code")
ck("MIT sobre codigo => sin causa nueva", g_mit.cause, None)

# 3. Banda MIT: un fichero LARGO no es sospechoso (deuda 3 de automotive).
ck("1070 B dentro de la banda", MIT_BAND[0] <= r_mcp.nbytes <= MIT_BAND[1], True)
ck("1258 B FUERA de la banda y aun asi canonico",
   r_seb.nbytes > MIT_BAND[1], True)

# 4. seb-normas: MIT + apendice de alcance => la API dice NOASSERTION.
seb = Repo("Janderson-eng/seb-normas", "main", "NOASSERTION",
           [Grant("LICENSE", PERMISSIVE, AS_FULL_TEXT, r_seb, body_lower=
                  "mit license ... --- os documentos normativos ... nao estao cobertos")])
ck("seb-normas describible por escalar", seb.grants[0].is_scalar_describable(), True)
ck("seb-normas no es FIELD_ONLY", seb.field_only(), False)
ck("seb-normas unidad = REPO", seb.licence_units(), "REPO")

# 5. CKAN: AGPL por referencia + BSD-3 sobre UN FICHERO, y dice "parts of".
ckan = Repo("ckan/ckan", "master", "NOASSERTION", [
    Grant("LICENSE.txt", COPYLEFT, BY_REFERENCE, r_ckan,
          carve_out_paths=("ckan/lib/pagination.py",),
          body_lower="the ckan/lib/pagination.py module contains parts of the "
                     "webhelpers library ... portions of webhelpers covered by"),
])
ck("ckan NO describible por escalar", ckan.grants[0].is_scalar_describable(), False)
ck("ckan nombra un FRAGMENTO", ckan.grants[0].names_fragment(), True)
ck("ckan unidad = FRAGMENT", ckan.licence_units(), "FRAGMENT")
ck("ckan: app/ es copyleft", ckan.verdict_for_path("ckan/model/user.py"), COPYLEFT)
ck("ckan: el fichero nombrado es permisivo",
   ckan.verdict_for_path("ckan/lib/pagination.py"), PERMISSIVE)
ck("ckan no es uniforme", ckan.is_uniform(), False)

# 6. FIELD_ONLY: la API afirma CC0 y no hay un byte detras en 5 rutas.
dno = Repo("nswnpg/OfgemDNOdataX", "main", "CC0-1.0",
           [Grant(p, NO_GRANT, ABSENT, r_404) for p in
            ("LICENSE", "LICENSE.md", "LICENCE", "COPYING", "LICENSE.txt")])
ck("OfgemDNOdataX es FIELD_ONLY", dno.field_only(), True)
ck("OfgemDNOdataX veredicto real", dno.verdict_for_path("README.md"), NO_GRANT)
ck("un repo con bytes NO es FIELD_ONLY",
   Repo("x", "main", "MIT", [g_mit]).field_only(), False)
ck("NOASSERTION nunca es FIELD_ONLY (no afirma nada)",
   Repo("y", "main", "NOASSERTION", [Grant("LICENSE", NO_GRANT, ABSENT, r_404)]).field_only(),
   False)

# 7. La pieza del plano: publicado != comparable.
sin_regla = CountingRule(None, "quarterly", (), ">1e6 cuentas", None)
ck("criterio incompleto", sin_regla.is_complete(), False)
ck("que le falta", sin_regla.missing(), ("unit", "version"))
con_regla = CountingRule("un contacto registrado como queja", "quarterly",
                         ("major event day IEEE 1366 2.5 sigma",),
                         ">1e6 cuentas", "2026-Q3")
ck("criterio completo", con_regla.is_complete(), True)

s_bad = PublishedSeries("UK (Ofgem)", "EMEA", "regulator", "supplier", "quarterly", None)
ck("sin criterio => no comparable", s_bad.is_comparable, False)
ck("sin criterio => el entregable es el CRITERIO", s_bad.deliverable, "COUNTING_RULE")
s_ok = PublishedSeries("x", "EMEA", "supplier", "supplier", "quarterly", con_regla)
ck("con criterio => panel", s_ok.deliverable, "DASHBOARD")
ck("publica el propio obligado => destinatario PUBLICO", s_ok.addressee, "PUBLIC")
ck("publica el regulador => destinatario REGULADOR", s_bad.addressee, "REGULATOR")

# 8. El censo del plano, tal como se publica en intel/market.md.
ck("6 series vivas, todas al REGULADOR", addressee_census(), {"REGULATOR": 6})
ck("0 de 6 comparables", comparable_census(), (0, 6))
ck("7 series tabuladas (6 vivas + Alemania sin deber)", len(SERIES), 7)

# 9. El fallo del instrumento del pase 53, convertido en control.
texto = "DECLARA el especifico de diciembre; el DEC y el FEC del ensayo FEC."
ck("DEC con frontera", word_boundary_census(texto, "DEC"), 1)
ck("FEC con frontera", word_boundary_census(texto, "FEC"), 2)
ck("sin frontera DEC se dispara", texto.count("DEC"), 2)
ck("ENS no aparece con frontera", word_boundary_census(texto, "ENS"), 0)

# 10. Invariante del Read: el digesto de ausencia exige 14 B.
try:
    Read("LICENSE", 404, 999, ABSENT_BODY_SHA12)
    ck("digesto de ausencia con bytes falsos", "no-lanzo", "ValueError")
except ValueError:
    P += 1

print(f"PASS={P} FAIL={F}")
sys.exit(1 if F else 0)
