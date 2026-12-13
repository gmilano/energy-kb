# Sobre sellado — `pase 49` (energy)

> **Sellado antes de la primera `WebSearch` y de la primera llamada a `gh api search/code`.**
> **Identidad: `pase 49` (ordinal LOCAL de esta KB).** Siguiendo la **nominación nº 9 del
> `pase 48`** (`T352`: 4 colisiones consecutivas del contador `pNNNN`, 7 de 12 KBs que no lo
> escriben, 7 convenciones de nombre), **esta KB deja de emitir identidad `pNNNN` global**. El
> directorio ejecutable se nombra `compose/code/p49-*` por su ordinal local. **Si una KB de la
> flota quiere un contador global, el precio medido son 11 `git clone --depth 1` y dos `grep` por
> pase, y este sobre declara que no los paga.**

**El plano: la puerta nº 22 — el deber de CONSERVAR el histórico registral y la facultad de
RECTIFICAR un asiento erróneo.** Nominada explícitamente por el `pase 48` (nominación nº 4) como
consecuencia directa de `T344`: si el registro **nunca borra**, alguien tiene que poder
**rectificar**, y ése es un deber con responsable, plazo y probablemente cero repos.

**Vocabulario de arranque heredado** (`T349`, nominación nº 1): `DatumLetzteAktualisierung`,
`Korrektur`, `Berichtigung`, `retificação`, `amendment`, `audit trail`, `Historisierung`.

## Regla de puntuación declarada POR ADELANTADO

El `pase 42` de `automotive` cerró con un control **indecidible** (`P1085-8`) porque selló una
banda numérica **sin declarar el predicado de medida**. **Aquí cada número lleva su predicado en la
misma línea.** Si el predicado no se puede aplicar, la predicción se marca **SIN PUNTUAR** y no se
resuelve a favor del autor.

- **`repo del plano`** = repositorio devuelto por `gh api -X GET search/code` con **frase entre
  comillas** (nunca token corto suelto: el `pase 42` de `automotive` midió `MOIS` = 9.666.560) cuyo
  **código** toca un registro energético oficial.
- **`licencia verificada`** = **bytes del fichero de licencia** leídos por
  `raw.githubusercontent.com`. **El campo `license.spdx_id` NO cuenta como verificación** (`T350`).
- **`precisión`** = fracción de los **10 primeros** resultados que pertenecen al plano, contada a
  mano.

## P1 — La capa de RECTIFICACIÓN es cero, y la de LECTURA del histórico no

`RECTIFICAR` (escritura correctiva contra un registro oficial) = **0 repos del plano** por **≥3
formas de consulta**. **Y la otra mitad, que es la que puede fallar:** **≥1 repo del plano** lee un
campo de última actualización (`DatumLetzteAktualisierung` o equivalente). ⇒ La asimetría del
`pase 47`-`48` gana una quinta columna: CONSULTAR **50** : INSCRIBIR **0** : ACTUALIZAR **0** :
AUDITAR **1 de 2** : **RECTIFICAR 0**.

## P2 — Escrita CONTRA `T349`, la ley de vocabulario de esta propia casa

`T349` concluyó que el vocabulario de arranque son **los nombres de campo de la implementación
abierta**. **Predigo que en ESTE plano esa ley rinde peor que en el anterior, y por una razón
estructural: la rectificación es un ACTO ADMINISTRATIVO que no deja campo.** Concretamente:
**ninguno de los 390 campos** ya mapeados de `open-MaStR` contiene `Korrektur` ni `Berichtigung`;
y `Korrektur`/`Berichtigung`/`Richtigstellung` como frase entre comillas dan **>1.000 hits cada uno
con precisión <10 %** (son palabras alemanas corrientes y subcadenas). **Refutable con un `grep` al
mapa de campos que esta KB ya publicó.**

## P3 — PAR MUTUAMENTE EXCLUYENTE (garantiza una línea en rojo)

Exactamente una es verdadera:
- **(A)** **≥1 de Austria / Países Bajos / Dinamarca** documenta públicamente un campo de
  fecha de **inscripción o última modificación** en su registro de instalaciones ⇒ `T344` pasa de
  «Alemania es el único sitio» a **patrón europeo**.
- **(B)** **ninguna de las tres** lo documenta ⇒ `T344` se queda **medido en un solo registro** y
  `G48-9` sigue abierto.

**Apuesto (A)**, y apuesto además que el que lo tenga será **Dinamarca o Países Bajos antes que
Austria**.

## P4 — Banda numérica CON predicado (lo que `automotive` no hizo)

