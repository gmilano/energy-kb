"""Barrido del pase 64: HEREDA C14-C22 por import (deuda 14) y anade C23.

  C14..C22 -- heredados textualmente desde p63-cascade-commission. No se tocan.

  C23 (TOKEN SIN REGISTRO) -- NUEVO en el pase 64.

  === QUE MIDE, Y POR QUE NINGUN CONTROL ANTERIOR LO MIDE ================
  El censo de virginidad de este pase, corrido ANTES de sellar el sobre,
  midio `liveness` = 41 apariciones en el arbol pre-nominacion. Ninguna de
  las 41 es de identidad: en esta KB `liveness` significa «el nombre resuelve
  por git ls-remote» (deuda 7). En el plano de la puerta nº 37 significaria
  «prueba de vida del agente ante la camara». Son dos REGISTROS del mismo
  token, y el corpus no los distingue.

  Es la TERCERA instancia de la COLISION DE REGISTRO que esta KB ya habia
  nombrado como especie (`matriz` = algebra lineal / plan de compensacion;
  `float` = tipo primitivo / float de caja) -- y la PRIMERA que colisiona con
  el VOCABULARIO METODOLOGICO DE LA PROPIA KB y no con un dominio ajeno.

  Y hubo una CUARTA, medida en este pase contra el propio instrumento: al
  buscar `licen[cs]e` en el README de `FaceOnLive/IDV-Agent` para resolver su
  concesion, los aciertos fueron **permisos de conducir** -- los documentos
  que el artefacto LEE. En un plano de verificacion de identidad, la palabra
  con la que se sonda una licencia es tambien el objeto que el plano procesa.
  🔴 La colision no le toco al corpus: le toco a la SONDA.

  C19 exige identificador de evidencia a una celda de MEDIDA.
  C20 exige evidencia intra-artefacto a una celda de REGION.
  C21 exige veredicto de ALCANCE a una celda de LICENCIA.
  C22 exige PROFUNDIDAD como numero a una celda de FORMA.
  Ninguno pregunta EN QUE ACEPCION esta escrito el token que mide.

  C23: toda linea que escriba un token de REGISTRO AMBIGUO en contexto de
  MEDIDA debe calificar el registro en la MISMA linea -- o declarar que el
  registro no se determino.

  === POR QUE EL CONTROL SE ESCRIBE SOBRE EL REGISTRO Y NO SOBRE EL TOKEN ==
  El sobre de este pase (`P11`) sello la cifra ANTES de escribir el control:
  si C23 se engancha al TOKEN DESNUDO dispara 43 veces -- el recuento ya
  medido en HEAD -- y las 43 son falsos positivos, porque las 43 son el
  registro metodologico legitimo de esta KB. Enganchado al REGISTRO, el
  volumen cae a la cola. Es la nominacion nº 3 del pase 63 pagada con una
  cifra conocida de antemano: EL VOLUMEN DE UN CONTROL NUEVO ESTA ACOTADO
  POR LA FRECUENCIA DEL TOKEN SOBRE EL QUE ENGANCHA.

  === AMBITO, DECLARADO ANTES DEL CODIGO ==================================
    - DETECCION: LINEA.  - DECLARACION: LINEA.
    - UN REGISTRO DECLARADO Y UN «REGISTRO NO DETERMINADO» SON AMBOS
      CONFORMES. C23 castiga el SILENCIO, no la acepcion.
    - Las lineas que SON la definicion del propio control estan exentas:
      declarar el problema no es cometerlo (exencion de meta-mencion).

  === LO QUE C23 NO PUEDE ================================================
  🔴 C23 no sabe en que acepcion esta escrito el token: sabe si la linea
  DICE en cual. Misma reduccion que C19..C22.
  🔴 C23 no detecta un registro MAL declarado. Un `liveness(repo)` puesto
  sobre una prueba biometrica le parece conforme.

Uso: python3 agent_attestation.py [--autotest]
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "p63-cascade-commission"))
import scan_p63 as inherited  # noqa: E402  (C14..C22 intactos)

FILES = inherited.FILES

# Tokens cuyo registro esta MEDIDO como ambiguo en este corpus.
AMBIGUOUS = {
    "liveness":    r"\bliveness\b",
    "attestation": r"\battestation\b",
    "dormancy":    r"\bdormancy\b",
}

# Calificadores que RESUELVEN el registro en la misma linea.
QUALIFIED = re.compile(
    r"\(repo\)|\(persona\)|\(suministro\)|\(TPM\)|\(semilla\)|\(IA\)|\(bancario\)"
    r"|ls-remote|refs>=1|refs≥1"
    r"|registro no determinado|registro sin determinar"
    r"|biom[eé]tric|prueba de vida|cadena de suministro|supply.chain|in-toto|SLSA"
    r"|Argo|Minecraft|bot[aá]nic|semilla|agente de IA|agent[e]? bancario",
    re.IGNORECASE,
)

# Contexto de MEDIDA: la linea afirma algo medido sobre el token.
MEASURING = re.compile(
    r"\d|\bcero\b|\bninguno\b|\btotal_count\b|\bmide\b|\bmedid[oa]\b|\|", re.IGNORECASE
)

# Meta-mencion: la linea DEFINE el control o la especie, no la comete.
META = re.compile(
    r"C23|COLISI[OÓ]N DE REGISTRO|token de REGISTRO AMBIGUO|registro ambiguo"
    r"|AMBIGUOUS|QUALIFIED|dos REGISTROS|dos registros",
    re.IGNORECASE,
)


# Un token dentro de un IDENTIFICADOR entre comillas invertidas (`agent-dormancy-clock`,
# `p64-agent-attestation`, `anoncreds-rs`) es un NOMBRE, no una medida del token. Se poda
# antes de evaluar. Refinamiento anadido DESPUES de que la puerta disparase sobre el
# nombre del propio instrumento de este pase: el control media su propio titulo.
IDENTIFIER = re.compile(r"`[^`]*[-_/][^`]*`")


def c23_fires(line: str) -> bool:
    """True si la linea escribe un token ambiguo medido y NO califica el registro.

    🔴 La poda de identificadores se aplica SOLO a la deteccion del token, NUNCA a la
    comprobacion del calificador: la primera version podaba la linea entera y con ello
    borraba calificadores que viven DENTRO de comillas invertidas (`git ls-remote`),
    con lo que el recuento SUBIO de 12 a 23. El defecto lo destapo la propia puerta.
    """
    naked = IDENTIFIER.sub("`id`", line)   # para DETECTAR el token
    if META.search(line):
        return False
    if not any(re.search(p, naked, re.IGNORECASE) for p in AMBIGUOUS.values()):
        return False
    if not MEASURING.search(naked):
        return False
    return not QUALIFIED.search(line)      # el CALIFICADOR se busca en la linea ENTERA


def scan(root: Path, files=FILES) -> dict:
    res = inherited.scan(root, files)
    res["C23"] = []
    for rel in res["leidos"]:
        p = root / rel
        for n, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
            if c23_fires(line):
                res["C23"].append((rel, n, line.strip()[:140]))
    return res


def _autotest() -> int:
    fire = [
        ("liveness: 43 apariciones en el corpus",
         "token ambiguo + cifra, sin registro"),
        ("| attestation | 8.927 resultados |",
         "celda con recuento y sin acepcion"),
        ("dormancy devolvio 1.436 repositorios",
         "recuento sin registro"),
    ]
    silent = [
        ("liveness(repo) por ls-remote: refs>=1 en 16 de 16",
         "registro declarado con parentesis y canal"),
        ("liveness(persona): prueba de vida biometrica, 0 artefactos",
         "registro declarado persona"),
        ("attestation = cadena de suministro (in-toto, SLSA), 8.927",
         "acepcion nombrada en la linea"),
        ("dormancy: Argo CD y un mod de Minecraft, 1.436",
         "acepcion nombrada"),
        ("liveness: registro no determinado en esta fila",
         "ausencia declarada = conforme"),
        ("C23 engancha sobre liveness, medido en 43",
         "meta-mencion exenta"),
        ("el liveness del agente",
         "sin contexto de medida: C23 no opina"),
    ]
    bad = 0
    print("== C23 autotest ==")
    for line, why in fire:
        ok = c23_fires(line)
        print(f"  {'OK  ' if ok else 'FALLA'} FIRE   {why}")
        bad += 0 if ok else 1
    for line, why in silent:
        ok = not c23_fires(line)
        print(f"  {'OK  ' if ok else 'FALLA'} SILENT {why}")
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
    if not res["leidos"]:
        print("!! 0 ficheros leidos: raiz rota, NO corpus limpio.")
        return 1
    for rel, n, line in res["C23"]:
        print(f"C23 {rel}:{n}: {line}")
    print(f"\nC23: {len(res['C23'])} disparos sobre el corpus entero")
    print(f"C22 (heredado): {len(res.get('C22', []))}"
          f" | C21: {len(res.get('C21', []))} | C20: {len(res.get('C20', []))}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
