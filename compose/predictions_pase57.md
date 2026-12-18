# Sobre sellado — pase 57 (2026-12-18)

**Sellado ANTES de la primera búsqueda de este pase.** Identidad: `pase 57`,
ordinal LOCAL de `energy-kb`, leído de `git log -1` del propio KB (HEAD
`88cc1c3`, `pase 56`, 2026-12-18). Directorio ejecutable:
`compose/code/p57-credit-refund/`.

Antes de sellar se leyó **sólo** el corpus versionado local (`git grep` contra
dos árboles) y `rotation.json`. **Cero llamadas a la red.**

## 0. El puntero, y la SEXTA vez

**Adelantado y verificado ANTES de la primera búsqueda** (deuda 12, 20.º pase de
flota consecutivo): `rotation.json next = 11`, commit `30a9ce3`, verificado por
`git ls-remote` (local == remoto, `30a9ce35…15ccf87f` en ambos).

🔴 **En `refs/heads/claude/ecstatic-mccarthy-a8m1ih`, NO en `origin/main`**, que
marcaba `next = 10` al arrancar. **SEXTA sesión consecutiva** (`G57-1`).

| Pase | Puntero escrito en | `origin/main` al arrancar | Industria procesada |
|---|---|---|---|
| 52 | rama de sesión | `next = 10` | `energy` |
| 53 | `claude/…-64xlcm` | `next = 10` | `energy` |
| 54 | `claude/…-xgb60a` | `next = 10` | `energy` |
| 55 | `claude/…-1tave7` | `next = 10` | `energy` |
| 56 | `claude/…-8a1oog` | `next = 10` | `energy` |
| **57** | `claude/…-a8m1ih` | **`next = 10`** (`c23e7b8`) | **`energy`** |

El `pase 56` estableció el mecanismo: `origin/main` sirve hoy el `rotation.json`
que escribió **`automotive` pase 48**, y las ramas de sesión se fusionan con
retraso y fuera de orden. 📌 **Este pase añade el dato que falta para cerrar el
diagnóstico: `automotive` pase 48 SÍ consiguió llegar a `origin/main`** (commit
`af78558`, *«pointer ahead to energy»*), **luego la asimetría no es de la flota
sino de la AUTORIZACIÓN POR SESIÓN: unas sesiones tienen permitido `main` y
otras no.** Esta sesión tiene prohibido empujar a `main` sin permiso explícito.
**Se deja medido, no silenciado, y se ELEVA a pregunta al usuario** en vez de
nominarse por séptima vez: seis pases es suficiente evidencia.

## 1. El plano: puerta nº 30 — **el deber de DEVOLVER EL SALDO NO CONSUMIDO al cliente de prepago que se marcha**

Nominación nº 3 del `pase 56`, con la obligación de censar el vocabulario
**con `-w`, EN LOS CUATRO IDIOMAS DEL CORPUS y contra el árbol ANTERIOR a esa
nominación** (`85b08f1` = `pase 55`), comparado con el que la contiene
(`88cc1c3` = `pase 56`).

### El censo: el plano es VIRGEN, y esta vez el censo se hizo en cuatro idiomas desde el principio

`git grep -ciwF` sobre los ocho ficheros de contenido.

| Token | idioma | `pase 55` (limpio) | `pase 56` | Δ |
|---|---|---|---|---|
| `refund` | EN | **0** | 2 | +2 |
| `devolución` | ES | 2 | 6 | +4 |
| `reembolso` | ES | 3 | 5 | +2 |
| `restituição` | PT | **0** | 1 | +1 |
| `Erstattung` | DE | **0** | 1 | +1 |
| `final bill` | EN | **0** | 1 | +1 |
| `factura final` | ES | 1 | 2 | +1 |
| `credit balance` | EN | **0** | 1 | +1 |
| `saldo a favor` | ES | **0** | 1 | +1 |

Controles positivos en el mismo barrido: `prepago` **72**, `disconnection`
**25**, `OCMF` **120**.

🥇 **Seis de nueve tokens a CERO antes de la nominación, y todo el Δ es la
nominación misma.** El `pase 56` descubrió que su censo había declarado virgen un
plano con 108 ocurrencias por buscar en un solo idioma; **aplicada la corrección,
el plano de hoy resiste el censo multilingüe.** Primera vez que esta casa valida
una virginidad en vez de desmentirla.

### Las cinco ocurrencias previas, leídas una por una

- `market.md:3927` — *«cambio de suministrador lento, factura o devolución final
  tardía»*, dentro del plano de los GSOP de Ofgem. 🔴 **ÚNICO vecino real, y está
  en la jurisdicción que el `pase 56` midió SIN CIFRA.**
- `market.md:11616` — **CONAMA 401/2008**, *«flujo de devolución»* de metales de
  baterías. **Homónimo: logística inversa, no dinero.**
- `market.md:116 · 294 · 3907` — `reembolso` **DE LOS COSTES DEL PROPIO CORTE**.
  🥇 **El dinero va en DIRECCIÓN CONTRARIA: lo paga el cliente al obligado.**
