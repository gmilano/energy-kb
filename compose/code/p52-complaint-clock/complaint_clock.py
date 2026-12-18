"""p52-complaint-clock — la puerta nº 25, ejecutable.

El `pase 51` cerró con una tesis de una línea: **un veredicto de licencia no es
propiedad del repo, es propiedad del PAR (repo, uso pretendido).** Este pase la
mide otra vez y encuentra que **la tesis se quedó corta por un eje**:

    el veredicto no es propiedad del REPO, es propiedad del PAR (RUTA, uso).

Porque `chatwoot/chatwoot` (41.627 ★) concede **MIT Expat** en 1.581 B — con un
preámbulo que **excluye `enterprise/` y delega su licencia a OTRO FICHERO**,
`enterprise/LICENSE`, que son 2.207 B de licencia **propietaria por asientos**.
La misma `HEAD`, el mismo commit, dos licencias incompatibles, separadas por un
nombre de directorio. 🔴 **La unidad de licenciamiento no es el repositorio: es
el directorio.**

## Causa nº 7 de la sonda: `GRANT_BY_DELEGATION`

El `pase 50` dejó 4 causas; el `pase 51` añadió la nº 5 (`GRANT_BY_REFERENCE`:
el fichero CITA la licencia y da su URL) y la nº 6 (`NO_DERIVATIVES`). Ésta es
distinta de la nº 5 en algo que importa operativamente:

* `GRANT_BY_REFERENCE` apunta **fuera**, a un texto canónico en una URL estable.
  Resuelve siempre. Se puede verificar una vez y cachear.
* `GRANT_BY_DELEGATION` apunta **adentro**, a una ruta del propio repo, y
  `chatwoot` la escribe **condicionada**: *"if that directory exists"*. Un
  puntero cuya existencia el propio documento declara incierta.

Y trae una **variante patológica** que este módulo aísla con un test propio:
`Peppermint-Lab/peppermint` (3.154 ★) delega *"All content that resides under
https://github.com/Peppermint-Lab/peppermint directory of this repository
(Commercial License) … is licensed under the license defined in license"* — el
"directorio" es **la URL del repo entero** y el fichero delegado es **él mismo**.
Leído al pie de la letra, el repo completo es comercial en virtud de un fichero
que concede AGPLv3. 🔴 **Delegación CIRCULAR.**

⚠️ **Decisión de recuento, declarada:** la variante circular **NO se cuenta como
causa nº 8.** El criterio es que una causa nueva exige un **mecanismo** nuevo de
fallo de la sonda, y el mecanismo aquí es el mismo (la concesión vive detrás de
un puntero); lo que cambia es si el puntero resuelve. Se publica como
`DELEGATION_CIRCULAR`, un **atributo** del hallazgo, no una causa.

## La segunda mitad: el reloj, y A QUIÉN se le debe la respuesta

El `pase 50` encontró tres relojes absolutos; el `pase 51`, uno relativo a un
evento. Esta puerta añade el eje que faltaba y que **decide el producto**:
el **DESTINATARIO** de la respuesta.

* **EMEA (DE)** — § 111a EnWG: 4 semanas *ab Zugang*, y la respuesta se le debe
  **AL CONSUMIDOR**.
* **NA (estatal)** — TN 10 días hábiles, TX 15 días, OR 15 días, UT 30/5: el
  plazo corre para informar **A LA COMISIÓN**, no al cliente.
* **APAC (IN)** — Regla 15: 30 días ordinariamente, 45 como tope, **al
  consumidor**, y el **vencimiento es el disparador** de la instancia siguiente.
* **LATAM (BR)** — REN 1.000: 5 días hábiles (10 con visita), luego ouvidoria
  10 días hábiles, **al consumidor**, con 30 días del consumidor para escalar.

🥇 **Un mismo deber, dos destinatarios, y el software que satisface a uno no
satisface al otro:** un SLA contra el regulador es un informe; un SLA contra el
consumidor es un expediente con acuse. `addressee_decides_deliverable()` lo fija.

Sin red. Sin dependencias.  `python3 -I complaint_clock_test.py`
"""
from __future__ import annotations

