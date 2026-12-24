"""p68 — La puerta de INDEPENDENCIA DE CANALES.

Corrige la `Receta 259` del `pase 67`, que asumia que `search/code` CONTIENE a
`search/repositories` ("afirma «no existe» solo con cero en los DOS canales").
Este pase midio el contraejemplo: `desligamento_agente` da repos=1 y code=0.
Los dos canales NO estan anidados en ninguna direccion: cada uno indexa un
universo distinto (uno la AUTODESCRIPCION, otro el CONTENIDO de la rama por
defecto, y `code` ademas excluye repos por tamano, forks y popularidad).

Consecuencia operativa: `code == 0` NO es prueba de ausencia, igual que
`repos == 0` no lo era. La unica afirmacion de ausencia sostenible es la que
cae a cero en los dos canales, Y AUN ESA es un suelo, no un censo.
"""

UMBRAL_AUDITABLE = 1000  # 67-L6: por encima de mil filas nadie las lee

UNMEASURED = "UNMEASURED"
UNAUDITABLE = "UNAUDITABLE"
ABSENT_BOTH = "ABSENT_BOTH"
RECOVERED_BY_CODE = "RECOVERED_BY_CODE"
RECOVERED_BY_NAME = "RECOVERED_BY_NAME"
PRESENT_BOTH = "PRESENT_BOTH"


def classify(repos, code, umbral=UMBRAL_AUDITABLE):
    """Clasifica un token por sus dos conteos. `None` = no medido, no cero."""
    if repos is None or code is None:
        return UNMEASURED
    if repos < 0 or code < 0:
        raise ValueError("un conteo no puede ser negativo")
    if code > umbral:
        # 67-L6: la senal existe pero es inservible porque no se puede auditar.
        return UNAUDITABLE
    if repos == 0 and code == 0:
        return ABSENT_BOTH
    if repos == 0 and code > 0:
        return RECOVERED_BY_CODE
    if repos > 0 and code == 0:
        return RECOVERED_BY_NAME
    return PRESENT_BOTH


def absence_is_sound(repos, code, umbral=UMBRAL_AUDITABLE):
    """Unico veredicto con el que esta KB puede escribir «no existe en abierto»."""
    return classify(repos, code, umbral) == ABSENT_BOTH


def code_zero_implies_absence():
    """Devuelve (False, contraejemplo). Es la correccion de la `Receta 259`."""
    return False, {
        "token": "desligamento_agente",
        "repos": 1,
        "code": 0,
        "repo": "fabianacrr/AgenteDesligamento",
        "medido": "2026-12-24, pase 68",
    }


def containment(filas):
    """Que AFIRMACION DE CONTENCION sobrevive al corpus.

    Son DOS afirmaciones distintas y el `pase 67` solo hizo una de ellas:
      - `code_contains_repos`: lo que `repos` ve, `code` tambien. La rompe una
        fila con repos>0 y code==0.
      - `repos_contains_code`: lo que `code` ve, `repos` tambien. La rompe una
        fila con repos==0 y code>0.
    Conflarlas fue el defecto que esta misma puerta atrapo en el texto del
    pase 68 antes de publicarlo.
    """
    code_sup = all(not (r > 0 and c == 0) for r, c in filas)
    repos_sup = all(not (r == 0 and c > 0) for r, c in filas)
    return {"code_contains_repos": code_sup, "repos_contains_code": repos_sup}


def channels_are_nested(filas):
    """True si SOBREVIVE alguna de las dos contenciones. False = independientes:
    ningun canal contiene al otro y ningun cero de ninguno prueba ausencia."""
    c = containment(filas)
    return c["code_contains_repos"] or c["repos_contains_code"]


def recovery_rate(filas):
    """Tasa de recuperacion AUDITABLE: de los tokens con repos==0, cuantos da
    `code` por debajo del umbral. Un token que vuelve con 19.840 filas NO se
    cuenta como recuperado: volver ilegible no es volver."""
    ceros = [(r, c) for r, c in filas if r == 0]
    if not ceros:
        return None
    rec = [1 for r, c in ceros if 0 < c <= UMBRAL_AUDITABLE]
    return len(rec) / len(ceros)
