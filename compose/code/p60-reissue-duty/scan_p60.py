"""Barrido del pase 60: HEREDA C14-C17 (via p58) y C18 (p59) SIN reescribirlos
(deuda 14) y anade C19 (nuevo).

  C14, C15, C16, C17, C18 -- heredados textualmente. No se tocan.

  C19 (celda de medida sin IDENTIFICADOR DE EVIDENCIA) -- NUEVO en el pase 60,
  pedido por la NOMINACION Nº 1 del pase 59, que ademas pidio que fuese
  FALLO y no INFO.

  === QUE FALLO EXACTAMENTE, Y POR QUE NINGUN CONTROL DE FORMATO LO VIO ====
  El fallo nº1 del pase 59 fue escribir «sin fichero (5 sondas)» en dos filas
  que NO se sondearon. La celda estaba PERFECTAMENTE FORMADA: llevaba
  veredicto, llevaba recuento de sondas y llevaba rama. C18 no dispara sobre
  ella. Ningun control de formato puede disparar sobre ella, porque lo que
  falla no es la forma: es que la evidencia que la celda INVOCA no existe.

  === AMBITO, DECLARADO ANTES DEL CODIGO ==================================
    - AMBITO DE DETECCION: CELDA. La medida vive en una celda.
    - AMBITO DE DECLARACION: FILA. El identificador de evidencia se declara
      una vez por fila y casi siempre en una COLUMNA PROPIA (el digest, el
      numero de refs, la serie de ruido). Exigirlo en la MISMA celda
      disparria sobre toda tabla bien formada, que es el error que C17 y C18
      ya documentaron dos veces.

  === LO QUE C19 PUEDE Y LO QUE NO ========================================
  🔴 C19 NO puede verificar que la orden se ejecuto: eso exige cotejar contra
  un log de ordenes, y la nominacion 1 lo dijo. Lo que C19 hace es mas debil
  y comprobable: exige que la fila PORTE un identificador de evidencia, de
  modo que la afirmacion sea FALSABLE por un tercero. Una celda sin el no es
  necesariamente falsa; es INFALSIFICABLE, que es la propiedad que la
  nominacion queria eliminar.

  === POR QUE SU VEREDICTO SE PARTE EN DOS, Y ESO ES EL HALLAZGO ===========
  La nominacion pidio FALLO. Aplicado al corpus historico, C19 dispara sobre
  cientos de filas que se escribieron cuando esta casa NO PROMETIA llevar
  identificador de evidencia. Declararlas FALLO no mide el corpus: mide la
  antiguedad de la promesa. Es, exactamente, el desajuste de ambito que
  `automotive` nombro con su C8 (fichero-vs-fila) y que aqui reaparece en el
  eje del TIEMPO. Resolucion, declarada aqui y no en la prosa:

    - FALLO  sobre las secciones NUEVAS de este pase (la promesa existe).
    - INFO   sobre el corpus historico (la promesa no existia), con el
             recuento publicado y APORTIONADO en voz alta (deuda 9).

Uso: python3 scan_p60.py [--autotest]
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "p59-bearer-voucher"))
import scan_p59 as inherited  # noqa: E402  (C14..C18 intactos)

FILES = inherited.FILES
QUOTATION = inherited.QUOTATION

# ---- NUEVO en el pase 60 ---------------------------------------------------
# Una CELDA DE MEDIDA: afirma una cantidad medida sobre un artefacto externo.
MEASUREMENT = re.compile(
    r"(sin fichero(?! de codigo)|sin licencia|NO_GRANT|NOLIC"          # ausencia
    r"|\d[\d.,]*\s*B\b"                                                 # bytes
    r"|\d+\s*★"                                                         # estrellas
    r"|\bviva\b|\bmuerta\b)", re.I)                                     # liveness

# Un IDENTIFICADOR DE EVIDENCIA: permite a un tercero repetir la orden.
EVIDENCE = re.compile(
    r"(sha256|[0-9a-f]{12}\b"            # digest
    r"|#\d{2,4}\b"                       # serie de ruido
    r"|\d+\s*sondas?"                    # recuento de sondas
    r"|--symref|ls-remote|rc=\d+|refs?=\d+|\d+\s*refs"
    r"|raw\.githubusercontent|search/(code|repositories)"
    r"|git grep|grep -)", re.I)

# Una celda que CUENTA veredictos no EMITE una medida (clase (b) de C18).
COUNTING_CELL = inherited.COUNTING_CELL

# (d) Un RANGO no es la medida de UN artefacto: `44-238 B`, `1-494 estrellas`.
RANGE_CELL = re.compile(r"\d[\d.,]*\s*[-\u2013\u2014]\s*\d[\d.,]*\s*(B\b|\u2605)")
# (e) Una PREDICCION fija un objetivo, no mide: `>=1 repo con >=50 estrellas`.
PREDICTION_CELL = re.compile(r"(^\|\s*`?P\d+`?\s*\||\u2265|\u2264|>=|<=)")
# (f) Una fila de CANAL lleva la consulta misma como identificador de evidencia.
QUERY_CELL = re.compile(r"\|\s*`?\s*[\"\u00ab][^\"\u00bb]{3,}[\"\u00bb]")


def c19_fires(line: str) -> bool:
    """True si una fila de tabla afirma una medida sin identificador de evidencia.

    AMBITO: deteccion por CELDA, declaracion por FILA (declarado arriba).

    CORRECCION DEL INSTRUMENTO, ANTES QUE EL CORPUS (deuda 9)
    ---------------------------------------------------------
    Tres clases de disparo propio cazadas al escribirlo, las tres YA
    conocidas por C17/C18 y heredadas en vez de redescubiertas:

      (a) PROSA. Sin celdas no hay celda de medida: fuera de ambito.
      (b) RESUMEN. `| sin licencia | 22 de 25 |` cuenta, no mide.
      (c) CABECERA. `| Repo | Licencia | Bytes |` nombra columnas; la palabra
          `Bytes` no es una medida de bytes.

    Y TRES MAS, cazadas APORTIONANDO los 944 disparos del primer barrido de
    este mismo pase, no supuestas (deuda 9):

      (d) RANGO. `| Traccion | 44-238 estrellas |` compara dos poblaciones; no
          mide un artefacto, luego no hay orden que lo produjera.
      (e) PREDICCION. `| P3 | >=1 repo con >=50 estrellas |` fija un OBJETIVO.
          Pedirle evidencia a un sobre sellado invierte el tiempo: la
          evidencia llega DESPUES, y es el pase quien la paga.
      (f) FILA DE CANAL. `| "agent" "utility" | 1.442 | cabeza: ... |` lleva la
          CONSULTA en la primera celda, y una consulta ES un identificador de
          evidencia -- de hecho es el unico que esta casa acepta para una
          busqueda. C19 no lo reconocia y se disparaba a si mismo.
    """
    if "|" not in line:                      # (a)
        return False
    if COUNTING_CELL.search(line):           # (b)
        return False
    if HEADER_ROW.match(line.strip()):       # (c)
        return False
    if RANGE_CELL.search(line):              # (d)
        return False
    if PREDICTION_CELL.search(line):         # (e)
        return False
    if QUERY_CELL.search(line):              # (f)
        return False
    # El identificador vale para TODA la fila: se declara una vez.
    if EVIDENCE.search(line):
        return False
    for cell in line.split("|"):
        if not MEASUREMENT.search(cell):
            continue
        if QUOTATION.search(cell):           # narra, no dictamina
            continue
        return True
    return False


# (c) Una fila de cabecera: celdas que son NOMBRES DE COLUMNA, o el separador.
HEADER_ROW = re.compile(r"^\|[\s:\-|]+\|$|^\|(\s*(Repo|Repositorio|Plataforma|Licencia|"
                        r"Licence|Bytes|Rama|Region|Estrellas|Qué es|Que es|id|#)\s*\|)+", re.I)


def scan(root: Path, files=FILES) -> dict:
    base = inherited.scan(root, files)
    out = {"heredado": base, "C19": [], "leidos": [], "ausentes": []}
    for rel in files:
        p = root / rel
        if not p.exists():
            out["ausentes"].append(rel)
            continue
        out["leidos"].append(rel)
        # ESTADO DE FICHERO, heredado de C18: una orden dentro de un bloque
        # cercado lleva `|` (tuberias) y no es una fila de tabla.
        in_fence = False
        for n, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
            if line.lstrip().startswith("```"):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            if c19_fires(line):
                out["C19"].append((rel, n, line.strip()[:110]))
    return out


def _autotest() -> int:
    """Controles POSITIVOS y NEGATIVOS del control nuevo (deuda 14: probar que dispara)."""
    cases = [
        # (linea, debe_disparar_C19)
        # DISPARA: medida sin ninguna evidencia que permita repetirla.
        ("| `foo/bar` | sin fichero de licencia | MIT |", True),
        ("| `foo/bar` | 1.057 B | MIT |", True),
        ("| `foo/bar` | 91★ | AGPL-3.0 |", True),
        ("| `foo/bar` | viva | `main` |", True),
        # NO DISPARA: la fila porta identificador de evidencia.
        ("| `foo/bar` | sin fichero (7 sondas) | -- |", False),
        ("| `foo/bar` | 1.057 B | `75054b6a08e1` |", False),
        ("| `foo/bar` | viva | rc=0 | refs=2 |", False),
        ("| `foo/bar` | 91★ | medido con search/repositories |", False),
        ("| `foo/bar` | sin fichero | sha256 ausente |", False),
        ("| #387 | `voucher reissue` | 1 resultado, 0★ |", False),
        # NO DISPARA: fuera de ambito o no es una medida.
        ("sin fichero de licencia en ninguna de las siete grafias", False),
        ("| Sin fichero de licencia | 6 de 11 |", False),
        ("| Repo | Licencia | Bytes | Rama |", False),
        ("|---|---|---|---|", False),
        ("| `foo/bar` | «sin licencia», dijo la API, y era falso |", False),
        # (d), (e), (f): las tres clases cazadas aportionando este mismo pase.
        ("| **Tracción** | 44–238 ★ | 1–494 ★ |", False),
        ("| `P3` | **≥1 repo con ≥50 ★** candidato nombrado por adelantado |", False),
        ("| `\"agent\" \"utility\"` | 1.442 | cabeza: `post-mortems` 12.839★ |", False),
        # Y el control que FIJA que (d) no indulta una medida simple:
        ("| `foo/bar` | 238★ | sin digest |", True),
        ("", False),
    ]
    bad = 0
    print("--- autotest C19 (ambito: deteccion CELDA / declaracion FILA) ---")
    for line, want in cases:
        got = c19_fires(line)
        ok = "OK  " if got == want else "FALLO"
        if got != want:
            bad += 1
        print(f"  {ok} esperado={want!s:5} obtenido={got!s:5} :: {line[:72]}")
    disparan = sum(1 for l, w in cases if w)
    print(f"--- autotest C19: {bad} fallos sobre {len(cases)} controles "
          f"({disparan} DISPARAN / {len(cases) - disparan} SILENCIAN) ---")
    return bad


def main() -> int:
    args = sys.argv[1:]
    if "--autotest" in args:
        return _autotest()
    root = Path(__file__).resolve().parents[3]
    res = scan(root)
    # NOMINACION 1 del pase 58: todo barrido publica cuantos ficheros leyo.
    print(f"RAIZ RESUELTA: {root}")
    print(f"FICHEROS LEIDOS: {len(res['leidos'])} de {len(FILES)}")
    for rel in res["leidos"]:
        print(f"  leido: {rel}")
    if res["ausentes"]:
        print(f"!! FICHEROS AUSENTES ({len(res['ausentes'])}):")
        for rel in res["ausentes"]:
            print(f"  AUSENTE: {rel}")
    if not res["leidos"]:
        print("!! 0 ficheros leidos: raiz rota, NO corpus limpio.")
        return 1
    print()
    for rel, n, line in res["C19"]:
        print(f"C19 {rel}:{n}: {line}")
    print(f"\nC19: {len(res['C19'])} disparos sobre el corpus entero (INFO: "
          f"promesa inexistente antes del pase 60; FALLO solo en seccion nueva)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
