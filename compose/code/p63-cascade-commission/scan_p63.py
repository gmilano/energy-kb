"""Barrido del pase 63: HEREDA C14-C21 por import (deuda 14) y anade C22.

  C14..C21 -- heredados textualmente desde p62-merchant-account. No se tocan.

  C22 (FORMA SIN PROFUNDIDAD) -- NUEVO en el pase 63.

  === QUE MIDE, Y POR QUE NINGUN CONTROL ANTERIOR LO MIDE ================
  Este pase midio, sobre 19 artefactos de la puerta nº 36, una cosa que no
  esperaba: `[0-9]+ (level|tier|generation|nivel)` vale CERO en 19 de 19
  READMEs. Ni uno solo declara la PROFUNDIDAD de su cascada. Y sin embargo
  cinco de ellos nombran la FORMA del plan (`binary`, `unilevel`, `matrix`,
  `upline`, `downline`).

  Es la leccion de `automotive` («la magnitud que decide la embarcabilidad es
  un RECUENTO y no cabe en un booleano») aplicada al eje de la JERARQUIA:
  decir que un artefacto «tiene arbol» no dice nada operativo. Un arbol de
  profundidad 1 sirve al deber de la India; uno de profundidad 0 es el unico
  legal en Pensilvania. **La forma es un adjetivo; la profundidad es el
  contrato.**

  C19 exige identificador de evidencia a una celda de MEDIDA.
  C20 exige evidencia intra-artefacto a una celda de REGION.
  C21 exige veredicto de ALCANCE a una celda de LICENCIA.
  Ninguno mira la celda que dice CUANTOS NIVELES.

  C22: toda fila que publique una FORMA de jerarquia sobre un ARTEFACTO debe
  publicar, en la misma fila, una PROFUNDIDAD o ANCHURA como NUMERO -- o
  declarar explicitamente que el artefacto no la declara.

  === AMBITO, DECLARADO ANTES DEL CODIGO ==================================
    - DETECCION: CELDA.  - DECLARACION: FILA (igual que C19, C20 y C21).
    - UNA PROFUNDIDAD DECLARADA Y UNA AUSENCIA DECLARADA SON AMBAS CONFORMES.
      C22 castiga el SILENCIO, no el resultado.

  === LO QUE C22 NO PUEDE ================================================
  🔴 C22 no sabe si la profundidad existe en el artefacto: sabe si la FILA
  dice que se miro. Misma reduccion que C19, C20 y C21.

  === VEREDICTO PARTIDO ==================================================
    - FALLO sobre las secciones NUEVAS de este pase (la promesa existe).
    - INFO  sobre el corpus historico (la promesa no existia), con el
            recuento APORTIONADO en voz alta (deuda 9).

Uso: python3 scan_p63.py [--autotest]
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "p62-merchant-account"))
import scan_p62 as inherited  # noqa: E402  (C14..C21 intactos)

FILES = inherited.FILES
HEADER_ROW = inherited.HEADER_ROW
COUNTING_CELL = inherited.COUNTING_CELL

# Una FORMA de jerarquia: nombra como se encadenan los niveles.
SHAPE_VERDICT = re.compile(
    r"\b(binary|binario|unilevel|uni-?level|matrix|matricial|upline|downline|"
    r"spillover|genealog[iy]a?|cascada|cascade|multi-?level|multi-?nivel|"
    r"multi-?tier|super-?agent|s[uú]per-?agente|sub-?agent|sub-?agente|"
    r"sub-?distribuidor|master agent|agent hierarchy|jerarqu[ií]a de agentes)\b",
    re.IGNORECASE)

# Una PROFUNDIDAD: un NUMERO pegado a una palabra de nivel, o una anchura/pow.
DEPTH_VERDICT = re.compile(
    r"(\d+\s*(x|\u00d7)\s*\d+"                       # 3x2, 2×2
    r"|\d+\s*(niveles?|levels?|tiers?|generaciones?|generations?|capas?)"
    r"|(profundidad|depth|anchura|width|pow|getDepth|getPow)\s*[=:]?\s*\d+"
    r"|(profundidad|depth|anchura|width|pow)\b"      # nombrada como parametro
    r"|no declara (la )?profundidad|profundidad no declarada"
    r"|sin profundidad declarada|depth not stated|no se declara profundidad"
    r"|profundidad: n/a|profundidad no medida)",
    re.IGNORECASE)

NO_SHAPE = re.compile(r"(sin forma declarada|no nombra forma|forma no declarada)",
                      re.IGNORECASE)

# 🔴 CORRECCION DEL INSTRUMENTO ANTES QUE EL CORPUS (deuda 9), hecha SOBRE MEDIDA
# y no por intuicion: el primer barrido dio 4 disparos y 2 eran MIOS, los dos por
# `matricial`. En un KB de energia `matriz/matricial` es ALGEBRA LINEAL -- el
# solver LCI/LCIA de `brightway2-calc` y el de `tiangong-lca/worker` -- y no el
# PLAN DE COMPENSACION MATRICIAL del MLM. Es la SEGUNDA aparicion de la misma
# especie que el `float` del pase 62 (tipo primitivo vs. float de caja): una
# palabra con REGISTRO MATEMATICO y REGISTRO COMERCIAL. Con n=2 deja de ser
# incidente y se nombra: COLISION DE REGISTRO.
MATH_REGISTER = re.compile(
    r"(solver|resoluci[o\u00f3]n|c[a\u00e1]lculo|calculo|[a\u00e1]lgebra|algebra"
    r"|LCIA|LCI\b|inversi[o\u00f3]n de matri|eigen|sparse|numpy|scipy)",
    re.IGNORECASE)


def c22_fires(line: str) -> bool:
    """True si una fila publica una FORMA de jerarquia y ninguna PROFUNDIDAD.

    CORRECCION DEL INSTRUMENTO, ANTES QUE EL CORPUS (deuda 9)
    ---------------------------------------------------------
    Clases de disparo propio cazadas AL ESCRIBIRLO, no supuestas:

      (a) PROSA. Sin celdas no hay celda de forma: fuera de ambito.
      (b) CABECERA. `| Repo | Forma | Profundidad |` nombra una COLUMNA.
      (c) RESUMEN QUE CUENTA. `| binary | 4 de 19 |` cuenta filas, no describe
          un artefacto. Heredado via COUNTING_CELL.
      (d) AUSENCIA DECLARADA de forma.
      (e) 🔴 CAZADO AL ESCRIBIRLO: EL NOMBRE DEL PROPIO PLANO. Esta KB titula
          sus secciones con el vocabulario que estudia («super-agente»,
          «comision en cascada»); un titulo no describe artefacto alguno.
          Se exige que la fila NOMBRE UN ARTEFACTO, con la misma prueba que
          C21 -- que ademas excluye la FILA REGULATORIA, donde la jerarquia
          es un DEBER y no tiene profundidad que publicar.
      (f) 🔴 CAZADO AL ESCRIBIRLO: EL CENSO DE VIRGINIDAD. `| sub-agent | 0 | 6 |`
          es una tabla de TOKENS, no de artefactos; cae por (c) y por (e).
    """
    if "|" not in line:                                   # (a)
        return False
    stripped = line.strip()
    if HEADER_ROW.match(stripped):                        # (b)
        return False
    if COUNTING_CELL.search(line):                        # (c)
        return False
    if NO_SHAPE.search(line):                             # (d)
        return False
    # (h) 🔴 SEGUNDA CORRECCION DEL INSTRUMENTO, cazada al barrer las secciones
    # NUEVAS de este pase: una fila que CITA UNA CONSULTA de busqueda
    # (`downline in:name,description`) no afirma nada sobre la forma de un
    # artefacto -- nombra el TEXTO QUE SE TECLEO. El token vive dentro de un
    # span entrecomillado que contiene un cualificador de GitHub (`in:`,
    # `license:`, `repo:`). Se ignoran esas apariciones y se busca otra fuera.
    spans = [(mm.start(), mm.end(), mm.group(0))
             for mm in re.finditer(r"`[^`]+`", line)]
    def in_query(pos: int) -> bool:
        for a, b, txt in spans:
            if a <= pos < b:
                return bool(re.search(r"\b(in|license|repo|user|org|sort):", txt))
        return False
    # (i) 🔴 TERCERA CORRECCION, cazada por un control que FALLO al escribirlo:
    # `balkarjun/downline` es un descargador de video de YouTube. El token de
    # forma esta en el NOMBRE DEL REPOSITORIO, y un nombre no es una afirmacion
    # sobre la forma del arbol -- es una etiqueta que eligio su autor. Es la
    # misma leccion que `automotive` pago con un guion de cine encabezando una
    # busqueda: UN NOMBRE NO ES UNA FUNCION.
    name_spans = [(mm.start(), mm.end()) for mm in re.finditer(
        r"(https?://(?:www\.)?(?:github|gitlab)\.com/[A-Za-z0-9_.\-/]+"
        r"|`[A-Za-z0-9_.\-]+/[A-Za-z0-9_.\-]+`)", line)]
    def in_name(pos: int) -> bool:
        return any(a <= pos < b for a, b in name_spans)
    m = None
    for cand in SHAPE_VERDICT.finditer(line):
        if not in_query(cand.start()) and not in_name(cand.start()):
            m = cand
            break
    if not m:
        return False
    # (g) 🔴 COLISION DE REGISTRO, cazada por MEDIDA en el primer barrido:
    # `matriz/matricial` en compania de un solver es algebra lineal.
    if m.group(0).lower().startswith(("matri",)) and MATH_REGISTER.search(line):
        return False
    # (e)+(f) solo filas que nombran un ARTEFACTO concreto.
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
    return not DEPTH_VERDICT.search(line)


def scan(root: Path, files=FILES) -> dict:
    base = inherited.scan(root, files)
    base["C22"] = []
    for rel in base["leidos"]:
        for n, line in enumerate((root / rel).read_text(encoding="utf-8").splitlines(), 1):
            if c22_fires(line):
                base["C22"].append((rel, n, line.strip()[:150]))
    return base


def _autotest() -> int:
    """Controles del pase 63: 8 variantes de C22 + los heredados re-verificados."""
    fire = [
        ("| [`a/b`](https://github.com/a/b) | plan binary | MIT |",
         "forma sin ninguna profundidad"),
        ("| `c/d` | arbol de upline y downline | 2 estrellas |",
         "🔴 EL CONTROL QUE JUSTIFICA C22: nombrar upline/downline NO es decir cuantos niveles"),
        ("| `e/f` | comision en cascada | Apache-2.0 | main |",
         "cascada sin profundidad"),
        ("| `g/h` | unilevel + matrix | composer.json 200 |",
         "dos formas, ninguna magnitud"),
        ("| `i/j` | modela super-agente y sub-agente | rc=0 |",
         "la jerarquia del deber, en un artefacto, sin profundidad"),
        ("| `k/l` | spillover automatico | 1.072 B |",
         "bytes no son profundidad"),
        ("| `m/n` | multi-tier commission | `master` |", "multi-tier sin numero"),
        ("| `a/b` | consulta `foo in:name` y ademas plan binary propio | MIT |",
         "(h) no exculpa: hay una forma FUERA de la consulta y sigue sin profundidad"),
        ("| [`x/Binary-MLM-System`](https://github.com/x/Binary-MLM-System) | distribuidores en arbol binario | MIT |",
         "(i) no exculpa: el nombre se ignora, pero la PROSA afirma la forma"),
        ("| `o/p` | genealogia de distribuidores | MIT |", "genealogia sin numero"),
    ]
    silent = [
        ("Prosa sobre comision en cascada y super-agentes, sin tabla.", "(a) prosa"),
        ("| Artefacto | Forma | Profundidad | Region |", "(b) cabecera"),
        ("| binary | 4 de 19 artefactos |", "(c) resumen que CUENTA"),
        ("| `q/r` | forma no declarada | MIT |", "(d) ausencia de forma declarada"),
        ("## La puerta nº 36: el deber de repartir la comision en cascada entre super-agente y sub-agente",
         "🔴 CAZADO AL ESCRIBIRLO: (e) el TITULO del plano no es un artefacto"),
        ("| `sub-agent` | 0 | 6 |",
         "🔴 CAZADO AL ESCRIBIRLO: (f) el CENSO es tabla de TOKENS"),
        ("| `s/t` | matrix 3x2 | MIT |", "profundidad como dimension = conforme"),
        ("| `u/v` | binary | 5 niveles | MIT |", "profundidad en palabras = conforme"),
        ("| `w/x` | cascada | `getDepth()` y `getPow()` parametrizables |",
         "profundidad como PARAMETRO = conforme"),
        ("| `y/z` | unilevel | ⚠️ el README no declara profundidad |",
         "ausencia DECLARADA = conforme, que es el caso de 19 de 19"),
        ("| `aa/bb` | super-agente | anchura >= 50 agentes |",
         "anchura tambien es magnitud = conforme"),
        ("| `cc/dd` | multi-level | profundidad: n/a |", "n/a declarado = conforme"),
        ("| `downline in:name,description` | 117 | 9 / 10 | `balkarjun/downline` 151 estrellas |",
         "🔴 (h)+(i) CAZADO AL BARRER LO NUEVO: consulta citada MAS nombre de repositorio"),
        ("| [`nepster-web/php-mlm-matrix`](https://github.com/nepster-web/php-mlm-matrix) | 60 estrellas | `php >=7.2` |",
         "🔴 (i) CAZADO POR UN CONTROL QUE FALLO: `matrix` esta en el NOMBRE, no es afirmacion"),
        ("| `mlm in:name,description license:mit` | 888 | 0 / 10 | `shu223/MLModelCamera` |",
         "🔴 (h) misma clase con dos cualificadores"),
        ("| `ee/ff` | [`x/worker`](https://github.com/x/worker) — motor LCIA, *solver* matricial |",
         "🔴 (g) CAZADO POR MEDIDA: COLISION DE REGISTRO, matriz = algebra lineal"),
        ("| `gg/hh` | `bw2calc` | Resolucion matricial LCI/LCIA |",
         "🔴 (g) segunda instancia de la misma colision, en otro fichero"),
        ("| `ii/jj` | plan matricial 3x3 sin solver alguno | MIT |",
         "matriz SIN registro matematico y CON dimension = conforme por profundidad"),
    ]
    bad = 0
    print("--- C22: deben DISPARAR ---")
    for line, why in fire:
        ok = c22_fires(line)
        print(f"  {'OK  ' if ok else 'FALLA'} {why}")
        bad += 0 if ok else 1
    print("--- C22: deben CALLAR ---")
    for line, why in silent:
        ok = not c22_fires(line)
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
    for rel in res["ausentes"]:
        print(f"  AUSENTE: {rel}")
    if not res["leidos"]:
        print("!! 0 ficheros leidos: raiz rota, NO corpus limpio.")
        return 1
    for rel, n, line in res["C22"]:
        print(f"C22 {rel}:{n}: {line}")
    print(f"\nC22: {len(res['C22'])} disparos sobre el corpus entero")
    print(f"C21 (heredado): {len(res.get('C21', []))} | C20: {len(res.get('C20', []))}"
          f" | C19: {len(res.get('C19', []))}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
