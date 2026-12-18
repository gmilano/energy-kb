# Sobre sellado — pase 54 (2026-12-18)

**Sellado ANTES de la primera búsqueda de este pase.** Identidad: `pase 54`,
ordinal LOCAL de `energy-kb`, leído de `git log -1` del propio KB (HEAD
`55c7202`, `pase 53`, 2026-12-18). Directorio ejecutable:
`compose/code/p54-automatic-compensation/`.

Antes de sellar se leyó **sólo** el corpus versionado local y `rotation.json`.
**El puntero se adelantó y se verificó ANTES de la primera búsqueda** (deuda 12):
`rotation.json next = 11`, commit `68c00a2`, verificado por `git ls-remote`
(local == remoto, byte a byte). ⚠️ **Verificado en
`refs/heads/claude/ecstatic-mccarthy-xgb60a`, NO en `origin/main`** (que sigue en
`next = 10`, `c23e7b8`). **TERCERA sesión consecutiva que lo declara** (`G52-11`
→ `G53-13` → aquí): ya no es incidencia ni «estado normal», es un **defecto
estructural con consecuencia medible** — si el puntero vive en una rama y la
flota lo lee de `main`, el próximo pase horario reprocesa `energy`.

## El plano de este pase: puerta nº 27

**El deber de COMPENSAR AUTOMÁTICAMENTE al cliente cuando el indicador se
incumple.** Lo nombró la **nominación nº 4 del `pase 53`** y se toma tal cual.

En 26 puertas el obligado tuvo que conectar, ensayar, certificar, inscribir,
actualizar, rectificar, conservar, borrar, probar, contestar y **publicar**.
🥇 **Ésta es la primera cuya consecuencia es que SALE DINERO del obligado sin
que intervenga una persona.** La puerta nº 26 midió el deber de publicar el
número; ésta mide el deber de **PAGAR por él**.

### 🔴 Deslinde obligatorio, para que la KB no cuente dos veces

- **No es el `pase 26`** (*continuidad del suministro*), que midió el
  **indicador** (SAIDI/SAIFI/DEC/FEC), la **restauración** (FLISR) y la
  **penalización al obligado**. Aquél preguntó *«¿cuánto se interrumpió y quién
  paga por ello?»* — y la respuesta era una **multa al regulador**.
- **No es el `pase 53`** (puerta nº 26, *publicar la estadística*), que preguntó
  *«¿está obligado a publicarlo?»*.
- **No es el `pase 52`** (puerta nº 25, *atender la reclamación*), donde el
  cliente **pide** y el obligado **contesta**.
- Éste pregunta lo que ninguno preguntó: **«cuando el número se incumple,
  ¿tiene el cliente un derecho de cobro, y nace ese derecho SIN QUE LO PIDA?»**
  🥇 **La variable nueva no es el plazo ni el destinatario: es si el derecho es
  AUTOMÁTICO o ROGADO.**

### Censo de virginidad medido ANTES de sellar (`grep -row`, corpus local)

🔧 **Primera corrección del instrumento, antes del corpus (deuda 9), y es la más
incómoda que ha hecho esta casa.** El `pase 53` nominó este plano declarando su
vocabulario *«ya censado como virgen: `Guaranteed Standards` 0, `Standards of
Performance` 0, `DMIC` 0»*. **Medido hoy con frontera de palabra:
`Guaranteed Standards` 4 · `Standards of Performance` 3 · `DMIC` 5.**

Y las **doce** ocurrencias están localizadas una a una: `agents/top.md:35-37`,
`compose/predictions_pase53.md:44,52-53`, `intel/market.md:907,910-911`,
`agents/top.md:132`. 🥇🥇🥇 **TODAS son la declaración de su propia virginidad.
Ninguna es un hallazgo. UN CENSO DE VIRGINIDAD SE AUTO-INVALIDA AL PUBLICARSE:
decir «token X = 0» deja X en ≥1 para todo pase posterior, así que un censo sólo
es interpretable contra el árbol ANTERIOR a su propia declaración.** El `pase 53`
pudo *demostrar* su virginidad porque su vocabulario entró con la nominación; el
`pase 54` descubre el precio de esa misma demostración.

⚠️ **Y no puedo medirlo contra el árbol anterior: el clon es `--depth 1` y no
tengo el padre.** Se declara como limitación, no se disimula (`G54-1`).

