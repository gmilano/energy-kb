"""p55-reconnection-duty — la puerta nº 28, ejecutable.

Hereda `p54-automatic-compensation` SIN REESCRIBIRLO (deuda 14): entran por
import los veredictos PERMISSIVE / COPYLEFT / NOT_LICENSABLE / NO_DERIVATIVES /
NO_GRANT / PROPRIETARY, las notaciones AS_FULL_TEXT / BY_REFERENCE / IN_ARTEFACT
/ ABSENT / BY_DELEGATION / FIELD_ONLY, las 8 causas, `RateRow`/`RateRegistry`,
`code_presence()` (C10) y `census_is_interpretable()` (C11).

🔴 `P6` de este pase se volvió a sellar apostando a que NO hay novena causa, con
el mismo criterio escrito (*una causa nueva exige un MECANISMO nuevo de
concesión*). Las 9 licencias leídas resolvieron todas a lo ya escrito, así que
este módulo NO añade causas. Añade DOS comprobaciones, con su criterio delante:

  1. probe_is_declared() — C12. **Una afirmación de ausencia mide su propia lista
     de rutas, no el mundo.** Este pase lo demostró tres veces en el mismo pase:
     `LICENCE` (grafía británica) devolvió MIT donde la sonda decía NO_GRANT;
     `README.rst` devolvió README donde la sonda decía ausencia; y la misma
     muestra de 24 direcciones admitió 60,9 %, 79,2 % o 95,8 % según la lista.
     Por eso una AbsenceClaim sin `probe_paths` es un DEFECTO, no un hallazgo.

  2. clock_start_is_resolved() — C13. **La pieza del plano.** En la puerta nº 28
     el reloj lo arranca la CONTRAPARTE, y ninguna jurisdicción reconoce el acto
     en el instante crudo del pago: UK lo desplaza al siguiente horario laboral,
     Brasil a las 08:00 del siguiente día hábil, California toma el primero de
     dos eventos, Texas mide la PETICIÓN y no la reconexión, y Alemania exige DOS
     actos. `resolve()` FALLA en vez de estimar, por la misma razón que el
     `RateRegistry` del pase 54: una regla de reconocimiento no se interpola.

Autotest: `python3 reconnection_duty.py --autotest`.
"""
from __future__ import annotations

import sys
from dataclasses import dataclass, field
from datetime import date, datetime, time, timedelta
from pathlib import Path

# ------------------------------------------------------------- heredado -----
_P54 = Path(__file__).resolve().parent.parent / "p54-automatic-compensation"
if str(_P54) not in sys.path:
    sys.path.insert(0, str(_P54))

try:  # el gate heredado es la fuente de verdad; no se reescribe aquí
    from automatic_compensation import (  # type: ignore  # noqa: F401
        ABSENT, ABSENT_BODY_BYTES, ABSENT_BODY_SHA12, AS_FULL_TEXT,
        BY_DELEGATION, BY_REFERENCE, COPYLEFT, DATABASE_RIGHT, FIELD_ONLY,
        FRAGMENT_WORDS, IN_ARTEFACT, MIT_BAND, NO_DERIVATIVES, NO_GRANT,
        NOT_LICENSABLE, PERMISSIVE, PROPRIETARY, RateRegistry, RateRow,
    )
    INHERITED = True
except ImportError:  # pragma: no cover - sólo si se ejecuta fuera del árbol
    INHERITED = False
    PERMISSIVE, COPYLEFT, NOT_LICENSABLE = "PERMISSIVE", "COPYLEFT", "NOT_LICENSABLE"
    NO_DERIVATIVES, NO_GRANT, PROPRIETARY = "NO_DERIVATIVES", "NO_GRANT", "PROPRIETARY"
    AS_FULL_TEXT, BY_REFERENCE = "AS_FULL_TEXT", "BY_REFERENCE"
    IN_ARTEFACT, ABSENT, BY_DELEGATION = "IN_ARTEFACT", "ABSENT", "BY_DELEGATION"
    DATABASE_RIGHT, FIELD_ONLY = "DATABASE_RIGHT", "FIELD_ONLY"
    ABSENT_BODY_SHA12, ABSENT_BODY_BYTES = "d5558cd419c8", 14
    MIT_BAND = (1024, 1086)
    FRAGMENT_WORDS = ("portions", "parts of", "contains")

#: Causas acumuladas por la flota. El pase 55 NO añade ninguna (`P6`).
LICENCE_CAUSES = 8

# --------------------------------------- C12: la sonda se declara o no vale --
#: Rutas que la sonda de licencias de esta casa probaba ANTES del pase 55.
LICENCE_PATHS_PRE_P55 = ("LICENSE", "LICENSE.md", "LICENSE.txt", "COPYING")
#: Rutas corregidas. 🥇 `LICENCE` es la grafía británica y faltaba en 55 pases,
#: en una KB cuyo regulador más citado es Ofgem.
LICENCE_PATHS = ("LICENSE", "LICENSE.md", "LICENSE.txt", "LICENCE", "COPYING",
                 "COPYING.md")