import hashlib
import re
from dataclasses import dataclass, field

# ---------------------------------------------------------------------------
# Veredictos heredados del p51-metrology-gate. NO se reescriben (deuda 14).
# ---------------------------------------------------------------------------
PERMISSIVE = "PERMISSIVE"
COPYLEFT = "COPYLEFT"
NOT_LICENSABLE = "NOT_LICENSABLE"      # pase 50
NO_DERIVATIVES = "NO_DERIVATIVES"      # pase 51
NO_GRANT = "NO_GRANT"
PROPRIETARY = "PROPRIETARY"            # pase 52: concesión que exige contrato

#: Cómo se encontró la concesión. Heredado y AMPLIADO en una entrada.
AS_FULL_TEXT = "AS_FULL_TEXT"
BY_REFERENCE = "BY_REFERENCE"          # pase 51, causa nº 5: apunta a una URL
BY_DELEGATION = "BY_DELEGATION"        # pase 52, causa nº 7: apunta a una RUTA
IN_ARTEFACT = "IN_ARTEFACT"            # pase 51, causa nº 6
ABSENT = "ABSENT"

#: Atributo, no causa. Ver la nota de recuento en el docstring.
DELEGATION_CIRCULAR = "DELEGATION_CIRCULAR"

#: Banda de bytes del MIT canónico, CORREGIDA por `automotive` p1091: la banda
#: detecta un puntero de menos de 1 kB y NUNCA debe rechazar un fichero por ser
#: demasiado largo (la línea de copyright es de longitud variable).
MIT_BYTE_FLOOR = 1024

#: Cuerpo que `raw.githubusercontent.com` devuelve cuando la ruta no existe.
#: 14 B exactos, SIN salto de línea final. Se compara por digest y no por
#: longitud, porque 14 B es una longitud que un fichero real podría tener.
RAW_404_SHA12 = "d5558cd419c8"

_MIT_BODY = re.compile(r"permission is hereby granted, free of charge", re.I)
_AGPL = re.compile(r"GNU AFFERO GENERAL PUBLIC LICENSE", re.I)
_GPL = re.compile(r"GNU GENERAL PUBLIC LICENSE", re.I)
_ND = re.compile(r"(creative\s*commons|CC)[\s-]*attribution[\s-]*no\s*derivatives|by-nd", re.I)
_SEATS = re.compile(r"(valid .{0,40}Enterprise License|number of user seats|Subscription Terms of Service)", re.I)
_URL_GRANT = re.compile(r"https?://\S*(apache\.org/licenses|creativecommons\.org/licenses|gnu\.org/licenses)\S*", re.I)

#: Un preámbulo de recorte: "Portions of this software are licensed as follows".
_CARVEOUT = re.compile(r"portions of this software are licensed as follows", re.I)
#: Una delegación: "licensed under the license defined in <algo>".
_DELEGATION = re.compile(r"licensed under the license defined in\s+\"?([^\"\n.]+)\"?", re.I)


def sha12(data: bytes) -> str:
    """Los doce primeros hex del sha256. La notación de procedencia de esta casa."""
    return hashlib.sha256(data).hexdigest()[:12]


def is_raw_404_body(data: bytes) -> bool:
    """🔴 `raw` devuelve un CUERPO que dice `404: Not Found`.

    `automotive` p1091 midió que GitHub sirve **200** desde una página blanda
    para un repo inexistente, y concluyó que la existencia no se decide con
    `curl -sI`. Esto es la otra mitad: el cuerpo de un 404 **se guarda en el
    fichero igual que un acierto**, y dos veces en este mismo pase un bucle
    reutilizó el nombre de salida y dejó este cuerpo donde debía ir una licencia.
    **Las dos veces lo cazó el CONTEO DE BYTES, no el código HTTP.**
    """
    return sha12(data) == RAW_404_SHA12


