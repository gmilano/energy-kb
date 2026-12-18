---
industry: energy
region: Global
updated: 2026-12-18
---

# Sobre sellado — `pase 59` · puerta nº 32: **la RECONCILIACIÓN DEL VALE AL PORTADOR**

> **Sellado ANTES de la primera `WebSearch`, del primer `gh api search/*` y del
> primer `git ls-remote` contra un nombre de terceros** (deuda 13). Sólo se leyó,
> antes de sellar: el corpus local versionado de `energy-kb` y `rotation.json`.
> **Se recomputa al cierre y se publica el `sha256₁₂`.**

Plano heredado **literalmente** de la nominación nº 3 del `pase 58`: el *Warm Home
Discount* entrega al cliente de prepago un vale de 150 £ canjeable **en el mostrador
de una oficina de Correos o en un comercio PayPoint**, y el obligado tiene que saber
si se canjeó.

## §1 — Censo de control, hecho ANTES de sellar y CONTRA EL ÁRBOL ANTERIOR A LA NOMINACIÓN

🔴 **La lección del `pase 57` se aplicó de entrada y volvió a salvar el pase.** Contra
`HEAD` (`67fe331`, pase 58) el plano **NO está virgen**: `voucher` 11, `Warm Home
Discount` 8, `canje` 7, `al portador` 6, `PayPoint` 5. **Los 11+8+7+6+5 son la
nominación misma**, escrita por el `pase 58` al nominar el plano. Medido contra
`214b817` (`pase 57`, el árbol anterior a la nominación), **42 ficheros `.md` leídos
en `HEAD` / 40 en `214b817`** (nominación 1: todo barrido publica cuántos ficheros leyó):

| token | `HEAD` (67fe331) | `214b817` (pre-nominación) | veredicto |
|---|---|---|---|
| `voucher` | 11 | **0** | virgen |
| `PayPoint` | 5 | **0** | virgen |
| `Post Office` | 1 | **0** | virgen |
| `redemption` | 2 | **0** | virgen |
| `redeem` | 0 | **0** | virgen |
| `al portador` | 6 | **0** | virgen |
| `canje` | 7 | **0** | virgen |
| `Gutschein` | 1 | **0** | virgen |
| `Warm Home Discount` | 8 | **0** | virgen |
| `bearer` | 2 | **1** | 🔴 **CONTAMINACIÓN** — es `bearer token` de HTTP |
| `fuel poverty` | 1 | **1** | ⚠️ **adyacencia real** (`blackwellrd/fuel_poverty_refined`, BSD-3, ya catalogado) |
| `prepayment meter` | 10 | **10** | ⚠️ **adyacencia real**, pases 56-57 |

**Controles positivos sobre el mismo árbol:** `prepago` 109, `prepaid` 27, `kWh` 94.

🥇 **El plano entra con una asimetría ya medida y sin red: la KB conoce al BENEFICIARIO
(`fuel poverty`, `prepago` 109) y no conoce el EVENTO DE CANJE.** 10 de 12 tokens en
cero; la única colisión interna es `bearer`→`bearer token`, **que es también la primera
predicción de fallo de canal de este sobre.**

## §2 — La frontera del plano, declarada antes de buscar

Cuenta de pleno como **fila en función** sólo lo que toque el **evento de canje de un
instrumento al portador**: emitir el vale, entregarlo, **saber si se canjeó**, conciliar
el canje contra el obligado y contra el comercio redentor. **NO cuenta**: cupón de
descuento de comercio electrónico, *gift card*, tarjeta de fidelización, *token* de
prepago energético STS (ya catalogado), ni gestión de donaciones.

## §3 — Las diez predicciones

| id | predicción | cómo se mide |
|---|---|---|
| `P1` | **≥2 regiones** con deber vinculante de reconciliar un instrumento al portador, y **corrijo al alza a 3** | 🔴 **Corrección explícita de sesgo: `P1` lleva DOS pases consecutivos refutado POR ARRIBA** (selló ≤2, midió 3). Mi instinto vuelve a decir ≤2; **lo sobrescribo a propósito y lo dejo escrito.** Se cuenta por región con instrumento nombrado |
| `P2` | En **≥1 región** el obligado **NO PUEDE OBSERVAR el canje por sí mismo**: el evento vive en el sistema de un tercero (Correos, PayPoint) y le llega por fichero | Se nombra el tercero y el modo de llegada |
| `P3` | **≤1 fila** embarcable que toque el evento de canje en energía. **Corregido al alza a 2** por el prior «mis cuentas selladas van BAJAS POR UNA» (`automotive` p1091, dos veces) | Filas en función según §2 |
| `P4` | El canal falla por **COLISIÓN DOBLE**: `voucher`→comercio/cupón descuento, `bearer`→**`bearer token` de HTTP/OAuth**. **Techo de estrellas de todo token en función: ≤5★** | `search/repositories` ordenado por estrellas; se publica la cabeza de cada búsqueda (deuda 5) |
| `P5` | De los `LICENSE` legibles, **≥80 % MIT**. ⚠️ **Se declara de antemano: si `n ≤ 10` esto NO es una tasa** (deuda 11) y se dirá en la misma línea | Lectura por bytes en `raw.githubusercontent.com`, con bytes y digest |
| `P6` | `default_branch` medido con `--symref` **antes del primer byte** da **≥2 valores distintos**, y **≥1 fila fuera de `main`** | `git ls-remote --symref`, nunca asumido (nominación 4) |
| `P7` | De una cuota de **12** direcciones históricas etiquetadas «sin licencia» (`G58-6`, quedaban 104), **≥50 % SÍ conceden** — reproduciendo 58,3 % (p58) y 54,5 % (p57) | Tercera cuota disjunta; se publica la lista |
| `P8` | El nuevo control del gate **dispara**, y **<50 % de los disparos son del propio instrumento** (el p58 cerró en 0 % tras corregir) | `--autotest` + apportionment en voz alta (deuda 9) |
| `P9` | **Ningún texto legal primario** entrará por los hosts refusados; `eur-lex` suma su **39.ª** negativa consecutiva de flota | Se registra host a host, sin reintento y sin parafrasear de memoria |
| `P10` | **≥1 atribución de región REHUSADA** por no haber evidencia en el artefacto (T104: nunca por el nombre del autor) | Se nombra la fila y el motivo |

## §4 — Lo que este sobre NO predice

No predice cifra de mercado (lección del `pase 55`: la nominación tenía razón y el
sobre no). No predice qué instrumento escribe el deber en cada región — **esa es la
pregunta nº 7 heredada y se contesta midiendo, no apostando.**
