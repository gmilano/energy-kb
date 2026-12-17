"""p51-metrology-gate — la puerta nº 24, ejecutable.

El `pase 50` cerró diciendo que la sonda de licencias de esta KB **necesita un
TERCER estado, no dos**: `amtliches Werk` (§ 5 UrhG) no es «sin licencia», es
**no licenciable**. Este pase mide la puerta nº 24 y encuentra que hacen falta
**dos estados más**, y que uno de ellos no es un estado del REPO sino del
DELIVERABLE:

1. `GRANT_BY_REFERENCE` — el fichero `LICENSE` no CONTIENE la licencia: la CITA.
   `SAFE-eV/transparenzsoftware` (el verificador que el Eichrecht alemán
   reconoce) trae 673 B que son la CABECERA de Apache-2.0 más su URL. El campo
   de la API dice `NOASSERTION`. La concesión es real y es Apache-2.0.
   🔴 **Ninguna normalización de espacios recupera el texto, porque los bytes no
   son un texto truncado: son una CITA.** Eso rompe el instrumento central de
   esta casa —comparar bytes contra el canónico— de una forma nueva: el
   `pase 45` de `automotive` tenía el texto canónico CON un título delante
   (recuperable normalizando); aquí **no hay texto canónico que recuperar.**

2. `NO_DERIVATIVES` — hay concesión, es válida, y **prohíbe exactamente lo que
   un estudio necesita**. La especificación OCMF —el formato de toda lectura
   firmada legalmente válida en Alemania— está bajo **CC BY-ND 4.0**, y la
   licencia **vive DENTRO del documento que el repo existe para publicar**
   (encabezado `### License` de `OCMF-en.md`), sin fichero `LICENSE` y sin
   mención en el `README`. La sonda la ve como ausencia.

La tesis del módulo: **un veredicto de licencia no es una propiedad del repo,
es una propiedad del PAR (repo, uso que se le quiere dar).** `NO_DERIVATIVES`
es verde para «implementar el formato» y rojo para «publicar una variante de la
especificación». Dos preguntas distintas sobre el mismo byte.

Sin red. Sin dependencias.  `python3 -I licence_gate_test.py`
"""
from __future__ import annotations

import hashlib
import re
from dataclasses import dataclass

# --------------------------------------------------------------------------
# Veredictos. Los dos primeros ya los tenía la sonda; NOT_LICENSABLE lo añadió
# el pase 50; los dos últimos los añade este pase.
# --------------------------------------------------------------------------
PERMISSIVE      = "PERMISSIVE"       # MIT / Apache-2.0 / BSD
COPYLEFT        = "COPYLEFT"         # GPL / AGPL / MPL
NOT_LICENSABLE  = "NOT_LICENSABLE"   # pase 50: amtliches Werk, § 5 UrhG
NO_DERIVATIVES  = "NO_DERIVATIVES"   # pase 51: hay concesión y prohíbe adaptar
NO_GRANT        = "NO_GRANT"         # no hay concesión en ningún canal

#: Cómo se encontró la concesión. Ortogonal al veredicto, y es la mitad que la
#: sonda de esta KB nunca registró.
AS_FULL_TEXT  = "AS_FULL_TEXT"       # el fichero contiene la licencia
BY_REFERENCE  = "BY_REFERENCE"       # el fichero la NOMBRA y da su URL
IN_ARTEFACT   = "IN_ARTEFACT"        # la licencia vive dentro del documento
ABSENT        = "ABSENT"

#: Longitudes canónicas medidas POR BYTES en este pase, no copiadas de catálogo.
CANONICAL_BYTES = {"Apache-2.0": 11360, "MIT": 1073}

_URL = re.compile(r"https?://\S*(apache\.org/licenses|creativecommons\.org/licenses)\S*", re.I)
_ND = re.compile(r"(creative\s*commons|CC)[\s-]*attribution[\s-]*no\s*derivatives|by-nd", re.I)
_FAIRSOURCE = re.compile(r"fair\s+source\s+license", re.I)
_USE_LIMIT = re.compile(r"use\s+limitation", re.I)


def digest(b: bytes) -> str:
    """sha256 corto. Se publica el NORMALIZADOR, no sólo el número (R1086-1)."""
    return hashlib.sha256(b).hexdigest()[:12]


def normalise(text: str) -> str:
    """Colapsa espacios. Es lo que hacía la sonda y es exactamente lo que NO
    rescata una concesión por referencia."""
    return re.sub(r"\s+", " ", text).strip()