@dataclass
class Grant:
    """Una concesión LEÍDA POR BYTES, nunca tomada del campo de la API."""

    path: str
    data: bytes
    api_field: str | None = None          # lo que dice `license.spdx_id`
    delegated_to: str | None = field(default=None, init=False)
    attributes: list[str] = field(default_factory=list, init=False)

    @property
    def nbytes(self) -> int:
        return len(self.data)

    @property
    def digest(self) -> str:
        return sha12(self.data)

    @property
    def text(self) -> str:
        return self.data.decode("utf-8", "replace")

    # -- notación -----------------------------------------------------------
    def notation(self) -> str:
        if is_raw_404_body(self.data) or self.nbytes == 0:
            return ABSENT
        if _CARVEOUT.search(self.text):
            m = _DELEGATION.search(self.text)
            if m:
                self.delegated_to = m.group(1).strip()
                if self._is_circular(self.delegated_to):
                    self.attributes.append(DELEGATION_CIRCULAR)
                return BY_DELEGATION
        if _URL_GRANT.search(self.text) and not _MIT_BODY.search(self.text) \
                and not _AGPL.search(self.text):
            return BY_REFERENCE
        if _MIT_BODY.search(self.text) or _AGPL.search(self.text) or _GPL.search(self.text):
            return AS_FULL_TEXT
        # 🔧 CORRECCIÓN DEL INSTRUMENTO, hecha ANTES que el corpus. La primera
        # versión devolvía ABSENT para `enterprise/LICENSE`: 2.207 B de licencia
        # propietaria COMPLETA, sin cuerpo MIT/GPL y sin URL canónica. 📌 Una
        # concesión es AS_FULL_TEXT porque el TEXTO ESTÁ, no porque sea abierta.
        # El sesgo estaba en haber escrito la notación mirando sólo las familias
        # abiertas, que es el sesgo que esta casa mide en los catálogos ajenos.
        if _SEATS.search(self.text):
            return AS_FULL_TEXT
        return ABSENT

    def _is_circular(self, target: str) -> bool:
        """Delegación circular: el destino es el propio fichero, o el repo entero.

        `peppermint` cumple las dos: el "directorio" es la URL del repositorio y
        el fichero delegado se llama igual que el que delega.
        """
        t = target.strip().strip('"').lower()
        own = self.path.rsplit("/", 1)[-1].lower()
        return t == own or t == self.path.lower()

    # -- veredicto ----------------------------------------------------------
    def verdict(self) -> str:
        """El veredicto del CUERPO del fichero, no del repo. Ver la tesis."""
        txt = self.text
        if is_raw_404_body(self.data) or self.nbytes == 0:
            return NO_GRANT
        if _SEATS.search(txt):
            return PROPRIETARY
        if _ND.search(txt):
            return NO_DERIVATIVES
        if _AGPL.search(txt) or _GPL.search(txt):
            return COPYLEFT
        if _MIT_BODY.search(txt):
            return PERMISSIVE
        if _URL_GRANT.search(txt):
            return PERMISSIVE          # concesión por referencia (causa nº 5)
        return NO_GRANT

    def mit_band_ok(self) -> bool | None:
        """La banda MIT, con la corrección de `automotive`: sólo suelo, sin techo."""
        if not _MIT_BODY.search(self.text):
            return None
        return self.nbytes >= MIT_BYTE_FLOOR

    def api_disagrees(self) -> bool:
        """¿Miente el catálogo? `NOASSERTION` sobre una concesión real y legible."""
        return self.api_field == "NOASSERTION" and self.verdict() != NO_GRANT


