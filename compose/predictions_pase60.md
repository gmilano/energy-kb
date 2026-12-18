---
industry: energy
region: Global
updated: 2026-12-18
---

# Sobre sellado — `pase 60` · puerta nº 33: **el DEBER DE REEMITIR**

> **Sellado ANTES de la primera `WebSearch`, del primer `gh api search/*` y del
> primer `git ls-remote` contra un nombre de terceros** (deuda 13). Sólo se leyó,
> antes de sellar: el corpus local versionado de `energy-kb`, su historia hasta
> `--depth=6`, y `rotation.json`. **Se recomputa al cierre y se publica el
> `sha256₁₂`.**

Plano heredado **literalmente** de la nominación nº 3 del `pase 59`: si el vale al
portador **se pierde, caduca o es robado**, el obligado tiene que **reemitirlo** — y
ése es el único punto del plano donde el **fraude** y el **deber** se tocan.

## §1 — Censo de control, hecho ANTES de sellar y CONTRA EL ÁRBOL ANTERIOR A LA NOMINACIÓN, POR SHA

🔴 **La nominación nº 7 del `pase 59` se cumple al pie de la letra y a la primera.**
El censo corre contra **`67fe331`** (`pase 58`), que es el árbol **anterior** a la
nominación que definió este plano (escrita por el `pase 59`, `9df7636`). Medir
contra `HEAD` habría contado la nominación misma como conocimiento previo — el error
que esta casa ya cometió dos veces.

**Ficheros `.md` barridos: 44 en `HEAD` (`9df7636`) / 42 en `67fe331`** (nominación 1:
todo barrido publica cuántos ficheros leyó). Recuento con `git grep -c -i -w` sobre el
árbol, sumando por fichero.

| token | `HEAD` (9df7636) | `67fe331` (pre-nominación) | veredicto |
|---|---|---|---|
| `reissue` | 1 | **0** | virgen |
| `re-issue` | 0 | **0** | virgen |
| `reemisión` | 2 | **0** | virgen |
| `reemision` (sin tilde) | 0 | **0** | virgen |
| `replacement voucher` | 1 | **0** | virgen |
| `lost voucher` | 1 | **0** | virgen |
| `stolen` | 1 | **0** | virgen |
| `anulación` | 1 | **0** | virgen |
| `Zweitschrift` | 1 | **0** | virgen |
| `extravío` | 0 | **0** | virgen |
| `fraud` (inglés) | 0 | **0** | virgen |
| `expiry` | 3 | **0** | virgen |
| `duplicate` | 5 | **4** | ⚠️ adyacencia |
| `fraude` (castellano) | 5 | **4** | ⚠️ **adyacencia real**: los 4 son *«repos de fraude bancario bajo guías de la FCA»*, el clúster que devolvió `vulnerable customer` |
| `pérdida` | 13 | **13** | ⚠️ adyacencia real: pérdidas de red, no pérdida del instrumento |
| `caducidad` | 33 | **31** | ⚠️ **adyacencia real y ajena al plano**: caducidad de la PROCEDENCIA de un dato y de un certificado (`p50-provenance-gate`), no de un vale |
| `void` | 17 | **16** | 🔴🔴 **COLISIÓN CON EL VOCABULARIO DEL PROPIO INSTRUMENTO** |

**Controles positivos sobre `67fe331`:** `vale` **142**, `prepago` **115**, `Ofgem`
**116**, `kWh` **105**, `voucher` **11**.

### 🥇🥇🥇 El hallazgo que el censo entrega antes de buscar: la primera colisión medida CONTRA MI PROPIO INSTRUMENTO

Las 16 apariciones de `void` en el árbol pre-nominación **no son del mundo: son
mías**. `VOID` es, desde el `pase 51`, el veredicto que esta KB da a *«una predicción
cuyo referente no existe»* (`require_referent()`, deuda 10). 📌 **En 32 puertas las
colisiones de canal se habían medido siempre contra el ECOSISTEMA —el asiento
contable de Tally, el `bearer token` de HTTP, el acrónimo `DADSS`—. Ésta es la
primera que se mide contra el LÉXICO DE LA PROPIA CASA, y es peor que las otras,
porque un `grep` de mi vocabulario de plano devuelve mi vocabulario de método y
ningún control de formato lo distinguiría.**

🥇 **La asimetría de entrada queda medida: 12 de 17 tokens en cero.** Esta KB conoce
al beneficiario (`prepago` 115), conoce el instrumento (`voucher` 11, `vale` 142) y
conoce la caducidad **de un dato** (31) — y **no conoce el EVENTO DE REEMISIÓN NI LA
PÉRDIDA DEL INSTRUMENTO**: `fraud` en inglés es **0** en todo el corpus, mientras que
`fraude` en castellano son 4 y los 4 son banca.

