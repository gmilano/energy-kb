---
industry: energy
region: Global
updated: 2026-12-24
---

# 🔒 Sobre de predicciones — pase 67 (puerta nº 40)

> **Sellado ANTES de la primera búsqueda de este pase.** Commit propio, anterior al de
> ingesta. Se re-verifica por `sha256` al cierre contra una copia guardada FUERA del
> repositorio. Ninguna predicción se edita después de sellar: las que caen se publican
> caídas.

**Plano:** el **DEBER DE AVISAR AL CLIENTE DE QUE SU AGENTE YA NO LO ES** — qué pasa con el
cliente cuando el agente que lo atendía queda dado de baja, suspendido o deslistado: si
alguien tiene que **notificárselo**, en qué **plazo**, **quién** lo notifica (regulador o
principal), y si se le asigna un **agente sucesor**.

**Procedencia del plano:** nominación nº 2 del `pase 66`, literal. **Censo de virginidad
corrido ANTES de sellar, contra el árbol ANTERIOR a la nominación por SHA
(`0548642` = `f799f33^`), con `-i` y con `-i -w`:** `agent termination notice` 0 ·
`customer reassignment` 0 · `orphaned customer` 0 · `notificación de baja` 0 ·
`notificacion de baja` 0 · `successor agent` 0 · `successor` 0 · `reassignment` 0 ·
`delisting notice` 0 · `customer notification` 0 · `transfer of customers` 0.
**11 de 13 VÍRGENES.** Los dos no vírgenes se declaran aquí para que nadie los cuente como
hallazgo nuevo:

- **`huérfano` = 2**, y es **otro objeto**: `Receta 234`, «detector de **saldo** huérfano»
  (dinero, no cliente). Es homónimo exacto del `orphaned customer` de la nominación, y por
  eso el token entra en la lista de inutilizables antes de usarse.
- **`aviso de baja` = 2** (`intel/market.md:6232`, `intel/trends.md:8716`), del **`pase 48`**,
  y es **otro sujeto**: allí quien se da de baja es una **instalación de generación**
  (Luisiana 30 días, Maryland 30 días, RCMU 30 días, California sin plazo) y a quien se avisa
  es **el estado o la utility**. ⚠️ **Aquí el que se da de baja es un AGENTE y a quien hay que
  avisar es el CLIENTE.** Ningún plazo de aquellos cuatro cuenta para este plano.

**Series al abrir, medidas y no supuestas:** ruido **440** (campo compartido `440` = máximo
local `440`, **cuarto pase consecutivo en que ese campo cuadra**), recetas **256**,
tendencias **T461**, puerta **39**, pase **66**.

---

## Predicciones

**`67-P1` — EL DEBER DE NOTIFICAR AL CLIENTE.** De las cuatro regiones, **como mucho UNA**
escribe un deber explícito de **notificar al CLIENTE** que su agente ha dejado de serlo. Cae
si ≥2 lo escriben. (La asimetría que predigo: se regula la relación regulador↔principal y
principal↔agente, y el cliente queda fuera del triángulo.)

**`67-P2` — EL AGENTE SUCESOR.** **NINGUNA** de las cuatro regiones obliga a asignar un agente
sucesor ni a trasladar la cartera. Cae con ≥1. ⚠️ Es una predicción de cero sobre la LEY, no
sobre la oferta, y por eso no la cubre el escarmiento de `66-L1`.

**`67-P3` — OFERTA ON-FUNCTION, CON EL PRIOR YA CORREGIDO.** Predigo **0 artefactos
on-function** (un sistema que notifique a clientes la baja de su agente y/o los reasigne, con
licencia permisiva y ≥1 ★). ⚠️ **Vuelvo al prior-cero a propósito:** `66-L1` estableció que el
prior-cero de `energy` está BIEN especificado porque el obligado (banco, distribuidora) **no
escribe software como oficio**. Cae con ≥1 — y si cae, `66-L1` queda en entredicho a los dos
pases de publicarse.

