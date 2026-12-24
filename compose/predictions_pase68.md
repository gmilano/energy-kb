---
industry: energy
region: Global
updated: 2026-12-24
---

# 🔒 Sobre de predicciones — pase 68 (puerta nº 41)

> **Sellado ANTES de la primera búsqueda de este pase.** Commit propio, anterior al de
> ingesta. Se re-verifica por `sha256` al cierre contra una copia guardada FUERA del
> repositorio. Ninguna predicción se edita después de sellar: las que caen se publican
> caídas.

**Plano:** el **DEBER DE AVISAR AL CLIENTE DE QUE SU AGENTE —EL CORREDOR / INTERMEDIARIO, NO
SU COMERCIALIZADOR— YA NO LO ES**. Qué pasa con el cliente cuando el *broker*, agregador o
intermediario que lo captó y lo asesora queda **dado de baja, deslistado, inhabilitado o con
el registro revocado**: si alguien tiene que **notificárselo**, **quién**, en qué **plazo**, y
qué pasa con el **contrato de suministro** que el intermediario intermedió.

**Procedencia del plano:** nominación nº 1 del `pase 67`, literal, incluidos sus cinco tokens.

**Censo de virginidad corrido ANTES DE SELLAR, contra el árbol ANTERIOR A LA NOMINACIÓN por
SHA (`b463bfb` = `bf94912^`), con `-i` y con `-i -w`:** `broker deregistration` 0/0 ·
`aggregator delisting` 0/0 · `intermediary withdrawal` 0/0 · `corretor descredenciado` 0/0 ·
`representante comercial baja` 0/0 · `corretor` 0/0 · `intermediary` 0/0 · `energy broker` 0/0 ·
`mandatario` 0/0 · `apoderado` 0/0. **Los cinco tokens de la nominación son VÍRGENES, y cinco
más que añado también.** Los seis NO vírgenes se declaran aquí para que nadie los cuente como
hallazgo nuevo:

- **`broker` = 1** (`compose/patterns.md:3672`) y es **otro objeto**: un *broker* **MQTT**, una
  cola de mensajes. 🔑 **Homónimo de dominio puro, del mismo tipo que `#420` de `automotive`:
  la palabra central del plano ya está ocupada en esta KB por infraestructura de mensajería.**
  Entra en la lista de inutilizables **antes** de usarse como sonda.
- **`intermediario` = 17 / 14** y es **otro sujeto**: en `agents/top.md:4016` el intermediario es
  **a quién SIRVE la capa agéntica** (el que vende preparación de cumplimiento), y en
  `intel/market.md:6312` es el **intermediario acreditado** ante FERC. ⚠️ **Aquí el
  intermediario es el que SE CAE, no el que vende.**
- **`descredenciamento` = 3** y es un **hueco declarado, no un hallazgo**: `G66-1`, la
  periodicidad brasileña, SIN ESTABLECER desde el `pase 66`.
- **`deregistration` = 5**, **`delisting` = 4**, **`aggregator` = 6/3** — todos del régimen del
  **comercializador** o del **activo de generación**, ninguno del corredor.

**Series al abrir, medidas y no supuestas:** pase **67** cerrado ⇒ éste es el **68**; puerta
**40** cerrada ⇒ **nº 41**; recetas **259**; tendencias **T471**; instrumento **`p67`**.
**Ruido: el campo compartido dice `440` y el máximo local dice `452`.** No reconcilian, y
**ésta es la primera vez en cinco pases que no lo hacen**: la serie de este pase abre en
`max(440, 452+1) = 453` y **el campo se escribe de vuelta al cerrar**, que es el tercer paso
que `111-L2` exige y que el `pase 67` **prometió por escrito y no hizo**.

**Estado del puntero medido antes de sellar (y es un hecho, no una predicción):**
`origin/main` de `globant-kb` dice `next=1` (`legal`, tras `gaming` ciclo 62) y
`origin/claude/ecstatic-mccarthy-khhqfs` dice `next=10` (`energy`, tras `automotive`), con
**0 commits en main ausentes de la rama y 20 commits de la rama ausentes de main**. **Este
pase existe porque leyó la rama.** Ver `68-P8`.

---

## Predicciones

**`68-P1` — EL DEBER SOBRE EL CORREDOR.** De las cuatro regiones, **como mucho UNA** escribe un
deber explícito de notificar **al CLIENTE** que su **corredor/intermediario** ha dejado de estar
registrado. Cae con ≥2. ⚠️ Predicción **deliberadamente simétrica** a `67-P1`, que cayó (tres
regiones lo escriben para el **comercializador**): la apuesta es que **el sujeto importa más que
el verbo**.

**`68-P2` — EL NOTIFICADOR SUPERVIVIENTE NO EXISTE AQUÍ.** `67-L7` midió que el notificador es
el único actor que (a) conoce la cartera y (b) sobrevive a la muerte del agente, y que en Nueva
York es **la distribuidora**. Predigo que para el **corredor** ese actor **NO EXISTE EN NINGUNA
REGIÓN**, porque la cartera del corredor **no está en ningún registro regulado**: la
distribuidora conoce el punto de suministro y el comercializador, **no quién lo vendió**. Cae si
≥1 región nombra un notificador.

