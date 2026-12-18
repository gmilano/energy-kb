---
industry: energy
region: Global
updated: 2026-12-18
---

# Sobre sellado — `pase 61` · puerta nº 34: **el DEBER DE IMPEDIR EL DOBLE COBRO AL COMERCIO REDENTOR**

> **Sellado ANTES de la primera `WebSearch`, del primer `gh api search/*` y del primer
> `git ls-remote` contra un nombre de terceros** (deuda 13). Antes de sellar sólo se
> leyó: el corpus local versionado de `energy-kb`, su historia hasta `--depth=6`, y
> `rotation.json`. **Se recomputa al cierre y se publica el `sha256₁₂`.**

Plano heredado **literalmente** de la nominación nº 3 del `pase 60`: si el vale original
se canjeó en un PayPoint y el sustituto en una oficina de Correos, **dos terceros
reclaman el mismo dinero al mismo obligado y ninguno sabe del otro.**

## §1 — Censo de control, hecho ANTES de sellar y CONTRA EL ÁRBOL ANTERIOR A LA NOMINACIÓN, POR SHA

El censo corre contra **`9df7636`** (`pase 59`), árbol **anterior** a la nominación que
definió este plano (escrita por el `pase 60`, `9bbf2f9`). **Ficheros `.md` barridos: 46
en `HEAD` / 44 en `9df7636`** (nominación 1 del `pase 59`: todo barrido publica cuántos
ficheros leyó). Recuento con `git grep -c -i -w` sobre el árbol, sumando por fichero.

| token | `HEAD` (9bbf2f9) | `9df7636` (pre-nominación) | veredicto |
|---|---|---|---|
| `chargeback` | 1 | **0** | virgen |
| `chargebacks` | 0 | **0** | virgen |
| `clawback` | 1 | **0** | virgen |
| `clawbacks` | 0 | **0** | virgen |
| `recobro` | 1 | **0** | virgen |
| `doble cobro` | 1 | **0** | virgen |
| `double billing` | 1 | **0** | virgen |
| `double claim` | 0 | **0** | virgen |
| `merchant claim` | 1 | **0** | virgen |
| `settlement window` | 1 | **0** | virgen |
| `Rückbelastung` | 1 | **0** | virgen |
| `double redemption` | 1 | **0** | virgen |
| `redeeming merchant` | 0 | **0** | virgen |
| `acquirer` | 0 | **0** | virgen |
| `comercio redentor` | 4 | **1** | ⚠️ el 1 es la frontera §2 del propio sobre del `pase 59` |
| `Post Office` | 2 | **2** | ⚠️ adyacencia: el canal de canje, no el cobro |
| `dispute` | 4 | **4** | ⚠️ adyacencia |
| `redemption` | 11 | **10** | ⚠️ adyacencia real: el CANJE, que es el acto anterior al cobro |
| `PayPoint` | 22 | **20** | ⚠️ adyacencia real y fuerte: el canal está censado, el cobro no |
| `cobro` | 25 | **23** | ⚠️ adyacencia |
| `reclamación` | 28 | **27** | ⚠️ adyacencia real y ajena: la reclamación del CLIENTE (`pase 52`), no la del comercio |
| `settlement` | 18 | **17** | 🔴🔴 **COLISIÓN CON UN PLANO ANTERIOR DE ESTA MISMA KB** |
| `conciliación` | 68 | **63** | ⚠️ control positivo (`pase 59`) |
| `liquidación` | 46 | **46** | 🔴🔴 **COLISIÓN CON UN PLANO ANTERIOR DE ESTA MISMA KB** |

**Controles positivos sobre `9df7636`:** `conciliación` **63**, `liquidación` **46**,
`PayPoint` **20**, `vale` y `prepago` heredados del `pase 60` (142 / 115).

### 🥇🥇🥇 El hallazgo que el censo entrega antes de buscar: la SEGUNDA colisión interna, y es de otra especie que la del `pase 60`

El `pase 60` descubrió la primera colisión contra el **léxico del método** (`void` = mi
propio veredicto). Ésta es contra el **léxico de un PLANO ANTERIOR**: las 17 apariciones
de `settlement` y las 46 de `liquidación` en el árbol pre-nominación son la
**liquidación del DESVÍO del mercado mayorista** (`pase 27`: FCR / aFRR / mFRR, *deviation
settlement*, BRP/BSP), no la liquidación de un comercio redentor.

📌 **Son dos cosas distintas y la segunda es peor: el léxico del método lo escribo yo y lo
reconozco; el léxico de un plano anterior lo escribió el MUNDO, es del mismo sector, y un
`grep` no lo distingue del plano de hoy ni por idioma ni por formato.** `settlement
window` es virgen (0) mientras `settlement` a secas vale 17 — **la desambiguación vive
entera en la segunda palabra.**

🥇 **Asimetría de entrada medida: 14 de 25 tokens en cero.** Esta KB conoce el CANAL de
canje (`PayPoint` 20, `Post Office` 2), conoce el CANJE (`redemption` 10) y conoce la
reclamación del CLIENTE (`reclamación` 27) — y **no conoce ni el dinero que vuelve
(`chargeback`, `clawback`, `recobro`, `Rückbelastung` = 0) ni la contraparte que lo
reclama (`acquirer`, `redeeming merchant`, `merchant claim` = 0)**.

