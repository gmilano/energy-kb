"""p54-automatic-compensation — la puerta nº 27, ejecutable.

Hereda el `p53-publication-duty` SIN REESCRIBIRLO (deuda 14). Entran tal cual los
veredictos PERMISSIVE / COPYLEFT / NOT_LICENSABLE / NO_DERIVATIVES / NO_GRANT /
PROPRIETARY, las notaciones AS_FULL_TEXT / BY_REFERENCE / IN_ARTEFACT / ABSENT /
BY_DELEGATION / FIELD_ONLY y la causa nº 8 DATABASE_RIGHT.

🔴 `P6` de este pase se selló apostando a que NO hay una novena causa, con el
criterio escrito antes de contar: *una causa nueva exige un MECANISMO nuevo de
concesión*. Las 14 lecturas del pase resolvieron todas a lo ya escrito, así que
este módulo NO añade causas. Añade TRES COSAS, y el criterio de cada una está aquí
antes de que se cuente:

  1. RateRow / RateRegistry — LA PIEZA DEL PLANO. Un importe regulado sin FECHA DE
     VIGENCIA no es un dato, es una promesa. `resolve()` FALLA en vez de estimar,
     porque el redondeo británico de 2026 (CPIH +3,2 % y los tramos de £45 sin
     mover) demuestra que una regla de indexación no reconstruye la tabla.

  2. code_presence() — C10. La sonda que 54 pases no corrieron: ¿el repositorio
     CONTIENE ALGO? Emite HAS_CODE / README_ONLY / UNKNOWN. `UNKNOWN` es
     OBLIGATORIO cuando las sondas no cubren el ecosistema: la ausencia de las
     rutas que yo probé no es la ausencia de código.

  3. census_is_interpretable() — C11. Un censo de virginidad se auto-invalida al
     publicarse. Sólo es interpretable contra el árbol ANTERIOR a su propia
     declaración.

Autotest: `python3 automatic_compensation.py --autotest`.
"""
from __future__ import annotations
from dataclasses import dataclass, field
from datetime import date

# ---------------------------------------------------------------- heredado ---
PERMISSIVE, COPYLEFT, NOT_LICENSABLE = "PERMISSIVE", "COPYLEFT", "NOT_LICENSABLE"
NO_DERIVATIVES, NO_GRANT, PROPRIETARY = "NO_DERIVATIVES", "NO_GRANT", "PROPRIETARY"
AS_FULL_TEXT, BY_REFERENCE = "AS_FULL_TEXT", "BY_REFERENCE"
IN_ARTEFACT, ABSENT, BY_DELEGATION = "IN_ARTEFACT", "ABSENT", "BY_DELEGATION"
DATABASE_RIGHT, FIELD_ONLY = "DATABASE_RIGHT", "FIELD_ONLY"

#: Cuerpo de 14 B que `raw.githubusercontent.com` sirve por una ausencia.
#: Reproducido por NOVENA vez en el pase 54 (9 de 14 lecturas).
ABSENT_BODY_SHA12 = "d5558cd419c8"
ABSENT_BODY_BYTES = 14

#: Banda MIT canónica. NUNCA rechaza un fichero por ser largo (pase 48 automotive).
MIT_BAND = (1024, 1086)

FRAGMENT_WORDS = ("portions", "parts of", "contains")

# ------------------------------------------- 1. la pieza del plano: el PRECIO --
@dataclass(frozen=True)
class RateRow:
    """Un importe regulado. La evidencia mínima es el PAR (cifra, vigencia).

    `status` admite NOT_ESTABLISHED con `tiers` vacío: una tabla que declara su
    propio vacío vale más que una tabla con la cifra de una guía sectorial.
    """
    jurisdiction: str
    obligor_class: str
    norm: str
    article: str | None
    effective_from: date | None
    source_consulted: date | None
    indexation: str | None = None
    indexation_applied: float | None = None
    rounding_note: str | None = None
    status: str = "ESTABLISHED"
    tiers: tuple[tuple[str, float], ...] = ()

    @property
    def is_payable(self) -> bool:
        """Sin fecha de vigencia no se paga: se para y se pregunta."""
        return (self.status == "ESTABLISHED"
                and self.effective_from is not None
                and bool(self.tiers))

    def citation_triple(self) -> tuple[bool, bool, bool]:
        """Nominación nº 1 del pase 53: (norma, artículo, fecha de consulta).

        `GoldRay19/Civic-Help-Setu` lleva las dos primeras en un campo de datos
        y NO la tercera — y la tercera es la peligrosa, porque sus importes son
        constantes y el importe de esta puerta se revaloriza por calendario.
        """
        return (bool(self.norm), bool(self.article), self.source_consulted is not None)

    def missing_legs(self) -> tuple[str, ...]:
        names = ("norm", "article", "source_consulted")
        return tuple(n for n, ok in zip(names, self.citation_triple()) if not ok)


