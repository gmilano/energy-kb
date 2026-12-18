"""p56-self-disconnection — la puerta nº 29, ejecutable.

Hereda `p55-reconnection-duty` SIN REESCRIBIRLO (deuda 14): entran por import
los veredictos, las notaciones, las 8 causas, `AbsenceClaim`,
`probe_is_declared()` (C12) y `clock_start_is_resolved()` (C13).

🔴 `P4` de este pase se volvió a sellar apostando a que NO hay novena causa, con
el mismo criterio escrito (*una causa nueva exige un MECANISMO nuevo de
concesión*). Las 17 licencias leídas resolvieron todas a lo ya escrito, así que
este módulo NO añade causas. Añade DOS comprobaciones, con su criterio delante:

  1. absence_declares_languages() — C14. **Una sonda de ausencia mide su propia
     lista de rutas Y SU PROPIA LISTA DE IDIOMAS.** El `pase 55` descubrió la
     mitad de rutas (`LICENCE`); este pase descubre la mitad de idiomas: la
     nominación que definió este plano censó CINCO tokens, los cinco en inglés,
     y declaró virgen un plano del que esta KB ya tenía 108 ocurrencias en
     castellano (`prepago` 25, `saldo` 24, `recarga` 59). Por eso una
     `AbsenceClaim` sin `probe_languages` es un DEFECTO, no un hallazgo.

  2. quantity_is_attributed() — C15. **La pieza del plano.** El deber de atender
     al cliente de prepago sin saldo existe en las cuatro regiones y la cantidad
     que lo satisface viene en CUATRO UNIDADES distintas, una de ellas vacía:
     Texas una moneda con tope (16 TAC 25.498), Australia una FÓRMULA (3 días de
     consumo medio, NERR Parte 8), Brasil una ENERGÍA (20 kWh, REN 610/2014) y
     Gran Bretaña NINGÚN NÚMERO (SLC 27A: Ofgem declinó fijar importes). Luego
     un entero desnudo no representa el deber: toda cantidad lleva UNIDAD y
     AUTOR (regulador u obligado). `resolve()` FALLA en vez de estimar cuando el
     autor es el obligado, por la misma razón que el `RateRegistry` del pase 54:
     una política de empresa no se interpola.

Autotest: `python3 self_disconnection.py --autotest`.
"""
from __future__ import annotations

import sys
from dataclasses import dataclass, field
from pathlib import Path

_P55 = Path(__file__).resolve().parent.parent / "p55-reconnection-duty"
if str(_P55) not in sys.path:
    sys.path.insert(0, str(_P55))

try:  # el gate heredado es la fuente de verdad; no se reescribe aquí
    from reconnection_duty import (  # type: ignore  # noqa: F401
        AbsenceClaim, probe_is_declared,
    )
    INHERITED = True
except Exception:  # pragma: no cover
    INHERITED = False

    @dataclass
    class AbsenceClaim:  # type: ignore[no-redef]
        subject: str = ""
        probe_paths: tuple = ()

    def probe_is_declared(claim) -> bool:  # type: ignore[no-redef]
        return bool(getattr(claim, "probe_paths", ()))

# --------------------------------------------------------------- C14 --------
# La lista de IDIOMAS con que esta casa debe censar, medida en este pase:
# el corpus de `energy` está escrito en castellano y cita en portugués,
# alemán e inglés. Censar sólo en inglés produjo 0/0/0/0/1 donde había 108.
CORPUS_LANGUAGES = ("es", "en", "pt", "de")

# Rutas de licencia, lista corregida del pase 55 (grafía británica incluida).
LICENCE_PATHS = ("LICENSE", "LICENSE.md", "LICENSE.txt", "COPYING",
                 "LICENCE", "LICENCE.md", "LICENCE.txt", "COPYRIGHT")


@dataclass
class LanguageAwareAbsence:
    """Una afirmación de ausencia con sus DOS listas declaradas."""
    subject: str
    probe_paths: tuple = ()
    probe_languages: tuple = ()
    tokens: tuple = ()
    hits: int = 0

    def defects(self) -> list[str]:
        out: list[str] = []
        if not self.probe_paths and not self.tokens:
            out.append("C12: afirmación de ausencia sin lista de rutas ni tokens")
        if not self.probe_languages:
            out.append("C14: afirmación de ausencia sin lista de IDIOMAS")
        elif self.tokens:
            missing = [l for l in CORPUS_LANGUAGES if l not in self.probe_languages]
            if missing:
                out.append("C14: censo monolingüe, faltan idiomas del corpus: "
                           + ",".join(missing))
        return out


