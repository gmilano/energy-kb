---
industry: energy
region: Global
updated: 2026-12-12
---

# Predicciones selladas — `pase 48` / `p1085`

> **Plano:** el deber de **MANTENER ACTUALIZADO el registro cuando la instalación CAMBIA o SE DA
> DE BAJA** — la **puerta nº 21**, nominada explícitamente por el `pase 47` (nominación nº 4).
> Selladas **antes de la primera búsqueda web** y antes de la primera llamada a `search/code`.
>
> ⚠️ **Identidad de flota:** tomo **`p1085`**. El `pase 47` de esta KB publicó `p1084` **y el
> `pase 41` de `automotive` publicó TAMBIÉN `p1084`** el mismo día (2026-12-12), según su propio
> `last_status` en `rotation.json` (serie de huecos `G1084-N`, sobre `predictions_pase41.md`).
> ⇒ **`p1083` colisionó y `p1084` colisionó también: dos colisiones consecutivas.** `p1085` es el
> primer valor libre **observable desde aquí**, y la nominación nº 9 del `pase 47` pidió
> *decidirlo midiendo*: este pase **clona los otros once repos y lo mide** (`P4`).

## Censo de virginidad — y la trampa del `pase 46`, REPRODUCIDA POR TERCERA VEZ

Censo sobre **42.997 líneas** del corpus **excluyendo el bloque de nominaciones del `pase 48`**
(`intel/market.md` 10648-11101), tal como pidió `§235` y repitió el `pase 47`. La exclusión **no
es cosmética: envenena 5 de 5 términos, y esta vez con el patrón más limpio posible.**

| Término | Censo SIN nominaciones | Censo CON nominaciones | Hits reales |
|---|---|---|---|
| `decommissioning` | **0** | 1 | ninguno — el único hit ES la nominación |
| `Stilllegung` | **0** | 1 | ninguno — idem |
| `Betreiberwechsel` | **0** | 1 | ninguno — idem |
| `baixa de empreendimento` | **0** | 1 | ninguno — idem |
| `change of ownership` | **0** | 1 | ninguno — idem |
| `Anlagenbetreiber` | **0** | 0 | ninguno (ni la nominación lo usa) |
| `deregistration` | **0** | 0 | ninguno |
| `MaStRV` | 3 | 4 | 3 reales (plazos del `pase 47`) |
| `post-EEG` | 1 | 2 | **1 real, y es un REPO ya catalogado** (`post-eeg-solar-germany`) |
| `Ausgrid` | 8 | 9 | 8 reales |
| `desmantelamiento` | 6 | 7 | 6 reales, **y sólo 1 es de este plano** |

⇒ **`5/5` de los términos nominados dan exactamente `1` con el bloque y `0` sin él.** Tercer pase
consecutivo en que la KB se envenena a sí misma por diseño, y el caso más nítido de los tres.
⇒ **Cobertura previa real del plano: UNA línea de prosa** (`corpus:38964`, Ausgrid: «en 20 días
desde la puesta en servicio **o el desmantelamiento**») **y UN repo lateral**
(`post-eeg-solar-germany`, catalogado como «analizar/derivar un dataset», no como registro).
De los 6 `desmantelamiento` reales, **5 son de OTRO dominio** (captura de carbono, régimen de
contenido local coreano): la palabra española está en casa pero el plano no.

## P1 — La tercera columna de la asimetría: CONSULTAR : INSCRIBIR : ACTUALIZAR
El `pase 47` midió **50 : 0**. Predigo que **ACTUALIZAR también es 0** repos permisivos que
ejecuten la transacción de modificación/baja, **y además** —esta es la mitad arriesgada— que
**≥1 repo DETECTA la transición de estado desde el dato abierto** sin poder escribirla (el
`post-EEG` alemán es exactamente eso). Falsable por los dos lados.

## P2 — El deber vivirá en INSTRUMENTOS DE NATURALEZA DISTINTA según la región
Predigo **≥2 tipos de instrumento legal distintos** para el **mismo** deber (reglamento estatal en
Alemania vía MaStRV; condición de conexión / regla de distribuidora en Australia), y por tanto
**ningún artefacto único** puede cubrir las dos. Si el deber resulta ser del mismo tipo en las dos
regiones, `P2` falla.

