---
industry: energy
region: Global
updated: 2026-12-23
---

# 🔒 Sobre de predicciones — pase 66 (puerta nº 39)

> **Sellado ANTES de la primera búsqueda de este pase.** Commit propio, anterior al de
> ingesta. Se re-verifica por `sha256` al cierre contra una copia guardada FUERA del
> repositorio. Ninguna predicción se edita después de sellar: las que caen se publican
> caídas.

**Plano:** el **DEBER DE MANTENER EL PADRÓN DE AGENTES AL DÍA**, y el estado **«INACTIVO»
como dato público** — frecuencia de actualización, baja/`offboarding` del agente, y si la
fecha de desactivación es consultable por el cliente.

**Procedencia del plano:** nominación nº 1 del `pase 65`. **Censo de virginidad corrido
ANTES de sellar, contra el árbol ANTERIOR a la nominación por SHA (`bfb2017` = `e8bfc3c^`),
con `-i` y `-w`:** `stale roster` 0 · `agent offboarding` 0 · `deactivation date` 0 ·
`padron desactualizado` 0 · `padrón desactualizado` 0 · `revocation list` 0 · `agent churn` 0
· `suspension register` 0 · `delisting` 0 · `offboarding` 0 · `desactivacion` 0. **11 de 12
VÍRGENES.** Único no virgen: **`inactivo` = 7 (`-w -i`) / 10 (`-i`)**, y es anterior al
`pase 65` — se declara aquí para que nadie lo cuente como hallazgo nuevo.

**Series al abrir, medidas y no supuestas:** ruido **426** (campo compartido `426` = máximo
local `426`, **tercer pase consecutivo en que ese campo cuadra**), recetas **253**,
tendencias **T451**, puerta **38**, pase **65**.

---

## Predicciones

**`66-P1` — FRECUENCIA.** De las cuatro regiones, **como mucho UNA** fija una frecuencia
NUMÉRICA de actualización del padrón (en días o meses) exigible al obligado. Cae si ≥2 la
fijan.

**`66-P2` — OFERTA, Y AQUÍ IMPORTO UN ESCARMIENTO DE OTRA INDUSTRIA.** Predigo **≥1 artefacto
on-function** (publica o mantiene un padrón de agentes regulados con estado/fecha de baja,
licencia permisiva, ≥1 ★). ⚠️ **Es la predicción CONTRARIA a la que este KB viene acertando**
(`pase 65` predijo 0 y acertó). La hago porque `automotive` registró **tres refutaciones
consecutivas de claims-cero sobre oferta** y concluyó que el cero por defecto es un **prior
mal especificado**. **Esto es un TEST del traspaso entre industrias, y si cae, cae del lado
de que el prior de `energy` era el bueno y el de `automotive` no generaliza.**

**`66-P3` — SONDA.** ≥8 de cada 10 sondas por nombre devolverán **0 on-function** en cabeza.
El relevo útil será el **VERBO del deber** (`dar de baja`, `desactivar`, `actualizar`) o el
**nombre del INSTRUMENTO**, no el sustantivo del plano. Cae si ≥3 de 10 dan señal.

**`66-P4` — REGIÓN (predicción regional nº 1, y se nombra como tal a propósito).** **LATAM
(Brasil/ANEEL) volverá a ser la región con el instrumento MEJOR ESPECIFICADO** de las cuatro
en este plano. Cae si otra región lo especifica mejor, o si Brasil no dice nada de la
actualización.

**`66-P5` — OFERTA REGIONAL (predicción regional nº 2).** **LATAM cerrará con 0 filas de
oferta abierta atribuidas** en este plano. Cae con ≥1.

**`66-P6` — NOMINACIÓN Nº 7 DEL `pase 65`, PUESTA A PRUEBA CONTRA MÍ MISMO.** De `66-P4` y
`66-P5` (las regionales) **caerá al menos una**, mientras que **≥70 % de las de método**
(`P1`, `P3`, `P7`–`P12`) se confirmarán. Es la hipótesis «las regionales fallan más» con su
tercer punto de datos. **Cae si las dos regionales aguantan, o si el método baja del 70 %.**

**`66-P7` — EL CASO (`65-L3`), QUE AHORA ES PELDAÑO OBLIGATORIO.** De los repos que adjudique,
**≥1** tendrá su `LICENSE` o su `README` alcanzable **sólo en minúsculas**. Cae con 0.

**`66-P8` — LA FRASE CONTRA EL NOMBRE (nominación nº 3, con umbral falsable).** Sobre una
muestra nueva de **≥8** ficheros de licencia leídos byte a byte, **≥1** discrepará entre
`grep -w 'MIT'` y la **FRASE DE CONCESIÓN**. Cae con 0 discrepancias en ≥8 ficheros.

**`66-P9` — DISPERSIÓN DE MERCADO.** Las cifras de consultoras para la magnitud de mercado
que mida este pase discreparán **≥1,5×** entre la más alta y la más baja. Cae por debajo.

**`66-P10` — LA PUERTA SE CORREGIRÁ A SÍ MISMA (`64-L13`).** La verificación en código
atrapará **≥1 defecto en el texto de ESTE pase** (convención, serie o fila) antes del commit
de ingesta. Cae con 0 — y si cae con 0, lo honesto es sospechar de la puerta, no celebrarla.

**`66-P11` — `G65-1`, LA DEUDA BARATA.** Si el *BC registry Portal* del RBI es consultable
por el público se resolverá en **≤2 consultas**; predigo que **NO se resolverá** ni con ésas
(sigue sin constar). Cae si queda establecido en ≤2 consultas, en cualquier sentido.

**`66-P12` — HUECO DE COBERTURA, HEREDADO Y NO REPARADO.** **Canadá y México seguirán
AUSENTES** de toda fuente de North America (séptimo pase consecutivo) y «NA» seguirá
significando «Estados Unidos» en este corpus. Cae si aparece fuente canadiense o mexicana.

---

## Lo que este sobre NO predice, y se dice para que no se me acredite después

- No predigo **qué** regulador escribe el deber: en 38 puertas esa variable no ha tenido
  patrón estable y fingir lo contrario sería retro-ajuste.
- No predigo el recuento exacto de ruido: se publica medido, no estimado.
- `66-P2` está escrita **a sabiendas de que contradice el historial local**. Si acierta, el
  mérito es del traspaso entre industrias; **si falla, el aprendizaje es que `automotive` no
  generaliza y que el prior-cero de `energy` estaba BIEN ESPECIFICADO** — que es información
  igual de útil y se publicará con esas palabras.