class RateRegistry:
    """Resuelve (jurisdicción, fecha del evento) -> RateRow. NO EXTRAPOLA."""

    def __init__(self, rows: tuple[RateRow, ...] = ()):
        self.rows = list(rows)

    def resolve(self, jurisdiction: str, obligor_class: str, event_date: date) -> RateRow:
        best, best_from = None, None
        for r in self.rows:
            if r.jurisdiction != jurisdiction or r.obligor_class != obligor_class:
                continue
            if r.effective_from is None or r.effective_from > event_date:
                continue
            if best_from is None or r.effective_from > best_from:
                best, best_from = r, r.effective_from
        if best is None:
            raise LookupError(
                f"sin tabla vigente para {jurisdiction}/{obligor_class} el {event_date}: "
                "se para, NO se estima (el redondeo de 2026 probó que la indexación "
                "no reconstruye la tabla)")
        return best


# --------------------------------------------- el deber, y QUIÉN lo dispara ---
@dataclass(frozen=True)
class CompensationDuty:
    """Un deber de compensar. La variable del plano es AUTOMÁTICO vs ROGADO."""
    jurisdiction: str
    region: str
    norm: str
    article: str | None
    automatic: bool              # nace sin que el cliente lo pida
    payer: str                   # quién paga
    payee: str                   # quién cobra: si no es el cliente, es MULTA
    trigger_clock: str           # "event" | "derived"
    amount_clock: str | None     # 🥇 el reloj que nadie predijo
    withholding: str | None = None

    @property
    def is_of_this_plane(self) -> bool:
        """China tiene deber de indemnizar y NO es de este plano: contractual,
        rogado y con prueba de daño. Se clasifica, no se aplaza (G53-7)."""
        return self.automatic and self.payee == "customer"

    @property
    def collapses_onto_gate_26(self) -> bool:
        """Clase nº 4 del sobre: si el dinero no llega al cliente, es multa."""
        return self.payee != "customer"


#: Las cuatro regiones medidas en el pase 54. Las CUATRO automáticas: `P2`
#: refutada por exceso (sellada "como máximo dos").
DUTIES: tuple[CompensationDuty, ...] = (
    CompensationDuty("UK (supplier GSOP)", "EMEA", "Guaranteed Standards of Performance",
                     "GSOP", True, "supplier", "customer", "event", "framework_review_2027"),
    CompensationDuty("UK (DNO)", "EMEA", "Electricity (Standards of Performance) Regs",
                     "supply interruption", True, "DNO", "customer", "event", "annual_1_april_CPIH"),
    CompensationDuty("Michigan", "North America", "MPSC outage credit order",
                     None, True, "utility", "customer", "event", "annual_1_october"),
    CompensationDuty("Victoria (ESC)", "APAC", "Electricity Distribution Code of Practice",
                     "GSL", True, "distributor", "customer", "event", None,
                     withholding="events outside distributor control"),
    CompensationDuty("India", "APAC", "Electricity (Rights of Consumers) Rules 2020",
                     "Rule 11(2)", True, "DISCOM", "customer", "event", None),
    CompensationDuty("Brazil", "LATAM", "REN 1.000/2021 + PRODIST Mod. 8",
                     "DIC/FIC/DMIC/DICRI", True, "distributor", "customer", "derived", None),
    # Clasificada y EXCLUIDA del plano, no omitida (G53-7, noveno pase):
    CompensationDuty("China", "APAC", "Electric Power Law", "art. 59",
                     False, "power enterprise", "customer", "event", None),
)


def automatic_census() -> tuple[int, int]:
    """`P2`: sellada 'como máximo DOS'. Medida: CUATRO regiones."""
    regions = {d.region for d in DUTIES if d.is_of_this_plane}
    return len(regions), len({d.region for d in DUTIES})


def amount_clock_census() -> dict[str, int]:
    out: dict[str, int] = {}
    for d in DUTIES:
        if not d.is_of_this_plane:
            continue
        k = d.amount_clock or "none_published"
        out[k] = out.get(k, 0) + 1
    return out


# -------------------------------- 2. C10: ¿HAY ALGO AHÍ? (la sonda que faltaba) --
HAS_CODE, README_ONLY, UNKNOWN = "HAS_CODE", "README_ONLY", "UNKNOWN"

#: Sondas por ecosistema. Si ninguna cubre el repo, el veredicto es UNKNOWN.
CODE_PROBES = ("package.json", "index.html", "pyproject.toml", "requirements.txt",
               "go.mod", "pom.xml", "Cargo.toml", "Gemfile", "composer.json",
               "CMakeLists.txt", "mix.exs", ".gitignore")
MIN_PROBE_COVERAGE = 4