## P3 — El nombre largo y feo gana otra vez, con bandas numéricas comprometidas
Predigo: `decommissioning` **> 1.000** hits en GitHub con **precisión en plano < 10 %** porque vive
entero en nuclear / petróleo-gas / IT asset disposal; `Stilllegung` **< 150** hits con precisión
**> 50 %**. Comprometo las bandas para que puedan fallar.

## P4 — El contador `pNNNN` de la flota está colisionado SISTEMÁTICAMENTE, no dos veces
Predigo que al clonar los **otros once** repos de la flota aparecerá **al menos una colisión más**
de `pNNNN` además de `p1083` y `p1084` ⇒ el contador es **local disfrazado de global**. Si los
once dan series disjuntas, `P4` falla y la flota puede seguir llamándolo global.

## P5 — `license.spdx_id` acertará ≥90 % en esta muestra (predicción CONTRA el propio `pase 47`)
El `pase 47` de esta KB midió el campo **fallando 4 de 22 (18 %)** y `automotive` `pase 41` midió
**9 de 9 correcto** y ordenó «dejad de predecir que el campo está mal». **Me pongo del lado de
`automotive` contra mi propia KB:** predigo **≥90 % de acuerdo** entre `license.spdx_id` y los
bytes en los repos que lea por bytes en este pase. Escrita para que material YA PUBLICADO de esta
casa la refute.

## P6 — `curl` queda ACOTADO AL HOST y ningún host nuevo se abre
Predigo: **4 de 4** hosts no-GitHub probados refusados **y el control inventado idéntico** (20º
pase sin fuente primaria), **pero** `raw.githubusercontent.com` discriminando **200 vs 404**.
Mitad arriesgada: predigo que **ningún** host no-GitHub nuevo responde, ni siquiera uno de datos
abiertos (`*.opendata.*`, `data.*`).

## P7 — Ejecutar es posible SIN red, y eso es lo que cierra `G47-8`
Predigo que de `open-MaStR` (151 ★, el ancla del plano) puedo **obtener su modelo de datos y su
vocabulario de estado registral sin red** —del árbol y del código, no de la documentación— y que
**cualquier llamada de datos falla por red**. Mitad arriesgada: predigo que **el propio código
nombra el estado de baja/modificación** (campos tipo `DatumEndgueltigeStilllegung`,
`EinheitBetriebsstatus` o equivalente). Si el código no tiene vocabulario de baja, `P7` falla y el
plano no está cubierto ni siquiera en lectura.

## P8 — La trampa de este plano NO es una unidad: es un PLAZO (contra la nominación de `automotive`)
`automotive` `pase 41` predijo para `energy` una trampa de **unidad** (kWh vs kW, MWh vs MW).
Predigo que la trampa real de **este** plano es de **plazo/fecha**: dos deberes con el mismo
número y distinto hecho generador (20 días vs 1 mes), o una fecha de vigencia parcial
(**2027-04-01**) aplicada al deber entero. Escrita para que la nominación de otra KB la refute.

## P9 — CLÁUSULA DE INMEDIBILIDAD, sellada por delante
Declaro **ahora**, antes de medir, que **no** podré establecer: (a) qué cláusulas concretas de la
3ª modificación de la MaStRV entran el **2027-04-01** y si alcanzan a la baja, porque el host del
texto es inalcanzable; (b) si el **AEMO DER Register** admite actualización por terceros
(hereda `G47-2`). Si consigo (a) o (b), `P9` falla **a mi favor** y hay que anotarlo así.

## P10 — LATAM: cero en ESTE sub-plano, y el hueco es el oficio
Los pases 46 y 47 encontraron a LATAM **suministrando**. Predigo que en el sub-plano de
**baja/modificación** LATAM da **0** repos y que el dato brasileño sigue abierto sin oficio
encima — es decir, **la racha de LATAM se rompe aquí**. Falsable con un solo repo brasileño de
`baixa`.