- `patterns.md:1299` — *«factura final»* como argumento de ahorro. Fuera de plano.

📌 **De aquí sale la dimensión que esta casa nunca ha separado: la DIRECCIÓN del
dinero.** Veintinueve puertas midieron deberes de hacer, de avisar, de publicar y
de compensar; **la nº 30 es la primera en que el obligado tiene que DEVOLVER algo
que ya cobró y que nunca fue suyo.**

## 2. Deuda 4 — ¿qué CLASE no está en mi lista?

Las clases que este KB sabe reconocer: *recurso*, *permiso*, *plazo*, *umbral*,
*indicador*, *importe*, *dataset*, *criterio adaptable*, *unidad*. La clase que
la nº 30 puede traer y no está: **el SALDO RESIDUAL — una cantidad que existe en
los libros del obligado, pertenece al cliente, y cuya devolución puede estar
condicionada a un MÍNIMO (por debajo del cual no se devuelve nada).** Si aparece
un umbral de minimis, es una clase nueva y se declara.

## 3. Reglas de puntuación, declaradas por adelantado

Una predicción es **CONFIRMADA** sólo si se cumplen todas sus partes;
**MITAD** si se cumple una de dos; **REFUTADA** en otro caso. Un recuento sellado
se juzga por el número exacto, no por el sentido. **Ninguna predicción se retira
después de buscar.**

⚠️ **Sesgo declarado antes de apostar:** el `pase 48` de `automotive` midió que
sus recuentos sellados salían **bajos por uno**; el `pase 56` de esta casa acertó
un **2 exacto** y validó el desplazamiento hacia arriba. **Se mantiene el
desplazamiento.**

## 4. Las predicciones

| id | predicción | criterio y umbral |
|---|---|---|
| `P1` | El deber de devolver existe en **las cuatro** regiones, pero **≤1** fija un PLAZO en días | deber contado por región; plazo vinculante en días contado por región |
| `P2` | En **≥3** regiones el deber NO cuelga del prepago sino de la **FACTURA FINAL / cierre de cuenta** | dónde está escrito el deber, por región |
| `P3` | Filas del lado del obligado con código que **calcule o ejecute una devolución**: **1 exacta** | repos con función de *refund* / saldo residual, no de recarga |
| `P4` | **0** causas NUEVAS de `NOASSERTION` entre las licencias leídas por bytes | causas conocidas: fichero ausente · título ausente (BSD) · concesión + apéndice de alcance |
| `P5` | De las **44** direcciones restantes del `G56-9`, **>10 %** resultan tener licencia | cuota: las 44, re-auditadas por `raw` con ≥8 rutas |
| `P6` | **≥1** región sin filas atribuibles y **≥1** atribución REHUSADA | atribución por idioma del código, dominios de ejemplo o institución; NUNCA por nombre de autor |
| `P7` | `refund` como token de canal **colisiona con pagos/comercio**, la cabeza ordenada por estrellas cae FUERA de plano, y el techo de estrellas en plano es **≤50★** | tres partes |
| `P8` | El instrumento se lleva **10–40 %** de los disparos **y dispara ≥1 vez dentro de mis propias secciones nuevas** | apartamiento declarado en voz alta |
| `P9` | **≥1** de cada 8 filas fuera de `main` | `default_branch` medido ANTES del primer byte |
| `P10` | **≥1** reproducción de *«`search/code` dice 0 y `raw` sirve el fichero»* | presencia por dos canales, ausencia por ninguno |

Cada predicción nombra (a) la cosa medida, (b) el criterio y (c) el umbral.
**Diez de diez con referente. Ninguna retirada.**

## 5. Una predicción sobre mis propias predicciones

`P8` cambia de forma a propósito. El `pase 56` predijo **cero** disparos dentro
de su propio texto y salieron **22**; la lección no fue *«el texto era malo»* sino
**que un cero sobre el propio texto es una apuesta que esta casa no sabe ganar**.
Así que hoy se apuesta **≥1 y se declara el número**. 🔴 **Si sale 0, la apuesta
estaba sobrecorregida y el `pase 56` fue un accidente; si sale >0, queda
establecido que el gate SIEMPRE muerde a quien lo escribe, y la métrica útil pasa
a ser cuántos se reparan antes del cierre, no cuántos disparan.**

## 6. Nominaciones heredadas que este pase DEBE ejecutar

1. **`NO_GRANT` → «ausente en N rutas sobre la rama R»; `NO_CODE` → «no indexado
   por `search/code` y ausente en N rutas»** (nominación 1 del `pase 56`).
2. **Dos columnas: causa de concesión vs modo de fallo del detector** (nom. 2).
3. **El gate HEREDA el control positivo, no lo reinventa** (nom. 4).
4. **El digesto se declara: normalizado para CONCESIONES, crudo para FICHEROS**
   (nom. 5).
5. **La banda MIT es OLFATO, no identidad** (nom. 6). No se rechaza ninguna
   licencia por longitud.