def code_presence(probe_results: dict[str, int], readme_http: int) -> str:
    """C10. `probe_results` mapea RUTA -> código HTTP ya medido.

    Criterio escrito ANTES de contar:
      - HAS_CODE     si alguna sonda distinta de README/LICENSE devolvió 200
      - README_ONLY  si >=MIN_PROBE_COVERAGE sondas dieron 404 y el README existe
      - UNKNOWN      en cualquier otro caso. 🥇 OBLIGATORIO: la ausencia de las
                     rutas que yo probé no es la ausencia de código.
    """
    probed = {p: c for p, c in probe_results.items()
              if p not in ("README.md", "LICENSE")}
    if any(c == 200 for c in probed.values()):
        return HAS_CODE
    if len(probed) >= MIN_PROBE_COVERAGE and all(c == 404 for c in probed.values()):
        return README_ONLY if readme_http == 200 else UNKNOWN
    return UNKNOWN


@dataclass
class SupplyRow:
    """Una fila de oferta. 🥇 UNA CUENTA DE FILAS NO ES UNA CUENTA DE OFERTA."""
    full_name: str
    default_branch: str
    api_field: str
    code_licence: str
    data_terms: str | None          # nominación nº 2 del pase 53: DOS veredictos
    presence: str
    side: str                       # "obligor" | "reader" | "backlink"

    @property
    def is_embarkable(self) -> bool:
        """Lo que Globant puede meter en un entregable."""
        return (self.code_licence in (PERMISSIVE, COPYLEFT)
                and self.presence == HAS_CODE)

    @property
    def is_ungranted_not_absent(self) -> bool:
        """🥇 La distinción fina del pase 54: lo AUSENTE se construye, lo NO
        CONCEDIDO se negocia. Sólo el segundo tiene un titular."""
        return self.code_licence == NO_GRANT and self.presence == HAS_CODE


#: Las 6 filas medidas. 2 embarcables, 1 no concedida con código, 2 backlinks.
SUPPLY: tuple[SupplyRow, ...] = (
    SupplyRow("madhuragamage/leco-performance-standards", "main", "NONE",
              NO_GRANT, None, HAS_CODE, "obligor"),
    SupplyRow("GoldRay19/Civic-Help-Setu", "main", "MIT",
              PERMISSIVE, None, HAS_CODE, "reader"),
    SupplyRow("grupo-8-residencia/Fatura-Aberta", "main", "MIT",
              PERMISSIVE, None, HAS_CODE, "reader"),
    SupplyRow("eniodefarias/rpa_download_fatura_aberta_cpfl_rge", "main", "MIT",
              PERMISSIVE, None, HAS_CODE, "reader"),
    SupplyRow("outageaustralia/au-nz-utility-outage-observatory", "main", "NONE",
              NO_GRANT, None, README_ONLY, "backlink"),
    SupplyRow("ukoutage/uk-outage-status-widget", "main", "NONE",
              NO_GRANT, None, README_ONLY, "backlink"),
)


def supply_census() -> dict[str, int]:
    return {
        "filas": len(SUPPLY),
        "embarcables": sum(1 for r in SUPPLY if r.is_embarkable),
        "backlinks": sum(1 for r in SUPPLY if r.presence == README_ONLY),
        "no_concedidas_con_codigo": sum(1 for r in SUPPLY if r.is_ungranted_not_absent),
        "lado_obligado": sum(1 for r in SUPPLY if r.side == "obligor"),
    }


# ------------------------- 3. C11: un censo se auto-invalida al publicarse -----
def census_is_interpretable(token_count: int, self_reference_count: int) -> bool:
    """C11. Si todas las ocurrencias son la declaración del propio censo, el
    censo no mide el corpus: mide su propio eco.

    Medido en el pase 54: `Guaranteed Standards` 4, `Standards of Performance` 3,
    `DMIC` 5 — y las DOCE ocurrencias son la nominación del pase 53 declarando
    que valían 0.
    """
    return token_count > self_reference_count


def substantive_count(token_count: int, self_reference_count: int) -> int:
    return max(0, token_count - self_reference_count)


# ------------------------------------------------------- censo de tokens -----
def word_boundary_census(text: str, token: str) -> int:
    """Heredado del pase 53. Sin frontera de palabra un acrónimo de <=4 letras
    se sobreestima por dos órdenes de magnitud."""
    import re
    return len(re.findall(rf"(?<![A-Za-z0-9]){re.escape(token)}(?![A-Za-z0-9])", text))


