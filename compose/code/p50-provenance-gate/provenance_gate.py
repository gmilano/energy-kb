"""p50-provenance-gate — la puerta nº 23, ejecutable.

Dos modelos que este pase necesitó y no tenía:

1. `MirrorGate`  — decide si un ESPEJO de texto normativo es CITABLE.
   El hallazgo que lo motiva: 4 de 4 espejos del MaStRV convergen BYTE A BYTE
   en el § 9 (1.744 B, sha256_12 9ded8835b96f) estando en DOS VERSIONES
   DISTINTAS de la norma (16.7.2021 y 8.10.2026), porque ninguna reforma tocó
   ese parágrafo. ==> LA CONVERGENCIA MIDE ACUERDO, NO VIGENCIA.

2. `RetentionRegime` — modela la supresión registral como CAMBIO DE CUSTODIO
   y no como destrucción (§ 9(5) MaStRV: antes de borrar, hay que OFRECER
   copia íntegra al Bundesarchiv).

Sin red. Sin dependencias. `python3 -I provenance_gate_test.py`
"""
from __future__ import annotations
import hashlib
import re
from dataclasses import dataclass, field
from typing import Optional

# --------------------------------------------------------------------------
# 1. El gate de espejos
# --------------------------------------------------------------------------

#: Los tres veredictos. `STALE` y `UNDATED` NO son lo mismo y ésa es la tesis:
#: un espejo caducado que LO DICE se puede descartar; uno sin fecha no.
CITABLE, STALE, UNDATED, NO_PROVENANCE = "CITABLE", "STALE", "UNDATED", "NO_PROVENANCE"


@dataclass(frozen=True)
class Mirror:
    """Un espejo de texto normativo."""
    repo: str
    text: str
    quelle: Optional[str] = None     # URL de la fuente oficial
    doknr: Optional[str] = None      # identificador juris (p. ej. BJNR084210017)
    stand: Optional[str] = None      # sello de versión ("Art. 1 V v. 8.10.2026")

    @property
    def has_provenance(self) -> bool:
        """Provenance = puede señalar al original. Basta UNO de los dos."""
        return bool(self.quelle or self.doknr)


def normalise(text: str) -> str:
    """Normalizador PUBLICADO (no el número): es el contrato de comparación.

    Quita comentarios HTML (los espejos meten ahí el `norm id`), desescapa los
    ordinales (`27\\. April` vs `27. April`), quita el énfasis markdown y
    colapsa el plegado de línea, que difiere espejo a espejo.
    """
    t = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    t = t.replace("\\", "")
    t = re.sub(r"\*\*|\*", "", t)
    t = re.sub(r"^#+\s*", "", t, flags=re.M)
    return re.sub(r"\s+", " ", t).strip()


def digest(text: str) -> str:
    return hashlib.sha256(normalise(text).encode("utf-8")).hexdigest()[:12]


def verdict(m: Mirror, current_stand: str) -> str:
    """Veredicto de UN espejo. Deliberadamente NO mira a los demás."""
    if not m.has_provenance:
        return NO_PROVENANCE
    if m.stand is None:
        return UNDATED
    return CITABLE if m.stand == current_stand else STALE


@dataclass
class MirrorGate:
    """Agrega espejos del MISMO precepto y separa acuerdo de vigencia."""
    current_stand: str
    mirrors: list[Mirror] = field(default_factory=list)

    def add(self, m: Mirror) -> "MirrorGate":
        self.mirrors.append(m)
        return self

    # -- acuerdo -----------------------------------------------------------
    def digests(self) -> dict[str, str]:
        return {m.repo: digest(m.text) for m in self.mirrors}

    def converges(self) -> bool:
        """True si TODOS los espejos dicen lo mismo tras normalizar."""
        return len(set(self.digests().values())) == 1 if self.mirrors else False

    # -- vigencia ----------------------------------------------------------
    def verdicts(self) -> dict[str, str]:
        return {m.repo: verdict(m, self.current_stand) for m in self.mirrors}

    def citable(self) -> list[str]:
        return [r for r, v in self.verdicts().items() if v == CITABLE]

    def undetectably_stale(self) -> list[str]:
        """La clase PELIGROSA: sin sello, luego no se puede saber si caducó."""
        return [r for r, v in self.verdicts().items() if v == UNDATED]

    # -- la tesis ----------------------------------------------------------
    def convergence_implies_currency(self) -> bool:
        """SIEMPRE False cuando converge con algún espejo no vigente.

        Es el invariante central del pase: no se puede inferir vigencia de
        acuerdo. Se devuelve como función y no como constante para que el
        arnés pueda intentar refutarlo con datos reales.
        """
        return self.converges() and all(
            v == CITABLE for v in self.verdicts().values()
        )


# --------------------------------------------------------------------------
# 2. El régimen de retención como CAMBIO DE CUSTODIO
# --------------------------------------------------------------------------

@dataclass(frozen=True)
class Clock:
    """Un plazo. `months=None` = limbo ligado a FINALIDAD, sin reloj."""
    name: str
    months: Optional[int]
    trigger: str

    @property
    def is_bounded(self) -> bool:
        return self.months is not None


@dataclass
class RetentionRegime:
    """§ 9 / § 17 MaStRV. La supresión NO destruye: cambia de custodio."""
    clocks: list[Clock] = field(default_factory=list)
    archive_offer_required: bool = False
    archive_recipient: Optional[str] = None
    erasure_article_cited: bool = False      # RGPD art. 17
    archiving_derogation_cited: bool = False  # RGPD art. 89

    def add(self, c: Clock) -> "RetentionRegime":
        self.clocks.append(c)
        return self

    def bounded(self) -> list[Clock]:
        return [c for c in self.clocks if c.is_bounded]

    def unbounded(self) -> list[Clock]:
        return [c for c in self.clocks if not c.is_bounded]

    def destroys_data(self) -> bool:
        """El punto entero: con oferta al archivo, el dato NO se destruye."""
        return not self.archive_offer_required

    def objection_extends_retention(self) -> bool:
        """La inversión de § 9(2): oponerse al borrado ALARGA la inscripción."""
        base = {c.name: c.months for c in self.clocks}
        d, o = base.get("baja_por_oficio"), base.get("baja_tras_oposicion")
        return d is not None and o is not None and o > d

    def slo_months(self) -> Optional[int]:
        """Plazo máximo ACOTADO. None si algún limbo no tiene reloj."""
        if self.unbounded():
            return None
        return max((c.months for c in self.bounded()), default=None)


def mastrv_regime() -> RetentionRegime:
    """El régimen MEDIDO en este pase, con § y todo. Fixture de referencia."""
    r = RetentionRegime(
        archive_offer_required=True,
        archive_recipient="Bundesarchiv (§ 5 Abs. 3 S. 5 BArchG)",
        erasure_article_cited=False,     # 'Artikel 17' = 0 en los 5 espejos
        archiving_derogation_cited=True,  # 'Artikels 89' = 1 en los 5
    )
    r.add(Clock("baja_por_oficio", 3, "§ 9(2) f. 1 — registro de la Stilllegung"))
    r.add(Clock("baja_tras_oposicion", 24, "§ 9(2) f. 3 — Widerspruch del Marktakteur"))
    r.add(Clock("protokolldaten", 6, "§ 17(4) f. ult. — registros de acceso"))
    r.add(Clock("necesidad_de_vigilancia", None,
                "§ 9(3) — mientras sea necesario para el Vollzug/estadística"))
    return r
