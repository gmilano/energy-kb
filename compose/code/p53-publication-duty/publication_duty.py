"""p53-publication-duty — la puerta nº 26, ejecutable.

Hereda el `p52-complaint-clock` SIN REESCRIBIRLO (deuda 14). Entran tal cual los
veredictos PERMISSIVE / COPYLEFT / NOT_LICENSABLE / NO_DERIVATIVES / NO_GRANT /
PROPRIETARY y las notaciones AS_FULL_TEXT / BY_REFERENCE / IN_ARTEFACT / ABSENT /
BY_DELEGATION.

Este módulo añade CUATRO cosas, y el criterio de cada una está escrito aquí
ANTES de que se cuente (nominación nº 2 del `pase 52`):

  1. DATABASE_RIGHT  — CAUSA Nº 8. Criterio declarado: una causa nueva exige un
     MECANISMO nuevo de concesión. Las 7 anteriores describen CÓMO se expresa una
     concesión sobre el copyright de un programa. Ésta cambia EL OBJETO de la
     concesión: el derecho sui generis de base de datos (ODbL, CC0 sobre datos).
     CC0 es la MISMA causa, otra instancia: no es la nº 9.

  2. FIELD_ONLY      — NOTACIÓN, no causa. El campo de la API afirma un SPDX
     concreto y no hay bytes detrás en ninguna ruta canónica. Inverso de los
     pases 50-52, donde los bytes contradecían al campo.

  3. unidad de licenciamiento = FICHERO, y en el límite FRAGMENTO (`T398`).
     `Grant.is_scalar_describable()` responde: ¿puede un escalar describir esto?

  4. CountingRule    — la pieza del plano. Un valor publicado sin su criterio de
     recuento NO es comparable, y el gate lo trata como defecto, no como aviso.
"""
from __future__ import annotations
from dataclasses import dataclass, field

# ---------------------------------------------------------------- heredado ---
PERMISSIVE, COPYLEFT, NOT_LICENSABLE = "PERMISSIVE", "COPYLEFT", "NOT_LICENSABLE"
NO_DERIVATIVES, NO_GRANT, PROPRIETARY = "NO_DERIVATIVES", "NO_GRANT", "PROPRIETARY"
AS_FULL_TEXT, BY_REFERENCE = "AS_FULL_TEXT", "BY_REFERENCE"
IN_ARTEFACT, ABSENT, BY_DELEGATION = "IN_ARTEFACT", "ABSENT", "BY_DELEGATION"

# ------------------------------------------------------------ causa nº 8 -----
DATABASE_RIGHT = "DATABASE_RIGHT"   # el objeto de la concesión es el DATO
FIELD_ONLY = "FIELD_ONLY"           # notación: la API afirma, el corpus calla

#: El cuerpo de 14 B que `raw.githubusercontent.com` sirve por una ausencia.
#: Medido 7 veces en 7 repos distintos en el pase 53, mismo digesto siempre.
ABSENT_BODY_SHA12 = "d5558cd419c8"
ABSENT_BODY_BYTES = 14

#: Banda MIT canónica de esta casa. CORREGIDA por el pase 48 de `automotive` y
#: reconfirmada aquí: detecta un puntero de <1 kB; NUNCA rechaza por ser largo.
MIT_BAND = (1024, 1086)

#: Palabras que hacen imposible un veredicto escalar (`T398`).
FRAGMENT_WORDS = ("portions", "parts of", "contains")


@dataclass(frozen=True)
class Read:
    """Una lectura. La evidencia mínima es el PAR (código, digesto): deuda 8."""
    path: str
    http: int
    nbytes: int
    sha12: str

    @property
    def is_absence(self) -> bool:
        # Un 200 desde una página blanda sigue siendo una ausencia si el cuerpo
        # es el cuerpo de ausencia. El digesto manda sobre el código.
        return self.sha12 == ABSENT_BODY_SHA12 or self.http == 404

    def __post_init__(self):
        if self.sha12 == ABSENT_BODY_SHA12 and self.nbytes != ABSENT_BODY_BYTES:
            raise ValueError(f"{self.path}: digesto de ausencia con {self.nbytes} B")


@dataclass
class Grant:
    """Una concesión, atada a una RUTA y con su objeto declarado."""
    path: str
    verdict: str
    notation: str
    read: Read | None = None
    subject: str = "code"               # "code" | "data"
    carve_out_paths: tuple[str, ...] = ()
    body_lower: str = ""

    @property
    def cause(self) -> str | None:
        if self.subject == "data":
            return DATABASE_RIGHT
        return None

    def is_scalar_describable(self) -> bool:
        """¿Puede un escalar (el campo de la API) describir esta concesión?"""
        if self.carve_out_paths:
            return False
        if any(w in self.body_lower for w in FRAGMENT_WORDS):
            return False
        return True

    def names_fragment(self) -> bool:
        """El escalón final de la regresión: no el fichero, una PARTE de él."""
        return any(w in self.body_lower for w in ("portions", "parts of"))