# ----------------------------------------------------------------- autotest --
def _autotest() -> int:
    fired, silent = [], []

    def check(name: str, condition: bool, expect_fire: bool):
        (fired if condition else silent).append(name)
        ok = condition == expect_fire
        print(f"  [{'FIRE ' if condition else 'SILENT'}] {'ok ' if ok else 'FALLO'} {name}")
        return ok

    allok = True
    print("C10 — sonda de existencia de código")
    allok &= check("backlink real (6x404 + README 200) => README_ONLY",
                   code_presence({p: 404 for p in CODE_PROBES[:6]}, 200) == README_ONLY, True)
    allok &= check("repo con package.json 200 => HAS_CODE",
                   code_presence({"package.json": 200, "index.html": 404}, 200) == HAS_CODE, True)
    allok &= check("cobertura insuficiente (2 sondas) => UNKNOWN, no README_ONLY",
                   code_presence({"package.json": 404, "index.html": 404}, 200) == UNKNOWN, True)
    allok &= check("404 en todo Y SIN README => UNKNOWN (no se afirma vacío)",
                   code_presence({p: 404 for p in CODE_PROBES[:6]}, 404) == UNKNOWN, True)
    allok &= check("control negativo: HAS_CODE NO es README_ONLY",
                   code_presence({"go.mod": 200}, 200) == README_ONLY, False)

    print("RateRow / RateRegistry — el precio con fecha")
    uk_unknown = RateRow("UK", "DNO", "Electricity (Standards of Performance) Regs",
                         "supply interruption", date(2026, 4, 1), date(2026, 12, 18),
                         "CPIH", 3.2, "tramos de £45 sin cambio", "NOT_ESTABLISHED", ())
    allok &= check("tabla NOT_ESTABLISHED con tiers vacío NO es pagable",
                   not uk_unknown.is_payable, True)
    mi = RateRow("Michigan", "utility", "MPSC outage credit order", None,
                 date(2026, 10, 1), date(2026, 12, 18), tiers=(("per_day", 44.0),))
    allok &= check("tabla con vigencia y tramos SÍ es pagable", mi.is_payable, True)
    allok &= check("a Michigan le falta el artículo del triple",
                   mi.missing_legs() == ("article",), True)
    india = RateRow("India", "DISCOM", "Electricity (Rights of Consumers) Rules 2020",
                    "Rule 11(2)", None, None, tiers=(("per_hour", 10.0),))
    allok &= check("Civic-Help-Setu: norma y artículo sí, fecha de consulta NO",
                   india.missing_legs() == ("source_consulted",), True)
    reg = RateRegistry((mi,))
    try:
        reg.resolve("Michigan", "utility", date(2026, 5, 1))
        allok &= check("resolve() ANTES de la vigencia debe FALLAR", False, True)
    except LookupError:
        allok &= check("resolve() ANTES de la vigencia FALLA en vez de estimar", True, True)
    allok &= check("resolve() DESPUÉS de la vigencia devuelve la fila",
                   reg.resolve("Michigan", "utility", date(2026, 11, 1)) is mi, True)

    print("El deber: automático vs rogado, y el colapso sobre la puerta 26")
    n_auto, n_tot = automatic_census()
    allok &= check(f"P2 refutada por exceso: {n_auto} regiones automáticas, selladas <=2",
                   n_auto == 4, True)
    china = [d for d in DUTIES if d.jurisdiction == "China"][0]
    allok &= check("China: deber real, NO de este plano", not china.is_of_this_plane, True)
    fake = CompensationDuty("X", "EMEA", "n", None, True, "utility", "fund", "event", None)
    allok &= check("si el dinero no llega al cliente, colapsa sobre la puerta 26",
                   fake.collapses_onto_gate_26, True)

    print("SupplyRow — una cuenta de filas no es una cuenta de oferta")
    c = supply_census()
    allok &= check(f"embarcables = {c['embarcables']} de {c['filas']}", c["embarcables"] == 3, True)
    allok &= check(f"backlinks = {c['backlinks']}", c["backlinks"] == 2, True)
    allok &= check("LECO: no concedida PERO con código (se negocia, no se construye)",
                   c["no_concedidas_con_codigo"] == 1, True)
    allok &= check("P3 refutada baja por uno: lado obligado = 1, sellado 0",
                   c["lado_obligado"] == 1, True)

    print("C11 — reflexividad del censo")
    allok &= check("12 ocurrencias y 12 autorreferencias => censo NO interpretable",
                   not census_is_interpretable(12, 12), True)
    allok &= check("virginidad sustantiva = 0", substantive_count(12, 12) == 0, True)
    allok &= check("censo con una ocurrencia ajena SÍ es interpretable",
                   census_is_interpretable(5, 4), True)

    print(f"\n  FIRE={len(fired)}  SILENT={len(silent)}  total={len(fired)+len(silent)}")
    print("  RESULTADO:", "todos los controles correctos" if allok else "HAY FALLOS")
    return 0 if allok else 1


if __name__ == "__main__":
    import sys
    if "--autotest" in sys.argv:
        raise SystemExit(_autotest())
    print(__doc__)
