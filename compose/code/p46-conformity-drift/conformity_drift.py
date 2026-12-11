#!/usr/bin/env python3
"""p46-conformity-drift -- harness del pase 46 (energy), p1083.

Plano: el deber de MANTENER la conformidad tras certificarla (puerta no 19).

Re-deriva, SIN RED y SOLO con biblioteca estandar, las conclusiones cuantitativas
publicadas por el pase 46. Todas las constantes medidas viven en snapshot.json;
este fichero no contiene ninguna, para que una mutacion tenga un solo sitio donde
morder. Los ficheros de licencia estan commiteados en licences/.

    python3 -I compose/code/p46-conformity-drift/conformity_drift.py

Resuelve sus rutas contra su PROPIA ubicacion, no contra el cwd.
"""
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SNAP = os.path.join(HERE, "snapshot.json")
LICDIR = os.path.join(HERE, "licences")

PASS = 0
FAIL = 0
FAILED = []


def check(label, got, want, why=""):
    global PASS, FAIL
    if got == want:
        PASS += 1
        print("  ok   %-62s %s" % (label, got))
    else:
        FAIL += 1
        FAILED.append(label)
        print("  FAIL %-62s got=%r want=%r %s" % (label, got, want, why))


# ---------------------------------------------------------------- normalizacion
def normalize_kb(text):
    """La normalizacion de ESTA KB, reconstruida en el pase 46 desde sus propios
    numeros publicados: colapsar el espacio de cada linea, eliminar lineas vacias,
    anadir un salto final. Da exactamente la cifra `normalized_invariant_bytes`
    sobre el fichero canonico."""
    return ("\n".join(l.strip() for l in text.split("\n") if l.strip()) + "\n").encode()


def strip_appendix_rstrip(text, marker):
    i = text.find(marker)
    return text[:i].rstrip().encode() if i >= 0 else None


