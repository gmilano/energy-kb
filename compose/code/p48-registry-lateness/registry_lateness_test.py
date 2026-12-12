"""Arnes del pase 48. Offline, sin red, sin dependencias. `exit 0` = todo verde."""
import os
import sys
from datetime import date

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from registry_lateness import (  # noqa: E402
    auditable, business_days_between, comparable, deadline_met,
    add_months, due_date, event_registration_pairs, is_hex_token, lateness,
    numeral_collision, sign_collision, trigger_census, due_date_signed,
    parse_deadlines, parse_fields, proxy_is_decaying, vendorable,
)

PASS = FAIL = 0


def ok(cond, label):
    global PASS, FAIL
    if cond:
        PASS += 1
        print(f"  PASS  {label}")
    else:
        FAIL += 1
        print(f"  FAIL  {label}")


FIELDS = parse_fields()
DEADLINES = parse_deadlines()

print("== 1. el mapa del plano se lee ==")
ok(len(FIELDS) == 11, f"11 campos del plano leidos (leidos: {len(FIELDS)})")
ok(sum(1 for f in FIELDS if f["role"] == "event") == 5, "5 campos de HECHO")
ok(sum(1 for f in FIELDS if f["role"] == "registration") == 1,
   "EXACTAMENTE 1 campo de INSCRIPCION en todo el plano")

print("== 2. EL HALLAZGO: la auditabilidad es asimetrica dentro del MISMO registro ==")
ok(auditable("betreiberwechsel", FIELDS) is True,
   "betreiberwechsel SI es auditable (tiene hecho + inscripcion)")
for t in ("stilllegung_final", "stilllegung_temporal", "stilllegung_mixta"):
    ok(auditable(t, FIELDS) is False, f"{t} NO es auditable (hecho sin inscripcion)")
pairs = event_registration_pairs(FIELDS)
ok(len(pairs["stilllegung_final"]["event"]) == 1
   and pairs["stilllegung_final"]["registration"] == [],
   "stilllegung_final: 1 fecha de hecho, 0 de inscripcion")
ok(sum(len(v["event"]) for k, v in pairs.items() if k.startswith("stilllegung")) == 4,
   "las cuatro formas de Stilllegung aportan 4 fechas de hecho y ninguna de inscripcion")

print("== 3. CORTAFUEGOS DE UNIDAD: el mismo numeral, distinta magnitud de tiempo ==")
ok(comparable("calendar_day", "calendar_day") is True, "calendar_day consigo misma")
ok(comparable("calendar_day", "business_day") is False,
   "20 dias NATURALES y 20 dias HABILES no son comparables")
ok(comparable("month", "calendar_day") is True, "month y calendar_day: misma magnitud")
col = numeral_collision(DEADLINES)
ok(len(col) == 1, f"EJE 1: exactamente 1 colision de magnitud (hallada: {len(col)})")
ok(col and col[0][2] == 20 and {col[0][3], col[0][4]} == {"calendar_day", "business_day"},
   "EJE 1: la colision es 20 natural (Ausgrid) vs 20 habil (AEMO/Essential)")

print("== 3b. EJE 2: el MISMO numeral y la MISMA unidad, con SIGNO opuesto ==")
sg = sign_collision(DEADLINES)
ok(len(sg) == 2, f"EJE 2: 2 colisiones de signo medidas (halladas: {len(sg)})")
ok(all(x[2] == 30 and x[3] == "calendar_day" for x in sg),
   "EJE 2: las dos son '30 dias naturales' con direccion opuesta")
ok({x[0] for x in sg} == {"US-LA"} and {x[1] for x in sg} == {"US-MD", "US-RCMU"},
   "EJE 2: Luisiana (despues) contra Maryland y RCMU (antes)")
hecho = date(2026, 12, 20)
ok(due_date_signed(hecho, 30, "calendar_day", "prospectivo") == date(2026, 11, 20),
   "EJE 2: prospectivo vence 30 dias ANTES del hecho")
ok(due_date_signed(hecho, 30, "calendar_day", "retrospectivo") == date(2027, 1, 19),
   "EJE 2: retrospectivo vence 30 dias DESPUES del hecho")
ok((due_date_signed(hecho, 30, "calendar_day", "retrospectivo")
    - due_date_signed(hecho, 30, "calendar_day", "prospectivo")).days == 60,
   "EJE 2: el MISMO '30 dias' abre 60 dias de horquilla segun el signo")

print("== 3c. EJE 3: el hecho del que arranca el reloj ==")
tc = trigger_census(DEADLINES)
ok(len(DEADLINES) == 11, f"11 plazos en la tabla (leidos: {len(DEADLINES)})")
ok(len(tc) == 11, "EJE 3: 11 plazos y 11 hechos generadores DISTINTOS: ni uno se repite")
ok(all(v == 1 for v in tc.values()), "EJE 3: ningun hecho generador aparece dos veces")
ok(sum(1 for d in DEADLINES if d["direccion"] == "prospectivo") == 3,
   "3 de los 11 deberes son PROSPECTIVOS (avisar antes)")

print("== 4. el retraso se calcula, y la unidad cambia el VEREDICTO ==")
ev, reg = date(2026, 11, 2), date(2026, 11, 27)   # 25 dias naturales
ok(lateness(ev, reg, "calendar_day") == 25, "25 dias naturales")
ok(business_days_between(ev, reg) == 19, "19 dias habiles en el mismo intervalo")
ok(deadline_met(ev, reg, 20, "calendar_day") is False, "INCUMPLE con plazo natural de 20")
ok(deadline_met(ev, reg, 20, "business_day") is True, "CUMPLE con plazo habil de 20")
ok(deadline_met(ev, reg, 1, "month") is True, "CUMPLE el plazo aleman de 1 mes")