# ---------------------------------------------------------------------------
# La tesis, ejecutable: el veredicto es propiedad del PAR (ruta, uso).
# ---------------------------------------------------------------------------
@dataclass
class Repo:
    """Un repo es un MAPA de rutas a concesiones, no un escalar."""

    full_name: str
    default_branch: str
    grants: dict[str, Grant] = field(default_factory=dict)

    def verdict_for_path(self, path: str) -> str:
        """El veredicto que gobierna una RUTA concreta.

        La regla la escribe el propio preámbulo de recorte: la concesión más
        específica gana sobre la general, y la general sólo cubre lo que el
        recorte no se llevó.
        """
        best, best_len = None, -1
        for prefix, grant in self.grants.items():
            if path.startswith(prefix) and len(prefix) > best_len:
                best, best_len = grant, len(prefix)
        if best is None:
            return NO_GRANT
        return best.verdict()

    def is_uniform(self) -> bool:
        """¿Puede un escalar describir este repo? Si no, el campo de la API no
        está mal: está mal PLANTEADO. (Extiende la distinción del `pase 50`
        entre INCOMPLETO y MAL: un escalar no expresa una disyunción, y tampoco
        expresa una PARTICIÓN.)"""
        return len({g.verdict() for g in self.grants.values()}) <= 1


# ---------------------------------------------------------------------------
# El reloj: a quién se le debe la respuesta.
# ---------------------------------------------------------------------------
CONSUMER = "CONSUMER"
REGULATOR = "REGULATOR"

#: `EXPIRY_IS_TRIGGER`: el vencimiento del plazo no es una sanción, es la
#: LLAVE de la instancia siguiente. India y Alemania lo escriben así.
EXPIRY_IS_TRIGGER = "EXPIRY_IS_TRIGGER"
EXPIRY_IS_SILENT = "EXPIRY_IS_SILENT"


@dataclass
class Clock:
    region: str
    jurisdiction: str
    days: int
    business_days: bool
    addressee: str
    on_expiry: str
    cite: str

    def deliverable(self) -> str:
        """🥇 El hallazgo del plano, ejecutable.

        Mismo deber, dos destinatarios, dos productos distintos. Un estudio que
        venda "gestión de reclamaciones" sin preguntar el destinatario vende la
        mitad equivocada la mitad de las veces.
        """
        if self.addressee == REGULATOR:
            return "informe de cumplimiento hacia el regulador (SLA + export)"
        return "expediente con acuse de recibo hacia la persona (SLA + notificación)"

    def silence_opens_next_instance(self) -> bool:
        return self.on_expiry == EXPIRY_IS_TRIGGER


def addressee_decides_deliverable(clocks: list[Clock]) -> dict[str, list[str]]:
    """Agrupa por destinatario y devuelve el entregable de cada grupo."""
    out: dict[str, list[str]] = {}
    for c in clocks:
        out.setdefault(c.deliverable(), []).append(f"{c.region}/{c.jurisdiction}")
    return out


#: Los relojes medidos en este pase. Cada uno con su cita; ninguno inferido.
CLOCKS = [
    Clock("EMEA", "DE", 28, False, CONSUMER, EXPIRY_IS_TRIGGER,
          "§ 111a EnWG, 'innerhalb einer Frist von vier Wochen ab Zugang'"),
    Clock("EMEA", "UK", 56, False, CONSUMER, EXPIRY_IS_TRIGGER,
          "8 semanas al Energy Ombudsman; reforma EN CONFLICTO (4/6 semanas)"),
    Clock("NA", "US-TN", 10, True, REGULATOR, EXPIRY_IS_SILENT,
          "responder a la comisión en 10 días hábiles"),
    Clock("NA", "US-TX", 15, False, REGULATOR, EXPIRY_IS_SILENT,
          "informar por escrito a la comisión en 15 días desde el traslado"),
    Clock("NA", "US-OR", 15, False, REGULATOR, EXPIRY_IS_SILENT,
          "contestar en 15 días desde la notificación de la comisión"),
    Clock("NA", "US-UT", 30, False, REGULATOR, EXPIRY_IS_SILENT,
          "30 días en queja formal; 5 días hábiles en la informal"),
    Clock("APAC", "IN", 45, False, CONSUMER, EXPIRY_IS_TRIGGER,
          "Regla 15, Electricity (Rights of Consumers) Rules 2020: 30 ordinario, 45 tope"),
    Clock("LATAM", "BR", 5, True, CONSUMER, EXPIRY_IS_TRIGGER,
          "REN 1.000: 5 días hábiles (10 con visita); ouvidoria 10 días hábiles"),
]