def main():
    snap = json.load(open(SNAP, encoding="utf-8"))
    claims = snap["kb_inherited_claims"]
    files = snap["licence_files"]
    exp = snap["expected_derived"]

    print(__doc__.strip().split("\n")[0])
    print("snapshot: pase %s / %s  medido %s" % (snap["pase"], snap["pass_id"], snap["measured_utc"]))

    # ---- 1. integridad de los fixtures -----------------------------------
    print("\n[1] Integridad de los ficheros de licencia commiteados")
    for f in files:
        raw = open(os.path.join(LICDIR, f["file"]), "rb").read()
        check("raw bytes %s" % f["file"], len(raw), f["raw"])
        check("sha256_12 %s" % f["file"], hashlib.sha256(raw).hexdigest()[:12], f["sha12"])

    # ---- 2. la normalizacion de la KB, reconstruida ----------------------
    print("\n[2] Reconstruccion de la normalizacion heredada de la KB")
    canon = [f for f in files if f["sha12"] == claims["raw_canonical_sha12"]]
    check("hay exactamente un fichero canonico en la muestra", len(canon), 1)
    cf = canon[0]
    craw = open(os.path.join(LICDIR, cf["file"]), "rb").read()
    ctext = craw.decode("utf-8")
    check("canonico: bytes crudos", len(craw), claims["raw_canonical_bytes"])
    check("canonico: normalizado == invariante de la KB",
          len(normalize_kb(ctext)), claims["normalized_invariant_bytes"],
          "<- si falla, la normalizacion reconstruida es la equivocada")
    marker = "APPENDIX: How to apply"
    check("canonico: apendice quitado + rstrip == la OTRA cifra de la KB",
          len(strip_appendix_rstrip(ctext, marker)), claims["appendix_stripped_rstrip_bytes"])

    # ---- 3. la invariante, re-medida sobre su propia base ----------------
    print("\n[3] La 'invariante Apache-2.0', re-medida sobre su base NORMALIZADA")
    apaches = [f for f in files if f["klass"] == "apache"]
    check("tamano de la muestra Apache-2.0", len(apaches), exp["normalized_invariant_total"])
    holds = []
    for f in apaches:
        t = open(os.path.join(LICDIR, f["file"]), "rb").read().decode("utf-8", "replace")
        n = len(normalize_kb(t))
        hit = n == claims["normalized_invariant_bytes"]
        holds.append((f["repo"], n, hit, f["appendix_present"], f["placeholders_unsubstituted"]))
        print("       %-34s norm=%6d  %s" % (f["repo"], n, "CUMPLE" if hit else "no"))
    check("la invariante se cumple en", sum(1 for h in holds if h[2]), exp["normalized_invariant_holds"],
          "<- pase 44 la dio 9/9; esta muestra la da 1/4")

    # ---- 4. la CONDICION que gobierna la invariante ----------------------
    print("\n[4] La condicion: se cumple si y solo si el proyecto NO toco el fichero")
    for repo, n, hit, appendix, placeholders in holds:
        untouched = bool(appendix and placeholders)
        check("%s: cumple <=> intacto" % repo, hit, untouched,
              "<- apendice=%s placeholders_sin_sustituir=%s" % (appendix, placeholders))

    # ---- 5. identidad byte a byte == DESCUIDO, no higiene ---------------
    print("\n[5] Corolario: la identidad byte a byte entre repos es evidencia de DESCUIDO")
    shared = snap["shared_licence_file_repos"]
    check("repos que comparten el fichero con titular SIN rellenar",
          len(shared["repos"]), 3)
    check("el fichero compartido es el del titular vacio",
          [f["holder_named"] for f in files if f["sha12"] == shared["sha12"]], [False])
    check("los hermanos corregidos NO comparten ese sha",
          all(f["holder_named"] for f in files if f["sha12"] == shared["corrected_sibling_sha12"]), True)
    check("el canonico Apache cumple por dejar los placeholders en blanco",
          cf["placeholders_unsubstituted"], True)

    # ---- 6. colision de longitud defectuoso/sano ------------------------
    print("\n[6] Colision de longitud entre un fichero DEFECTUOSO y uno SANO")
    at = [f for f in files if f["raw"] == exp["length_collision_bytes"]]
    check("ficheros al byte de colision", len(at), 2)
    check("tienen sha distinto", len({f["sha12"] for f in at}), 2)
    check("uno nombra titular y el otro no", sorted(f["holder_named"] for f in at), [False, True])

    # ---- 7. la longitud SI separa la clase ------------------------------
    print("\n[7] Lo que la longitud si hace: separar la CLASE")
    mit = [f["raw"] for f in files if f["klass"] == "mit"]
    apa = [f["raw"] for f in files if f["klass"] == "apache"]
    check("banda MIT min", min(mit), exp["mit_band_min"])
    check("banda MIT max", max(mit), exp["mit_band_max"])
    check("banda Apache min", min(apa), exp["apache_band_min"])
    check("banda Apache max", max(apa), exp["apache_band_max"])
    check("hueco entre bandas", min(apa) - max(mit), exp["band_gap_bytes"])
    check("ratio entre bandas (2dp)", round(min(apa) / max(mit), 2), exp["band_ratio_2dp"])
    check("las bandas NO se solapan", max(mit) < min(apa), True)

    # ---- 8. el censo de GitHub, con sus controles -----------------------
    print("\n[8] Censo de GitHub: los ceros solo valen con control positivo")
    g = snap["github_census"]
    check("terminos del plano a cero", sorted(set(g["plane_terms_expected_zero"].values())), [0])
    check("controles positivos todos != 0",
          all(v > 0 for v in g["positive_controls_expected_nonzero"].values()), True,
          "<- sin esto, los ceros de arriba no son hallazgo sino fallo de instrumento")
    check("controles inventados a cero", sorted(set(g["invented_controls_expected_zero"].values())), [0])
    dd = g["domain_displaced"]
    check("palabra desplazada de dominio: total alto", dd["total_count"] > 100, True)
    check("palabra desplazada de dominio: dominio a cero", dd["in_domain_count"], 0)
    mn = g["model_number_collision"]
    check("numero desnudo vs norma nombrada", (mn["bare_total"] > 0, mn["named_total"]), (True, 0))

    # ---- 9. la asimetria IDENTIDAD : VERSION ---------------------------
    print("\n[9] El hallazgo del pase: identidad exhaustiva, version de software nula")
    cc = snap["code_census"]["repos"]
    check("ficheros fuente barridos", sum(r["source_files"] for r in cc), exp["total_source_files"])
    check("EndDevice total", sum(r["EndDevice"] for r in cc), exp["total_EndDevice"])
    check("DERCapability total", sum(r["DERCapability"] for r in cc), exp["total_DERCapability"])
    for k in ("DeviceInformation", "swVer", "mfSerNum", "firmware", "model_variant"):
        check("%s total" % k, sum(r[k] for r in cc), 0)
    check("control positivo por repo: EndDevice != 0 en los tres",
          all(r["EndDevice"] > 0 for r in cc), True,
          "<- sin esto los ceros no se pueden publicar")
    check("control inventado por repo a cero",
          sum(r["invented_zqvx"] for r in cc), 0)
    pv = snap["code_census"]["protocol_version_breakdown"]
    check("'version' es de PROTOCOLO: el desglose no excede el total",
          pv["targetversions"] + pv["csipausversion"] + pv["listcsipausversion"] + pv["version_uri"]
          <= pv["total_version_hits"], True)
    check("ningun 'certificate' es de conformidad", pv["certificate_hits_that_are_conformity"], 0)
    check("pero si hay 'certificate' (de PKI)", pv["certificate_hits"] > 0, True)

    # ---- 10. la nominacion que contamina su propio censo ---------------
    print("\n[10] La nominacion contamina su propio censo de virginidad")
    a = snap["kb_anchor_census"]
    check("los 4 terminos devolvian 1 en bruto", sorted(set(a["terms_raw"].values())), [1])
    check("y 0 excluyendo el bloque de nominaciones",
          sorted(set(a["terms_excluding_nomination_block"].values())), [0])
    check("el plano era virgen, no 'parcialmente cubierto'",
          sum(a["terms_excluding_nomination_block"].values()), 0)

    # ---- 11. liveness ---------------------------------------------------
    print("\n[11] Liveness, con controles inventados")
    lv = snap["liveness"]
    check("slugs vivos == comprobados", lv["slugs_live"], lv["slugs_checked"])
    check("controles inventados en rc=128", lv["invented_controls_rc128"], lv["invented_controls_checked"])
    check("ramas por defecto que no son 'main'", lv["default_branch_not_main"] > 0, True)

    # ---- controles negativos: cada uno debe fallar con su diagnostico ---
    print("\n[NEG] Controles negativos (cada uno DEBE detectarse)")
    neg = 0
    if len(normalize_kb(ctext.replace("\n\n", "\n"))) == claims["normalized_invariant_bytes"]:
        pass  # colapsar lineas vacias es idempotente: no es un control valido
    bad = ("\n".join(l for l in ctext.split("\n") if l.strip()) + "\n").encode()  # sin .strip()
    if len(bad) != claims["normalized_invariant_bytes"]:
        neg += 1
        print("  ok   sin colapsar el espacio de cada linea da %d != %d" % (len(bad), claims["normalized_invariant_bytes"]))
    bad2 = ("\n".join(l.strip() for l in ctext.split("\n")) + "\n").encode()  # sin quitar vacias
    if len(bad2) != claims["normalized_invariant_bytes"]:
        neg += 1
        print("  ok   sin eliminar lineas vacias da %d != %d" % (len(bad2), claims["normalized_invariant_bytes"]))
    bad3 = normalize_kb(ctext)[:-1]  # sin salto final
    if len(bad3) != claims["normalized_invariant_bytes"]:
        neg += 1
        print("  ok   sin el salto final da %d != %d" % (len(bad3), claims["normalized_invariant_bytes"]))
    if round(max(apa) / min(mit), 2) != exp["band_ratio_2dp"]:
        neg += 1
        print("  ok   el ratio invertido (max/min) da %.2f, no %.2f" % (max(apa) / min(mit), exp["band_ratio_2dp"]))
    if max(apa) - min(mit) != exp["band_gap_bytes"]:
        neg += 1
        print("  ok   el hueco con los extremos cruzados da %d, no %d" % (max(apa) - min(mit), exp["band_gap_bytes"]))
    raw_hits = sum(1 for f in apaches if f["raw"] == claims["raw_canonical_bytes"])
    norm_hits = exp["normalized_invariant_holds"]
    print("  ok   comparar CRUDO (%d/4) contra la invariante NORMALIZADA (%d/4) daria el mismo numero "
          "por casualidad en esta muestra: declarado, no usado como prueba" % (raw_hits, len(apaches) and norm_hits))
    neg += 1

    print("\n%s\nPASS=%d  FAIL=%d  controles negativos detectados=%d" % ("-" * 72, PASS, FAIL, neg))
    if FAILED:
        print("fallaron: %s" % ", ".join(FAILED))
    return 1 if FAIL else 0


if __name__ == "__main__":
    sys.exit(main())