@dataclass(frozen=True)
class Finding:
    verdict: str
    how: str
    spdx: str | None
    note: str = ""

    def may_use(self) -> bool:
        """¿Se puede USAR/implementar?"""
        return self.verdict in (PERMISSIVE, COPYLEFT, NO_DERIVATIVES, NOT_LICENSABLE)

    def may_adapt_and_redistribute(self) -> bool:
        """¿Se puede PUBLICAR una variante? Ésta es la pregunta de la puerta 24."""
        return self.verdict in (PERMISSIVE, COPYLEFT, NOT_LICENSABLE)


def classify(raw: str | None, *, found_in_artefact: bool = False) -> Finding:
    """Clasifica una concesión leyendo BYTES, no el campo de la API."""
    if raw is None:
        return Finding(NO_GRANT, ABSENT, None, "ningún fichero de licencia en las rutas probadas")

    n = normalise(raw)
    nbytes = len(raw.encode("utf-8"))

    if _ND.search(n):
        how = IN_ARTEFACT if found_in_artefact else AS_FULL_TEXT
        return Finding(NO_DERIVATIVES, how, "CC-BY-ND-4.0",
                       "concesión válida que PROHÍBE la obra derivada")

    if _FAIRSOURCE.search(n) or _USE_LIMIT.search(n):
        # No es open source: límite de usuarios. El pase 28 ya lo vio en
        # amsreader-firmware; se conserva para que el arnés lo fije.
        return Finding(NO_GRANT, AS_FULL_TEXT, None,
                       "Fair Source: concesión con límite de uso, NO es open source")

    # ¿Nombra una licencia permisiva SIN traer su texto?
    names_apache = "apache license" in n.lower()
    is_short = nbytes < CANONICAL_BYTES["Apache-2.0"] // 4
    if names_apache and is_short and _URL.search(n):
        return Finding(PERMISSIVE, BY_REFERENCE, "Apache-2.0",
                       f"{nbytes} B: cabecera + URL, no el texto. "
                       "La normalización NO lo rescata: los bytes son una cita.")

    if names_apache:
        return Finding(PERMISSIVE, AS_FULL_TEXT, "Apache-2.0")
    if "mit license" in n.lower():
        return Finding(PERMISSIVE, AS_FULL_TEXT, "MIT")
    if re.search(r"redistribution and use in source and binary", n, re.I):
        return Finding(PERMISSIVE, AS_FULL_TEXT, "BSD")
    if "gnu affero general public license" in n.lower():
        return Finding(COPYLEFT, AS_FULL_TEXT, "AGPL-3.0")
    if "gnu general public license" in n.lower():
        return Finding(COPYLEFT, AS_FULL_TEXT, "GPL")
    if "mozilla public license" in n.lower():
        return Finding(COPYLEFT, AS_FULL_TEXT, "MPL-2.0")
    return Finding(NO_GRANT, ABSENT, None, "texto presente pero no reconocido")


# --------------------------------------------------------------------------
# El relojes de este plano. § 31(2) Nr. 4 MessEG contra Anlage 7 MessEV.
# --------------------------------------------------------------------------
#: Anlage 7 (zu § 34 Abs. 1 Nr. 1) MessEV, grupo 6 — LEÍDO del espejo, en años.
EICHFRIST_YEARS = {
    "6.1 Induktionszähler": 16,
    "6.2 Messwandler-/mechanische Zusatzzähler": 12,
    "6.3 elektronischer Zähler": 8,
    "6.4 Gleichstromzähler": 4,
    "6.5 Gleichstrom elektronisch": 8,
    "6.7 Ladepunkt / Elektrofahrzeug": 8,
}

#: § 31 Abs. 2 Nr. 4 MessEG: registros de intervención «bis zu drei Monaten nach
#: Ablauf der Eichfrist, LÄNGSTENS FÜR FÜNF JAHRE».
RETENTION_CAP_YEARS = 5
RETENTION_GRACE_MONTHS = 3


def retention_binds_before_expiry(device: str) -> bool:
    """¿El tope de 5 años vence ANTES que la Eichfrist que documenta?

    Es la aritmética del plano y sale del cruce de DOS instrumentos: el tope
    está en la ley (MessEG) y el plazo en el reglamento (MessEV).
    ⚠️ Lectura literal del texto leído, NO dictamen jurídico: se publica como
    punto de REVISIÓN LEGAL (`G51-2`), no como defecto imputado.
    """
    years = EICHFRIST_YEARS[device]
    return RETENTION_CAP_YEARS < years + RETENTION_GRACE_MONTHS / 12


def years_of_blind_window(device: str) -> float:
    """Cuántos años quedan sin registro exigible antes de que expire la Eichfrist."""
    years = EICHFRIST_YEARS[device]
    end_of_duty = min(RETENTION_CAP_YEARS, years + RETENTION_GRACE_MONTHS / 12)
    return max(0.0, years - end_of_duty)