Vocabulario restante, ya con frontera: `automatic compensation` **0** ·
`compensatory` **0** · `GSOP` **0** · `Entschädigung` **0** ·
`indemnización` **0** · `ressarcimento` **0** · `rebate` **0** · `payout` **0** ·
`penalty payment` **0** · `service credit` **0** · `compensação` **1** y
`compensation` **1** — ambas la misma línea `intel/market.md:911`, que es la
nominación pidiendo censarlas. `credit` **2**, **las dos fuera de plano**
(créditos de carbono, `verticals/solutions.md:2045` e `intel/market.md:7423`).

**Sustantivamente el plano es virgen: 0 en los doce tokens de plano.
Nominalmente el censo da 12. La diferencia es, entera, obra del pase anterior.**

Controles positivos del barrido: `SAIDI` **50** · `SAIFI` **31** · `ANEEL`
**142** · `Ofgem` **43** · `MaStR` **107** · `OCMF` **94** · `complaint` **20**.

## Deuda 4 — ¿QUÉ CLASE NO ESTÁ EN MI LISTA?

Mis clases esperadas: motor de reglas de compensación, calculadora de SLA,
integración con facturación, panel de seguimiento. **Las que NO están en mi
lista y que nombro ahora, antes de medir:**

1. 🥇🥇🥇 **LA CLASE APUNTE EN FACTURA.** El deber se cumple con **una línea de
   abono en el ciclo de facturación siguiente** — ni pago, ni transferencia, ni
   expediente. Si es así, el entregable no vive en un repo de energía sino
   **dentro del CIS/billing**, que es el rincón del sector con menos open source
   de todos, y el plano tendría oferta **cero por arquitectura, no por desinterés**.
2. **LA CLASE LISTA DE AGRAVIADOS.** Lo único que el obligado necesita construir
   es el **cruce entre la serie de interrupciones y el padrón de clientes**: no
   es software de compensación, es un `JOIN`.
3. **LA CLASE RECLAMO, no compensación.** Puede que el derecho exista y sea
   **ROGADO**: entonces el software abierto vuelve a estar del lado del cliente
   (calculadoras de «¿cuánto me deben?»), repitiendo el resultado del `pase 53`
   por un mecanismo distinto.
4. **LA CLASE PENALIZACIÓN REGULATORIA DISFRAZADA.** El dinero sale del obligado
   pero **no llega al cliente**: va a un fondo, a una rebaja tarifaria general o
   a la caja del regulador. **Entonces no es compensación, es multa, y la puerta
   nº 27 colapsaría sobre el `pase 26`.** 🔴 Si mido esto, el deslinde de arriba
   se cae y hay que decirlo.

## Reglas de puntuación, declaradas por adelantado

- **CONFIRMADA** sólo si la medición la sostiene **en el canal que la predicción
  nombra** (`T379`: un control negativo es propiedad del PAR *(token, canal)*).
- **REFUTADA** si la medición la contradice. **VOID** si el referente no existe.
- **SIN PUNTUAR** si no llegué a medirla: se declara, no se esconde.
- **Una predicción, una afirmación comprobable.**
- **Nominación nº 2 del `pase 52`, cuarta aplicación: TODA PREDICCIÓN QUE SEA UNA
  CUENTA LLEVA SU CRITERIO DE INDIVIDUACIÓN EN EL MISMO SOBRE.** Aquí hay cuatro
  cuentas (`P2`, `P6`, `P7`, `P8`) y cada una trae su criterio escrito.

## `require_referent()` — CORRIDO SOBRE LAS NUEVE

