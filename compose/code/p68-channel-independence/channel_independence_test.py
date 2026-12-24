"""Regresion de la puerta p68. Correr: python3 -I channel_independence_test.py"""
from channel_independence import (
    classify, absence_is_sound, code_zero_implies_absence, channels_are_nested,
    containment, recovery_rate, UMBRAL_AUDITABLE, ABSENT_BOTH, UNAUDITABLE,
    UNMEASURED, RECOVERED_BY_CODE, RECOVERED_BY_NAME, PRESENT_BOTH,
)

# --- Filas REALMENTE MEDIDAS en el pase 68 (2026-12-24) ------------------
MEDIDO = {
    "agente representante CCEE":            (0, None),   # code dio 503, NO cero
    "descredenciamento energia":            (0, 687),
    "broker deregistration":                (0, 7008),
    "third party intermediary energy broker": (0, 19840),
    "representado CCEE":                    (0, 4104),
    "comercializacao varejista":            (2, 511),
    "zqxjklmwvbnptfgh_notarealtoken_68":    (0, 0),      # control negativo
    "agente_varejista":                     (1, 3),
    "desligamento_agente":                  (1, 0),      # EL CONTRAEJEMPLO
    "inabilitacao":                         (0, 459),
    "agente_representante":                 (1, 7),
    "broker_deregistration":                (0, 115),
    "intermediary_withdrawal":              (5, 0),      # segundo contraejemplo
    "representados":                        (464, 188416),
}

def eq(a, b, msg):
    assert a == b, f"{msg}: esperado {b!r}, obtenido {a!r}"

n = 0

# 1. El control negativo DEBE ser el unico ABSENT_BOTH de la serie.
absentes = [t for t, (r, c) in MEDIDO.items() if classify(r, c) == ABSENT_BOTH]
eq(absentes, ["zqxjklmwvbnptfgh_notarealtoken_68"],
   "solo el control negativo puede caer en ABSENT_BOTH"); n += 1

# 2. El contraejemplo: code==0 con repos>0. Es el estado que el pase 67 no tenia.
eq(classify(1, 0), RECOVERED_BY_NAME, "repos=1 code=0"); n += 1
eq(classify(5, 0), RECOVERED_BY_NAME, "intermediary_withdrawal"); n += 1
ok, contra = code_zero_implies_absence()
eq(ok, False, "code==0 NO implica ausencia"); n += 1
eq(contra["token"], "desligamento_agente", "contraejemplo nombrado"); n += 1

# 3. Los canales NO estan anidados, y se prueba con las filas reales.
filas = [(r, c) for r, c in MEDIDO.values() if c is not None]
eq(channels_are_nested(filas), False, "las filas reales rompen LAS DOS contenciones"); n += 1
eq(containment(filas), {"code_contains_repos": False, "repos_contains_code": False},
   "ningun canal contiene al otro"); n += 1
# Las dos contenciones son INDEPENDIENTES y la puerta no las confunde:
# este corpus rompe solo `repos_contains_code`, asi que SIGUE anidado por el
# otro lado. Conflarlas fue el defecto que esta puerta atrapo (68-P11).
eq(containment([(0, 5), (3, 9)]),
   {"code_contains_repos": True, "repos_contains_code": False},
   "solo una contencion rota"); n += 1
eq(channels_are_nested([(0, 5), (3, 9)]), True, "sobrevive una contencion"); n += 1
eq(containment([(1, 0)]), {"code_contains_repos": False, "repos_contains_code": True},
   "la contencion rota es la OTRA"); n += 1

# 4. `None` no es cero. Un 503 del canal no es una ausencia.
eq(classify(0, None), UNMEASURED, "503 no es cero"); n += 1
eq(absence_is_sound(0, None), False, "no se afirma ausencia sobre un 503"); n += 1

# 5. Umbral de auditabilidad en sus DOS fronteras (67-L6).
eq(classify(0, UMBRAL_AUDITABLE), RECOVERED_BY_CODE, "1000 es auditable"); n += 1
eq(classify(0, UMBRAL_AUDITABLE + 1), UNAUDITABLE, "1001 es inservible"); n += 1
eq(classify(464, 188416), UNAUDITABLE, "'representados' es inservible"); n += 1

# 6. absence_is_sound es FALSE para todo lo que no sea cero doble.
for r, c in [(0, 687), (1, 0), (2, 511), (0, 19840), (464, 188416)]:
    eq(absence_is_sound(r, c), False, f"ausencia no sostenible en ({r},{c})"); n += 1
eq(absence_is_sound(0, 0), True, "cero doble es el unico sostenible"); n += 1

# 7. La tasa de recuperacion AUDITABLE de este plano, que es la prueba de 68-P4.
tasa = recovery_rate(filas)
# 7 filas medidas con repos==0; 3 vuelven POR DEBAJO del umbral (687, 459, 115).
eq(round(tasa, 4), round(3 / 7, 4), "3 de 7 ceros de repos vuelven legibles"); n += 1
# Y sin el control negativo, que no es un candidato sino un instrumento: 3 de 6.
sin_control = [(r, c) for r, c in filas if not (r == 0 and c == 0)]
eq(round(recovery_rate(sin_control), 4), round(3 / 6, 4), "sin el control: 3 de 6"); n += 1
for v in (tasa, recovery_rate(sin_control)):
    assert v < 0.727, "68-P4 exige una tasa por debajo del 72,7 % del pase 67"; n += 1

# 8. Un conteo negativo es un error del medidor, no un dato.
try:
    classify(-1, 0); raise AssertionError("deberia haber fallado")
except ValueError:
    n += 1

# 9. PRESENT_BOTH existe y no se confunde con nada.
eq(classify(2, 511), PRESENT_BOTH, "comercializacao varejista"); n += 1

print(f"OK — {n} asertos, puerta p68-channel-independence")