@dataclass
class Repo:
    full_name: str
    default_branch: str
    api_field: str
    grants: list[Grant] = field(default_factory=list)

    def verdict_for_path(self, path: str) -> str:
        """Heredado del pase 52: el veredicto es propiedad del PAR (ruta, uso).
        Extendido aquí al FICHERO: un carve-out que nombra un fichero gana."""
        for g in self.grants:
            if path in g.carve_out_paths:
                return PERMISSIVE          # p.ej. ckan/lib/pagination.py => BSD-3
        best, best_len = NO_GRANT, -1
        for g in self.grants:
            prefix = g.path.rsplit("/", 1)[0] if "/" in g.path else ""
            if path.startswith(prefix) and len(prefix) > best_len:
                best, best_len = g.verdict, len(prefix)
        return best

    def is_uniform(self) -> bool:
        return all(g.is_scalar_describable() for g in self.grants) and len(self.grants) <= 1

    def field_only(self) -> bool:
        """La API afirma un SPDX y no hay un solo byte que lo sostenga."""
        if self.api_field in ("NONE", "NOASSERTION", ""):
            return False
        return all(g.read is None or g.read.is_absence for g in self.grants) or not self.grants

    def licence_units(self) -> str:
        """Nivel de granularidad REALMENTE necesario para describir este repo."""
        if any(g.names_fragment() for g in self.grants):
            return "FRAGMENT"
        if any(g.carve_out_paths for g in self.grants):
            return "FILE"
        if len({g.path.rsplit("/", 1)[0] for g in self.grants}) > 1:
            return "DIRECTORY"
        return "REPO"


# --------------------------------------------------- la pieza del plano ------
@dataclass(frozen=True)
class CountingRule:
    """El criterio con que se contó un valor publicado.

    La puerta nº 26 mide que ninguna de las cuatro regiones obliga a publicar
    esto junto al número, y que su ausencia vale 14,32x de rango defendible en
    un solo año nacional (`ASM-21/blinkrate`, Apache-2.0).
    """
    unit: str | None
    clock: str | None
    exclusions: tuple[str, ...]
    coverage_threshold: str | None
    version: str | None

    def is_complete(self) -> bool:
        return all((self.unit, self.clock, self.version))

    def missing(self) -> tuple[str, ...]:
        return tuple(n for n, v in (("unit", self.unit), ("clock", self.clock),
                                    ("version", self.version)) if not v)


@dataclass(frozen=True)
class PublishedSeries:
    jurisdiction: str
    region: str
    publisher: str          # quién PUBLICA
    filer: str              # quién REMITE
    period: str
    rule: CountingRule | None

    @property
    def addressee(self) -> str:
        """La segunda pregunta de la nominación nº 3: ¿ante quién responde?"""
        return "PUBLIC" if self.publisher == self.filer else "REGULATOR"

    @property
    def is_comparable(self) -> bool:
        """Publicado no es comparable. Ésta es la tesis entera del pase 53."""
        return self.rule is not None and self.rule.is_complete()

    @property
    def deliverable(self) -> str:
        if not self.is_comparable:
            return "COUNTING_RULE"          # lo que falta y nadie vende
        return "DASHBOARD"                  # lo que ya tiene cualquiera


#: Las siete series medidas en el pase 53. Ninguna trae criterio publicado.
SERIES: tuple[PublishedSeries, ...] = (
    PublishedSeries("Ohio", "North America", "commission", "utility", "annual", None),
    PublishedSeries("Ontario (OEB)", "North America", "commission", "utility", "annual", None),
    PublishedSeries("UK (Ofgem)", "EMEA", "regulator", "supplier", "quarterly", None),
    PublishedSeries("Germany (§111a)", "EMEA", "none", "none", "none", None),
    PublishedSeries("Australia (AER)", "APAC", "regulator", "retailer", "quarterly", None),
    PublishedSeries("India (state SERC)", "APAC", "commission", "CGRF/discom", "quarterly", None),
    PublishedSeries("Brazil (ANEEL)", "LATAM", "regulator", "distributor", "monthly", None),
)


def addressee_census() -> dict[str, int]:
    out: dict[str, int] = {}
    for s in SERIES:
        if s.publisher == "none":
            continue
        out[s.addressee] = out.get(s.addressee, 0) + 1
    return out


def comparable_census() -> tuple[int, int]:
    live = [s for s in SERIES if s.publisher != "none"]
    return sum(1 for s in live if s.is_comparable), len(live)


# ------------------------------------------------------- censo de tokens -----
def word_boundary_census(text: str, token: str) -> int:
    """Causa del fallo del instrumento del pase 53: sin frontera de palabra un
    acrónimo de <=4 letras se sobreestima por dos órdenes de magnitud."""
    import re
    return len(re.findall(rf"(?<![A-Za-z0-9]){re.escape(token)}(?![A-Za-z0-9])", text))