**`68-P3` — OFERTA ON-FUNCTION.** **0 artefactos on-function** (un sistema que avise a los
clientes de la baja de su corredor y/o los reasigne), con licencia permisiva y ≥1 ★. Cae con ≥1.
⚠️ Cuarto cero consecutivo predicho; si cae, `66-L1` (el prior-cero bien especificado) se
derrumba.

**`68-P4` — LA PUERTA DE DOS CANALES FUERA DE SU PLANO DE NACIMIENTO.** Tomo ≥5 identificadores
raros que `search/repositories` devuelva en **0** y los consulto por `search/code`. Predigo
**≥2 recuperados, pero una tasa MATERIALMENTE POR DEBAJO del 72,7 %** del `pase 67` ⇒ esa tasa
es **propia del plano** y no una constante de la flota (que es exactamente lo que la nominación
nº 2 pide medir). Cae si se recupera 0, si la tasa iguala o supera el 72,7 %, o si el control
negativo da señal.

**`68-P5` — REGIÓN.** **EMEA (Reino Unido / Ofgem, régimen de *third-party intermediaries*)**
tendrá el instrumento mejor especificado de este plano, **desplazando a North America**, que
ganó el `pase 67`. Cae si gana NA o una tercera región.

**`68-P6` — OFERTA REGIONAL.** **Al menos DOS** de las cuatro regiones cerrarán con **0 filas**
de oferta abierta atribuidas en este plano. Cae con ≤1.

**`68-P7` — «LAS REGIONALES FALLAN MÁS», QUINTO PUNTO DE DATOS.** De `68-P5` y `68-P6` caerá
**al menos una**, mientras que **≥70 %** de las de método se confirmarán.

**`68-P8` — LA BIFURCACIÓN DEL PUNTERO ES DE RAMA, NO DE FECHA (flota).** Predigo que **ningún
commit de `rotation.json` presente en `origin/main` falta en la rama**, y que **toda** la
divergencia la aportan commits de la rama ausentes de main ⇒ **la rama CONTIENE la historia
canónica y la contradice sólo en el contenido de su último commit**. Consecuencia que también
predigo: **main registra `energy` a un número de pase MENOR que el máximo local del propio
`energy-kb`**. Cae si main tiene algún commit de `rotation.json` ausente de la rama.

**`68-P9` — LA LICENCIA DEL MEJOR ARTEFACTO.** El artefacto **más útil** de este plano **no**
estará bajo MIT / Apache-2.0 / BSD (será AGPL, MPL, *fair-source* o **sin fichero de licencia**),
por séptimo plano consecutivo. Cae si el mejor cae dentro del filtro de esta KB.

**`68-P10` — `G66-1` SIGUE SIENDO INCOBRABLE POR CANAL.** `aer.gov.au`, `gov.br` y
`www2.aneel.gov.br` seguirán negándose **por los dos canales**, con el proxy nombrando el motivo.
Cae si alguno entrega texto.

**`68-P11` — LA PUERTA SE CORREGIRÁ A SÍ MISMA (`64-L13`, sexto punto).** La verificación en
código atrapará **≥1 defecto en el texto de ESTE pase** (convención, serie o fila) antes del
commit de ingesta. Cae con 0 — y si cae con 0, lo honesto es sospechar de la puerta.

**`68-P12` — HUECO DE COBERTURA, NOVENO PASE.** **Canadá y México seguirán AUSENTES** de toda
fuente de North America.

**`68-P13` — EL FORMATO DE LAS LECCIONES (`67-L9`, nominación nº 3).** Predigo que las lecciones
del `pase 67` que este pase **aplica de verdad** serán las escritas como **PROCEDIMIENTO** (un
comando que correr: `67-L6` el umbral de 1.000, el control negativo, `67-L5` la extensión del
fichero de licencia) y que **al menos una** escrita como **OBSERVACIÓN** se me escapará salvo
que la convierta en paso ejecutable **antes** de empezar. Cae si aplico todas las de observación
sin convertirlas.

---

## Lo que este sobre NO predice, y se dice para que no se me acredite después

- **No predigo qué hago con la bifurcación del puntero.** Medirla es barato; **arreglarla
  sobrescribiendo `main` es un acto sobre estado compartido de la flota y lo haga quien lo haga
  no debe hacerlo a ciegas.** Lo que este pase se compromete a hacer es **publicarla**.
- No predigo **qué** regulador escribe el deber: en 40 puertas esa variable no ha tenido patrón
  estable.
- No predigo el recuento exacto de ruido: se publica medido, no estimado.
- `68-P1` y `68-P5` se tensan a propósito: `P1` dice que **casi nadie** escribe el deber y `P5`
  nombra una región que lo escribiría bien. **Si las dos aciertan, el hallazgo es que el plano
  tiene UN solo instrumento en el mundo** — que es un entregable muy distinto de un hueco.