def absence_declares_languages(claim: LanguageAwareAbsence) -> bool:
    """C14. Devuelve True sólo si la ausencia declara rutas/tokens E idiomas."""
    return not claim.defects()


# --------------------------------------------------------------- C15 --------
REGULATOR, OBLIGOR, ABSENT_AUTHOR = "REGULATOR", "OBLIGOR", "NO_AUTHOR"
UNIT_MONEY, UNIT_ENERGY, UNIT_FORMULA, UNIT_NONE = "money", "energy", "formula", "none"
_UNITS = (UNIT_MONEY, UNIT_ENERGY, UNIT_FORMULA, UNIT_NONE)


class UnattributedQuantity(ValueError):
    """Se alza cuando se pide resolver una cantidad que esta casa no puede fijar."""


@dataclass
class DutyQuantity:
    """La cantidad que satisface el deber, con unidad y autor OBLIGATORIOS."""
    jurisdiction: str
    unit: str
    author: str
    value: float | None = None
    currency: str | None = None
    note: str = ""
    source_grade: str = "SECUNDARIO"

    def defects(self) -> list[str]:
        out: list[str] = []
        if self.unit not in _UNITS:
            out.append(f"C15: unidad desconocida {self.unit!r}")
        if self.author not in (REGULATOR, OBLIGOR, ABSENT_AUTHOR):
            out.append(f"C15: autor desconocido {self.author!r}")
        if self.unit == UNIT_MONEY and not self.currency:
            out.append("C15: cantidad monetaria sin moneda")
        if self.unit in (UNIT_MONEY, UNIT_ENERGY) and self.value is None:
            out.append("C15: cantidad numérica sin valor")
        if self.unit == UNIT_NONE and self.value is not None:
            out.append("C15: unidad 'none' con valor: contradicción")
        if self.unit == UNIT_FORMULA and not self.note:
            out.append("C15: fórmula sin enunciado")
        return out


def quantity_is_attributed(q: DutyQuantity) -> bool:
    """C15. Una cantidad desnuda (sin unidad o sin autor) es un DEFECTO."""
    return not q.defects()


def resolve_credit(q: DutyQuantity, *, kwh_price: float | None = None) -> float:
    """Devuelve el crédito en kWh entregables, o FALLA.

    🔴 Falla —no estima— en los dos casos que este pase midió:
      · autor = OBLIGOR  → la cifra es política de empresa (GB), no se interpola.
      · unidad = formula → depende del consumo del propio cliente (AU).
    Y cuantiza al formato de hilo STS medido en `nxtgrid/nxt-sts`: el crédito
    viaja en DÉCIMAS de kWh dentro de un campo de 16 bits.
    """
    if q.defects():
        raise UnattributedQuantity("; ".join(q.defects()))
    if q.author == OBLIGOR or q.author == ABSENT_AUTHOR:
        raise UnattributedQuantity(
            f"{q.jurisdiction}: la cantidad la fija el OBLIGADO, no el regulador; "
            "hace falta la política del suministrador, no una interpolación")
    if q.unit == UNIT_FORMULA:
        raise UnattributedQuantity(
            f"{q.jurisdiction}: la cantidad es una FÓRMULA sobre el consumo del "
            f"propio cliente ({q.note}); no hay constante que devolver")
    if q.unit == UNIT_NONE:
        raise UnattributedQuantity(f"{q.jurisdiction}: no hay cantidad que resolver")
    if q.unit == UNIT_ENERGY:
        return _quantise_sts(float(q.value))
    if kwh_price is None or kwh_price <= 0:
        raise UnattributedQuantity(
            f"{q.jurisdiction}: cantidad en {q.currency} y sin tarifa; la "
            "conversión a kWh es parte del deber y no está regulada")
    return _quantise_sts(float(q.value) / kwh_price)


def _quantise_sts(kwh: float) -> float:
    """Décimas de kWh, truncando: el token nunca entrega MÁS de lo pedido."""
    return int(kwh * 10) / 10.0


