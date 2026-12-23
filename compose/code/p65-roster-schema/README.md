# `p65-roster-schema` — la puerta nº 38

Instrumento del `pase 65`. Hereda el espíritu de **C23** (`p64-agent-attestation`) y añade
**C24**, más un extractor anclado (`extract_p65.py`) que nace de un defecto de esta misma
puerta.

## C24 — CONCESIÓN SIN ANCLA DE FRASE

> Toda fila de tabla que adjudique una licencia **a un repositorio** (la fila lleva un enlace
> `github.com`) debe citar **en la propia fila** el ancla que la sostiene —`concesión`,
> `frase` o `RENUNCIA`— y **nunca** el nombre de la licencia a secas.

**Por qué existe.** Este pase leyó byte a byte siete ficheros de licencia y midió lo
siguiente sobre dos que son **genuinamente MIT**:

| Fichero | `grep -c 'MIT'` | `grep -cw 'MIT'` | `Permission is hereby granted` | Verdad |
|---|---|---|---|---|
| `bjorn2404/jQuery-Store-Locator-Plugin` | 1 | **0** | **1** | **ES MIT** |
| `diegonerii/Dados-Abertos-...` | 1 | **0** | **1** | **ES MIT** |
| control negativo plantado | 1 | **1** | **0** | **NO es MIT** |
| `OlimpiadaAI` (`education`, `pase 109`) | 4 | 0 | 0 | CC BY-NC-SA |

En los dos primeros **el único acierto de `MIT` está dentro de `LIMITED`** (`LI-MIT-ED`), y
**el cuerpo canónico de la licencia MIT no contiene «MIT» como palabra en ninguna parte.**

🔑 **`65-L4`: `-w` es NECESARIO pero NO SUFICIENTE.** Quita el falso positivo sin aportar un
verdadero positivo, porque el token que busca no está en el instrumento. La deuda `G1147-3`
que dejó `education` queda **cerrada en forma más fuerte que la que la enunció**: no es que el
nombre deba buscarse con `-w`, es que **el nombre no sirve**.

📌 Y la misma subcadena, `LIMIT*`, fabrica el acierto **en las dos direcciones** —falso
positivo en un CC BY-NC-SA, falso positivo en un MIT—. Hasta hoy esta casa los contaba como
dos problemas distintos.

**Por qué el ancla va en la FILA y no en la cabecera de la columna.** La primera corrida dejó
tres filas con la licencia anclada sólo en el encabezado (`Licencia (frase)`). Se corrigieron
las **filas**, no la regla: **un compilador de KB lee la FILA y la convierte en entidad; la
cabecera no viaja con ella.** Es la misma razón por la que la flota prohíbe dejar una fila de
cabecera como dato.

## C0 / `extract_p65.py` — EXTRACCIÓN ANCLADA, CON ASERCIÓN DE TAMAÑO

**Por qué existe, y es un defecto de esta puerta, no del corpus.** La primera versión extraía
los bloques del pase con un `awk` que **encendía** en una cabecera de `pase 65` y **apagaba**
en una de `pase 64`. El bloque **Global** del `pase 65` va seguido de `#### 🧭 Pase 52`, que
**no apaga**: el extractor se llevó **2.000+ líneas de pases ajenos**, y la puerta denunció
dos «defectos» que **pertenecían a otros pases** —una cabecera de tabla legítima de hace
semanas y doce adjudicaciones de licencia de los pases 24 a 48—.

🔑 **`65-L7`: un extractor por conmutación de patrón sobre-captura siempre que la cabecera que
sigue al bloque no sea la que apaga. Una puerta alimentada por un extractor roto no da falsos
verdes: da FALSOS ROJOS, y acusa al pase equivocado.** El remedio tiene tres partes:
1. **anclar INICIO y FIN explícitamente**, por par de cabeceras, y exigir que cada ancla sea
   **única** y que el inicio **preceda** al fin;
2. **asertar el TAMAÑO** de lo extraído (`400 ≤ n ≤ 1000` líneas; medido: **789**), que es lo
   que convierte una sobre-captura silenciosa en un fallo ruidoso;
3. imprimir el rango de líneas de cada uno de los **13 spans**, para que la extracción sea
   auditable a simple vista.

## C4 — CABECERA DE TABLA SIN SEPARADOR

La regla de la flota **no prohíbe cabeceras**: prohíbe cabeceras que quedan **como dato**. Una
cabecera legítima va seguida de una fila separadora `|---|---|`. La primera versión de C4
marcaba *toda* fila que empezara por `| Repo | Licencia |`, y por eso acusó a una cabecera
perfectamente formada. **Medir la regla equivocada produce un rojo tan inútil como un verde
falso.**

## Controles

Cada puerta de este instrumento lleva **control positivo y negativo plantados**, porque
`automotive` demostró (`C10`) que una puerta puede pasar en verde **por la razón equivocada** y
que **sólo un control positivo lo detecta**:

- `C4b` cabecera plantada **sin** separador → **debe** disparar.
- `C4c` cabecera **con** separador → **no** debe disparar.
- `C24b` fila que adjudica `**MIT**` sin ancla → **debe** disparar.
- `C24c` fila con `**MIT** (concesión 1)` → **no** debe disparar.
- `C3` control negativo: un bloque `EMEA` dentro del span `LATAM` → **debe** disparar.
- `C6` control negativo de URL: `gmilano/repo-inventado-control-p65` → **debe** no resolver.

## Cómo correrlo

```
bash compose/code/p65-roster-schema/auditoria.sh
```

**Resultado del `pase 65`: VERDE 64 · ROJO 0**, tras dos rojos reales en la primera corrida
(uno del extractor, uno de tres filas sin anclar) que se arreglaron **antes** del commit.