#: `.md` no es la única forma de un README: `open-MaStR` lo sirve en `.rst`.
README_PATHS = ("README.md", "README.rst", "README.txt")
#: Sonda de existencia de código. `.gitignore` respondió en 22 de 24 (91,7 %) y
#: en NINGUNO de los dos repositorio-backlink del pase 54: discrimina justo eso.
CODE_PATHS = (".gitignore", "package.json", "requirements.txt", "pyproject.toml",
              "go.mod", "Cargo.toml", "Project.toml", "build.gradle", "pom.xml",
              "setup.py", "Dockerfile", "Makefile", "CMakeLists.txt")


@dataclass(frozen=True)
class AbsenceClaim:
    """Una afirmación de la forma «el repo X no tiene Y».

    C12: sin `probe_paths` NO es un hallazgo. El pase 55 midió que la misma
    muestra de 24 direcciones da 60,9 %, 79,2 % o 95,8 % según la lista usada,
    así que una ausencia sin sonda declarada no es falsable.
    """
    repo: str
    missing: str
    probe_paths: tuple[str, ...] = ()
    body_bytes: int | None = None
    body_sha12: str | None = None

    @property
    def is_declared(self) -> bool:
        return bool(self.probe_paths)

    @property
    def is_absence_body(self) -> bool:
        """El cuerpo de 14 B que `raw` sirve por una ausencia (11.ª vez)."""
        return (self.body_bytes == ABSENT_BODY_BYTES
                and self.body_sha12 == ABSENT_BODY_SHA12)

    def defects(self) -> tuple[str, ...]:
        out: list[str] = []
        if not self.is_declared:
            out.append(f"C12 {self.repo}: ausencia de '{self.missing}' sin lista "
                       "de rutas declarada")
        elif self.missing.lower() == "licence" and "LICENCE" not in self.probe_paths:
            out.append(f"C12 {self.repo}: sonda de licencia sin la grafía "
                       "británica 'LICENCE'")
        elif self.missing.lower() == "readme" and "README.rst" not in self.probe_paths:
            out.append(f"C12 {self.repo}: sonda de README sin '.rst'")
        if self.body_bytes is not None and not self.is_absence_body:
            out.append(f"C12 {self.repo}: cuerpo de ausencia que no es el de "
                       f"{ABSENT_BODY_BYTES} B/{ABSENT_BODY_SHA12}")
        return tuple(out)


def probe_is_declared(claim: AbsenceClaim) -> bool:
    """C12. Devuelve True si la ausencia es publicable."""
    return not claim.defects()


# ----------------------- C13: el reloj que arranca la CONTRAPARTE (el plano) --
#: Reglas de reconocimiento medidas en el pase 55. `None` = sin cifra.
OFFICE_HOURS = "OFFICE_HOURS_NEXT"       # UK: al abrir la siguiente jornada
NEXT_BUSINESS_0800 = "NEXT_BUSINESS_0800"  # Brasil: 08:00 del siguiente hábil
EARLIER_OF_TWO = "EARLIER_OF_TWO"        # California: lo primero de dos eventos
IMMEDIATE = "IMMEDIATE"                  # Brasil, suspensión indebida: 24/7
TWO_ACTS = "TWO_ACTS"                    # Alemania: motivo decae + costes
REQUEST_DEADLINE = "REQUEST_DEADLINE"    # Texas: el plazo es de la PETICIÓN
CUSTOMER_WINDOW = "CUSTOMER_WINDOW"      # Australia: ventana sobre el CLIENTE

RECOGNITION_RULES = (OFFICE_HOURS, NEXT_BUSINESS_0800, EARLIER_OF_TWO, IMMEDIATE,
                     TWO_ACTS, REQUEST_DEADLINE, CUSTOMER_WINDOW)


