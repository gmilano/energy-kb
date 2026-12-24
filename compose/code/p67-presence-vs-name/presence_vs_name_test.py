#!/usr/bin/env python3
"""Regresion de p67-presence-vs-name. Correr con: python3 -I presence_vs_name_test.py"""
from presence_vs_name import classify, sweep, recovered_rate, NOISE_CEILING

fails = []


def check(name, got, want):
    if got != want:
        fails.append(f"{name}: got {got!r}, want {want!r}")


# --- Casos REALES medidos en el pase 67, con sus cifras ---
check("IsBelted (automotive, 455* conocido)", classify("IsBelted", 0, 625), "USABLE_RECOVERED")
check("supplier_of_last_resort (Kraken enum)", classify("supplier_of_last_resort", 0, 14), "USABLE_RECOVERED")
check("LAST_RESORT_SUPPLY (gridex)", classify("LAST_RESORT_SUPPLY", 0, 13), "USABLE_RECOVERED")
check("retailer_of_last_resort", classify("retailer_of_last_resort", 0, 0), "ABSENT")
check("successorRetailer", classify("successorRetailer", 0, 0), "ABSENT")
# `agent energy supplier`: repos 10, code 378.880 -> inservible PESE a tener senal en ambos
check("agent energy supplier (66-L3)", classify("agent energy supplier", 10, 378880), "UNUSABLE_FLOODED")
check("RoLR (ruido #441)", classify("RoLR", 0, 3809280), "UNUSABLE_FLOODED")
check("orphaned_customer (homonimo)", classify("orphaned_customer", 0, 292), "USABLE_RECOVERED")

# --- Frontera exacta del umbral ---
check("justo EN el techo", classify("t", 0, NOISE_CEILING), "USABLE_RECOVERED")
check("uno por encima", classify("t", 0, NOISE_CEILING + 1), "UNUSABLE_FLOODED")

# --- El control negativo ---
check("control limpio", classify("zqxjklmwvbnptfgh_notarealtoken_67", 0, 0, is_control=True), "ABSENT")
check("control que filtra", classify("x", 0, 1, is_control=True), "CONTROL_LEAK")
check("control que filtra por repos", classify("x", 2, 0, is_control=True), "CONTROL_LEAK")

# --- El barrido completo, con el control real del pase ---
rows = [("IsBelted", 0, 625), ("supplier_of_last_resort", 0, 14), ("retailer_of_last_resort", 0, 0)]
verdict, results = sweep(rows, ("zqxjklmwvbnptfgh_notarealtoken_67", 0, 0))
check("barrido con control limpio", verdict, "OK")
check("tasa de recuperacion 2 de 3", recovered_rate(results), 2 / 3)

verdict_leak, _ = sweep(rows, ("control_sucio", 0, 7))
check("barrido con control sucio se invalida", verdict_leak, "CONTROL_LEAK")

# --- recovered_rate distingue "no medible" de "cero" ---
check("sin candidatos devuelve None, no 0.0", recovered_rate([("t", 5, 5, "USABLE_AGREED")]), None)
check("cero real es 0.0", recovered_rate([("t", 0, 0, "ABSENT")]), 0.0)

# --- Entradas invalidas ---
for bad in ((-1, 5), (5, -1)):
    try:
        classify("t", bad[0], bad[1])
        fails.append(f"conteo negativo {bad} deberia fallar")
    except ValueError:
        pass
try:
    classify("t", True, 5)  # bool es subclase de int: debe rechazarse
    fails.append("bool como conteo deberia fallar")
except ValueError:
    pass
try:
    classify("   ", 0, 0)
    fails.append("token vacio deberia fallar")
except ValueError:
    pass

if fails:
    print(f"FALLOS ({len(fails)}):")
    for f in fails:
        print("  -", f)
    raise SystemExit(1)
print("p67-presence-vs-name: TODAS LAS PRUEBAS PASAN")