| # | Predicción | Canal | Referente | ¿Existe? |
|---|---|---|---|---|
| P1 | La capa agéntica del deber de compensar es **0** en los tres ejes de `T384` | `search/repositories` | tres `total_count` | el canal existe |
| P2 | 🥇 **El deber existe en las cuatro regiones, pero es AUTOMÁTICO (nace sin que el cliente lo pida) en COMO MÁXIMO DOS.** **Criterio de individuación, escrito antes: «automático» = el obligado debe abonar sin solicitud ni reclamación previa del cliente, según el texto del regulador; «rogado» = requiere petición. Una jurisdicción con las dos vías cuenta como AUTOMÁTICA sólo si la vía automática cubre el caso general** | `WebSearch` por región | cuatro búsquedas regionales | el canal existe |
| P3 | 🥇 **La oferta abierta del lado del OBLIGADO (quien paga) es CERO filas reales**, y por un mecanismo nuevo: el entregable es **un apunte en facturación**, no un dataset. **Criterio de «fila real»: repo vivo por `git ls-remote` + licencia leída por bytes + README que nombre compensación/guaranteed standards en sentido de plano** | `search/repositories` + `raw` | ≥1 consulta por eje | el canal existe |
| P4 | 🔴 **El reloj de esta puerta es DERIVADO: no es periódico (`pase 53`) ni relativo a un evento (puertas 20-25), sino una FUNCIÓN del reloj de otra puerta** — el período de medición del indicador. **Rompe la serie por tercera vez** | `WebSearch` + texto primario | los 8 relojes del `pase 52` y el periódico del 53 están tabulados en `intel/market.md` | 🟢 **SÍ — leídos antes de sellar** |
| P5 | Los hosts normativos primarios siguen **rechazados** (27.º pase) | `curl` | el registro de rechazos del corpus | 🟢 **SÍ** |
| P6 | 🔴 **La sonda de licencias NO gana una novena causa en este pase. Criterio, escrito antes: una causa nueva exige un MECANISMO nuevo de concesión (no una resolución distinta del mismo puntero, que es atributo). Cuenta = 0 exactamente.** Apuesto CONTRA mi propia serie, que lleva cuatro pases sumando una causa por pase | bytes vs campo de la API | las **8** causas acumuladas, escritas en `p53-publication-duty/publication_duty.py` | 🟢 **SÍ — las 8 están escritas** |
| P7 | **HEREDADA de la nominación nº 1 del `pase 53`: MENOS DEL 30 % de las citas normativas vivas de esta KB llevan ARTÍCULO.** **Criterio: denominador = líneas con un identificador de norma (`REN`, `Reg.`, `Directiva`, `§`, `CFR`, `Res.`, `Ley`, `Decreto`); numerador = las que además acotan artículo/parágrafo/anexo** | `grep` sobre el propio corpus | el corpus existe | 🟢 **SÍ** |
| P8 | **HEREDADA de la nominación nº 3 del `pase 53`: de los `LICENSE` ya leídos por esta flota, AL MENOS TRES contienen `portions`, `parts of` o `contains`.** **Criterio: una por repo, no por ocurrencia** | `grep` sobre el propio corpus | `FRAGMENT_WORDS` está en el gate | 🟢 **SÍ** |
| P9 | **`G53-7` (China, 9.º pase) SE DECIDE en este pase**, en un sentido o en el otro, y no se vuelve a aplazar | `WebSearch` | la deuda existe | 🟢 **SÍ** |

🔴 **P1, P3 quedan sujetas a atestación**: si su canal devuelve vacío por **fallo
de canal** y no por **ausencia del sujeto**, se marcan **VOID**, nunca
«refutadas» (`T379`).

## Una predicción sobre mi propia predicción

El `pase 53` observó por tercera vez que **las cuentas con criterio escrito por
adelantado salen exactas**, contra el sesgo «bajo por uno» de `automotive`. Este
sobre lleva **cuatro** cuentas con criterio (`P2`, `P6`, `P7`, `P8`) — la
muestra más grande que ha sellado esta casa.

📌 **Pero `P6` es de una clase nueva y hay que decirlo antes: es la primera
predicción de esta serie que apuesta a que NO PASA NADA.** Cuatro pases
consecutivos añadieron una causa de licencia; predecir la quinta era gratis y
predecir el cero no lo es. **Si `P6` cae, lo que se gana vale más que el punto:
quedaría medido que la taxonomía de concesiones de esta casa no estaba
convergiendo, sino que el instrumento fabrica una causa por pase porque mira con
más resolución cada vez.** Es la misma sospecha que el `pase 53` levantó sobre
su propio descenso de granularidad (repo → directorio → fichero → fragmento), y
aquí se vuelve comprobable.

Y una segunda, sobre `P2`, que es la cara del pase. **Espero ganarla por el
margen más estrecho posible (exactamente dos), y si la pierdo espero perderla
por ARRIBA** — porque «automático» es justo el adjetivo que un regulador pone en
una nota de prensa y retira en el reglamento. 🔴 **Si encuentro tres o cuatro
jurisdicciones «automáticas», la primera sospecha no será que el plano es rico:
será que leí notas de prensa en vez de texto normativo.**