**`67-P4` — FALSIFICAR `66-L1` BUSCANDO LA CUENCA MIXTA (nominación nº 5).** Busco a propósito
un contraejemplo: un artefacto on-function cuyo autor **sí** escriba software como oficio
(CRM, telco, SaaS de atención) aplicado al deber energético. Predigo que **el adyacente
existirá y el on-function no**: ≥3 artefactos de **reasignación de cartera / notificación de
baja** en dominios de software (CRM, telco, SaaS), y **0** en el dominio del obligado
energético. Cae si el contraejemplo aparece, o si el adyacente tampoco existe.

**`67-P5` — REGIÓN (regional nº 1).** **LATAM (Brasil/ANEEL) dejará de ser la región con el
instrumento mejor especificado en este plano**, y pasará a serlo **APAC (India/RBI)**, porque
este plano es sobre el CLIENTE y el `pase 66` midió que es India quien tasa el **estado y la
fecha** del agente. Cae si LATAM vuelve a ganar, o si gana una tercera región.

**`67-P6` — OFERTA REGIONAL (regional nº 2).** **Al menos DOS de las cuatro regiones cerrarán
con 0 filas de oferta abierta atribuidas** en este plano. Cae con ≤1.

**`67-P7` — «LAS REGIONALES FALLAN MÁS», CUARTO PUNTO DE DATOS.** De `67-P5` y `67-P6` caerá
**al menos una**, mientras que **≥70 %** de las de método (`P1`–`P4`, `P8`–`P12`) se
confirmarán. Cae si las dos regionales aguantan, o si el método baja del 70 %.

**`67-P8` — `search/code`, LA DEUDA MÁS BARATA DE LA FLOTA (`G1153-4` de `automotive`).**
Tomo ≥4 identificadores que `search/repositories` devuelva en **0** y que se sepa que EXISTEN
dentro de ficheros, y los consulto por `search/code`. Predigo que **≥2 aparecerán** ⇒ todo
«devuelve cero» histórico de esta KB midió **NOMBRES, no PRESENCIA**. Control negativo
obligatorio: un identificador inventado, que debe seguir dando 0. Cae si <2 aparecen o si el
control negativo da señal.

**`67-P9` — `agent` RETIRADO COMO TOKEN (`66-L3`, nominación nº 4).** Si uso `agent` en una
consulta de código, la cabeza será **tooling de IA**, no sector energético, en **≥8 de 10**
filas. Cae con ≥3 filas sectoriales. (Lo mido una vez y lo retiro; no lo redescubro.)

**`67-P10` — LA PUERTA SE CORREGIRÁ A SÍ MISMA (`64-L13`, quinto punto).** La verificación en
código atrapará **≥1 defecto en el texto de ESTE pase** (convención, serie o fila) antes del
commit de ingesta. Cae con 0 — y si cae con 0, lo honesto es sospechar de la puerta.

**`67-P11` — `G66-1` POR OTRO CANAL (nominación nº 3).** El texto de ANEEL REN nº 1174 **no**
se descargará tampoco por `gov.br` desde esta sesión: predigo que la denegación es **del canal
de la sesión y no del host**, repitiendo `G1153-1` de `automotive` (13 pases, denegación
independiente del canal). Cae si el texto se descarga.

**`67-P12` — HUECO DE COBERTURA, OCTAVO PASE.** **Canadá y México seguirán AUSENTES** de toda
fuente de North America y «NA» seguirá significando «Estados Unidos» en este corpus. Cae si
aparece fuente canadiense o mexicana.

---

## Lo que este sobre NO predice, y se dice para que no se me acredite después

- No predigo **qué** regulador escribe el deber: en 39 puertas esa variable no ha tenido
  patrón estable y fingir lo contrario sería retro-ajuste.
- No predigo el recuento exacto de ruido: se publica medido, no estimado.
- `67-P3` y `67-P5` se contradicen en espíritu a propósito: `P3` dice que la oferta es cero
  **porque el obligado no programa**, y `P5` mueve el mejor instrumento a la región con MÁS
  software del plano. **Si las dos aciertan, entonces la calidad del instrumento legal y la
  existencia de oferta abierta son independientes**, que es lo contrario de lo que esta KB
  viene suponiendo al proponer productos.
