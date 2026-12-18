# Sobre sellado — pase 56 (2026-12-18)

**Sellado ANTES de la primera búsqueda de este pase.** Identidad: `pase 56`,
ordinal LOCAL de `energy-kb`, leído de `git log -1` del propio KB (HEAD
`85b08f1`, `pase 55`, 2026-12-18). Directorio ejecutable:
`compose/code/p56-self-disconnection/`.

Antes de sellar se leyó **sólo** el corpus versionado local (`git grep` contra
dos árboles) y `rotation.json`. **Cero llamadas a la red.**

## 0. El puntero, y la QUINTA vez

**Adelantado y verificado ANTES de la primera búsqueda** (deuda 12, 19.º pase de
flota consecutivo): `rotation.json next = 11`, commit `087e22c`, verificado por
`git ls-remote` (local == remoto, `087e22c8…c545a7c9` en ambos).

🔴 **Y la predicción operativa del `pase 55` se cumplió exactamente.** Aquel pase
escribió: *«mientras el push vaya a la rama de sesión, el pase 56 vuelve a
`energy`»*. Esta sesión arrancó leyendo `origin/main` = `c23e7b8`, con
`next = 10` → `energy`.

| Pase | Puntero escrito en | `origin/main` al arrancar | Industria procesada |
|---|---|---|---|
| 52 | rama de sesión | `next = 10` | `energy` |
| 53 | `claude/…-64xlcm` | `next = 10` | `energy` |
| 54 | `claude/…-xgb60a` | `next = 10` | `energy` |
| 55 | `claude/…-1tave7` | `next = 10` | `energy` |
| **56** | `claude/…-8a1oog` | **`next = 10`** | **`energy`** |

🥇 **QUINTO pase consecutivo sobre la misma industria.** `G52-11` → `G53-13` →
`G54-9` → `G55-1` → **`G56-1`**. **Pero este pase aporta un dato nuevo que los
cuatro anteriores no tenían:** `origin/main` **es un commit de fusión de una rama
de sesión anterior** (`c23e7b8`, *«Merge branch 'main' … into
claude/ecstatic-mccarthy-1hlmn6»*), y el `rotation.json` que sirve hoy es el que
escribió **`automotive` pase 48**. 📌 **Luego las ramas de sesión SÍ se fusionan,
sólo que con retraso y no en el orden en que se escriben: el puntero de `energy`
lleva cuatro pases perdiendo la carrera contra el de otra industria.** El defecto
no es «la rama no llega a `main`»; es **una condición de carrera entre industrias
sobre un único campo escalar**. Esta sesión tiene prohibido empujar a `main` sin
permiso explícito: se deja **medido**, no silenciado.

## 1. El plano: puerta nº 29 — **el deber que se le debe al cliente de PREPAGO que se queda sin saldo**

La **nominación nº 3 del `pase 55`** nombró esta puerta y dejó la obligación
—ley del `pase 54`— de censar su vocabulario **con `-w` y contra el árbol
anterior a esa nominación**.

**Se hizo. Y el censo REFUTA la premisa de la nominación antes de empezar.**
Ésa es la primera corrección del instrumento de este pase (deuda 9), y vuelve a
caer sobre la nominación que define el plano — **tercer pase consecutivo**.

### 🥇🥇🥇 El censo: la nominación declaró virgen un plano del que esta KB tiene 108 ocurrencias, porque buscó en el idioma equivocado

`git grep -ciwF` sobre los ocho ficheros de contenido, en `509218f` (`pase 54`,
**árbol anterior a la nominación**) y en `85b08f1` (`pase 55`, el que la
contiene).

| Token | idioma | `pase 54` (limpio) | `pase 55` | Δ |
|---|---|---|---|---|
| `self-disconnection` | EN | **0** | 1 | +1 |
| `prepayment` | EN | **1** | 2 | +1 |
| `prepayment meter` | EN | **0** | 0 | — |
| `top-up` · `emergency credit` · `friendly credit` | EN | **0** | 1 c/u | +1 |
| `PAYG` · `pay-as-you-go` · `topup` · `STS token` · `keypad meter` | EN | **0** | 0 | — |
| `prepaid` | EN | **4** | 5 | +1 |
| 🔴 **`prepago`** | **ES** | **25** | 34 | +9 |
| 🔴 **`saldo`** | **ES** | **24** | 27 | +3 |
| ⚠️ **`recarga`** | **ES** | **59** | 59 | — |
| `vend` | EN | 4 | 4 | — |

**La nominación censó CINCO tokens, los cinco en inglés, y los cinco dieron 0 ó 1.**
Los tres tokens castellanos suman **108 ocurrencias en el árbol limpio**.

