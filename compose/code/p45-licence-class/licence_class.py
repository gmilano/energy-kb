#!/usr/bin/env python3
"""Clasificador de licencias por BYTES, no por etiqueta de API (pase 45, energy-kb).

Que prueba, sobre el snapshot fijado en snapshot.tsv (19 ficheros de licencia
leidos por bytes el 2026-12-11, el plano del deber de ENSAYAR el equipo):

  1. La etiqueta `license.spdx_id` de la GitHub API discrepa del fichero leido
     en 3 de 19 casos, y en los 3 el fichero es legible y no ambiguo.
  2. La longitud normalizada NO identifica un fichero de licencia: hay
     colisiones (misma longitud normalizada, sha distinto) dentro de MIT.
     Esta KB cita longitudes como identidad ("MIT (1.069 B)") en decenas de
     sitios; la longitud es un COMPONENTE de huella, no una identidad.
  3. La invariante Apache-2.0 de esta KB (10.223 B normalizados) tiene un punto
     ciego: un repo que ES Apache-2.0 pero la declara POR REFERENCIA (nombre +
     URL, sin el texto legal) mide 714 B y la invariante lo rechazaria.

Solo biblioteca estandar. Re-ejecutable desde su propia ruta:
    python3 -I compose/code/p45-licence-class/licence_class.py
"""
import collections
import os
import sys

# Invariante Apache-2.0 de la flota, longitud normalizada (pase 44, 9/9).
APACHE2_NORM_INVARIANT = 10223
# Banda MIT observada en este snapshot para texto estandar completo.
MIT_NORM_MIN, MIT_NORM_MAX = 1057, 1074
# Margen por encima del cual un texto estandar + prosa extra es un RECORTE.
CARVE_MARGIN = 100


def load(path):
    rows = []
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            if line.startswith("#") or not line.strip():
                continue
            f = line.rstrip("\n").split("\t")
            rows.append({
                "repo": f[0], "file": f[1], "raw": int(f[2]),
                "norm": int(f[3]), "sha": f[4], "api": f[5], "first": f[6],
            })
    return rows


def classify(r):
    """Devuelve (clase, licencia_real_leida, usable_como_codigo)."""
    if r["norm"] < 0:
        return "ABSENTE", None, False
    first = r["first"].lower()
    if "creative commons" in first:
        return "LICENCIA_DE_CONTENIDO", "CC-BY-4.0", False
    if "apache license" in first or "apache license" in r["first"]:
        return "TEXTO_COMPLETO", "Apache-2.0", True
    # Preambulo de contrato federal + puntero Apache: licencia POR REFERENCIA.
    if "copyright" in first and r["norm"] < APACHE2_NORM_INVARIANT // 4:
        return "POR_REFERENCIA", "Apache-2.0", True
    if "mit license" in first:
        if r["norm"] > MIT_NORM_MAX + CARVE_MARGIN:
            return "RECORTADA", "MIT", True
        if MIT_NORM_MIN <= r["norm"] <= MIT_NORM_MAX:
            return "TEXTO_COMPLETO", "MIT", True
        return "LONGITUD_FUERA_DE_BANDA", "MIT", True
    return "NO_CLASIFICADA", None, False


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    rows = load(os.path.join(here, "snapshot.tsv"))

    print("=" * 78)
    print("CLASIFICACION POR BYTES — %d ficheros de licencia" % len(rows))
    print("=" * 78)
    disagree = []
    classes = collections.Counter()
    for r in rows:
        cls, real, usable = classify(r)
        classes[cls] += 1
        r["cls"], r["real"], r["usable"] = cls, real, usable
        api = r["api"]
        # Discrepancia: la API no nombra la licencia que el fichero SI nombra.
        bad = (real is not None and api != real) or (real is None and api not in ("NONE", "NOASSERTION"))
        if bad:
            disagree.append(r)
        print("%-48s %-22s api=%-12s leido=%-12s %s" % (
            r["repo"][:48], cls, api, real or "-", "" if not bad else "<-- DISCREPA"))

    print()
    print("-" * 78)
    print("1) CLASES:", ", ".join("%s=%d" % kv for kv in sorted(classes.items())))
    print("2) DISCREPANCIAS API vs BYTES: %d de %d (%.0f%%)" % (
        len(disagree), len(rows), 100.0 * len(disagree) / len(rows)))
    for r in disagree:
        print("     %-48s api=%-12s fichero=%s (%d B norm)" % (
            r["repo"][:48], r["api"], r["real"] or "sin fichero", r["norm"]))

    print("-" * 78)
    print("3) COLISIONES DE LONGITUD NORMALIZADA (misma longitud, sha distinto):")
    by_norm = collections.defaultdict(set)
    for r in rows:
        if r["norm"] > 0:
            by_norm[r["norm"]].add(r["sha"])
    collisions = {n: s for n, s in by_norm.items() if len(s) > 1}
    for n in sorted(collisions):
        who = [r["repo"] for r in rows if r["norm"] == n]
        print("     %d B norm -> %d sha distintos: %s" % (n, len(collisions[n]), ", ".join(who)))
    print("     TOTAL: %d longitudes con colision, sobre %d longitudes distintas." % (
        len(collisions), len(by_norm)))
    print("     => la longitud normalizada NO es una identidad de licencia.")

    print("-" * 78)
    print("4) PUNTO CIEGO DE LA INVARIANTE Apache-2.0 (%d B norm):" % APACHE2_NORM_INVARIANT)
    for r in rows:
        if r["real"] == "Apache-2.0":
            ok = "PASA" if r["norm"] == APACHE2_NORM_INVARIANT else "FALLA"
            print("     %-48s %5d B norm -> la invariante %s" % (r["repo"][:48], r["norm"], ok))
    print("     => la invariante prueba 'el texto legal esta intacto',")
    print("        NO prueba 'este repo es Apache-2.0'.")

    print("-" * 78)
    usable = [r for r in rows if r["usable"]]
    print("5) VEREDICTO DE CONSTRUIBILIDAD: %d de %d usables como codigo." % (len(usable), len(rows)))
    for r in rows:
        if not r["usable"]:
            print("     NO: %-45s (%s)" % (r["repo"][:45], r["cls"]))
    print("=" * 78)
    return 0


if __name__ == "__main__":
    sys.exit(main())
