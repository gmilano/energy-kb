"""
licence_probe.py — resuelve la licencia REAL de un repositorio desde los BYTES,
no desde `license.spdx_id`.

Nace del pase 47 (`p1084`) de `energy-kb`, donde el campo `license.spdx_id` de la
API de GitHub falló en DOS direcciones opuestas sobre la misma muestra de 17 repos:

  1. SUB-DECLARA: `UNSW-CEEM/NEMOSIS` lee `NOASSERTION` y es GPL-3.0-or-later
     inequívoca. Causa medida: 17 líneas de declaración del programa ANTEPUESTAS
     al texto de la licencia (35.957 B). El permiso está perfectamente claro;
     lo único que falla es el clasificador.

  2. SOBRE-RESTRINGE: `hupe1980/mastr` lee `Apache-2.0` y en realidad es
     DOBLE — `LICENSE-MIT` + `LICENSE-APACHE`, la convención de Rust. El campo
     colapsa la disyunción a UN valor y elige **el más restrictivo de los dos**,
     ocultando precisamente la opción (MIT) que un integrador querría.

Y la sonda de 9 nombres que esta flota venía usando NO ENCUENTRA NINGUNO de los
dos ficheros de un repo dual: `LICENSE-MIT` y `LICENSE-APACHE` son los nombres
nº 10 y nº 11. Un repo dual daba "sin fichero de licencia" en silencio.

Sin dependencias. Ejecutar con `python3 -I`.
"""

import hashlib
import os
import re
import sys

# ---------------------------------------------------------------------------
# La sonda. 9 -> 11 nombres. Los dos últimos son la corrección del pase 47.
# raw.githubusercontent.com ES SENSIBLE A MAYÚSCULAS: cada variante es un nombre
# distinto, no un alias.
# ---------------------------------------------------------------------------
PROBE_NAMES = (
    "LICENSE",
    "LICENSE.md",
    "LICENSE.txt",
    "License.txt",
    "license.txt",
    "COPYING",
    "LICENCE",
    "mit.LICENSE",
    "DESCRIPTION",
    "LICENSE-MIT",      # nº 10 — convención Rust (pase 47)
    "LICENSE-APACHE",   # nº 11 — convención Rust (pase 47)
)

# Parejas que, cuando aparecen JUNTAS, significan disyunción y no conflicto.
DUAL_PAIRS = (
    ({"LICENSE-MIT", "LICENSE-APACHE"}, "MIT OR Apache-2.0"),
)

# ---------------------------------------------------------------------------
# Clasificación por bytes. Se busca la CONCESIÓN, no el título.
# El orden importa: AGPL antes que GPL porque "Affero General Public License"
# contiene "General Public License".
# ---------------------------------------------------------------------------
GRANT_MARKERS = (
    ("AGPL-3.0", (r"^[ \t]*GNU AFFERO GENERAL PUBLIC LICENSE[ \t]*$", r"Version 3")),
    ("LGPL-2.1", (r"^[ \t]*GNU LESSER GENERAL PUBLIC LICENSE[ \t]*$", r"Version 2\.1")),
    ("LGPL-3.0", (r"^[ \t]*GNU LESSER GENERAL PUBLIC LICENSE[ \t]*$", r"Version 3")),
    ("GPL-3.0",  (r"^[ \t]*GNU GENERAL PUBLIC LICENSE[ \t]*$", r"Version 3")),
    ("GPL-2.0",  (r"^[ \t]*GNU GENERAL PUBLIC LICENSE[ \t]*$", r"Version 2")),
    ("Apache-2.0", (r"^[ \t]*Apache License[ \t]*$", r"Version 2\.0")),
    ("MIT", (r"MIT License|Permission is hereby granted, free of charge",
             r"WITHOUT WARRANTY OF ANY KIND")),
    ("BSD-3-Clause", (r"Redistribution and use in source and binary forms",
                      r"Neither the name of")),
    ("BSD-2-Clause", (r"Redistribution and use in source and binary forms",
                      r"THIS SOFTWARE IS PROVIDED")),
    ("EUPL-1.2", (r"EUROPEAN UNION PUBLIC LICENCE", r"v\. ?1\.2"),),
    ("CC0-1.0", (r"CC0 1\.0 Universal", r"public domain"),),
)

# 🔴 EL TÍTULO SE ANCLA A SU PROPIA LÍNEA Y SIN `IGNORECASE`, y la razón es un
# defecto que este mismo artefacto se pilló al primer `python3 -I`:
# **el texto de la GPL-3.0 NOMBRA a la AGPL dentro de sí mismo** (sección 13,
# "Use with the GNU Affero General Public License"). Buscando el marcador más
# específico primero y en cualquier posición, TODA GPL-3.0 se clasificaba como
# AGPL-3.0. Lo cazó la banda de tamaño al avisar de 35.957 B fuera de
# (34.400, 34.700): la banda no sirve para identificar, sirve para DUDAR.