print("== 5. el plazo de 1 mes aleman, en el borde ==")
ok(lateness(date(2026, 1, 31), date(2026, 2, 28), "month") == 0,
   "31-ene a 28-feb cuenta 0 meses (dia menor => mes no cumplido)")
ok(lateness(date(2026, 1, 15), date(2026, 2, 15), "month") == 1, "15-ene a 15-feb = 1 mes")
ok(deadline_met(date(2026, 1, 15), date(2026, 3, 1), 1, "month") is False,
   "mes y medio INCUMPLE el plazo de 1 mes")
ok(lateness(date(2026, 1, 15), date(2026, 3, 1), "month") == 1,
   "y el conteo TRUNCADO dice 1 mes: por eso truncar no sirve de veredicto (T348)")
ok(due_date(date(2026, 1, 15), 1, "month") == date(2026, 2, 15), "vencimiento 15-ene +1m = 15-feb")
ok(add_months(date(2026, 1, 31), 1) == date(2026, 2, 28), "31-ene +1m recorta a 28-feb (2026 no bisiesto)")
ok(add_months(date(2024, 1, 31), 1) == date(2024, 2, 29), "31-ene-2024 +1m recorta a 29-feb (bisiesto)")
ok(add_months(date(2026, 12, 15), 1) == date(2027, 1, 15), "cruce de ano")
ok(due_date(date(2026, 11, 2), 20, "calendar_day") == date(2026, 11, 22), "20 naturales desde 2-nov = 22-nov")
ok(due_date(date(2026, 11, 2), 20, "business_day") == date(2026, 11, 30),
   "20 HABILES desde 2-nov = 30-nov: ocho dias mas que el mismo numeral natural")

print("== 6. el sucedaneo caduca ==")
ok(proxy_is_decaying("proxy") is True, "DatumLetzteAktualisierung es sucedaneo caducable")
ok(proxy_is_decaying("registration") is False, "una fecha de inscripcion no caduca")
ok([f["de"] for f in FIELDS if f["role"] == "proxy"] == ["DatumLetzteAktualisierung"],
   "el unico sucedaneo del plano es DatumLetzteAktualisierung")

print("== 7. contagio de licencia: por que este arnes NO vendoriza el ancla ==")
ok(vendorable("AGPL-3.0") is False, "AGPL-3.0 no se embarca (open-MaStR, 151*)")
ok(vendorable("AGPL-3.0-or-later") is False, "AGPL-3.0-or-later tampoco")
ok(vendorable("MIT") is True, "MIT si")
ok(vendorable("Apache-2.0") is True, "Apache-2.0 si")
ok(vendorable("CC0-1.0") is True, "CC0-1.0 si")
ok(vendorable("LGPL-2.1") is False, "LGPL-2.1 queda fuera por precaucion")
ok(vendorable("NOASSERTION") is False, "NOASSERTION no es permiso")
ok(vendorable(None) is False, "campo vacio no es permiso")

print("== 8. el acronimo que es hexadecimal (mecanismo de automotive, en este plano) ==")
ok(is_hex_token("ABB") is True, "ABB es hex valido (2747): sin cero certificado")
ok(is_hex_token("BAFA") is True, "BAFA es hex valido (47866)")
ok(is_hex_token("CAFE") is True, "CAFE es hex valido")
ok(is_hex_token("MaStR") is False, "MaStR NO es hex")
ok(is_hex_token("DER") is False, "DER NO es hex (R no es digito hex)")
ok(is_hex_token("Stilllegung") is False, "Stilllegung NO es hex")

print("== 9. las fixtures declaran su naturaleza de FUENTE ==")
ok(all(d["fuente"] == "secundaria" for d in DEADLINES),
   "los 5 plazos estan marcados SECUNDARIA (20 pases sin fuente primaria)")
ok({d["jurisdiccion"] for d in DEADLINES} ==
   {"DE", "AU-NSW", "AU-NEM", "US-LA", "US-CA", "US-MD", "US-RCMU", "BR", "JP"},
   "nueve jurisdicciones, las cinco regiones representadas")
ok(any(d["unidad"] == "none" for d in DEADLINES),
   "Brasil queda registrado SIN plazo leido, no con un plazo inventado")

print("== 10. controles negativos (lo que debe romperse, se rompe) ==")
try:
    due_date_signed(date(2026, 1, 1), 30, "business_day", "prospectivo")
    ok(False, "prospectivo en dias habiles deberia lanzar (no se ha modelado)")
except ValueError:
    ok(True, "prospectivo en dias habiles lanza ValueError en vez de inventar")
try:
    due_date_signed(date(2026, 1, 1), 30, "calendar_day", "lateral")
    ok(False, "direccion invalida deberia lanzar")
except ValueError:
    ok(True, "direccion invalida lanza ValueError")
for bad in ("dias", "", "DAY", "semana"):
    try:
        comparable(bad, "month")
        ok(False, f"unidad invalida {bad!r} deberia lanzar")
    except ValueError:
        ok(True, f"unidad invalida {bad!r} lanza ValueError")
try:
    business_days_between(date(2026, 5, 2), date(2026, 5, 1))
    ok(False, "orden invertido deberia lanzar")
except ValueError:
    ok(True, "orden invertido lanza ValueError")
ok(auditable("transicion_inventada", FIELDS) is False,
   "transicion inexistente no es auditable (control inventado)")

print(f"\nPASS={PASS} FAIL={FAIL}")
sys.exit(1 if FAIL else 0)