# El registro medido en este pase. Cuatro jurisdicciones, cuatro unidades.
MEASURED_QUANTITIES = (
    DutyQuantity("US-TX", UNIT_MONEY, REGULATOR, 10.0, "USD",
                 "saldo de desconexión, tope residencial (16 TAC 25.498)"),
    DutyQuantity("AU", UNIT_FORMULA, REGULATOR, None, None,
                 "3 días de consumo medio, redondeado a 1,00 AUD (NERR Parte 8)"),
    DutyQuantity("BR", UNIT_ENERGY, REGULATOR, 20.0, None,
                 "crédito emergencial de 20 kWh a petición (REN 610/2014)"),
    DutyQuantity("GB", UNIT_NONE, OBLIGOR, None, None,
                 "SLC 27A: deber de ofrecer; Ofgem declinó fijar importes y horas"),
)


def _autotest() -> int:
    fails = 0

    def check(name: str, got, want) -> None:
        nonlocal fails
        ok = got == want
        print(f"  [{'OK ' if ok else 'FAIL'}] {name}: {got!r}")
        if not ok:
            fails += 1
            print(f"         esperado {want!r}")

    print("C14 — una ausencia declara rutas E idiomas")
    check("censo monolingüe de la nominación nº 3 del pase 55",
          absence_declares_languages(LanguageAwareAbsence(
              "plano prepago virgen", tokens=("self-disconnection", "prepayment"),
              probe_languages=("en",))), False)
    check("el mismo censo con los cuatro idiomas del corpus",
          absence_declares_languages(LanguageAwareAbsence(
              "plano prepago virgen",
              tokens=("self-disconnection", "prepago", "saldo"),
              probe_languages=CORPUS_LANGUAGES, hits=108)), True)
    check("ausencia de licencia con rutas y sin idiomas",
          absence_declares_languages(LanguageAwareAbsence(
              "bixbd/desco-prepaid-api NO_GRANT", probe_paths=LICENCE_PATHS)), False)
    check("ausencia de licencia con rutas e idiomas (una licencia no se traduce)",
          absence_declares_languages(LanguageAwareAbsence(
              "bixbd/desco-prepaid-api NO_GRANT", probe_paths=LICENCE_PATHS,
              probe_languages=("en",))), True)
    check("ausencia sin rutas ni tokens ni idiomas",
          absence_declares_languages(LanguageAwareAbsence("nada")), False)

    print("C15 — toda cantidad lleva unidad y autor")
    for q in MEASURED_QUANTITIES:
        check(f"medida {q.jurisdiction} bien formada", quantity_is_attributed(q), True)
    check("entero desnudo (sin unidad ni autor)",
          quantity_is_attributed(DutyQuantity("??", "10", "ofgem", 10.0)), False)
    check("monetaria sin moneda",
          quantity_is_attributed(DutyQuantity("US-TX", UNIT_MONEY, REGULATOR, 10.0)), False)
    check("unidad 'none' con valor",
          quantity_is_attributed(DutyQuantity("GB", UNIT_NONE, OBLIGOR, 5.0)), False)
    check("fórmula sin enunciado",
          quantity_is_attributed(DutyQuantity("AU", UNIT_FORMULA, REGULATOR)), False)

    print("resolve_credit — falla en vez de estimar")
    check("BR 20 kWh resuelve",
          resolve_credit(MEASURED_QUANTITIES[2]), 20.0)
    check("TX 10 USD a 0,15 USD/kWh, cuantizado a décimas",
          resolve_credit(MEASURED_QUANTITIES[0], kwh_price=0.15), 66.6)
    for label, q, kw in (("GB sin cifra", MEASURED_QUANTITIES[3], None),
                         ("AU fórmula", MEASURED_QUANTITIES[1], None),
                         ("TX sin tarifa", MEASURED_QUANTITIES[0], None)):
        try:
            resolve_credit(q, kwh_price=kw)
            print(f"  [FAIL] {label}: devolvió un número en vez de fallar")
            fails += 1
        except UnattributedQuantity as exc:
            print(f"  [OK ] {label} falla como debe: {exc}")

    print("cuantización STS (décimas de kWh, truncando)")
    check("1,99 kWh -> 1,9", _quantise_sts(1.99), 1.9)
    check("0,04 kWh -> 0,0 (el token no entrega nada)", _quantise_sts(0.04), 0.0)

    print(f"\nheredado de p55: {INHERITED}")
    print(f"total fallos: {fails}")
    return 1 if fails else 0


if __name__ == "__main__":
    if "--autotest" in sys.argv:
        raise SystemExit(_autotest())
    print(__doc__)
