# Sobre sellado — pase 55 (2026-12-18)

**Sellado ANTES de la primera búsqueda de este pase.** Identidad: `pase 55`,
ordinal LOCAL de `energy-kb`, leído de `git log -1` del propio KB (HEAD
`509218f`, `pase 54`, 2026-12-18). Directorio ejecutable:
`compose/code/p55-reconnection-duty/`.

Antes de sellar se leyó **sólo** el corpus versionado local y `rotation.json`.

## 0. El puntero, y la cuarta vez que esta casa lo dice

**El puntero se adelantó y se verificó ANTES de la primera búsqueda** (deuda 12,
18.º pase de flota consecutivo): `rotation.json next = 11`, commit `c81056a`,
verificado por `git ls-remote` (local == remoto, `c81056a…b9154f26` en ambos).

🔴 **Y esta vez el defecto ya no se predice: se mide en el propio arranque.** El
`pase 54` dejó escrito que si el puntero vive en una rama y la flota lo lee de
`main`, *«el próximo pase horario reprocesa `energy`»*. **Esta sesión arrancó
leyendo `origin/main` con `next = 10` → `energy`.** Es decir:

| Pase | Puntero escrito en | `origin/main` quedó en | Industria procesada |
|---|---|---|---|
| 52 | `claude/…-64xlcm`? (`G52-11`) | `next = 10` | `energy` |
| 53 | `claude/…-64xlcm` | `next = 10` | `energy` |
| 54 | `claude/…-xgb60a` | `next = 10` | `energy` |
| **55** | `claude/…-1tave7` | **`next = 10` al arrancar** | **`energy`** |

🥇 **Cuatro pases consecutivos sobre la misma industria.** `G52-11` → `G53-13` →
`G54-9` → **`G55-1`**, y ahora con la consecuencia consumada en vez de anunciada.
**Predicción operativa, no puntuada: mientras el push vaya a la rama de sesión,
el pase 56 vuelve a `energy`.** No está en mi mano arreglarlo: esta sesión tiene
prohibido empujar a `main` sin permiso explícito, así que se deja **escrito y
medido**, no silenciado.

## 1. El plano de este pase: puerta nº 28, y hubo que AFILARLA antes de sellar

La **nominación nº 3 del `pase 54`** nombró la puerta nº 28 como *«el deber de NO
CORTAR EL SUMINISTRO al cliente protegido, y de reconectar en plazo»*, y añadió
—ley nueva de ese mismo pase— *«vocabulario **sin censar todavía**: hacerlo con
`-w` Y contra el árbol anterior a esta nominación»*.

**Se hizo, y el censo obliga a partir la puerta en dos mitades con resultados
opuestos.** Ésa es la primera corrección del instrumento de este pase (deuda 9),
y cae otra vez sobre la nominación que define el plano:

### Censo con frontera de palabra, contra DOS árboles

`git grep -ciwF` sobre los ocho ficheros de contenido, en `55c7202` (`pase 53`,
**el árbol ANTERIOR a la declaración**) y en `HEAD` (`pase 54`, el árbol que la
contiene). 🟢 **Medible por primera vez: el clon se hizo con `--depth 50`, que es
exactamente lo que pedía la nominación nº 4. `G54-1` queda CERRADA.**

| Token | `pase 53` (limpio) | `HEAD` (`pase 54`) | Δ |
|---|---|---|---|
| `disconnection` | **5** | 6 | +1 |
| `disconnect` | **4** | 4 | — |
| `moratoria` | **11** | 11 | — |
| `moratorium` | **3** | 3 | — |
| `LIHEAP` | **7** | 7 | — |
| `vulnerable customer` | **4** | 4 | — |
| `arrears` | **3** | 3 | — |
| `shutoff` | **2** | 2 | — |
| `Priority Services Register` | **2** | 3 | +1 |
| `prepayment` | **1** | 1 | — |
| `reconnect` | **1** | 1 | — |
| `reconnection` | **0** | 0 | — |
| `religação` · `self-disconnection` · `shut-off` | **0** | 0 | — |
| `protected customer` · `Abschaltung` · `Liefersperre` · `Grundversorgung` | **0** | 0 | — |
| `corte de suministro` | **0** | 1 | +1 |
| `Rule 2020` | **0** | 1 | +1 |