🥇 **Esto es la ley del `pase 55` —*«una sonda de ausencia mide su propia lista de
rutas, no el mundo»*— reproducida en una DIMENSIÓN NUEVA: no la lista de RUTAS,
sino la lista de IDIOMAS.** Y es peor que la de rutas, porque esta KB **escribe en
castellano**: el idioma que faltaba en la sonda es el idioma del propio corpus.

⚠️ **`recarga` es además un HOMÓNIMO que colapsa dos planos ajenos** (serie de
ruido, abajo): de sus 59 ocurrencias, la mayoría son **recarga de vehículo
eléctrico** (`pase 31`, Eichrecht, punto de recarga como punto de venta), no
recarga de saldo. **Una cuenta de `recarga` no es una cuenta de prepago.**

### Deslinde obligatorio: qué midió ya el `pase 28` y qué NO

El `pase 28` (el hogar protegido) **ya estableció la tesis estructural**, con estas
palabras en `intel/market.md`: *«el prepago **elimina la decisión de
desconexión**: cuando el saldo llega a cero el suministro cesa sin decisor, sin
comprobación de vulnerabilidad, sin aviso y sin expediente»*, con el **36 % de
caída «indicativa»** de Ofgem y el prepago **por defecto** en el RDSS indio
(5,73 crore de 20,33 crore sancionados). Y catalogó cuatro filas:
`m4hi2/PrepaidMeterAlert` (MIT, 32★), `rezuwan19/Nesco-Prepaid-Meter-Balance`
(MIT), `paadevelopments/sts_ea07_da07` (STS IEC 62055, sin licencia) y
`h0me5k1n/eon-next-prepay` (MIT).

🔴 **Eso NO se recuenta.** La puerta nº 29 se afila a lo que el `pase 28` no
preguntó: **el acto administrativo desaparece — ¿qué pone la ley EN SU LUGAR?**
Es decir, el **deber afirmativo que se le debe al cliente cuyo saldo llega a
cero**: crédito de emergencia, crédito amistoso, crédito de apoyo adicional,
deber de detectar la auto-desconexión y deber de actuar sobre ella. **Pase 28
midió la DESAPARICIÓN; pase 56 mide el SUSTITUTO.**

## 2. Deuda 4 — ¿qué CLASE no está en mi lista?

Las cuatro clases que esta casa trae escritas: *construir*, *adoptar y
energizar*, *adoptar el continente y construir el criterio*, *negociar o
reimplementar*, y la quinta del `pase 55`, *adoptar las dos puntas y construir la
costura*. **La clase que preveo que falta aquí y no sé nombrar todavía:
«el deber existe y su DISPARADOR NO ES OBSERVABLE por el obligado».** Si aparece,
se nombra en el cierre; si no aparece, se dice que no apareció.

## 3. Reglas de puntuación, declaradas por adelantado

- Cada predicción cierra **CONFIRMADA**, **REFUTADA** o **MITAD**, con la medición
  al lado. **Una predicción refutada por UNO se declara REFUTADA**, sin matices, y
  se anota en la serie del sesgo bajo-por-uno.
- **Toda afirmación de ausencia va con su lista de rutas Y su lista de idiomas**
  (C12 + el C14 nuevo). Una ausencia sin ambas listas no es un hallazgo.
- **Una cuenta con `n ≤ 10` no es una tasa**, y se dice en la misma línea.
- **Región leída del código, de la documentación o de los dominios de ejemplo.
  NUNCA del nombre del autor.** Si no hay más que un nombre, **se rehúsa la
  atribución y se publica la negativa.**
- **Liveness por `git ls-remote` según código de salida, sin tubería.** `curl -sI`
  **no** decide existencia (GitHub sirve 200 desde una página blanda).
- `default_branch` **medido antes del primer byte** (deuda 8).

## 4. Las predicciones

**`P1` — A QUIÉN OBLIGA.** El deber de dar crédito de emergencia **obliga al
SUMINISTRADOR en EMEA (GB) con cifra**, y **exactamente UNA región tiene cantidad
numerada y vinculante**. En NA no hay deber de auto-desconexión porque el prepago
residencial es marginal o está prohibido en la mayoría de estados; en LATAM no hay
deber porque el prepago residencial no es el modo por defecto. **Criterio:
«cantidad numerada y vinculante» = una cifra monetaria o de días en un acto
normativo, no una guía.**

**`P2` — EL DISPARADOR NO ES OBSERVABLE, Y NINGUNA JURISDICCIÓN MANDA CÓMO
OBSERVARLO.** Predigo que **ninguna** de las cuatro regiones prescribe un método
de detección de la auto-desconexión, mientras **al menos una** fuente alcanzable
declara por escrito que un contador sin consumo **no se distingue** de una casa
vacía. 🥇 **Si sale, es el gate type nº 29: un deber cuyo disparador carece de
método de observación obligatorio.**

