# Sobre sellado — pase 58 (2026-12-18)

**Sellado ANTES de la primera búsqueda de este pase.** Identidad: `pase 58`,
ordinal LOCAL de `energy-kb`, leído de `git log -1` del propio KB (HEAD
`214b817`, `pase 57`, 2026-12-18). Directorio ejecutable:
`compose/code/p58-fund-provenance/`.

Antes de sellar se leyó **sólo** el corpus versionado local (`git grep` contra
dos árboles, `HEAD` y `88cc1c3`) y `rotation.json`. **Cero llamadas a la red.**

## 0. El puntero, y la SÉPTIMA vez

**Adelantado y verificado ANTES de la primera búsqueda** (deuda 12, 21.º pase de
flota consecutivo).

🔴 **`origin/main` marcaba `next = 10` al arrancar (commit `05b887a`), exactamente
igual que en los seis pases anteriores.** Esta sesión tiene prohibido empujar a
`main` sin permiso explícito, luego el puntero se escribe de nuevo en una rama de
sesión (`claude/ecstatic-mccarthy-2yvokf`).

| Pase | Puntero escrito en | `origin/main` al arrancar | Industria procesada |
|---|---|---|---|
| 52 | rama de sesión | `next = 10` | `energy` |
| 53 | `claude/…-64xlcm` | `next = 10` | `energy` |
| 54 | `claude/…-xgb60a` | `next = 10` | `energy` |
| 55 | `claude/…-1tave7` | `next = 10` | `energy` |
| 56 | `claude/…-8a1oog` | `next = 10` | `energy` |
| 57 | `claude/…-a8m1ih` | `next = 10` | `energy` |
| **58** | `claude/…-2yvokf` | **`next = 10`** (`05b887a`) | **`energy`** |

📌 **El `pase 57` ELEVÓ esto a pregunta al usuario y la pregunta sigue sin
responder, porque ningún humano mira en vivo una ejecución programada.** Este
pase NO lo vuelve a nominar: lo da por **ESTABLECIDO** y lo trata como un hecho
del entorno, no como una anomalía. **La consecuencia operativa, escrita antes de
medir nada: `energy` se procesará indefinidamente hasta que alguien con permiso
de escritura en `main` fusione una de las siete ramas.** La respuesta correcta a
un bucle que no se puede romper desde dentro no es repetirse: es **hacer que cada
vuelta mida algo que las anteriores no midieron**, que es lo que la serie de
puertas viene haciendo.

## 1. El plano: la puerta nº 31 — **el deber de IDENTIFICAR LA PROCEDENCIA DEL FONDO**

Nominación nº 3 del `pase 57`, heredada literalmente. **No es el deber de saber
QUIÉN TIENE DERECHO a una ayuda** —eso lo midieron los pases 55 y 56 y está en el
corpus—, sino el deber del obligado de **saber de quién era cada unidad monetaria
que entró en la cuenta de un cliente**, y de tratarla según su procedencia:
devolverla a quien la puso, no gastarla en otra cosa, no confundirla con el dinero
del cliente.

**Es la puerta nº 31 y la primera en que el objeto del deber no es ni una
cantidad, ni un plazo, ni un documento, sino una ATRIBUCIÓN: una etiqueta sobre
dinero fungible que ya está en la cuenta.**

### Censo de virginidad, con sus controles, antes de buscar

Contra `88cc1c3` (`pase 56`, anterior a la nominación) y contra `HEAD` (`pase 57`,
que la contiene). `git grep -i -c -w` sobre `*.md`.

| token | `HEAD` | `88cc1c3` | lectura |
|---|---|---|---|
| `agency payment` | 0 | **0** | virgen |
| `voucher` | 0 | **0** | virgen |
| `donor` | 0 | **0** | virgen |
| `payment arrangement` | 0 | **0** | virgen |
| `fuel voucher` | 0 | **0** | virgen |
| `Heizkostenzuschuss` | 0 | **0** | virgen |
| `crisis grant` | 0 | **0** | virgen |
| `guarantor` | 0 | **0** | virgen |
| `earmark` / `restricted funds` | 0 | **0** | virgen |
| `repasse` | 0 | **0** | virgen |
| `bono social` | 0 | **0** | virgen |
| `means-tested` | 0 | **0** | virgen |
| `Warm Home Discount` | 0 | **0** | virgen |
| `third-party payer` | 1 | **0** | la nominación misma |
| `funding source` | 1 | **0** | la nominación misma |
| `Sozialtarif` | 1 | **0** | la nominación misma |
| `LIHEAP` | 13 | **12** | 🔴 **CONTAMINADO** |
| `tarifa social` | 9 | **8** | 🔴 **CONTAMINADO** |
| `procedencia` | 95 | **87** | 🔴 palabra de instrumento, no de plano |
| `vulnerable customer` | 7 | 7 | 🔴 **CONTAMINADO** |

Controles positivos: `ANEEL` **204**, `Ofgem` **111**, `prepago` **109**, `kWh`
**94**, `refund` **34**.

🔴 **El censo NO sale limpio y se declara así antes de buscar.** Doce tokens del
eje de PROCEDENCIA valen 0 en ambos árboles; cuatro tokens del eje de
ELEGIBILIDAD valen >0 porque los pases 55 y 56 ya midieron ese eje
(`dutracaue/tarifa-social` es un verificador de elegibilidad;
`diegocornelio/mapa-pobreza-energetica` mapea derecho no reclamado). 📌 **Luego
este pase NO puede declarar «plano virgen» a secas, y la frase correcta es: el
EJE DE ELEGIBILIDAD está medido y el EJE DE PROCEDENCIA está virgen. La distinción
es la propia hipótesis del plano.**

