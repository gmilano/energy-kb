#!/usr/bin/env python3
"""Regresion de p69. Sin red: fixtures de mediciones REALES del pase 69."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stale_slug_gate import (classify, publishable, CURRENT, STALE_SLUG,
                             STALE_SUSPECTED, GONE, ANOMALY)

OR_HEAD = "111b8927f1444a8e901e7d3de68e338929bc9859"   # medido, los dos slugs
EV_HEAD = "a66663dcf3ba"                               # AfterShip/email-verifier

CASES = [
    # (nombre, ls_remote_ok, meta_item, head, canonical_head, esperado)
    ("openremote/openremote (renombrado, medido)", True,  False, OR_HEAD, OR_HEAD, STALE_SLUG),
    ("openremote/core (canonico, 2.243 estrellas)", True,  True,  OR_HEAD, OR_HEAD, CURRENT),
    ("AfterShip/email-verifier (MIT, 1.676)",       True,  True,  EV_HEAD, None,    CURRENT),
    ("reacherhq/check-if-email-exists (MIT, 10.679)",True, True,  None,    None,    CURRENT),
    ("control negativo inventado",                  False, False, None,    None,    GONE),
    ("desacuerdo sin HEAD canonico",                True,  False, OR_HEAD, None,    STALE_SUSPECTED),
    ("HEAD distinto => NO es el mismo repo",        True,  False, EV_HEAD, OR_HEAD, STALE_SUSPECTED),
    ("indice con repo que git ya no sirve",         False, True,  None,    None,    ANOMALY),
]

def main() -> int:
    bad = 0
    for name, ls_ok, meta, head, canon, want in CASES:
        got = classify(ls_ok, meta, head, canon)
        ok = got == want
        bad += not ok
        print(f"  [{'ok ' if ok else 'FAIL'}] {name:<46} -> {got}")
        if not ok:
            print(f"         esperado {want}")

    # El control positivo del propio test: solo CURRENT es publicable.
    assert publishable(CURRENT) and not publishable(STALE_SLUG), "publishable() rota"
    assert not publishable(GONE) and not publishable(STALE_SUSPECTED), "publishable() rota"

    # Discriminacion: la puerta NO puede dar el mismo veredicto a todo.
    verdicts = {classify(a, b) for a in (True, False) for b in (True, False)}
    assert len(verdicts) == 4, f"la puerta no discrimina: {verdicts}"

    print(f"\n  {len(CASES)-bad}/{len(CASES)} casos ok; 4 veredictos distintos (discrimina)")
    return 1 if bad else 0

if __name__ == "__main__":
    raise SystemExit(main())
