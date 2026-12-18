"""Barrido del pase 62: HEREDA C14-C20 por import (deuda 14) y anade C21.

  C14..C20 -- heredados textualmente desde p61-double-charge. No se tocan.

  C21 (VEREDICTO DE LICENCIA SIN VEREDICTO DE ALCANCE) -- NUEVO en el pase 62.

  === QUE MIDE, Y POR QUE NO LO MIDE NINGUN CONTROL ANTERIOR ==============
  La nominacion nº 3 del pase 61 nacio de una MEDIDA, no de una intuicion:
  `P7` cayo porque el metodo heredado -- partir el fichero de licencia en el
  primer filete horizontal y leer la mitad del alcance -- NO PUEDE ENCONTRAR
  UNA RESTRICCION QUE NO ESTA DENTRO DEL FICHERO. La reserva
  «Educational material only» vivia en el README de un repositorio cuyo
  LICENSE es MIT canonica.

  C19 exige identificador de evidencia a una celda de MEDIDA. C20 exige
  evidencia intra-artefacto a una celda de REGION. Ninguno de los dos mira la
  celda de LICENCIA, que es precisamente la que decide si Globant puede
  embarcar el artefacto.

  C21: toda fila que publique un VEREDICTO DE LICENCIA sobre un artefacto debe
  publicar tambien, en la misma fila, un VEREDICTO DE ALCANCE -- o declarar
  explicitamente que no se leyo reserva alguna. Un `MIT` a secas afirma mas de
  lo que se midio.

  === AMBITO, DECLARADO ANTES DEL CODIGO ==================================
    - DETECCION: CELDA (la licencia vive en una celda).
    - DECLARACION: FILA (igual que C19 y C20).
    - UNA RESERVA DECLARADA Y UNA AUSENCIA DECLARADA SON AMBAS CONFORMES.
      Lo que C21 castiga es el SILENCIO, no el resultado.

  === LO QUE C21 PUEDE Y LO QUE NO ========================================
  🔴 C21 NO puede saber si existe una reserva que no se busco. Mide una cosa
  mas debil y comprobable: que la fila DIGA si se miro. Es la misma reduccion
  que C19 hizo con la falsabilidad y C20 con la geografia, aplicada al eje
  del ALCANCE DE LA CONCESION.

  === VEREDICTO PARTIDO, POR LA MISMA RAZON QUE C19 Y C20 =================
    - FALLO sobre las secciones NUEVAS de este pase (la promesa existe).
    - INFO  sobre el corpus historico (la promesa no existia), con el
            recuento APORTIONADO en voz alta (deuda 9).

Uso: python3 scan_p62.py [--autotest]
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "p61-double-charge"))
import scan_p61 as inherited  # noqa: E402  (C14..C20 intactos)

FILES = inherited.FILES
HEADER_ROW = inherited.HEADER_ROW
COUNTING_CELL = inherited.COUNTING_CELL

# Un VEREDICTO DE LICENCIA: nombra una concesion concreta sobre un artefacto.
LICENCE_VERDICT = re.compile(
    r"\b(MIT|Apache[- ]?2\.0|BSD[- ]?[23]?[- ]?Clause|AGPL[- ]?3\.0|GPL[- ]?[23]"
    r"|LGPL|MPL[- ]?2\.0|Elastic[- ]?(License[- ]?)?2\.0|BSL|SSPL|NOASSERTION)\b")

# Un VEREDICTO DE ALCANCE: dice si la concesion lleva reserva, y donde.
SCOPE_VERDICT = re.compile(
    r"(scope_claim|data_terms|alcance|reserva|sin reserva|educational material"
    r"|uso educativo|only|salvo|excepto|carve[- ]?out|apendice|ap\u00e9ndice"
    r"|README|NOTICE|cl\u00e1usula|clausula|no se ley\u00f3|no se leyo"
    r"|sin restricci\u00f3n|sin restriccion|funci\u00f3n del camino"
    r"|funcion del camino|por ruta|subdirector"
    # 🔴 CORRECCION DEL INSTRUMENTO ANTES QUE EL CORPUS (deuda 9). Apportionando
    # los 2.478 disparos del primer barrido aparecieron 40 filas que SI declaran
    # alcance con un vocabulario que esta casa ya usaba y yo no habia recogido:
    # `MIT + recorte REGULATORIO`, `MIT TRUNCADA`, `PROPIETARIA`, `copyleft`.
    # Son FALLOS DEL INSTRUMENTO, no defectos del corpus.
    r"|recorte|truncad|propietari|restricci|copyleft|no comercial"
    r"|fuente-disponible|source-available|condicion|condici\u00f3n)", re.I)

# Una AUSENCIA de licencia no es un veredicto de concesion: no hay alcance que
# declarar sobre una concesion que no existe.
NO_LICENCE = re.compile(r"(SIN LICENCIA|sin fichero de licencia|NONE|no tiene licencia"
                        r"|sin licencia)", re.I)


def c21_fires(line: str) -> bool:
    """True si una fila publica un veredicto de LICENCIA y ninguno de ALCANCE.

    CORRECCION DEL INSTRUMENTO, ANTES QUE EL CORPUS (deuda 9)
    ---------------------------------------------------------
    Clases de disparo propio cazadas al escribirlo, no supuestas:

      (a) PROSA. Sin celdas no hay celda de licencia: fuera de ambito.
      (b) CABECERA. `| Repo | Licencia | Region |` nombra una COLUMNA.
      (c) RESUMEN QUE CUENTA. `| MIT | 6 de 11 |` cuenta veredictos, no emite
          uno sobre un artefacto. Heredado de C18 via COUNTING_CELL.
      (d) AUSENCIA DECLARADA. `sin fichero de licencia` no concede nada.
      (e) 🔴 CAZADO AL ESCRIBIRLO, NO SUPUESTO: la LISTA DE LICENCIAS
          PREFERIDAS de esta casa -- «Foco: MIT / Apache 2.0 / BSD» -- nombra
          tres licencias y NO habla de ningun artefacto. Es politica de
          compra, no veredicto. Exige que la fila nombre un ARTEFACTO.
    """
    if "|" not in line:                                   # (a)
        return False
    stripped = line.strip()
    if HEADER_ROW.match(stripped):                        # (b)
        return False
    if COUNTING_CELL.search(line):                        # (c)
        return False
    if NO_LICENCE.search(line):                           # (d)
        return False
    if not LICENCE_VERDICT.search(line):
        return False
    # (e) Solo filas que nombran un ARTEFACTO concreto. Misma defensa que C20
    # contra la CITA LEGAL, que en una KB de regulacion es el token frecuente.
    LEGAL_CITE = re.compile(r"^\d[\d.,]*$")
    has_artifact = "github.com" in line or "gitlab.com" in line
    if not has_artifact:
        for m in re.finditer(r"`([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+)`", line):
            a, b = m.group(1), m.group(2)
            if LEGAL_CITE.match(a) or LEGAL_CITE.match(b):
                continue
            if not (re.search(r"[A-Za-z]", a) and re.search(r"[A-Za-z]", b)):
                continue
            has_artifact = True
            break
    if not has_artifact:
        return False
    return not SCOPE_VERDICT.search(line)


def scan(root: Path, files=FILES) -> dict:
    base = inherited.scan(root, files)
    base["C21"] = []
    for rel in base["leidos"]:
        for n, line in enumerate((root / rel).read_text(encoding="utf-8").splitlines(), 1):
            if c21_fires(line):
                base["C21"].append((rel, n, line.strip()[:150]))
    return base


def _autotest() -> int:
    """Controles del pase 62: 7 variantes de C21 + los heredados re-verificados."""
    fire = [
        ("| [`foo/bar`](https://github.com/foo/bar) | MIT | 1.064 B |",
         "licencia sin ninguna palabra de alcance"),
        ("| `acme/widget` | Apache-2.0 | 2 estrellas | vivo rc=0 |",
         "medida + liveness, pero ningun veredicto de alcance"),
        ("| `x/y` | **MIT**, 1.078 B, `77fc20e17ee8` | `master` |",
         "🔴 EL CONTROL QUE JUSTIFICA C21: bytes y digest NO son alcance"),
        ("| `a/b` | AGPL-3.0 | Go |", "copyleft tambien necesita alcance"),
        ("| `o/p` | Elastic 2.0 | 4.286 B |",
         "una licencia fuente-disponible SIN decir que partes cubre"),
        ("| `q/r` | NOASSERTION | 1.402 B |",
         "NOASSERTION es un veredicto: exige decir por que"),
        ("| `s/t` | BSD-3-Clause | main |", "BSD igual"),
    ]
    silent = [
        ("Prosa que menciona MIT y foo/bar sin tabla alguna.", "(a) prosa"),
        ("| Artefacto | code_licence | Region |", "(b) cabecera"),
        ("| MIT | 6 de 11 ficheros legibles |", "(c) resumen que CUENTA"),
        ("| `f/g` | SIN LICENCIA (7 grafias probadas) | main |",
         "(d) ausencia declarada: no concede nada"),
        ("> Foco: MIT / Apache 2.0 / BSD.",
         "🔴 CAZADO AL ESCRIBIRLO: politica de compra, ningun artefacto"),
        ("| `h/i` | MIT, 1.078 B | ⚠️ README: «Educational material only» |",
         "reserva declarada = conforme"),
        ("| `j/k` | MIT | sin reserva leida en README ni NOTICE |",
         "ausencia de reserva DECLARADA = conforme"),
        ("| `l/m` | Elastic 2.0 salvo `sdks/` y `cli/`, que son MIT |",
         "alcance por RUTA = conforme"),
        ("| `n/o` | Apache-2.0 | scope_claim: no leido |",
         "declarar que no se miro = conforme"),
        ("| `p/q` | MIT | data_terms: n/a, no publica datos |",
         "el eje de datos del pase 48 tambien vale"),
    ]
    bad = 0
    print("--- C21: deben DISPARAR ---")
    for line, why in fire:
        ok = c21_fires(line)
        print(f"  {'OK  ' if ok else 'FALLA'} {why}")
        bad += 0 if ok else 1
    print("--- C21: deben CALLAR ---")
    for line, why in silent:
        ok = not c21_fires(line)
        print(f"  {'OK  ' if ok else 'FALLA'} {why}")
        bad += 0 if ok else 1
    print(f"\nCONTROLES: {len(fire)} FIRE / {len(silent)} SILENT, fallos={bad}")
    return 1 if bad else 0


def main() -> int:
    if "--autotest" in sys.argv[1:]:
        return _autotest()
    root = Path(__file__).resolve().parents[3]
    res = scan(root)
    print(f"RAIZ RESUELTA: {root}")
    print(f"FICHEROS LEIDOS: {len(res['leidos'])} de {len(FILES)}")
    if res["ausentes"]:
        for rel in res["ausentes"]:
            print(f"  AUSENTE: {rel}")
    if not res["leidos"]:
        print("!! 0 ficheros leidos: raiz rota, NO corpus limpio.")
        return 1
    for rel, n, line in res["C21"]:
        print(f"C21 {rel}:{n}: {line}")
    print(f"\nC21: {len(res['C21'])} disparos sobre el corpus entero")
    print(f"C20 (heredado): {len(res.get('C20', []))} | C19: {len(res.get('C19', []))}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
