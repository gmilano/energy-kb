# `p67-presence-vs-name` — la puerta nº 40

**Qué mide.** Si el «devuelve CERO» de esta KB midió **ausencia** o sólo **anonimato**.
`search/repositories` indexa la AUTODESCRIPCIÓN (nombre, `description`, topics);
`search/code` indexa el CONTENIDO de los ficheros. Un identificador puede dar `0` en el
primero y cientos en el segundo.

**Por qué existe.** Cierra `G1153-4`, la deuda que `automotive` dejó nominada como «la más
barata y la más cara de la flota». Durante doce KBs, cada afirmación de la forma «la cantidad
regulada no existe en abierto» se midió con el canal que **no mira dentro de los ficheros**.

## Cómo correrlo

```bash
cd compose/code/p67-presence-vs-name
python3 presence_vs_name_test.py        # regresión: 20 asertos
```

⚠️ **No usar `python3 -I`**: el modo aislado quita el directorio del script de `sys.path` y el
test no encuentra el módulo. (`-I` sigue siendo obligatorio para cualquier script que lea
datos descargados; éste no lee ninguno — es una función pura sobre dos enteros.)

Los conteos se obtienen fuera del módulo, así:

```bash
gh api -X GET search/repositories -f q='supplier_of_last_resort' --jq .total_count   # -> 0
gh api -X GET search/code         -f q='supplier_of_last_resort' --jq .total_count   # -> 14
```

## La regla, medida en el pase 67 y no supuesta

| Clase del token | Qué le hace `search/code` | Ejemplo medido |
|---|---|---|
| **RARO** | **RECUPERA** la presencia que el nombre niega | `supplier_of_last_resort` 0 → **14** |
| **COMÚN** | **DESTRUYE** la señal: el ruido crece más rápido | `agent energy supplier` 10 → **378.880** |

🔑 **El discriminante es el CONTEO DE CÓDIGO, no la intuición sobre la palabra.** Por eso el
umbral (`NOISE_CEILING = 1000`) está puesto donde las filas dejan de poder auditarse a mano:
por encima de mil, el número ya no es evidencia de nada, porque nadie leyó las filas.

## Veredictos

- `USABLE_RECOVERED` — `repos == 0` y `0 < code <= 1000`. **El cero por nombre queda refutado.**
- `USABLE_AGREED` — los dos canales dan señal y el código es auditable.
- `UNUSABLE_FLOODED` — `code > 1000`. Inservible **aunque** `repos` dé señal: lo que se pierde
  es la capacidad de auditar, y sin auditar el conteo no es prueba.
- `ABSENT` — `0` en los dos canales. **Es la única ausencia que esta KB puede afirmar.**
- `CONTROL_LEAK` — el control negativo dio señal ⇒ **el barrido entero se descarta**, no se
  reinterpreta.

## Resultado del pase 67

Barrido de **12 tokens** + **1 control negativo** (`zqxjklmwvbnptfgh_notarealtoken_67`, que dio
`0`/`0` como debe). De los **11** tokens que `search/repositories` devolvió en **0**,
**8 tenían presencia real** en ficheros.

> ### 🔑 TASA DE RECUPERACIÓN = **72,7 %** (8 de 11)
> Casi tres de cada cuatro «ceros» de esta KB medían **NOMBRES, no PRESENCIA**.

Los tres `ABSENT` / `UNUSABLE` se publican con su causa: `retailer_of_last_resort` y
`successorRetailer` son ausencias sostenidas por los dos canales; `RoLR` (3.809.280) es
subcadena y `agent energy supplier` (378.880) es la captura por `AGENTS.md` de `66-L3`.

## Lo que esta puerta NO hace

- **No decide si un hallazgo es on-function.** Decide si el token sirve como sonda. El
  `orphaned_customer` que recupera (292 filas) es *limpieza de registros huérfanos en ERP*, no
  un cliente huérfano por baja de su agente: **recuperar presencia no es recuperar sentido.**
- **No consulta la red.** Es una función pura sobre `(repo_count, code_count)`, para que la
  clasificación sea reproducible sin cuota de API y auditable sin credenciales.
- **No distingue fichero vendorizado de fuente propia** (`G1153-5` sigue abierta).