# "or later" es una propiedad de la CONCESIÓN, no del título: hay que leerla
# del párrafo de otorgamiento, que es exactamente lo que NEMOSIS antepone.
OR_LATER = r"either version \d(?:\.\d)? of the License, or\s*\(?at your option\)? any later version"

# Concesión EXPRESADA SIN ADJUNTAR EL TEXTO. Es el apéndice "How to Apply These
# Terms" de la propia GPL usado COMO fichero de licencia. Medido en
# `finnus/ee-status`: 643 B, concesión perfectamente válida, texto ausente.
# Es el espejo exacto de NEMOSIS (aviso + texto); aquí hay aviso y NO hay texto.
NOTICE_GRANTS = (
    ("AGPL-3.0", r"under the terms of the GNU Affero General Public License"),
    ("LGPL-3.0", r"under the terms of the GNU Lesser General Public License"),
    ("GPL-3.0",  r"under the terms of the GNU General Public License"),
)

# Bandas de tamaño MEDIDAS por esta flota. NO son identidades: el pase 47
# encontró dos AGPL de 34.520 B y 34.523 B que difieren en 10 líneas y en NADA
# semántico (4 veces http->https y un reajuste de línea).
MEASURED_BANDS = {
    "MIT": (1048, 1184),
    "Apache-2.0": (11300, 11600),
    "AGPL-3.0": (34400, 34700),
    "GPL-3.0": (34000, 36200),
}

# Un fichero por debajo de esto no puede ser una concesión completa. La causa nº 8
# de `automotive` (CRAN) vive aquí: estrofas de 43-62 B que NO son una licencia.
NOT_A_GRANT_MAX_BYTES = 200

# Un titulo que no empieza casi al principio del fichero lleva prosa encima.
PREPENDED_PROSE_MIN_OFFSET = 100


# Final canónico de cada texto: lo que viene después es apéndice del autor.
CANONICAL_TAIL = {
    "MIT": "OR OTHER DEALINGS IN THE\nSOFTWARE.",
}


def _canonical_end(text, spdx):
    """Posición del final canónico del texto de licencia, o None."""
    tail = CANONICAL_TAIL.get(spdx.replace("-or-later", ""))
    if not tail:
        return None
    i = text.find(tail)
    return i + len(tail) if i >= 0 else None


class Finding:
    """Una resolución, con su evidencia y su desacuerdo."""

    def __init__(self, repo):
        self.repo = repo
        self.files = {}          # nombre -> bytes
        self.resolved = None     # expresión SPDX leída de los bytes
        self.dual = False
        self.notes = []
        self.spdx_reported = None

    @property
    def disagrees(self):
        """¿Discrepa el campo de la API de lo que dicen los bytes?"""
        if self.resolved is None or self.spdx_reported is None:
            return False
        if self.spdx_reported in ("NOASSERTION", "NONE", None, ""):
            return self.resolved != "UNLICENSED"
        return self.spdx_reported != self.resolved

    def __repr__(self):
        return "<%s %s (api=%s)%s>" % (
            self.repo, self.resolved, self.spdx_reported,
            " DUAL" if self.dual else "")