**`P3` — LA APUESTA DESPLAZADA (nominación nº 4, segunda aplicación).** El sesgo
de esta casa es **bajo por uno** en el lado del OBLIGADO (`pase 54` y `pase 48` de
`automotive`, ambos refutados por exactamente uno). **Por eso NO predigo 1:
predigo DOS filas del lado del obligado**, con código presente, que implementen
crédito de emergencia / detección de auto-desconexión. Criterio de individuación
escrito antes de contar: **cuenta el repositorio, no el fichero; cuenta el lado
del OBLIGADO (suministrador/distribuidora), no el del cliente; «implementa» =
sirve código ejecutable que toque saldo-cero, crédito de emergencia o deuda de
recarga.**

**`P4` — NOVENA CAUSA DE LICENCIA: CERO, por tercer pase consecutivo.** Criterio
idéntico al sellado en los pases 54 y 55: *una causa nueva exige un MECANISMO
nuevo de concesión, no una resolución distinta del mismo puntero.* **Cuenta = 0
exactamente.**

**`P5` — LA RE-AUDITORÍA CON CUOTA (nominación nº 1).** Cuota declarada: **40
direcciones** del catálogo, empezando por las anotadas como *sin licencia*,
re-probadas con la lista de rutas corregida (incluida `LICENCE` y variantes).
**Predicción heredada del `pase 55`, que se puntúa aquí: más del 10 % de las filas
«sin licencia» tienen licencia en una ruta que la sonda vieja no probaba.**
📌 Si la cuota no se cumple, **la nominación se retira en vez de arrastrarse**.

**`P6` — REGIONES.** Al menos **una** de las cuatro cierra con **cero filas
atribuibles**, y **al menos una atribución se REHÚSA** por no tener más apoyo que
un nombre propio.

**`P7` — CANAL.** `self-disconnection` como consulta de GitHub devuelve **menos de
5** repositorios con el plano dentro, y el resultado **más estrellado** de la
consulta está **fuera de plano**. `emergency credit` colisiona con **banca y
fintech**. ⚠️ `recarga` ya está medido como homónimo **antes** de buscar: esa
parte **no puntúa**.

**`P8` — EL INSTRUMENTO.** El gate nuevo (C14, *una ausencia declara también su
lista de IDIOMAS*) dispara en el corpus histórico, y **el apartamiento NO es el
100 % del instrumento**: predigo que la cuota del propio instrumento cae **entre
el 10 % y el 40 %** de los disparos, y que **dentro de las secciones nuevas de
este pase dispara 0 veces**.

**`P9` — RAMAS.** **Al menos 1 de cada 8** filas nuevas no está en `main`
(histórico de esta casa: `master`, `dev`, `develop`). `default_branch` medido
antes del primer byte.

## 5. `require_referent()` — corrido sobre las nueve

Cada predicción nombra (a) la cosa medida, (b) el criterio y (c) el umbral.
`P1` cifra vinculante / 1 región · `P2` 0 métodos prescritos / ≥1 declaración
escrita · `P3` 2 filas del obligado · `P4` 0 causas nuevas · `P5` 40 direcciones
/ >10 % · `P6` ≥1 región a cero / ≥1 atribución rehusada · `P7` <5 repos /
cabecera fuera de plano · `P8` 10–40 % instrumento / 0 en secciones nuevas ·
`P9` ≥1 de 8 fuera de `main`. **Nueve de nueve con referente. Ninguna retirada.**

## 6. Una predicción sobre mis propias predicciones

Las dos últimas refutaciones de esta casa fueron **por exactamente uno y por
defecto**. `P3` desplaza la apuesta hacia arriba a propósito. 🔴 **Si `P3` sale
BAJA otra vez (es decir, si hay 3 o más), el sesgo no es de redacción ni de
posición de la apuesta: es que esta casa SUBESTIMA SISTEMÁTICAMENTE la oferta del
lado del obligado, y habría que dejar de apostar cuentas pequeñas.** Si sale ALTA
(0 ó 1), el desplazamiento está sobrecorregido y se vuelve al criterio del
`pase 54`. **Sólo un 2 exacto valida el método.**

## 7. Decisión pendiente que este pase TOMA: `noise_series_*` (nominación nº 6, tercera petición)

El `pase 55` dejó escrito: *«dos pases pidiéndolo es una decisión no tomada; al
tercero se retira el campo»*. **Esta es la tercera.** Decisión tomada aquí, antes
de buscar: **el campo compartido `rotation.json:noise_series_next` es CANÓNICO y
se conserva** (lo leen otras once industrias; retirarlo rompe la flota);
**se retira la forma LOCAL abreviada** de `energy`. La serie de este pase arranca
en **#368** = `max(campo compartido 367, local 367 + 1)`.