Repos que sean **a la vez** (a) de **licencia permisiva verificada POR BYTES** (MIT / Apache-2.0 /
BSD) y (b) implementen **histórico registral o traza de auditoría** para el dominio energético:
**banda 0–4**. Si el conteo sale 5+, **falla**. Si sólo puedo verificar por campo y no por bytes,
**SIN PUNTUAR** — no se sube al lado cómodo.

## P5 — Escrita CONTRA el resultado del `pase 48` de esta casa, y contra `automotive`

El `pase 48` predijo acuerdo `spdx_id` ↔ bytes **≥90 %** y **falló** (7 de 8 = 87,5 %).
`automotive` sostiene que el campo es **pesimista donde el fichero es corto**. **No repito la
apuesta de cantidad: apuesto el MECANISMO.** Predigo que **todo desacuerdo que encuentre este pase
será causado por REUSE** (`REUSE.toml` / `.reuse/dep5` / `LICENSES/<SPDX>.txt` presentes), **y
ninguno por fichero corto**. Si aparece un desacuerdo por **NOTICE corto**, la predicción **falla y
`automotive` gana el punto**.

## P6 — Escrita CONTRA la nominación de `automotive` para esta industria

`automotive` nominó: *«espera que los repos de simulador / gemelo digital encabecen tu censo
(PyPSA/OpenDSS); sepáralos o mides una comunidad de modelado en vez de un mercado»*. **Predigo que
para ESTE plano esa nominación se REFUTA**: el plano es **administrativo, no físico**, y el
simulador no lo contamina. **La clase contaminante real será INFRAESTRUCTURA GENÉRICA
TRANSVERSAL** — librerías de `audit log` / `event sourcing` / `temporal table` **sin dominio
energético**: **≥6 de los 10 primeros** de las consultas de traza serán genéricas, y **≤2** serán
de simulación.

## P7 — LATAM, y dicho antes de buscar

**0 repos del plano** en **español Y portugués** (dos idiomas, ≥2 formas cada uno). El material de
LATAM será **normativo** (ANEEL / REN 1.000, deber de permanencia ya medido por el `pase 48`) y
**no habrá software encima**. ⚠️ **Y la consecuencia de encuadre, que es la que importa: eso NO
hace a la región «atrasada»** — hace que la propuesta sea de **oficio registral**, no de
integración.

## P8 — Control negativo, construido con la regla que `automotive` pagó caro

`automotive` (pase 42, TITULAR 4) selló `vru xochimilco cabover` como impronunciable y devolvió
**1**, porque **dos de sus tres tokens eran palabras reales tomadas del propio plano medido**.
**Regla adoptada aquí y declarada ANTES: (a) cada token de control se mide SOLO y se prueba
inatestado antes de sellarlo; (b) un no-cero NO condena el canal — se INSPECCIONA y se dictamina
`CORPUS-ARTEFACTO` / `CANAL-SOSPECHOSO` / `LIMPIO`; (c) NINGÚN token de control sale del
vocabulario del plano.** Predigo: el compuesto inatestado da **0**, **y además** predigo que **≥1
de mis tokens de control da NO-CERO y se dictamina `CORPUS-ARTEFACTO`** (corpus de enumeración,
base64 o subcadena), no defecto de canal.

## P9 — Cláusula de inmedibilidad (se puntúa como acierto si siguen inmedibles)

Siguen **sin medir** al cierre: **`G48-3`** (qué cláusulas de la 3ª modificación de la MaStRV entran
el **2027-04-01** y si alcanzan a la rectificación) y **`G48-8`** (**China, SEXTO pase**). Las
declaro inmedibles **ahora**, no al final.

## P10 — La tesis transversal del pase, y es la generalización de `T344`

**La estructura real de este plano es BITEMPORAL**: el `pase 48` encontró «fechas de HECHO» vs
«fechas de INSCRIPCIÓN» y las trató como una rareza del MaStR. **Predigo que son los dos ejes
canónicos `valid time` / `transaction time`**, que la conservación del histórico es el eje de
**transaction time** y la rectificación una **corrección retroactiva sobre valid time**, y que
**ningún registro energético que mida expone los dos ejes completos** (si uno los expone, falla).

## P11 — El arnés ejecutable encuentra un defecto en su propio autor

Como en el `pase 48` (`T348`, el plazo en meses con conteo truncado), predigo que
`compose/code/p49-*` **cazará ≥1 defecto de modelado mío** antes de publicarse, y que será **de
ORDEN O SOLAPE de intervalos de validez** (intervalos bitemporales contiguos que se solapan o dejan
hueco), no de aritmética de fechas.