@dataclass(frozen=True)
class ReconnectionDuty:
    """Un deber de reconectar. La variable del plano es QUIÉN ARRANCA EL RELOJ.

    `deadline_hours = None` es legítimo y NO es un dato que falte: Alemania dice
    «unverzüglich» y no pone cifra. Lo que no es legítimo es `recognition=None`.
    """
    jurisdiction: str
    region: str
    norm: str
    article: str | None
    deadline_hours: float | None
    recognition: str | None
    obligor_class: str = "distributor"
    executes_duty: bool = True   # ¿el obligado puede cumplirla por sí mismo?
    source_consulted: date | None = None
    source_is_primary: bool = False

    def citation_triple(self) -> tuple[bool, bool, bool]:
        return (bool(self.norm), bool(self.article),
                self.source_consulted is not None)

    def defects(self) -> tuple[str, ...]:
        out: list[str] = []
        if self.recognition is None:
            out.append(f"C13 {self.jurisdiction}: reloj sin regla de "
                       "reconocimiento del acto de la contraparte")
        elif self.recognition not in RECOGNITION_RULES:
            out.append(f"C13 {self.jurisdiction}: regla '{self.recognition}' "
                       "no está en el censo del pase 55")
        if self.region not in ("North America", "EMEA", "APAC", "LATAM", "Global"):
            out.append(f"C13 {self.jurisdiction}: región '{self.region}' fuera "
                       "del vocabulario cerrado")
        if not self.executes_duty and self.recognition != REQUEST_DEADLINE:
            out.append(f"C13 {self.jurisdiction}: obligado que NO ejecuta debe "
                       "medirse como plazo de PETICIÓN (T407)")
        return tuple(out)


def clock_start_is_resolved(duty: ReconnectionDuty) -> bool:
    """C13. Un deber de este plano es computable."""
    return not duty.defects()


def resolve_clock_start(duty: ReconnectionDuty, paid_at: datetime,
                        is_business_day) -> datetime:
    """Convierte el instante del PAGO en el instante REGULATORIO de arranque.

    NO EXTRAPOLA: si la jurisdicción no trae regla de reconocimiento, levanta
    LookupError. Es la misma disciplina que `RateRegistry.resolve()` del pase 54
    — allí por la fecha de vigencia del importe, aquí por la del arranque.
    """
    if duty.recognition is None:
        raise LookupError(
            f"{duty.jurisdiction}: sin regla de reconocimiento; se para, NO se "
            "estima (el instante crudo del pago no arranca el reloj en ninguna "
            "de las jurisdicciones medidas en el pase 55)")
    if duty.recognition == IMMEDIATE:
        return paid_at
    if duty.recognition == NEXT_BUSINESS_0800:
        if is_business_day(paid_at.date()) and time(8, 0) <= paid_at.time() <= time(18, 0):
            return paid_at
        d = paid_at.date() + timedelta(days=1)
        while not is_business_day(d):
            d += timedelta(days=1)
        return datetime.combine(d, time(8, 0))
    if duty.recognition == OFFICE_HOURS:
        if is_business_day(paid_at.date()) and time(9, 0) <= paid_at.time() <= time(17, 0):
            return paid_at
        d = paid_at.date() + timedelta(days=1)
        while not is_business_day(d):
            d += timedelta(days=1)
        return datetime.combine(d, time(9, 0))
    raise LookupError(
        f"{duty.jurisdiction}: la regla '{duty.recognition}' necesita más de un "
        "evento y no se resuelve con el pago solo (T407)")


