"""Barrido del pase 59: HEREDA C14, C15, C16 (via p57) y C17 (p58) SIN
reescribirlos (deuda 14) y anade C18 (nuevo).

  C14, C15, C16, C17 -- heredados textualmente. No se tocan.

  C18 (veredicto de ausencia de licencia que no declara LA RAMA sondeada)
  -- NUEVO en el pase 59.

  === AMBITO, DECLARADO ANTES DEL CODIGO (nominacion 2 del pase 58) =========
  La nominacion 2 exige que toda regla declare su ambito: FICHERO, FILA o
  CELDA. C8 en `automotive` fallo por fichero-vs-fila; C17 por fila-vs-celda;
  el detector de cabeceras, por celda-vs-etiqueta. C18 declara los DOS suyos,
  que no son el mismo:

    - AMBITO DE DETECCION: CELDA. El veredicto de ausencia vive en una celda.
    - AMBITO DE DECLARACION: FILA. La rama se declara UNA vez por fila, y a
      menudo en una COLUMNA PROPIA ("Rama medida"), no junto al veredicto.

  Resolverlo al reves -- exigir la rama en la misma celda -- disparria sobre
  toda tabla bien formada que tenga columna de rama, que es justamente la
  forma CORRECTA. Es el mismo reparto que C17 adopto para la caja.

  === POR QUE ESTE CONTROL Y NO OTRO ======================================
  La causa raiz de `G58-6` quedo nombrada hoy como RAMA + EXTENSION + CAJA +
  GRAFIA. C17 cubre la caja. Un "sin fichero de licencia" que no dice sobre
  QUE RAMA se sondeo es INFALSIFICABLE: `GRIDAPPSD/CIMHub` sirve `license.md`
  en `master` y nada en `main`, y `UKGovernmentBEIS/...` tiene su rama por
  defecto en `master`. Sondear la rama equivocada produce un NO_GRANT falso
  que parece medido.

  Como C8 y C17, C18 mide NOTACION, no verdad: el corpus historico nunca
  prometio llevar esta declaracion. Su resultado se reporta como INFO y se
  APORTIONA en voz alta (deuda 9).

  Igual que C16 y C17, una CITA no es un VEREDICTO: C18 no dispara sobre prosa
  que NARRA el defecto entre guillemets.

Uso: python3 scan_p59.py [--autotest]
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "p58-fund-provenance"))
import scan_p58 as inherited  # noqa: E402  (C14..C17 intactos)

FILES = inherited.FILES
QUOTATION = inherited.QUOTATION

# ---- NUEVO en el pase 59 ---------------------------------------------------
# Un veredicto de ausencia de fichero de licencia, en cualquiera de sus formas.
ABSENCE_VERDICT = re.compile(
    r"(sin fichero(?! de codigo)|sin licencia|SIN LICENCIA|NO_GRANT|NOLIC)", re.I)
# La declaracion de rama que C18 exige, en cualquiera de sus formas aceptadas.
BRANCH_DECLARED = re.compile(
    r"(`(main|master|develop|dev|trunk|\d+\.\d+)`|rama\s+(medida|por defecto)|"
    r"sobre la rama|en la rama|--symref|default_branch)", re.I)


# Una celda que CUENTA veredictos no EMITE un veredicto: "22 de 25", "33,3 %".
COUNTING_CELL = re.compile(r"(\d+\s*de\s*\d+|\d+[.,]\d+\s*%|\d+\s*%)")


def c18_fires(line: str) -> bool:
    """True si la linea emite un veredicto de ausencia sin declarar la rama.

    AMBITO: deteccion por CELDA, declaracion por FILA (declarado arriba).

    CORRECCION DEL INSTRUMENTO, ANTES QUE EL CORPUS (deuda 9)
    ---------------------------------------------------------
    La primera version disparo 520 veces y la APORTION mostro que la inmensa
    mayoria eran del INSTRUMENTO, en dos clases:

      (a) PROSA QUE NARRA. Un parrafo que explica como se midio un `NO_GRANT`
          no es un veredicto. C17 excluia la narracion por los guillemets,
          pero la prosa sin comillas se colaba. La correccion NO es un parche:
          se SIGUE del ambito ya declarado. Si el ambito de deteccion es la
          CELDA, entonces una linea sin celdas esta FUERA DE AMBITO por
          construccion. C18 solo mira filas de tabla.

      (b) CELDAS QUE CUENTAN. `| Sin fichero de licencia | 22 de 25 |` es un
          RESUMEN, no una asercion sobre un repositorio. Es exactamente la
          clase que el pase 58 ya habia identificado en su propio C17.

    Es la misma leccion de ambito tres veces seguidas (C8 fichero-vs-fila, C17
    fila-vs-celda, C18 celda-vs-prosa) y por eso la nominacion 2 del pase 58
    pedia declararlo. Aqui se declaro ANTES de escribir el codigo y aun asi
    hubo que corregir: declarar el ambito no basta, hay que HACERLO CUMPLIR.
    """
    # (a) Fuera de ambito: sin celdas no hay veredicto de celda.
    if "|" not in line:
        return False
    # La declaracion de rama vale para TODA la fila: se declara una vez,
    # tipicamente en una columna propia.
    if BRANCH_DECLARED.search(line):
        return False
    # (b) AMBITO DE FILA, no de celda: el pase 58 dejo medido que una palabra
    # de veredicto en la PRIMERA celda puede ser una ETIQUETA DE FILA, y que
    # distinguirlas exige mirar si las celdas RESTANTES llevan dato. En
    # `| Sin fichero de licencia | 22 de 25 |` el recuento vive en OTRA celda,
    # asi que la exencion tiene que mirar la fila entera.
    if COUNTING_CELL.search(line):
        return False
    for cell in line.split("|"):
        if not ABSENCE_VERDICT.search(cell):
            continue
        if QUOTATION.search(cell):      # esta celda narra, no dictamina
            continue
        return True
    return False


def scan(root: Path, files=FILES) -> dict:
    """Barre y DEVUELVE EL RECUENTO DE FICHEROS LEIDOS (nominacion 1).

    El fallo nº1 del pase 58 fue una raiz mal resuelta: 0 disparos sobre
    ficheros inexistentes, indistinguible de un corpus limpio desde la linea
    de resumen. Aqui el recuento y los ficheros AUSENTES se devuelven y se
    imprimen siempre.
    """
    base = inherited.scan(root, files)
    out = {"heredado": base, "C18": [], "leidos": [], "ausentes": []}
    for rel in files:
        p = root / rel
        if not p.exists():
            out["ausentes"].append(rel)
            continue
        out["leidos"].append(rel)
        # TERCERA clase de disparo del instrumento, cazada en este mismo pase:
        # una ORDEN dentro de un bloque cercado lleva `|` (tuberias de shell) y
        # lleva `sin licencia` (el patron que busca), asi que parece una fila
        # de tabla y no lo es. El unico disparo de C18 dentro de las secciones
        # nuevas del pase 59 fue exactamente eso: la linea del `grep` que
        # publica la regla de recuento.
        #
        # AMBITO: esta exclusion NO es de celda ni de fila -- es ESTADO DE
        # FICHERO, porque saber si una linea esta dentro de un bloque cercado
        # exige haber leido las anteriores. Se declara aqui y se aplica en el
        # barrido, no en el predicado, que sigue siendo puro.
        in_fence = False
        for n, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
            if line.lstrip().startswith("```"):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            if c18_fires(line):
                out["C18"].append((rel, n, line.strip()[:110]))
    return out


def _autotest() -> int:
    """Controles POSITIVOS heredados + seis variantes del control nuevo."""
    cases = [
        # (linea, debe_disparar_C18)
        ("| `foo/bar` | sin fichero (7 sondas) | 0 estrellas |", True),
        ("| `foo/bar` | sin fichero (7 sondas en `main`) | 0 estrellas |", False),
        ("| `foo/bar` | `master` | sin fichero (6 sondas) | -- |", False),
        ("la sonda dijo «sin licencia» y resulto falso", False),
        ("NO_GRANT sobre la rama por defecto medida con --symref", False),
        # Los dos siguientes codificaban el ambito ANTERIOR a la correccion de
        # este mismo pase. Su INTENCION se conserva pasandolos a forma de
        # celda, que es donde el ambito declarado dice que vive un veredicto.
        ("| `x/y` | NO_GRANT: ninguna de las siete grafias respondio 200 |", True),
        ("| `x/y` | sin licencia, segun el campo de la API |", True),
        # Y estos dos FIJAN la nueva frontera en vez de dejarla implicita:
        # la misma afirmacion en PROSA esta fuera de ambito por construccion.
        ("NO_GRANT: ninguna de las siete grafias respondio 200", False),
        ("sin licencia, segun el campo de la API", False),
        # Celda que CUENTA, no que dictamina (clase (b)).
        ("| Sin fichero de licencia | 22 de 25 |", False),
        ("| Plataforma | Licencia | Rama |", False),
        ("| `a/b` | sin fichero | `develop` |", False),
        ("sin fichero de codigo ejecutable: 4 sondas a 404", False),
        ("", False),
    ]
    bad = 0
    print("--- autotest C18 (ambito: deteccion CELDA / declaracion FILA) ---")
    for line, want in cases:
        got = c18_fires(line)
        ok = "OK  " if got == want else "FALLO"
        if got != want:
            bad += 1
        print(f"  {ok} esperado={want!s:5} obtenido={got!s:5} :: {line[:70]}")
    print(f"--- autotest C18: {bad} fallos sobre {len(cases)} controles ---")
    return bad


def main() -> int:
    args = sys.argv[1:]
    if "--autotest" in args:
        return _autotest()
    root = Path(__file__).resolve().parents[3]
    res = scan(root)
    # NOMINACION 1: todo barrido publica cuantos ficheros leyo, SIEMPRE y PRIMERO.
    print(f"RAIZ RESUELTA: {root}")
    print(f"FICHEROS LEIDOS: {len(res['leidos'])} de {len(FILES)}")
    for rel in res["leidos"]:
        print(f"  leido: {rel}")
    if res["ausentes"]:
        print(f"!! FICHEROS AUSENTES ({len(res['ausentes'])}) -- la raiz puede estar mal:")
        for rel in res["ausentes"]:
            print(f"  AUSENTE: {rel}")
    if not res["leidos"]:
        print("!! 0 ficheros leidos: esto NO es un corpus limpio, es una raiz rota.")
        return 1
    print()
    tot = 0
    for rel, n, line in res["C18"]:
        print(f"C18 {rel}:{n}: {line}")
        tot += 1
    print(f"\nC18 (INFO, mide NOTACION): {tot} disparos")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