**Totales: 43 ocurrencias en el árbol limpio, 47 en `HEAD`.** Controles positivos:
`SAIDI` 51 · `ANEEL` 181 · `Ofgem` 72 · `PUCSL` 10 · `complaint` 14.

🥇🥇🥇 **Y aquí está el resultado que parte la puerta.** En el `pase 54` las doce
ocurrencias del censo **eran todas la declaración de su propia virginidad**. Aquí
**sólo 4 de 47 lo son** (las cuatro Δ, todas obra de la nominación nº 3). **Las
otras 43 son contenido real y anterior** — y localizadas una a una:

- `intel/market.md` (árbol limpio, línea **1105**): **`#### 🆕 Pase 28 (2026-12-02) —
  North America · el hogar protegido: la moratoria aplaza el corte y no toca la
  deuda, y los dos datasets que lo miden son inlicenciables`**. Trae ya la
  morosidad (≈23–25 mM USD), 1 de cada 6 hogares, **desconexiones 3,0 M (2023) →
  3,5 M (2024) → 4,0 M (2025)**, LIHEAP −34 %, **19 estados + DC con protección y
  31 sin ninguna estival**, `enjlab/Utility_Disconnections` y
  `Energy-Equity-Project/eep-lead-updated-2024-est` ambos **sin licencia**, y una
  oportunidad que dice literalmente *«probar que el corte fue legal»*.
- `agents/top.md:329-331` — el censo del **propio `pase 28`**, que declaró
  entonces `disconnection` 0, `moratorium` 0, `vulnerable customer` 0, `arrears` 0,
  `LIHEAP` 0, `prepayment` 0 y *«Plano virgen»*. **Hoy esos mismos tokens valen
  5, 3, 4, 3, 7 y 1 — y la mayor parte de ese crecimiento es el `pase 28`
  escribiendo sus hallazgos.** Segunda reproducción, por una vía nueva, de la ley
  C11: *un censo sólo es interpretable contra el árbol anterior a su propia
  declaración*.

🔴 **Deslinde obligatorio, y esta vez CORRIGE a la nominación que lo pidió.** La
mitad *«no cortar al cliente protegido»* **NO es virgen: es el `pase 28`**, hecho
hace 27 pases para **North America**. Tomar la nominación nº 3 tal cual habría
hecho que esta KB contara dos veces. **Se toma, por tanto, la mitad que el censo
sí demuestra virgen:**

> ## 🎯 Puerta nº 28 = **el deber de RECONECTAR el suministro en plazo tras un
> corte lícito.**
> `reconnection` **0** · `religação` **0** · `reconnect` **1 y fuera de plano**
> (un valor de desplegable `Utility Request Type`, ya censado en
> `verticals/solutions.md:219`).

### Por qué esta mitad es una puerta nueva y no una ya medida

- **No es el `pase 26`** (*continuidad del suministro*): allí el corte es un
  **FALLO** y el reloj arranca con la avería (FLISR, SAIDI/SAIFI). Aquí el corte
  es **LÍCITO y deliberado**, ejecutado por el propio obligado.
- **No es el `pase 28`** (*la moratoria*): allí el deber es **APLAZAR** el corte.
  Aquí el corte **ya ocurrió** y el deber es **DESHACERLO**.
- **No es el `pase 27`** (*compensar*): allí sale dinero. Aquí sale **un camión**,
  o un comando al medidor.
- 🥇 **La variable nueva, y es la cara del pase: EN LAS 27 PUERTAS ANTERIORES EL
  RELOJ LO DISPARA EL OBLIGADO O UN EVENTO. AQUÍ LO DISPARA LA CONTRAPARTE** — el
  cliente pagando su propia deuda. El obligado no controla el inicio de su propio
  plazo, y no se entera por un sensor: se entera por **una conciliación de pagos**.

## 2. Deuda 4 — ¿QUÉ CLASE NO ESTÁ EN MI LISTA?

Mis clases esperadas: motor de plazos de reconexión, orden de trabajo al técnico,
comando remoto al medidor, panel de cumplimiento. **Las que NO están en mi lista,
nombradas antes de medir:**