## §2 — La frontera del plano, declarada antes de buscar

Cuenta como **fila en función** sólo lo que toque: que **DOS terceros redentores no
cobren el mismo instrumento** al mismo obligado — detección de doble presentación,
ventana de liquidación, **recobro del importe ya pagado al comercio equivocado**, y la
conciliación a tres bandas obligado ↔ canal ↔ comercio.

**NO cuenta:** el *chargeback* de tarjeta iniciado por el TITULAR (es la reclamación del
cliente, `pase 52`); la deduplicación genérica de registros; la idempotencia de una API
sin contraparte que cobre; el *clawback* de **tokens cripto** y el de **bonus de
empleado**; la **liquidación del DESVÍO** del mercado mayorista (§1); y el *claim* de un
JWT.

## §3 — Las diez predicciones

| id | predicción | cómo se mide |
|---|---|---|
| `P1` | **≤1 región** en que el deber de impedir el doble cobro esté escrito por el **regulador ENERGÉTICO** (y no por un esquema de pagos privado o un contrato de agencia) | Se nombra la norma o se declara no establecido |
| `P2` | **El `T430` predice al titular del riesgo:** donde el deber de reemitir recae en la empresa energética (Reino Unido), el doble cobro es riesgo DEL OBLIGADO; donde recae en el emisor de tarjeta (Corea) o en la agencia estatal (EE. UU.), el riesgo **no es del sector** y no hay nada que venderle | Se cruza contra la tabla ya publicada en `T430` |
| `P3` | **≤2 filas** embarcables en función según §2. 🔴 **Nominación nº 1 del `pase 60` APLICADA: mi instinto sellaría ≤1, y sumo UNO POR LA MEDIDA** — `p1091` y los pases 59 y 60 fueron refutados por exactamente uno en la misma dirección, n=3. **Se declara la consecuencia de antemano: si hoy falla POR ARRIBA (sale 3+), el sesgo era del PLANO y no de la casa; si sale exactamente 2, la corrección por medida queda validada; si sale ≤1, el empujón era el error y vuelvo al instinto** | Filas en función según §2 |
| `P4` | El canal falla por **COLISIÓN TRIPLE y una de las tres es con un PLANO ANTERIOR DE ESTA KB**: `settlement`→liquidación del desvío (§1), `claim`→*claim* de JWT, `clawback`→recuperación de tokens cripto. **Techo de estrellas de todo token en función: ≥100★ pero CERO del sector energético** — es la primera puerta cuyo vocabulario pertenece a una industria grande y ajena (pagos), así que por primera vez predigo el techo ALTO y la pertinencia NULA | `search/repositories` por estrellas; se publica **la cabeza de cada búsqueda** (deuda 5) |
| `P5` | De los `LICENSE` legibles, **≥80 % MIT**. ⚠️ **Declarado de antemano: si `n ≤ 10` esto NO es una tasa** (deuda 11) y se dirá en la misma línea | Lectura por bytes en `raw.githubusercontent.com`, con bytes y `sha256₁₂` |
| `P6` | `default_branch` medido con `--symref` **antes del primer byte** da **≥2 valores distintos** y **≥1 fila fuera de `main`** | `git ls-remote --symref`, nunca asumido |
| `P7` | **≥1 fila con `LICENSE` presente que NO concede derechos sobre algo** (datos, marca o un submódulo), aislada **partiendo el fichero en el primer filete horizontal y leyendo la mitad de abajo**, nunca por la insignia de la API (nominación nº 4 del `pase 60`) | Tres columnas por fila: `code_licence` · `data_terms` · **¿código ejecutable?** |
| `P8` | El nuevo control del gate —**C9: toda celda de REGIÓN debe citar la evidencia intra-artefacto que la sostiene**— **dispara como FALLO**, y **<50 %** de los disparos son del propio instrumento | `--autotest` + apportionment en voz alta (deuda 9) |
| `P9` | **Ningún texto legal primario** entrará por los hosts refusados. 🔵 **La cuenta de `eur-lex` se RE-ESTABLECE MIDIENDO, no heredando** (`G60-4` la dejó VOID): se intenta una vez y se publica el resultado como **1.ª** de la nueva serie o como negativa medida | Host a host, sin reintento y sin parafrasear de memoria |
| `P10` | **≥1 atribución de región REHUSADA** por no haber evidencia dentro del artefacto (deuda 18: nunca por el nombre del autor) | Se nombra la fila y el motivo |

## §4 — Lo que este sobre NO predice

No predice cifra de mercado (lección del `pase 55`). **No predice quién soporta la
pérdida cuando los dos cobros ya se pagaron** — si la come el obligado, el canal o el
comercio es exactamente la pregunta que este plano existe para medir. No predice si el
deber aparecerá como **deber** o como **cláusula de contrato de agencia**, porque esa es
la segunda pregunta abierta. No predice que la forma conjugada (nominación nº 2) cambie
un recuento: **predice que se MIDE**, y el resultado es dato, no apuesta.
