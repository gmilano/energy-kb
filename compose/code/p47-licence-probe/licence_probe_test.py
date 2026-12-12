"""
licence_probe_test.py — pruebas del resolutor, sobre los BYTES REALES de ocho
ficheros de licencia descargados en el pase 47, más controles de mutación.

Regla heredada de `automotive` pase 40 y de `education`: **una mutación que no
se aplica es indistinguible de un resolutor que no mira.** Por eso `mutate()`
exige que el cambio HAYA ATERRIZADO y se prueba que sus DOS modos de fallo
disparan (ancla ausente, y reemplazo que no cambia nada).

Ejecutar: python3 -I licence_probe_test.py
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # `-I` quita el dir del script

from licence_probe import (          # noqa: E402
    PROBE_NAMES, classify_bytes, resolve, sha12, load_licence,
)

HERE = os.path.dirname(os.path.abspath(__file__))
LICDIR = os.path.join(HERE, "licences")

PASS = 0
FAIL = 0


def check(label, got, want):
    global PASS, FAIL
    if got == want:
        PASS += 1
        print("  ok   %-62s = %s" % (label, got))
    else:
        FAIL += 1
        print("  FAIL %-62s got=%r want=%r" % (label, got, want))


class MutationDidNotLand(AssertionError):
    pass


def mutate(blob, anchor, replacement):
    """
    Sustituye `anchor` por `replacement` y EXIGE que el cambio haya aterrizado.
    Dos modos de fallo, los dos probados más abajo:
      - el ancla no está en el fichero  -> MutationDidNotLand
      - el reemplazo deja los bytes igual -> MutationDidNotLand
    """
    if isinstance(anchor, str):
        anchor = anchor.encode()
    if isinstance(replacement, str):
        replacement = replacement.encode()
    if anchor not in blob:
        raise MutationDidNotLand("ancla ausente: %r" % anchor[:40])
    out = blob.replace(anchor, replacement)
    if out == blob:
        raise MutationDidNotLand("reemplazo sin efecto: %r" % anchor[:40])
    return out


# ---------------------------------------------------------------------------
print("\n[1] Los ocho ficheros REALES, clasificados por bytes")
EXPECTED = {
    "agpl3_mastr-cli.txt":        ("AGPL-3.0-or-later", 34523, "0d96a4ff68ad"),
    "agpl3_open-mastr.txt":       ("AGPL-3.0-or-later", 34520, "76a97c878c9c"),
    "apache2_validator.txt":      ("Apache-2.0",        11357, "c71d239df917"),
    "gpl3_nemosis_prepended.txt": ("GPL-3.0-or-later",  35957, "f262cbf565a5"),
    "mit_aneel-fetcher.txt":      ("MIT",                1067, "81dfe0b57f47"),
    "mit_mastr-go.txt":           ("MIT",                1073, "6b02a522a63c"),
    "mit_mastr-mcp-server.txt":   ("MIT",                1073, "052ae1fa5108"),
    "mit_opennem.txt":            ("MIT",                1089, "0cf4a8fa135f"),
    # Los dos hallados DESPUÉS de que el test ya pasaba en verde (ver [11]).
    "gpl3_ee-status_notice_only.txt": ("GPL-3.0-or-later (notice-only)", 643, "d83b49913122"),
    "mit_seb-normas_addendum.txt":    ("MIT",                          1258, "1383f43990d6"),
}
BLOBS = {}
for fn, (want_spdx, want_b, want_h) in sorted(EXPECTED.items()):
    blob = load_licence(LICDIR, fn)
    BLOBS[fn] = blob
    spdx, _ = classify_bytes(blob)
    check("%s licencia" % fn, spdx, want_spdx)
    check("%s bytes" % fn, len(blob), want_b)
    check("%s sha256-12" % fn, sha12(blob), want_h)

# ---------------------------------------------------------------------------
print("\n[2] EL DEFECTO QUE ESTE ARTEFACTO SE PILLÓ A SÍ MISMO")
# El texto de la GPL-3.0 nombra a la AGPL en su seccion 13. Si el marcador no
# se ancla a la linea del titulo, toda GPL-3.0 se lee como AGPL-3.0.
nem = BLOBS["gpl3_nemosis_prepended.txt"]
check("GPL-3.0 de NEMOSIS menciona 'Affero' en su cuerpo",
      b"Affero" in nem, True)
check("...y aun asi NO se clasifica como AGPL",
      classify_bytes(nem)[0], "GPL-3.0-or-later")

print("\n[3] Prosa antepuesta: la causa de NOASSERTION, medida")
notes = classify_bytes(nem)[1]
check("se reporta prosa antepuesta", any("ANTEPUESTA" in n for n in notes), True)
check("el desplazamiento medido del titulo es 808 B",
      any("808 B" in n for n in notes), True)
# Un AGPL sin prosa encima NO debe disparar el aviso.
notes_clean = classify_bytes(BLOBS["agpl3_open-mastr.txt"])[1]
check("un fichero sin prosa antepuesta no lo reporta",
      any("ANTEPUESTA" in n for n in notes_clean), False)

# ---------------------------------------------------------------------------
print("\n[4] DOBLE licencia: la convención Rust que el campo de la API colapsa")
dual = resolve("hupe1980/mastr",
               {"LICENSE-MIT": BLOBS["mit_mastr-go.txt"],
                "LICENSE-APACHE": BLOBS["apache2_validator.txt"]},
               spdx_reported="Apache-2.0")
check("se resuelve como disyuncion", dual.resolved, "MIT OR Apache-2.0")
check("marcada como dual", dual.dual, True)
check("discrepa del `license.spdx_id` reportado", dual.disagrees, True)

print("\n[5] La sonda de 9 nombres NO veia ninguno de los dos ficheros")
nine = PROBE_NAMES[:9]
check("LICENSE-MIT fuera de los 9 primeros nombres", "LICENSE-MIT" in nine, False)
check("LICENSE-APACHE fuera de los 9 primeros nombres", "LICENSE-APACHE" in nine, False)
check("ambos dentro de la sonda de 11", 
      {"LICENSE-MIT", "LICENSE-APACHE"} <= set(PROBE_NAMES), True)
# Con la sonda vieja, un repo dual se reporta SIN LICENCIA, en silencio.
blind = resolve("hupe1980/mastr-con-sonda-de-9",
                {k: v for k, v in
                 {"LICENSE-MIT": BLOBS["mit_mastr-go.txt"]}.items()
                 if k in nine})
check("sonda de 9 -> 'UNLICENSED' FALSO", blind.resolved, "UNLICENSED")

print("\n[6] Repos realmente SIN concesion (3 medidos en el pase 47)")
for slug in ("bundesAPI/marktstammdaten-api", "jamct/mastr-mcp",
             "alec-shirazi/aemo-derr-data-etl"):
    f = resolve(slug, {}, spdx_reported="NONE")
    check("%s sin fichero -> UNLICENSED" % slug, f.resolved, "UNLICENSED")
    check("%s la API acierta (no discrepa)" % slug, f.disagrees, False)

print("\n[7] Discrepancia detectada donde la API sub-declara")
f = resolve("UNSW-CEEM/NEMOSIS", {"LICENSE": nem}, spdx_reported="NOASSERTION")
check("resuelve GPL-3.0-or-later", f.resolved, "GPL-3.0-or-later")
check("y marca la discrepancia", f.disagrees, True)
f_ok = resolve("opennem/opennem", {"LICENSE": BLOBS["mit_opennem.txt"]},
               spdx_reported="MIT")
check("donde la API acierta, no hay discrepancia", f_ok.disagrees, False)

# ---------------------------------------------------------------------------
print("\n[8] CONTROLES DE MUTACIÓN")

# M1 — quitar AFFERO del titulo convierte AGPL en GPL.
m1 = mutate(BLOBS["agpl3_open-mastr.txt"],
            "GNU AFFERO GENERAL PUBLIC LICENSE", "GNU GENERAL PUBLIC LICENSE")
check("M1 AGPL sin 'AFFERO' en el titulo -> GPL-3.0",
      classify_bytes(m1)[0], "GPL-3.0-or-later")

# M2 — REGRESION: meter una mencion inline a la AGPL en una GPL NO debe moverla.
# ⚠️ El ancla de esta mutación estuvo MAL en la primera ejecución
# ("Copyright (C)  2018", dos espacios) y `mutate()` la RECHAZÓ en vez de
# devolver los bytes intactos y dar un falso "ok". Los bytes reales son
# "Copyright (C) 2018  Nicholas Gorman": un espacio tras (C), dos antes del
# nombre. El guardia se pagó solo en su primera ejecución real.
m2 = mutate(nem, b"Copyright (C) 2018  Nicholas Gorman",
            b"Copyright (C) 2018  Nicholas Gorman "
            b"(see GNU Affero General Public License, section 13)")
check("M2 GPL con mencion inline a AGPL sigue siendo GPL",
      classify_bytes(m2)[0], "GPL-3.0-or-later")

# M3 — quitar la clausula 'or later' cambia la concesion.
m3 = mutate(BLOBS["agpl3_open-mastr.txt"],
            "either version 3 of the License, or\n    (at your option) any later version",
            "version 3 of the License only")
check("M3 sin 'any later version' -> sin sufijo -or-later",
      classify_bytes(m3)[0], "AGPL-3.0")

# M4 — una estrofa corta tipo CRAN no es una concesion (causa nº 8 de automotive).
m4 = b"YEAR: 2026\nCOPYRIGHT HOLDER: Globant p1084\n"
check("M4 estrofa de %d B -> NOT-A-GRANT" % len(m4),
      classify_bytes(m4)[0], "NOT-A-GRANT")

# M5 — antepuesta prosa a un Apache, el aviso debe dispararse.
m5 = mutate(BLOBS["apache2_validator.txt"], b"                                 Apache License",
            b"Validator, un programa para el MaStR.\nCopyright (C) 2026.\n" + b"x" * 200
            + b"\n                                 Apache License")
check("M5 Apache con prosa antepuesta sigue siendo Apache-2.0",
      classify_bytes(m5)[0], "Apache-2.0")
check("M5 ...y se reporta la prosa antepuesta",
      any("ANTEPUESTA" in n for n in classify_bytes(m5)[1]), True)

# M6 — fichero fuera de la sonda: se avisa en vez de callar.
f6 = resolve("repo/raro", {"LICENSE.rst": BLOBS["mit_opennem.txt"]})
check("M6 nombre fuera de la sonda -> UNLICENSED", f6.resolved, "UNLICENSED")
check("M6 ...pero se AVISA del fichero no sondeado",
      any("fuera de la sonda" in n for n in f6.notes), True)

print("\n[9] Los DOS modos de fallo de mutate() disparan de verdad")
try:
    mutate(BLOBS["mit_opennem.txt"], "ESTE-TEXTO-NO-EXISTE-p1084", "x")
    check("M7 ancla ausente detectada", False, True)
except MutationDidNotLand as e:
    check("M7 ancla ausente detectada", "ancla ausente" in str(e), True)
try:
    mutate(BLOBS["mit_opennem.txt"], "MIT License", "MIT License")
    check("M8 reemplazo sin efecto detectado", False, True)
except MutationDidNotLand as e:
    check("M8 reemplazo sin efecto detectado", "sin efecto" in str(e), True)

# ---------------------------------------------------------------------------
print("\n[10] Bandas medidas: sirven para DUDAR, no para identificar")
mits = [len(BLOBS[k]) for k in BLOBS if k.startswith("mit_")]
in_band = [b for b in mits if 1048 <= b <= 1184]
# 🔴 ESTA ASERCIÓN CAMBIÓ DE VALOR AL ENTRAR UN FICHERO NUEVO, y se deja
# escrita con el valor MEDIDO, no con el heredado. La banda MIT de esta flota
# (1.048-1.184 B) se afirmaba 15 industrias seguidas; `seb-normas` es el
# PRIMER MIT canónico medido FUERA de ella (1.258 B), y lo es por un apéndice
# de 171 B. ⇒ La banda es un MODO, no una regla, exactamente como el pase 46
# demostró para la «invariante Apache-2.0».
check("MIT dentro de la banda 1.048-1.184 B", len(in_band), 4)
check("MIT medidas en total (una FUERA de banda)", len(mits), 5)
check("la que sale de banda es MIT de verdad, no un falso positivo",
      classify_bytes(BLOBS["mit_seb-normas_addendum.txt"])[0], "MIT")
check("5 MIT, y NO todas del mismo tamano (el tamano no es identidad)",
      len(set(mits)) > 1, True)
check("dos AGPL difieren en 3 B y en NADA semantico",
      abs(len(BLOBS["agpl3_open-mastr.txt"]) - len(BLOBS["agpl3_mastr-cli.txt"])), 3)
check("...y aun asi sus hashes difieren",
      sha12(BLOBS["agpl3_open-mastr.txt"]) != sha12(BLOBS["agpl3_mastr-cli.txt"]), True)

# ---------------------------------------------------------------------------
print("\n[11] Las DOS causas de NOASSERTION halladas tras pasar el test en verde")

# 11a — CONCESIÓN POR AVISO, sin el texto de la licencia. Espejo de NEMOSIS.
ee = BLOBS["gpl3_ee-status_notice_only.txt"]
spdx_ee, notes_ee = classify_bytes(ee)
check("ee-status: concesion valida reconocida", spdx_ee, "GPL-3.0-or-later (notice-only)")
check("ee-status: se dice que el TEXTO esta ausente",
      any("texto de la licencia AUSENTE" in n for n in notes_ee), True)
check("ee-status: 'GNU General Public License' NUNCA en linea de titulo",
      bool(__import__("re").search(r"^[ \t]*GNU GENERAL PUBLIC LICENSE[ \t]*$",
                                   ee.decode(), __import__("re").MULTILINE)), False)
check("ee-status: discrepa de NOASSERTION",
      resolve("finnus/ee-status", {"LICENSE": ee},
              spdx_reported="NOASSERTION").disagrees, True)
# El espejo: NEMOSIS tiene aviso Y texto; ee-status tiene aviso y NO texto.
check("NEMOSIS es 55x mas grande que el mismo permiso en ee-status",
      len(BLOBS["gpl3_nemosis_prepended.txt"]) // len(ee), 55)

# 11b — APÉNDICE QUE RECORTA EL ALCANCE tras una MIT canónica.
sn = BLOBS["mit_seb-normas_addendum.txt"]
spdx_sn, notes_sn = classify_bytes(sn)
check("seb-normas: sigue siendo MIT", spdx_sn, "MIT")
check("seb-normas: se reporta el apendice de 171 B",
      any("apendice de 171 B" in n for n in notes_sn), True)
check("seb-normas: el apendice excluye los DATOS del permiso",
      b"n\xc3\xa3o est\xc3\xa3o cobertos por esta licen\xc3\xa7a" in sn, True)
check("seb-normas: discrepa de NOASSERTION",
      resolve("Janderson-eng/seb-normas", {"LICENSE": sn},
              spdx_reported="NOASSERTION").disagrees, True)

print("\n[12] La banda MIT tiene su PRIMER caso fuera de banda y es MIT de verdad")
check("seb-normas 1.258 B esta FUERA de la banda 1.048-1.184",
      1048 <= len(sn) <= 1184, False)
check("...y pese a ello es MIT canonica", spdx_sn, "MIT")
check("...y el resolutor lo AVISA en vez de reclasificar",
      any("fuera de la banda medida" in n for n in notes_sn), True)
# M9 — quitarle el apéndice lo devuelve a la banda.
m9 = mutate(sn,
            b"\n\n---\nOs documentos normativos e conjuntos de dados referenciados por este software\n"
            b"pertencem aos respectivos \xc3\xb3rg\xc3\xa3os emissores e n\xc3\xa3o est\xc3\xa3o cobertos por esta licen\xc3\xa7a.\n",
            b"")
check("M9 sin el apendice vuelve a la banda MIT", 1048 <= len(m9) <= 1184, True)
check("M9 ...y sigue clasificando MIT", classify_bytes(m9)[0], "MIT")
check("M9 ...y ya NO avisa de apendice",
      any("apendice de" in n for n in classify_bytes(m9)[1]), False)

print("\n=== PASS=%d  FAIL=%d ===" % (PASS, FAIL))
sys.exit(1 if FAIL else 0)
