"""Regresión de `p54-automatic-compensation` contra lo REALMENTE medido en el pase 54.

No inventa fixtures: cada constante de abajo es una lectura de este pase, con su
RUTA, sus bytes y su `sha256₁₂` donde aplica. Si un pase posterior relee estos
repos y el veredicto cambia, este fichero es el que debe fallar primero.
"""
from __future__ import annotations
from datetime import date
from automatic_compensation import (
    ABSENT_BODY_BYTES, ABSENT_BODY_SHA12, MIT_BAND, HAS_CODE, README_ONLY, UNKNOWN,
    CODE_PROBES, NO_GRANT, PERMISSIVE, RateRow, RateRegistry, code_presence,
    supply_census, automatic_census, amount_clock_census, census_is_interpretable,
    substantive_count, DUTIES, SUPPLY,
)

# --- lecturas de licencia del pase 54: (repo, ruta, bytes, sha256_12) ---
LICENCE_READS = (
    ("GoldRay19/Civic-Help-Setu", "LICENSE", 1065, "6ae2d2a788c8"),
    ("grupo-8-residencia/Fatura-Aberta", "LICENSE", 1082, "a12b7abf2308"),
    ("eniodefarias/rpa_download_fatura_aberta_cpfl_rge", "LICENSE", 1060, "bcf51b5ee32c"),
    ("SFDO-Community/OmbudsmanCloudCare", "LICENSE", 1521, "e8d949494e6f"),
)
#: 9 ausencias, mismo digesto las nueve.
ABSENT_REPOS = (
    "madhuragamage/leco-performance-standards",
    "outageaustralia/au-nz-utility-outage-observatory",
    "ukoutage/uk-outage-status-widget",
    "KushaagraBhatnagar/nivaran",
    "rjena3214/grievance-system",
    "tanmay-ahirrao/shikayat_sarathi_agentic_ai",
    "S-shinde7777/NagrikAI-HackFusion4",
    "evandrojr/Ombudsman",
    "interlegis/interlegis.portalmodelo.ombudsman",
)
#: Rama por defecto del tramo de reparación: 3 de 7 en `master` (deuda 8).
REPAIR_BRANCHES = {
    "KushaagraBhatnagar/nivaran": "main",
    "rjena3214/grievance-system": "main",
    "tanmay-ahirrao/shikayat_sarathi_agentic_ai": "main",
    "S-shinde7777/NagrikAI-HackFusion4": "main",
    "SFDO-Community/OmbudsmanCloudCare": "master",
    "evandrojr/Ombudsman": "master",
    "interlegis/interlegis.portalmodelo.ombudsman": "master",
}
#: Las seis sondas que dieron 404 en los dos backlinks.
BACKLINK_PROBES = ("index.html", "package.json", "widget.js", "src/index.js",
                   "llms.txt", ".gitignore")


def test_mit_band_no_rechaza_por_largo():
    """El pase 48 de automotive corrigió la banda: detecta un puntero <1 kB,
    NUNCA rechaza por ser largo."""
    for repo, path, n, _ in LICENCE_READS:
        if "Ombudsman" in repo:
            continue                      # BSD-3, 1.521 B: fuera de banda y correcto
        assert MIT_BAND[0] <= n <= MIT_BAND[1], f"{repo}: {n} B fuera de banda MIT"
    bsd = [r for r in LICENCE_READS if r[0].endswith("OmbudsmanCloudCare")][0]
    assert bsd[2] > MIT_BAND[1], "BSD-3 de 1.521 B debe exceder la banda MIT sin ser defecto"


def test_las_nueve_ausencias_comparten_digesto():
    assert len(ABSENT_REPOS) == 9
    assert ABSENT_BODY_BYTES == 14 and ABSENT_BODY_SHA12 == "d5558cd419c8"


def test_tres_de_siete_en_master():
    master = [r for r, b in REPAIR_BRANCHES.items() if b == "master"]
    assert len(master) == 3, "el tramo de reparación tenía 3 repos en master"
    assert "SFDO-Community/OmbudsmanCloudCare" in master, \
        "la UNICA fila concedida del tramo está en master: leer por main la habría borrado"


def test_backlinks_son_readme_only():
    probes = {p: 404 for p in BACKLINK_PROBES}
    assert code_presence(probes, 200) == README_ONLY
    assert len(BACKLINK_PROBES) >= 4, "cobertura mínima para poder afirmar README_ONLY"


def test_unknown_cuando_no_hay_cobertura():
    assert code_presence({"package.json": 404}, 200) == UNKNOWN
    assert code_presence({}, 200) == UNKNOWN


def test_leco_tiene_codigo_y_no_concesion():
    leco = [r for r in SUPPLY if r.full_name.startswith("madhuragamage/")][0]
    assert leco.presence == HAS_CODE and leco.code_licence == NO_GRANT
    assert leco.is_ungranted_not_absent, "lo no concedido se negocia, no se construye"
    assert not leco.is_embarkable


def test_P2_refutada_por_exceso():
    n_auto, _ = automatic_census()
    assert n_auto == 4, "sellada 'como máximo dos'; medidas cuatro"


def test_P3_refutada_baja_por_uno():
    assert supply_census()["lado_obligado"] == 1, "sellado 0, medido 1"


def test_dos_relojes():
    clocks = amount_clock_census()
    assert "annual_1_april_CPIH" in clocks and "annual_1_october" in clocks
    assert clocks.get("none_published", 0) >= 2, \
        "India, Victoria y Brasil no publican reloj de importe junto a la cifra"


def test_registry_no_extrapola():
    mi = RateRow("Michigan", "utility", "MPSC outage credit order", None,
                 date(2026, 10, 1), date(2026, 12, 18), tiers=(("per_day", 44.0),))
    reg = RateRegistry((mi,))
    try:
        reg.resolve("Michigan", "utility", date(2026, 9, 30))
    except LookupError:
        pass
    else:
        raise AssertionError("resolve() debe fallar un día antes de la vigencia")
    assert reg.resolve("Michigan", "utility", date(2026, 10, 1)) is mi


def test_uk_no_establecido_no_es_pagable():
    uk = RateRow("UK", "DNO", "Electricity (Standards of Performance) Regs",
                 "supply interruption", date(2026, 4, 1), date(2026, 12, 18),
                 "CPIH", 3.2, "tramos de £45 sin cambio", "NOT_ESTABLISHED", ())
    assert not uk.is_payable, "£95/£100/£75 en conflicto: no se paga, se para"


def test_censo_del_pase_53_no_era_interpretable():
    assert not census_is_interpretable(12, 12)
    assert substantive_count(12, 12) == 0, "virginidad sustantiva del plano = 0"


def test_china_clasificada_no_omitida():
    china = [d for d in DUTIES if d.jurisdiction == "China"][0]
    assert not china.is_of_this_plane and china.article == "art. 59"


if __name__ == "__main__":
    import sys
    fns = [(n, f) for n, f in sorted(globals().items())
           if n.startswith("test_") and callable(f)]
    bad = 0
    for n, f in fns:
        try:
            f(); print(f"  ok     {n}")
        except AssertionError as e:
            bad += 1; print(f"  FALLO  {n}: {e}")
    print(f"\n  {len(fns)-bad}/{len(fns)} correctos")
    sys.exit(1 if bad else 0)
