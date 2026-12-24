#!/usr/bin/env python3
"""p67-presence-vs-name — mide la brecha NOMBRE vs PRESENCIA en la busqueda de GitHub.

Cierra `G1153-4`, la deuda mas barata y mas cara de la flota: durante doce KBs,
"la cantidad regulada devuelve CERO" se midio con `search/repositories`, que indexa
la AUTODESCRIPCION (nombre + description + topics) y NO el contenido de los ficheros.
`search/code` si indexa el contenido. Un identificador puede dar 0 en el primero y
cientos en el segundo, y entonces el cero historico no media ausencia: media anonimato.

La herramienta NO decide si un hallazgo es on-function. Decide algo mas estrecho y
comprobable: si el token es utilizable como sonda, y por que no lo es cuando no lo es.

Regla de lectura (medida en el pase 67, no supuesta):
  - RARO     -> `search/code` RECUPERA presencia que `search/repositories` niega.
  - COMUN    -> `search/code` la DESTRUYE: el ruido crece mas rapido que la senal.
El discriminante es el conteo de codigo, no la intuicion sobre la palabra.

Todo veredicto exige un CONTROL NEGATIVO: un identificador inventado que DEBE dar 0
en los dos canales. Si el control da senal, el barrido entero queda invalidado; no se
reinterpreta.
"""
from __future__ import annotations

# Umbral medido en el pase 67: `agent energy supplier` dio code=378.880 / repos=10
# (ratio 37.888x, 10 de 10 filas de cabeza = ruido). `IsBelted` dio 625/0 y
# `supplier_of_last_resort` 14/0, los dos utiles. La frontera se pone donde el ruido
# ya no se puede leer a mano: mas de 1.000 filas no se auditan fila a fila.
NOISE_CEILING = 1000

VERDICTS = (
    "USABLE_RECOVERED",   # repos 0, code entre 1 y NOISE_CEILING: la sonda rescata presencia
    "USABLE_AGREED",      # los dos canales dan senal y el codigo es auditable
    "UNUSABLE_FLOODED",   # code > NOISE_CEILING: palabra comun, la sonda es inservible
    "ABSENT",             # los dos canales dan 0: ausencia sostenida por dos canales
    "CONTROL_LEAK",       # el control negativo dio senal: barrido invalidado
)


def classify(token: str, repo_count: int, code_count: int, is_control: bool = False) -> str:
    """Clasifica un token por sus dos conteos. No consulta la red: es pura."""
    for name, value in (("repo_count", repo_count), ("code_count", code_count)):
        if not isinstance(value, int) or isinstance(value, bool) or value < 0:
            raise ValueError(f"{name} debe ser un entero >= 0, recibido {value!r}")
    if not token or not token.strip():
        raise ValueError("token vacio")

    if is_control:
        # El control no se clasifica por utilidad: se clasifica por fuga.
        return "CONTROL_LEAK" if (repo_count or code_count) else "ABSENT"

    if code_count > NOISE_CEILING:
        # Se declara inservible AUNQUE repos tambien de senal: lo que se pierde es la
        # capacidad de auditar las filas, y sin eso el conteo no es evidencia.
        return "UNUSABLE_FLOODED"
    if code_count == 0 and repo_count == 0:
        return "ABSENT"
    if repo_count == 0 and code_count > 0:
        return "USABLE_RECOVERED"
    return "USABLE_AGREED"


def sweep(rows, control):
    """rows: [(token, repo_count, code_count)]. control: (token, repo_count, code_count).

    Devuelve (veredicto_global, resultados). Si el control filtra, el veredicto global
    es CONTROL_LEAK y los resultados NO deben publicarse.
    """
    control_verdict = classify(control[0], control[1], control[2], is_control=True)
    results = [(t, r, c, classify(t, r, c)) for t, r, c in rows]
    if control_verdict == "CONTROL_LEAK":
        return "CONTROL_LEAK", results
    return "OK", results


def recovered_rate(results):
    """Fraccion de tokens cuyo cero por NOMBRE fue refutado por PRESENCIA.

    Es la cifra que decide si hay que reemitir los ceros historicos de una KB.
    Se calcula sobre los tokens que dieron 0 en repositories, que son los unicos
    sobre los que la pregunta tiene sentido; devuelve None si no hay ninguno, en
    vez de 0.0, porque "no se pudo medir" y "se midio cero" no son lo mismo.
    """
    candidates = [r for r in results if r[1] == 0]
    if not candidates:
        return None
    return sum(1 for r in candidates if r[3] == "USABLE_RECOVERED") / len(candidates)
