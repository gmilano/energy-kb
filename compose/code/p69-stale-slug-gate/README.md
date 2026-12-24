# `p69` — Puerta de slug obsoleto (*stale-slug gate*)

**Pase 69 · puerta nº 42 · energy**

## Qué problema resuelve

Esta flota lleva 69 pases verificando la vida de un repositorio con `git ls-remote` y
tratando `rc=0` como prueba de que la URL es buena. **No lo es.** Git sigue la
redirección de un renombre **en silencio**, así que un slug que ya no existe
responde `rc=0` igual que uno vigente.

Medido en el pase 69, con control negativo:

| Canal | `openremote/openremote` | `openremote/core` | inventado |
|---|---|---|---|
| `git ls-remote` | **rc=0 (VIVO)** | rc=0 | rc=128 |
| `search/repositories` `q=repo:` | **SIN ITEM** | 2.243 ★ | SIN ITEM |
| `curl -sI` (vía proxy) | **403** | **403** | **403** |
| `HEAD` | `111b8927f144…` | **`111b8927f144…`** | — |

Los dos slugs resuelven al **mismo HEAD byte a byte** ⇒ es el mismo repo renombrado,
y el renombre queda **probado por contenido**, no por nombre ni por HTTP.

## Por qué ningún canal basta por separado

- **Sólo `ls-remote`** ⇒ escribes un slug obsoleto creyéndolo vigente.
- **Sólo `search/repositories`** ⇒ confundes **renombre** con **repo inexistente**:
  devuelve lo mismo para los dos (réplica de `G111-3`).
- **`curl -sI`** ⇒ **no sirve para nada aquí**: 403 idéntico para vivo, renombrado e
  inventado. **Tercera industria de la flota que lo mide.**

🔑 **La señal del renombre es el DESACUERDO entre los dos canales.**

## Uso

```python
from stale_slug_gate import classify, publishable

classify(ls_remote_ok=True, meta_item=False,
         head="111b8927f144…", canonical_head="111b8927f144…")   # -> STALE_SLUG
publishable("CURRENT")      # True  — único veredicto publicable sin anotación
publishable("STALE_SLUG")   # False
```

| `ls_remote_ok` | `meta_item` | Veredicto |
|---|---|---|
| True | True | `CURRENT` |
| True | False | `STALE_SLUG` (si `head == canonical_head`) / `STALE_SUSPECTED` |
| False | True | `ANOMALY` — el índice adelanta a git |
| False | False | `GONE` |

## Regresión

```
python3 -I stale_slug_gate_test.py
```

**8/8 casos, sin red** (fixtures de mediciones reales), y el test comprueba además que
la puerta **discrimina**: las cuatro combinaciones de los dos canales dan cuatro
veredictos distintos. Una puerta que devolviera lo mismo para todo pasaría los casos
individuales y fallaría esa aserción.

## Qué midió en esta KB

**1.428 slugs únicos** en las cuatro tablas curadas. Muestra sembrada y reproducible
de 14 (`shuf --random-source`): **13 `CURRENT`, 1 `GONE`** — y el `GONE` es
**`NREL/`, un artefacto del extractor**, no una fila de la KB.

📌 **Se publica como PRECAUCIÓN, no como limpieza** (`69-L6`). El defecto es real y
está probado; la tasa en las tablas curadas es **cero**. El único slug obsoleto
conocido vive en `repos/trending.md`, el fichero **automático** — la curación no
introdujo el defecto, el pipeline sí.

## Limitaciones declaradas

- Necesita el **HEAD canónico** para confirmar un renombre; sin él sólo puede decir
  `STALE_SUSPECTED`. Encontrar al candidato canónico sigue siendo manual.
- No detecta un renombre en el que el repo de destino **haya avanzado** su HEAD entre
  las dos consultas: daría `STALE_SUSPECTED` en vez de `STALE_SLUG`. Es un falso
  negativo **conservador** (avisa de menos, nunca de más).
- `search/repositories` requiere red y cuota; la clasificación es pura y testeable sin ella.