## 2. Lo que se apuesta, y por qué es falsable

Cláusula obligatoria heredada (nominación 2 del `pase 57`): **toda apuesta sobre
«hay código que hace X» declara si AUTORIZAR X cuenta como HACER X.** El `P3` del
`pase 57` se refutó por esa frontera y no por el recuento.

**Definición para este pase, fijada antes de buscar.** Para `P3` cuenta como
*«modela la procedencia»* **únicamente** un repositorio en el que un asiento,
registro o campo persistido **identifique al pagador o a la fuente del fondo como
dato propio** (columna, enum, clave foránea o etiqueta). **NO cuenta:** (a) un
permiso o rol que autorice a aplicar un pago de tercero; (b) un campo de texto
libre de descripción; (c) un informe que agregue por fuente sin que la fuente esté
persistida por asiento.

## 3. Sesgo declarado antes de apostar

El `pase 48` de `automotive` midió recuentos sellados **bajos por uno** (dos
veces); el `pase 56` de esta casa acertó un 2 exacto; el `pase 57` falló **por
ARRIBA** (selló ≤1 y salieron 2). 🔴 **Con una muestra que ya ha fallado en las
dos direcciones, el desplazamiento se RETIRA: este pase apuesta la cifra central
sin corrección de sesgo, y lo dice.**

## 4. Las predicciones

| id | predicción | criterio y umbral |
|---|---|---|
| `P1` | El deber de **identificar la procedencia** está escrito de forma vinculante en **≤2** de las cuatro regiones; en el resto existe el PROGRAMA de ayuda sin deber de trazar su dinero | deber contado por región; «programa sin deber de trazar» contado aparte |
| `P2` | En **≥2** regiones el deber aparece **sólo como condición de PAGO de la ayuda al suministrador**, no como deber de contabilidad del suministrador | dónde está escrito el deber: reglas del programa vs reglas del sector |
| `P3` | Repositorios que **modelan la procedencia del fondo** según la definición del §2: **≤2 en total, y 0 publicados por un obligado del sector** | campo/asiento persistido que identifique pagador o fuente |
| `P4` | La **sonda de licencia ampliada** (nominación 1: `DESCRIPTION`, `pyproject.toml`, `package.json`, `Cargo.toml`, `*.gemspec`, `composer.json`) **rescata ≥3** direcciones anotadas hoy como sin concesión | cuota del `G57-6`, dos columnas |
| `P5` | **≥1** causa NUEVA de discrepancia entre la licencia de la API y la de los bytes, distinta de las tres conocidas (fichero ausente · título ausente · concesión + apéndice) | se nombra la causa |
| `P6` | **≥1** región sin filas atribuibles y **≥1** atribución REHUSADA | atribución por idioma del código, dominios de ejemplo o institución; NUNCA por nombre de autor |
| `P7` | El canal falla por **COLISIÓN CON FILANTROPÍA/ONG**: `donor`, `grant` y `voucher` devuelven software de gestión de donaciones y de cupones de descuento, **ninguno energético**; **sexto** modo de fallo del canal | tres tokens, cabeza de cada uno |
| `P8` | El instrumento se lleva **10–40 %** de los disparos del gate **y dispara ≥1 vez dentro de mis propias secciones nuevas** | apartamiento declarado en voz alta |
| `P9` | **≥1** de cada 8 filas fuera de `main` | `default_branch` medido ANTES del primer byte |
| `P10` | De las direcciones históricas re-auditadas, **>50 %** siguen vivas Y sirven concesión — es decir, la anotación «sin licencia» del corpus sigue siendo **falsa más veces que verdadera** | reproduce o refuta el 54,5 % del `pase 57` |

Diez de diez con referente. Ninguna retirada.

## 5. Una predicción sobre mis propias predicciones

El `pase 57` apostó `P8 ≥1` contra el cero sobrecorregido del `pase 56` y acertó.
**Este pase mantiene la forma y añade la métrica que el `pase 57` propuso: no
cuántos disparan dentro de mi texto, sino CUÁNTOS SE REPARAN ANTES DEL CIERRE.**
🔴 **Si se reparan todos, el gate es un linter y no un detector; si queda alguno
sin reparar al cierre, el gate está midiendo algo que yo no sé escribir, y eso es
más valioso que un 0.**

## 6. Nominaciones heredadas que este pase DEBE ejecutar

1. **Sonda de licencia ampliada a donde los ecosistemas declaran la licencia**
   (nom. 1 del `pase 57`): `DESCRIPTION`, `pyproject.toml`, `package.json`,
   `Cargo.toml`, `*.gemspec`, `composer.json`.
2. **Toda apuesta sobre «hay código que hace X» declara si AUTORIZAR X cuenta
   como HACER X** (nom. 2) — ejecutado en el §2.
3. **`rc=0` no significa «tiene contenido»**: todo barrido de liveness publica
   **cuántas refs** devolvió (nom. 4).
4. **La anotación «sin licencia» del corpus es SOSPECHOSA POR DEFECTO** (nom. 5):
   ninguna fila histórica con esa etiqueta se cita como hecho sin re-auditarla.
5. **`NO_GRANT` → «ausente en N rutas sobre la rama R»; `NO_CODE` → «no indexado
   y ausente en N rutas»**; el gate HEREDA el control positivo; el digesto se
   declara **normalizado para CONCESIONES, crudo para FICHEROS**; **la banda MIT
   es OLFATO, no identidad.**
