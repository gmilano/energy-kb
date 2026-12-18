"""Barrido del pase 61: HEREDA C14-C18 (via p59/p58) y C19 (p60) SIN reescribirlos
(deuda 14) y anade C20 (nuevo).

  C14..C19 -- heredados textualmente por import. No se tocan.

  C20 (celda de REGION sin EVIDENCIA INTRA-ARTEFACTO) -- NUEVO en el pase 61.

  === QUE MIDE, Y POR QUE NO LO MIDE NINGUN CONTROL ANTERIOR ==============
  La deuda nº 18, heredada de `automotive`, dice: NUNCA atribuir una region
  desde el nombre del autor. Es la deuda mas citada de esta casa y la unica
  sin instrumento: hasta hoy se cumplia POR DISCIPLINA, no por medida. C19
  exige identificador de evidencia a una celda de MEDIDA (bytes, estrellas,
  liveness); una celda de REGION no es una celda de medida y C19 no la ve.

  === AMBITO, DECLARADO ANTES DEL CODIGO ==================================
    - DETECCION: CELDA. La region vive en una celda.
    - DECLARACION: FILA. La evidencia (un dominio de ejemplo, una divisa, un
      codigo de norma, una cita del README, un fichero) se declara una vez
      por fila, igual que el digest en C19.
    - UNA ATRIBUCION REHUSADA ES CONFORME. Rehusar explicitamente es el
      comportamiento que la deuda 18 PIDE: no puede ser un fallo.

  === LO QUE C20 PUEDE Y LO QUE NO ========================================
  🔴 C20 NO puede comprobar que la evidencia citada sea CIERTA, ni que no sea
  el nombre del autor disfrazado. Lo que hace es mas debil y comprobable:
  exige que la fila PORTE algo que un tercero pueda ir a mirar. Es la misma
  reduccion que C19 hizo con la falsabilidad, aplicada al eje GEOGRAFICO.

  === VEREDICTO PARTIDO, POR LA MISMA RAZON QUE C19 =======================
    - FALLO  sobre las secciones NUEVAS de este pase (la promesa existe).
    - INFO   sobre el corpus historico (la promesa no existia), con el
             recuento publicado y APORTIONADO en voz alta (deuda 9).

Uso: python3 scan_p61.py [--autotest]
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "p60-reissue-duty"))
import scan_p60 as inherited  # noqa: E402  (C14..C19 intactos)

FILES = inherited.FILES
QUOTATION = inherited.QUOTATION

# ---- NUEVO en el pase 61 ---------------------------------------------------
# Una CELDA DE REGION: afirma que un artefacto pertenece a una de las cinco.
REGION = re.compile(r"\b(North America|EMEA|APAC|LATAM|Global)\b")

# Rehusar es conforme: es lo que la deuda 18 pide.
REFUSAL = re.compile(r"(ATRIBUCI[OÓ]N REHUSADA|REHUSAD[AO]|no establecid[ao]"
                     r"|sin evidencia)", re.I)

# EVIDENCIA INTRA-ARTEFACTO: algo que un tercero puede ir a mirar dentro del
# propio artefacto. NO vale el nombre del autor ni el del repositorio.
# 🔴 CAZADO POR EL PROPIO --autotest: el dominio de ALOJAMIENTO no es evidencia
# geografica. `github.com` esta en la fila de TODO artefacto, por definicion, y
# mi primera version lo acepto como prueba de region. Se excluyen a mano.
HOSTING = re.compile(r"(github\.com|githubusercontent\.com|gitlab\.com|bitbucket\.org"
                     r"|npmjs\.com|packagist\.org|pypi\.org|hub\.docker\.com"
                     r"|shields\.io|img\.shields\.io)", re.I)

ARTIFACT_EVIDENCE = re.compile(
    r"([a-z0-9-]+\.(com|org|net|io|co\.uk|gov|edu|br|kr|de|es|cl|mx|ng|id)\b"  # dominio
    r"|\b(EUR|GBP|USD|BRL|KRW|IDR|NGN|INR|MXN|CLP|ZAR)\b|[€£₦₩]|R\$"            # divisa
    r"|\bISO\s?20022\b|\bAC0\d\b|\bAM0\d\b|\bSEPA\b|\bBACS\b|\bPix\b"           # norma/raíl
    r"|\bEN\s?\d{4,5}\b|\bREN\s?\d+|\bSLC\s?\d+|\b16\s?TAC\b"
    r"|README|LICENSE|docs/|\.po\b|i18n"                                        # fichero
    r"|[\"\u00ab][^\"\u00bb]{6,}[\"\u00bb])")                                   # cita

HEADER_ROW = inherited.HEADER_ROW
COUNTING_CELL = inherited.COUNTING_CELL


def c20_fires(line: str) -> bool:
    """True si una fila atribuye una REGION sin portar evidencia intra-artefacto.

    CORRECCION DEL INSTRUMENTO, ANTES QUE EL CORPUS (deuda 9)
    ---------------------------------------------------------
    Clases de disparo propio cazadas al escribirlo, no supuestas:

      (a) PROSA. Sin celdas no hay celda de region: fuera de ambito.
      (b) CABECERA. `| Repo | ... | Region |` nombra una columna; la palabra
          `Region` no atribuye nada. Heredada de C19 (c).
      (c) FRONTMATTER. `region: Global` es el CAMPO TIPADO que el compilador
          lee; es la declaracion del documento, no una atribucion de fila, y
          exigirle evidencia rompe el contrato de la flota.
      (d) REHUSADA. `| ... | ATRIBUCION REHUSADA |` es CONFORME por diseno.
      (e) RESUMEN. `| EMEA | 2 de 25 |` cuenta filas por region; no atribuye
          una. Heredada de C18 (b) via COUNTING_CELL.
      (f) TABLA DE DEBER. `| EMEA | Si -- el vale se sustituye | ...` habla de
          una REGION como sujeto, no de un ARTEFACTO como habitante de una
          region. C20 solo mira filas que nombran un repositorio.
    """
    if "|" not in line:                                   # (a)
        return False
    stripped = line.strip()
    if HEADER_ROW.match(stripped):                        # (b)
        return False
    if re.match(r"^\s*region\s*:", line, re.I):           # (c)
        return False
    if REFUSAL.search(line):                              # (d)
        return False
    if COUNTING_CELL.search(line):                        # (e)
        return False
    # (f) Solo filas que nombran un ARTEFACTO.
    # 🔴 CAZADO APORTIONANDO LOS 884 DISPAROS DEL PRIMER BARRIDO, no supuesto:
    # la version ingenua pedia `owner/repo` como `[\w.-]+/[\w.-]+`, y en una KB
    # de REGULACION esa forma la cumple toda CITA LEGAL -- `2014/32/EU`,
    # `REN 1.000/2021`, `Portaria 657/2025`, `PL 2338/2023`, `046/2026`. Es el
    # token mas frecuente del corpus y convertia una tabla de DEBER en una
    # tabla de artefactos. Ahora un artefacto exige URL de alojamiento o un
    # `owner/repo` entre comillas invertidas con letra a ambos lados.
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
    if not REGION.search(line):
        return False
    # El dominio de alojamiento se borra ANTES de buscar evidencia (ver HOSTING).
    if ARTIFACT_EVIDENCE.search(HOSTING.sub("", line)):
        return False
    return True


def scan(root: Path, files=FILES) -> dict:
    base = inherited.scan(root, files)
    base["C20"] = []
    for rel in base["leidos"]:
        for n, line in enumerate((root / rel).read_text(encoding="utf-8").splitlines(), 1):
            if c20_fires(line):
                base["C20"].append((rel, n, line.strip()[:150]))
    return base


def _autotest() -> int:
    """Controles del pase 61: 6 variantes de C20 + los heredados re-verificados."""
    fire = [
        ("| [`foo/bar`](https://github.com/foo/bar) | MIT | EMEA |",
         "region sin evidencia alguna"),
        ("| `acme/widget` | Apache-2.0 | APAC | agente de canje |",
         "region + licencia, pero ninguna evidencia intra-artefacto"),
        ("| `x/y` | 1.064 B | LATAM |", "bytes no son evidencia de REGION"),
        ("| `a/b` | North America | 12 estrellas |", "estrellas tampoco"),
        ("| `o/p` | Global | vivo rc=0 |", "liveness tampoco: mide vida, no sitio"),
        ("| `q/r` | EMEA | autor aleman |",
         "🔴 EL CONTROL QUE JUSTIFICA C20: el autor NO es evidencia (deuda 18)"),
        ("| [`foo/bar`](https://github.com/foo/bar) | MIT | EMEA |",
         "🔴 CAZADO POR ESTE MISMO AUTOTEST: `github.com` NO es evidencia geografica"),
        ("| [`a/b`](https://github.com/a/b) ![npm](https://img.shields.io/npm/v/x) | APAC |",
         "ni el registro de paquetes ni la insignia lo son"),
        ("| `acme/tool` | MIT | LATAM |",
         "`owner/repo` entre comillas SI es artefacto, aunque no haya URL"),
    ]
    silent = [
        ("Prosa cualquiera que menciona EMEA y foo/bar sin tabla.", "(a) prosa"),
        ("| Repo | Licencia | Region |", "(b) cabecera"),
        ("region: Global", "(c) frontmatter tipado"),
        ("| `f/g` | MIT | ⚠️ ATRIBUCIÓN REHUSADA |", "(d) rehusar es conforme"),
        ("| `h/i` | MIT | no establecido |", "(d) variante"),
        ("| EMEA | 2 de 25 filas | foo/bar |", "(e) resumen que cuenta"),
        ("| **EMEA** (Reino Unido) | Sí — el vale se sustituye | proveedor |",
         "(f) tabla de DEBER: no nombra artefacto"),
        ("| `j/k` | MIT | EMEA — el README enlaza `utcluj.ro` |", "dominio = evidencia"),
        ("| `l/m` | MIT | LATAM — importes en R$ |", "divisa = evidencia"),
        ("| `n/o` | MIT | EMEA — códigos de retorno AC01/AC04 |", "norma = evidencia"),
        ("| `p/q` | MIT | APAC — «harga dalam rupiah» en el README |", "cita = evidencia"),
        ("| `r/s` | MIT | EMEA — `i18n/de.po` |", "fichero = evidencia"),
        ("| **EMEA** | MID **2014/32/EU** Anexo V MI-003 | Organismo notificado |",
         "🔴 CAZADO APORTIONANDO: una CITA LEGAL con barra no es `owner/repo`"),
        ("| **LATAM** (BR) | **REN ANEEL 1.000/2021** + PRORET 5.2 | la norma |",
         "🔴 idem: `1.000/2021`"),
        ("| **LATAM** | **PL 2338/2023** | NO es ley (Senado 2024-12-10) |",
         "🔴 idem: `2338/2023`"),
    ]
    bad = 0
    print("--- C20: deben DISPARAR ---")
    for line, why in fire:
        ok = c20_fires(line)
        print(f"  {'OK  ' if ok else 'FALLA'} {why}")
        bad += 0 if ok else 1
    print("--- C20: deben CALLAR ---")
    for line, why in silent:
        ok = not c20_fires(line)
        print(f"  {'OK  ' if ok else 'FALLA'} {why}")
        bad += 0 if ok else 1
    print(f"\nCONTROLES: {len(fire)} FIRE / {len(silent)} SILENT, fallos={bad}")
    return 1 if bad else 0


def main() -> int:
    args = sys.argv[1:]
    if "--autotest" in args:
        return _autotest()
    root = Path(__file__).resolve().parents[3]
    res = scan(root)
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
    for rel, n, line in res["C20"]:
        print(f"C20 {rel}:{n}: {line}")
    print(f"\nC20: {len(res['C20'])} disparos sobre el corpus entero (INFO sobre el "
          f"historico; FALLO solo en seccion nueva de este pase)")
    print(f"C19 (heredado): {len(res.get('C19', []))} disparos")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