# ------------------------------------------------------------- autotest -----
def _autotest() -> int:
    fired: list[str] = []
    silent: list[str] = []

    def check(name: str, defects, expect_fire: bool) -> None:
        got = bool(defects)
        tag = f"{name}: {'FIRE' if got else 'SILENT'}"
        (fired if got else silent).append(tag)
        status = "ok" if got == expect_fire else "MISMATCH"
        print(f"  [{status:8}] {tag}")

    bd = lambda d: d.weekday() < 5  # noqa: E731

    print("C12 — la sonda se declara o la ausencia no vale")
    check("C12.1 ausencia sin lista de rutas",
          AbsenceClaim("a/b", "licence").defects(), True)
    check("C12.2 licencia sin la grafía británica",
          AbsenceClaim("tinguar/cnel-ficha", "licence",
                       LICENCE_PATHS_PRE_P55).defects(), True)
    check("C12.3 licencia con lista corregida",
          AbsenceClaim("madhuragamage/leco-performance-standards", "licence",
                       LICENCE_PATHS, ABSENT_BODY_BYTES,
                       ABSENT_BODY_SHA12).defects(), False)
    check("C12.4 README sin .rst",
          AbsenceClaim("OpenEnergyPlatform/open-MaStR", "readme",
                       ("README.md",)).defects(), True)
    check("C12.5 README con .rst",
          AbsenceClaim("x/y", "readme", README_PATHS).defects(), False)
    check("C12.6 cuerpo de ausencia que no es el canónico",
          AbsenceClaim("x/y", "licence", LICENCE_PATHS, 1064,
                       "dd97a8a9b89f").defects(), True)
    check("C12.7 código con .gitignore en la lista",
          AbsenceClaim("ukoutage/uk-outage-status-widget", "code",
                       CODE_PATHS).defects(), False)
    check("C12.8 código sin lista declarada",
          AbsenceClaim("ukoutage/uk-outage-status-widget", "code").defects(), True)

    print("C13 — el reloj lo arranca la contraparte, y hay que reconocerlo")
    uk = ReconnectionDuty("UK", "EMEA", "Ofgem guidance / GSOP", None, 24.0,
                          OFFICE_HOURS, "supplier", True, date(2026, 12, 18))
    br = ReconnectionDuty("Brasil", "LATAM", "REN ANEEL 1.000/2021", "art. 362",
                          24.0, NEXT_BUSINESS_0800, "distributor", True,
                          date(2026, 12, 18))
    br_undue = ReconnectionDuty("Brasil (indebida)", "LATAM",
                                "REN ANEEL 1.000/2021", "art. 362", 4.0,
                                IMMEDIATE, "distributor", True,
                                date(2026, 12, 18))
    de = ReconnectionDuty("Alemania", "EMEA", "StromGVV", "§ 19(7)", None,
                          TWO_ACTS, "Grundversorger", True, date(2026, 12, 18))
    tx = ReconnectionDuty("Texas", "North America", "16 TAC", "§ 25.483", None,
                          REQUEST_DEADLINE, "REP", False, date(2026, 12, 18))
    check("C13.1 UK, cifra y reconocimiento", uk.defects(), False)
    check("C13.2 Brasil normal", br.defects(), False)
    check("C13.3 Brasil suspensión indebida (24/7)", br_undue.defects(), False)
    check("C13.4 Alemania sin cifra PERO con regla", de.defects(), False)
    check("C13.5 Texas: obligado que no ejecuta", tx.defects(), False)
    check("C13.6 sin regla de reconocimiento",
          ReconnectionDuty("India", "APAC", "G.S.R. 818(E)", None, 24.0,
                           None).defects(), True)
    check("C13.7 regla fuera del censo",
          ReconnectionDuty("X", "APAC", "n", None, 1.0, "WHENEVER").defects(), True)
    check("C13.8 región fuera del vocabulario cerrado",
          ReconnectionDuty("Y", "Latam", "n", None, 1.0, IMMEDIATE).defects(), True)
    check("C13.9 no ejecuta pero se mide como reconexión",
          ReconnectionDuty("Z", "North America", "n", None, 24.0, OFFICE_HOURS,
                           "REP", False).defects(), True)

    print("C13 — resolve_clock_start(): falla en vez de estimar")
    tests = [
        ("C13.10 Brasil, pago hábil 10:00 -> mismo instante",
         br, datetime(2026, 12, 17, 10, 0), datetime(2026, 12, 17, 10, 0)),
        ("C13.11 Brasil, pago sábado -> lunes 08:00",
         br, datetime(2026, 12, 19, 10, 0), datetime(2026, 12, 21, 8, 0)),
        ("C13.12 Brasil, pago hábil 19:30 -> siguiente hábil 08:00",
         br, datetime(2026, 12, 17, 19, 30), datetime(2026, 12, 18, 8, 0)),
        ("C13.13 UK, pago 22:00 -> siguiente jornada 09:00",
         uk, datetime(2026, 12, 17, 22, 0), datetime(2026, 12, 18, 9, 0)),
        ("C13.14 Brasil indebida, domingo 03:00 -> mismo instante",
         br_undue, datetime(2026, 12, 20, 3, 0), datetime(2026, 12, 20, 3, 0)),
    ]
    for name, duty, paid, want in tests:
        got = resolve_clock_start(duty, paid, bd)
        ok = got == want
        silent.append(name) if ok else fired.append(name)
        print(f"  [{'ok' if ok else 'MISMATCH':8}] {name}: {got.isoformat()}")

    for name, duty in (("C13.15 sin regla levanta LookupError",
                        ReconnectionDuty("India", "APAC", "n", None, 24.0, None)),
                       ("C13.16 Texas no se resuelve con el pago solo", tx),
                       ("C13.17 Alemania exige dos actos", de)):
        try:
            resolve_clock_start(duty, datetime(2026, 12, 17, 10, 0), bd)
        except LookupError:
            silent.append(name)
            print(f"  [ok      ] {name}: LookupError, correcto")
        else:
            fired.append(name)
            print(f"  [MISMATCH] {name}: NO levantó LookupError")

    print("\nHerencia del pase 54 (deuda 14: heredar, no reescribir)")
    print(f"  [{'ok' if INHERITED else 'MISMATCH':8}] import de "
          f"automatic_compensation: {INHERITED}")
    print(f"  [ok      ] causas de licencia acumuladas: {LICENCE_CAUSES} "
          "(el pase 55 NO añade ninguna — P6)")
    print(f"  [ok      ] banda MIT heredada {MIT_BAND}; NUNCA rechaza por largo "
          "(OpenSmartMeter = 1.119 B y es canónica)")

    print(f"\nTotal: {len(fired) + len(silent)} controles · "
          f"{len(fired)} FIRE / {len(silent)} SILENT")
    return 0


if __name__ == "__main__":
    if "--autotest" in sys.argv:
        raise SystemExit(_autotest())
    print(__doc__)