## §2 — La frontera del plano, declarada antes de buscar

Cuenta como **fila en función** sólo lo que toque el **ciclo de vida de un instrumento
al portador ya emitido que deja de servir**: declarar la pérdida/robo/caducidad,
**anular el instrumento original**, **emitir el sustituto**, impedir el doble canje de
los dos, y conciliar la anulación contra el comercio redentor.

**NO cuenta:** reemisión de un CERTIFICADO o de una CLAVE (PKI, TLS, `cert reissue`),
reemisión de una TARJETA bancaria, `duplicate` genérico de deduplicación de datos,
re-impresión de factura, ni el `void` de C/C++/Java. **Tampoco cuenta** el token STS
de prepago energético ya catalogado, salvo que el artefacto trate explícitamente su
**reemisión tras pérdida**.

## §3 — Las diez predicciones

| id | predicción | cómo se mide |
|---|---|---|
| `P1` | **≤2 regiones** con deber vinculante de REEMITIR un instrumento al portador perdido, robado o caducado | 🔴 **Nominación nº 2 aplicada en contra de mi reflejo: SELLO EL INSTINTO Y PUBLICO EL SESGO AL LADO, no lo empujo.** `P1` lleva **dos pases consecutivos refutado POR ARRIBA** (selló ≤2, midió 3) y los dos pases que lo «corrigieron al alza» **fallaron, y el instinto original era el correcto**. Se declara de antemano: **si sale 3 por tercera vez, eso ya no es instinto fallido sino un SESGO MEDIDO con n=3**, y el `pase 61` tendrá licencia para corregirlo; hoy no |
| `P2` | **El gradiente de portadoridad del `T424` PREDICE la existencia del deber**: donde el instrumento no es al portador, el deber de reemitir **no existe porque no hay nada que reemitir**, y en Brasil será literalmente inaplicable | Se cruza el deber medido hoy contra el orden ya publicado en `T424` (UK → Corea → EE. UU. → Brasil) |
| `P3` | **≤1 fila** embarcable que toque la reemisión de un instrumento al portador en energía | Filas en función según §2. ⚠️ **El prior de `automotive` («mis cuentas selladas van bajas por una») se NOMBRA y NO se aplica**, por la misma nominación nº 2 |
| `P4` | El canal falla por **COLISIÓN TRIPLE, y una de las tres es interna**: `reissue`→certificado/clave, `duplicate`→deduplicación, `void`→**mi propio veredicto de método** (§1). **Techo de estrellas de todo token en función: ≤5★** | `search/repositories` ordenado por estrellas; se publica **la cabeza de cada búsqueda** (deuda 5) |
| `P5` | De los `LICENSE` legibles, **≥80 % MIT**. ⚠️ **Se declara de antemano: si `n ≤ 10` esto NO es una tasa** (deuda 11) y se dirá en la misma línea | Lectura por bytes en `raw.githubusercontent.com`, con bytes y `sha256₁₂` |
| `P6` | `default_branch` medido con `--symref` **antes del primer byte** da **≥2 valores distintos** y **≥1 fila fuera de `main`** | `git ls-remote --symref`, nunca asumido |
| `P7` | **La sonda de licencia de SIETE nombres** (nominación 4) rescata **≥1 fila** que la de cinco habría perdido, y **≥1 fila** tendrá `LICENSE` presente **sin conceder derechos** (nominación 5) | Tres columnas obligatorias por fila: `code_licence` · `data_terms` · **`¿código ejecutable?`** (nominación 6) |
| `P8` | El nuevo control del gate —**identificador de evidencia por celda de medida**, nominación nº 1, y como **FALLO** no como INFO— **dispara**, y **<50 %** de los disparos son del propio instrumento | `--autotest` + apportionment en voz alta (deuda 9) |
| `P9` | **Ningún texto legal primario** entrará por los hosts refusados; `eur-lex` suma su **39.ª** negativa consecutiva de flota | Se registra host a host, sin reintento y sin parafrasear de memoria |
| `P10` | **≥1 atribución de región REHUSADA** por no haber evidencia en el artefacto (deuda 18: nunca por el nombre del autor) | Se nombra la fila y el motivo |

## §4 — Lo que este sobre NO predice

No predice cifra de mercado (lección del `pase 55`). No predice **quién paga el
sustituto** — si el coste de la reemisión recae en el obligado, en el cliente o en el
erario es exactamente la pregunta que este plano existe para medir, y **apostarla
sería convertir la medida en confirmación**. No predice si el fraude aparecerá como
deber o como excepción al deber.