def classify_bytes(blob):
    """Devuelve (spdx, notas) leyendo la CONCESIÓN en los bytes."""
    notes = []
    if blob is None:
        return None, notes
    n = len(blob)
    try:
        text = blob.decode("utf-8", errors="replace")
    except Exception:                                    # pragma: no cover
        return None, ["no decodificable"]

    if n <= NOT_A_GRANT_MAX_BYTES:
        notes.append("%d B: demasiado corto para ser una concesion completa" % n)
        # Una estrofa CRAN o un aviso de copyright NO es una licencia.
        if not re.search(r"Permission is hereby granted", text):
            return "NOT-A-GRANT", notes

    for spdx, markers in GRANT_MARKERS:
        title, rest = markers[0], markers[1:]
        if not re.search(title, text, re.MULTILINE):
            continue
        if not all(re.search(m, text, re.IGNORECASE | re.MULTILINE) for m in rest):
            continue
        if True:
            # ¿Está el TÍTULO precedido de prosa ajena? Ésta es la causa
            # medida en `UNSW-CEEM/NEMOSIS`: 17 líneas de declaración del
            # programa por ENCIMA del título. Se mide por el DESPLAZAMIENTO
            # del título, que es la señal real, no por el contenido del head.
            m_title = re.search(title, text, re.MULTILINE)
            offset = m_title.start() if m_title else 0
            if offset > PREPENDED_PROSE_MIN_OFFSET:
                notes.append("titulo a %d B del inicio: hay prosa ANTEPUESTA "
                             "(declaracion del programa); es la causa por la "
                             "que `license.spdx_id` devuelve NOASSERTION "
                             "aunque la concesion sea inequivoca" % offset)
            if spdx.startswith(("GPL", "LGPL", "AGPL")) and re.search(
                    OR_LATER, text, re.IGNORECASE):
                spdx += "-or-later"
                notes.append("concesion 'or later' leida del parrafo de otorgamiento")
            # ¿Hay apéndice DESPUÉS del final canónico? Medido en
            # `Janderson-eng/seb-normas`: MIT canónica + 185 B en portugués que
            # EXCLUYEN del permiso los documentos normativos y los datasets.
            # Es un recorte de ALCANCE, y en este plano es justo la distinción
            # que importa: licencia del software != licencia del dato.
            tail = text[m_end:] if (m_end := _canonical_end(text, spdx)) else ""
            if tail.strip():
                notes.append("apendice de %d B DESPUES del final canonico: "
                             "recorta el ALCANCE (software != datos) y le cuesta "
                             "la etiqueta SPDX al repo"
                             % len(tail.encode("utf-8")))
            lo_hi = MEASURED_BANDS.get(spdx.replace("-or-later", ""))
            if lo_hi and not (lo_hi[0] <= n <= lo_hi[1]):
                notes.append("%d B fuera de la banda medida %s para %s "
                             "(el tamano NO es una identidad)"
                             % (n, lo_hi, spdx))
            return spdx, notes
    # ¿Concesión por AVISO, sin el texto de la licencia adjunto?
    for spdx, marker in NOTICE_GRANTS:
        if re.search(marker, text, re.IGNORECASE):
            if re.search(OR_LATER, text, re.IGNORECASE):
                spdx += "-or-later"
            notes.append(
                "%d B: CONCESION POR AVISO, texto de la licencia AUSENTE. El "
                "permiso es valido y nombra version, pero el fichero no es una "
                "copia de la licencia; `license.spdx_id` devuelve NOASSERTION. "
                "La propia GPL pide adjuntar una copia." % n)
            return spdx + " (notice-only)", notes

    notes.append("ningun marcador de concesion reconocido en %d B" % n)
    return None, notes


def resolve(repo, present_files, spdx_reported=None):
    """
    present_files: dict {nombre_de_fichero: bytes}, tal como los devuelve la sonda.
    Sólo se admiten nombres de PROBE_NAMES: si la sonda no lo pidió, no existe
    para este resolutor, y eso es justamente el fallo que el pase 47 corrige.
    """
    f = Finding(repo)
    f.spdx_reported = spdx_reported
    f.files = {k: v for k, v in present_files.items() if k in PROBE_NAMES}

    unknown = set(present_files) - set(PROBE_NAMES)
    if unknown:
        f.notes.append("ficheros fuera de la sonda de %d nombres: %s"
                       % (len(PROBE_NAMES), sorted(unknown)))

    if not f.files:
        f.resolved = "UNLICENSED"
        f.notes.append("ninguno de los %d nombres sondeados esta presente: "
                       "sin concesion = todos los derechos reservados"
                       % len(PROBE_NAMES))
        return f

    # 1) ¿Es un par dual conocido?
    names = set(f.files)
    for pair, expr in DUAL_PAIRS:
        if pair <= names:
            f.dual = True
            f.resolved = expr
            f.notes.append("DOBLE licencia por convencion de nombres %s: la "
                           "disyuncion da al integrador la opcion MAS PERMISIVA, "
                           "que `license.spdx_id` oculta" % sorted(pair))
            return f

    # 2) Si no, clasificar cada fichero y exigir acuerdo.
    verdicts = {}
    for name, blob in sorted(f.files.items()):
        spdx, notes = classify_bytes(blob)
        verdicts[name] = spdx
        for nt in notes:
            f.notes.append("%s: %s" % (name, nt))

    real = sorted({v for v in verdicts.values()
                   if v not in (None, "NOT-A-GRANT")})
    if len(real) == 1:
        f.resolved = real[0]
    elif len(real) > 1:
        f.resolved = " AND ".join(real)
        f.notes.append("CONFLICTO: ficheros con concesiones distintas %s "
                       "— decidir a mano" % verdicts)
    else:
        f.resolved = "UNRESOLVED"
        f.notes.append("hay fichero(s) pero ninguna concesion legible")
    return f


def sha12(blob):
    return hashlib.sha256(blob).hexdigest()[:12]


def load_licence(dirname, fname):
    with open(os.path.join(dirname, fname), "rb") as fh:
        return fh.read()


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    licdir = os.path.join(here, "licences")
    print("sonda de %d nombres; %d ficheros reales en ./licences"
          % (len(PROBE_NAMES), len(os.listdir(licdir))))
    for fn in sorted(os.listdir(licdir)):
        blob = load_licence(licdir, fn)
        spdx, notes = classify_bytes(blob)
        print("  %-34s %7d B  %s  -> %s" % (fn, len(blob), sha12(blob), spdx))
        for nt in notes:
            print("        . %s" % nt)