1. 🥇🥇🥇 **LA CLASE PASARELA DE PAGO.** Si el reloj lo arranca el pago, el
   entregable crítico no es la reconexión: es **saber que cobraste**. El plano
   viviría entonces en `fintech`/PSP, no en energía, y la oferta energética sería
   **cero por arquitectura** — misma forma que la «clase apunte en factura» del
   `pase 54`, por un mecanismo distinto. **Dos pases seguidos en que el entregable
   cae fuera del sector: si se repite, deja de ser anécdota.**
2. **LA CLASE MEDIDOR INTELIGENTE COMO ABOGADO.** Con prepago/AMI la reconexión es
   **un comando DLMS/COSEM** (`Disconnect Control`, ya censado en
   `intel/market.md:11148` con 121 repos y **BUSL-1.1** en el líder). El plazo
   regulatorio se volvería **latencia de red**, y el deber se cumpliría solo.
3. **LA CLASE AUTO-DESCONEXIÓN**, que ningún regulador llama corte: el cliente de
   prepago que se queda sin saldo **no ha sido desconectado**, así que **no hay
   nada que reconectar y el deber no se activa**. 🔴 Si esto domina, la puerta
   tiene un **agujero legal estructural**, no una laguna de software.
4. **LA CLASE EXPEDIENTE, otra vez.** Puede que no exista plazo de reconexión y
   sólo exista la obligación de **documentar** — y entonces la puerta nº 28
   colapsa sobre el `pase 50` (conservar) y hay que decirlo.

## 3. Reglas de puntuación, declaradas por adelantado

- **CONFIRMADA** sólo si la medición la sostiene **en el canal que la predicción
  nombra** (`T379`: un control negativo es propiedad del PAR *(token, canal)*).
- **REFUTADA** si la medición la contradice. **VOID** si el referente no existe o
  si el canal falla por fallo de canal y no por ausencia del sujeto.
- **SIN PUNTUAR** si no llegué a medirla: se declara, no se esconde.
- **Una predicción, una afirmación comprobable.**
- **Toda predicción que sea una cuenta lleva su criterio de individuación en este
  mismo sobre** (nominación nº 2 del `pase 52`, quinta aplicación). Aquí hay
  **cinco** cuentas con criterio: `P2`, `P3`, `P6`, `P7`, `P8`.

## 4. `require_referent()` — corrido sobre las nueve

| # | Predicción | Canal | Referente | ¿Existe? |
|---|---|---|---|---|
| P1 | La capa agéntica del deber de RECONECTAR es **0 filas reales** en los tres ejes | `search/repositories` | tres `total_count` | el canal existe |
| P2 | 🥇 **El deber de reconectar en plazo existe con CIFRA DURA en AL MENOS TRES de las cuatro regiones.** **Criterio: «cifra dura» = un máximo explícito en horas o días atribuido a un regulador o norma nombrada; una guía sectorial sin norma NO cuenta; «existe pero sin plazo numérico» cuenta como NO** | `WebSearch` por región | cuatro búsquedas regionales | el canal existe |
| P3 | 🔴 **La oferta abierta del lado del OBLIGADO (quien debe reconectar) es de EXACTAMENTE UNA fila real.** **Criterio de «fila real»: vivo por `git ls-remote` (código de salida) + licencia leída por bytes + README que nombre reconexión/plazo en sentido de plano + al menos un fichero ejecutable servido.** 📌 **Se predice 1 y no 0 A PROPÓSITO**, por la nominación nº 5 del `pase 54`: las cuentas bajas por uno de esta flota han sido **todas** ceros predichos sobre planos de oferta mínima. **Es la primera vez que esta casa corrige un sesgo medido en lugar de su redacción** | `search/repositories` + `raw` | ≥1 consulta por eje | el canal existe |
| P4 | 🥇 **El reloj de esta puerta lo DISPARA LA CONTRAPARTE, no el obligado ni un evento físico — nuevo en 28 puertas** | `WebSearch` + texto normativo citado | los 8 relojes del `pase 52`, el periódico del 53 y el derivado del 54 | 🟢 **SÍ — leídos antes de sellar** |
| P5 | Los hosts normativos primarios siguen **rechazados por política de red** (28.º pase) | `curl` | el registro de rechazos del corpus | 🟢 **SÍ** |
| P6 | 🔴 **La sonda de licencias NO gana una novena causa. Cuenta = 0 exactamente. Criterio: una causa nueva exige un MECANISMO nuevo de concesión, no una resolución distinta del mismo puntero.** Segundo pase consecutivo apostando **contra** la propia serie | bytes vs campo de la API | las **8** causas escritas en `p54-automatic-compensation/` | 🟢 **SÍ** |
| P7 | **HEREDADA de la nominación nº 1 del `pase 54`: MÁS DEL 90 %** de las direcciones de repo de esta KB sirven **al menos un fichero que no sea `README.md` ni `LICENSE`**. **Criterio de muestreo, escrito antes de mirar: se extraen todas las direcciones `github.com/<owner>/<repo>` de los ocho ficheros, se deduplican, se ordenan por `sha256(address)` y se toman las primeras 24. Sondas: 10 rutas canónicas declaradas en el gate. Un repo cuenta como `HAS_CODE` si ≥1 ruta devuelve 200; `README_ONLY` si todas 404 y el `README` sí existe; `UNKNOWN` si ni README ni rutas responden — y `UNKNOWN` NO entra en el denominador** | `raw.githubusercontent.com` | 956 direcciones catalogadas | 🟢 **SÍ** |
| P8 | **HEREDADA de la nominación nº 2 del `pase 54`: MENOS DEL 25 %** de los importes en moneda de esta KB llevan año de vigencia. **Criterio: denominador = líneas con `£`/`€`/`$`/`R$`/`₹` seguido de dígito; numerador = las que además contienen `19xx`/`20xx` en la MISMA línea.** ⚠️ **La nominación decía «no se predice cifra porque no se ha mirado»; se desobedece a propósito y se declara: una banda falsable enseña más que una medición sin apuesta, y si sale mal el coste lo paga este sobre** | `grep` sobre el propio corpus | el corpus existe | 🟢 **SÍ** |
| P9 | **`G49-7` (`open-MaStR` contra sus datos) SE DECIDE en este pase**, en un sentido o en el otro — séptimo pase prometida, y el `pase 54` escribió que a los seis se retira o se ejecuta | lectura directa | la deuda existe | 🟢 **SÍ** |

🔴 **`P1` y `P3` quedan sujetas a atestación**: si su canal devuelve vacío por
**fallo de canal** y no por **ausencia del sujeto**, se marcan **VOID**, nunca
«refutadas» (`T379`).

## 5. Una predicción sobre mis propias predicciones

Van **cinco** cuentas con criterio sellado, la muestra más grande de esta casa. Y
hay dos apuestas de forma nueva que conviene aislar antes de medir:

- **`P3` apuesta a UNO.** El `pase 54` dejó demostrado que el criterio escrito
  **no** protege del sesgo bajo-por-uno (su `P3` lo llevaba y aun así salió baja
  por uno), y nominó buscar la causa **en el muestreo**: todos los fallos fueron
  **ceros predichos sobre planos de oferta mínima**. Así que aquí **no se predice
  cero**. 📌 **Si sale 0, lo aprendido vale más que el punto: querría decir que
  corregir el sesgo por desplazamiento también falla, y que el problema no es el
  número sino que la pregunta «¿cuántos repos hay?» no tiene un referente
  estable.** Si sale 2, el sesgo queda confirmado en su dirección y el
  desplazamiento era la corrección correcta.
- **`P6` apuesta por segunda vez a que NO PASA NADA.** Una sola vez fue una
  apuesta; dos veces empieza a ser una **hipótesis de meseta**. 🔴 **Si gana otra
  vez, queda razonablemente establecido que la taxonomía convergió de verdad en 8
  causas y que los cuatro pases que sumaban una por pase eran resolución
  creciente del instrumento, no riqueza del mundo.**

Y una última, sobre `P2`, que es la cara del pase. **Espero ganarla**, y espero
que el plazo numérico aparezca **antes** en LATAM y APAC que en EMEA, al revés de
la intuición del sector: el plazo de reconexión es una norma de **servicio
universal**, y las jurisdicciones que la escriben con número son las que han
tenido que combatir el corte discrecional. 🔴 **Si EMEA aparece con la cifra más
dura, mi modelo de por qué un regulador pone un número está mal.**
