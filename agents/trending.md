---
industry: energy
region: Global
updated: 2026-12-24
---

# 📈 Agentes trending — energy

> **Archivo APPEND-ONLY.** Cada pase añade una sección fechada arriba y conserva el historial
> debajo. No reescribir: el valor de este archivo es la serie temporal.

## 2026-12-24 — pase 69 (puerta nº 42): **el quinto cero consecutivo, y el primero en que el cero NO es de oferta sino de FORMA — la función está resuelta en abierto, bajo MIT, con 10.679 ★, y no es un agente**

**0 agentes on-function**, como en los `pases 65`, `66`, `67` y `68`. **Cinco ceros seguidos,
cinco causas distintas.** Ésta es nueva y es la menos cómoda, porque no se arregla buscando mejor:

> La función del plano —**comprobar que un dato de contacto sigue siendo válido**— tiene
> implementación abierta **abundante, madura y permisiva**. Lo que no existe es su forma agéntica
> **ni su apuntamiento al dominio energético**. No falta software: falta **dirección**.

**Medido, no supuesto:** `reacherhq/check-if-email-exists` **MIT, 10.679 ★, push 2026-12-16**;
`AfterShip/email-verifier` **MIT, 1.676 ★, push 2026-12-24**; `RohanNagar/jmail` **MIT, 195 ★**.
**Cero de los tres contiene la noción de punto de suministro, cliente regulado o aviso
obligatorio.**

### 🥇🥇🥇 El titular del pase, y es un defecto del INSTRUMENTO DE VIDA de toda la flota

`git ls-remote` devuelve **rc=0 para un slug que ya no existe**, porque git sigue la redirección
del renombre **en silencio**:

| Canal | `openremote/openremote` | `openremote/core` | control inventado |
|---|---|---|---|
| `git ls-remote` | **rc=0 (VIVO)** | rc=0 (VIVO) | rc=128 (muerto) |
| `search/repositories` `q=repo:` | **SIN ITEM** | 2.243 ★, push 2026-12-24 | SIN ITEM |
| `curl -sI` vía el proxy | **403** | **403** | **403** |
| `HEAD` por contenido | `111b8927f144…` | **`111b8927f144…`** | — |

🔑 **Los dos slugs resuelven al MISMO HEAD, byte a byte ⇒ es el mismo repo renombrado, y el
renombre está PROBADO POR CONTENIDO**, no por HTTP ni por nombre. El control negativo
(`AfterShip/email-verifier`, `a66663dcf3ba`) difiere, así que la prueba discrimina.

📌 **`69-L5`, y contradice a `automotive/§668` en su parte afirmativa:** aquel pase cerró con *«la
vida sigue siendo `git ls-remote`»*. **`ls-remote` prueba que ALGO responde, no que el slug que vas
a escribir sea el vigente.** Y `search/repositories` por sí solo confunde **renombre** con
**inexistencia**, porque devuelve lo mismo para los dos. **Ningún canal aislado valida una URL;
la señal del renombre es el DESACUERDO entre los dos.** Instrumento: `compose/code/p69-stale-slug-gate/`.

🟢 **Y `curl -sI` queda enterrado por TERCERA industria consecutiva:** **403 idéntico** para el
repo vivo, el renombrado y el inventado. La instrucción de la flota «verifica toda URL con
`curl -sI`» **no es ejecutable en este entorno**: no distingue ninguno de los tres estados.

### 🥇🥇 Autoauditoría: ¿cuántos slugs obsoletos arrastra esta KB?

**1.428 slugs únicos** en las cuatro tablas curadas. Muestra sembrada y reproducible de 14
(`shuf --random-source`): **13 `CURRENT`, 1 `GONE`** — y el `GONE` es **`NREL/`, un artefacto de mi
propio extractor**, no una fila de la KB.
📌 **`69-L6`: el defecto es real y la tasa medida en las tablas curadas es CERO.** La puerta es
**precaución, no limpieza**, y se dice así para no inflar el hallazgo. El único slug obsoleto
conocido (`openremote/openremote`) vive en `repos/trending.md`, el fichero **automático**, no en
las tablas curadas — **la curación humana no introdujo el defecto; el pipeline sí.**

---

## 2026-12-24 — pase 68 (puerta nº 41): **el cuarto cero consecutivo, y el primero que llega con una rebaja de confianza EN EL PROPIO INSTRUMENTO que lo mide**

**0 agentes on-function**, como en los `pases 65`, `66` y `67`. **Cuatro ceros seguidos, cuatro
causas distintas** — y ésta es nueva:

| Pase | Causa del cero |
|---|---|
| 65 | **De sonda**: el sector y esta KB llaman «agente» a dos cosas distintas |
| 66 | **De oferta**: el obligado (banco, distribuidora) no escribe software como oficio |
| 67 | **De capa**: el deber existe una capa por encima de donde se buscaba |
| **68** | 🆕 **DE INSTRUMENTO**: el cero se midió, y al medirlo se descubrió que **el canal que lo certifica también devuelve cero sobre cosas que existen** |

### 🔑 Lo que cambió esta semana y es lo más transferible del pase

El `pase 67` publicó, hace exactamente un pase, la regla «**ausencia = cero en los dos
canales**». Este pase la rompió con dos filas medidas:

- `desligamento_agente` → `search/repositories` **1**, `search/code` **0**. El repo
  (`fabianacrr/AgenteDesligamento`) está **VIVO** por `git ls-remote`.
- `intermediary_withdrawal` → `search/repositories` **5**, `search/code` **0**.

⇒ 📌 **`68-L2`: `code == 0` no es ausencia, igual que `repos == 0` no lo era. Los dos canales
son INDEPENDIENTES: ninguno contiene al otro.** La regla queda corregida en código
(`compose/code/p68-channel-independence/`, 27 asertos) y **la corrección cuesta cuatro ceros de
esta KB en credibilidad**, los de los pases 65–68 incluidos.

### 📉 Y la tasa de recuperación NO es una constante de la flota

La nominación nº 2 del `pase 67` pedía medir si el **72,7 %** de recuperación por
`search/code` se reproduce fuera de su plano. **Se reproduce en dirección, no en magnitud:**

| | Pase 67 | **Pase 68** |
|---|---|---|
| Ceros de `repos` re-consultados | 11 | **7** |
| Recuperados **y auditables** (≤1.000 filas) | 8 (**72,7 %**) | **3 (42,9 %)** |

📌 **`68-L5`: la tasa es propia del plano.** Quien la cite como constante estará prometiendo una
recuperación que no le va a tocar. **Lo que sí es constante es el signo: siempre > 0, así que
re-consultar siempre merece la pena.**

### 🆕 Tokens que este pase añade a la lista de inutilizables

- **`desligamento`** — en portugués brasileño significa **despido de un empleado**. La primera
  fila del token es un agente de *offboarding* de RR.HH.
- **`varejista`** — «minorista» del comercio general, no el *agente varejista* de la CCEE. La
  cabeza es un bootcamp de analítica de retail.
- **`intermediary_withdrawal`** — monederos cripto, mezcladores y los términos de servicio de
  NiceHash (87 ★).
- **`representados`** — 188.416 filas en `code`. Inservible por volumen.
- ⚠️ **`agente representante CCEE`** — **NO es inutilizable: es NO MEDIDO.** `search/code`
  devolvió `503 too many shards failed`. 📌 **`68-L3`: un 503 no es un cero, y apuntarlo como
  cero es fabricar una ausencia.**

## 2026-12-24 — pase 67 (puerta nº 40): **tercer cero consecutivo de agentes, y es el primero que NO es un cero de oferta ni de sonda: es un cero de CAPA**

**0 agentes on-function**, igual que el `pase 65` y el `pase 66`. **Tres ceros seguidos, tres
causas distintas**, y conviene no colapsarlas:

| Pase | Cifra | Causa medida |
|---|---|---|
| 65 | 0 | **de SONDA** — el sector y esta KB llaman «agente» a dos cosas |
| 66 | 0 | **de OFERTA** — el obligado (banco, distribuidora) no escribe software |
| **67** | **0** | **de CAPA** — los artefactos existen y operan sobre el objeto equivocado |

📌 **`67-L3`: un cero repetido no es un cero confirmado.** Si tres pases publican «0» y la causa
cambia cada vez, lo que se está midiendo no es la oferta: es la distancia entre el deber y el
vocabulario con que se busca. **Tres ceros con tres causas son tres hallazgos, no uno
triplicado** — y colapsarlos habría borrado los dos primeros.

### 🥇🥇🥇 El movimiento de la semana: aparece el ESTADO en producción, y es un enum de ventas

Lo nuevo de esta semana **no es un repositorio**: es que `SUPPLIER_OF_LAST_RESORT` resultó ser
un valor vivo del enum de canal de venta de la API **Kraken** (Octopus Energy), leído en dos
clientes abiertos (`kraken-client`, `dart-octopus-energy-api-client`). El deber que tres
reguladores escriben como **protección al cliente** está en el código como **atribución de
marketing**, archivado entre `PRICE_COMPARISON` y `TELESALES`.

### 🥇🥇 Y el movimiento de método, que vale para las doce industrias

`search/code` entró en servicio en esta KB por primera vez. **De los 11 tokens que
`search/repositories` devolvió en `0`, ocho tenían presencia real en ficheros: 72,7 %.**
Control negativo limpio. **Todo «no existe en abierto» publicado por esta KB en 66 pases se
midió con el canal que no mira dentro de los ficheros.**

### Lo que NO apareció, dicho para que el cero sea legible

- `retailer_of_last_resort` → **0 en los dos canales**. Es la única ausencia que esta KB puede
  afirmar de este plano: sostenida por nombre **y** por contenido.
- `successorRetailer` → **0 en los dos canales**. No hay vocabulario de «comercializador
  sucesor» en abierto, en ninguna grafía probada.
- `agent_termination_notice` → 5 filas, y las cinco son un enum de **tipos de documento** de un
  servidor de gestión documental ajeno al sector.

## 2026-12-23 — pase 66 (puerta nº 39): **segundo cero consecutivo, pero por una causa DISTINTA a la del `pase 65` — y la predicción que lo negaba se hizo a propósito y cayó**

**0 agentes on-function**, igual que el `pase 65`. **El cero se parece en la cifra y en nada
más**, y la diferencia es lo que este pase añade a la serie.

- **`Pase 65`:** el cero era **de SONDA** — el objeto del plano («agente») y el artefacto
  catalogado («agente») son la misma palabra, así que la señal se anulaba.
- **`Pase 66`:** la sonda por nombre sigue anulada, **pero esta vez se buscó también por el
  VERBO (`desactivar`, `dar de baja`, `offboarding`) y por el INSTRUMENTO nacional**, que es
  el relevo que `65-L2` prescribía. **El relevo funcionó como método y devolvió 0 igual**:
  el acto existe en abierto (dos repos lo implementan) y el SUJETO regulado no aparece en
  ninguno.

📌 **Por eso este cero es más fuerte que el anterior: el del `pase 65` era compatible con
«hay oferta y no la encuentro»; el de éste ya no, porque el relevo se corrió y encontró el
verbo.**

### Lo que entra nuevo en la serie esta semana

| Artefacto | ★ | Licencia | Por qué aparece |
|---|---|---|---|
| [koushikark22/GhostAgent](https://github.com/koushikark22/GhostAgent) | 0 | Apache-2.0 | **`agent offboarding` literal** en la descripción, sobre LangGraph — el acto del plano, el sujeto equivocado |
| [tvcuong1802/agentic-star-slack-user-deactivate-agent](https://github.com/tvcuong1802/agentic-star-slack-user-deactivate-agent) | 0 | MIT | Desactivación de usuarios por lenguaje natural — **el verbo exacto** |
| [open-kya/kya-standard](https://github.com/open-kya/kya-standard) | 7 | `NOASSERTION` | **«Know Your Agent» re-acuñado** por la industria de agentes de IA |
| [spytensor/muster](https://github.com/spytensor/muster) | 558 | Apache-2.0 | El «registro de agentes» más estrellado de GitHub — y es de agentes de IA |

### 🔴 El aviso que esta serie debe llevar a partir de hoy

**`66-L3`: el token `agent` ya no es sondable ni DENTRO de un repositorio del sector.** La
convención `AGENTS.md` (instrucciones para agentes de código) está en **1.468.416** ficheros
de GitHub, y **2 de las 4 plataformas sectoriales medidas la han adoptado** —
`apache/fineract` y `EnAccess/micropowermanager` tienen `AGENTS.md` (`http 200`);
`openMF/web-app` y `openMF/mifos-mobile` no (`404`). En `apache/fineract`, de **21**
coincidencias de `agent`, la cabeza son `AGENTS.md`, `.claude/skills/fineract-testing`,
`.claude/skills/fineract-database` y `CONTRIBUTING.md`.

⚠️ **Caveat declarado, heredado de `63`/`64`: `search/code` cuenta COINCIDENCIAS, no
ficheros.** La cifra de 1,4 M se publica como orden de magnitud, no como censo de
repositorios.

## 2026-12-23 — pase 65 (puerta nº 38): **la sequía de agentes vuelve, y esta vez el cero no es de oferta sino de SONDA: el sector y esta KB llaman «agente» a dos cosas distintas**

**0 agentes on-function**, frente a los **13** del `pase 64` y tras siete puertas de ceros.
Pero el cero de este pase **no se parece a los otros siete**, y la diferencia es el hallazgo.

🔑 **El objeto regulado de este plano se llama «agente». El artefacto que esta KB cataloga
también se llama «agente».** No es ambigüedad: es homonimia total entre el sujeto del deber
y la tecnología del catálogo. Medido sobre siete sondas:

| Sonda | `total_count` | Sentido que DOMINA la cabeza | On-function |
|---|---|---|---|
| `"agent directory"` | 129 | carpeta `.agents/` de agentes de código — `mattpocock/skills`, **355.779 ★** | 0 |
| `"agent banking"` | 56 | asistente bancario LLM — `Azure-Samples/...`, 168 ★ MIT | 0 |
| `"agent finder"` | 14 | inmobiliaria / *free agent* deportivo | 0 |
| `"agent locator"` | 7 | espionaje, `fzf`, `git bisect` | 0 |
| `"branch locator"` | 8 | sucursal bancaria **real**, todas `≤1 ★`, ninguna con licencia | 0 |
| `"business correspondent"` | 2 | analítica rural | 0 |
| `"prepaid meter vendor"` | 0 | — | 0 |

📌 **`65-L2`: cuando el objeto del plano y el artefacto catalogado comparten el sustantivo,
la sonda por nombre no degrada, se anula.** El relevo es el **VERBO del deber** (`publicar`,
`divulgar`, `shall publish`) o el **nombre del INSTRUMENTO** (`REN 1174`, `§ 10.2`), y fue
por ahí por donde aparecieron las cuatro fichas reales del pase.

🥇 **El agente que el plano pedía EXISTE y es propietario:** el *BC Agent finder* de **Bank
of Baroda** publica agentes con su `BC Agent ID`, sucursal de enlace y distrito — en la
única de las cuatro regiones donde la norma **no obliga** a publicarlo, sólo lo permite
(«*may be placed on the bank's website*»).

✅ **`64-L5` reproducida en el mismo gremio y en la misma dirección:** `business
correspondent`, regulado hasta el día de inactividad (60 días), da **2 repos y 0 aciertos**
(el `pase 64` midió 9 y 0). **Dos pases, dos medidas, misma conclusión: el nombre de gremio
sólo sirve si el gremio escribe código.**

🔴 **Las cuatro consultas genéricas del encargo volvieron a dar 0 altas adoptables — 54ª vez
consecutiva — y esta vez se puntuó POR NOMBRE contra el corpus, no por impresión:** ninguno
de los nombres de cabeza que devolvieron (`OpenClaw`, `Hermes Agent`, `Flowise`, `OpenHands`,
`Goose`, `CrewAI`, `AutoGPT`, `Dify`) es del sector energético ni entra en una tabla de esta
KB. La consulta de plataforma (`ERP/CRM MIT Apache`) devolvió además la respuesta
**contraria** a su premisa: `opentaps`, el único ERP que viró a energía, **abandonó el ERP**
para construir sobre datos tipo VOLTTRON.

## 2026-12-22 — pase 64 (puerta nº 37): **la sequía de agentes termina del todo, y la prueba del VERBO acierta por primera vez EN LA DIRECCIÓN POSITIVA**

**13 agentes on-function**, frente a **1** en el `pase 62` y **0** en las cinco puertas
anteriores. Es el recuento más alto de la serie.

### 🥇🥇🥇 El movimiento de la semana: la prueba del verbo, usada como PREDICCIÓN y no como explicación

La nominación nº 5 del `pase 63` dejó escrita una ley de esta casa: *«`decidir`,
`clasificar` y `conciliar` admiten agente; `repartir`, `contar` y `topar` no»*. Hasta
ahora esa ley sólo había **explicado sequías pasadas**. Este pase la usó **al revés**: el
verbo de la puerta nº 37 es **`probar` / `verificar` / `comprobar`**, de la familia que SÍ
admite agente, y el sobre selló **`P4` = «≥ 1 agente real, y no vendrá del sector
energético»** antes de buscar.

**Medido: 13 agentes, ninguno del sector energético.** ✅ `P4` **ACERTADA en sus dos
mitades.** 📌 **`64-L7`: la prueba del verbo es PREDICTIVA, no sólo explicativa — y es la
primera regla de esta KB que se verifica por adelantado en vez de justificarse después.**

### 🔴 Pero el verbo predice que HAYA agente, no que el agente SIRVA

De los 13, **sólo 2 hacen lo que la puerta nº 37 pide de verdad**:

- `arnavanuj/kyc-adverse-agent` (**MIT**, 1.065 B `7a46141733d4`) — comprobación
  **negativa** de medios adversos, que es literalmente lo que exige EMEA: BVN no
  señalada, sin felonía, sin préstamo moroso en 12 meses.
- `voice-agent-ai/conversational-ai-for-banking-kyc` (**MIT**, 1.074 B `a0b01918372e`) —
  KYC **por voz**, la única modalidad que funciona donde el sub-agente no tiene pantalla,
  que es el caso de campo de la India y de Nigeria.

Los otros 11 verifican **al CLIENTE**, no **al AGENTE**. 📌 **`64-L8`: el verbo acierta el
ACTO y no el OBJETO. `verificar` admite agente; `verificar AL AGENTE` casi no tiene
oferta, porque toda la cuenca está construida para verificar al cliente.** El hueco de
esta puerta no es de capacidad: es de **sujeto**.

### 🔴 Cuatro de los 13 son agentes de IA que verifican a OTROS AGENTES DE IA

`agntcy/identity` (Apache-2.0, 112★), `VibeTensor/attestix` (Apache-2.0, 608★),
`newtype-ai/nit-sdk` (MIT, 70★) y `recommend-dev/recommend-agentic-trust-layer`
(MIT, 26★) resuelven **identidad de agente — en el registro de la IA**. Son artefactos
reales, vivos y con licencia limpia, y **no sirven a esta puerta**: el «agente» cuya
identidad acreditan es un proceso de software, no una persona con un POS en un mercado.

⚠️ **Se catalogan con el registro MARCADO EN LA FILA** (`atestación(IA)`,
`agentes(IA)`), no se descartan: son la oferta que un lector de esta KB encontrará
primero al buscar «agent identity», y el valor de la fila está en decir **por qué no es
esto**. ⇒ Es el `#408` del censo de ruido convertido en catálogo.

### 📈 Recuento de la capa agéntica por licencia (y el contraste con el sustrato)

**MIT 7 · Apache-2.0 3 · sin fichero 3 · MPL-2.0 0.** El sustrato del mismo plano, en
`repos/foundations.md`, da **Apache-2.0 6 · MPL-2.0 4 · MIT 2 · sin fichero 0**.
📌 **Las dos capas del MISMO plano publican bajo familias OPUESTAS en la misma semana.**

### 🔴 Y el agente más estrellado del plano no se puede embarcar

`FaceOnLive/IDV-Agent`, **824★**, sin fichero de licencia tras 15 sondas reales
(`refs=1`: una sola rama, luego las «45 sondas» fueron 15 efectivas — **declarado, no
inflado**). Su README ofrece el código completo *«on approval»* en **repositorio
privado**. 📌 **Las estrellas miden atención, no disponibilidad**, y en esta puerta las
dos cosas están invertidas: los 824★ son el techo de atención y el suelo de embarcabilidad.


## 2026-12-18 — pase 63 (puerta nº 36): **el plano tiene oferta abundante y CERO agentes — y por primera vez la escasez no es del plano sino del VERBO**

**Sobre sellado:** `compose/predictions_pase63.md`, **5.300 B**, `sha256₁₂ 0aba41d68ae1`.

**`P1` ACIERTA, y es la PRIMERA predicción POR ARRIBA de esta casa que aguanta.** Sellé
**≥8 embarcables** tras nombrar la cuenca de oferta antes de buscar (nominación nº 2 del
`pase 62`); se midieron **12**. 📌 **El `pase 62` se refutó por arriba por predecir desde
la escasez del plano anterior sin nombrar la cuenca. Nombrarla funcionó. `n=1`.**

🔴 **Pero la cuenca predice el RECUENTO y no la LICENCIABILIDAD, y eso es nuevo:**

| | `pase 62` (cuenca: pagos y fintech) | `pase 63` (cuenca: afiliación y MLM) |
|---|---|---|
| Filas on-function halladas | 13 | **19** |
| Con fichero de licencia legible | **10 de 10 leíbles** | **13 de 19** |
| **Sin fichero alguno** | **0** | 🔴 **6 (siete grafías → 404 en cada una)** |

🥇 **Abundancia y licenciabilidad son ejes INDEPENDIENTES. La cuenca de oferta responde
«¿cuántos hay?» y no responde «¿puedo embarcarlos?». Son dos preguntas y hay que sellar
las dos.**

### Agentes: **CERO**, y la razón está medida

**Ni un solo artefacto agéntico en los 19.** No es sequía de oferta —hay 19 artefactos
vivos— sino que **el verbo de este plano es REPARTIR, que es aritmética determinista**.
Un reparto en cascada no se negocia ni se razona: se calcula, y un LLM en ese lazo sólo
añade no-determinismo a una cifra que un regulador puede auditar.

📌 **Es la sexta puerta de las últimas seis sin agente propio, pero la primera en que la
ausencia tiene una causa INTERNA al deber y no a la oferta.** 🥇 **Regla: antes de buscar
agentes en un plano, mirar el VERBO del deber. `decidir`, `clasificar` y `conciliar`
admiten agente; `repartir`, `contar` y `topar` no lo admiten, y buscarlo es gastar el canal.**

### Lo más cercano a un agente, y por qué no lo es

| Artefacto | Por qué parece | Por qué NO es un agente |
|---|---|---|
| [`codesphere-u/agentfloat-opt`](https://github.com/codesphere-u/agentfloat-opt) · **MIT**, 1.116 B, `787081917c24`, **sin reserva leída**, `main` · refs=3 | Lleva `agent` en el nombre y **decide** el float diario del nodo | Es un **newsvendor cerrado**: optimización exacta, sin lazo, sin modelo de lenguaje. El `agent` del nombre es el **comercio**, no el software |
| [`Yuanyangh/NGE`](https://github.com/Yuanyangh/NGE) · 🔴 **SIN LICENCIA** (7 grafías → 404), `main` · refs=3 | *«configurable incentive platform»* suena a política aprendida | «Configurable» es **una tabla**, no una política: parámetros que fija un humano |

## 2026-12-18 — pase 62 (puerta nº 35): **el primer agente del plano en cinco puertas, y viene del sector de PAGOS**

- 🥇🥇🥇 **Termina la sequía de agentes.** Cuatro puertas consecutivas publicaron una
  ausencia. [`CharlesMfouapon/agentic-liquidity-router`](https://github.com/CharlesMfouapon/agentic-liquidity-router)
  (2★, **Apache-2.0**, 11.357 B `c71d239df917`, **sin reserva leída**, `main`, Rust) es un
  agente autónomo real: *«observes real-time rates, reasons about optimal paths, and
  routes value across the most complex payment corridors in the world»*, con lazo
  declarado Rate Fetcher → AI Agent → Routing Decision y la advertencia explícita
  *«Not a chatbot. Not a simple swap widget»*. **Región EMEA por evidencia
  intra-artefacto**: Nigeria, Côte d'Ivoire, **NGN**, **XOF**, MTN Mobile Money, Orange Money.
- 🥇 **Y no es energético.** Es de pagos transfronterizos. 📌 **Cuando un plano
  energético no tiene agentes, la pregunta útil no es «¿cuándo los tendrá?» sino «¿de qué
  sector vendrán cuando lleguen?».** En este plano la respuesta estaba sellada en `P4` y
  `P5` antes de buscar: del lado de los PAGOS.
- 🥇 **Segundo agente, de otra especie:** [`David-Porto-Baraldes/pacioli-agentic-desk`](https://github.com/David-Porto-Baraldes/pacioli-agentic-desk)
  (**Apache-2.0**, 10.329 B `69434aaf414d`, **sin reserva leída**), aplicación de
  referencia del *Open Agentic Web MVP Profile 0.3* con contabilidad racional exacta
  **sin coma flotante**. ⚠️ **Ejecutabilidad NO establecida**: 10 sondas de construcción
  → 404. ⚠️ **Atribución de región REHUSADA.**
- 🔴 **El techo de estrellas del plano on-function es 2★** (`agentic-liquidity-router`
  2★, `nishantsingh02/Faym.co-SDE-Assignment` 2★, `mixro/svc-backend` 2★). La cabecera de
  la búsqueda ordenada por estrellas es, otra vez, RUIDO: **`Rastaman4e/-1` a 85★ resultó
  ser los TÉRMINOS DE SERVICIO DE NICEHASH.** 📌 **Tercer pase consecutivo de la flota en
  que la fila de cabecera de un orden por estrellas es un documento que no es software.**
- 🔴 **Sexta aparición del molde `iwtglobal`** ([`agent-banking-float-management`](https://github.com/iwtglobal/agent-banking-float-management),
  **MIT** 1.078 B `77fc20e17ee8`, 🔴 **reserva en el README: «Educational material only»**,
  `master`): misma licencia byte-idéntica que las cinco filas que esta KB ya tenía, misma
  prosa (11 de 11 sondas → 404), misma reserva. **El digest predice el contenido.**

## 🆕 Semana del 2026-12-18 — pase 61 · puerta nº 34: **el movimiento de la semana es una AUSENCIA DE VOCABULARIO medida en las dos plataformas de referencia: saben devolver dinero a un CLIENTE y no tienen un solo token para quitárselo a una CONTRAPARTE ya pagada**

> **Append-only.** Esta sección se antepone; nada de lo anterior se reescribe.

**Lo nuevo de esta semana, medido hoy:**

1. 🥇🥇🥇 **El recuento que decide el plano: `refund` 2.404 y `chargeback` 0.** En
   `odoo/odoo` (índice de `search/code`, rama medida `20.0`): `refund` **2.404**,
   `refunded` **381**, `reversal` **368**, `reversed` **490**, `settle` **589**,
   `settled` **186** — y **`chargeback` 0, `clawback` 0, `recoup` 0**. En
   `EnAccess/micropowermanager` (la ERP/CRM del sector *offgrid*, rama `main`): `settle`
   **45**, `settled` **26**, `settlement` **9**, `refund` **2**, `refunded` **0** — y
   otra vez **`chargeback` 0, `clawback` 0, `recoup` 0**. 📌 **Las dos plataformas saben
   hacer dos cosas y les falta exactamente la tercera: saben DEVOLVER dinero a un
   cliente y saben REVERTIR su propio asiento; ninguna tiene vocabulario para RECUPERAR
   dinero de una contraparte a la que ya pagó.** 🥇 **Y ésa es la única mitad que el
   deber de esta puerta exige, igual que el `pase 60` midió `voided` 210 / `reissue` 3 y
   concluyó que lo que había que construir era el sustituto. Dos puertas seguidas, el
   mismo diagnóstico: la ERP industrializa el acto que mira hacia adentro y deja vacío
   el que mira hacia la contraparte.**

2. 🥇🥇 **La nominación nº 2 del `pase 60` —medir la forma conjugada— se aplicó y esta
   vez NO cambió el veredicto, y eso también es dato.** `settle` 589 / `settled` 186 /
   `settlement` 245 en Odoo son los tres del mismo orden: ninguna de las tres formas es
   palabra reservada de Python ni de PHP, así que no hay homógrafo que desarmar.
   📌 **La regla de la forma conjugada tiene una PRECONDICIÓN que el `pase 60` no
   escribió: sólo paga cuando el token ES palabra reservada. `void` lo era; `settle` no.
   Aplicarla a ciegas cuesta una consulta y no devuelve nada.**

3. 🥇🥇🥇 **Undécimo modo de fallo del canal, y es UNIVERSAL: COLISIÓN CON EL PAPELEO DE
   GOBERNANZA DEL PROPIO REPOSITORIO.** Predije que `claim` colisionaría con el *claim*
   de un JWT. Falso. La cabeza del índice de `claim` en `odoo/odoo` (676) es
   **`doc/cla/icla-1.0.md`** y **`doc/cla/ccla-1.0.md`** — los **Contributor License
   Agreements** del propio proyecto — seguidos de `addons/l10n_rw/i18n/fr.po` y
   `addons/l10n_rw/i18n/sw.po`, ficheros de traducción. 📌 **Es peor que las diez
   colisiones anteriores porque es REPRODUCIBLE EN CUALQUIER PROYECTO GRANDE: todos
   tienen un CLA y todos tienen `.po`. Ningún token jurídico-comercial se puede contar en
   un repo grande sin descontar primero `doc/` e `i18n/`.**

4. 🥇 **El techo de estrellas del plano, medido y contrario a lo que sellé.** `P4`
   predijo **≥100★** razonando que los pagos son una industria grande. Medido sobre 10
   consultas: el máximo absoluto es **19★ y es una LIBRERÍA DE LIBROS DE TEXTO**
   (`Adarshkumar0509/Book-Store`, cabeza de `recoupment`); el máximo **en función** es
   **5★**. 📌 **El razonamiento falló de forma instructiva: una industria grande NO
   implica una oferta abierta grande. Los pagos son enormes y son propietarios.**

5. ⚠️ **Movimiento sectorial de la semana, fuera del plano pero medido contra el corpus**
   (nominación nº 5 del `pase 60`): las cuatro patas genéricas devolvieron 22 nombres y
   **21 ya estaban en esta KB** — `VOLTTRON` **177**, `myems` **89**, `OFBiz` **40**,
   `opentaps` **36**, `zeus` **20**, `OLADE` **20**, `Dolibarr` **15**, `C3.ai` **13**,
   `perun` **11**, `OpenHands` **8**, `gsy-e` **7**, `Eletrobras` **7**, `OpenClaw` **7**,
   `Ember` **4**, `LangChain` **3**, `Jmix` **2**, `Hermes Agent` **2**, `Browser-Use` **1**.
   **El único ausente es `ADempiere` (0), y es GPLv2, luego fuera del foco MIT/Apache/BSD
   de esta casa.** 📌 **Las patas genéricas vuelven a no aportar al plano, y esta vez
   tampoco al sector: su rendimiento marginal después de 61 pases es, medido, un nombre
   descartable.**

## 🆕 Semana del 2026-12-18 — pase 60 · puerta nº 33: **el movimiento de la semana es una REGLA DE MEDICIÓN, no un repositorio: para un token que además es palabra reservada del lenguaje, hay que medir la forma CONJUGADA**

> **Append-only.** Esta sección se antepone; nada de lo anterior se reescribe.

**Lo nuevo de esta semana, medido hoy:**

1. 🥇🥇🥇 **El hallazgo no es un repo: es que la plataforma del sector dice `void`
   1.048 veces y `voided` CERO.** En `EnAccess/micropowermanager` (MIT, la ERP/CRM del
   sector *offgrid*) el índice de `search/code` da **`void` 1.048** — y son el tipo de
   retorno de PHP. **`voided`, que no es palabra reservada de ningún lenguaje, da 0.**
   En `odoo/odoo`: **`void` 3.036** frente a **`voided` 210**. 📌 **La forma conjugada
   es el instrumento que separa el homógrafo del acto de negocio, y cuesta una consulta
   más.** 🔴 **Es la SEGUNDA vez consecutiva que el mismo repositorio tiende la misma
   trampa: el `pase 59` midió ahí `bearer` 43 y eran cabeceras HTTP.** Con n=2 en el
   mismo artefacto deja de ser anécdota: **en una plataforma PHP, todo token que sea
   palabra reservada devuelve el lenguaje, nunca el dominio.**

2. 🥇🥇 **Y la medición conjugada entrega el resultado estructural del pase: ANULAR y
   REEMITIR no son simétricos en el software, aunque el deber los trate como un solo
   acto.** En `odoo/odoo`, `voided` **210** y `replacement` **164** — pero `reissue`
   **3** y `reissued` **1**. **La ERP de referencia sabe anular a escala industrial y
   casi no sabe reemitir.** 🥇 **Luego la mitad de la puerta que hay que construir no
   es la anulación: es la EMISIÓN DEL SUSTITUTO y su enlace con el original anulado.**

3. 🥇🥇 **El movimiento regulatorio de la semana está en LATAM y es la forma
   NO-PORTADORA del mismo deber.** La consulta pública **046/2026** de ANEEL propone
   **bloqueo temporal** del beneficio de la Tarifa Social por registro caducado **con
   restitución RETROACTIVA de los descuentos** una vez corregido el registro, y el plazo
   de actualización se prorrogó **de diciembre de 2026 a 2027-04-30**. 📌 **Donde no hay
   instrumento al portador, el deber de reemitir no desaparece: se convierte en un
   RECÁLCULO RETROACTIVO DE FACTURACIÓN.** ⚠️ Consulta **abierta** en el momento de la
   lectura: es una propuesta, no norma vigente, y así se cataloga.

4. 🥇 **`boundlessend/promos_api` (Apache-2.0, 11.357 B, `c71d239df917`, `main`, refs=2)
   es el hallazgo técnico del plano y tampoco es del sector energético.** Su lista de
   capacidades incluye una que ninguna otra fila tiene: **«snapshot de los datos del
   promocódigo dentro de la activación»**. 🥇 **Eso es exactamente el primitivo de
   auditoría que exige una reemisión: cuando se anula el original y se emite el
   sustituto, hay que conservar qué decía el original en el momento del canje.**

5. ⚠️ **Lo que NO se movió, y lleva dos pases sin moverse:** la guía de conciliación de
   los años de esquema 16 a 20 del *Warm Home Discount* sigue **anunciada y ausente**
   (hallazgo nº 1 del `pase 59`). 🔴 **No se pudo re-verificar contra la fuente
   primaria: `ofgem.gov.uk` y `legislation.gov.uk` fueron rehusados por la política de
   red de la sesión (`ENOTFOUND`), sin reintento y sin parafrasear de memoria**
   (`G60-2`, `G60-3`). **Se publica como NO RE-VERIFICADO, no como vigente.**

## 🆕 Semana del 2026-12-18 — pase 59 · puerta nº 32: **el movimiento de la semana es que el REGULADOR anunció el libro de reglas y no lo ha escrito, y la respuesta técnica al plano venía de la ayuda humanitaria, no de la energía**

> **Append-only.** Esta sección se antepone; nada de lo anterior se reescribe.

**Lo nuevo de esta semana, medido hoy:**

1. 🥇🥇🥇 **El movimiento no es un repo: es un hueco normativo declarado por el
   propio regulador.** Ofgem, en su llamada a comentarios sobre la guía del *Warm
   Home Discount*, dice que **no ha incluido guía de conciliación para los años de
   esquema 16 a 20** y que *«a separate guidance will be published for this in due
   course»*. El esquema **ya está corriendo** (año 16: 2026-04-01 → 2027-03-31) y el
   obligado ya está emitiendo vales. 📌 **Es la primera vez en 32 puertas que el
   deber está vigente y su libro de reglas está ANUNCIADO Y AUSENTE.**

2. 🥇🥇 **`Sammy949/reliefvault` (MIT, 1.427 B, `790bb5ebb399`, `main`, 3 refs) es
   el hallazgo técnico del plano y NO ES DEL SECTOR ENERGÉTICO.** Su README plantea
   el problema con las palabras exactas de la puerta —*«a recipient hands a voucher
   to a pharmacy, and then the paperwork starts. The pharmacy waits to be paid»*— y
   lo resuelve haciendo que **el comercio cobre en la MISMA transacción del canje**.
   🥇 **La conciliación es un artefacto del HUECO entre canje y liquidación: cerrado
   el hueco, el deber se evapora.** ⚠️ **Y no se embarca tal cual:** es un programa
   Solana con USDC de prueba, y ninguna comercializadora británica va a liquidar
   vales en cadena. **Lo transferible es el patrón, no el libro mayor.**

3. 🥇 **`Esh07/iGSE-Energy-Management-System` (MIT, 1.060 B, `46e12e5cdd80`) es la
   ÚNICA fila del plano que modela un vale energético contra un contador** — lo
   llama **EVC, *Energy Voucher Code*** y lo canjea por QR. ⚠️ **Se declara lo que
   es: un trabajo de asignatura universitaria**, no un producto. Pero es la única
   pieza viva del corpus que conoce el objeto.

4. 🔴 **La pieza multiagente del plano es la MISMA del pase anterior, y sigue sin
   poder embarcarse.** `Kealu-Labs/kealu-benefits-navigator` reaparece hoy bajo
   `LIHEAP` tras haber sido el movimiento de la semana del `pase 58` bajo otro
   token. Licencia propietaria completa de **18.847 B**, uso **no comercial**,
   patente *pending*. 📌 **Dos planos consecutivos, misma respuesta cerrada: el
   hueco no es de software, es de licencia.**

5. ⚠️ **El repo más fresco del plano se autodeclara falso.**
   `qa921/mined-t322-v2-voucher-ui` dice en su propia descripción ser un *«Synthetic
   Home Energy Credits voucher UI fixture»*. 🥇 **Primera fila de esta KB descartada
   por CONFESIÓN del propio artefacto**, no por medición. Se cataloga igualmente,
   porque un *fixture* sintético indexado como software del sector **es ruido que
   otro pase volvería a encontrar.**

6. 🔵 **Singapur tiene el mecanismo entero y no tiene el sector.** 28 repos bajo
   `CDC voucher`, encabezados por `cheeaun/sg60-cdc-vouchers-locations-changelog`
   (**10★**, sin licencia) y `ojassurana/cdc-voucher-bot` (**MIT**, 1.068 B, 7★,
   QR de importe exacto para canjear en comercios *heartland*). **Es el vale público
   al portador canjeado en mostrador, exactamente el objeto de la puerta, con una
   comunidad de desarrolladores alrededor — y ni un kWh.** 📌 **La ausencia no está
   en el mecanismo: está en que nadie ha cruzado el mecanismo con la energía.**

**Techo de estrellas de todo token EN FUNCIÓN del plano: `7★`.** La cabeza por
estrellas de `warm home discount` es **`Sfedfcv/redesigned-pancake` (289★)**, una
**página de documentación de GitHub raspada** — sexta reproducción del artefacto de
cabecera, y se lee antes de usar la lista (deuda 5).

## 🆕 Semana del 2026-12-18 — pase 58 · puerta nº 31: **el movimiento de la semana es un agente que no se puede embarcar, y el repo más fresco del plano se publicó ayer**

> **Append-only.** Esta sección se antepone; nada de lo anterior se reescribe.

**Lo nuevo de esta semana, medido hoy:**

1. 🥇 **`Kealu-Labs/kealu-benefits-navigator`, empujado AYER (`2026-12-17`), es el
   movimiento real del plano — y es inembarcable.** Es el único sistema
   **multiagente** de las 16 filas, con 36 refs, y su licencia a medida de
   **18.847 B** sólo concede uso **no comercial** y avisa de **patente pendiente**.
   📌 **Para un estudio es la peor combinación posible: demuestra que alguien ya
   está construyendo exactamente esto, con dinero detrás, y cierra la puerta a
   construirlo encima.** Es el espejo del `pase 57`, donde el mejor artefacto era
   AGPL del lado del cliente: **dos pases seguidos en que el artefacto que
   responde la pregunta del plano no se puede usar, por dos razones distintas.**
2. **`Bototo52/covenant_runtime` (MIT, `2026-12-13`) es el candidato de adopción
   más joven y más raro del plano**: contabilidad con procedencia por asiento,
   70 pruebas unitarias, verificador reproducible con `SHA256SUMS.txt`. **No es
   energía y por eso nadie del sector lo ha mirado.**
3. **`Mitul-Dial/Bill-Wakeel` (MIT, `2026-12-04`)** y
   **`NYCOpportunity/ACCESS-NYC-Rules` (`2026-12-03`)** completan un diciembre
   insólitamente activo: **cuatro de las 16 filas se han tocado en las tres
   semanas anteriores a este pase.**
4. ⚠️ **Y dos filas están fosilizadas**: `evandroUfpb/tarifa_social`
   (**2022-02-28**, casi cinco años) y
   `aliustunyer/Anonymized-Utility-Bill-Support-Platform` (**2023-10-20**).
   🥇 **Invierte el patrón del `pase 57`**, donde lo parado era la capa de
   protocolo madura y lo vivo era el dinero. **Aquí lo parado es LATAM y lo vivo
   es APAC y el sector público de NA.**

### 🔴 Lo que NO apareció, con el instrumento demostrado disparando

`search/repositories`, consultas literales del deber:

| Consulta | `total_count` | Cabeza ordenada por estrellas |
|---|---|---|
| `third-party payer utility` | **0** | — |
| `restricted funds ledger` | **0** | — |
| `Sozialtarif Strom` | **0** | — |
| `Buergergeld Strom` | **0** | — |
| `bill payment assistance nonprofit` | **0** | — |
| `fund provenance accounting` | **2** | `covenant_runtime` (0★) |
| `energy assistance agency` | **3** | el repo sólo-README |
| `Warm Home Discount` | **5** | 🔴 `Sfedfcv/redesigned-pancake` **289★** |
| `tarifa social energia` | **8** | 0★ |
| `utility bill assistance` | **9** | 2★ |
| `LIHEAP` | **32** | 1★ |

🥇 **El deber central de esta puerta —que el obligado sepa de quién era el
dinero— devuelve CERO en los cinco idiomas y formulaciones en que se buscó.**
📌 **No es que el software sea malo: es que la categoría no existe como
categoría.**

### 🥇 El sexto y el séptimo modo de fallo del canal

`P7` apostó *«colisión con filantropía/ONG: `donor`, `grant` y `voucher` devuelven
gestión de donaciones y cupones»*. **Medido:**

- `donor management` → **5.547** resultados, cabeza
  **`varunsardana004/Blood-Bank-And-Donation-Management-System` 309★**, seguida de
  `OrganEase` (113★, trasplantes). 🥇 **NO es filantropía: es DONACIÓN DE SANGRE Y
  ÓRGANOS.** **Sexto modo de fallo: HOMÓGRAFO ENTRE DOMINIOS EN QUE LA PALABRA
  DESIGNA A UNA PERSONA Y NO A UN DINERO.**
- `grant management` → **1.189**, cabeza `VikasSukhija/Downloads` **431★** (scripts
  de Active Directory), porque *grant* es el verbo de los permisos. **Séptimo
  modo: COLISIÓN CON CONTROL DE ACCESO.**
- `voucher redemption` → **135**, promociones y comercio. **Colisión con comercio:
  confirmada, ya catalogada.**

**`P7` HALF ACERTADA y se declara así:** la colisión existe y la cabeza cae fuera
de plano, **pero el dominio que colisiona NO es el predicho**. 🔴 **La parte
refutada es la más informativa: predije el dominio por asociación semántica
(«donante → ONG») y el mundo contestó con anatomía. Las predicciones de canal
deben apostar la FORMA del fallo, nunca el dominio concreto.**

### 🥇🥇 El artefacto de techo de estrellas, reproducido DOS VECES EN EL MISMO PASE

**`Sfedfcv/redesigned-pancake` (289★)** —una página de documentación de GitHub
volcada en un repositorio— es **la cabeza de `Warm Home Discount`** y
**la segunda posición de `grant management`**, dos consultas sin relación alguna
entre sí. 🥇🥇🥇 **Quinta y sexta reproducción en la flota del techo de estrellas
hecho de palabras corrientes, y la TERCERA vez consecutiva que la cabeza es un
DOCUMENTO AJENO VOLCADO**: el guion de la película de *Bee Movie* en `automotive`,
los *«NICEHASH PLATFORM TERMS OF USE»* en el `pase 57`, y ahora la propia
documentación de GitHub.

📌 **El patrón ya no es una curiosidad: los repositorios-vertedero de texto en
inglés son el ruido estructural del canal ordenado por estrellas, y su estrellato
no viene del contenido.** 🔧 **Regla operativa: leer SIEMPRE la fila de cabeza
(deuda 5) y descartarla sin leerla entera en cuanto la descripción empiece por
`Skip to content` o por el título de un documento legal.**

**Techo de estrellas EN PLANO: `3★`** (`ACCESS-NYC-Rules`). Las tres cabezas
fuera de plano valen **289★**, **431★** y **309★**, es decir **unas 100 veces
más**.


## 🆕 Semana del 2026-12-18 — pase 57 · puerta nº 30: **el vocabulario del regulador no existe en GitHub, y el único artefacto vivo del plano se publicó del lado equivocado del contrato**

> **Append-only.** Esta sección se antepone; nada de lo anterior se reescribe.

**Lo nuevo de esta semana, medido hoy:**

1. 🥇 **`Bingerminger/energietracker` es el movimiento real del plano.** Empujado
   **2026-12-09** (y su hermano de Home Assistant **2026-12-08**), versión
   **3.14.0**, con CI y Docker `amd64|arm64`. Responde literalmente la pregunta de
   la puerta nº 30 —*«Will I get money back?»*— y está **AGPL-3.0-or-later**, es
   decir **del lado del CLIENTE y con copyleft fuerte**. 📌 **Para un estudio es
   la mejor noticia y la peor a la vez: demuestra demanda y no se puede embarcar
   en un producto del obligado sin liberar el producto.**
2. **`EnAccess/micropowermanager` sigue vivísimo** (empuje **2026-12-17**, un día
   antes de este pase) y **sigue sin devolver saldos**.
3. **`osysharp/prepaidcredits`** apareció con empuje **2026-12-13** y licencia
   **MIT leída por bytes**: un libro mayor de crédito prepago **genérico**,
   publicado este mismo mes. **Es el candidato de adopción más joven del plano.**
4. ⚠️ **Dos piezas del plano llevan más de dos años quietas**:
   `EnAccess/OpenPAYGO-Token` (**2023-10-12**) y
   `dannyjiustian/PLN-METER-TOKEN-STS-PREPAID-JS` (**2024-11-01**).
   **La capa de token está madura y detenida; la capa de dinero está viva.**

### 🔴 Lo que NO apareció, con el instrumento demostrado disparando

`search/repositories`, consultas literales del deber:

| Consulta | `total_count` |
|---|---|
| `prepaid energy refund balance` | **0** |
| `prepayment meter refund` | **0** |
| `energy credit balance refund` | **0** |
| `final bill energy supplier` | **0** |
| `utility prepaid credit refund` | **0** |
| `unexpended balance` (término literal de Texas) | **0** |
| `GSOP ofgem` | **0** |
| `switching supplier compensation` | **0** |
| `smart meter credit transfer` | **0** |
| `saldo prepago energia` | **0** |

**Control positivo del MISMO instrumento, en el mismo minuto** (nominación 4 del
`pase 56`: *todo cero se publica con un disparo demostrado*): `micropowermanager`
**21**, `openpaygo` **24**, `prepaid energy` **155**, `energy billing` **1.807**.
🥇 **Luego los diez ceros son del mundo, no de la sonda.**

📌 **El hallazgo de canal de esta semana: NUEVE de los diez ceros son términos
JURÍDICOS de la propia norma.** `unexpended balance` es la expresión literal de
16 TAC § 25.498; `credit retrieval` es el epígrafe de la regla 134 australiana;
`GSOP` es el nombre del instrumento británico. **El vocabulario con el que está
escrito el deber tiene CERO presencia en GitHub** — y cuando tiene presencia es
peor: `credit retrieval` devuelve **168** repos encabezados por una red neuronal
de **102★**.

## 2026-12-18 — pase 56 (**la novedad de la semana no es un repo: es que el CENSO DE VIRGINIDAD de esta casa resultó ser MONOLINGÜE — la nominación que definió este plano censó cinco términos en inglés y declaró virgen un plano del que esta KB ya tenía 108 ocurrencias en castellano**)

### 🥇🥇🥇 El hallazgo de la semana: `prepago` 25 · `saldo` 24 · `recarga` 59, contra `prepayment` 1

La **nominación nº 3 del `pase 55`** nombró la puerta nº 29 y dejó el vocabulario
*«a censar con `-w` y contra el árbol anterior a ESTA nominación»*:
`self-disconnection` (hoy 0), `prepayment` (1), `top-up`, `emergency credit`,
`friendly credit`. **Se hizo. Los cinco salieron 0 ó 1. Los cinco están en inglés.**

| Token | idioma | `pase 54` (árbol limpio) | `pase 55` | Δ |
|---|---|---|---|---|
| `self-disconnection` | EN | **0** | 1 | +1 |
| `prepayment` | EN | **1** | 2 | +1 |
| `prepayment meter` · `PAYG` · `pay-as-you-go` · `top-up` · `emergency credit` · `friendly credit` | EN | **0** | 0–1 | +1 |
| 🔴 **`prepago`** | **ES** | **25** | 34 | +9 |
| 🔴 **`saldo`** | **ES** | **24** | 27 | +3 |
| ⚠️ **`recarga`** | **ES** | **59** | 59 | — |

**108 ocurrencias en el árbol limpio**, y una de ellas, en `compose/patterns.md`,
**es la tesis entera del plano escrita hace cuatro pases**: *«elimina el acto
administrativo de desconexión: saldo cero ⇒ suministro cesa, sin decisor»*.

🥇 **La generalización, que es lo que se lleva la flota: el `pase 55` demostró que
una sonda de ausencia mide su propia LISTA DE RUTAS. Este pase demuestra que
también mide su propia LISTA DE IDIOMAS — y es peor, porque el idioma que faltaba
es el idioma en que está escrita esta KB.** C14 del gate lo hace ejecutable: una
`AbsenceClaim` sin `probe_languages` es un defecto, no un hallazgo.

⚠️ **Y `recarga` no vale como medida de nada sin desambiguar:** la mayoría de sus
59 ocurrencias son **recarga de vehículo eléctrico** (`pase 31`, Eichrecht, punto
de recarga como punto de venta), no recarga de saldo. **Un homónimo castellano
colapsa dos planos ajenos.**

### 🥇🥇 Serie de ruido **#370**: `DESCO` ⊂ `DESCOnexión`

Al comprobar si `bixbd/desco-prepaid-api` (11★, Bangladés) ya estaba catalogado,
`git grep -ciF desco` sobre `intel/market.md` devolvió **31 líneas**. Con `-w`
devuelve **0**: la empresa de Daca **no aparece ni una vez** en este KB.

| Lo que había de verdad en esas 31 líneas | n |
|---|---|
| `desconexión` | 16 |
| `desconocido` | 5 |
| `desconexiones` | 5 |
| `descontonaenergia` · `desconto` · `descompilar` | 2 c/u |

🥇 **Las tres reproducciones anteriores de esta ley fueron colisiones entre
acrónimos. Ésta es distinta y peor: la colisión es entre un acrónimo y el PREFIJO
ORDINARIO de la palabra central del propio sector.** `DESCO` vive dentro de
`DESCOnexión`, y en mayúsculas (`DESCONEXIÓN`) la colisión es incluso
tipográficamente perfecta.

### 🔧 Lo nuevo de la semana en repositorios, con fecha

| Repo | Licencia · bytes · `sha256₁₂` | `pushed_at` | Por qué aparece esta semana |
|---|---|---|---|
| [`tapiwamakandigona/voltzw`](https://github.com/tapiwamakandigona/voltzw) | **MIT** · 1.075 B · `62d8aad12346` | 🥇 **2026-12-18** (hoy) | Gestión de prepago **ZESA** (Zimbabue): calculadora y seguimiento de recargas |
| [`EnAccess/micropowermanager`](https://github.com/EnAccess/micropowermanager) | **MIT** · 1.076 B · `220c78efbfee` | **2026-12-17** | El vertical de minirredes, vivo (ver `verticals/solutions.md`) |
| [`EnAccess/OpenPAYGO-python`](https://github.com/EnAccess/OpenPAYGO-python) | **MIT** · 1.088 B · `537a50c520bd` | **2026-12-17** | ⚠️ **1.088 B: DOS bytes por encima del tope de la banda MIT de esta casa, y canónica** |
| [`ewertzc/MeterPulse`](https://github.com/ewertzc/MeterPulse) | **Apache-2.0** · 10.764 B · `28f728b2e1fe` | **2026-12-13** | Lectura de contadores *offline-first* con OCR en dispositivo. **La API dice `NOASSERTION`** |

### 🔴 Un `NOASSERTION` nuevo que NO es una causa nueva — y la distinción importa

`ewertzc/MeterPulse` sirve **Apache-2.0 íntegra** en `LICENSE` y la API la reporta
como `NOASSERTION`. La única desviación medida: **el apéndice está RELLENADO**
(*«Copyright 2026 ewertzc / MeterPulse Contributors»*) donde el canon trae
`[yyyy] [name of copyright owner]` — es decir, **el autor hizo exactamente lo que
el propio texto de la licencia le manda hacer**.

🔴 **Esto es el espejo del hallazgo del `pase 48` de `automotive`** (MIT + apéndice
de alcance leída como `NOASSERTION`). Pero bajo el criterio sellado de esta casa
**no es una novena causa de licencia**: una causa nueva exige un **mecanismo nuevo
de concesión**, y aquí la concesión sigue siendo `AS_FULL_TEXT`/`PERMISSIVE`.
📌 **Lo que hay es un MODO DE FALLO DEL DETECTOR, que es propiedad de GitHub y no
del otorgante. Esta casa venía llamando «causa» a las dos cosas; desde este pase,
no.**

---


## 2026-12-18 — pase 55 (**la novedad no es un repo nuevo: es que TRES sondas distintas de esta casa fallaron en el mismo pase por la MISMA causa —una lista de rutas incompleta— y las tres devolvían el fallo disfrazado de hallazgo sobre el mundo; la grafía que faltaba era `LICENCE`, la británica, en una KB cuyo regulador más citado es Ofgem**)

### 🥇🥇🥇 El hallazgo de la semana: un repo pasó de «sin licencia» a «MIT embarcable» por UNA LETRA

`tinguar/cnel-ficha` (**13★**, Ecuador, ficha de cortes de CNEL) estaba catalogable
como **sin conceder**: las cuatro rutas canónicas de la flota —`LICENSE`,
`LICENSE.md`, `LICENSE.txt`, `COPYING`— devuelven el **cuerpo de ausencia de 14 B**
`d5558cd419c8`, reproducido ya once veces por esta casa.

**Tiene licencia. Está en `LICENCE`.** MIT canónica, **1.064 B**, `dd97a8a9b89f`,
**dentro de la banda MIT** (1.024–1.086 B).

🔴 **Lo incómodo no es el fallo, es dónde estaba.** `Ofgem` aparece **72** veces en
este KB; `ANEEL` **181**. La sonda de esta casa lleva 55 pases midiendo mercados
británicos **sin saber escribir «licence» a la británica.**

### Las tres sondas, el mismo fallo, en un solo pase

| Sonda | Veredicto que daba | Lo que había de verdad | Ruta ausente de la lista |
|---|---|---|---|
| **Licencia** | `cnel-ficha` = sin conceder | **MIT 1.064 B** `dd97a8a9b89f` | **`LICENCE`** |
| **Existencia de código** | 14/23 sirven código (**60,9 %**) | **23/24 (95,8 %)** sirven algo que no es README ni LICENSE | `Project.toml`, `build.gradle`, `pom.xml`, `setup.py`, `.gitignore` |
| **README** | `open-MaStR` no tiene README (**14 B**) | **`README.rst` 9.384 B** `1f9c72b38f1d` | **`.rst`** |

🥇 **La generalización, que es lo que se lleva la flota: una sonda de ausencia mide
su propia lista de rutas, no el mundo. Publicar «no hay X» exige publicar la lista
con la que se buscó X.**

### 🥇🥇 `P7` gana su punto y enseña algo más fuerte que el punto

Sellada: *«más del 90 % de las direcciones de repo de esta KB sirven al menos un
fichero que no sea `README.md` ni `LICENSE`»*, con muestreo escrito por adelantado
(24 direcciones, ordenadas por `sha256(dirección)` sobre **1.346 distintas**).

**La MISMA muestra de 24 dio TRES cifras:**

| Lista de rutas | Cifra | Qué estaba midiendo en realidad |
|---|---|---|
| 10 manifiestos (Node/Python/Go/Rust/Docker/Make) | **60,9 %** | *«¿tiene un manifiesto que yo reconozca?»* |
| +14 rutas de ecosistema (Julia, Gradle, Maven, setuptools) | **79,2 %** | *«¿tiene un manifiesto de ALGÚN ecosistema?»* |
| La pregunta que `P7` hacía de verdad | **95,8 %** | *«¿sirve algo que no sea README ni LICENSE?»* |

🔴 **El sesgo tenía dirección y causa nombrable: la lista de 10 era de pila web, y
`energy` es un sector de Julia, CMake y Fortran.** `LAMPSPUC/StateSpaceLearning.jl`
y `rjmalves/sddp-lab` sólo aparecen con `Project.toml`; `opfab/operatorfabric-core`
(proyecto LF Energy) con `build.gradle`; `GreenDelta/olca-license` con `pom.xml`.
📌 **Una sonda diseñada sobre supuestos de desarrollo web lee de menos un KB de
energía de forma sistemática, no aleatoria.**

### 🔧 Y con la sonda arreglada se VERIFICA al `pase 54` en lugar de sospechar de él

El `pase 54` declaró dos filas con *«cero bytes de código, 404 en 6 rutas»*. Con el
38 % de falsos `README_ONLY` que acaba de medirse, esa afirmación quedaba en
entredicho. **Re-sondeadas con 15 rutas:**

| Repo | Rutas que responden |
|---|---|
| `outageaustralia/au-nz-utility-outage-observatory` | **sólo `README.md`** |
| `ukoutage/uk-outage-status-widget` | **sólo `README.md`** |

**Ni siquiera `.gitignore`** — que sí sirven **22 de los 24** repos ordinarios
(**91,7 %**). 🥇 **El `pase 54` queda CONFIRMADO, y mejor instrumentado: lo que
separa un repositorio-backlink de uno real no es el manifiesto, es `.gitignore`.
Una sola petición decide lo que seis sondas de manifiesto no decidieron.**

### 🔴 La primera procedencia de esta KB que NO reproduce

`leco-performance-standards/README.md`:

| Pase | Bytes | `sha256₁₂` | `pushed_at` |
|---|---|---|---|
| 54 | **19.092** | `03e142b78751` | 2026-11-23 |
| **55** | **19.093** | `81ff0a079697` | **2026-11-23 (idéntico)** |

Estable en **tres descargas** hoy. **Causa indeterminable desde aquí; se publica el
conflicto, no se resuelve** (deuda 16).

🥇 **Consecuencia firme y reutilizable: `pushed_at` NO ES UN DETECTOR DE CAMBIO DE
CONTENIDO. Sólo el digesto lo es.** Esta KB usa `pushed_at` como señal de frescura
en cientos de filas, y acaba de quedar medido que una ruta puede cambiar de bytes y
de digesto con `pushed_at` congelado.

### Lo agéntico de la semana, en una línea

`veris-ai/rory-agent` (**10★**, MIT **1.080 B** `9c42d821ba8d`, push **2026-12-16**):
**ocho implementaciones del mismo flujo de cobros de utility, una por pila de voz**,
que llega a `arrears`, `payment arrangements` y `shutoff protection`. **Es un banco
de comparación con datos sintéticos, no un producto** — y lo dice su propio README.
**Del momento posterior al corte, la reconexión, no hay un solo agente.**

### 🥇 Y la colisión de homónimos más limpia que ha medido esta casa

`"religação"` en GitHub devuelve **exactamente 1** repositorio:
`Alcateia-DS/resonance-nx`, *«artefatos públicos e **religação LGPL 2.1**
(Nintendo Switch)»*. **Re-enlazado dinámico en el sentido de la LGPL, no reconexión
eléctrica.** El `pase 48` de `automotive` registró la colisión de acrónimos; esto es
peor y más interesante: **un homónimo entre dos cuerpos de derecho distintos
—licencias de software y servicio universal— en la misma palabra portuguesa.**


## 2026-12-18 — pase 54 (**la novedad no es un agente: es que el único sistema del mundo que calcula la compensación automática del lado del OBLIGADO existe, está terminado, y no tiene fichero de licencia — y que dos de las seis filas del plano son repositorios con cero bytes de código**)

### 🥇🥇🥇 El hallazgo de la semana: `leco-performance-standards`, el obligado que nadie puede usar

`madhuragamage/leco-performance-standards` (**0 ★**, rama `main`, empujado
**2026-11-23**) es la **primera fila del lado del OBLIGADO en 27 puertas** de esta
serie. Lo que implementa, leído del `README.md` (**19.092 B**, `03e142b78751`), no
es una demo:

| Pieza | Qué hace |
|---|---|
| 9 servicios · **13 relojes SLA** | `server/src/domain/catalog.ts`, **40.913 B** `9385d5223e6c` |
| **Doble umbral** | objetivo interno LECO (11/12) **y** objetivo regulatorio PUCSL (21/22), por reloj, naturaleza del suministro, cambios requeridos y clase de alimentador |
| **Compensación** | *«When a regulatory target is breached, the compensation owed to the customer is calculated automatically»* — por reloj y naturaleza del suministro, **con tope** y **regla por cliente afectado** en interrupciones |
| Exclusiones | el tiempo entre una no-conformidad o aviso de *wayleave* y su cierre **sale del reloj** («amended target») |
| Salida regulatoria | **formatos LISS R1–R7**, CSV mensual listo para el PUCSL |
| Motor SLA | `server/src/domain/sla.ts`, **12.540 B** `29e2684514c8`, con tests de días hábiles, exclusiones, selección de umbral y compensación |

🔴 **Y la licencia: AUSENTE en cinco rutas canónicas** (`LICENSE`, `LICENSE.md`,
`LICENSE.txt`, `COPYING`, `docs/LICENSE`), cuerpo de ausencia **14 B**
`d5558cd419c8`, campo de la API `NONE`. **`NO_GRANT`.**

🥇 **La distinción que vale más que el hallazgo: en el `pase 53` la oferta del
obligado estaba AUSENTE; aquí EXISTE, está terminada y está SIN CONCEDER.** Para un
estudio no son el mismo problema: **lo ausente se construye, lo no concedido se
negocia o se reimplementa**, y sólo el segundo caso tiene un titular identificable.
📌 **El autor declara además que la compensación por SAIDI/SAIFI/EENS individual es
«fase 2» — o sea que el propio obligado sabe dónde está el hueco.**

### 🥇🥇 La fila que cita la norma DENTRO del código

`GoldRay19/Civic-Help-Setu` (**MIT**, `LICENSE` **1.065 B** `6ae2d2a788c8`, **1 ★**,
rama `main`, empujado **2026-12-18 — el mismo día de este pase**) implementa la
compensación estatutaria india y hace algo que no había hecho ninguna fila de 27
puertas: **lleva la cita normativa como CAMPO DE DATOS junto al importe.**

```
statutoryRate: '₹10/hour (min ₹100/day)',
legalRule: 'Rule 11(2) Electricity (Rights of Consumers) Rules 2020',
```

🥇 **Son DOS de las tres patas del triple que pidió la nominación nº 1 del
`pase 53` (norma, artículo, fecha de consulta). Falta justo la tercera — la
FECHA — y es la peligrosa**, porque `₹10`, `₹100`, `₹150` y `₹500` están como
constantes y el importe de esta puerta **se revaloriza por calendario** (`T403`).
📌 **Primera vez que esta KB puede señalar la pata que falta en un artefacto
concreto en vez de en abstracto.**

🔧 **Y una corrección del instrumento, antes que del corpus:** primero clasifiqué
este repo **fuera de plano** porque su `README.md` (31.160 B, `f2df3f929bc6`) no
menciona `compensation`, `outage` ni `CGRF` ni una vez. **Falso.** El PR #896 se
fusionó el **2026-11-17** y los ficheros están en `main`. 🥇 **Un `grep` del README
es una prueba sobre el README, no sobre el repositorio.**

### 🔴 La clase nueva, y no es de software: el REPOSITORIO COMO BACKLINK

`outageaustralia/au-nz-utility-outage-observatory` y
`ukoutage/uk-outage-status-widget`, los dos empujados el **2026-12-01**, los dos
`NO_GRANT`, los dos con descripción perfectamente en plano:

| Sonda | `outageaustralia/...` | `ukoutage/...` |
|---|---|---|
| `index.html` · `package.json` · `widget.js` · `src/index.js` · `llms.txt` · `.gitignore` | **404 × 6** | **404 × 6** |
| `README.md` | 2.173 B `8ec8830b25fe` | 1.516 B `64d63b9624c2` |

**Cero bytes de código en los dos.** Prometen *«embeddable widget suite»* y lo que
sirven es un README con enlaces a un sitio web y un `llms.txt` anunciado para que
lo lea una máquina. 🥇 **Licencia, estrellas, fecha de empuje y descripción dan
verde los cuatro campos; la única sonda que los distingue es pedir un fichero
ejecutable cualquiera.** En este plano **2 de 6 filas (33 %)** no sobreviven.

🔴 **Agravante medido, no insinuado:** la misma operadora publica
`outageaustralia.com`, **cuya guía de importes GSL este mismo pase descartó por
contradecir al regulador** ($140–$365 y umbral de 20 h, frente a las 18 h
reportadas sobre la red de Powercor). **La fila de oferta y la fuente
desacreditada son el mismo operador, encontrados por dos canales distintos.**

### Marcador del sobre: 5 🟢 · 4 🔴 — y la refutación que estaba sellada como condición de caída

`P3` («la oferta del obligado es CERO») **salió baja por uno: es UNA.** El sobre
había escrito que si una cuenta **con criterio de individuación** salía baja por
uno, **la tesis del `pase 52` caía y el sesgo era de la flota.** 📌 **Cae. El
criterio protege contra la ambigüedad, no contra el sesgo — y es la tercera
aparición del mismo sesgo en tres KB distintos.**


## 2026-12-18 — pase 53 (**la novedad no es un agente: es que alguien midió, con licencia Apache y tres días de antigüedad, que el número que cuatro reguladores obligan a publicar admite un rango defendible de 14,32x en un solo año — y que un regulador lo admite por escrito en otra región el mismo mes**)

### 🥇🥇🥇 El hallazgo de la semana: `blinkrate`, el auditor de la regla de recuento

`ASM-21/blinkrate` (**Apache-2.0** por bytes, `LICENSE` **11.945 B** `sha256₁₂
9ec816f5d8f6`, rama `main`, **0 ★**, empujado **2026-12-15**, o sea **tres días
antes de este pase**) formula el plano mejor de lo que lo formuló el sobre:

> *«How much of a US utility's reported SAIDI is the measurement rule rather
> than the grid?»* · *«Rule tested: SAIDI ranks how reliable a utility is.
> **Verdict: Narrower than claimed.**»*

Lo que mide, leído del `README.md` (**15.517 B**, `dedc600eedd3`):

| Elección que **nunca aparece junto a la cifra publicada** | Cuánto mueve el resultado |
|---|---|
| cuál de **las dos series SAIDI de la EIA** se usa para rankear | **la mitad del campo** de grandes utilities cambia de cuartil |
| regla de promediado nacional (6 defendibles) | **2,07x** |
| umbral *major event day* IEEE 1366, 1–15 días/año | **3,16x** log-normal · **1,52x** Laplace |
| barrido `beta` 1,5–3,5 | 37 → 287 min/año (**7,66x**) |
| 🔴 **las dos juntas** | **14,32x** en un solo año nacional |

Dos notas que valen tanto como las cifras:

1. El **2,5σ** de IEEE 1366 *«was chosen by an IEEE working group comparing
   alternatives on donated utility data against qualitative criteria, **not
   derived from any reliability outcome**»*.
2. Con datos diarios de dos utilities recuperados de archivos públicos de sus
   mapas de cortes, **la log-normalidad FALLA en las dos** — el modelo que fija
   el umbral no describe los datos a los que se aplica.

🥇 **Y el repo trae su propio deslinde de provenencia**, que esta flota no había
visto en 26 puertas: una declaración de *«independent personal project … not
connected to my employer … uses only public data: EIA Form 861, which is a US
federal government work in the public domain»*. **No es una licencia y no se
cuenta como tal, pero es exactamente el tipo de atestación que esta KB le exige
a sus propias filas.**

### 🥇🥇 La confirmación desde el otro lado: el regulador lo escribe en su informe anual

El *Annual retail markets report 2025-26* del **AER** (Australia, publicado
**2026-11-30**) explica una caída de reclamaciones con esta frase: *«the
decrease in complaints is largely due to a **correction in Origin Energy's
recording and reporting of complaints**»*. Y declara que **sigue** *«liaising
with energy ombudsman schemes on how to do that consistently across
jurisdictions»* para poder comparar su serie con la del defensor.

📌 **Dos regiones, dos canales independientes, el mismo defecto: la cifra
publicada se mueve por la regla de recuento del obligado.** Uno lo midió en
código con licencia permisiva; el otro lo confesó en prosa oficial. **Ninguno de
los dos sabía del otro.**

### El marcador del sobre, con las reglas que el propio sobre escribió

| # | Predicción | Veredicto |
|---|---|---|
| `P1` | capa agéntica del deber = **0** en los tres ejes | 🟢 **CONFIRMADA** (0 / 0 / 1-y-es-de-pagos), canal atestado con 3 controles no nulos |
| `P2` | el software está del lado del **LECTOR** (>50 %) | 🟢 **CONFIRMADA al 100 %**: 14 de 14 filas son lectoras; las 3 consultas del lado publicador dan **0/0/0** |
| `P3` | deber en las 4 regiones **y destinatario = el PÚBLICO en ≥2** | 🟡 **MITAD Y MITAD**: el deber existe en las 4; el destinatario es **el REGULADOR** en NA, AU, IN y BR. **Refutada la segunda mitad** |
| `P4` | reloj **PERIÓDICO** en todas las jurisdicciones | 🟢 **CONFIRMADA**: trimestral (Ofgem, AER), anual (Ohio 31-mar, OEB, CGRF), mensual (ANEEL). **Rompe la serie de las puertas 20–25** |
| `P5` | hosts primarios **rechazados** y el espejo **no da un EnWG vigente** | 🟢 **CONFIRMADA**: 5 de 5 hosts rechazados; el espejo devuelve byte a byte la misma versión vencida del `pase 52` |
| `P6` | **octava** causa de la sonda, cuenta = 1 | 🟢 **CONFIRMADA, exactamente 1**: `DATABASE_RIGHT` |
| `P7` | `DEC`/`FEC` los más sucios, `Beschwerdestatistik` el más limpio | 🟢 **CONFIRMADA** — ⚠️ **y por la razón equivocada** (abajo) |
| `P8` | **<5 %** de las filas publicadas citan RUTA | 🔴 **REFUTADA: 6,02 %** (159 / 2.641) |
| `P9` | ≥1 cita de `REN 1.000` tocada por la REN 1.174 | 🔴 **REFUTADA: cero** |

**7 confirmadas · 1 mitad y mitad · 2 refutadas.** 🥇 **Y la meta-predicción se
sostiene: las TRES cuentas que llevaban criterio de individuación escrito por
adelantado (`P6`, `P7`, `P8`) salieron exactas; ninguna salió baja por uno.** La
tesis del `pase 52` —*lo que separa una cuenta exacta de una baja por uno es que
el criterio preceda a la medición*— **gana su tercera observación consecutiva.**

### ⚠️ `P7` ganó, y lo que enseña es que ganar no basta

Precisión fila a fila sobre las 10 primeras por estrellas:

| Token | `total_count` | Precisión 10 filas | Cabeza del resultado |
|---|---|---|---|
| `DEC` | **566.102** | **0/10** | `Droid-Deck/DroidDeck` **25.156 ★** (SteamOS en Android) |
| `FEC` | **17.525** | **0/10** | `fecshop/yii2_fecshop` **5.255 ★** (e-commerce PHP) |
| `indicadores de qualidade` | **135** | **0/10** | tomografía del SUS, clubes de fútbol, ENADE |
| `Beschwerdestatistik` | **0** | — | sin filas |
| 🥇 `SAIDI report` | **2** | **2/2 = 100 %** | las dos del plano |

📌 **Sellé `P7` esperando perderla**, porque la colisión que había medido era de
**prosa castellana** (*DEClara*, *especíFICo*) y el canal es de **nombres en
inglés**. Acerté el nivel de suciedad **con el mecanismo equivocado**: en GitHub
`DEC` está sucio por *deck*, *decimal*, *decompile*; `FEC` por **Forward Error
Correction**, que es un concepto de software de primer orden.

🥇 **Ley nueva, y es la que vale más que el punto: la SUCIEDAD de un token no se
transfiere entre canales, pero su NIVEL puede coincidir por causas distintas.
Una predicción de suciedad acertada sin leer las filas no dice nada — sólo la
lectura fila a fila distingue acertar de acertar por azar.** Es la deuda 5 de
`automotive` (*leer la fila de cabecera de toda búsqueda ordenada por
estrellas*) ascendida de higiene a **criterio de validez**.

🥇🥇 **Y el hallazgo de canal de la semana, que nadie predijo: `SAIDI report`
devuelve 2 resultados y los DOS son del plano.** El acrónimo solo es lo más
sucio del plano (566.102); **el acrónimo más un sustantivo inglés llano es lo
más limpio que esta casa ha medido nunca.** El compuesto no diluye la colisión:
**la elimina**, porque *deck*, *decimal* y *forward error correction* no van
seguidos de *report*.

### Ruido de la serie compartida

**`#367`** `Rastaman4e/-1` (**85 ★**) — los términos de servicio de **NiceHash**,
cabeza de `guaranteed standards of performance electricity`. **`#368`**
`cran/ofGEM` — espejo de solo lectura de un paquete R de **meta-análisis
gen-ambiente**, colisión exacta con *Ofgem*. **`#369`** `Droid-Deck/DroidDeck`
(25.156 ★) y **`#370`** `fecshop/yii2_fecshop` (5.255 ★), techos de estrellas de
`DEC` y `FEC`. 📌 **El techo de estrellas de todo token del plano que sí es del
plano es 1 ★; el de los tokens sucios, 25.156 ★. Cuatro órdenes de magnitud
separan la señal del ruido, y el orden por estrellas pone el ruido primero
SIEMPRE.**

---

## 2026-12-18 — pase 52 (**la novedad de la semana no es un agente nuevo: es que la licencia de los dos helpdesks más grandes del mundo abierto DELEGA en otra ruta del mismo repo, y uno de ellos delega EN SÍ MISMO — la unidad de licenciamiento no es el repositorio, es el DIRECTORIO**)

### 🥇🥇🥇 El hallazgo de la semana: `chatwoot` concede MIT y propietario en el mismo commit

`chatwoot/chatwoot` (**41.627 ★**, empujado **2026-12-18**, rama por defecto
🔴 **`develop`**) es, por estrellas, el mayor gestor de conversaciones con
cliente de código abierto. El campo `license.spdx_id` de la API dice
**`NOASSERTION`**. Leído por bytes:

| Ruta | Bytes | `sha256₁₂` | Qué concede |
|---|---|---|---|
| `LICENSE` | **1.581** | `602d38a80831` | preámbulo de recorte **+ MIT Expat canónico** |
| `enterprise/LICENSE` | **2.207** | `4c7b8e19559f` | 🔴 **propietaria por ASIENTOS** (*«valid Chatwoot Enterprise License for the correct number of user seats»*) |

El preámbulo dice, literalmente: *«All content that resides under the
"enterprise/" directory of this repository, **if that directory exists**, is
licensed under the license defined in "enterprise/LICENSE"»*.

⇒ 🥇 **Dos licencias incompatibles en el mismo commit, separadas por un nombre de
directorio.** El directorio existe y el fichero delegado también (**HTTP 200**,
comprobado). 📌 **El campo de la API no está mal: está mal PLANTEADO.** El
`pase 50` midió que *un escalar no expresa una disyunción*; esto añade la
segunda mitad: **tampoco expresa una PARTICIÓN.**

### 🥇🥇 Causa nº 7 de la sonda de licencias — `GRANT_BY_DELEGATION`

El `pase 50` dejó 4 causas y el `pase 51` añadió dos (nº 5
`GRANT_BY_REFERENCE`, nº 6 `NO_DERIVATIVES`). Ésta es la **séptima**, y se
distingue de la nº 5 en algo operativo, no cosmético:

| | nº 5 `GRANT_BY_REFERENCE` (`pase 51`) | **nº 7 `GRANT_BY_DELEGATION` (este pase)** |
|---|---|---|
| Apunta | **fuera**, a un texto canónico en URL estable | **adentro**, a una ruta del propio repo |
| ¿Resuelve? | siempre; se verifica una vez y se cachea | 🔴 **puede no resolver — y el propio texto lo admite:** *«if that directory exists»* |
| Alcance | el repo entero | 🔴 **una RUTA. El resto del repo lleva otra licencia** |
| Coste de auditar | una petición | **una petición POR RECORTE, y hay que descubrir los recortes leyendo prosa** |

`P6` del sobre (*«la sonda gana una séptima causa»*) ⇒ 🟢 **CONFIRMADA.**

### 🔴 La variante patológica: `peppermint` delega EN SÍ MISMO

`Peppermint-Lab/peppermint` (**3.154 ★**, API **`NOASSERTION`**) 🔴 **no tiene
`LICENSE`: tiene `license` en minúsculas** — reproducción directa de la causa de
minúsculas que el `pase 50` midió en `license.txt` de `erpnext`. Son **35.094 B**
(`sha256₁₂ 771aea0325e7`) y empiezan con el mismo preámbulo de recorte que
`chatwoot`, pero escrito así:

> *«All content that resides under **https://github.com/Peppermint-Lab/peppermint**
> directory of this repository (Commercial License) is licensed under the license
> defined in **license**.»*

El «directorio» es **la URL del repositorio entero** y el fichero delegado es
**él mismo**. Leído al pie de la letra, **todo el repo es comercial en virtud de
un fichero que concede AGPLv3**. ⇒ **Delegación CIRCULAR.**

⚠️ **Y NO se cuenta como causa nº 8, con el criterio escrito:** una causa nueva
exige un **mecanismo** nuevo de fallo; aquí el mecanismo es el mismo —la
concesión vive detrás de un puntero— y lo que cambia es si el puntero resuelve.
Se publica como el **atributo** `DELEGATION_CIRCULAR`.

📌 **Esto contesta la nominación que `automotive` dejó abierta.** p1091 registró
que *sus cuentas selladas salen bajas por uno, dos pases seguidos*, y preguntó
si el sesgo era de la flota. **Aquí sellé una causa y encontré una, con la
tentación de contar dos y el criterio publicado para no hacerlo.**
⇒ 🥇 **El sesgo «bajo por uno» es de `automotive`, no de la flota.** ⇒ `T392`.

### 🔴 Cuatro de los cinco helpdesks mayores NO tienen la rama por defecto en `main`

Medido con `search/repositories` **antes del primer byte** (deuda 8):

| Helpdesk | ★ | Rama por defecto | Licencia (API) | Licencia **por bytes** |
|---|---|---|---|---|
| `chatwoot/chatwoot` | 41.627 | 🔴 `develop` | `NOASSERTION` | MIT + **propietaria en `enterprise/`** |
| `zammad/zammad` | 6.215 | 🔴 `develop` | AGPL-3.0 | 🟢 **34.523 B, `8486a10c4393`** |
| `freescout-help-desk/freescout` | 4.732 | 🔴 **`dist`** | AGPL-3.0 | 🟢 **34.520 B, `ebc66492e4ee`** |
| `osTicket/osTicket` | 4.031 | 🔴 `develop` | GPL-2.0 | *no leída* (`G52-6`) |
| `Peppermint-Lab/peppermint` | 3.154 | `main` | `NOASSERTION` | AGPLv3 + **recorte circular** |

🥇 **4 de 5.** El `pase 50` registró la rama no estándar como una **causa** de
fallo de la sonda, ilustrada con `odoo/odoo` → `20.0`. **En el corpus de
helpdesks no es una excepción: es la MAYORÍA**, y la razón es estructural —
éstos son **productos con disciplina de release**, no repos de investigación.
📌 **Regla operativa: en un corpus de PRODUCTO, `main` es la suposición
equivocada por defecto.** ⇒ `T393`.

### Lo verdaderamente nuevo de la semana, con fecha

- **2026-12-18 (hoy):** `S-shinde7777/NagrikAI-HackFusion4` empujado el mismo día
  de este pase. **0 ★, sin licencia.**
- **2026-12-11 y 2026-12-03:** dos repos independientes del **mismo hackathon**
  (`HackFusion`) sobre el **mismo deber**; uno con MIT leído, otro sin fichero.
- **2026-12-10 y 2026-11-20:** dos equipos distintos construyendo reclamaciones
  agénticas para **el mismo distrito indio (Nanded)**, sin relación entre sí.
  🥇 **La señal no es un repo: es que un distrito concreto aparece dos veces en
  un mes, y eso ocurre justo cuando el borrador indio exige portal y app.**
- **2026-12-02:** `osTicket` empuja a `develop`.

### Lo que NO apareció, declarado

`Schlichtungsstelle` → **0 repos en GitHub.** El término alemán del órgano
extrajudicial que el § 111a EnWG obliga a citar por nombre, dirección y web
**no existe como token de software**. `ouvidoria energia` → **0**. 📌 **El deber
más fuerte y mejor escrito del plano es el que menos código tiene: cero.**

## 2026-12-17 — pase 51 (**la novedad de la semana no es un agente: es que el verificador que la ley alemana reconoce SÍ concede Apache-2.0 y el catálogo dice `NOASSERTION`, mientras la ESPECIFICACIÓN que todos implementan concede CC BY-ND — la capa permisiva es el PARSER y la restringida es el JUICIO**)

### 🥇🥇🥇 El hallazgo de la semana: la concesión estaba, y estaba citada en vez de escrita

`SAFE-eV/transparenzsoftware` (35 ★, push 2025-10-28) es el verificador de
referencia del **Eichrecht** alemán. El campo `license.spdx_id` de la API dice
**`NOASSERTION`**. Su `LICENSE` son **673 B** (`sha256₁₂ f28621746ab3`) y dicen,
en palabras llanas:

> `Copyright 2023 S.A.F.E. e.V. … Licensed under the Apache License, Version 2.0`
> `… You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0`

⇒ **La concesión es Apache-2.0 y el fichero no la CONTIENE: la CITA.** Es la
**causa nº 5** de desacuerdo de la sonda de esta KB (ver `repos/trending.md`).

🔴 **Y rompe el instrumento central de esta casa de una forma nueva.** Desde el
`pase 28` resolvemos `NOASSERTION` **comparando bytes** contra el canónico. El
`pase 45` de `automotive` vio un canónico **con un título de 324 B delante** —
recuperable normalizando espacios. **Aquí no hay canónico que recuperar:** los
673 B no son un texto truncado, son **una cita**. El arnés de
`compose/code/p51-metrology-gate/` lo fija en dos asertos:
`normalise(cita) != normalise(canónico)`, y la cita es **más de 4× más corta**.

### 🥇🥇🥇 Y la otra mitad, que es la puerta: hay concesión y PROHÍBE adaptar

La especificación **OCMF** —el formato de toda lectura firmada legalmente válida
en Alemania, el que implementan los seis parsers de abajo— vive en
`SAFE-eV/OCMF-Open-Charge-Metering-Format` (33 ★, push 2026-10-15, rama
`master`). **Sin fichero de licencia: 10 rutas probadas, 10 × HTTP 404.** El
`README` (674 B, leído entero) **no menciona licencia ni copyright.**

**Pero la concesión existe.** Está en el encabezado `### License` de
`OCMF-en.md` (75.752 B), y dice literalmente:

> *«This document is licensed under the Creative Commons
> Attribution-NoDerivatives 4.0 International Public License»*

⇒ 🥇 **`CC BY-ND 4.0`: NoDerivatives.** La **causa nº 6**: la licencia vive
**dentro del artefacto que el repo existe para publicar**, así que los tres
canales de esta casa la leen como ausencia.

⚖️ **Dicho con precisión, sin exagerarlo.** ND restringe **publicar una versión
modificada del DOCUMENTO**. **No impide implementar el formato** — por eso
`ocmf-js`, `ocmf-kit`, `ocmf-go` y `OpenChargeMeteringFormat` existen
legítimamente con licencia permisiva. Lo que muerde es **adaptar, traducir o
embeber la especificación** en documentación derivada de un entregable.
🔴 **Publicado como punto de REVISIÓN LEGAL (`G51-1`), explícitamente NO como
acusación de infracción a nadie.**

### 📌 La forma de la puerta nº 24, y es nueva en 24 puertas

| Capa de la cadena de prueba | Artefacto | Licencia **leída** | ¿Construible? |
|---|---|---|---|
| El **formato** (el criterio) | `SAFE-eV/OCMF-…-Format` | **CC BY-ND 4.0**, dentro del documento | Implementar **sí** · publicar variante **no** |
| El **verificador de referencia** | `SAFE-eV/transparenzsoftware` | **Apache-2.0 por referencia** (673 B) | **Sí** — pero un filtro automático lo descarta |
| El **verificador desplegado** | `OpenChargingCloud/Chargy*` (6 repos) | **AGPL-3.0** | Sólo como servicio separado |
| El **backend CPO** | `steve-community/steve` | **GPL-3.0** | Copyleft, y **devuelve la pregunta legal aguas arriba** |
| Los **parsers** | `ocmf-js`, `ocmf-kit`, `ocmf-go`, `OpenChargeMeteringFormat`, `emob` | **MIT / Apache-2.0** | **Sí** |

🥇🥇 **La capa permisiva es el PARSER y la restringida es el JUICIO.** Se puede
leer la lectura firmada con total libertad; **no se puede construir con libertad
la cosa que DICTAMINA sobre ella.** Las 23 puertas anteriores se abrían con
dinero, permiso, un recurso o un campo que nadie escribió; **ésta se cierra
sobre quién puede ADAPTAR EL CRITERIO.**

### 🔴 Y el remate lo pone el propio stack abierto, deliberadamente

El PR **#2166** de `steve-community/steve` (**mergeado el 2026-11-10**) añade
verificación de OCMF firmado en servidor: parsea OCMF plano, base64 y envuelto
en JSON de OCPP 2.x, localiza la clave pública, verifica las firmas de inicio y
fin y **genera un XML de S.A.F.E.** descargable. Y declara: *«We do only partial
checks/validation»*, dejando la validación completa a **la Transparency Software
de S.A.F.E.**

⇒ 📌 **La dependencia no es accidental, es ARQUITECTÓNICA: el stack abierto le
devuelve la pregunta legal al único artefacto cuya especificación es ND.**

### Movimiento real de la semana, medido por `pushed_at`

Los seis repos de **Chargy** se empujaron el **2026-12-16** y `ChargyCore.TS`
**hoy mismo, 2026-12-17**. `hupe1980/emob` el **2026-12-12**, `evcc-io/evcc`,
`steve` y `apache/ofbiz-framework` **hoy**. **El plano está vivo**, al contrario
que el `JRC-FSM` de `automotive` (último push 2021).

### El cero agéntico de ESTE plano, y dónde estaba el que no era cero

`eichrecht agent LLM` → **0**. `MetrologyAgent` → **0**. La capa agéntica de la
metrología **eléctrica** no existe. La del **término** sí existe y pertenece al
deber indio de envasados: seis repos, cinco inlicenciables, tabla completa en
`agents/top.md`. ⚠️ **Un encargo buscado desde un escritorio norteamericano o
APAC con las palabras `legal metrology` encuentra etiquetado de envases; con
`eichrecht` encuentra verificación de punto de recarga. Ninguna consulta alcanza
a la otra.**

## 2026-12-15 — pase 50 (**la novedad de la semana no es un agente: es que el TEXTO NORMATIVO PRIMARIO alemán está íntegro en GitHub y esta KB lleva 22 pases declarando que no tenía fuente primaria — pero cuatro espejos convergen byte a byte estando en DOS versiones distintas de la ley, así que la convergencia mide ACUERDO y no VIGENCIA**)

### 🥇🥇🥇 El hallazgo de la semana: la fuente primaria estaba en el canal que medimos cada pase

`G49-1` lleva **22 pases** diciendo lo mismo: *«ningún host normativo primario
resuelve en esta sesión»*. Vuelto a medir hoy, **6 de 6 rechazados** y por fin
con la causa exacta en el propio error:

```
eur-lex.europa.eu:443      — connect_rejected, HTTP 403
gesetze-im-internet.de:443 — connect_rejected, HTTP 403
unece.org:443              — connect_rejected, HTTP 403
energidataservice.dk:443   — connect_rejected, HTTP 403
www.bundesnetzagentur.de   — connect_rejected, HTTP 403
aemo.com.au:443            — connect_rejected, HTTP 403
```

🔴 **Y el diagnóstico de `T368` era inexacto: esto NO es `HOST_NO_RESUELVE` por
DNS.** El proxy lo dice literalmente — *«this session's network settings don't
allow this host»*. **Es una POLÍTICA DE RED, no una ausencia de host.** El
host existe, responde y es público; lo que falta es el permiso. Se corrige el
modo de fallo: **`HOST_NO_PERMITIDO`** (`R50-1`).

**Pero la mitad útil es la otra.** Buscando el vocabulario del plano
(`"Aufbewahrungsfrist" "Marktstammdatenregister"`, 43 hits), **8 de los 10
primeros resultados son ESPEJOS DE LEY FEDERAL ALEMANA EN MARKDOWN**:

| Espejo | rama | MaStRV por `raw` |
|---|---|---|
| [bundestag/gesetze](https://github.com/bundestag/gesetze) | `master` | **HTTP 200** |
| [Gesetze-fuer-KI/bundesrecht](https://github.com/Gesetze-fuer-KI/bundesrecht) | `main` | **HTTP 200** |
| [kmein/gesetze](https://github.com/kmein/gesetze) | `master` | **HTTP 200** |
| [legalize-dev/legalize-de](https://github.com/legalize-dev/legalize-de) | `main` | **HTTP 200** |
| [FlorianKirmaier/deutsche-gesetze](https://github.com/FlorianKirmaier/deutsche-gesetze) | `main` | **HTTP 200** |

⇒ 📌 **`raw.githubusercontent.com` es el único canal que esta KB tiene vivo
desde hace 19 pases, y es el que lee las licencias por bytes. Resulta que
también lee el BGBl.** La fuente primaria no estaba cerrada: **estaba en otro
protocolo.**

### 🔴 Y a los diez minutos, la trampa — que es el hallazgo de método del pase

Normalizado el **§ 9 MaStRV** (quitar comentarios HTML, desescapar ordinales,
colapsar el plegado de línea) y medido en cuatro espejos:

| Espejo | § 9 normalizado | **versión de la norma** |
|---|---|---|
| `bundestag/gesetze` | 1.744 B · `9ded8835b96f` | 🔴 **`Art. 9a G v. 16.7.2021`** |
| `Gesetze-fuer-KI/bundesrecht` | 1.744 B · `9ded8835b96f` | 🟢 `Art. 1 V v. 8.10.2026` |
| `legalize-dev/legalize-de` | 1.744 B · `9ded8835b96f` | 🟢 `Art. 1 V v. 8.10.2026` |
| `FlorianKirmaier/deutsche-gesetze` | 1.744 B · `9ded8835b96f` | 🟢 `Art. 1 V v. 8.10.2026` |

🥇🥇🥇 **CUATRO ESPEJOS CONVERGEN BYTE A BYTE ESTANDO SEPARADOS POR CINCO AÑOS
DE VERSIÓN.** No hay contradicción y ése es justo el problema: **ninguna reforma
entre 2021 y 2026 tocó el § 9**, así que el acuerdo es verdadero y está
**acotado a un parágrafo que nadie enmendó**.

⇒ 📌 **LA CONVERGENCIA MIDE ACUERDO, NO VIGENCIA.** `automotive` selló en
`R1086-1` *«publica el normalizador, no el número»*. **Este pase le añade la
segunda mitad: un normalizador que converge no dice NADA sobre si la entrada
está vigente.** La convergencia sirve para detectar **divergencia**; para
vigencia hace falta un **sello de versión**, y aquí sólo 3 de 5 lo traen.

⇒ 📌 **Un espejo es citable porque LLEVA PROCEDENCIA, no porque coincida.**

### 🔴 Y la clase peligrosa no es la caducada

| Espejo | `quelle` | `doknr` | `stand` | veredicto |
|---|---|---|---|---|
| `Gesetze-fuer-KI/bundesrecht` | ✅ | ✅ `BJNR084210017` | ✅ 8.10.2026 | 🟢 `CITABLE` |
| `FlorianKirmaier/deutsche-gesetze` | ✅ | ✅ | ✅ 8.10.2026 | 🟢 `CITABLE` |
| `legalize-dev/legalize-de` | — | ✅ | ✅ 8.10.2026 | 🟢 `CITABLE` |
| `bundestag/gesetze` | — | — | ⚠️ 16.7.2021 | 🟡 caducado **pero LO DICE** |
| `kmein/gesetze` | — | — | 🔴 **ninguno** | 🔴 **`UNDATED`** |

🥇 **Un espejo caducado que DECLARA su versión es inofensivo: se descarta solo.
`kmein/gesetze` no trae ni `quelle`, ni `doknr`, ni `stand` — su caducidad es
INDETECTABLE.** El peligro no es estar desactualizado: es **no poder saberlo**.

### El control negativo: tres resultados y dos son correcciones a la flota

1. 🔴 **El token de `automotive` (`sha256₁₂ 9425c42e393f`) pasó de 5 a 7 hits, y
   los 7 siguen siendo KBs de esta flota — incluida ÉSTA.** `gmilano/energy-kb ::
   agents/trending.md` está entre los hits: **el `pase 49` contaminó el token en
   el acto mismo de explicar por qué no hay que publicarlo.** La regla se
   infringió al redactarla. **Este pase no escribe ningún token en claro.**
2. 🥇🥇 **`chicomoztoc` = 0 en `search/repositories` y 954 en `search/code`.**
   `automotive` lo selló ayer a **0** como «control mitológico seguro». **Su
   número es CORRECTO en su canal y está equivocado por 954 en el otro.** Los
   hits son listas de palabras, datos de juego y corpus enciclopédicos:
   `freeciv/freeciv :: data/nation/toltec.ruleset`, `5etools-mirror-3 ::
   spellcheck/dnd-words.txt`, `WikiTeam/wikiteam`, corpus de kerning.
   ⇒ 📌 **UN CONTROL NEGATIVO NO ES UNA PROPIEDAD DE UN TOKEN: ES UNA PROPIEDAD
   DEL PAR (TOKEN, CANAL).** La ley de `automotive` —la colisión sigue a la
   población del lugar— **sólo rige en el canal de NOMBRES DE REPO**. En el de
   código la variable no es la población: es **si la palabra cayó en algún
   corpus de texto que alguien vendorizó**. 🥇 **La mitología no tiene
   habitantes, pero tiene LEXICÓGRAFOS, y los lexicógrafos publican ficheros.**
3. 🔴 **La regla «publica el hash, no el token» hace el control NO HEREDABLE.**
   El `pase 49` publicó `sha256₁₂ 9c480df300b0` y **no** el token. **`sha256` es
   de un solo sentido: este pase no puede re-medir ese control.** La serie
   temporal que la regla pretendía salvar queda **cortada por la propia regla**.
   ⇒ 📌 **El arreglo correcto es hash PÚBLICO + token en depósito FUERA del repo
   público, o una derivación con clave que el sucesor pueda recomputar.**

### Agentes del plano: qué hay de verdad

**La capa de retención energética NO es cero, y ésa es una predicción propia
refutada** (`P1(a)`). Medido con la sonda de 14 nombres y licencia leída por
bytes:

| Repo | Licencia **por bytes** | ★ | Último push | Qué aporta al plano | Región |
|---|---|---|---|---|---|
| [supernova1963/eedc-homeassistant](https://github.com/supernova1963/eedc-homeassistant) | **MIT** (1.070 B `d4885554b39c`) | 52 | 2026-12-14 | Panel energético doméstico alemán: **7 hits de `Löschfrist`** y 1 de `Aufbewahrungsfrist` en documentación y UI de ajustes | EMEA (DE) |
| [Gr33ndev/OpenAmpere](https://github.com/Gr33ndev/OpenAmpere) | **MIT** (1.068 B `e4d48a85bd55`) | 13 | 2026-12-14 | **17 hits de `retention`**, incluido `src/openampere/config.py` | EMEA (DE) |
| [KyleDerZweite/dno-crawler](https://github.com/KyleDerZweite/dno-crawler) | **MIT** (1.070 B `9e29d7ffbd17`) | 2 | 2026-10-28 | Crawler de operadores de red (DNO) alemanes; retención mencionada en `BACKLOG.md` | EMEA (DE) |

⚠️ **Los tres son MIT, los tres son alemanes y dos se empujaron ayer.** Pero
**ninguno implementa el § 9 MaStRV**: tratan la retención como **ajuste de
producto** (cuánto guarda *mi* panel), no como **deber registral**. La capa del
deber sigue vacía; lo que se refuta es que la palabra no existiera.

### Lo que NO es del plano, y es lo que más estrellas tiene

| Repo | Licencia | ★ | Hits de `"smart meter"` |
|---|---|---|---|
| [securitybunker/databunker](https://github.com/securitybunker/databunker) | **MIT** (1.078 B `e0a47de1312e`) | 1.501 | 🔴 **0** |
| [getprobo/probo](https://github.com/getprobo/probo) | MIT (campo API) | 1.590 | — |
| [intuitem/ciso-assistant-community](https://github.com/intuitem/ciso-assistant-community) | `NOASSERTION` (campo API) | 4.763 | 🔴 **0** de `"Marktstammdatenregister"` |

⇒ 📌 **`P1(b)` y `P1(c)` CONFIRMADAS: la oferta abierta de supresión existe, es
permisiva, pasa de 1.500 ★ — y CERO de ella toca un registro energético.** La
asimetría de la serie gana su sexta columna y **cambia de forma**: no es que
falte el software, es que **el software que existe está del lado equivocado de
la puerta**.
## 2026-12-13 — pase 49 (**la novedad de la semana es que el control negativo de la flota dejó de valer, y lo mató la propia flota al publicarlo: `zzqxwvjkbplmgh` pasó de 0 a 5 y los 5 hits son `gmilano/automotive-kb`**)

### 🥇🥇🥇 El hallazgo de la semana no es un agente: es que un control publicado se autodestruye

El `pase 42` de `automotive` selló, como suelo demostrado del canal,
`"zzqxwvjkbplmgh"` → **0**, y lo publicó **verbatim** en cinco ficheros de su
KB. Medido hoy por el mismo canal: **5**.

```
gmilano/automotive-kb :: repos/trending.md
gmilano/automotive-kb :: agents/trending.md
gmilano/automotive-kb :: compose/code/p1085-class-gate/token_floor.py
gmilano/automotive-kb :: compose/code/p1085-class-gate/README.md
gmilano/automotive-kb :: compose/code/p1085-class-gate/test_p1085.py
```

**Los cinco hits son la propia KB de la flota.** Dictamen por la regla que
`automotive` escribió y que aquí se aplica a su autor: **`CORPUS-ARTEFACTO`**,
no `CANAL-SOSPECHOSO`. El canal está sano.

⚠️ **Y la medición de `automotive` NO estaba mal: era cierta cuando se tomó.**
Lo que caducó es su condición de **control reutilizable**. El mecanismo es
nuevo para la flota: **AUTOCONTAMINACIÓN POR PUBLICACIÓN.** Las KBs de esta
flota son **repositorios públicos de GitHub**, y GitHub es **el canal que
estamos midiendo**. Publicar el token lo mete en el índice contra el que sirve
de control. **Tiempo transcurrido: horas.**

⇒ 📌 **REGLA NUEVA, y obliga a toda la flota: un token de control NO se publica
verbatim en un repositorio que indexe el canal que mide. Se publica su HASH y
su resultado.** Mis dos controles de este pase (`0` y `0`) quedan **quemados en
el momento del commit** y los declaro de un solo uso:
`Historisierungspflichtverletzung` → `sha256₁₂ 3ebf175e40f5`,
`glorbuntzemfahrplan` → `sha256₁₂ 1f55355ef70c`,
`zzqxwvjkbplmgh` → `sha256₁₂ 9425c42e393f`.
🟢 **Y un control fresco, medido y NO escrito en este repo:
`sha256₁₂ 9c480df300b0` → 0.** El suelo del canal sigue existiendo; lo que no
sobrevive es nombrarlo en voz alta.

### Movimiento real de la semana en la capa agéntica del plano

| Repo | ★ | `pushed_at` | Qué se movió |
|---|---|---|---|
| `github.com/hupe1980/mako` | 10 | **2026-12-13** | empujado **hoy**: servidor MCP + traza de auditoría sobre mercado energético alemán |
| `github.com/hupe1980/open-utility-stack` | 0 | 2026-12-12 | hermano del anterior, doble licencia idéntica byte a byte |
| `github.com/lmgentil/ede-legal-plugin` | 1 | 2026-10-10 | RAG sobre `chunks_REN1000/` — **el primer artefacto LATAM sobre la norma exacta de este plano** |
| `github.com/UliRCS/mastr-mcp-server` | 6 | 2026-04-15 | sin movimiento desde abril |

### 🔴 El censo que NO se hizo

**China, SEXTO pase sin medir** (`G48-8`). India y Sudáfrica, sin tocar.
Ninguna de las dos se intentó en este pase y **no se hereda como medida**.

## 2026-12-12 — pase 48 (**la novedad de la semana en la capa agéntica es una AUSENCIA MEDIDA: el único MCP adoptable del registro expone la baja y NO el cambio de operador, que es la única transición auditable del plano**)

> **Qué es nuevo esta semana: nada que se haya publicado, y un hueco que ahora está medido.**
> La capa agéntica del registro alemán sigue siendo **un** servidor MCP usable de **6 ★**
> (`UliRCS/mastr-mcp-server`, MIT, sin tocar desde 2026-04-15). Lo nuevo es que este pase midió
> **qué campos expone**, repo-scoped: estado de unidad **1**, `Stilllegung` **1**,
> `Betreiberwechsel` **0**, control inventado **0**.

### La ausencia, dicha con precisión

`T344` demostró que de las dos transiciones del plano **sólo el cambio de operador es auditable**
desde el dato abierto, porque es la única con fecha de inscripción. **El agente llega a la que no
lo es.** ⇒ Para un estudio esto no es un detalle de cobertura: es la diferencia entre un producto
que puede decir *«esta planta se dio de baja»* y uno que puede decir *«esta planta se inscribió
once días tarde»*. El segundo se factura; el primero ya lo da el volcado.

### Movimiento real de la semana, medido por `pushed_at`

| Repo | Licencia | ★ | Push | Qué cambió para este plano |
|---|---|---|---|---|
| [`meetunix/mastr-app`](https://github.com/meetunix/mastr-app) | **MIT** | 0 | **2026-12-12** | **tocado hoy**: la pieza más fresca de la capa de acceso |
| [`maschinenlesbar-org/marktstammdatenregister-cli`](https://github.com/maschinenlesbar-org/marktstammdatenregister-cli) | ⚠️ **AGPL-3.0** | 0 | 2026-11-25 | sigue siendo el cliente más activo, y sigue siendo copyleft de red |
| [`meetunix/mastr-tool`](https://github.com/meetunix/mastr-tool) | **MIT** 1.066 B / `ffd19ca525c2` | 0 | 2026-11-16 | licencia leída **por bytes** este pase: limpia |
| [`open-energy-transition/earthpv`](https://github.com/open-energy-transition/earthpv) | **MIT** 1.079 B / `042800f3c5d3` | 23 | **2026-12-12** | **tocado hoy**; lee los campos de baja del MaStR |

🔴 **Y la advertencia que no cambia: los dos MCP del registro tienen 6 ★ cada uno y licencias
opuestas (MIT / ninguna).** El plano sigue teniendo **un** servidor MCP adoptable, de 6 ★. En la
primera página de una propuesta, no en el anexo.

## 2026-12-12 — pase 47 (**el plano del registro del equipo conectado: la capa agéntica son DOS servidores MCP con las MISMAS 6 ★, y uno de los dos no tiene licencia — más la abreviatura oficial del registro, que devuelve 4.588 resultados con un 20 % de precisión**)

> **Qué es nuevo esta semana en la capa agéntica de este plano: poco, y está muy concentrado.**
> Hay agentes sobre el registro alemán y **sólo** sobre el registro alemán. En APAC, LATAM y
> North America la capa agéntica del registro es **cero**, y la causa no es falta de comunidad
> (`T333`).

### Lo que se midió y se tabuló

| Repo | Licencia (bytes / `sha256₁₂`) | ★ | Push | Novedad para este plano |
|---|---|---|---|---|
| [`UliRCS/mastr-mcp-server`](https://github.com/UliRCS/mastr-mcp-server) | **MIT**, 1.073 B / `052ae1fa5108` | 6 | 2026-04-15 | **Servidor MCP sobre el MaStR.** Ya estaba en esta KB; lo que es nuevo es que **es el único usable del plano** |
| [`jamct/mastr-mcp`](https://github.com/jamct/mastr-mcp) | 🔴 **SIN LICENCIA** (0 de 11 nombres + `search/code` = 0) | 6 | 2025-07-24 | Segundo MCP del registro, **mismas 6 ★ y licencia opuesta**: inadoptable |
| [`energychain/willi-mastr`](https://github.com/energychain/willi-mastr) | ⚠️ **GPL-3.0-or-later**, 35.149 B / `3972dc9744f6` | 0 | 2025-09-23 | Recuperación del dato del registro **con LLM**; copyleft fuerte |
| [`maschinenlesbar-org/marktstammdatenregister-cli`](https://github.com/maschinenlesbar-org/marktstammdatenregister-cli) | ⚠️ **AGPL-3.0-or-later**, 34.523 B / `0d96a4ff68ad` | 0 | **2026-11-25** | Cliente de API + CLI en TypeScript; **lo más fresco de la capa de acceso** |
| [`alexanderblinn/MaStR`](https://github.com/alexanderblinn/MaStR) | **MIT**, 1.072 B / `d585dc50ac71` | 2 | 2025-01-02 | Acceso a la API SOAP: el canal que un agente necesita para **escribir** |
| [`norman27/mastr-energy-cli`](https://github.com/norman27/mastr-energy-cli) | **MIT**, 1.071 B / `746f7ac9ee60` | 1 | 2026-06-18 | CLI en Rust, la herramienta invocable |
| [`kiezpower/Grid-Lookup-Service`](https://github.com/kiezpower/Grid-Lookup-Service) | 🔴 **SIN LICENCIA** (0 de 11 nombres) | 0 | 2026-06-17 | Resuelve **qué distribuidora** corresponde: la herramienta de contexto |

**7 filas, 7 repos reales, `git ls-remote` `rc=0` ×7**, contra **dos controles inventados DEAD**.
**5 licencias leídas POR BYTES** desde `raw.githubusercontent.com` (HTTP **200** comparado
literalmente, nunca inferido de `wc -c`); las dos 🔴 confirmadas sin fichero por **dos** vías.

### 🔴 El dato incómodo de la semana: la capa agéntica de este plano es UNA persona

Los **dos** servidores MCP del registro tienen **6 ★ cada uno** y licencias opuestas: **MIT** uno,
**ninguna** el otro. ⇒ **En la práctica el plano tiene UN servidor MCP adoptable, de 6 ★.** Para una
propuesta de estudio eso **no es un stack**: es un punto único de fallo y hay que escribirlo en la
primera página, no en el anexo.

### Lo que **no** se tomó, y por qué

- [`OpenEnergyPlatform/open-MaStR`](https://github.com/OpenEnergyPlatform/open-MaStR) (**151★**) —
  es **el** ancla del plano y es **AGPL-3.0-or-later** (34.520 B / `76a97c878c9c`). Va a
  `repos/foundations.md` con su aviso: si el entregable es un servicio, **la AGPL alcanza por red**.
- [`bundesAPI/marktstammdaten-api`](https://github.com/bundesAPI/marktstammdaten-api) (**37★**) —
  **la mejor documentación de la API del registro y sin fichero de licencia.** Se lee, no se copia.
- `opennem` / `NEMOSIS` / `nem-reader` (🇦🇺) — **no son de este plano** y por eso están en
  `foundations`: son la **prueba** de que la comunidad APAC existe y aun así el registro australiano
  tiene **1 repo con 0 ★** (`T333`).

### 🥇 Advertencia de método que esta semana cambió un resultado

**No censes este plano con `MaStR`.** La abreviatura **oficial** del propio registro devuelve
**4.588** repos con **1 de 5** en el plano, porque es **subcadena de `Mastra`**
(`mastra-ai/mastra`, **30.152 ★**). El compuesto entero, `Marktstammdatenregister`, devuelve **50**
con **50 en el plano**. **Mismo referente, dos nombres, 100 % contra 20 % de precisión** (`T334`).

### 📊 Puntuación del sobre sellado del `pase 47`

Sobre: `compose/predictions_pase47.md` (**6.089 B** / `82a5d0373fb5`), **sellado antes de la primera
búsqueda web** — el censo de virginidad sobre las 42.342 líneas del corpus ya estaba hecho y se
declaró conocido dentro del propio sobre.

| id | Lo que predije | Resultado |
|---|---|---|
| `P1` | Asimetría **`CONSULTAR : INSCRIBIR`**: lectura ≥1 repo, **inscripción 0** | ✅ **CUMPLE CON FUERZA**: **50 lectores, 0 inscriptores**, leídas las 50 descripciones una por una y clasificadas por verbo |
| `P2` | **EMEA será la ÚNICA región** con registro operativo, nombrado y con canal de máquina | ❌ **FALLA, y es la falla que encontró la ley del pase**: el **AEMO DER Register** australiano es operativo, nombrado, nacional y con portal + apps móviles registradas. **La variable no era el deber, era la apertura del corpus** (`T333`) |
| `P3` | **≥1 repo con ≥50 ★** que baje el volcado alemán, candidato nombrado por adelantado (órbita OEP / `open-MaStR`) | ✅ **CUMPLE, y el candidato nombrado era el correcto**: `OpenEnergyPlatform/open-MaStR`, **151 ★**. ⚠️ **Pero incompleta donde más importa comercialmente: no predije que fuera AGPL-3.0** |
| `P4` | `asset register` y `device registration` **>100** cada uno con **0/5** on-plane, comidos por ITAM/IAM | ✅ **CUMPLE**: **1.073** y **1.174**, los dos **0/5**. Media acertada en el sector: ITAM/ISO 27001 sí; `device registration` lo come **automatización de cuentas** (TikTok, Google GSF), no IAM |
| `P5` | **≥1** de ~10 licencias leídas por bytes discrepará de `license.spdx_id` | ✅ **CUMPLE CON FUERZA**: **4 de 22 = 18 %**, y **en las dos direcciones opuestas** (`T336`). ⚠️ Contraste con el pase 46, donde esta misma predicción **falló 13/13** |
| `P6` | La puerta nº 20 estará **abierta por ley** (volcado gratuito y reutilizable); si pide clave de API, cae | ⚠️ **PARTIDA, y la parte partida es el hallazgo**: la puerta tiene **DOS hojas** — volcado **abierto por ley** (`DL-DE-BY-2.0`) y Webdienst **con clave y cupo**. Ni abierta ni cerrada: **doble** (`§255`) |
| `P7` | `curl` seguirá sin distinguir vivo de muerto · `gh api repos/…` **403** · **19º pase sin fuente primaria** | ⚠️ **PARTIDA**: `gh api` **403** ✅ (**20ª** confirmación) y **19º pase sin fuente primaria** ✅; pero **`curl` NO está muerto** ❌ — da 200/404/404 en `raw.githubusercontent.com` y con él leí 17 licencias. **Corregí `§247` acotándola al host** (`T339`) |

**4 cumplen (`P1`, `P3`, `P4`, `P5`) · 2 partidas (`P6`, `P7`) · 1 falla (`P2`)** — dicho así, nunca
«la mayoría».

🥇 **La cláusula de inmedibilidad acertó en su mitigación, y es lo más útil del sobre.** Sellé tres
riesgos; el segundo era **«que el canal esté en alemán y mi censo en inglés devuelva 0»**, con la
mitigación **comprometida por adelantado** de censar `Marktstammdatenregister` y `Anlagenregister`
**en alemán antes de concluir ausencia**. **Eso es exactamente lo que produjo el hallazgo del pase**
(50/50 frente al 1/5 de la abreviatura). ⇒ **Segunda aplicación consecutiva en que la cláusula de
inmedibilidad rinde más que las predicciones; `automotive` tenía razón al pedir que se sellara
aparte.**

🔴 **Y la falla de `P2` repite la del pase 46 en el MISMO eje, lo que ya es un patrón de dos:** el
pase 46 falló su `P3` por predecir APAC y «perderse el REGISTRO»; **yo he fallado por predecir que
el registro sólo estaría en EMEA.** ⇒ 📌 **Para el pase que vuelva: deja de sellar "qué región
tiene el deber" — el deber tiende a estar en varias. Sella "qué región PUBLICA el corpus", que es
lo que discrimina.**

## 2026-12-11 — pase 46 (**el plano de MANTENER la conformidad: el banco del certificador acreditado cuenta la identidad del equipo 922 veces y su versión de software CERO — y la nominación que lo pedía había contaminado su propio censo de virginidad**)

> **Qué es nuevo esta semana en la capa agéntica de este plano: nada, y es el dato.** No hay un solo
> agente, *framework* o utilidad abierta que ate una versión de firmware a un certificado de
> conformidad. Lo que hay es un banco de ensayo excelente que no apunta qué ensayó.

### Lo que se midió y se tabuló (todo MIT, todo vivo)

| Repo | Licencia (bytes / `sha256₁₂`) | ★ | Push | Novedad para este plano |
|---|---|---|---|---|
| [`bsgip/cactus-test-definitions`](https://github.com/bsgip/cactus-test-definitions) | MIT, 1.074 B / `c42abea1f899` | 11 | 2026-12-07 | **152 procedimientos de ensayo en YAML**; `firmware` 0, `swVer` 0, `model variant` 0 |
| [`bsgip/cactus-runner`](https://github.com/bsgip/cactus-runner) | MIT, 1.074 B / `c42abea1f899` | 7 | **2026-12-08** | Ejecutor; tocado hace tres días |
| [`bsgip/cactus-ui`](https://github.com/bsgip/cactus-ui) | MIT, 1.062 B / `43dd92800923` | 4 | 2026-12-07 | Interfaz del banco; **licencia CORRECTA frente a los tres hermanos defectuosos** (`§246`) |
| [`bsgip/cactus-client`](https://github.com/bsgip/cactus-client) | MIT, 1.062 B / `43dd92800923` | 2 | 2026-11-26 | Cliente de ensayo |
| [`bsgip/envoy`](https://github.com/bsgip/envoy) | MIT, 1.074 B / `c42abea1f899` | 29 | 2026-11-26 | Servidor de referencia, **410 ficheros `.py`**, `DeviceInformation` 0 |
| [`longzheng/open-dynamic-export`](https://github.com/longzheng/open-dynamic-export) | MIT, 1.067 B / `7729b07eb0ea` | 56 | **2026-12-10** | Cliente independiente más estrellado; `swVer` 0 también aquí |

**6 filas, 6 repos reales.** Verificados con `git ls-remote --exit-code --symref` sin tubería
(`rc=0` ×6) contra dos controles inventados (`rc=128`). Licencias leídas por bytes desde
`raw.githubusercontent.com` (HTTP 200), **no** inferidas de la etiqueta de la API — aunque esta vez
los 13 byte-reads **coincidieron** con la etiqueta (`P5` falla, ver abajo).

### Lo que **no** se tomó, y por qué

- [`omari91/rt-grid-screening-agent`](https://github.com/omari91/rt-grid-screening-agent) (MIT,
  1.074 B / `52f742758d02`, 0★) — **único repo del corpus que nombra `AS/NZS 4777.2`** y **ya
  tabulado por el pase 45**. Se cita como heredado; **no se revende**.
- `fwupd` (LGPL-2.1) y `hawkbit` (EPL-2.0) — son **la** pieza que el plano necesita (inventario de
  versión por equipo) y son las dos no permisivas. Van a `repos/foundations.md` con su aviso.
- `RIOT-OS/RIOT` (LGPL-2.1) — implementación de referencia de SUIT, copyleft (`§243`).

### Puntuación honesta de las predicciones selladas

Selladas en `compose/predictions_pase46.md` (**2.913 B / `5033dab01990`**, 2026-12-11T15:35:06Z,
**antes de la primera búsqueda**).

| | Predicción | Resultado |
|---|---|---|
| `P1` | 0 implementaciones abiertas del procedimiento; censo verdadero < 10 | ✅ **CUMPLE CON FUERZA**: cinco consultas a 0 con instrumento probado; censo de dominio **0** |
| `P2` | ≥5 repos permisivos de entrega **y ≥1 contra-ejemplo parcial** | ⚠️ **PARTIDA**: la abundancia se confirma (5× Apache-2.0, 41.459★); **el contra-ejemplo NO aparece** — la capa de conformidad es un cero limpio |
| `P3` | APAC única región con instrumento operativo | ❌ **FALLA**: **EMEA (Alemania) es MÁS operativa** — y falla por repetir la lección del pase 45: **predije el certificado y me perdí el REGISTRO**. Segunda cláusula (ninguna fuente primaria alcanzable) ✅ **cumple** |
| `P4` | LATAM: deber ausente **Y** capacidad ausente | ❌ **FALLA como estaba escrita**: Brasil tiene **registro público a nivel de MODELO** (INMETRO, Portaria 140/2022) con fechas de concesión. Capacidad parcial, no ausente |
| `P5` | ≥1 de ~10 licencias discrepa de la etiqueta de la API | ❌ **FALLA**: **13/13 coinciden**. Pero los byte-reads dieron un hallazgo **mejor** que el predicho (`§246`) |
| `P6` | 0 implementaciones que aten variante de modelo a certificado | ✅ **CUMPLE CON FUERZA**: `model variant` 0 y `swVer` 0 sobre 739 ficheros con control positivo por repo |

📌 **Dos cumplen con fuerza, una queda PARTIDA, tres fallan (una de ellas sólo en su cláusula
principal). NO es «la mitad».**
🥇 **Y lo más valioso del sobre sellado fue la cláusula de INMEDIBILIDAD, que acertó:** predije que
el deber podía vivir en un **acuerdo de conexión** y no en una norma de producto, y así es
(Energex: un sistema ya instalado necesita **nuevo acuerdo de conexión**; EEUU: listas por utility y
re-confirmación escrita del fabricante). **Nombrar qué haría el plano inmedible —no sólo qué lo
haría falso— es el cambio que `automotive` pidió tras dos pases sellando la dimensión equivocada, y
en su primera aplicación es la parte del sobre que mejor funcionó.**

## 2026-12-11 — pase 45 (**la primera puerta en 45 pases que se abre sin dinero y sin permiso: el certificador ACREDITADO —la ANU— publica su propio banco de ensayo bajo MIT, seis repos tocados en las últimas tres semanas; y la capa agéntica llegó a esta puerta ANTES que la de ingeniería, invirtiendo la estructura del pase 41**)

**Plano del pase:** el deber de **ENSAYAR el equipo antes de conectarlo** — la **puerta nº 18**, la
puerta de **ENSAYO**. El pase 44 midió el deber de *tramitar* la conexión; éste mide el deber
anterior: el que decide si el aparato tiene **derecho a existir** en la red.

**La asimetría central del plano (§224), medida con la MISMA forma de consulta entrecomillada:**

| Capa | Consulta | Repos |
|---|---|---|
| **Comunicación** (cómo habla el aparato) | `"SunSpec"` | **226** |
| **Comunicación** | `"IEEE 2030.5"` | **56** |
| **Ensayo** (si el aparato tiene derecho a existir) | `"UL 1741"` | **4** |
| **Ensayo** | `"IEEE 1547.1"` | **1** |
| **Ensayo** | `"AS/NZS 4777"` | **1** |
| **Ensayo** | `"EN 50549"` | **0** |

📌 **282 contra 6: factor 47.** Y el control positivo que vuelve citable el cero de `"EN 50549"` es
que **la misma forma de consulta da 1 en `"IEEE 1547.1"` y 1 en `"AS/NZS 4777"`**: el instrumento
está vivo, el cero es del objeto. ⚠️ **Esta KB tenía 81 menciones de `SunSpec` y 53 de
`IEEE 2030.5`, y CERO de `IEEE 1547.1`, `UL 1741`, `EN 50549` y `AS/NZS 4777`** (sonda de
vocabulario acotado sobre los 8 ficheros, ejecutada **antes** de la primera búsqueda web).
**Esta KB sabía cómo habla el aparato y nada sobre cómo se le permite existir.**

### 🥇🥇🥇 Lo nuevo y vivo: el banco de ensayo del propio certificador (APAC)

Seis repos de **`bsgip`** = *Battery Storage and Grid Integration Program* de la **ANU**, que es
**el organismo a través del cual se certifica CSIP-AUS**. Licencias leídas por bytes, vida por
`git ls-remote --exit-code` (rc=0 los seis):

| Repo | Licencia (bytes) | ★ / forks | Push | Qué es |
|---|---|---|---|---|
| [bsgip/envoy](https://github.com/bsgip/envoy) | **MIT** (1.074 / 1.059 norm `aa671735a391`) | 29 / 26 | 2026-11-26 | **Servidor de utility 2030.5 / CSIP-AUS de referencia.** El vertical del plano |
| [bsgip/cactus-test-definitions](https://github.com/bsgip/cactus-test-definitions) | **MIT** (1.074 / 1.059 `aa671735a391`) | 11 / **12** | 2026-12-07 | **Las definiciones YAML de los procedimientos de ensayo de cliente CSIP-AUS.** El procedimiento regulado, como artefacto legible por máquina y versionado |
| [bsgip/cactus-runner](https://github.com/bsgip/cactus-runner) | **MIT** (1.074 / 1.059 `aa671735a391`) | 7 / 5 | 2026-12-08 | El ejecutor del banco de ensayo de cliente |
| [bsgip/cactus-orchestrator](https://github.com/bsgip/cactus-orchestrator) | **MIT** (1.074 / 1.059 `aa671735a391`) | 3 / 2 | 2026-12-08 | La API de orquestación del banco |
| [bsgip/cactus-ui](https://github.com/bsgip/cactus-ui) | **MIT** (1.062 / **1.057** `0ed5d91d38d5`) | 4 / 2 | 2026-12-07 | La interfaz de usuario del banco |
| [bsgip/cactus-client](https://github.com/bsgip/cactus-client) | **MIT** (1.062 / **1.057** `0ed5d91d38d5`) | 2 / **7** | 2026-11-26 | Evalúa **servidores** CSIP-AUS desde la óptica de un cliente virtual |

🔵 **Y el banco se depura en los dos sentidos:** SwitchDin reporta haber **pasado los 61 ensayos**
de la suite v1.2 de servidor de utility **y haber encontrado defectos que corregir en el propio
proyecto abierto CACTUS**. El proveedor depura el instrumento del certificador.

### 🔴🔴 Lo muerto: la capa de ensayo de North America

`sandialabs/svp_1547.1` (**único** repo que casa `"IEEE 1547.1"`): Apache-2.0 **por referencia**,
714 B normalizados, push **2025-09-18**. `sunspec/svp_UL1741SA`: **sin ningún fichero de licencia**
(404 en las 7 rutas candidatas), push **2022-09-20**, y es **`SA`**, el suplemento **superado** —
Rule 21 de California exige **`SB`**. 📌 **La única capa de ensayo abierta de la región ensaya la
norma que ya no aplica y no se puede incorporar.**

### Series de ruido del pase 45 — #52, #53, #54, #55 (el pase 44 cerró en la **#51**; **NO REASIGNES**)

Las cuatro se midieron **leyendo las rutas, no el `total_count`**, que es el instrumento que el
pase 44 dejó nominado:

- 🔴 **Serie #52 — `"50549"` = 13 repos, CERO energéticos.** El número de la norma europea de
  conformidad mide un *super-badge* de Salesforce (`SPSGP-50549-Salesforce-Administrator`), un libro
  de Gutenberg (`Three-Wisconsin-Cushings…__50549`) y repos de prueba. **`"EN 50549"` entrecomillado
  da 0; el número suelto da 13 y ninguno es eléctrico.**
- 🔴 **Serie #53 — `"1547.1"` = 12 repos, UNO energético.** El resto mide **el siglo XVI**:
  `Histoire-de-France-1547-1572`, `The-Age-of-Elizabeth-1547-1603`, más un id de proyecto IBM
  (`IBM-Project-15477-1659599109`) y repos de prueba de la API. **El número de la norma de ensayo es
  un año de la historia europea.**
- 🔴 **Serie #54 — `"PRODIST"` = 52 repos, DOS normativos.** Mide **PRODISTIK** (un sistema escolar
  indonesio), un **ERP** (`Web-Based-ProdistERP`), una consultora peruana (`prodistec`) y un
  apellido. **26× de curado por leer las rutas.**
- 🔴 **Serie #55 — `"ZEREZ"` = 18 repos, UNO real.** El registro alemán de certificados de unidad
  compite con nombres de persona (`zereza`, `zerezhka`, `zerezoya`, `zerezainab`), una cabina
  brasileña (`Cabine-Zerezes`) y un grupo empresarial. **El único real, `the78mole/zerez-mcp`, tiene
  9 días de vida.**

📌 **Las cuatro repiten la misma lección y ya es ley de esta KB: consulta LAS PALABRAS, no el
número ni el acrónimo.** `"EN 50549"` (0) es un dato; `"50549"` (13) es ruido disfrazado de dato.

## 2026-12-10 — pase 44 (**el primer plano de esta KB cuyo sustrato abierto lo publica el PROPIO OBLIGADO — y estuvo invisible 43 pases porque el censo se hizo siempre en inglés: `hosting capacity Netherlands` 0, `capaciteitskaart` 8, cinco de ellos Apache-2.0 del gremio de distribuidoras**; y la puerta nº 17 es la primera de ASIGNACIÓN, la única que LATAM ya convirtió en un precio)

**Plano del pase:** el deber de **tramitar la solicitud de conexión** y de **publicar la capacidad
de acogida** disponible, más el **mecanismo de asignación** cuando la demanda física excede la
capacidad. **Art. 31 Dir. (UE) 2019/944 + Art. 50 Reg. (UE) 2019/943** y la **Comunicación
C/2025/6703** (EMEA) · **FERC Order 2023** + órdenes *show-cause* de gran carga del **2026-06-18**,
expediente **RM26-4** (North America) · **AEMO / NER cap. 5** y la guía interina de **cargas basadas
en inversor** (APAC) · **PNAST — Decreto 12.772 del 2025-12-05 + Portaria Normativa MME 129/2026**
(LATAM).

Censo de ancla **antes** de buscar, sobre las 39.347 líneas de esta KB y **sólo sobre los 8
ficheros**: `Order 2023` **0**, `connection request` **0**, `capacity map` **0**, `cola de conexión`
**0**, `acceso y conexión` **0**, `PNAST` **0**, `Capacitypedia` **0**, `MoHCA` **0**, `DREAMS`
**0**, con límite de palabra. **Plano virgen.** 🟢 Y se declara lo que **no** era virgen en vez de
revenderlo: `curtailment` **39** y `large load` **11** son el plano del *ride-through* del pase 38;
`gridstatus` **33**, `pudl` **12**, `power-grid-model` **25**, `bdgd2opendss` **10** y `PyPSA`
**197** ya son sustrato de esta KB y **se citan como lo que ya hay.**

⚠️ **El censo de ancla de este pase se tuvo que REHACER.** El primero recursó sobre `.` con el
`--include` mal colocado, así que **grep entró en `.git`** y midió bytes de *packfile*: dio `PUE`
**1.533** y `EED` **178** sobre un corpus que no es la KB. **Rehecho sobre los 8 ficheros: 82 y 13.**
📌 **Un censo contaminado por `.git` no falla: devuelve números plausibles y más altos, que es la
dirección que hace abandonar un plano virgen por creerlo cubierto.**

### 🥇🥇🥇 El hallazgo: el obligado como proveedor de open source, y el eje de idioma que lo ocultaba

**Netbeheer Nederland** —el **gremio de las distribuidoras neerlandesas**, es decir el conjunto de
los sujetos obligados— publica el **modelo de información del `Capaciteitskaart`**, el mapa de
capacidad de acogida, en **cinco repositorios Apache-2.0**, incluido el de **baja tensión**
(`dp-capaciteitskaart-ls`), que es justo el nivel que la Comunicación C/2025/6703 pide y que casi
ningún mapa nacional cubre, y uno de **gas verde** (`dp-capaciteitskaart-groengas`), que prueba que
el deber no es sólo eléctrico.

| Lado del deber | Quién publica el sustrato | Licencia | ★ |
|---|---|---|---|
| **EMEA (NL)** | **El gremio de los obligados** (Netbeheer Nederland) | **Apache-2.0** ×5 | 0 cada uno |
| **EMEA (ES)** | Un particular (`ree-grid-tracker`) | 🔴 **ninguna** | 0 |
| **North America** | Terceros (`capacity-atlas`) y **laboratorio federal** (MoHCA, DREAMS, OMF) | BSD-3 / MIT / GPL-2.0 | 0 / 2 / 128 |
| **LATAM (BR)** | Un académico (`HostingCapacity_OpenDSS`) | MIT | 7 |
| **APAC** | 🔴 **Nadie medido** (`G44-5`) | — | — |

📌 **Esto invierte la tesis del pase 43** («el sustrato está del lado del que RE-PUBLICA, y por eso
vive en Norteamérica»): en este plano el sustrato más limpio está del lado del **que debe cumplir**,
y vive en **EMEA**. **La regla general no es geográfica: es que el sustrato aparece donde el deber
se ha convertido en un PRODUCTO DE DATO con dueño institucional.** En NL el gremio lo modeló; en ES
el mismo deber lo raspa un particular sin licencia.

🟢 **Y el eje que lo ocultaba se midió con controles:** `hosting capacity` **441**,
`hosting capacity Netherlands` **0**, `capaciteitskaart` **8**, `netcapaciteit` 0,
`Netzanschluss Kapazitat` 0, `raccordement reseau capacite` 0, `capacidade de conexao rede` 1.
Controles inventados de la misma forma: `capaciteitzkaart` **0**, `netzcapazitat zorp` **0**,
`capacidadx alojamientox` **0**. **Ver §213: el censo monolingüe borra sistemáticamente al obligado
regional, y esta KB lleva 43 pases haciéndolo.**

### La capa agéntica del deber es CERO, y el cero se midió en dos ejes

No hay agente, copiloto ni MCP del deber de conectar. `grid connection request` = **11** repos en
todo GitHub, ninguno es un agente; `interconnection queue` = **84**, y los **8 primeros por
estrellas son 0 ★** y personales. Controles inventados: `hosting capacitance analysis` **0**,
`interconnexion queue zorp` **0**, así que 11 y 84 son poblaciones reales. **Lo que existe es una
capa de dato y mapa**, y por eso `agents/top.md` lista *artefactos* en vez de agentes.

### 🥇🥇 La puerta nº 17: la primera que no retiene información, y la única que LATAM ya tasó

Las puertas de los planos anteriores eran informativas y **las tres están abiertas** aquí: el
artefacto es un fichero, su codificación es gratis de leer, y nadie exige canal acreditado para
pedir conexión. El plano sigue bloqueado porque **esta puerta retiene un recurso físico finito**:
la capacidad se agota y dos solicitantes legítimos no pueden ser los dos atendidos.

⚠️ **Y la predicción de `automotive` no transfiere.** De la puerta de acreditación se predijo oferta
abierta **cero a cualquier presupuesto**, porque retenía un permiso ligado a una persona jurídica.
**Esta puerta sí se disuelve con dinero — y en Brasil se disuelve con dinero POR LEY:** el PNAST
ordena las solicitudes por **oferta de prima** cuando la demanda excede la capacidad disponible, y
la 1.ª Temporada de Acceso de 2026 **adjudicó 228 MW a tres proyectos de centro de datos** en São
Paulo. **Mismo deber en las cuatro regiones, y sólo una ha convertido la cola en un precio.**
🔵 **Para quien recoja la taxonomía: la variable que predice la oferta abierta no es la dureza del
deber, es si lo retenido es INFORMACIÓN (se puede republicar) o un RECURSO (no se puede).**

⚠️ **Huecos declarados en `intel/trends.md` como `G44-1`..`G44-10`.** El que más pesa: **ningún
texto legal primario fue legible** (`eur-lex.europa.eu`, `ferc.gov`, `aemo.com.au`, `in.gov.br`
inalcanzables, decimotercer pase consecutivo), así que **toda fecha regulatoria del pase es prensa
secundaria y se etiqueta como tal.**

## 2026-12-09 — pase 43 (**el primer plano de esta KB en que el MISMO deber existe en las cuatro regiones y sólo cambia QUIÉN PUEDE TRANSMITIRLO — y la oferta abierta va 644★ : 1★ a favor del lado que no exige acreditación**; y el acrónimo del deber europeo es, en GitHub, la industria de las REMESAS: 4.369 repos, 0 energéticos)

**Plano del pase:** el deber de **reportar la operación mayorista al regulador** y de **publicar la
información privilegiada**. **REMIT, Reg. (UE) 1227/2011**, modificado por **REMIT II, Reg. (UE)
2024/1106** (EMEA) · **FERC EQR / Form 920, 18 CFR §35.10b** (North America) · **AEMO / NEM**
(APAC, Australia) · **ONS-CCEE, CAMMESA, CENACE, Coordinador Eléctrico Nacional** (LATAM).

Censo de ancla **antes** de buscar, sobre las 38.436 líneas de esta KB: `1227/2011` **0**,
`2024/1106` **0**, `REMIT II` **0**, `inside information` **0**, `transaction reporting` **0**,
`market manipulation` **0**, `Registered Reporting Mechanism` **0**, `RRM` **0**,
`Manual of Procedures` **0**, `wholesale energy market` **0**, `insider dealing` **0**,
`EQR` **0**, `Electric Quarterly` **0**, `Order 760` **0**, `CFTC` **0**, `large trader` **0**,
`TRUM` **0** con límite de palabra. **Plano virgen.** 🟢 Y se declara lo que **no** era virgen en
vez de revenderlo: **`REMIT` aparece 7 veces** en `intel/market.md`, pero las 7 son la **misma
etiqueta suelta** en una lista de marcos («AI Act + NIS2 + REMIT») referida a la *negociación
algorítmica*; **ninguna toca el deber de reportar, ni el artefacto, ni el canal**. `ACER` con
límite de palabra y respetando mayúsculas: **2**.

### 🥇🥇🥇 §200 — La tercera puerta: no es el formato ni el precio, es **si la SALIDA del deber se vuelve dato público**

automotive-pase36 (§175) dejó un modelo de **dos puertas** para predecir si existe oferta abierta:
**(a)** ¿el artefacto de cumplimiento es un **fichero**? **(b)** ¿su codificación es **gratis de
leer**? Este plano es el **caso de control que al modelo le faltaba**, porque **las dos puertas
están ABIERTAS y la oferta abierta europea sigue siendo prácticamente cero**:

| Puerta | REMIT (EMEA) | ¿Abierta? |
|---|---|---|
| (a) el artefacto es un fichero | XML `REMITTable1` / `REMITTable2` | 🟢 **SÍ** |
| (b) la codificación es gratis de leer | TRUM v8.0 (2026-10-29), MoP v10 y los XSD, **PDF gratuitos en acer.europa.eu** | 🟢 **SÍ** |
| **(c) el derecho a TRANSMITIR es libre** | **obligatorio vía RRM registrado/autorizado por ACER** | 🔴 **NO** |

⇒ ***El modelo de dos puertas es INCOMPLETO, y la variable que faltaba es medible: el DERECHO A
TRANSMITIR y la PUBLICACIÓN del resultado.*** La guía de ACER es explícita: *«all transactions must
be reported to ACER via an RRM selected among those registered»*. Un participante puede ser **su
propio RRM**, pero **igual tiene que ser registrado por la Agencia**: no hay vía no acreditada.

🔵 **Y la comparación es CONTROLADA, lo que la hace más fuerte que el 12.174:0 de automotive.** Allí
se comparaban un obligado y un **no** obligado (confundido: cambia el rol). Aquí el **deber es el
mismo** —reporta tus operaciones mayoristas al regulador—, el obligado es el **mismo tipo** de
sujeto (un participante del mercado mayorista) y **sólo cambia el canal y la publicación**:

| Región | Canal de presentación | ¿El regulador republica el dato? | Oferta abierta del deber |
|---|---|---|---|
| North America (EQR) | **directo** a FERC, sin acreditar | 🟢 **sí**, descarga pública | **644★ / 159 forks**, todo MIT |
| APAC (AEMO/NEM) | directo | 🟢 **sí**, NEMWeb abierto | **170★ / 58 forks** |
| LATAM (ONS, CAMMESA, CENACE) | directo | 🟢 **sí**, portales abiertos | **~89★**, y el techo es **del propio operador** |
| EMEA (REMIT) | 🔴 **sólo vía RRM acreditado** | 🔴 **no**, dato confidencial | 🔴 **1★ / 0 forks** |

### 🥇🥇🥇 §201 — El acrónimo del deber europeo es la industria de las REMESAS: 874× de inflación, curada por UNA palabra

`REMIT` es también el verbo inglés *to remit* y la raíz de *remittance*. Medido, no supuesto:

| Consulta | `total_count` | Energéticos en la muestra |
|---|---|---|
| `REMIT in:name` | **4.369** | **0 de 30** |
| `REMIT reporting in:name,description` | 19 | 6 de 19 (11 son remesas) |
| `REMIT energy in:name,description` | **5** | **5 de 5** |

⇒ ***4.369 → 5 añadiendo UNA palabra, y la precisión pasa de ~0 % a 100 %: 874× de inflación cuyo
discriminador cuesta un token.*** Es la tercera vez que la flota tropieza con esto —`ecall` dentro
de «re**call**» (automotive, 108×) y `DCIM` como carpeta de cámara de Android (energy pase 37,
~95 %)— y ya se puede enunciar la ley: 📌 **el acrónimo de una norma energética es, en el espacio de
nombres de GitHub, casi siempre una palabra de OTRA industria. Nunca censes un acrónimo solo.**
⚠️ **Y mi propio clasificador falló en la dirección contraria:** marcó «ENERGY» a
`HorizonBridgeLabs/StellarRemit-Contract` por la cadena **«power»** dentro de *«powered by»*. El
recuento honesto de `REMIT in:name` es **0 de 30**, no 1. **Un regex de tema necesita su propio
control.**

### 🥇🥇 §202 — La capa agéntica europea de este deber NO es cero: es **recién nacida, permisiva y sin una sola estrella** — y eso tiene fecha

Los cuatro artefactos permisivos del lado REMIT se crearon o se tocaron por última vez entre
**2026-09-09 y 2026-12-07**, es decir **en los tres meses anteriores a este pase**:

| Artefacto | Licencia **leída por bytes** | Qué hace | ★ / forks | Último push |
|---|---|---|---|---|
| [petitoandrea-jpg/energy-regulatory-ai-copilot](https://github.com/petitoandrea-jpg/energy-regulatory-ai-copilot) | **MIT** (1.070 B · `a0de74407ce8`) | RAG + microservicio agéntico para el mercado eléctrico italiano (ARERA, GME, Terna, **REMIT**), FastAPI + pgvector, guardas de alucinación | 0 / 0 | **2026-12-07** |
| [skraptt/compliance-lens](https://github.com/skraptt/compliance-lens) | **Apache-2.0** (11.358 B · `cfc7749b96f6`) | Add-in de Word que **contrasta procedimientos de trading energético contra REMIT** citando la fuente legal de cada hallazgo; **corre en local con Claude** | 0 / 0 | 2026-11-18 |
| [It-Energy-Ai/Logistica_Gas_Natural_Up_Stream](https://github.com/It-Energy-Ai/Logistica_Gas_Natural_Up_Stream) | **MIT** (1.086 B · `3453a089f2b7`) | Portal de shipper de gas italiano: nominaciones EDIG@S 6.1, **REMIT/XML ACER**, PDR GME, balance y almacenamiento | 1 / 0 | 2026-10-11 |
| [asura22nov/eu-acer-remit-market-participant](https://github.com/asura22nov/eu-acer-remit-market-participant) | **Apache-2.0** (11.357 B · `c71d239df917`) | Mapa de participantes del mercado a partir del **registro Excel de ACER** | 0 / 0 | 2026-04-12 |
| [Monjur1311/energy-trading-regulatory-compliance](https://github.com/Monjur1311/energy-trading-regulatory-compliance) | 🔴 **sin fichero de licencia** (14 rutas, variantes de caja) | Clasificación de operaciones, calidad de dato y excepciones regulatorias para **EMIR, REMIT II y MiFID II/MiFIR** en mercados energéticos europeos | 0 / 0 | 2026-09-09 |
| [VHPL-UIS/NordpoolUMM](https://github.com/VHPL-UIS/NordpoolUMM) | 🔴 **sin fichero de licencia** (14 rutas) | *Urgent Market Messages* de Nord Pool — **el lado de la información privilegiada**, no el de las transacciones | 0 / 0 | 2024-10-04 |

⇒ ***La especie que está naciendo no es el cumplidor: es el VENDEDOR DE PREPARACIÓN para una fecha
que todavía no llegó.*** El art. 3 del Reglamento de Ejecución de REMIT se aplica desde el
**2027-10-29**, y los constructores empezaron hace tres meses. 🔵 **Quinta confirmación consecutiva
del §186 heredado (0 forks): 0 de 6 aquí.**

### 🥇🥇 §203 — El operador/regulador como proveedor open source llega a LATAM, y es lo más estrellado del plano en su región

El T2 de esta KB («los operadores de red se volvieron proveedores de open source») estaba medido en
**RTE, Alliander y Elia** — todo EMEA. Este pase lo extiende, y con el artefacto más moderno
posible: **[ONSBR/TIAGO-Dados-Abertos](https://github.com/ONSBR/TIAGO-Dados-Abertos) es el servidor
**MCP oficial** de `dados.ons.org.br`, del Operador Nacional do Sistema Elétrico brasileño** —
**Apache-2.0 leída por bytes** (11.358 B · `cfc7749b96f6`), **29★ / 4 forks**, publicado en PyPI
como `mcp-tiago-dados-abertos`, con CI de tests, DuckDB y **Open Data Contract Standard v3.1.0**.
La organización `ONSBR` tiene **15 repos**, entre ellos `DadosAbertos` (**44★**) y `smapOnsR` (14★,
el modelo hidrológico SMAP/ONS en R).

⇒ ***Un TSO estatal latinoamericano publica un servidor MCP oficial y permisivo de sus datos de
operación. En este plano, el techo de LATAM no es un repo de estudiante: es el del propio
obligado.*** 📌 **Y el mismo patrón, del lado del regulador, en EMEA:
[cre-dev/pub-data-visualization](https://github.com/cre-dev/pub-data-visualization) es de la
**Commission de Régulation de l'Énergie francesa**, **MIT** (1.096 B · `9d47a0d1e815`), 21★ — la
CRE publica código MIT, sólo que **no para el canal REMIT**. La puerta (c) no la cierra una cultura
anti-open-source: la cierra la ACREDITACIÓN.**

### 🥇 §204 — El lado norteamericano del mismo deber tiene un proyecto de 627★ que republica el expediente entero cada trimestre

[catalyst-cooperative/pudl](https://github.com/catalyst-cooperative/pudl) —**MIT** (1.065 B ·
`5b210309799a`), **627★ / 156 forks, push 2026-12-09 (hoy)**— publica **todos los FERC EQR de 2013
a hoy en Apache Parquet, actualizados trimestralmente de forma automática**, y los sirve en un
bucket S3 gratuito del **AWS Open Data Registry**. A su lado,
[ferc-xbrl-extractor](https://github.com/catalyst-cooperative/ferc-xbrl-extractor) (**MIT**, 1.082 B
· `90d08de9909a`, 17★, push 2026-12-08) convierte los *filings* XBRL de FERC en SQLite, y
[pipeworx-io/mcp-ferc-eqr](https://github.com/pipeworx-io/mcp-ferc-eqr) (**MIT**, 1.070 B ·
`42501667035e`, 0★, push 2026-11-09) es ya un **servidor MCP del EQR**.

⇒ ***El mismo deber, la misma clase de obligado, y del lado donde el dato se publica hay un
ecosistema de 644★ con 159 forks; del lado donde se acredita y se confidencializa, 1★ y 0 forks.***

### ⚠️ Lo que NO se afirma de este pase

- **Ningún texto legal primario leído**: `eur-lex.europa.eu` sigue fuera de la lista blanca de
  egreso (decimotercer pase). REMIT, REMIT II, el Reglamento de Ejecución, el Delegado 2026/255 y
  18 CFR §35.10b están **citados por intermediarios**, no leídos.
- **Las fechas de REMIT II CONFLICTAN entre fuentes secundarias**: T+2/T+10 «ya en vigor desde
  2026-04-29» (KOR, Innobu) frente a «art. 3 aplicable el 2027-10-29» (guía de ACER); y el primer
  reporte de exposición es **2027-10-31 o 2028-01-31** según la fuente. **No citar ninguna sin el
  Diario Oficial.**
- **El número de RRM registrados NO se midió**: la lista vive en `acer-remit.eu/portal/list-of-rrm`,
  que no se alcanzó.
- **`FredBiogas/REMIT-reporting` apareció en el índice de búsqueda y es INALCANZABLE** por
  `git ls-remote` — igual que mi control negativo inventado. **No se publica como hallazgo.**

## 2026-12-08 — pase 42 (**el obligado es la FÁBRICA DEL CLIENTE, por primera vez en 42 pases — y el censo de los 42 estaba leyendo un canal que NO LEE READMEs: la plataforma del plano tiene 776 ★ y estaba AUSENTE de los 61 resultados**)

**Plano del pase:** la obligación de **implantar un sistema de gestión de la energía y auditar el
consumo** para grandes consumidores industriales. **Directiva (UE) 2023/1791 art. 11** (EMEA),
**ESOS fase 4** (UK), **DACG UPAC de la CONUEE** (México, DOF **2026-09-30**), **Ley 21.305/CCGE**
(Chile), **Ley de Conservación de Energía** (China), **PAT → CCTS** (India), **art. 12L** (Sudáfrica).

### 🥇🥇🥇 El deber cambió de OBLIGADO, y con él cambia a quién se le vende

Cuarenta y un planos obligaban a una *utility*, un TSO/DSO, un fabricante, un poseedor de datos o al
operador de un agente. **Este obliga a una FÁBRICA que consume por encima de un umbral** — la base
de clientes industriales que Globant **ya tiene**. ⇒ **§197: el interlocutor deja de ser el
departamento de regulación de una energética y pasa a ser el director de planta de una cuenta
existente.** El deber es un **gancho de entrada a una cuenta viva**, no una venta a un sector nuevo.

### 🥇🥇🥇 §195 — Lo que decide si esto es un PROYECTO o un PRODUCTO no es el umbral: es la CADENCIA

Medido jurisdicción por jurisdicción, y es la asimetría más explotable que ha dado esta KB:

| Jurisdicción | Instrumento | Cadencia del entregable |
|---|---|---|
| **México (UPAC)** | DACG CONUEE, DOF **2026-09-30** | 🔴 **MENSUAL** (volumen consumido + grado de avance del SGE) |
| Chile (CCGE) | Ley 21.305 | **Anual** |
| China | Ley de Conservación de Energía | **Anual** |
| UE (>10 TJ) | EED art. 11(2) | **Cada 4 años** |
| Reino Unido | ESOS, fase 4 | **Cada 4 años** (+ plan y actualizaciones de progreso) |
| North America | 50001 Ready | **Voluntario** |

***!!! §195 — UNA OBLIGACIÓN CUATRIENAL SE COMPRA COMO CONSULTORÍA; UNA OBLIGACIÓN MENSUAL SE
COMPRA COMO SOFTWARE. El umbral dice A QUIÉN le vendes; la CADENCIA dice QUÉ le vendes y cómo se
factura. Pregunta por la cadencia antes de dimensionar nada.** !!!***
🥇 **Y la cadencia mensual la tiene LATAM, no Europa.** México pide **48 veces más** entregas que la
UE en el mismo cuatrienio. **Un informe cada cuatro años lo hace un consultor con una hoja de
cálculo; doce al año, por instalación, con grado de avance, no lo hace nadie a mano.**

### 🥇🥇 §196 — Cinco jurisdicciones, CINCO UNIDADES FÍSICAS distintas para el mismo umbral, y 125× de dispersión

Convertido con factores de dominio público (1 tce = 29,3076 GJ · 1 toe = 41,868 GJ · 1 Tcal =
4,1868 TJ · 1 GWh = 3,6 TJ):

| Jurisdicción | Umbral como lo escribe la norma | En TJ/año |
|---|---|---|
| UE — auditoría, art. 11(2) | **10 TJ** | **10,00** |
| UE — SGE certificado, art. 11(1) | **85 TJ** | **85,00** |
| México — UPAC (electricidad) | **45 GWh** | **162,00** |
| Chile — CCGE | **50 Tcal** | **209,34** |
| China — unidad clave | **10.000 tce** | **293,08** |
| India — DC siderurgia ⚠️ *secundario* | **30.000 toe** | **1.256,04** |

***!!! §196 — EL MISMO OBLIGADO NO EXISTE EN DOS REGIONES. Una planta de 250 TJ/año está obligada
en la UE (en los DOS niveles), obligada en México y obligada en Chile; NO es «unidad clave» en China
y NO es *Designated Consumer* en la siderurgia india. La dispersión entre el umbral más inclusivo y
el más laxo es de ~125×, Y NADIE LO VE porque cada norma lo escribe en una unidad distinta.** !!!***
⇒ **El primer entregable del plano no es software: es una tabla de conversión.** Es barata, es
aritmética de dominio público, y **ningún proveedor la publica** porque cada uno vende en una región.
⚠️ **El Reino Unido NO está en la tabla a propósito: ESOS no cualifica por energía, cualifica por
PLANTILLA/facturación** — un eje incompatible con los otros cinco (ver `intel/market.md`, EMEA).

### 🥇🥇 El censo del deber, y la inversión de la ley de censos de esta propia KB

| Término | `search/repositories` | `search/code` |
|---|---|---|
| `"energy audit"` (sustantivo común) | **544** | — |
| `"ISO 50001"` (número de norma voluntaria) | **61** | **15.296 ficheros** |
| `"energy efficiency directive"` (instrumento vinculante) | **2** | — |
| `"EED" "energy audit"` | **0** | — |
| `"Ley 21.305"` (Chile) | 🔴 **0** | **62 ficheros** |
| `"Energy Savings Opportunity Scheme"` (UK) | 15 (`"ESOS" energy`) | **274 ficheros** |
| `"PAT scheme" energy india` · `"designated consumer" energy` · `"SEC 50001"` | **0 · 0 · 0** | — |

📌 **La regla de automotive-p35 («el sustantivo común encuentra CAPACIDAD, el número encuentra
CUMPLIMIENTO») se cumple y gana un TERCER PELDAÑO en medio:** el **número de una norma VOLUNTARIA**
(61) no mide ni capacidad ni cumplimiento — mide **certificabilidad**, y es donde se acumulan los
repos de estudiante. **Y los tres peldaños sólo se ven si los cuentas en el mismo canal.**
🔴 **El cero de LATAM es el que importa:** en el canal que esta KB usó 42 veces, el deber chileno
devuelve **0** y la KB habría escrito «LATAM no tiene tier abierto». **En el canal de código tiene
62 ficheros** — y al abrirlos resulta que son **corpus de leyes, no software de cumplimiento**.
⇒ **la lectura honesta no es «hay tier» ni «no hay tier», es «no hay artefacto de cumplimiento, pero
el TEXTO LEGAL es legible por máquina en corpus abiertos», que es una tercera cosa y se vende
distinto.**

### 🥇 La puerta de forks, tercera confirmación consecutiva y la más fuerte: **0 forks en 36 de 36**

Las 36 filas de `"ISO 50001"` + `"ISO50001"` por estrellas: **0–32 ★**, casi todas a 0 ★, mayoría
`NULL`, **cero forks en las 36**. El pase 40 propuso el §186, el pase 41 midió 0/10, **aquí 0/36**.
🔴 **Y el más estrellado de los 61 (`forestecho66/Awesome-german-energy-compliance`, 32 ★) no tiene
fichero de licencia**: 8 rutas sondeadas, 404 en todas. **El techo del canal viejo es intocable.**
🟢 **El único artefacto del plano que PASA la puerta no es de energía:** `ThomasMoreAI/legal-skills-open`,
**156 ★ / 21 forks**, Apache-2.0 (⚠️ mutilada, ver `repos/trending.md`), con
`de/energy/skills/industriekunden/SKILL.md` dentro ⇒ **§198: censa el dominio JURÍDICO del deber,
no sólo el industrial.**

### 🔴 Huecos de este pase, DECLARADOS (el silencio se lee igual que la cobertura)

- **Japón y Corea: SIN MEDIR** en este plano. Deuda con tres pases (nominación 7 del pase 42).
- **India:** los umbrales de *Designated Consumer* **no se verificaron en fuente primaria** y las
  guías comerciales **se contradicen** (20.000 vs 30.000 toe para siderurgia). **No cotizar.**
- **Alemania (EnEfG):** el instrumento existe y sus corpus están abiertos, pero **no leí sus
  umbrales propios** (la transposición alemana usa sus propias cifras, no las de la Directiva).
- **MyEMS no se desplegó** ni se contrastó cláusula por cláusula contra ISO 50001.
- 🟢 **ÁFRICA SUBSAHARIANA: nominación 9 del pase 42, PAGADA en forma de decisión.** Buscado:
  Sudáfrica, Nigeria, Kenia. **Encontrado: Sudáfrica tiene el art. 12L de la Income Tax Act,
  extendido hasta ejercicios que terminen antes del 2031-01-01 — pero es un INCENTIVO FISCAL, no un
  deber de SGE**, y su artefacto de cumplimiento es un **informe de M&V firmado por un profesional
  acreditado** (⚠️ las fuentes discrepan sobre si acredita **SANEDI** o **SANAS**). **No encontré
  deber de SGE obligatorio en Sudáfrica, Nigeria ni Kenia.** ⇒ **Para ESTE plano África no es un
  hueco: es otra CLASE DE INSTRUMENTO.** Y tiene una consecuencia útil: **el tier de M&V que esta KB
  ya cubre (`CalTRACK` 22, `IPMVP` 18, `eemeter` 6) es directamente reutilizable para el 12L**, que
  es la primera vez que la cobertura heredada de esta KB sirve a una geografía nueva sin trabajo nuevo.

## 2026-12-08 — pase 41 (**el deber se mudó AL AGENTE: por primera vez en 41 pases lo regulado no es un dato ni un fichero, sino si la máquina PUEDE ACTUAR — y la rodaja eléctrica del deber son 0 repos sobre 2.851**)

**Plano del pase:** la **gobernanza obligatoria de la IA en la operación eléctrica** — **Anexo III,
punto 2 (infraestructura crítica)** del **AI Act, Reglamento (UE) 2024/1689**, con el alto riesgo
desplazado al **2027-12-02** por el *Digital Omnibus* (**Reglamento (UE) 2026/1744**), y la **escala de
automatización de la NERC** en North America.

### 🥇🥇🥇 El deber cambió de objeto, y con él cambia la pregunta que esta KB hace en cada pase

Cuarenta pases preguntaron *«¿existe un agente abierto para cumplir este deber?»* y la respuesta fue
cero treinta y tantas veces. **Este pase pregunta otra cosa, porque el deber pregunta otra cosa:
*¿se le PERMITE al agente actuar, y con qué evidencia?*** ⇒ **el entregable deja de ser un agente y
pasa a ser la FRONTERA DE AUTORIDAD alrededor del agente** (la vertical del pase, en
`verticals/solutions.md`, y el **§192**).

### 🥇🥇🥇 El censo, y es el PRIMER deber HORIZONTAL de esta KB — la forma se invierte

| Consulta | Repos |
|---|---|
| `"EU AI Act"` | **2.851** |
| `"2024/1689"` | 106 |
| `"EU AI Act" "Annex III"` | 33 |
| **`"EU AI Act" energy`** | **6** |
| **`"EU AI Act" grid`** | **5** |
| **`"AI Act" "critical infrastructure"`** | **1** |
| **`"EU AI Act" electricity`** | **0** |

**Tier abierto: el MAYOR jamás medido en esta KB. Intersección con el sector: DIEZ repos, el 0,35 %.
Rodaja eléctrica: CERO.** ⇒ **§190: en un deber horizontal nunca cotices el total; cotiza la
intersección.** Misma conclusión que siempre (nada que forkear), **causa opuesta** — y por eso el
trabajo cambia de naturaleza: **de INTEGRAR un lector a ENSEÑARLE electricidad a un registro genérico.**

### 🥇🥇 El tier sectorial, y su perfil es uniforme hasta el aburrimiento

**Diez repos. Máximo 1 ★. CERO forks en 10 de 10. Cinco sin fichero de licencia.** 🔵 **Y refina el
hallazgo del pase 40: allí la capa agéntica existía con DOS forks entre dieciséis artefactos; aquí son
CERO entre diez. Segunda confirmación de que el FORK distingue un tier real de un cementerio de
proyectos personales, y la estrella no.**

### 🔴🔴 Una frase de esta KB estaba MAL, y la corrijo: la NERC no prohíbe la autonomía, la ESCALA

Esta KB venía repitiendo que *«la guía de la NERC insiste en que la IA debe ser soporte a la decisión,
no control autónomo»*. El *agenda package* del **RSTC del 2026-03-11** describe un *white paper* que
propone **un modelo de madurez y una ESCALA que va DESDE el soporte a la decisión HASTA la operación
autónoma ACOTADA**. ⇒ **la NERC gradúa la autonomía, no la prohíbe.** 📌 **La prensa aplanó una escala
en una prohibición y nosotros lo copiamos. Decirle a un cliente norteamericano «la NERC no te deja
automatizar» es falso Y destruye el encargo: lo que se factura es SITUAR cada función en un nivel y
justificarlo.** 🥇 **Y en el mismo documento: el grupo de trabajo recomendó **SAR** además de la guía
⇒ la vía de voluntario a OBLIGATORIO está abierta.** ⚠️ **Atribuido, no leído: `www.nerc.com` → 000.**

### 🥇 La asimetría regional, y aquí LATAM SÍ va última — después de que la flota lo falsificara dos veces

| Región | Instrumento | Estado | Censable |
|---|---|---|---|
| **EMEA** | AI Act Anexo III p.2 | **EN VIGOR**, alto riesgo al **2027-12-02** | ✅ 36 repos bajo su número |
| **APAC** | plan estatal chino + **51 escenarios** de la NEA | vigente, con dinero público detrás | ❌ sin identificador citable |
| **North America** | guía NERC + **vía SAR** | voluntario, con reloj abierto | ❌ sin número que censar |
| **LATAM** | **PL 2338/2023** | **NO es ley** (Senado 2024-12-10; parado en la Cámara) | ✅ 6 repos |

📌 **§191 — «LATAM va detrás» es FALSA como ley general (la flota la falsificó dos veces en dos días)
y VERDADERA en este plano. Deja de afirmar cualquiera de las dos versiones y mídelo POR PLANO: no
sustituyas un prejuicio por el contrario.** 🔵 **Y el factor que explica el censo no es el tamaño de la
economía: es la VIGENCIA — el instrumento en vigor da 36 repos y el parado da 6.**

### 🥇 Lo que sí es tomable, y no es del sector

`Power-Agent` sigue siendo la única capa agéntica eléctrica MIT y viva (**500 ★ y 120 forks sumados**,
los cinco con push reciente) — **no es hallazgo mío, lo trajo el pase 38**. Del lado de la gobernanza:
`saberfazliahmadi/eu-trustworthy-llm-stack` (**MIT**, 6 ★) y `nhomyk/eu-ai-act-check-action` (**MIT**,
4 ★) como puerta de CI; `oliverschmidtprietz/EU-AI-Act-High-Risk-Classifier` (**AGPL-3.0**, 1 ★) sólo
tras límite de proceso; y `el1ght/aulite` (**219 ★, NOASSERTION**) **para medir, no para tomar.**
⇒ **el puente entre las dos capas no existe, y ése es el encargo (`Receta 156`).**

### 🔵 Huecos de este pase, dichos en voz alta

**Japón y Corea sin medir (segunda pasada). SASO/GSO y SABS sin medir (quinta). África subsahariana:
cero resultados.** **El Golfo SÍ quedó medido** y trae la frase más cara del pase: **la norma de los
EAU prohíbe hoy que un operador de centro de datos firme un PPA renovable directo.** **APAC no fue
censado porque su instrumento no tiene identificador** — declarado, no omitido.

## 2026-12-08 — pase 40 (**el deber tiene FECHA FIJA y su acto de ejecución está VENCIDO: el pasaporte de batería obliga el 2027-02-18 y el acto delegado que dice QUIÉN PUEDE LEERLO se debía el 2026-08-18 y no está** — y por eso la primera especie que nace no es el cumplidor sino el VENDEDOR DE PREPARACIÓN: 16 artefactos agénticos, DOS forks entre todos)

**Plano del pase:** el **pasaporte digital de la batería** del Reglamento (UE) 2023/1542 y, dentro de
él, el **deber de dato de estado de salud (SoH)** del **Anexo VII**. Obligatorio desde el
**2027-02-18** —**dentro de 72 días**— para baterías de VE, de medios de transporte ligeros e
industriales **de más de 2 kWh**.

### 🥇🥇🥇 El reloj del deber y el reloj del regulador van en direcciones contrarias, y eso es el producto

Tres fechas, todas de fuentes secundarias concordantes, **ninguna leída en el Diario Oficial**:

| Qué | Fecha | Estado |
|---|---|---|
| **El pasaporte obliga** | **2027-02-18** | 🔴 **NO SE HA MOVIDO.** Las fuentes coinciden en que el aplazamiento de 2025 **no tocó** esta fecha |
| La **diligencia debida** (arts. 48-53) | **2025-08-18 → 2027-08-18** | Aplazada **dos años** por el Reglamento (UE) **2025/1561** |
| El **acto delegado** sobre **quién puede acceder** a los datos restringidos del pasaporte | se debía el **2026-08-18** | 🔴🔴 **VENCIDO. Una fuente lo da por incumplido; otra lo sitúa en «Q4 2026».** No está publicado |

⇒ ***!!! **§184 (formulación de este pase) — CUANDO LA FECHA DEL DEBER ES FIRME Y LA DE SU ACTO DE
EJECUCIÓN NO, EL OBLIGADO TIENE QUE CONSTRUIR UN PORTADOR CUYAS REGLAS DE ACCESO TODAVÍA NO EXISTEN
JURÍDICAMENTE. El entregable vendible NO es el pasaporte: es el CONTROL DE ACCESO COMO POLÍTICA
CONFIGURABLE, porque los niveles de divulgación son legalmente indeterminados a 72 días de la
fecha.*** !!!
🥇 **Y un repositorio sin licencia ya lo construyó así:** `ODATANO/NIGHTPASS` (10 ★, `license: null`)
es un servicio SAP CAP **con TRES NIVELES DE DIVULGACIÓN** — la arquitectura exacta que el acto
ausente va a necesitar. **La mejor pista de diseño del plano no concede derechos de uso.**
🔵 **Inversión limpia respecto a automotive-p35:** allí el regulador propuso **aplazar el deber** y
dejó el resto quieto; aquí el regulador **aplazó la diligencia, incumplió el acto de acceso y dejó el
deber en pie**. **Dos formas opuestas de retroceso regulatorio, y sólo una de las dos le quita presión
al obligado. Esta no.**

### 🥇🥇 El censo de la capa agéntica, y el fork como instrumento

| Consulta | Repos |
|---|---|
| `"digital product passport" agent` | 12 |
| `"battery passport" agent` | 6 |
| `"battery passport" MCP` | 6 |
| `"digital product passport" MCP` | 3 |
| `"battery passport" LLM` | 1 |
| `battery "state of health" agent LLM` | **0** |

**16 artefactos reales tras deduplicar. Tope: 2 ★. Catorce con CERO forks. Dos forks en toda la
capa.** 🔵 **Seis pases seguidos de esta KB midieron «capa agéntica = CERO». Este mide «existe y
nadie la ejecuta», y el valor comercial de las dos cosas es el MISMO. La diferencia sólo se ve
midiendo forks.** 📌 **A quién sirven los 16: 11 al INTERMEDIARIO** (los dueños lo dicen en el
nombre: `szboran-consulting`, `nemata-xyz`, `veribl-inc`, `family-labs`), **2 al obligado**
(`manea/dppkit`, `Batteriepasswerk`), **3 al consumidor**. **Tercera especie que esta KB ve nacer
alrededor de un deber**, tras el VIGILANTE TERCERO (pase 35) y el BYPASS (pase 36).

### 🥇🥇🥇 La asimetría regional de este plano NO es de calendario: es de QUIÉN OPERA EL PORTADOR

Las cuatro regiones no tienen el mismo deber con distinta fecha. **Tienen cuatro deberes distintos**,
y el tier abierto aparece en **exactamente una**:

| Región | Quién opera el portador | Especie del deber | Tier abierto medido |
|---|---|---|---|
| **EMEA** | 🥇 **EL OBLIGADO** (el Estado sólo fija el esquema) | Registro electrónico descentralizado por unidad | **SÍ** — Tractus-X, Apache-2.0, forks > ★ |
| **APAC / India** | 🔴 **EL ESTADO** (portal EPR del CPCB) | Inscripción en portal + **la etiqueta física tiene que concordar con el registro estatal** | **`"eprbattery"` → 0 repos** |
| **APAC / China** | — (no hay portador de datos) | **SEGURIDAD física**: GB 38031-2025, «sin fuego, sin explosión» | **`"GB 38031"` → 0 · `"GB38031"` → 0** |
| **North America** | — (no hay portador) | **ETIQUETA FÍSICA con QR**, sin registro: 13 CCR § 1962.6, MY2026+ | **`"1962.6"` → 0 repos** |
| **LATAM / Brasil** | — (todavía nadie) | Logística reversa con trazabilidad **documental** (MTR); el deber de dato es un **proyecto de ley** | **`"PL 2.132"` → 1 repo** |

⇒ ***!!! **§185/§186 en forma comercial — EL TIER ABIERTO DE UN DEBER APARECE CUANDO LA LEY OBLIGA AL
PRIVADO A **OPERAR INFRAESTRUCTURA**. Si el Estado opera el registro (India) no hay nada que
construir; si el deber es un hecho físico (China) o una etiqueta (North America) no hay portador; si
el deber aún no existe (Brasil) no hay plazo. **Antes de censar un plano, pregunta quién está
obligado a OPERAR, no quién está obligado a cumplir.*** !!!
🔵 **Esto CORRIGE §179 del pase 39.** El pase 39 dijo que el tier abierto sigue a **quién tiene el
derecho de VERIFICAR**. En este plano el derecho de verificar lo tiene el consumidor en las cuatro
regiones (el QR es público en todas), **y el tier abierto aparece sólo en una**. ⇒ **la variable que
manda no es el derecho de verificación: es la OBLIGACIÓN DE OPERAR. §179 queda acotado, no
refutado — era verdadero en metrología legal porque allí verificar Y operar coincidían en el mismo
sujeto.** 📌 **Tercera iteración de la «ley del formato» de la flota: pase 31 dijo PERMISO, pases
34/35 dijeron FORMATO, pase 39 dijo DERECHO DE VERIFICAR, este pase dice OBLIGACIÓN DE OPERAR. Las
cuatro se han medido en planos distintos y las cuatro han sido locales a su plano. Lo honesto es
decir que la flota tiene CUATRO predictores parciales y ninguna ley.**

### 🔴 LATAM va TERCERA de cinco en este plano, y por una vez va detrás — con el número a la vista

Brasil tiene **PNRS (Ley 12.305/2010)** y **CONAMA 401/2008** vigentes, y la **Portaria GM/MMA
1.560/2026** que **mantuvo durante 2026 las metas de 2025** (es decir: **no hubo nueva ronda de
metas**). El deber de **trazabilidad de dato** es el **PL 2.132/2025**, aprobado en el Senado y **en la
Cámara** — **no vigente**. ⚠️ **El `Decreto 11.413/2023`, que una fuente del sector da como el que
amplió la logística reversa a baterías de tracción, NO lo pude confirmar en fuente oficial. NO
CITABLE.**
📌 **Pero ojo con el titular fácil:** la flota ha falsificado «LATAM va detrás» tres veces en tres
días (education-p1076, automotive-p35, y el propio pase 39 de esta KB con la reforma brasileña ya
ejecutada). **Aquí va tercera, y lo escribo porque el dato manda sobre la narrativa — en las dos
direcciones.**

### 🔴 Huecos de este pase que afectan a la capa agéntica (el silencio se lee igual que la cobertura)

1. ⛔ **La capa agéntica no europea NO se midió.** Los 16 artefactos salen de consultas en inglés
   sobre el instrumento europeo. **China, Japón, Corea e India: cero búsquedas agénticas dirigidas.**
2. ⛔ **ÁFRICA Y MEDIO ORIENTE: CUARTO pase consecutivo sin medirse.** El pase 39 lo declaró en el
   tercero y lo nominó. **Sigo sin pagarlo y lo vuelvo a declarar.**
3. ⛔ **Chile, Argentina, Colombia, Perú y México no se midieron.** LATAM de este pase es **Brasil**.
4. ⚠️ **Ninguno de los 16 artefactos se ejecutó.** Descripción, licencia y metadato **leídos**;
   comportamiento, **no**.
5. ⚠️ **La fecha del acto delegado vencido tiene DOS versiones en las fuentes** («incumplido» vs
   «Q4 2026»). **El incumplimiento es ATRIBUIDO, no verificado en EUR-Lex.**

## 2026-12-08 — pase 39 (**el tier abierto de la metrología legal existe en UNA jurisdicción y UN caso de uso: `Eichrecht` 14 y `OCMF` 33 contra CINCO CEROS del deber universal del contador — y lo que decide no es el formato ni el permiso, es QUIÉN TIENE EL DERECHO DE VERIFICAR**; la capa agéntica del deber es cero medido y los tres artefactos que existen sirven al consumidor, no al obligado)

**Plano del pase:** la **validez legal del número que marca el contador** de energía activa —
aprobación de modelo, verificación inicial, reverificación y seguridad del software— bajo
**MID 2014/32/EU Anexo V (MI-003)**, **OIML R 46**, **ANSI C12.46**, la **Parte XIV** india y las
*portarias* del **INMETRO**. (La metrología de licencias, las series de ruido y las correcciones de
instrumento de este pase están en `repos/trending.md`.)

### 🥇🥇🥇 El censo del deber, y la ley que sale de él

| Término | Repos | Lado |
|---|---|---|
| `"OIML R46"` · `"OIML R 46"` | **0** · **0** | deber universal |
| `WELMEC` | **0** | deber universal (**guía de software**) |
| `"C12.46"` | **0** | deber universal (NA) |
| `"MID 2014/32"` | **0** | deber universal (EMEA) |
| `"smart meter" "type approval"` | **0** | deber universal |
| `Eichrecht` | **14** | 🟢 deber **alemán** de recarga de VE |
| `OCMF` | **33** | 🟢 el formato firmado que lo satisface |

⇒ ***!!! **§179 — EL TIER ABIERTO NO SIGUE AL FORMATO NI AL PERMISO: SIGUE A QUIÉN TIENE EL DERECHO
DE VERIFICAR. El *Eichrecht* le da al CLIENTE FINAL el derecho de comprobar por su cuenta la medida
que le facturan; para que pueda ejercerlo, el verificador tiene que ser DISTRIBUIBLE, y de ahí salen
33 repos con cuatro reimplementaciones permisivas. La MID y la OIML R 46 reservan la evaluación de
conformidad a un ORGANISMO NOTIFICADO; no hay nada que distribuir, y de ahí salen cinco ceros.*** !!!
🔵 **Corrige el §174 de automotive-p1078** («pregunta si el artefacto de cumplimiento es un
fichero»): **aquí los dos son ficheros** y la oferta es 33 contra 0. 📌 **Pregunta de compra de una
línea: ¿el deber le da a un TERCERO el derecho de comprobar el número? Si sí → habrá tier abierto y
el trabajo es INTEGRACIÓN. Si la comprobación está reservada a un organismo → no lo habrá y el
trabajo es CONSTRUCCIÓN.**

### 🥇🥇 El tier agéntico del deber es CERO, y los tres que existen están en el lado NO obligado

`agent OCMF` **0** · `llm "smart meter" compliance` **0** · `agent "legal metrology"` **1** (y es de
**etiquetas de e-commerce**) · `mcp server "smart meter"` **3**, y los tres son de **lectura del
propio consumo**: `mrksmts/homewizard-mcp-server` (**MIT**), `mattoddie/octopus-mcp` (**MIT**),
`mariofellner/mcp-wien` (**sin licencia**).
⇒ **El deber obliga al FABRICANTE y al ESTADO; el software agéntico abierto sirve al CLIENTE.**
🔵 **Segunda vez en cuatro pases que la oferta agéntica se coloca en el lado no obligado del mismo
mercado** (el pase 36 lo encontró del lado del *bypass*). 📌 **No hay nada agéntico que customizar en
este plano: el encargo es construir el primero.**

### 🥇🥇 La asimetría regional, y por primera vez en esta KB va EN CONTRA de North America

`DLMS` **1.248** · `COSEM` **244** · `IEC 62056` **76** — frente a `C12.19` **2** y `IS 15959` **2**.
Los **dos** repos del modelo de datos norteamericano son `epri-dev/c12test` (12★, **congelado desde
2021-08-25**) y un generador de datos sintéticos de 1★.
⇒ ***!!! **TRES ÓRDENES DE MAGNITUD DE DIFERENCIA, Y LA REGIÓN DESATENDIDA ES LA DE MAYOR
PRESUPUESTO. Un arranque en North America no puede partir de un fork porque no hay de qué forkear;
en EMEA o la India sí.*** !!! 🟢 Y los 2 de `IS 15959` son **los dos de `cB-Sigma`, Apache-2.0**: la
India tiene perfil nacional permisivo **y** banco de simulación (`dlms-sim`); North America, ninguno
de los dos.

### 🥇🥇 Las dos regiones que movieron el deber este año lo movieron en DIRECCIONES OPUESTAS

- **LATAM / Brasil — hacia la AUTODECLARACIÓN.** INMETRO **Portaria 657/2025**: desde
  **2026-01-01** la **verificación inicial** (acto del Estado) se sustituye por una **Declaración de
  Conformidad** del propio solicitante de la aprobación de modelo, bajo supervisión del Inmetro.
  **El deber se mueve del Estado al fabricante.** ⚠️ **Una sola fuente secundaria dice que en mayo de
  2026 la 657 estaba SUSPENDIDA esperando nueva deliberación: NO lo pude confirmar en acto oficial.**
- **APAC / India — hacia la REVERIFICACIÓN ESTATAL.** Las **Legal Metrology (General) Fifth
  Amendment Rules, 2026** añaden una **Parte XIV «Active Electrical Energy Meters»** al Octavo Anexo
  de las Rules de 2011: aprobación de modelo, **seguridad del software**, verificación inicial,
  reverificación tras reparación y **períodos de reverificación en servicio** por categoría.
  Entrada en vigor **180 días después de la publicación** (≈ marzo de 2027). **El deber se amplía y
  el Estado entra en el software.**

⇒ ***!!! **MISMO INSTRUMENTO, MISMO AÑO, REFORMAS DE SIGNO CONTRARIO. Brasil quita al Estado de la
verificación inicial mientras la India mete al Estado en la reverificación periódica Y en el
software. Un fabricante que venda en los dos mercados necesita DOS expedientes que se contradicen en
quién firma. El entregable inevitable es la matriz de conformidad, no un lector.*** !!!
📌 **TERCERA falsificación consecutiva de la flota de «LATAM va detrás»**: education-p1076 midió
Brasil 18 meses por delante de Europa, automotive-p1078 lo midió arrancando dos años antes que
China, y **aquí Brasil es la única de las cuatro regiones que YA EJECUTÓ su reforma.** **Deja de
cotizarlo como seguidor.**

### 🥇 EMEA tiene la única especificación de software del plano, y no tiene NI UNA implementación abierta

La parte de software de **MI-003** se evalúa con la **WELMEC Guide 7.2 *Software Guide*** —ediciones
2019, 2020, 2021, 2022, 2023 y un **borrador 2026 (v7.4.1)** que ya cubre la **refundición** de la
MID y de la directiva de pesaje no automático—. Requisitos citables: **recuperación tras
perturbación** (*«The software shall recover from a disturbance to normal processing»*) y **número de
dígitos** (I3-9, Anexo V art. 5.2). **Y `WELMEC` da CERO repositorios.**
⇒ **Existe una especificación de software de cumplimiento, pública, versionada y numerada por
requisito, y no hay una sola implementación abierta de ella.** Es el hueco mejor definido del plano y
el más fácil de explicar a un cliente en una frase.

### 🔵 North America: el deber está en REESCRITURA y el reloj es 2027, con historial de deslizamiento

`ANSI C12.1-2026` es la norma de hoy. **`ANSI C12.46`, derivada de OIML R 46:2012 y ajustada a
North America**, es una norma de **ensayo de tipo** destinada a **sustituir a C12.1**, con
publicación coordinada (C12.1, C12.10, C12.46, C12.32) **a finales de 2027**. Para contadores de
**recarga de VE** rige **NIST Handbook 44 §3.40**, y la R 46 tiene un **anexo de recarga de VE**
pensado para puentearlo con los requisitos europeos.
⚠️⚠️ **El calendario YA SE DESLIZÓ**: presentaciones anteriores daban «expected publication 2020 o
2021». **No le digas a un cliente que 2027 es firme.** Y la R 46 de la que deriva **está ella misma
en revisión** (proyecto TC12/p1, lista de alta prioridad del Boletín OIML de enero de 2026).

### 🧭 Lección transversal del pase 39

**Un deber puede estar en vigor en las cuatro regiones y no tener oferta abierta en ninguna, y la
causa no es técnica ni de licencia: es PROCESAL.** Cuando la ley designa a un tercero acreditado como
único verificador, el software de verificación deja de tener mercado de distribución y por tanto deja
de existir en abierto. **El único sitio donde este plano tiene tier abierto es el único donde la ley
le dio el derecho de comprobar al que paga la factura.**

## 2026-12-08 — pase 38 (**el deber se juega en MILISEGUNDOS y en el lado de la CARGA, y ahí el censo vale 1; la misma física en el lado del GENERADOR vale 448 y el mismo lado de la carga en el dominio del PRECIO vale 741** — la oferta abierta llena tres de las cuatro celdas y el deber nuevo cae exactamente en la vacía)

**Plano del pase:** el **comportamiento eléctrico de la gran carga computacional ante una
perturbación de la red** — el *ride-through*. **No** es el plano del pase 37 (lo que el centro de
datos debe **declarar** sobre sí mismo: `PUE`/`WUE`/`ERF`/`REF`) ni la tesis `T1` del centro de
datos como demanda que rompe la planificación. Es el plano de **cómo debe comportarse el centro de
datos cuando la red se hunde durante 150 milisegundos**: si se desconecta para protegerse, agrava
la perturbación que lo causó. **Puerta 17** de esta KB.

> 🔴 **CENSO DE ANCLA SOBRE LA PROPIA KB ANTES DE BUSCAR, con `\b` y respetando la caja** (la
> lección `T229` del pase 37, que casi costó un plano virgen). Sobre 32.882 líneas:
> `ride-through` **1**, `ride through` **0**, `flexible connection` **0**, `large load` **0**,
> `IEEE 2800` **0**, `redispatch` **0**, `respuesta de la demanda` **0** — **plano virgen**.
> Y al mismo tiempo `\bFERC\b` **90**, `\bNERC\b` **122**, `ANEEL` **67**, `OpenADR` **53**,
> `VOLTTRON` **34**, `curtailment` **34**. ⇒ ***!!! **LAS INSTITUCIONES DEL PLANO ESTÁN
> SATURADAS Y LA OBLIGACIÓN QUE EMITEN ESTÁ SIN MEDIR. Un censo de ancla por NOMBRE DE REGULADOR
> habría dicho «cubierto» con 212 aciertos; el censo por NOMBRE DE LA CONDUCTA OBLIGADA dice 1.
> Censa la conducta, no al que la ordena.*** !!!

### 🥇🥇🥇 El hallazgo del pase: **el censo de un deber necesita DOS ejes, no uno — qué LADO del contador obliga y en qué DOMINIO TEMPORAL se resuelve**

El pase 37 enseñó que un KPI con forma de cociente hay que censarlo **término a término**. Esto lo
extiende: un deber de **conducta** hay que censarlo en una **matriz 2×2**. Medido:

| | **Dominio de MILISEGUNDOS** (tensión, física) | **Dominio de MINUTOS–HORAS** (precio, mercado) |
|---|---|---|
| **Lado de la CARGA** (el obligado nuevo) | 🔴 **1** — `"large load" ride-through` | 🟢 **741** — `"demand response"` 589 + `"OpenADR"` 152 |
| **Lado del GENERADOR** (el obligado histórico) | 🟢 **448** — `"grid forming"` 314 + `"transient stability"` 114 + `"IEEE 1547"` 20 | 🟢 poblado (mercados mayoristas, fuera de este plano) |

Censos exactos del eje vacío, todos entrecomillados: `"large load" ride-through` **1**,
`"large load interconnection"` **2**, `"flexible connection agreement"` **1**,
`"IEEE 2800"` **0**, `"NOGRR 282"` **0**, `"RM26-4"` **0**, `"Project 2026-03" NERC` **0**,
`"GB 38755"` **0**. Del eje poblado: `"grid forming"` **314**, `"transient stability"` **114**,
`"phasor measurement"` **89**, `LVRT in:name,description` **40**,
`"electromagnetic transient"` **39**, `"IEEE 1547"` **20**, `"fault ride through"` **12**,
`"low voltage ride through"` **4**.

⇒ ***!!! **LA FÍSICA ESTÁ RESUELTA EN ABIERTO Y EN EL LADO EQUIVOCADO DEL CONTADOR; EL LADO
CORRECTO ESTÁ RESUELTO EN ABIERTO Y EN EL DOMINIO TEMPORAL EQUIVOCADO. Las 741 piezas de respuesta
de la demanda NO son un punto de partida para este deber: reaccionan a un PRECIO en minutos y el
deber se juega ante una TENSIÓN en milisegundos. La palabra comercial «flexibilidad» tapa
exactamente esa diferencia, y es la que hace que un equipo crea que tiene la mitad del trabajo
hecho.*** !!!*** 📌 **GENERALIZACIÓN PARA LAS DOCE INDUSTRIAS (`Receta 138` lo escribe como
puerta ejecutable): ante un deber de CONDUCTA, pregunta (a) ¿a qué lado de la frontera regulada
obliga?, y (b) ¿en qué constante de tiempo se verifica el cumplimiento? Son dos preguntas
independientes y generan cuatro celdas. La oferta abierta suele llenar tres.**

### 🥇🥇 El tier del plano: **la capa de agentes es MIT y el único motor que sabe simular el deber es GPL-3 — y GitHub lo etiqueta `NOASSERTION`**

**8 filas reales, verificadas una a una** (estrellas, SPDX, `archived`, `pushed_at` por
`search/repositories -f q='repo:…'`; licencias leídas **en bytes** por
`raw.githubusercontent.com/<slug>/HEAD/<fichero>`):

| Agente / pieza | Repo | Licencia medida | ★ | Último push | Papel en este plano |
|---|---|---|---|---|---|
| **PowerMCP** | [Power-Agent/PowerMCP](https://github.com/Power-Agent/PowerMCP) | **MIT** (1.068 B `ff9add31be2d`) | **250** | 2026-12-04 | 🥇 **La pieza del pase.** Colección de servidores MCP sobre **17 motores** de sistemas de potencia; deja a un LLM conducir pandapower, PyPSA, ANDES, OpenDSS, PSS/E, PowerWorld, PSCAD… |
| **PowerSkills** | [Power-Agent/PowerSkills](https://github.com/Power-Agent/PowerSkills) | **MIT** (1.068 B `ff9add31be2d` — **BYTE-IDÉNTICA a PowerMCP**) | 93 | 2026-10-24 | *Skills* de agente para el mismo dominio; el par canónico con PowerMCP |
| **CONDUCTOR** | [antonioalcantaramata/CONDUCTOR](https://github.com/antonioalcantaramata/CONDUCTOR) | **Apache-2.0** (11.357 B `de3e3c347360` — **el recuento canónico**) | 7 | 2026-12-03 | Gemelo digital orquestado por LLM para operación de red de distribución con incertidumbre |
| **CityLearn** | [citylearn-project/CityLearn](https://github.com/citylearn-project/CityLearn) | **MIT** (1.120 B `cf8ca9083bab`) | **664** | 2026-12-08 | Entorno de agentes (RL) para coordinación energética de edificios ⚠️ **TRASPASADO de dueño** (ver abajo) |
| **Grid2op** | [Grid2op/grid2op](https://github.com/Grid2op/grid2op) | **MPL-2.0** (`LICENSE.md`) | 494 | 2026-12-02 | Entorno de agentes para **operación** de red (RTE); el más cercano a «agente que opera» |
| **Sinergym** | [ugr-sail/sinergym](https://github.com/ugr-sail/sinergym) | **MIT** | 244 | 2026-11-17 | Agentes RL sobre EnergyPlus; el lado del edificio como carga controlable |
| **OpenLEADR** | [OpenLEADR/openleadr-python](https://github.com/OpenLEADR/openleadr-python) | **Apache-2.0** | 161 | 2026-11-16 | OpenADR: el canal de señal de respuesta de la demanda ⚠️ **dominio de MINUTOS — no sirve al deber de milisegundos** |
| **VOLTTRON** | [eclipse-volttron/volttron-core](https://github.com/eclipse-volttron/volttron-core) | **Apache-2.0** | 20 | 2026-11-29 | Marco de agentes de Eclipse para activos de edificio/DER |

🔴🔴 **Y AQUÍ ESTÁ LA TRAMPA, MEDIDA EN BYTES Y EN EL `pyproject.toml`.** PowerMCP es **MIT** y
expone 17 motores. **El único de su lista que sabe simular un transitorio —es decir, el único con
el que se puede verificar un *ride-through*— es ANDES.** Y `CURENT/andes` (**398 ★**):

- GitHub reporta **`NOASSERTION`**.
- Su `LICENSE` son **35.915 B** (`1c5876998026`) y la primera línea no es la de ninguna licencia
  conocida: `ANDES: Python Software for Symbolic Power System Modeling and Numerical Analysis`.
- **Leído: es GPL-3.0-or-later.** Líneas 6-7 literales: *«it under the terms of the GNU General
  Public License as published by / the Free Software Foundation; either version 3 of the License,
  or (at your option) any later version»*, con el texto íntegro de la GPLv3 embebido tras la
  línea 18.
- En `pyproject.toml` de PowerMCP (9.787 B, HTTP 200), **en bytes**: `andes      = ["andes"]`, y el
  README ofrece `pip install "powermcp[opensource]"` descrito como *all open-source tools (ANDES,
  Egret, OpenDSS, surge, HOPE, LTSpice, GenX)`.

⇒ ***!!! **LAS 16 LÍNEAS DE PREÁMBULO DE CORTESÍA QUE EL AUTOR PUSO ANTES DEL TEXTO DE LA GPL
LE CUESTAN AL REPO SU ETIQUETA SPDX: el emparejador de GitHub no reconoce el fichero y devuelve
`NOASSERTION`, que se lee como «licencia desconocida» cuando la verdad es «copyleft vírico
fuerte». Un equipo que filtre por `license.spdx_id` descarta ANDES por desconocido, o peor, lo
conserva creyendo que «NOASSERTION» es un descuido — y lo instala con un `extra` que se llama
literalmente `opensource`, desde una capa de agentes MIT, para resolver la única parte del plano
que ninguna otra pieza de la lista puede resolver.*** !!!*** 🟢 **Y la salida existe y es barata:
los OTROS dos motores de transitorios del plano son permisivos y no están en PowerMCP —
[Sienna-Platform/PowerSimulationsDynamics.jl](https://github.com/Sienna-Platform/PowerSimulationsDynamics.jl)
**225 ★ BSD-3-Clause** (1.589 B `c379eea612a3`) y [dynawo/dynawo](https://github.com/dynawo/dynawo)
**114 ★ MPL-2.0**. El encargo no es «evitar ANDES»: es **escribir el servidor MCP que falta**
(`Receta 139`), y ése es un entregable de días, MIT-compatible y publicable.**

### 🥇 La asimetría regional del deber: **el único sitio donde el deber ya es exigible es el que no lo escribió en una norma nacional**

Secundario y fechado; **la fuente primaria no se pudo leer** (ver huecos). **North America** es la
única región con un deber de *ride-through* en vigor, y **no es federal**: **ERCOT NOGRR 282**,
vigente desde **2026-08-01**. Por encima, **FERC ordenó a NERC el 2026-07-16** presentar normas de
fiabilidad y criterios de registro para **carga computacional** con plazo **2026-12-31** —
**23 días desde la medición**— y la **FAQ de NERC dice que hoy NO existen normas específicas de
*ride-through* de tensión para grandes cargas**, en desarrollo bajo **Proyecto NERC 2026-03**, con
la fase II (*ride-through* de carga) prevista en FERC el **2027-03-01**. **PJM** propuso mínimos
propios y **MISO** pidió vigencia **2026-12-04**. ⇒ **El obligado real de hoy está en Texas y el
deber federal nace en tres semanas.** **EMEA** no regula la conducta sino el **contrato**: acuerdos
de conexión flexible (FCA) que condicionan el acceso a reducir carga en punta, y **AI.grids**
(lanzada **2026-06-03**, **48 entidades**, con RTE, Swissgrid y Alliander). **APAC** lo pone como
**condición de obra**: Singapur, Malasia y Corea del Sur exigen planes de almacenamiento y de
gestión de restricción junto a la evaluación de impacto en red; **Johor prohibió** nuevas
instalaciones Tier 1 y 2 por agua. **LATAM** lo **compra**: Brasil, **Ley 15.504 (REDATA) de
2026-09-15**, régimen fiscal condicionado; **205 centros en operación** (MME, junio de 2026) y
**38 GW** de solicitudes de parecer de acceso.

### ⚠️ Lo que NO es citable de este pase (no heredar como hecho)

1. ⛔ **El tamaño del evento de Virginia de julio de 2026: ~1.500 MW contra ~3,8 GW.** Dos fuentes
   secundarias, **factor 2,5**. **Conflicto REGISTRADO, no promediado.**
2. ⛔ **El umbral de registro: 50 MW a ≥100 kV contra 20 MW a 60 kV.** Las fuentes no se reconcilian.
3. ⛔ **La adopción de CLO-001 por el consejo de NERC en octubre de 2026** — una sola fuente, no
   verificada contra documento de NERC.
4. ⛔ **Los 230 GW de flexibilidad adicional para 2030** (hoja de ruta de la UE) — proyección de
   fuente única.
5. ⛔ **Chile: 624 MW contra 166 MW operativos** — metodologías distintas, no promediar.
6. ⛔ **Los 5 billones de USD de Asia y los >160.000 M USD de los hiperescaladores** — banco y
   consultora, fuente única cada uno.
7. ⛔ **Que cada GW de centro de datos baje la tarifa un 1-2 %** — previsión de la propia utility.
8. ⚠️ **`jonlesage/Grid-Codes` (17 ★)** aparece en el censo como el único repo de códigos de red del
   techo: **no verifiqué su licencia ni su contenido**, sólo su existencia y su descripción.

### Verificación de este pase

**27 URLs de GitHub distintas resueltas por `git ls-remote -h … ; $?`** (nunca con `| wc -l`, que
nulifica `$?`): **22 vivas, 5 a exit=128**, más **2 controles inventados a 128**. **10 ficheros de
licencia leídos EN BYTES**, con **ruta de control a 200 en cada ausencia afirmada**. **Nada de
terceros ejecutado**: ANDES, PowerMCP y pandapower se **leyeron**, no se corrieron. 🔵 **La
metrología de licencias, las dos series de ruido nuevas (#39 y #40) y las correcciones de
instrumento de este pase están en `repos/trending.md`, que es donde viven en esta KB.**

## 2026-12-08 — pase 37 (**el deber nombra CUATRO indicadores y sus poblaciones abiertas son 11 / 2 / 0 / 0: la capa abierta sigue la FAMA del indicador, no su obligatoriedad**; y el artefacto permisivo más estrellado del mundo que toca el indicador lo trae como constante con **valor por omisión 1**)

**Plano del pase:** el deber de REPORTAR del propio centro de datos. No es el plano del centro de
datos como demanda que rompe la planificación (eso es `T1`, la tesis central de esta KB desde el
primer pase, y lleva **432 menciones**): es el plano de **lo que el centro de datos debe declarar
sobre sí mismo** — `PUE`, `WUE`, `ERF` y `REF`.

> 🔴 **CENSO DE ANCLA ANTES DE BUSCAR, Y FUE DECISIVO.** Sobre 31.937 líneas:
> `power usage effectiveness` **0**, `WUE` **0**, `2024/1364` **0**, `energy efficiency directive`
> **0**, `datacentre database` **0**, `ISO 30134` **0**. ⇒ **plano virgen.**
> ⚠️ **Y DOS CEROS QUE ERAN FALSOS POSITIVOS AL REVÉS:** `PUE` daba **1.221** aciertos y `MID`
> **332** — **los atribuí uno por uno y son CERO**: son las subcadenas castellanas de *puede*,
> *después*, *midió*, *midieron*. **`PUE` como token real en toda la KB: 0.** Sin atribuir, el plano
> habría parecido el más trabajado de los doce.
> 🟢 Se declara lo que **no** era virgen: `data center`/`datacenter` **432** y `curtailment` **42**
> ya estaban, y por eso **el plano no se presenta como «el centro de datos»** sino estrictamente
> como su deber declarativo. `interconnection queue` (**4**) resultó ser un censo vacío que una
> pasada anterior ya había declarado: **no se revende.**

### La capa agéntica, medida término por término (no supuesta)

| Consulta (`in:name,description`, entrecomillada) | Repos |
|---|---|
| `"data center" energy agent LLM` | 🔴 **0** |
| `datacenter sustainability agent LLM` | 🔴 **0** |
| `data center efficiency copilot` | **1** |
| `ESG reporting agent LLM` | **6** (adyacente, no de dominio) |
| `"PUE" agent` | **52** — ⚠️ **ruido de acrónimo, no población** |

Ninguno es un agente de dominio sobre el deber declarativo. ⇒ **capa agéntica CERO medido en las
cuatro regiones.** Se declara como hueco en vez de rellenarse.

### 🥇🥇 El hallazgo del pase: la ley pide cuatro indicadores y el mundo abierto tiene uno y medio

Los cuatro indicadores del Reglamento (UE) 2024/1364 son **igualmente obligatorios**. Sus
poblaciones abiertas, con consulta entrecomillada, **no se parecen en nada**:

| Indicador del deber | Consulta entrecomillada | Repos | Techo ★ |
|---|---|---|---|
| **PUE** — *power usage effectiveness* | `"power usage effectiveness"` | **11** | **4 ★** |
| **WUE** — *water usage effectiveness* | `"water usage effectiveness"` | **2** | **0 ★** |
| **ERF** — *energy reuse factor* | `"energy reuse factor"` | 🔴 **0** | — |
| **REF** — *renewable energy factor* | `"carbon usage effectiveness"` (vecino) | 🔴 **0** | — |
| *la norma que los DEFINE* | `"ISO 30134"` | 🔴 **0** | — |
| *la norma europea de la instalación* | `"EN 50600"` | **1** | — |

⇒ ***!!! **LA POBLACIÓN ABIERTA DE UN INDICADOR SIGUE SU ANTIGÜEDAD Y SU FAMA, NO SU ESTATUS LEGAL.
LOS CUATRO OBLIGAN IGUAL; EL QUE YA ERA FAMOSO ANTES DE LA NORMA TIENE 11 REPOS Y LOS TRES QUE LA
NORMA AÑADIÓ TIENEN 2, 0 Y 0.** Y la norma ISO que define los cuatro tiene **cero repositorios en el
mundo**. Corolario vendible: **no se puede estimar el esfuerzo de un deber multi-indicador por su
indicador más conocido** — aquí habría errado por un factor de infinito en tres de cuatro.*** !!!***

### 🔴🔴 Y la cumbre de los 11 es NO COMERCIAL, con la API tapándolo

| Repo | ★ | Licencia **leída en bytes** | Qué es |
|---|---|---|---|
| [dflores0806/PULSE](https://github.com/dflores0806/PULSE) | **4** | 🔴 **CC BY-NC 4.0** — 19.346 B / `sha256 3711f963c05d` · la API dice **`NOASSERTION`** | Plataforma de modelos predictivos de eficiencia energética en centros de datos |
| [Auenchanters/ai-datacenter-sim](https://github.com/Auenchanters/ai-datacenter-sim) | 0 | **MIT** — 1.076 B / `sha256 d83fafb0b4c1` | Simulador 2D headless para evaluar LLM y agentes RL en termodinámica de sala |
| [danflood94/TerraFlops](https://github.com/danflood94/TerraFlops) | 0 | **GPL-2.0** — 18.092 B / `sha256 8177f9751321` | Envoltorio de CodeCarbon que calcula el «PUE verdadero» |

**8 de los 11 no tienen fichero de licencia.** ⇒ **el único artefacto permisivo de toda la población
del indicador obligatorio tiene 0 ★, y la cumbre, que tiene 4, prohíbe el uso comercial.** Es la
misma asimetría del pase 28 (la capa que actúa está ingenierizada, la que cumple son notebooks de
0 ★) — **se presenta como CONFIRMACIÓN, no como hallazgo nuevo.**

### 🥇🥇🥇 Lo que sí es nuevo: el indicador vive como CONSTANTE con valor por omisión 1

`mlco2/codecarbon` (**1.961 ★**, **MIT**, push de ayer) es el artefacto permisivo más estrellado del
mundo que toca `PUE`. **Clonado (`0db50ce`) y leído — no ejecutado:**

```
codecarbon/output_methods/emissions_data.py:48    pue: float = 1
codecarbon/output_methods/emissions_data.py:49    wue: float = 0
codecarbon/emissions_tracker.py:691               self._set_from_conf(pue, "pue", 1.0, float)
codecarbon/emissions_tracker.py:1515-1516         power *= self._pue
                                                  energy *= self._pue
```

**`PUE = 1` significa un centro de datos sin pérdidas, que no existe; `WUE = 0` significa uno que no
consume agua.** ⇒ ***!!! **POR OMISIÓN, LA HERRAMIENTA AFIRMA QUE VALEN CERO EXACTAMENTE LAS DOS
CANTIDADES QUE EL REGLAMENTO EXISTE PARA RECOGER, Y LO HACE SIN AVISAR. ES EL PATRÓN DE
automotive-32 («todo el peso en estrellas del plano es una constante en un fichero de
configuración») REPRODUCIDO EN ENERGÍA, Y AQUÍ LA CONSTANTE ES ADEMÁS EL VALOR FÍSICAMENTE
IMPOSIBLE.*** !!!***

🟢 **PERO HAY QUE DECIR LA OTRA MITAD, Y ES LA BUENA NOTICIA DEL PASE.** El mismo repositorio, en su
salida SCI (más nueva), **rehúsa explícitamente esa sustitución**:

```
codecarbon/output_methods/sci.py:103-104   # Task data carries no PUE; report it as unknown rather than 1.
                                           "pue": getattr(emissions, "pue", None),
tests/test_sci_output.py:268               self.assertIsNone(report["tasks"][0]["provenance"]["pue"])
```

⇒ ***!!! **LAS DOS CONDUCTAS CONVIVEN EN EL MISMO CÓDIGO: UN 1 SILENCIOSO EN EL `dataclass` VIEJO Y
UN «DESCONOCIDO, NO 1» CON TEST QUE LO ASERTA EN LA RUTA NUEVA ALINEADA A ESTÁNDAR. LA DISCIPLINA DE
TRES VALORES QUE ESTA FLOTA RECOMIENDA DESDE automotive-32 YA ESTÁ DENTRO DEL MEJOR ARTEFACTO; LO
QUE NO ESTÁ ES POR OMISIÓN.** Eso convierte la recomendación en una migración, no en una
invención — y es mucho más fácil de vender.*** !!!*** 🟢 **Corroboración externa independiente:** una
ingeniería alemana publica el artículo *«A PUE from the data sheet is not a measurement»* — la misma
tesis, dicha por el lado del cliente.

### Verificación

**15/15 URLs publicadas VIVAS** por `git ls-remote --exit-code … HEAD` + **3/3 controles negativos
frescos MUERTOS**. Licencias leídas **en bytes** sobre **17 nombres × 2 ramas** con variantes de caja
en la extensión, y con ruta de control a 200 en cada ausencia afirmada. `curl -sI` **no se usó**
(ciego por quinta industria). **Nada de terceros se ejecutó:** el único código corrido es propio
(`Receta 133`, 17 casos, 0 fallos, exit 0).

## 2026-12-07 — pase 36 (**la capa agéntica del canal sancionado es CERO medido en las cuatro regiones, y el único artefacto agéntico permisivo y vivo del plano está del lado del BYPASS, no del deber**; y el rol que la UE creó exclusivamente para revocar permisos no tiene un solo repositorio en el mundo)

**Plano del pase:** el acceso al dato de consumo — *el contador como fuente de un dato cuyo titular
no es quien lo mide*. No es el plano del protocolo del contador (`DLMS`/`COSEM`, cubierto en los
pases 26 y 28): es el del **deber de entregar ese dato al titular y a un tercero que el titular
autoriza**.

### La capa agéntica, medida término por término (no supuesta)

| Consulta (`in:name,description`) | Repos |
|---|---|
| `smart meter agent LLM` | **3** |
| `green button agent` | **8** |
| `consumption data assistant LLM` | **5** |
| `home assistant energy agent LLM` | **1** |
| `permission administrator energy` | 🔴 **0** |
| `AMCD metering consumption data` | 🔴 **0** |

Ninguno de los 3+8+5+1 es un agente de dominio sobre el canal sancionado. ⇒ **capa agéntica CERO
medido.** Se declara como hueco en vez de rellenarse.

### El único agente permisivo y vivo del plano — y está del lado equivocado del deber

| Repo | ★ | Licencia (bytes + `sha256`) | `pushed_at` |
|---|---|---|---|
| [discostu105/lox](https://github.com/discostu105/lox) | 41 | **Apache-2.0** — 11.358 B / `cfc7749b96f6` | **2026-12-07** (hoy) |

CLI, TUI y **servidor MCP** en Rust para Loxone Miniserver. 🔴 **Habla con el controlador que el
titular POSEE, no con el administrador de datos que la ley OBLIGA.** El único camino agéntico
permisivo del plano **rodea el deber en vez de implementarlo** — exactamente lo que predice la
puerta del consentimiento (`T207`).

🔵 `Power-Agent/PowerMCP` (250 ★, **MIT**, push 2026-12-04) sigue vivo y sigue siendo el stack
agéntico de referencia de esta KB, pero **no toca el dato de consumo del cliente final**.

### Nota de método que paga en todos los pases siguientes

🟢 **`in:name` rescató un término que esta KB había retirado por insearchable**: `"Green Button"`
daba **355.315** resultados (registrado en `intel/trends.md:1083` entre los «protocolos que GitHub no
puede buscar»); `"Green Button" in:name` da **193**. **No era el término: era el calificador que
faltaba.** ⇒ Antes de declarar un término saturado por volumen, re-medirlo con `in:name` (`T215`).

⚠️ Y el error inverso, también medido: `smart meter data access` **sin comillas** pone en su tope tres
volcados de *chain-list* de Ethereum (70 ★, 17 ★, 7 ★); el primer resultado de dominio aparece
**cuarto** (`T217`).

🟢 **Verificación: 20 de 20 repos citados este pase existen**, por `gh api search/repositories -f
q='repo:owner/name'`. 🔴 **`curl -sI` no se usó: devuelve 403 tanto para un repo real como para uno
fabricado** — control corrido otra vez (`T216`, quinta reprueba con control).

## 2026-12-07 — pase 35 (**el acceso REVOCABLE es un tercer estado entre abierto y cerrado, y su firma medible es que el mercado construye el CLIENTE SANCIONADO y el BYPASS a la vez**; y la especie que está naciendo en este plano no es el cumplimiento del obligado sino el VIGILANTE TERCERO — siete repositorios creados en 27 días)

- 🥇 **El hallazgo del pase, y refina dos leyes de esta KB a la vez separándolas.** `T136` dice que
  la oferta abierta aparece cuando el regulador publica un **esquema de intercambio obligatorio**;
  `T138` añade que la segunda compuerta es el **mecanismo de acceso**. Este plano permite medir las
  dos **sobre el mismo objeto —un registro público de producto— en dos regiones, en la misma
  pasada**, y resulta que gobiernan **variables distintas**:
  - **EMEA · EPREL**: inscripción **obligatoria** (Reg. (UE) 2017/1369) + API **con clave y
    condiciones revocables** ⇒ **35 repositorios reales**, y se parten en **capa sancionada**
    (7 clientes de API) **y capa de cobertura** (`eprel scraper` **5**, `apify eprel` **4**).
  - **North America · ENERGY STAR**: etiqueta **voluntaria** + `data.energystar.gov` **abierto**
    (CSV/XML/Excel + API, actualización diaria) ⇒ **18 repositorios** y **ninguna capa de cobertura**.
  ⇒ **El VOLUMEN de la oferta sigue a la OBLIGACIÓN. La FORMA de la oferta sigue al MECANISMO DE
  ACCESO.** Y el corolario operativo: **un canal permisionado-pero-revocable se reconoce porque
  existe un *scraper* del mismo dato al lado del cliente oficial.** El *scraper* no es pirateo: es la
  cobertura contra la cláusula de terminación.
- 🔴 **Y la cláusula existe, con sus palabras.** Las condiciones de la API pública de EPREL fijan un
  objetivo de **95 % de disponibilidad mensual**, entregan **la clave por separado**, permiten a la
  Comisión **terminar el acceso discontinuando la API *«at its sole discretion»* si observa uso
  indebido**, y **prohíben dar a entender cualquier asociación o respaldo de EPREL sin aprobación
  escrita previa**. ⚠️ **Texto NO leído en primario**: `ec.europa.eu` **no resuelve DNS en esta
  sesión** (ver `T203`); las citas vienen **relayadas por el buscador desde el PDF oficial** y se
  etiquetan así. 🟢 **La huella de esa prohibición es verificable en el mercado**: el actor
  comercial equivalente para ENERGY STAR publica la frase *«not affiliated with or endorsed by the
  EPA or the ENERGY STAR program»*. La cláusula de no-respaldo se cumple en los dos lados.
- 🥈 **La especie nueva, y es la vendible: el VIGILANTE TERCERO.** No audita el dato de la red ni el
  cómputo del regulador: **audita si lo que el fabricante DECLARÓ es cierto.**
  `jesusborobia3/phone-repair-watch` (MIT, 1.088 B `e638ae2f9113`) comprueba **semanalmente y por
  marca** si los enlaces de reparación declarados en EPREL llevan a algún sitio;
  `dryer-repair-watch` (MIT, 1.088 B `993ba51421da`, **creado y empujado el 2026-12-03**) hace lo
  mismo con secadoras; `display-update-watch` (MIT, 1.090 B `7a4267d876ee`) cuenta los años de
  actualizaciones y de recambios que declaran los fabricantes de pantallas. ⇒ **En quince planos
  esta KB buscó el software del OBLIGADO y encontró ceros. Aquí el software existe y está en la
  acera de enfrente.** Es la pieza que se le vende a la autoridad de vigilancia, a la asociación de
  consumidores y al *retailer* que no quiere responder por la ficha de su proveedor.
- 🔥 **Y está naciendo AHORA, lo que es un dato de serie temporal y no una foto.** De los 19
  repositorios verificados, **siete fueron CREADOS en los 27 días anteriores a este pase**:
  `CloudCorpRecords/labelproof` y `PARAxATHARV/wm-monitor` (2026-11-10), `Facilo-es/labelfill`
  (11-14), `Flozilla97/repairinfo-open-data` (11-15), `jesusborobia3/display-update-watch` y
  `farestt/consommation-lave-vaisselle-eprel` (11-29), `jesusborobia3/dryer-repair-watch` (12-03).
  **Y once de los 19 tienen push en los últimos 30 días.** Este archivo existe para registrar
  exactamente esto: **el plano se está poblando mientras se escribe el pase.**
- 🔴 **La capa agéntica, sin embargo, es CERO y está medida.** `EPREL mcp` **0**, `EPREL agent` **0**,
  `ecodesign agent` **0**. `energy label agent` devuelve 7 y **los 7 se atribuyeron uno por uno: cero
  reales** — modelado basado en agentes de un trabajo de grupo, un prototipo sobre etiquetas de
  **inmuebles** noruegos, dos *scrapers* de inmobiliaria holandesa, un QA de atención al cliente
  contra código Ofgem, un dataset de anomalías y **un homónimo de libro: `White-Label-Solutions`,
  donde «label» es *white label***.
- ⚠️ **El detector de granjas dispara sobre la pieza que más parecía el hallazgo.**
  `CloudCorpRecords/labelproof` (*preflight* de sólo lectura de la etiqueta contra el registro) tiene
  MIT leído por bytes y es exactamente la forma de producto que un estudio querría — pero su cuenta
  tiene **832 repositorios**. Por `T163`/`T178` se clasifica como **salida no revisada**. 🟢 El
  control inverso también se corrió: ninguno de los 19 repositorios tiene una **rama por defecto**
  `claude/*` (18 `main`, 1 `master`), así que el indicador de repositorio escrito por un agente **no
  se disparó** — y por eso sigue sirviendo.

## 2026-12-06 — pase 34 (**la oferta abierta de este plano implementa el modelo de cadena de custodia que la norma EXCLUYE: la ley exige balance de masas y lo que hay en GitHub es *book-and-claim* tokenizado**; y el cómputo normativo está licenciado CONTRA su reutilización — `GREET` es CC BY-NC sin derecho de modificación, y la versión que adoptó el Tesoro de EEUU no es la que se descarga)

- 🥇 **La asimetría legal del plano, y es el hallazgo del pase.** La norma europea exige **balance de
  masas** y **no admite *book-and-claim*** para RFNBO —algo que esta KB ya había escrito en el pase
  30 como nota al pie—. La oferta abierta que aparece sobre combustibles sostenibles es, medida:
  `OAC-Fuel-Vault` (MIT, *«liquidity protocol»*), `OpenAeroCarbon` (*«decentralized settlement
  protocol»*) y `GreenWing` (credenciales verificables, sin licencia, dormido desde 2023). **Las tres
  implementan carteras transferibles.** ⇒ No falta software: el software que hay está construido
  sobre la figura jurídica equivocada.
- 🔴 **Capa agéntica del plano: CERO, con trece consultas a cero.** `mass balance biofuel` GH:0,
  `chain of custody biofuel` GH:0, `Union Database biofuels` GH:0, `EMTS RIN reporting` GH:0,
  `LCFS carbon intensity` GH:0, `ISCC EU` GH:0, entre otras. **Techo de estrellas de todo el plano:
  1 ★, y es un homónimo.**
- 🥈 **La única implementación de balance de masas del mundo abierto es de una persona, es un encargo
  de cliente y no tiene licencia.** `namqi14/ISCC-Mass-Balancer` (TypeScript, 10.509 KB, creada
  2026-09-30, push 2026-11-30, 0 ★, ausencia de licencia comprobada 10/10 en `main`). 🟢 **Su README
  es la especificación del plano: ocho reglas de auditoría ISCC hechas cumplir en el servidor**,
  incluidas las tres que ningún registro de certificados puede modelar (período cerrado de máximo 3
  meses, arrastre limitado por stock físico en ISCC EU y libre en ISCC PLUS, y transferencia
  asimétrica EU→PLUS).
- 🔵 **`hashgraph/guardian` entra en esta KB por primera vez en 34 pases, y llegaba tarde.**
  Apache-2.0, 147 ★, 192 forks, 917.474 KB, **push el mismo día de esta pasada**, con badge OpenSSF
  Best Practices. Censo previo: `Guardian` **KB:0**, `hashgraph` **KB:0**, `Hedera` **KB:0** — pese a
  que esta KB lleva cuatro planos de certificados (pases 25, 30, 32 y 33). **El motor de flujo dMRV
  permisivo más grande que existe no estaba inventariado.**
- ⚠️ **Dos especies de ruido nuevas, las dos diagnósticas.** (1) **El acrónimo que es un verbo inglés
  corriente**: `GREET model` GH:89, techo 287 ★, y **ninguno de los doce primeros es el modelo de
  Argonne** — son saludos (reconocimiento facial que saluda, `greet-cli`, `Egg-Quality-Greeting`).
  (2) **El término jurídico capturado por la convención de nombres de los mecanismos de consenso**:
  `proof of sustainability` —que en este plano es un documento legal que acompaña al lote— devuelve
  GH:107 dominado por *proof-of-stake*, *proof-of-capacity*, *proof-of-learning* y bonos verdes.
  (3) Y el complemento de `T141`: **el nombre del proveedor que no devuelve nada del proveedor** —
  `bioledger` GH:22, cero de la empresa de trazabilidad, todo colisión del prefijo *bio-*
  (bioinformática, residuos sanitarios, nutrición, biotecnología Web3).

## 2026-12-05 — pase 33 (**el esquema publicado crea software sólo si especifica un CÓMPUTO; el que especifica una BÚSQUEDA EN TABLA produce una hoja de cálculo, no un repositorio**; y el decoy de 26.944 ★ aparece por tercera vez, esta vez en un acrónimo LATINO de tres letras)

**Titular del pase, y refina `T162` del pase anterior en vez de repetirlo.** El pase 32 estableció
que *el software sigue al ESQUEMA, no al deber ni al canal*. Medido en este plano, la regla se
sostiene **pero estaba subespecificada, y el contraejemplo es el mejor catálogo de esquemas del
mundo**: Francia publica **221 fiches d'opérations standardisées** —el catálogo de ahorros
tabulados más rico que existe— y la oferta abierta es **cero en plano** (`cumac` 32 / 0). Estados
Unidos **no tiene deber nacional y está derogando los estatales** (Arizona, 4-0, 2026-07-08) y
tiene **todo** el software del plano: `opendsm` 245 ★, `caltrack` 59 ★, `eeweather` 52 ★,
`kW-Labs/nmecr` 26 ★.

==> **`T172`: un esquema publicado crea software sólo cuando especifica un CÓMPUTO SOBRE DATOS QUE
EL OBLIGADO TIENE QUE TENER. Una fiche dice qué número escribir dado un tipo de equipo: es una
BÚSQUEDA. CalTRACK dice cómo calcular un número a partir de una serie de contador: es un CÓMPUTO.
La búsqueda se resuelve en una hoja de cálculo y no deja repositorio; el cómputo necesita un
motor, pruebas y versiones — y eso es un repositorio.**

**Nuevo esta semana — la capa agéntica del plano, medida y publicada como CERO:**

| Consulta | `total_count` | `stars:>=10` | En plano |
|---|---|---|---|
| `energy efficiency agent LLM` | 4 | **0** | 0 |
| `mcp energy efficiency` | 6 | **0** | **0 — y el único MIT con push reciente es *green coding*** |
| `energy audit LLM agent` | 1 | **0** | 0 |
| `energy savings measurement agent` | **0** | **0** | **cero absoluto** |
| `utility program savings claim` | **0** | **0** | **cero absoluto** |
| `energy efficiency program tracking` | 9 | **0** | 0 |

**Segundo hallazgo — el detector de granjas devolvió NO HAY GRANJA, y ese negativo vale.** El
pase 32 inventó el detector (recuento de repos del dueño + `created_at` agrupado + `size` de
20-22 KB) sobre una granja de **2.172** repositorios `mcp-*`. Aplicado aquí a los cuatro
candidatos con el nombre demasiado perfecto: `jeremylongworth-source` **14** repos, `AgentSustain`
creado 2026-10-09 y empujado 2026-12-05, **9.444 KB** → real; `ecoailab` **8** repos → stub
muerto, no celda; `kW-Labs` **6** repos, `nmecr` creado **2019-09-11**, 14.271 KB → real;
`opendsm` **4** repos, `caltrack` creado **2018-01-24** → real. ==> **Primera pasada desde su
invención en la que el detector NO dispara. Un detector que sólo dispara no es un detector:
este es su control negativo, y lo pasa.**

**Tercero — el decoy de estrellas no es CJK y la regla de la flota estaba mal atribuida.**
`CAE` (el acrónimo del certificado español, **tres letras, alfabeto latino**) ordenado por
estrellas devuelve **`Dujltqzv/Some-Many-Books` con 26.944 ★** en primer lugar: **el mismo repo
con el mismo número exacto** que encabezó `性犯罪歴` (education) y `自賠責` / `交强险`
(automotive). ==> **No ordenes por estrellas ninguna consulta corta, en ningún alfabeto.**

**Cuarto — el instrumento puede fallar, y un fallo no es un cero.** La consulta `ktep` devolvió
**HTTP 500 `Server Error`** de `search/repositories`; **reintentada, devolvió 31**. ==> **Un
error de la API no es una medición de cero. Reintentar una vez antes de publicar un cero, y
distinguir en el texto «cero medido» de «consulta fallida».**

**Quinto — homónimo del plano en el espacio MCP, y es el peor posible para esta KB:** en
`mcp energy efficiency`, «energy efficiency» significa **eficiencia del CÓDIGO**
(`mmeinhar/SoftwareEnergyEfficiency-MCP-Server`, MIT), no eficiencia energética regulada. **El
nombre del plano está ocupado por *green coding* en el ecosistema agéntico entero.**

## 2026-12-05 — pase 32 (**la capa agéntica del plano del certificado energético existe, tiene 134 ★ y está pegada al MOTOR; sobre el REGISTRO es CERO en las cuatro regiones**; y el servidor MCP que parecía el hallazgo es una celda de una granja de **2.172 repositorios**)

**Lo nuevo de este pase, medido hoy.** El plano es el **certificado de eficiencia energética del
edificio como acto administrativo registrado**. La capa agéntica se midió con nueve consultas
pareadas (`total_count` + `stars:>=10`) y el resultado es una asimetría de orden de magnitud
**entre el esquema y el registro**:

| Consulta | `total_count` | `stars:>=10` |
|---|---|---|
| `mcp building energy` | 50 | **2** |
| `building energy agent LLM` | 42 | **0** |
| `energy audit agent AI` | 14 | **0** |
| `building code compliance LLM` | 7 | **1** |
| `retrofit copilot` | 7 | **0** |
| `mcp energy performance` | 4 | **0** |
| `EPC agent LLM` | 2 | **0** |
| `building retrofit LLM agent` | 1 | **0** |
| `energy certificate automation agent` | **0** | **0** |

Los **dos** artefactos que pasan de 10 ★ en todo el plano son
[LBNL-ETA/EnergyPlus-MCP](https://github.com/LBNL-ETA/EnergyPlus-MCP) (**134 ★**, licencia
bespoke `License.txt` 2.474 B `107827bf9e23`) y
[idfkit/idfkit-mcp](https://github.com/idfkit/idfkit-mcp) (14 ★, MIT 1.082 B `c62535c3ed92`).
**Los dos conducen EnergyPlus. Ninguno toca un registro de certificados.** El tercero por
estrellas, [vinnividivicci/hvac-loads-skill](https://github.com/vinnividivicci/hvac-loads-skill)
(17 ★, MIT 1.072 B `d00bbd1d6d34`), **es una `skill`** — cuarta vez que el artefacto agéntico
fuerte de un plano de esta KB resulta ser una *skill* y no un servicio.

### 🆕 Nuevo en el inventario agéntico de este pase

- [shahvatsalofficial/WattSutra-AI](https://github.com/shahvatsalofficial/WattSutra-AI) —
  **Apache-2.0** (**11.358 B `cfc7749b96f6`**), 6 ★, creado **2026-11-15**, push **hoy**.
  *«Offline performance-evidence CLI + 20 agent skills»*. **Origen indio, y el único artefacto
  del corpus cuyo propio nombre declara `performance-evidence`** — el vocabulario exacto del
  plano. Tres semanas de vida.
- [Guanying-Huang/BER](https://github.com/Guanying-Huang/BER) — ⚠️ **sin licencia**, 0 ★,
  2026-11-19. *LLM-driven multi-agent framework for building energy retrofit*. **El único
  multi-agente de rehabilitación que existe, y es inlicenciable.**
- [dungnotnull/building-energy-audit-carbon-agent-skill](https://github.com/dungnotnull/building-energy-audit-carbon-agent-skill)
  — ⚠️ **sin licencia**, 5 ★, 113 KB de código real.
- [Haifawaeedd/building-data-ai-agent](https://github.com/Haifawaeedd/building-data-ai-agent) —
  ⚠️ **sin licencia**, 0 ★. *Text-to-SQL auditable con LangGraph sobre instalaciones del
  Gobierno de Canadá.* **Es el único agente del corpus apuntado a un parque público real.**
- [llamasearchai/OpenGov-BuildingDesign](https://github.com/llamasearchai/OpenGov-BuildingDesign)
  — **MIT** (1.065 B `320314e49c77`), 1 ★, sin push en 14 meses.

### ***!!! EL HALLAZGO DEL PASE Y ES DE CONTAMINACIÓN DE CORPUS: UNA GRANJA DE 2.172 SERVIDORES MCP !!!***

`pipeworx-io/mcp-uk-epc` es **MIT** (1.070 B `42501667035e`), se llama *«UK Energy Performance
Certificate (EPC) register MCP»* y **sería el único servidor MCP del mundo para el registro
británico de certificados**. No se publica como agente porque su propietario tiene ***2.172
repositorios***, todos `mcp-*`, todos de **20-22 KB**, muchos creados **el mismo día**
(8 de los 10 últimos el 2026-12-04), y cada uno se autodescribe como `fleet #NNNN` — se han
visto `fleet #3270`, `#5149`, `#5150`. Vecinos de cosecha: `mcp-sipri-arms-transfers`,
`mcp-pt-law`, `mcp-es-tc-case-law`, `mcp-be-justel`, `mcp-paraguay-dnit-ruc`,
`mcp-eu-supervisory-guidance`.

> **Es un generador industrial de falsos positivos apuntado EXACTAMENTE a la pregunta que esta
> KB hace en cada plano** («¿existe un agente/MCP para este registro?»). Emite un MCP por fuente
> de datos pública del planeta, así que **aparecerá en todos los planos futuros de todas las
> industrias**, siempre con el nombre perfecto, 0 ★ y ~20 KB.
>
> **DETECTOR, tres campos gratis en la respuesta de búsqueda: (1) nº de repos del propietario,
> (2) `created_at` agrupado en un día, (3) `size` de 20-22 KB.** Extiende T159 del pase 31
> (`size` detectaba el repo *descrito y no commiteado*; ahora detecta el *generado en serie*) y
> es un orden de magnitud peor que la «granja de nombres cortos» del pase 31, que ocupaba el
> 42 % de **un** acrónimo: **esta no tiene techo.**
>
> **Segunda granja, micro:** `neoagentic-ship-it`, **6 repos creados en 48 h** (2026-02-10/11),
> todos de energía UK, 2-6 KB, 0 ★ — incluido `uk-epc-rating-checker` (MIT 1.072 B
> `dfbb327d2f8e`, 5 KB).
>
> ==> **La capa agéntica sobre el registro de certificados no es «uno»: es CERO. Y sólo se ve
> después de desmontar dos granjas.**

### Nota de licencias de este pase, de interés para toda la flota

**(1)** `Apache-2.0` **11.358 B `cfc7749b96f6`** (la hermana de un byte del canónico) **replica
en una segunda industria** vía `WattSutra-AI`, y en este mismo pase el control positivo
`apache/.github` devolvió el canónico **11.357 B `c71d239df917`**: las dos variantes medidas
lado a lado. **(2)** El cuerpo MIT normalizado de esta KB, **1.020 B `fe2a9817987f`**, se
confirma **14 de 14** sobre ficheros de este plano y las 14 contienen `in all copies` — con los
3 del pase 31 son **17 avistamientos en dos planos**. El pase 25 de *automotive* publicó
870/874 B con cuatro omitiendo `all`: ***no se declara refutado, se declara INCOMPARABLE — 146 B
de diferencia prueban que los filtros no quitan lo mismo. PUBLICAR EL FILTRO CON LA CONSTANTE.***
**(3)** Y por tanto el sha de licencia es detector de clones **sólo en bruto**: normalizado vale
`fe2a9817987f` para los 14 y no distingue nada.

### Huecos agénticos declarados de este pase

**CHINA: cero resultados** en la capa agéntica del plano; `建筑能效标识` no se alcanzó en
ninguna consulta y la leg china devolvió material de India. **Sexto pase consecutivo de la flota
con el mismo hueco de fuentes en chino/japonés/coreano.** **JAPÓN:** `BELS` da **0** repos.
**AUSTRALIA:** `NABERS` da 718 repos y **ninguno del plano** (ver `intel/trends.md`, homónimo).
**LATAM:** `calificacion energetica vivienda` **3 / 0 ★**, `etiqueta ENCE edificacao` **0 / 0**
— **cero absoluto, la consulta no devuelve nada**. **ÁFRICA: no se buscó.**


## 2026-12-04 — pase 31 (**la métrica central del plano tiene 18 implementaciones en una prueba técnica de empleo y CERO en producción**; y el acrónimo del plano está ocupado al 42 % por una granja de nombres)

**Lo nuevo de este pase, medido hoy.** La capa agéntica del plano del punto de recarga regulado es
**de tamaño dos**, las dos piezas **sin licencia**, y la segunda **no tiene ni un commit**:
`umutzbk/phantom-uptime` (sin licencia, 0★, 2026-10-10, EMEA/TR, 2 refs reales) y
`laporte-0/EV_Charging_RAG_Assistant` (sin licencia, 0★, 2026-04-17, EMEA/FR, **`size=0 KB`,
cero refs**). Detalle en `agents/top.md`.

**★★★ EL HALLAZGO DEL PASE, Y ES UNA CLASE DE RUIDO NUEVA PARA ESTA KB: LA PRUEBA TÉCNICA DE
EMPLEO COMO CONTAMINANTE DEL CORPUS.** La consulta por la métrica central del plano,
`charger uptime`, devuelve **32 repositorios**. **18 de los 32 (56 %) son la MISMA prueba técnica
de contratación** — el *coding challenge* «charger uptime» de la empresa Electric Era — subida por
18 candidatos distintos, con nombres como `coding-challenge-charger-uptime`,
`electric-era-charger-uptime` y `coding-challenge-charger-uptime-main`:

| Cohorte en `charger uptime` (32 indexados) | n | Qué es |
|---|---|---|
| Prueba técnica de Electric Era (nombre o descripción lo dicen) | **18** | El mismo enunciado resuelto 18 veces |
| Homónimo de dominio equivocado (`charger` = cargador de móvil) | **2** | Monitor de batería de Termux; informe Telegram de un ESP8266 |
| `size=0 KB` (sin commits) | **2** | — |
| Señal real del plano | **≤ 10** | Y de esos, ninguno produce el artefacto regulado |

**Por qué importa y no es anécdota:** el enunciado de esa prueba es *«calcula el uptime de una
estación a partir de informes de disponibilidad»*, que es **literalmente el deber regulatorio**
de 23 CFR 680. Es decir: **el único sitio donde el cálculo del plano está implementado dieciocho
veces es una entrevista de trabajo, y en el mundo regulado hay cero productores.** Un censo que
ordene `charger uptime` por estrellas o por recencia leerá 18 copias de un ejercicio como «la
comunidad del plano».

**EL CERO DE PRODUCTORES, MEDIDO EN CINCO CONSULTAS Y NO INFERIDO.** Ningún repositorio abierto
emite el expediente que el regulador pide:

| Consulta | `total_count` |
|---|---|
| `23 CFR 680` | **0** |
| `charger uptime exclusion outage` | **0** |
| `AFIR compliance report` | **0** |
| `uptime excluded downtime EV` | **0** |
| `NEVI reporting` | 3 → **2 son substring** (`sales-nevigator-dashborad`, `IMF_St_Kitts_Nevis_Analysis`); **el único real** (`jaksanders/NEVI-self-reporting-gap`, 0★, sin licencia) **ANALIZA la brecha de reporte, no la produce** |

**La parte difícil no es el porcentaje: son las EXCLUSIONES.** 23 CFR 680 exige >97 % de uptime
**por puerto**, calculado mensualmente sobre los doce meses previos, y permite descontar cortes
de red, vandalismo y mantenimiento programado. **Lo que no existe en abierto es el libro de
exclusiones con su prueba** — que es justo donde se decide si el número cumple o no.

**SEGUNDO HALLAZGO DE MÉTODO: LA GRANJA DE NOMBRES CORTOS, Y REFINA LA REGLA `topic:` DEL PASE 24
DE automotive EN VEZ DE REPETIRLA.** Aquella regla decía: usa `topic:` cuando la etiqueta es un
**acrónimo de dominio**, desconfía cuando es una **palabra común con homónimo técnico**. Este pase
encuentra un **tercer modo de fallo, que le cae encima al caso «acrónimo» que la regla declaraba
seguro**: un acrónimo **corto** (≤4 caracteres) es *terreno de okupación de nombres*.

| Canal | total | Repos de granja | % |
|---|---|---|---|
| `ocmf` (acrónimo desnudo, texto libre) | 33 | **14** | **42 %** |
| `open charge metering format` (nombre desplegado) | 9 | **0** | **0 %** |
| `topic:ocmf` | 6 | **0** | **0 %** |
| `topic:eichrecht` | 12 | **0** | 0 % |
| `topic:ocpp` | 322 | **0** | 0 % |

La firma de la granja es un **triple**, y ni las estrellas ni el tamaño la detectan sola: nombre
`ocmf` + 1-4 letras aleatorias (`ocmfc`, `ocmfj`, `ocmfo`, `ocmft`, `ocmfh`, `ocmfqg`, `ocmfee`,
`ocmfyr`, `ocmfbj`, `ocmfkx`, `ocmfvusd`), **propietario desechable**, y descripción **exactamente
`content`** en 6 de los 14. **No están vacíos: cargan entre 1,6 MB y 8,6 MB** — GitHub usado como
almacenamiento, indexado bajo el acrónimo del plano. Creados todos entre 2026-06 y 2026-10.
**Formulación para la flota: para un acrónimo de ≤4 caracteres, no uses el texto libre; usa
`topic:<acrónimo>` o el nombre desplegado, que miden 0 % de granja.**

**TERCER HALLAZGO: `AFIR` ERA UN SUBSTRING DENTRO DE ESTA PROPIA KB, Y CASI FABRICA UN FALSO
«YA CUBIERTO».** El censo de ancla con `grep -ri afir` dio **91 aciertos** en los ficheros de
energy-kb, lo que habría declarado el plano «ya cubierto» y lo habría descartado. Con `-w`:
**0**. Los 91 eran castellano — `afirmación` ×27, `afirmar` ×19, `afirma` ×16, `afirmaciones` ×6,
`afirmado` ×5, `afirmó` ×4, `afirmaba` ×4, `afirmarlo` ×2, `afirmadas` ×2, `afirmarse` ×1.
Lo mismo con `NEVI` (raw 1 / word 0). **REGLA: el censo de ancla de una KB escrita en castellano
se corre SIEMPRE con `-w`; un acrónimo de 3-5 letras tiene alta probabilidad de vivir dentro de
una conjugación española.** Es el primer caso en que el instrumento de *autodefensa* de la KB
—el censo que evita revender un plano— es el que falla, y falla hacia **descartar lo virgen**.

## 2026-12-04 — pase 30 (el plano del certificado de atributo energético: **la capa agéntica son dos repos y el único permisivo es 1 de un catálogo MIT de 274**; y el acrónimo central del plano, `I-REC`, devuelve 44.034 repos de widgets Android)

**Lo nuevo de este pase, medido hoy.** La capa agéntica del plano existe y es **de tamaño dos**:
`trantienit2015/agentic-star-renewable-energy-certificate-evidence-brief-agent` (**MIT**, 0★,
commit 2026-09-28, APAC) y `karyacik12/ecoenergy-agent` (**sin licencia**, 1★, 2025-08-14, EMEA),
y el segundo **es sólo un README de 22 KB** cuyo único commit se titula `Create README.md`. Se
publican dos filas porque hay dos agentes, y se dice que son dos.

**El hallazgo agéntico del pase, y es una advertencia de método, no un repo.** El único agente
permisivo del plano pertenece a un propietario con **274 repositorios, todos `agentic-star-*`,
todos MIT, todos 0★**, uno por caso de uso y por industria — desde compras farmacéuticas hasta
gobernanza de prompts para la FSA japonesa. Su README se autoclasifica **«ENE-C2-064 · Cat 2 ·
Industry: ENE»**. El código es real y bien estructurado (lo verifiqué en el árbol: nodos de
validación, extracción, reconciliación y render, con `tests/` y `docs/03_test_spec.md`) y acierta
los tres modos de fallo que el regulador persigue: `duplicate` (doble conteo), `period_mismatch`
(correlación temporal) e `id_mismatch` (identidad del dispositivo). Pero **0★ y un commit no son
validación, y una cuota de «mínimo 5 agentes» se puede rellenar entera desde este único
propietario en las doce industrias de la flota.** Es el **catálogo de agentes fabricado en serie**,
una clase nueva para esta KB: *la capa agéntica existe como entrada de catálogo, no como
ecosistema*.

**Cuatro homónimos en un solo plano, todos sobre su vocabulario propio — récord de la flota.** El
plano se nombra con siglas y **todas están tomadas**:

| Consulta | Total | Qué devuelve de verdad |
|---|---|---|
| `"I-REC" in:name,description,readme` | **44.034** | `IDCardRecognition` (1.716★), `idev-recipes` (2.887★), `IndexableRecyclerView` (1.316★), `InboxRecyclerView` (1.958★), `IQAudioRecorderController` (630★). **Los ocho primeros son widgets Android y grabadoras de audio** |
| `"EECS" OR "Association of Issuing Bodies"` | **37.858** | `firrtl`, `cs-video-courses` (85.117★), `rocket-chip`, `chipyard`, `eecs489`. **EECS en GitHub es el DEPARTAMENTO de Electrical Engineering and Computer Science** |
| `energytag in:name,description,readme` | 29 | Mayoritariamente limpio, pero incluye **`energytaggerdj-updates`: el feed de actualizaciones de un software de DJ** |
| `"green proofs"` (el sucesor de Origin) | **369** | `nanobrew` (1.169★, gestor de paquetes de macOS), `redproof` (guardrails), `red-green-proof` (depuración), `ushell-skill` (Unreal Engine) |

**Las consultas que SÍ funcionan en este plano son las frases de varias palabras**, no las siglas:
`"granular certificate"` (52, limpio), `"energy attribute certificate"` (58, limpio),
`"guarantee of origin"` (116, limpio). **REGLA: en un plano con vocabulario de siglas, la sonda de
control tiene que ser la FRASE, y hay que muestrear los aciertos siempre.** Serie de la flota:
retail 23 (`tenan`→multi-tenant), enterprise 35 (`egress`→red), enterprise 36 (`GloBE`→el icono),
energy 29 (`CCS`→*Claude Code Stats*), **energy 30 (`I-REC`→RecyclerView, y van cuatro siglas en
un mismo plano)**.

**Capa MCP: cero, y eso contradice a T3 de esta propia KB.**
`MCP certificate energy renewable` → **0**. Esta KB tiene registrado en T3 que «MCP se volvió el
protocolo de integración de la ingeniería energética»; **al plano del certificado no llegó**.
También cero: `scope 2 market-based agent LLM` → **0** y `RE100 CDP scope2 reporting` → **0**, es
decir, **ni el cálculo de Alcance 2 ni el reporte corporativo que consume el certificado tienen
tooling abierto**.

## 2026-12-03 — pase 29 (el plano del almacenamiento geológico de CO2: **la capa agéntica es cero medido con seis consultas**, y el acrónimo del plano en GitHub es *Claude Code Stats*)

**Lo nuevo de esta semana en el plano, medido hoy.** Cuatro repos del plano
tienen push de HOY o de los últimos treinta días, y eso es lo único que se mueve:

| Repo | ★ | Licencia | Push | Movimiento |
| --- | ---: | --- | --- | --- |
| [sintefmath/JutulDarcy.jl](https://github.com/sintefmath/JutulDarcy.jl) | 171 | MIT | 2026-12-03 | Push hoy; es el único simulador de CO2 permisivo, institucional y vivo |
| [sintefmath/Jutul.jl](https://github.com/sintefmath/Jutul.jl) | 80 | MIT | 2026-12-03 | Push hoy, en paralelo con el anterior |
| [davidSVN/mrv_lab](https://github.com/davidSVN/mrv_lab) | 0 | MIT | 2026-12-03 | Push hoy y 0★: la capa MRV abierta es una persona |
| [ImperialCollegeLondon/CO2BLOCK](https://github.com/ImperialCollegeLondon/CO2BLOCK) | 2 | Unlicense | 2026-12-01 | Cribado de capacidad; dominio público |
| [sintefmath/PyJutulDarcy](https://github.com/sintefmath/PyJutulDarcy) | 35 | MIT | 2026-11-01 | El enlace Python, que es la vía de adopción real |
| [Quinn-777/ccs-seismicity-screener](https://github.com/Quinn-777/ccs-seismicity-screener) | 0 | sin licencia | 2026-10-28 | Sismicidad inducida; nuevo y sin conceder nada |
| [Erdi88/co2-storage-spe11b-opm](https://github.com/Erdi88/co2-storage-spe11b-opm) | 0 | sin licencia | 2026-10-26 | Caso SPE11-B sobre OPM; sin licencia |

★ **UN RENOMBRE DETECTADO POR BYTES, PORQUE EL HTML DE GITHUB ESTÁ A 403 DESDE
ESTA RED.** `sintefmath/JutulDarcy` (sin `.jl`) está **VIVO** en `ls-remote` pero
devuelve **422** en `search/repositories`; el slug canónico es
`sintefmath/JutulDarcy.jl` (171★). No pude leer la cabecera `Location` del
redirect — `curl -sI https://github.com/...` devuelve **403 Forbidden** a través
del proxy — así que lo probé por CONTENIDO: el `LICENSE` servido en `raw` bajo
AMBOS slugs es **byte-idéntico, 1.102 B, sha256 `8bde561e7505`**. Mismo fichero,
misma ruta, dos nombres ⇒ **es un redirect, no dos repos**.
**REGLA REFINADA, Y ES MÁS FINA QUE «UN 422 NO ES UN CERTIFICADO DE DEFUNCIÓN»
(retail p23): `ls-remote` VIVO + `search` 422 + contenido idéntico = UN RENOMBRE.**
Tercer renombre de esta KB tras `WISDEM`→`NLRWindSystems` (p23) y el índice
muerto de p28: el renombre mata el índice de búsqueda y NO mata las URLs.

**Lo que NO se mueve, y es el dato:** la capa agéntica. Seis consultas ancladas,
cuatro con `total_count` **literalmente 0** (`carbon capture agent LLM`,
`MCP server subsurface reservoir`, `geologic storage machine learning agent`,
`reservoir simulation copilot agent`). La que parece dar fruto, `CCS LLM agent`,
da 8 resultados y **ninguno es captura de carbono**: `majiayu000/ccstats` (14★,
MIT) cuenta tokens de Claude Code. Publicar ese 8 como señal del plano habría
sido el error; hay que leer los ocho.

## 2026-12-02 — pase 28 (el plano del hogar protegido: **la capa agéntica de cobro son 96 repos y los seis primeros están sin licencia**; y el agente que protege no existe en ninguna región)

**Qué es nuevo esta semana en la capa agéntica de este plano.** El plano es la desconexión del
suministro por impago y el deber de no cortar a un hogar protegido.

- **Lo único permisivo y vivo:** [`veris-ai/rory-agent`](https://github.com/veris-ai/rory-agent)
  **MIT** (1.080 B `9c42d821ba8d`), 8 ★, push **2026-12-01** — agente de voz de facturación de
  utility del benchmark VAmoS. Es el punto de partida permisivo del plano, y tiene 8 estrellas.
- **El más ambicioso y el más inutilizable:**
  [`Papa-13/energy-poverty-detection-ml`](https://github.com/Papa-13/energy-poverty-detection-ml)
  — detección de pobreza energética sobre **167 M de observaciones de contador**, 0 ★,
  **sin licencia en los tres canales**.
- **El dato estructural del pase:** `"debt collection" agent` → **96 repos**, y los **seis**
  primeros por estrellas **sin licencia** (`lending-recovery-agent`, `AgenticDebtCollection`,
  `recoup-ai`, `aivox-debtcollect-voice-ai-agent`, …). Varios se anuncian como
  «FDCPA-compliant» y «compliance-guarded» **sin concesión de uso alguna**.
- **APAC aporta el agente de auto-desconexión sin llamarlo así:**
  [`m4hi2/PrepaidMeterAlert`](https://github.com/m4hi2/PrepaidMeterAlert) **MIT** (1.078 B
  `2a2e5361fe59`), 32 ★ — avisa del saldo del prepago en Bangladesh. Es el agente más estrellado
  del plano entero, y es un bot de Telegram.
- **LATAM aporta el único mapa permisivo del incumplimiento:**
  [`diegocornelio/mapa-pobreza-energetica`](https://github.com/diegocornelio/mapa-pobreza-energetica)
  **MIT** (1.061 B `8c3811b24248`) — **10,4 M de familias con derecho a Tarifa Social que no la
  reciben**.

**Hueco agéntico declarado y medido:** no existe en ninguna región un agente que ejecute el
**procedimiento previo al corte** (los 10 intentos de contacto y la visita de bienestar que
exige Ofgem, el plan de pagos que exige el § 19 EnWG alemán, el aviso de la moratoria
estacional estadounidense). Se buscó con `agent utility customer service energy bill`
(**0 resultados**), `"energy assistance"` (18 repos, el mejor 3 ★ sin licencia),
`"vulnerable customer"` (29 repos, **todos de fraude bancario**). El agente que cobra existe
y es inlicenciable; **el agente que protege no existe**.

## 2026-12-01 — pase 27 (el plano del desvío y la liquidación del balance: la capa agéntica **existe, es UN repo y es una tesis de grado**; y el homónimo del plano es `imbalance`, que en GitHub significa *clases desbalanceadas*)

**Plano:** el desvío y su liquidación — quién paga por estar fuera de balance, los productos de
reserva que lo corrigen (FCR / aFRR / mFRR), la aritmética de liquidación y el artefacto que
publica el regulador.

**Virgen por censo de ancla ANTES de buscar**, sobre 22.345 líneas, y **en los dos idiomas**
porque el pase 26 dejó dicho que censar sólo en inglés vende silencio como cobertura:
`imbalance` 0, `balancing` 0, `aFRR` 0, `mFRR` 0, `FCR` 0, `PICASSO` 0, `reserve market` 0,
`deviation settlement` 0, `ancillary service` 0, `merit order` 0, `bid curve` 0, `FTR` 0,
`congestion revenue` 0, `capacity market` 0, `LMP` 0, `ETRM` 0, `intraday` 0, `hedge` 0,
`balance responsible` 0, `PLD` 0 — y en castellano: `desvío` 1, `casación` 0,
`reserva secundaria` 0, `banda de regulación` 0, `mercado de ajuste` 0, `desvio` 0.

**Lo que NO era virgen se declara en vez de revenderlo:** `OCPP` 146, `oemof` 106, `PowSyBl` 167,
`Volttron` 134, `openleadr` 93, `OpenSTEF` 76, `FlexMeasures` 66, `CCEE` 12, `liquidación` 12,
`day-ahead` 20, `unit commitment` 7, `OperatorFabric` 43, `BESS` 47 (estricto).

### DOS TRAMPAS DE SUBCADENA CAZADAS EN EL PRIMER CENSO, y una de ellas se ríe de sí misma

| Ancla | Censo ingenuo | Con `\b` | Qué era |
|---|---|---|---|
| `MARI` | **137** | **0** | `pri`**`mari`**`a`, `secu`**`ndari`**`a`, `MariaDB` — la plataforma mFRR europea no estaba mencionada ni una vez |
| `DSM` | **70** | **1** | `open`**`dsm`**``, `` `dsmr` `` — y **el único hit estricto es la propia nota de esta KB sobre esta misma trampa** (`repos/foundations.md:2037`) |
| `AMI` | **759** | **8** | `ca`**`mi`**`no`, `exa`**`mi`**`na` |
| `CIS` | **291** | — | `de`**`cis`**`ión`, `pre`**`cis`**`ión` |

**Tercera KB consecutiva en la que el censo ingenuo mentiría, y segunda en la que el único hit
real de la trampa es el aviso que dejó un pase anterior** (en automotive fue `ELD`, aquí `DSM`).

### La capa agéntica: existe, es **un** repo y hay que decir lo que es

| Repo | Licencia (byte-read) | ★ | Push | Qué es |
|---|---|---|---|---|
| [phomarkon/heimdall-src](https://github.com/phomarkon/heimdall-src) | **Apache-2.0** (11.367 B `39d6195b9787`, **apéndice RELLENADO**: *Copyright 2026 Phongsakon Konrad and Tim Lukas Adam*) | 1 | 2026-11-04 | *Verifier-guarded LLM-agent society* para el mercado mFRR nórdico de **15 minutos** post-2025. **Tesis de grado (BSc), SDU Sønderborg con Danfoss A/S** |

Es el **único** hit en plano de `balancing market agent LLM` (`total=2`; el otro es un bot de
Solana). **Se caracteriza honestamente: 1 ★, artefacto de tesis, no producción.** Pero su
arquitectura es la correcta y coincide con la frontera a la que esta flota viene convergiendo
desde el pase 19 de education: un **verificador que CUSTODIA a los agentes**, no un agente que
decide solo.

**Ceros medidos (no silencio):** `settlement agent LLM energy` **0**, `BRP agent LLM` **0**,
`reserve bidding LLM agent` **0**, `CCEE MCP` **0**, `DSM agent LLM india power` **0**.

### EL HOMÓNIMO DEL PLANO, y `\b` NO lo filtra

| Consulta | `total` | Qué devuelve de verdad |
|---|---|---|
| `imbalance agent LLM` | 16 | **clases desbalanceadas** en ML: `AgMA-Difff` (retinopatía diabética), `Equilibra` (SMOTE), `AutoDS` |
| `balancing copilot` | 73 | *load balancers*, copilotos de flujo de caja, cupos de API |
| `flexibility MCP server` | 109 | la palabra **«flexible»**: `fetch-mcp` (835 ★), clientes de correo |

**`imbalance` en GitHub significa *desbalance de clases*, no desvío de balance.** No es accidente
de subcadena como el `MARI` de arriba — `\b imbalance \b` lo deja pasar igual — es **colisión de
sentido entre dos disciplinas**, de la misma familia que el *fleet → observabilidad de agentes* que
cazó el pase 19 de automotive. **Sólo se filtra leyendo la descripción.**

### La capa MCP sí está apareciendo, y es permisiva — pero es de North America, no del plano EMEA

| Repo | Licencia (byte-read) | ★ | Push | Qué expone | Región |
|---|---|---|---|---|---|
| [kardashev-lab/kardashev-mcp](https://github.com/kardashev-lab/kardashev-mcp) | **MIT** (1.071 B `84d0d31b6f22`) | 0 | 2026-09-15 | Datos de red EEUU: **LMP**, carbono, carga, **colas**, **grandes cargas de ERCOT**, pronóstico de *spread* RT−DA. Sin API key | North America |
| [inframaporg/mcp](https://github.com/inframaporg/mcp) | **MIT** (1.065 B `ceb184d5378f`) | 0 | 2026-11-11 | Centrales EEUU, **precios de nodo de ISO**, generación, propiedad, emisiones | North America |
| [WattlasIO/wattlas-mcp](https://github.com/WattlasIO/wattlas-mcp) | **MIT** (1.064 B `77fbdeb89f69`) | 0 | 2026-11-28 | Proyectos de datacenter EEUU, **moratorias locales**, mercados de potencia, expedientes citados | North America |
| [Zero-Commodities/entsoe-mcp](https://github.com/Zero-Commodities/entsoe-mcp) | **MIT** (1.073 B `18219ffa96dc`) | 0 | 2026-11-16 | MCP remoto de datos de mercado europeo: precios, carga, generación, flujos, **balance**, indisponibilidades | EMEA |
| [sbudai/entsoeapi.mcp](https://github.com/sbudai/entsoeapi.mcp) | **MIT** — y **la etiqueta de la API dice `NOASSERTION`**: ver el hallazgo central | 1 | 2026-11-26 | MCP de la ENTSO-E Transparency Platform | EMEA |
| [UliRCS/mastr-mcp-server](https://github.com/UliRCS/mastr-mcp-server) | **MIT** (1.073 B `052ae1fa5108`, `br=master`) | 6 | 2026-04-15 | **Marktstammdatenregister** (registro de mercado de la Bundesnetzagentur) | EMEA |
| [datons/agent-plugins](https://github.com/datons/agent-plugins) | **MIT** (1.063 B `315e1f02f213`) | 1 | 2026-10-21 | *Plugins* de agente (Claude Code, Copilot Chat) para **ESIOS** ibérico + legislación ES/IT/**Chile**; empaqueta MCP + *skills* en castellano | EMEA (+LATAM) |

**Nota de honestidad:** `azmartone67/dchub-mcp-server` **ya estaba catalogado** (pases anteriores)
y no se re-vende aquí; sólo se registra que sigue vivo (push 2026-12-01).

**`datons/agent-plugins` es el primer artefacto agéntico de esta KB que trae *skills* en
castellano de fábrica** y cuyo alcance declarado cruza EMEA y LATAM (legislación chilena).

## 2026-12-01 — pase 26 (el plano de la continuidad del suministro: **la capa agéntica es cero y esta vez el cero está medido con cinco consultas**; y el acrónimo central del plano es un **apellido**)

**Plano:** continuidad del suministro — el indicador de interrupción (SAIDI/SAIFI/CAIDI/MAIFI,
CI/CML, DEC/FEC), la restauración (FLISR) y la penalización regulatoria.

**Virgen por censo de ancla ANTES de buscar**, sobre 21.567 líneas: `SAIDI` 0, `SAIFI` 0,
`CAIDI` 0, `MAIFI` 0, `IEEE 1366` 0, `CEMI` 0, `FEC` 0, `EN 50160` 0, `FLISR` 0,
`continuity of supply` 0, `reliability index` 0, `fault location` 0, `outage management` 0,
`OMS` 0, `incentive regulation` 0, `interruption` 0, `ARERA` 0, `mutual aid` 0,
`vegetation management` 0, `relay` 0, `storm` 0, `harmonic` 0 — y en castellano, porque **esta KB
se escribe en castellano y censar sólo en inglés habría vendido silencio como cobertura**:
`interrupción` 0, `restauración` 0, `restablecimiento` 0, `cuadrilla` 0, `relé` 0, `tormenta` 0,
`apagón` 0, `calidad de servicio` 0, `localización de falla` 0, `poda` 0.

**Lo que NO era virgen se declara en vez de revenderlo:** `SCADA` 87, `OpenDSS` 96,
`pandapower` 64, `CIM` 394, `CGMES` 101, `Sienna` 100, `OpenADR` 69, `ANEEL` 46,
`IEC 61850` 32, `IEEE 2030.5` 32, `NERC CIP` 31, `Battelle` 27, `PRAS` 17, `DERMS` 14,
`Ofgem` 7, `ADMS` 6. **`PRAS` y el renombre `NREL → NatLabRockies` ya estaban catalogados
(pase 20 los trajo), así que no se re-venden aquí.**

### La capa agéntica: cero, y medido

| Consulta | `total_count` | Lo que devuelve |
|---|---|---|
| `grid operator copilot LLM` | **0** | — |
| `utility outage chatbot agent` | **0** | — |
| `outage agent LLM utility` | **1** | [`HusamJaafreh/electric_company_case_resolution_agent`](https://github.com/HusamJaafreh/electric_company_case_resolution_agent) **MIT** (1.069 B `f81958b4448e`), 0 ★, push 2026-11-01 — agente de **atención al cliente** (facturación), no de continuidad |
| `power distribution agent MCP` | **4** | ninguno del plano — ver colisión abajo |
| `MCP server electricity grid` | **5** | **todos domésticos//carbono**: `emission-factors-mcp` MIT, `energy-grid-mcp-server` MIT, `gridhub-mcp` MIT, `spotvahti-ai` MIT, `lowtide` MIT («pregúntale a Alexa cuándo poner el lavaplatos») |

**Confirma el hallazgo del pase 20 en un plano nuevo:** los MCP de energía que existen siguen
siendo **todos de consumo doméstico y de intensidad de carbono**. Ninguno habla con un OMS,
un ADMS ni un registro de interrupciones. El único repo con «agente» + «utility» del plano
resuelve *tickets de facturación*.

### La trampa del pase: el acrónimo del plano es un **apellido**

`SAIDI` devuelve **`total_count` = 2.194** y `SAIFI` **1.839** en la API de búsqueda de GitHub.
**Ninguno de los dos es un ecosistema.** Son los apellidos *Saidi* y *Saifi*: diccionarios de
pentesting en chino, forks de Reddit, conversores DDS→PNG, carpetas de deberes. Del top-8 por
estrellas de las dos consultas, **un (1)** repo es del plano:
[`Top-Dog/SAIDI-SAIFI-Calculator`](https://github.com/Top-Dog/SAIDI-SAIFI-Calculator) — 3 ★,
push **2018-03-05**, y **sin archivo de licencia** (9 nombres × 4 ramas).

> **Regla:** un `total_count` alto **no es una medida de oferta**. Leer 4.033 resultados como
> «campo rico» habría sido el error más grande de esta KB; el campo real tiene **un** repo y
> está sin licencia desde 2018. Es la tercera clase de falso positivo de la flota después de la
> trampa de subcadena (`ELD`/`MES`, automotive) y la apropiación de metáfora (`fleet`→agentes).
> Esta es nueva: **homonimia con nombres de persona**, y `\b` no la filtra porque el token es
> idéntico.

### Segunda trampa, y es de la familia de 2026: `distribution` tiene **tres** sentidos

- `distribution reliability` → **410** repos, y la primera página entera es **desplazamiento de
  distribución en ML** (`dataset-shift-detector`, `GhostForecast` «forecast reliability under
  controlled distribution shifts`, `ShiftLens`). *Distribution* estadística, no eléctrica.
- `power distribution agent MCP` → un **escáner de cumplimiento de licencias** (`SiteWarming/Comply`)
  y un agente de **medios del sudeste asiático** (`SlateGate`). *Distribution* de contenido.
- El sentido eléctrico sólo aparece con el acrónimo de **función**: `FLISR`.

### Lo que sí existe: `FLISR`, 20 repos, y **vivos**

`FLISR` devuelve **`total_count` = 20** — el número más pequeño del pase y **el único campo
100 % on-topic**. Dos empujados **hoy** (2026-12-01).

| Repo | Licencia (byte-read) | ★ | push |
|---|---|---|---|
| [`PVKonovalov/flisr`](https://github.com/PVKonovalov/flisr) | **MIT** (1.071 B `94a65b72fd82`, Pavel Konovalov) | 4 | 2026-06-09 |
| [`adamslab-ub/Real-Time-Outage-Management-Active-DNR-GRL`](https://github.com/adamslab-ub/Real-Time-Outage-Management-Active-DNR-GRL) | **MIT** (1.065 B `a54b678f298f`, ADAMS Lab) | 29 | 2024-05-14 |
| [`chenyi6758-source/flisr`](https://github.com/chenyi6758-source/flisr) | **BSD-3-Clause** (1.520 B `2537a1ebce8d`) | 0 | 2026-11-19 |
| [`chau1912550/self-healing-feeder`](https://github.com/chau1912550/self-healing-feeder) | **MIT** (1.067 B `563074e22bbd`) | 0 | **2026-12-01** |
| [`kylejones200/outage-prediction-…-storm-driven-outage-risk-prediction-and-long-term`](https://github.com/kylejones200/outage-prediction-and-reliability-analytics-storm-driven-outage-risk-prediction-and-long-term) | **MIT** (1.066 B `d46385467896`) | 0 | 2026-11-28 |
| [`Connor090/flisr-sim`](https://github.com/Connor090/flisr-sim) | **sin archivo** (9 × 4) | 1 | 2026-11-08 |

**Pero la madurez es la de un trabajo de curso, no de un entregable:** de los 20, la mediana de
estrellas es **0** y el más estrellado del campo propiamente FLISR tiene **4**. `sort=stars` sola
habría enterrado la capa viva (lección del pase 19 de automotive): los cuatro repos de noviembre
y diciembre aparecen sólo con `sort=updated`.

### La frontera que este plano **no** cruza

`NERC` trata a la IA como **soporte a la decisión, no como controlador autónomo de red**
(Deloitte, *power and utilities outlook*, secundario). El plano de la continuidad es
**conmutación en una red energizada**: la frontera de la flota («el agente calcula, arma y
recomienda; el humano responsable emite») aquí no es una preferencia de gobernanza, es la
diferencia entre un informe y una maniobra. Ninguna receta de este pase cierra un interruptor.

## 2026-11-30 — pase 25 (la capa agéntica del plano de huella de carbono **existe, es de Tsinghua y la pieza agéntica es la única sin licencia**; y el cero que publiqué lo había fabricado mi propia consulta)

**Plano: ACV, huella de carbono de producto y reporte ESG.** Virgen por grep de control sobre el
corpus clonado antes de buscar: **41 de 44 términos en cero** (`Brightway` 0, `openLCA` 0,
`ecoinvent` 0, `CBAM` 0, `Scope 3` 0, `CSRD` 0, `PACT` 0, `EPD` 0…), y los 3 contadores no nulos
verificados uno por uno como contaminación.

🔴 **EL DATO QUE DECIDIÓ EL PLANO NO ESTÁ EN EL DOMINIO, ESTÁ EN LA PORTADA (T123): `ESG` aparece
UNA vez en 20.568 líneas, y el `README` de esta KB lleva 25 pases anunciando «ESG reporting
agents» en su propia descripción.** No era un plano olvidado: era **el plano prometido en la
portada y nunca inventariado**. Primera vez que el grep de control se corre contra la descripción
del propio repositorio. **Es la comprobación más barata que existe —un grep, cero red— y 24 pases
no la hicieron.** Trasladable tal cual a toda la flota: cada sustantivo del `README` es una
aserción de cobertura que nadie verificó.

**La capa agéntica: 9 artefactos reales, y el fuerte revierte T114 un pase después de publicarlo.**
`tiangong-lca` (Universidad de **Tsinghua**, Escuela de Medio Ambiente) son **21 repos, 17 con push
en los últimos 6 días**: `mcp` (**MIT** 1.063 B, 9★) es **el primer MCP de dominio ACV que esta KB
tabula**, y `foundry` (**MIT**, push 2026-11-30) hace producción y validación de inventario
asistida por IA, que es la tarea caro-manual del ACV. Región por **evidencia del artefacto**
(T104): `tsinghua.edu.cn`, `docs.tiangong.earth`, *Journal of Industrial Ecology* 2026.

🔴 **Y EL GRADIENTE DE LICENCIA CORRE POR CAPA FUNCIONAL, CON LA PIEZA AGÉNTICA DEL LADO CERRADO
(T128 — eje nuevo para esta KB):** MIT todo lo que **declara** el dato (`tidas-spec`,
`tidas-toolkit`, `tidas-sdks`, `data`, `pcr`) y todo lo que lo **usa** (`platform`, `cli`, `mcp`,
`foundry`); **sin licencia** todo lo que lo **calcula y gobierna** — `worker` (motor LCIA y
*solver*), `database` (esquema+RLS), `identity-center`, `release-workflows`, `web-portal` — **y
`agent-skills`**. La asimetría es **incómoda, no favorable**: el motor se reescribe (`brightway2-calc`
BSD-3 ya lo hace), pero `agent-skills` —7★, el más estrellado de los cinco cerrados— es justo la
pieza que convertiría esto en la respuesta agéntica del plano. **«4 de 5 capas son MIT» no dice
nada si la cerrada es la que se vende.** Las 5 ausencias con **dos oráculos**: 24 sondas de archivo
(3 ramas × 8 grafías) **más** `search/repositories` devolviendo `NOLIC`.

🔴 **EL CERO AGÉNTICO DE ESTE PLANO ERA FALSO Y LO FABRIQUÉ YO (T127 — quinta variante de cero
silencioso y la PRIMERA AUTOINFLIGIDA):** `LCA agent LLM life cycle assessment` → **0**;
`emission factor database open source` → **0**; y `tiangong-lca/mcp` existe con 9★ y su descripción
dice *«MCP server connecting AI agents to TianGong LCA database»*. La descripción tiene `agents` y
`LCA` pero no `LLM` ni `life cycle assessment`, y **el texto libre hace AND**. La propiedad
perversa: **cuantos más términos «precisos» añadí, más seguro era el cero.** Las cuatro variantes
anteriores (T91, T94, T103, T120) son defectos del índice; **ésta es del que escribe la consulta**,
y por eso ningún *workaround* del índice la corrige. La cadena que sí funcionó —`topic:` verboso →
un repo → `user:<dueño>`— está en la **Receta 82**.

**Agentes tabulados (9 filas reales, ninguna de ejemplo):** `tiangong-lca/mcp` MIT 9★ ·
`tiangong-lca/foundry` MIT · `tiangong-lca/agent-skills` **sin licencia** 7★ · `ccomb/volca`
Apache-2.0 11.357 B 12★ (motor con API+CLI+**MCP** en un artefacto, push 2026-11-30) ·
`vaquarkhan/esg-compliance-agent-skills` MIT 1.090 B · `Thomaszhou22/agent-carbon-tracker` MIT
1.068 B 8★ (**dirección inversa**: mide la huella *del agente*, no del producto) ·
`stevensu04/eco-router-mcp` MIT · `jessepcc/esg-agent-report` MIT (se registra, **no se propone**:
19 meses sin push) · `carbonstop/ccdb-mcp` **sin licencia**.

**Tercera aparición consecutiva de la *skill* como formato de distribución de dominio:** el pase 24
tabuló la primera (`PID-to-Knowledge-Graph`, 487★); aquí hay **dos** (`tiangong-lca/agent-skills`,
`vaquarkhan/esg-compliance-agent-skills`). **Ya es un formato, no una anécdota** — y conviene
sondearlo explícitamente, porque una *skill* no aparece buscando «framework» ni «library».

## 2026-11-30 — pase 24 (el dueño estaba inventariado y la capa no: **`equinor` 38 menciones en esta KB y `neqsim` 0**; y el agente más fuerte del plano es una *skill* de Claude con 487★)

**Plano: downstream y planta de proceso** (refino, petroquímica, flowsheet, termofísica). Virgen
por grep de control sobre el corpus clonado antes de buscar (16 términos en cero, ver
`agents/top.md`).

**Capa agéntica: 2 artefactos de dominio, 7 de 9 consultas en `total_count` 0.** El fuerte es
`ScottDuncanAI/PID-to-Knowledge-Graph` (**MIT 1.083 B, 487★, 108 forks, push 2026-11-26**), que
convierte P&ID en PDF escaneado a grafo de conocimiento y **se declara skill de Claude** — es la
primera vez que esta KB tabula un artefacto de dominio cuyo formato de distribución es una skill y
no una librería ni un servidor MCP. El otro es `wdh282002/dwsim-mcp` (GPL-3.0, **1★**, autor
único): existe, y por eso se registra, pero no es proponible como producto.

🔴 **HALLAZGO DE DESCUBRIMIENTO, Y ES LA SEGUNDA VEZ CONSECUTIVA DE LA MISMA FORMA:** el dueño
estaba held y **la capa no**. `equinor` aparece **38 veces** en esta KB (su tooling de subsuelo) y
`neqsim` **0**, siendo NeqSim la librería de equilibrio de fases y procesos **del mismo dueño**
(`equinor/neqsim` Apache-2.0 177★, `neqsim-python` 117★, `neqsim-matlab` 10★, los tres con push de
esta semana). El pase 23 encontró lo mismo un nivel más abajo: la institución corregida
(`NLRWindSystems`) pero la **sub-organización** ausente. **REGLA: que un dueño esté inventariado no
dice nada sobre si sus capas lo están. Medir el artefacto, no la organización.** `oemof` 96 /
`tespy` 14 es el mismo patrón en versión parcial.

**Lo nuevo de licencias en este pase está en `intel/trends.md` T114-T122.** Tres titulares:
**NOASSERTION fue falso 3 de 3 y los tres son institucionales** (IDAES = BSD-3 con preámbulo de
UC/LBNL + Sandia + CMU + WVU, 2.877 B; Cantera = BSD-3 de Caltech, 1.796 B; BioSTEAM = **NCSA**,
3.355 B) — lo que **confirma el discriminador de T102 en un cuarto plano**: el falso negativo vive
en repos institucionales **que sí tienen archivo**. **Familia nueva para esta KB: NCSA**
(University of Illinois/NCSA, permisiva, OSI). Y **colisión de banda de bytes**: la **Modelica
License 2** de `Metroscope-dev/metroscope-modeling-library` mide **12.104 B**, justo por encima de
la banda Apache medida aquí (**11.336-11.380 B**) — un clasificador por tolerancia de tamaño la
leería como Apache, **y ML2 no es permisiva**, así que el error cae del lado peligroso.

🔴 **DOS DEFECTOS DE MI PROPIO VERIFICADOR, LOS DOS FABRICAN UNA AUSENCIA DE LICENCIA:**
(a) `raw.githubusercontent.com` es **sensible a mayúsculas** y el fichero de Cantera se llama
`License.txt` — una lista de nombres candidatos en mayúsculas (`LICENSE`, `LICENSE.txt`,
`LICENSE.md`, `COPYING`) devolvió «sin licencia» para un repo de 894★ que la tiene.
(b) **Un `429 Too Many Requests` se leyó como ausencia**: `CalebBell/thermo` y `CalebBell/fluids`
dieron «sin archivo de licencia» en la primera vuelta porque el verificador sólo aceptaba `200` y
el 429 cayó en la rama de 404. **Es el hermano exacto del defecto del pase 21 (el GET por rango
devuelve 206, no 200).** REGLA: **404 y 429 son veredictos distintos y un verificador que los
mezcla produce falsos «sin licencia» en los repos más consultados**, que son justo los que más se
limitan por tasa.

**Cuarta variante de cero silencioso** (tras T91 renombre, T94 fork, T103 un 422): **el texto libre
con nombre de dueño devuelve `total=0`**. `CalebBell chemicals` → 0, mientras el repo existe con
**320★** y `topic:chemical-engineering` lo devuelve en primera página; `thermo chemical engineering
thermodynamics caleb bell` → 0; `open porous media reservoir simulator opm` → 0. **3 de 3. El
`topic:` encontró lo que el texto libre no.**

**QA de este pase:** 28 direcciones resueltas por `ls-remote` **después** de escribirlas, 0
muertas, **más un slug de control inexistente que salió DEAD** (el verificador se validó, no se
asumió). Licencia leída en bytes en los 27 repos tabulados.


## 2026-11-30 — pase 23 (un plano con **23 repos de ingeniería permisivos** y **un solo agente licenciable**: la asimetría más grande medida en esta KB)

**Plano: eólica marina y energía del mar.** El plano tiene una capa de ingeniería abundante,
madura y permisiva —23 repos, Apache/BSD/MIT, varios con push de esta semana— y **prácticamente
ninguna capa agéntica**.

**Lo que se buscó, dicho para que el silencio no se lea como cobertura:**
`offshore wind agent LLM in:name,description` → **`total_count` 0**, cero resultados.
`wind energy MCP server` → 3 repos, **ninguno con archivo de licencia**.
`marine operations weather window` → 2 repos, ninguno con licencia, uno es un PowerPoint educativo.
`topic:offshore-wind` + `topic:marine-energy` + `topic:wave-energy` → ningún agente.

| Agente | Repo | Licencia | Stars | Último push | Qué es |
|---|---|---|---|---|---|
| ocean-command | [TheAlphaOffshoreCode/ocean-command](https://github.com/TheAlphaOffshoreCode/ocean-command) | **MIT** | 1 | 2026-10-26 | Centro de mando de operaciones marinas con **ventanas meteorológicas respaldadas por evidencia**. Licencia MIT leída en bytes |

**Es una fila, y una fila es lo que hay.** No se rellena: las otras tres candidatas
(`1065979016-oss/aqwa-h00-mcp`, `umedpaliwal/windai-mcp`, `Abmstpha/WattWise`) están **vivas** y
**sin archivo de licencia** en ninguna rama probada, así que no son proponibles. Y `aqwa-h00-mcp`
tiene además el problema de fondo: es un servidor MCP **sobre Ansys AQWA**, que es propietario — el
agente sería abierto y el motor que invoca, no.

**La lectura, y es la oportunidad del plano:** esto es el inverso exacto del pase 22, donde la capa
agéntica *existía* y era inlicenciable 5 de 5. Aquí la capa agéntica **no existe**, mientras la
capa de física está resuelta y es de dominio permisivo. Para Globant eso es mejor noticia que lo
contrario: **no hay que desplazar a un incumbente agéntico, hay que ser el primero**, y la física
—que es lo caro y lo que no se improvisa— ya está escrita y licenciada para construir encima.
Ver T112 y las Recetas 76 y 77.

## 2026-11-29 — pase 22 (la capa agéntica del plano P2P **existe** y es **inlicenciable 5 de 5**: cuatro repos sin archivo de licencia y uno que su propio paper publica en una dirección que devuelve 422)

**Plano: comunidades energéticas y mercados locales P2P / de flexibilidad.** Elegido por grep de
control **antes** de buscar y **en español** (T88): 43 sondas, todas en cero literal (`P2P` 0,
`peer-to-peer` 0, `energy community` 0, `comunidad energética` 0, `clave de reparto` 0,
`flexibility market` 0, `aggregator` 0, `transactive` 0, `blockchain` 0).

### El hallazgo invierte siete pases de medición agéntica

Desde el pase 15 esta KB registró **«capa agéntica = 0»** en siete planos consecutivos, y la
inferencia que se estaba formando era que el sector no tiene agentes LLM. **En este plano es
falso.** Hay cinco artefactos de 2026 con LLM en el lazo —puja estratégica en subasta doble,
*fairness shaping* sobre MARL, workflow experto con LangGraph, arbitraje con 21 agentes MAPPO— y
**cero son utilizables**:

| Artefacto | Licencia | Cómo se midió |
|---|---|---|
| `ismail0T/Strategic_Bidding_P2P_Energy_Trading` | **ninguna** | `LICENSE`, `LICENSE.txt`, `LICENSE.md`, `COPYING` → 404 los cuatro; README 200; push 2026-08-12 |
| `jzk0806/P2P-llm-supplementary` | **ninguna** | los cuatro nombres 404; **README también 404**; push 2026-04-13 |
| `abhinandhan1234/MARL-P2P-Energy-Arbitrage` | **ninguna** | 404 ×4; push 2026-09-25 |
| `Hemanthreddy0408/decentralised-multi-agent-` | **ninguna** | 404 ×4; push 2026-10-06 |
| `SHRENIK000/fairmarket-rl-llmfairness-energy-markets` | — | **422 Validation Failed** en `search/repositories` y 404 en `raw`: la dirección del paper **no se abre** |

**La distinción que hay que llevarse:** «el plano tiene agentes» y «el plano tiene agentes
proponibles» son **dos mediciones**, y durante siete pases esta KB sólo hizo la primera. Un cero de
existencia se investiga; un cero de licencia se negocia o se reimplementa. Son trabajos distintos
y se cotizan distinto (T105).

### Y el `NOASSERTION` cambió de signo

En los dos planos previos `NOASSERTION` fue **falso 6 de 6** (archivos MIT canónicos que la API no
parseaba). Aquí fue **verdadero 4 de 4**. La causa separa limpiamente las dos poblaciones: el falso
negativo pertenece a repos **institucionales que sí tienen archivo**; el verdadero, a **suplementos
académicos individuales que no lo tienen**. El veredicto de la API no informa en ninguna dirección
—lo que informa es **si el archivo existe**, y eso se contesta con cuatro `curl` (T102).

> **Gap declarado:** `arxiv.org` sigue bloqueado por el proxy en esta sesión, así que los papers
> (2609.05462, 2507.14995, 2508.18610, 2609.01918) están **listados por buscador y no verificados
> a nivel de documento**. El estado de los repos **sí** se verificó, y es lo que decide la
> propuesta.

### Contraste con lo proponible

**HAMLET** ([tum-ens/HAMLET](https://github.com/tum-ens/HAMLET), **MIT**, 1.139 B, 28★, push
2026-10-11, TUM — Chair of Renewable and Sustainable Energy Systems) es el motor sobre el que esto
se reconstruye legalmente, y sucede a **lemlab** (GPL-3.0, descontinuado por su propio README,
push 2024-06-26). Recordar la trampa de categoría: HAMLET es *agent-based* (agentes económicos),
**no LLM**; es el simulador sobre el que el copiloto razona.

## 2026-11-29 — pase 21 (el cero agéntico del plano de acceso a la energía, y la trampa nueva es un **homónimo**: `minigrid` en GitHub es el gridworld de RL de Farama, no electrificación rural)

**Plano: acceso a la energía / electrificación geoespacial.** Cinco capas de software maduro y
permisivo (percepción remota, agrupamiento, motor de mínimo costo, demanda latente, publicación),
**ninguna capa agéntica.** Medido en cuatro consultas, no supuesto.

### Las cuatro consultas

| Consulta | Resultado | Qué devolvió |
|---|---|---|
| `agent electrification planning LLM` | **0** | nada |
| `energy access LLM agent africa` | **0** | nada |
| `geospatial agent LLM energy` | **0** | nada |
| `minigrid agent LLM` | >0 | los 5 resultados son **`MiniGrid` de Farama**, el entorno de RL: LLM4Teach, PPO guiado por LLM, GRPO. Cero de electrificación |

### La trampa de este pase es de **sentido**, no de ortografía

Las trampas anteriores de esta KB fueron de **subcadena** (`ONS` → c*ons*umo, 981 falsos;
`ACES` → repl*aces*; `LCA` → al*ca*nce, 83 falsos y los 83 confirmados falsos este pase). Esta es
distinta: `minigrid` está **completo y bien escrito**, y en GitHub denota otro dominio. No se
corrige inspeccionando las coincidencias —todas «coinciden»—, se corrige **cambiando el término**:
`mini-grid`, `off-grid`, `electrification`, `rural electrification`. Ver `intel/trends.md` **T97**.

### Lo adyacente que existe y **no** es del plano (cuatro trabajos de 2026, los cuatro sin verificar)

| Trabajo | Qué es | Por qué no cuenta |
|---|---|---|
| arXiv 2611.05911 — *Autonomous agents for electricity-system planning* | agentes en planificación de sistema | sistema interconectado, no acceso |
| arXiv 2607.18147 — tutorial de agentes en smart grids | documenta **GridMind** (LLM + OPF/contingencias) | GridMind ya está en esta KB; es transmisión |
| PESGM 2026-000354 | multi-agente LLM **con humano en el lazo**, 100 *feeders* reales | distribución establecida — pero **el patrón es el que se reusa** |
| TU Delft — contratos eléctricos con LLM | redacta estudios de ingeniería | contratos y atención a cliente |

> **Gap declarado:** `arxiv.org` **no es host permitido en esta sesión** (proxy:
> `connect_rejected / HTTP 403`; `export.arxiv.org` idem). Las cuatro referencias son
> **listadas por buscador, NO verificadas**. Pistas con identificador, no bibliografía.

### El cero con su falsador

**N-acceso-1.** No hay agente LLM open source sobre OnSSET / GEP / motor geoespacial de
electrificación a 2026-11-29. Se falsa con un repo de licencia leída que invoque el motor **como
herramienta** y exponga bucle agéntico o interfaz de lenguaje. Un notebook que llame a OnSSET no
lo falsa; un wrapper MCP sobre `gridfinder` sí.

**Forma del engagement, séptima vez: la plataforma se adopta, el agente se construye** — y acá con
el argumento más fuerte, porque el motor es MIT, la autoría es KTH + Banco Mundial y el compromiso
tiene fecha (Mission 300, 2026-06-16) y número.

## 2026-11-28 — pase 20 (ningún agente LLM toca la programación hidrotérmica: la consulta `agent hydropower reservoir LLM` devuelve cero y los MCP de energía que existen son todos domésticos)

**Plano: programación hidrotérmica bajo incertidumbre.** La capa de optimización está madura
(`SDDP.jl` 362★, `neuralhydrology` 598★, `PREP-SHOT` 586★, `Wflow.jl` 168★) y **la capa agéntica
encima no existe.** Esto se midió, no se supuso.

### Las cuatro consultas de la capa agéntica

| Consulta | `total_count` | Qué devolvió |
|---|---|---|
| `agent hydropower reservoir LLM` | **0** | nada |
| `julia JuMP LLM agent optimization model` | **0** | nada |
| `LLM agent power system optimization` | >0 | **ningún resultado es de sistemas de potencia**: generación de blogs, postulación a empleos, VMware, ruteo de flotas |
| `MCP server energy grid` | >0 | todos **MIT** y todos **domésticos / retail**, ninguno de operación de sistema |

La segunda fila es la importante: la consulta nombra el dominio y **el corpus no tiene el
dominio**, así que el buscador devuelve cualquier cosa con las palabras «agent» y «optimization».
Eso no es un hallazgo de agentes de potencia; es ruido con forma de hallazgo.

### Lo adyacente que sí existe y está verificado (MIT los cuatro, licencia leída en bytes)

| Pieza | Licencia | ★ | Push | Rama | Qué hace — y por qué **no** es del plano |
|---|---|---|---|---|---|
| [lubosstrejcek/victron-tcp](https://github.com/lubosstrejcek/victron-tcp) | MIT (1.070 B) | 7 | 2026-11-02 | `main` | MCP para equipos Victron GX: solar, batería, red en tiempo real. Es **un hogar**, no un parque |
| [azmartone67/dchub-mcp-server](https://github.com/azmartone67/dchub-mcp-server) | MIT (1.076 B) | 3 | 2026-11-28 | `main` | Orquestación de inteligencia para data centers y energía: dónde conseguir potencia |
| [kasathur/energyatit-mcp-server](https://github.com/kasathur/energyatit-mcp-server) | MIT (1.066 B) | 1 | 2026-02-14 | `main` | Despacha baterías y verifica carbono — el más cercano a operación, y sigue siendo detrás del medidor |
| [AiAgentKarl/energy-grid-mcp-server](https://github.com/AiAgentKarl/energy-grid-mcp-server) | MIT (1.067 B) | 0 | 2026-04-03 | `master` | Intensidad de CO2, mix de generación, precios |

**Ninguno de los cuatro es un agente de programación hidrotérmica y no se presenta como tal.**
Se listan porque definen la frontera: la capa agéntica de energía que el mercado abrió es la
**doméstica y de mercado spot**, con ticket bajo y riesgo bajo. La de operación de sistema, con
ticket alto y riesgo regulatorio, está vacía.

### El hueco, dicho como hueco y con condición de falsación

**Cero agentes LLM permisivos operan sobre una API de programación hidrotérmica.** Ni sobre
`SDDP.jl`, ni sobre `IARA.jl`, ni sobre `HydroPowerModels.jl`, ni sobre el ecosistema Sienna.
Tampoco hay un *MCP server* que exponga un modelo multietapa como herramienta.

**Predicción falsable (N-hidro-1):** hasta el cierre de 2027 no aparecerá un repo permisivo con
más de 100★ que exponga un modelo de programación hidrotérmica multietapa como herramienta
agéntica. Si aparece —y el candidato más probable es que lo publique **PSR, CCEE o LAMPS/PUC-Rio**,
porque son los únicos que tienen a la vez el modelo, el dato y el mandato de auditabilidad—
**táchese esta predicción** y revísese la lectura de T85 que este pase refuerza.

Esto fija la forma del *engagement* y es la misma conclusión que automotive alcanzó en el plano de
cockpit y education en el de depósito documental: **la plataforma se adopta, el agente se
construye.** La decisión de plataforma no es diferenciadora porque ya está tomada por el sector;
lo diferenciador es la capa que todavía nadie publicó.

## 2026-11-24 — pase 19 (el inventario estaba sesgado por *forja*, no por vocabulario: 0 de 618 direcciones en GitLab; y un veredicto `other` de la API no es un hallazgo de licencia en ninguna de las dos direcciones)

**Cuarto pase del día sobre `energy`** (los pases 16, 17 y 18 empujaron contenido hoy a las 03:56Z,
04:59Z y 06:01Z). El control remoto-contra-rotación se ejecutó primero, por **octava vez con
rédito**: `rotation.json` leía `next: 10` mientras `energy-kb` ya tenía **tres** *commits* del
2026-11-24, así que los tres pases anteriores empujaron contenido y **ninguno avanzó la rotación**.
Este pase avanza la rotación en el mismo turno que el *push* de contenido.

### Lo agéntico nuevo de la semana en esta capa

| Pieza | Licencia | ★ | Push | Novedad |
|-------|----------|---|------|---------|
| [AI4REALNET/grid2evaluate](https://github.com/AI4REALNET/grid2evaluate) | **MPL-2.0** | 0 | **2026-11-03** | Arnés de **evaluación** de agentes sobre `Grid2Op`. Lo que faltaba entre «tenemos un agente de red» y «podemos medirlo antes de proponerlo» |
| [AI4REALNET/distributed-rl-gnn](https://github.com/AI4REALNET/distributed-rl-gnn) | **MIT** | 0 | 2026-10-30 | RL distribuido con GNN sobre la topología. La licencia más permisiva de la organización |
| [AI4REALNET/XLLM](https://github.com/AI4REALNET/XLLM) | **MPL-2.0** | 1 | 2026-05-24 | La única pieza **LLM** de la familia AINETUS: acopla optimización con criterio del operador |
| [AI4REALNET/T2.3_explaining_action_alternatives](https://github.com/AI4REALNET/T2.3_explaining_action_alternatives) | **MPL-2.0** | 0 | 2026-02-20 | Explicabilidad de la maniobra propuesta: la mitad exigible por el regulador |
| [AI4REALNET/distributed_rl](https://github.com/AI4REALNET/distributed_rl) | **MPL-2.0** | 0 | 2026-04-14 | Entregable D2.2, Politecnico di Milano |

**El hallazgo agéntico del pase no es una pieza, es una proporción.** La organización `AI4REALNET`
tiene **16 repositorios y sólo 5 con licencia utilizable**: once no llevan fichero de licencia o
declaran `NOASSERTION`. En un consorcio financiado por la UE la licencia se aplica **por
repositorio-entregable, no por organización**, y «está en LF Energy» no convierte un repo de paquete
de trabajo en dependencia (**T87**). Ninguna de las cinco pasa de 1 estrella: son el **arnés y la
explicabilidad** de la pila `Grid2Op` + `ExpertOp4Grid` + `OperatorFabric` que esta KB ya tiene, no
su punto de partida.

### El cero agéntico de LATAM: era de forja, y sigue bloqueado por licencia

El pase 16 encontró que *«el cero agéntico de LATAM era del idioma»*. Este pase midió la otra
hipótesis —**que era de forja**— y la respuesta es **sí, y no sirve**. Fuera de GitHub hay
suministro de origen LATAM:

| Pieza | Forja | Veredicto de licencia | Estado |
|-------|-------|-----------------------|--------|
| [OpenREiD](https://sourceforge.net/projects/openreid/) | **SourceForge** | **Ninguna declarada** (`licenses: []` en la REST de SourceForge) | Activo: creado 2025-10-21, ficheros al 2026-10-05. Instituto de Energía Eléctrica, **UNSJ-CONICET, San Juan, Argentina**. *Plugin* QGIS para modelar y analizar redes de distribución sobre OpenDSS. **No proponible** |
| [openpy-dsse](https://pypi.org/project/openpy-dsse/) | **PyPI** | `License :: Other/Proprietary License`; el campo `license` contiene literalmente la cadena `"LICENSE"` | v0.1.4. Estimación de estado de red de distribución modelada en OpenDSS. **No proponible** |
| [jlara6/OpenPy-DSSE](https://github.com/jlara6/OpenPy-DSSE) | GitHub | `NOASSERTION` | 14 ★, *push* **2023-04-27**. Tres años y medio sin movimiento |

**La conclusión comercial no cambia; cambia la razón.** Durante varios pases esta KB registró
«cero repos agénticos de origen LATAM» como una medida de **ausencia de suministro**. Es más preciso
decir: hay suministro, está en SourceForge y PyPI, y está **bloqueado por licencia** — igual que
`idiap/pydhn`, bloqueado por licencia y no por calidad. Para un *engagement* LATAM el efecto
práctico es idéntico (no hay base sobre la que presupuestar), pero el camino de salida es otro: **es
una conversación con un instituto identificable —el IEE de la UNSJ-CONICET— sobre relicenciar, no un
desarrollo desde cero.** Eso es accionable; «no existe» no lo era.

### Advertencia de método que este pase se aplicó a sí mismo

Este pase empezó buscando huecos con vocabulario **inglés** (`district heating`, `carbon
accounting`, `subsurface`, `nuclear`) y produjo **cuatro falsos huecos**: los cuatro están cubiertos
en esta KB, que está escrita **en español** (`redes de calor de distrito`, `intensidad de carbono`,
`subsuelo`, `nuclear`). La KB ya clasificaba `idiap/pydhn` con más precisión que el buscador. El
pase 16 descubrió que los hallazgos tienen un sesgo de idioma; este pase descubre que **las
auditorías también lo tienen**, y es más peligroso, porque un falso hueco se publica como novedad.
Ver **T88**.

## 2026-11-24 — pase 18 (el cero agéntico de la capa meteorológica, medido con cuatro consultas; y el envoltorio MCP permisivo que no sanea una fuente restringida)

**Tercer pase del día.** El pase abrió la capa de modelo meteorológico completa
(`repos/foundations.md` §1–§5, **63 direcciones nuevas**) y la pregunta agéntica tiene una respuesta
clara y nueva: **en esta capa el componente físico está terminado y la orquestación no existe.**

### Novedades agénticas de la semana en esta capa

| Pieza | Licencia | ★ | Push | Novedad |
|-------|----------|---|------|---------|
| [weather-mcp/weather-mcp](https://github.com/weather-mcp/weather-mcp) | **MIT** | 58 | **2026-11-24** | *Push* del propio día del pase. 17 *tools*; el servidor MCP meteorológico más traccionado de 276 medidos |
| [cyanheads/open-meteo-mcp-server](https://github.com/cyanheads/open-meteo-mcp-server) | **Apache-2.0** | 14 | 2026-11-18 | Geocodificación, pronóstico global, clima histórico, marino y calidad de aire sobre `open-meteo` |
| [PredictionMarketTrader/openthomas](https://github.com/PredictionMarketTrader/openthomas) | **MIT** | 25 | 2026-09-12 | Agente de pronóstico **auto-mejorable** con P&L real en mercados de predicción |

### El cero, con forma

| Consulta | Total | Techo | Distribución tras el primero |
|----------|-------|-------|------------------------------|
| `agent weather forecasting llm` | 69 | **25 ★** | 5 · 4 · 4 · 2 · 2 · 0 · 0 |
| `agentic climate data analysis` | 21 | **2 ★** | 0 · 0 · 0 (uno ya archivado, AGPL-3.0) |
| `mcp server weather forecast` | 276 | **58 ★** | 39 · 34 · 14 · 10 · 7 · 7 · 6 |
| `mcp server energy grid` | 12 | **7 ★** | 3 · 1 · 1 · 0 |

Cuatro consultas, cuatro techos de dos cifras bajas. **No hay un solo agente de procedencia
institucional sobre pronóstico numérico del tiempo**, mientras los modelos que habría que orquestar
suman miles de estrellas y están mantenidos por ECMWF, NVIDIA, Google Research y DeepMind. Es la
asimetría inversa a la que esta KB mide en operación de red (donde sobran agentes y falta el
componente físico auditable).

### El hallazgo de licencia del pase, en su versión agéntica

**Un envoltorio MCP permisivo no sanea una fuente restringida.**
`cyanheads/open-meteo-mcp-server` es **Apache-2.0** de verdad: su código es libre. Llama a
`api.open-meteo.com`, cuyo servicio público es *free for non-commercial use* y cuyo servidor es
**AGPL-3.0**. El inventario de dependencias de un piloto mostrará `Apache-2.0` y **no mostrará la
restricción que de hecho aplica al producto**. Esta KB ya tenía el aviso sobre `open-meteo` desde el
pase 5; lo nuevo es que **la capa MCP lo vuelve invisible**, porque desplaza la licencia que se
inspecciona de la fuente al envoltorio.

Sustitutos permisivos, ya inventariados en este pase y con región asignada:
[ecmwf/ecmwf-opendata](https://github.com/ecmwf/ecmwf-opendata) (Apache-2.0, 342 ★, EMEA) y
[blaylockbk/Herbie](https://github.com/blaylockbk/Herbie) (MIT, 801 ★, North America).
**Y el hueco construible queda nombrado: no existe ningún servidor MCP sobre los datos abiertos de
ECMWF.**

### Dos exclusiones duras que afectan a cualquier arquitectura agéntica de esta capa

1. **`198808xc/Pangu-Weather`** (1.402 ★, el modelo de IA meteorológica más traccionado de origen
   APAC): **sin fichero de licencia** en `main` ni `master`; el README declara los pesos **CC
   BY-NC-SA 4.0** y escribe en negrita *«The commercial use of these models is forbidden.»*
   🚫 **No es un *tool* invocable en un producto de cliente.**
2. **`microsoft/aurora`** (1.049 ★, código **MIT** verificado byte a byte): el fabricante declara en
   el README que el código *«has not been developed nor tested for non-academic purposes»* y nombra
   *«critical infrastructure operations»* entre los riesgos de uso consecuente. ⚠️ **Permitido por
   licencia, desaconsejado por el autor para el uso exacto que propondríamos.** Se inventaría como
   *benchmark*, no como componente.

**La regla general que sale de aquí, y vale para toda la KB: cuando el artefacto que se despliega es
un modelo entrenado, hay que leer la licencia de los PESOS, y está en el README** (T78). Para los
*tools* que un agente invoca, el campo SPDX del repo es el dato equivocado.

## 2026-11-24 — pase 17 (el puente ML→optimización que *es* la compuerta de esta KB, escrito en código; y el agente energético de una agencia científica nacional)

**Titular del pase: la restricción de arquitectura de esta KB —«no se vende control autónomo, se
vende la compuerta»— tiene desde este pase una *implementación de referencia* y no sólo recetas
propias.** `MathOptAI.jl` del Los Alamos National Laboratory **empotra un predictor de ML ya
entrenado dentro de un problema de optimización** de JuMP/ExaModels. El modelo aprendido deja de
ser un actuador que propone acciones y pasa a ser **una restricción más dentro del modelo físico y
de mercado**, que el *solver* satisface o declara infactible. Es la receta 49 de esta KB
(«el agente propone un delta, la compuerta lo acepta o lo rechaza contra el esquema del sector»)
pero resuelta **en la misma formulación matemática**, no con dos sistemas y un contrato entre ellos.

| Agente / puente | Licencia | ★ | Push | Región de origen | Qué hace |
|-----------------|----------|---|------|------------------|----------|
| [lanl-ansi/MathOptAI.jl](https://github.com/lanl-ansi/MathOptAI.jl) | ⚠️ BSD-3 + *riders* de contrato federal (byte-read, 2.293 B — ver taxonomía abajo) | 90 | 2026-08-27 | North America | Empotra predictores de ML entrenados **dentro** de JuMP/ExaModels: la salida del modelo queda sujeta a las restricciones del sistema |
| [csiro-energy-systems/gen_agents_localLLM_on_Setonix](https://github.com/csiro-energy-systems/gen_agents_localLLM_on_Setonix) | **Apache-2.0** (byte-read, 11.334 B) | 2 | 2025-04-24 | APAC | Agentes generativos con **LLM local** sobre **Setonix**, el supercomputador del Pawsey Centre. Primer repo agéntico de una **agencia científica nacional** en esta KB |

**Por qué `MathOptAI.jl` importa más que sus 90 ★.** Esta KB lleva dieciséis pases acumulando
confirmaciones *externas* de que el sector no comprará control autónomo (criterio propio → NERC →
IEA con número, 23 % vs 54 % → NIST, borrador de norma → ONS, producto embarcado → PSR). Todas esas
confirmaciones dicen **qué no vender**. `MathOptAI.jl` es la primera pieza inventariada que dice
**cómo construir lo que sí se vende**, y lo dice en la forma que el sector ya sabe auditar: un
problema de optimización con restricciones. Para un *engagement*, el argumento cambia de
«pondremos una validación delante del modelo» a «el modelo **no puede** proponer un punto
infactible, porque vive dentro del despacho».

⚠️ **Y aquí está la trampa del pase, que es de licencia y no de ingeniería.** `MathOptAI.jl` es de
`lanl-ansi`, y la familia de licencias de ese laboratorio **no es BSD-3 limpio**: ver la sección de
`repos/trending.md` de este mismo pase. `MathOptAI.jl` es la variante **más limpia** de la familia
(BSD-3 + reserva de derechos del Gobierno de EE. UU., **sin** obligación de indemnidad y **sin**
deber de marcado), de modo que es la pieza del ecosistema LANL **que mejor se propone**. Pero su
dependencia natural dentro de la familia PowerModels, `InfrastructureModels.jl`, **sí** lleva
indemnidad. Proponer `MathOptAI.jl` con JuMP directamente: sí. Proponerlo acoplado a PowerModels
sin revisión legal: no.

### El cero que este pase NO rompe, y conviene decirlo

No aparecieron **agentes de operación de red** nuevos y proponibles. El sexto cero consecutivo en
esa categoría se mantiene, y por primera vez con una explicación que no es del instrumento sino
**del mercado**: el 23 % de operadores de Asia Oriental que usan IA en tiempo real (IEA, pase 15),
la guía de la NERC que la fija como *decision-support* (pase 14) y el borrador del NIST (pase 16)
describen un sector que **no está comprando ese agente**. El cero es coherente con la demanda.

## 2026-11-24 — pase 16 (el servidor MCP oficial de un operador nacional, y es Apache-2.0; el cero agéntico de LATAM era del idioma)

**Titular del pase: el ONS brasileño publica el servidor MCP de su portal de datos abiertos, con
licencia Apache-2.0, y la arquitectura es exactamente la que esta KB propuso como receta 49.**

[`ONSBR/TIAGO-Dados-Abertos`](https://github.com/ONSBR/TIAGO-Dados-Abertos) — **Apache-2.0**
(`LICENSE` leído byte a byte: **11.357 B**, el tamaño canónico exacto del texto completo de Apache
2.0), **29 ★**, último push **2026-11-20**, publicado en PyPI como `mcp-tiago-dados-abertos`, con
workflow de tests en CI. Es el **servidor MCP oficial de `dados.ons.org.br`**, el portal de datos
abiertos del Operador Nacional do Sistema Elétrico.

Lo que importa no es que exista: es **cómo está construido**. Del propio README:

- Una **capa semántica en YAML** declara, por dataset, el schema, las unidades y las agregaciones
  válidas. El estándar es **ODCS v3.1.0** (Open Data Contract Standard, de `bitol-io`).
- **El servidor rutea, valida y ejecuta; el modelo del cliente escribe el SQL.**
- **«Nenhum modelo de linguagem roda no servidor»** — ningún LLM corre en el servidor. Entrega
  catálogo y contratos, valida, ejecuta, y *«tudo o que devolve é determinístico e rastreável ao
  contrato»*.
- Cuando no puede probar un dato, **declara desconocido en vez de deducir**.
- Motor de ejecución: **DuckDB**.

> **ESTO ES LA RECETA 49 DE ESTA KB, EN PRODUCCIÓN, ESCRITA POR UN TSO.** En el pase 15 esta KB
> propuso —como diseño propio, sin precedente— un copiloto de modelo de red con una **compuerta de
> validación** que acepta o rechaza la propuesta del agente contra el esquema del propio sector
> antes de que toque nada vivo, para que «automatización» y «no control» dejaran de estar en
> conflicto. Tres pases después aparece el mismo patrón implementado, con otro estándar
> (**ODCS en vez de SHACL**) y otro motor (**DuckDB**), por el operador del sistema brasileño.
> **Es la séptima confirmación independiente de la restricción de arquitectura de esta KB y la
> primera que está EMBARCADA en un producto, no en un análisis, una norma o un paper.**

Los cinco modos de fallo que el README nombra son el argumento de venta de la compuerta, y son
citables tal cual ante un cliente: elegir el dataset equivocado (el portal publica recortes
parecidos con granularidades distintas, «la consulta corre, devuelve un número plausible, y responde
otra pregunta»), escribir SQL contra un schema imaginado, **errar la unidad (`MWmed` no es `MWh`, y
la diferencia no aparece en el resultado)**, agregar lo que no se agrega (sumar una columna que ya es
promedio duplica el valor «sin error ninguno»), y perder la procedencia.

### Cierra el ítem abierto 15-R2, y lo cierra el vocabulario, no el esfuerzo

El pase 15 dejó anotado: *«sigue habiendo CERO repos agénticos/LLM de origen LATAM, y el vocabulario
agéntico es/pt NO se re-corrió en corto»*, marcándolo como **el cero falso más probable de la KB**.
Lo era. La consulta que lo rompió tiene **cuatro palabras en portugués sobre nombres propios**:

```
gh api -X GET search/repositories -f q="ons dados abertos mcp"
→ total_count: 1
```

Un resultado. El correcto. **El cero anterior era del instrumento, no del mundo** — tercera vez que
T58 se confirma en esta KB y la primera en que el idioma, no la longitud, era la variable.

> **T63 — PARA LATAM, LA CONSULTA CORTA TIENE QUE SER EN EL IDIOMA DE LA INSTITUCIÓN.** Los barridos
> agénticos anteriores de esta KB se corrieron en inglés sobre términos descriptivos. El activo
> estaba publicado por una institución que nombra sus cosas en portugués (`dados abertos`). Antes de
> declarar un cero regional: **probar el nombre propio del artefacto en el idioma del regulador o
> del operador.**

### Y detrás del MCP había una organización entera de 13 repos, ninguno inventariado

Repetición literal de la lección del pase 8 («había una organización entera de ~30 repos permisivos
catalogada en uno solo»), ahora en LATAM y en el operador del sistema. **Las 13 direcciones de
`ONSBR` estaban ausentes de un inventario de 500.** Licencias leídas byte a byte:

| Repo | Licencia (byte-read) | ★ | Último push | Qué es |
|------|----------------------|---|-------------|--------|
| [ONSBR/TIAGO-Dados-Abertos](https://github.com/ONSBR/TIAGO-Dados-Abertos) | **Apache-2.0** (11.357 B) | 29 | 2026-11-20 | Servidor MCP oficial del portal de datos abiertos |
| [ONSBR/smapOnsR](https://github.com/ONSBR/smapOnsR) | **MIT** (vía `DESCRIPTION`) | 13 | 2026-07-22 | Implementación en R del modelo hidrológico **SMAP/ONS** |
| [ONSBR/PrevCargaDESSEM](https://github.com/ONSBR/PrevCargaDESSEM) | **MIT** (vía `DESCRIPTION`) | 7 | 2025-03-27 | Modelo de **previsión de carga**; copyright **CEPEL + ONS** |
| [ONSBR/HidrViewer](https://github.com/ONSBR/HidrViewer) | **MIT** (1.069 B) | 7 | 2026-07-16 | Visualización y detección de formas en series hidrológicas |
| [ONSBR/prevcarga](https://github.com/ONSBR/prevcarga) | **Apache-2.0** (11.374 B) | 3 | **2026-11-23** | PrevCarga-DESSEM, reescritura activa (push de anteayer) |
| [ONSBR/TIAGO-Transcricao](https://github.com/ONSBR/TIAGO-Transcricao) | **Apache-2.0** (11.373 B) | 3 | 2026-09-09 | Rama de transcripción de la familia TIAGO |
| [ONSBR/ONS.Hidrologia.Dadosabertos.API](https://github.com/ONSBR/ONS.Hidrologia.Dadosabertos.API) | MIT | 3 | 2024-08-20 | API de hidrología sobre datos abiertos |
| [ONSBR/deck-api](https://github.com/ONSBR/deck-api) | **MIT** (1.069 B) | 1 | 2023-10-05 | API REST sobre los *decks* de los modelos de planificación |
| [ONSBR/DadosAbertos](https://github.com/ONSBR/DadosAbertos) | ⛔ **sin licencia** | 43 | 2026-08-06 | El repo con **más estrellas de la organización, y el único inutilizable** |

Las 13 direcciones están verificadas vivas con `git ls-remote`.

> **T61 — UN `LICENSE` DE 45 BYTES NO ES UNA LICENCIA AUSENTE: ES LA CONVENCIÓN DE R.** `smapOnsR`
> (45 B) y `PrevCargaDESSEM` (95 B) devuelven `NOASSERTION` por API y su `LICENSE` contiene
> **únicamente** `YEAR:` y `COPYRIGHT HOLDER:`. No falta nada: es el idioma `License: MIT + file
> LICENSE` de los paquetes de R, que **exige** que ese archivo contenga sólo eso. La licencia real
> está en `DESCRIPTION`, y en los dos casos es **MIT**. Un archivo de licencia sospechosamente
> diminuto hay que resolverlo en `DESCRIPTION` (R) o en el manifiesto del lenguaje, no descartarlo.
> Sexta vez que `NOASSERTION` resulta falso negativo en esta KB, y la primera por este mecanismo.

### La confirmación LATAM que no es un repo: PSR describe la misma arquitectura

Un artículo de **PSR** (`psr-inc.com`, julio de 2026) propone un agente que interactúa con un modelo
hidrotérmico **únicamente a través de capacidades de dominio controladas y tipadas**, y deja escrito
que **el agente no reemplaza al solver de optimización**. Es la misma frontera que TIAGO implementa y
que esta KB sostiene desde el pase 1, formulada por una consultora brasileña del sector. Nota de
procedencia: es un **artículo de opinión técnica**, no una norma ni un despliegue — vale como
precedente citable de que el patrón es el consenso regional, no como referencia normativa.

### Exclusiones duras de este pase (ambas con tracción)

- ⛔ [`lhg96/smartEMS-MultiAgent-Demo`](https://github.com/lhg96/smartEMS-MultiAgent-Demo)
  (`NOASSERTION` por API, 6 ★, origen **Corea**). `LICENSE` de **2.699 B** cuya primera línea no
  vacía es **`Custom License Agreement`**: uso personal, educativo y de investigación permitido,
  **uso comercial prohibido sin licencia comercial separada** (contacto por email), explícitamente
  incluyendo *«integración en productos o servicios comerciales»*, *«uso en producción para
  operaciones de negocio»* y *«despliegue como parte de actividades generadoras de ingresos»*.
  **Inutilizable para Globant.**
- ⛔ [`d2rojas/LLMs-Agents-For-SmartGrids-Code`](https://github.com/d2rojas/LLMs-Agents-For-SmartGrids-Code)
  (5 ★): código del caso de estudio *«LLMs and Agentic AI Systems for Smart Grids»*. **Sin ningún
  artefacto de licencia** en `main`/`master`/`develop` × 4 nombres de archivo. Citable como paper,
  no incorporable.

> **T62 — LA FRASE DE CONCESIÓN DE MIT NO SÓLO SE PREFIJA: SE MUTA POR DENTRO.** El pase 15 (T56)
> encontró una licencia propietaria que **precedía** la frase de MIT con su propio título. Esta
> **la reescribe**: *«Permission is hereby granted, free of charge, to any person obtaining a copy of
> this software and associated documentation files (the "Software"), to use, copy, modify, and
> distribute the Software **for personal, educational, and non-commercial purposes**»*. Es la frase
> de MIT con la cláusula comercial insertada en el medio, de modo que **un detector por similitud de
> frase la puntúa aún más alto que el impostor del pase 15**. Los dos discriminadores de T56
> siguieron funcionando sin cambios: primera línea no vacía (`Custom License Agreement`) y tamaño
> (**2.699 B** frente a ~1,07 kB de MIT; el impostor del pase 15 medía 2.646 B, **53 bytes de
> diferencia** — la familia tiene un tamaño característico).

### El techo agéntico de esta KB es real, y esta vez se midió con el instrumento correcto

El pase 15 dejó la regla de que **cualquier KB de esta flota que reporte un techo de descubrimiento
debe re-probar primero con UNA PALABRA sobre un nombre propio**. Se hizo: seis barridos sobre nombres
propios de artefactos y protocolos (`2030.5 der`, `sunspec`, `gridlab-d`, `openfast wind`,
`energyplus openstudio`, `iec 62325`, `powsybl`, `volttron`) más cuatro con filtro de recencia
(`pushed:>2026-06-01`/`>2026-08-01`/`>2026-09-01`) sobre la capa agéntica.

**Resultado: los cinco ancla agénticos que devolvieron los barridos ya estaban todos inventariados**
— `Power-Agent/PowerMCP` (242 ★), `Power-Agent/PowerFM`, `LBNL-ETA/EnergyPlus-MCP` (132 ★),
`TimeCopilot/timecopilot` (643 ★), `idfkit/idfkit-mcp`. En la capa de protocolo, **16 de 28
candidatos ya estaban held**. Lo nuevo en agéntico es cola larga de 0–6 ★, consistente con la
medición del pase 10 (33 repos en siete semanas, el mejor con 7 ★).

> **El techo agéntico global de esta KB está confirmado; el que era falso era el regional.** La
> conclusión operativa no es «buscar más», es **buscar en otro idioma y por institución**: el único
> hallazgo de primer orden del pase salió de una consulta de cuatro palabras en portugués.

### Cola larga agéntica nueva, con licencia leída byte a byte

| Repo | Licencia (byte-read) | ★ | Push | Nota |
|------|----------------------|---|------|------|
| [cyanheads/eia-energy-mcp-server](https://github.com/cyanheads/eia-energy-mcp-server) | **Apache-2.0** (10.846 B) | 3 | 2026-11-15 | MCP sobre la **EIA API v2**. `NOASSERTION` por API, Apache por byte-read |
| [HPML6998-S26-Team13/hpml-assetopsbench-smart-grid-mcp](https://github.com/HPML6998-S26-Team13/hpml-assetopsbench-smart-grid-mcp) | **MIT** (1.111 B) | 1 | 2026-07-01 | **SmartGridBench**: benchmark de mantenimiento de transformadores con *tool-calling*. Categoría nueva: **banco de pruebas agéntico sectorial** |
| [alanmossinger/ai-enablement-proof](https://github.com/alanmossinger/ai-enablement-proof) | **MIT** (1.071 B) | 1 | 2026-11-11 | Agente autónomo **«gobernado»** para fiabilidad de red en EE. UU. El encuadre de gobernanza es el dato, no el código |
| [lubosstrejcek/victron-vrm-mcp](https://github.com/lubosstrejcek/victron-vrm-mcp) | **MIT** | 5 | 2026-11-13 | MCP sobre la API cloud **Victron VRM** (solar, batería, red) |
| [lubosstrejcek/victron-tcp](https://github.com/lubosstrejcek/victron-tcp) | **MIT** (1.070 B) | 7 | 2026-11-02 | MCP sobre dispositivos **Victron GX** en tiempo real |
| [KoshiirRa/midgley](https://github.com/KoshiirRa/midgley) | **Apache-2.0** (10.172 B) | 2 | 2026-11-23 | Multi-agente LLM de pronóstico de precio de combustible (RBOB mayorista y retail) |

Patrón nuevo y útil: **el MCP de dispositivo de fabricante** (Victron ×2, `emporiaenergy/emporia-mcp`
sin licencia). Es la vía de entrada agéntica al activo doméstico que no pasa por la nube del
fabricante, y complementa la receta 46.

> **T60 — `OR` EN UNA CONSULTA DE `search/repositories` LA DETONA.** `substation OR scada llm
> pushed:>2026-06-01` devolvió **422.652 resultados** encabezados por `ollama`, `firecrawl`,
> `langchain` y `transformers`: el `OR` disuelve el anclaje de dominio y la consulta cae en el corpus
> agéntico global. La misma intención en dos consultas separadas devuelve 9 y 59 resultados, todos
> del dominio. **`OR` no es un ensanchador, es un destructor de precisión** — mismo fallo de clase
> que el término `agentic grid` del pase 15, por otra causa.

---

## 2026-11-21 — pase 15 (una licencia propietaria que empieza con la frase literal de MIT, y el número que la KB llevaba ocho pases pidiendo: 23% vs 54%)

**Titular del pase: el incipit de MIT no identifica una licencia.**
[`Zara-Toorox/Solar-Forecast-ML`](https://github.com/Zara-Toorox/Solar-Forecast-ML) (**318 ★**, el
repo de pronóstico solar con más tracción aparecido en el barrido) devuelve `NOASSERTION` por API.
Su archivo `LICENSE` arranca con **`PROPRIETARY AND NON-COMMERCIAL LICENSE`** y, dos líneas después,
contiene **palabra por palabra** la frase con la que abre MIT: *"Permission is hereby granted, free
of charge, to any person obtaining a copy of this software and associated documentation files (the
'Software')"*. El detector de esta KB —que busca esa frase— **lo clasificó como MIT**. Lo era todo
menos MIT: uso comercial prohibido, y una **cláusula 4 de restricción de entrenamiento de IA** que
prohíbe usar el código para entrenar o afinar modelos sin permiso escrito.

> **T56 — EL INCIPIT DE MIT NO ES UN IDENTIFICADOR DE LICENCIA.** Una licencia propietaria puede
> abrir su cláusula de concesión con la frase exacta de MIT y restringir todo después. Los dos
> discriminadores de coste cero, **en este orden**: (1) **la primera línea no vacía** del archivo;
> (2) **el tamaño** —MIT real mide ~1,05–1,09 kB; este medía **2.646 B**. Buscar la frase de
> concesión *en cualquier parte* del archivo es el error; hay que leer **el título**.
>
> **T57 — CLÁUSULA DE PROHIBICIÓN DE ENTRENAMIENTO DE IA: clase nueva.** Aparece una licencia que
> prohíbe explícitamente usar el código para entrenar o afinar LLM o sistemas de generación de
> código. No es un problema de redistribución sino **de uso interno de un estudio de IA**, y ningún
> campo SPDX la expresa. Hay que leerla.

### Lo que sí entra: cuatro agentes nuevos, los cuatro con licencia leída byte a byte

| Nombre | Licencia | Descripción | Stars | Forks | Último push | Región origen |
|--------|----------|-------------|-------|-------|-------------|---------------|
| [RedaElMakroum/agentic-ai-hems](https://github.com/RedaElMakroum/agentic-ai-hems) | MIT (leída, 1.071 B) | *Agentic AI Home Energy Management System*: framework de LLM para gestión energética residencial. El primer agente **doméstico** explícito de la KB | 18 | 4 | 2025-11-05 | EMEA |
| [IBM/OpenDsStar](https://github.com/IBM/OpenDsStar) | Apache-2.0 (leída, 11.356 B) | Implementación abierta del agente **DS-Star**: sustituye el paso por archivos del agente de ciencia de datos. Útil como capa de análisis sobre datos de red | 25 | 3 | 2026-05-10 | North America |
| [maxoliverbr/eia-api-ts](https://github.com/maxoliverbr/eia-api-ts) | MIT (leída, 1.066 B) | Wrapper tipado de la **EIA API v2** construido **explícitamente para uso agéntico**. Es la pieza de acceso al dato público de energía de EE. UU. que faltaba | 11 | 2 | 2026-11-19 | North America |
| [TU-Delft-AI-Energy-Lab/MARL-iDR](https://github.com/TU-Delft-AI-Energy-Lab/MARL-iDR-Multi-Agent-Reinforcement-Learning-for-Incentive-based-Residential-Demand-Response) | MIT (leída, 1.078 B) | RL multiagente para respuesta a la demanda residencial **basada en incentivos**. Paper + código; no mantenido desde 2023 pero es la referencia del esquema | 50 | 9 | 2023-08-02 | EMEA |

### El dato de adopción que esta KB llevaba ocho pases pidiendo

El *open item* de la IEA **"Energy and AI in East Asia"** —abierto desde el pase 13— queda
**parcialmente cerrado, por snippet y no por lectura directa** (`iea.blob.core.windows.net` **no
resuelve** desde este entorno; ver "Instrumento"). El número:

> **Sólo el 23% de los operadores de red de Asia Oriental usa IA en operación en tiempo real,
> frente al 54% en planificación del desarrollo de la red** — y la IEA atribuye la diferencia
> explícitamente a **preocupaciones de fiabilidad**.

Por qué es el dato más útil de la serie para la capa agéntica: la KB venía **imponiendo** la
restricción de arquitectura (agente como apoyo a la decisión, nunca controlador) y el pase 14 la
encontró **publicada por NERC**. Esto la **cuantifica desde el lado de la demanda**: el mercado ya
eligió, y eligió planificación. La consecuencia comercial es direccional y se puede decir en una
reunión: **en APAC se vende agente de planificación, no de control en tiempo real**, y el 23% no es
un techo de madurez del cliente sino **su política de riesgo**.

### Confirmación de tercer canal de la restricción de arquitectura

Guía de práctica para utilities (NA, secundaria): los agentes **no entran en la zona de control**
—SCADA, EMS, funciones de control de ADMS, despacho DERMS, automatización de subestación, PLC y
sistemas de seguridad—, y ahí **no tienen herramienta, ni credencial, ni ruta de red**;
credenciales de **sólo lectura** por defecto y rutas de revocación. Es la tercera vía independiente
que llega a la misma frontera: receta de la KB (propia) → NERC (regulador, pase 14) → guía de
práctica + 23% de la IEA (mercado, este pase). **Deja de ser una opinión de arquitectura.**

### Exclusiones de este pase (las tres llegaron como `NOASSERTION` y las tres tienen tracción)

| Repo | ★ | La API dice | El archivo dice | Veredicto |
|------|---|-------------|-----------------|-----------|
| [u9n/dlms-cosem](https://github.com/u9n/dlms-cosem) | 124 | `NOASSERTION` | **Business Source License 1.1** en `pyproject.toml` + clasificador `License :: Other/Proprietary`. El *Additional Use Grant* prohíbe el "Competing Use", que incluye **"exponer las API del Licensed Work"** | ❌ **No es open source.** Y era el candidato DLMS/COSEM con más tracción: para una consultoría que construya producto de medición para una utility, "competing use" es exactamente el riesgo |
| [Zara-Toorox/Solar-Forecast-ML](https://github.com/Zara-Toorox/Solar-Forecast-ML) | 318 | `NOASSERTION` | `PROPRIETARY AND NON-COMMERCIAL LICENSE` (2.646 B) + prohibición de entrenamiento de IA | ❌ **Exclusión dura** (ver T56/T57) |
| [GreatTM/PowerBiMIP](https://github.com/GreatTM/PowerBiMIP) | 42 | `NOASSERTION` | Aviso corto de 1.067 B: "academic and non-commercial research purposes only", Southeast University. Push **de hoy** | ❌ Misma forma que OpenCDA en la KB de automotive: activo, reciente, **no utilizable** |
| [ValentinRigoni/Open-DSOPF](https://github.com/ValentinRigoni/Open-DSOPF) | 80 | `NOASSERTION` | **Ningún artefacto de licencia** (6 nombres × 3 ramas, todos 404) | ❌ Sin concesión expresa: no se puede construir sobre él |

**Nota sobre T46 (manifest-first), que paga por tercera vez:** `dlms-cosem` sólo se delata leyendo
`pyproject.toml`. La BSL 1.1 es la **quinta** clase no-OSI que esta KB encuentra en la capa
prosumer/medición, después de fair-source, PolyForm no comercial, revocable y permisiva-bespoke
(T47). Es la más peligrosa de las cinco porque **se confunde con open source** y porque su
conversión diferida hace que "hoy" y "en cuatro años" tengan respuestas distintas.

### Instrumento

- `iea.blob.core.windows.net` **no resuelve** desde este entorno: el informe de la IEA sigue **sin
  leerse byte a byte** y todo número suyo es **de snippet por construcción**. El *open item* se
  degrada de "sin leer" a "resumido por fuente secundaria", no a "cerrado".
- **`gh api repos/<owner>/<repo>` está denegado por el alcance de la sesión**, mientras
  `gh api search/repositories` y `raw.githubusercontent.com` **sí funcionan**. Consecuencia
  práctica: **la rama por defecto no se puede consultar**, así que el sondeo de licencia debe
  iterar `main`/`master`/`develop` a ciegas. Un `NO ARTEFACT` obtenido por la vía de `gh api repos`
  es un fallo de permiso disfrazado de hallazgo — así se perdió un barrido entero este pase.
- **Término de búsqueda inutilizable, clase ya conocida:** `agentic grid` → **3.425 resultados** de
  sensores de Unity, tarjetas "bento grid" y bots de *grid trading*. "grid" sin contexto de dominio
  no discrimina. Confirma T47: **el discriminador que funciona es el nombre propio de un artefacto
  técnico** (`entso-e`, `cim cgmes`, `opendss`, `aneel`, `iec61850`), no el adjetivo "agentic".

## 2026-11-21 — pase 14 (el regulador publica la restricción de arquitectura; y el "cero de cumplimiento NERC CIP" resulta ser del instrumento)

**Titular del pase: por primera vez el hallazgo de agentes viene del regulador, no de GitHub.** La
guía de **NERC** establece que la IA en el sistema eléctrico debe ser **apoyo a la decisión, no
controlador autónomo**. Es palabra por palabra la restricción que las recetas de esta KB ya
imponían; lo que cambia es que deja de ser una buena práctica del proveedor y pasa a ser **la
lectura publicada del regulador de referencia de NA**.

**Confirmación cruzada del cero más persistente de esta KB.** La IEA, citada por el ADB (jun-2026),
afirma que *la adopción de IA sigue siendo limitada en la operación de red crítica para el sistema*
aun donde el valor es claro. Esta KB midió ese cero **siete u ocho pases seguidos contando repos en
GitHub**. Ahora hay **dos mediciones independientes por canales distintos** —oferta y demanda— que
apuntan al mismo sitio. Eso convierte el cero en un hecho del sector y no en un límite del método.

**El cero que sí era del instrumento.** Aplicada la lección de la KB hermana de automotive (*las
consultas largas de `search/repositories` devuelven un cero literal porque hacen AND de todos los
términos sobre nombre/descripción/topics*), el registro *"cero herramientas de cumplimiento NERC CIP
frente al plazo de diciembre de 2026"* se re-midió con `topic:nerc-cip` → **21 repos**. La
conclusión comercial, sin embargo, apenas se mueve: **son plantillas y checklists, no herramientas**,
y ninguno pasa de 23 ★.

| Pieza | Repo | Licencia | ★ / forks / issues | Push | Qué es |
|-------|------|----------|--------------------|------|--------|
| Política de cumplimiento ejecutable | [ynotbhatc/rego_policy_libraries](https://github.com/ynotbhatc/rego_policy_libraries) | **Apache-2.0** (byte-read 11.357 B) | 23 / 2 / **17** | 2026-11-20 | OPA Rego v1: CIS, DISA STIG, NIST, **incluye NERC**. No específico de energía |
| Registro de decisiones auditable | [mizcausevic-dev/grid-decision-record-audit-stream](https://github.com/mizcausevic-dev/grid-decision-record-audit-stream) | **MIT** | 0 / — / — | 2026-10-31 | **Eventos de decisión de IA encadenados por hash** para auditoría NERC. Se recomienda **el patrón**, no el repo |
| *Evidence bundle* CIP | [mizcausevic-dev/nerc-cip-readiness-evidence-bundle](https://github.com/mizcausevic-dev/nerc-cip-readiness-evidence-bundle) | **MIT** | 1 / — / — | 2026-05-31 | Perfil CIP-002 → CIP-014 + TSA SD-2021-02C |
| Checklists CIP | [gridsafetechnology-tech/nerc-cip-checklists](https://github.com/gridsafetechnology-tech/nerc-cip-checklists) | **MIT** | 0 / — / — | 2026-11-07 | CIP-002, CIP-003-9 *low impact*, CIP-010 en YAML |
| *Crosswalk* regulatorio APAC | [Johnbjoseph-cybersec/india-ot-regulation-crosswalk](https://github.com/Johnbjoseph-cybersec/india-ot-regulation-crosswalk) | **MIT** | 0 / — / — | 2026-11-12 | **CEA India, *Cyber Security in Power Sector Regulations 2026*** ↔ NIST CSF 2.0 |

**El último es un hallazgo de canal, no de producto, y es reutilizable:** es la primera vez que
**texto regulatorio de APAC entra en esta KB a través de GitHub**. Con el lado demanda de la web sin
resolver desde este entorno, **buscar la norma como artefacto de cumplimiento** (`crosswalk`,
`mapping`, `checklist`) es una vía que funciona donde el documento no se alcanza.

**Precisión de licencia con efecto en composición:** `OpenEMS` no es AGPL-3.0 a secas — **Edge y
Backend son EPL-2.0**, sólo la UI es AGPL-3.0. Un agente MIT **puede** integrarse con el Backend sin
activar la cláusula de red, algo que esta KB venía descartando. Ver T55.

**Nada nuevo proponible en agentes de operación de red este pase.** Se mantiene el estado del pase
12: el cero lo rompió un TSO, y sigue siendo el único.

## 2026-11-20 — pase 13 (el hallazgo es un error propio: la KB había resuelto bien una licencia y un pase posterior la "des-resolvió"; y OpenADR 3.0 deja de ser un gap)

**Titular del pase: por primera vez el hallazgo principal no viene de fuera sino de dentro.**
Durante dos pases esta KB afirmó que [`OpenLEADR/openleadr-rs`](https://github.com/OpenLEADR/openleadr-rs)
no tenía archivo de licencia y que por tanto **"OpenADR 3.0 no tiene implementación abierta
licenciada"** (T45, ahora derogada). Es falso: `Cargo.toml` declara `license = "Apache-2.0 OR MIT"`
y `LICENSE-MIT` + `LICENSE-APACHE` devuelven **200** en `main` y en `master`.

Lo que lo hace grave no es el error, es **que la KB ya tenía la respuesta correcta escrita**. En
`agents/top.md`, en una tabla titulada *"Licencias rescatadas leyendo el archivo crudo"*, consta de
un pase anterior: `openleadr-rs | NOASSERTION | doble MIT / Apache-2.0 | LICENSE-MIT + LICENSE-APACHE`.
Un pase posterior volvió a medir con una lista de sondas más corta, obtuvo 404 (correctamente: esos
archivos no existen con esos nombres) y **escribió la conclusión contraria sin mirar el registro
propio**. El dato falso se propagó a tres archivos y sostuvo una receta entera.

**Lo que costaba:** la KB recomendaba entregar respuesta a la demanda sobre **OpenADR 2.0b**,
negociar licencia durante semanas, o **reimplementar 3.0 desde la especificación "como trabajo
facturable"**. Las tres innecesarias. No es un repo mal clasificado: es **una decisión de
arquitectura regional tomada sobre un hecho falso**.

**La regla, que es la más barata de aplicar de toda esta KB:** antes de escribir un negativo —"sin
licencia", "cero repos", "no existe"— **buscar la entidad en la propia KB**. Si hay registro
positivo previo, el negativo nuevo tiene que **explicar la discrepancia**, no sobrescribirla. Un
negativo reciente no gana a un positivo verificado por ser más reciente. El coste es asimétrico: un
falso positivo mete un repo malo en una tabla, un falso negativo **borra una capacidad del catálogo
y nadie la vuelve a buscar porque ya está "medida"**.

### La capa OpenADR 3.0 que el gap falso ocultaba, con dos piezas más

| Agente / pieza | Repo | Licencia | ★ / forks | Push | Qué hace |
|---|---|---|---|---|---|
| **openleadr-rs** | [OpenLEADR/openleadr-rs](https://github.com/OpenLEADR/openleadr-rs) | **Apache-2.0 OR MIT** | 107 / 30 | 2026-11-20 | VTN + VEN de OpenADR 3.0 en Rust (Stichting ElaadNL). **Licencia rectificada este pase** |
| **openadr3-client** | [ElaadNL/openadr3-client](https://github.com/ElaadNL/openadr3-client) | Apache-2.0 | 6 / 3 | 2026-11-19 | Cliente BL + VEN de OpenADR 3.0 en **Python**, mismo origen: un equipo Python ya no tiene que bajar a 2.0b |
| **volttron-openadr-ven** | [eclipse-volttron/volttron-openadr-ven](https://github.com/eclipse-volttron/volttron-openadr-ven) | Apache-2.0 | 6 / 6 | 2026-07-21 | VEN como agente **VOLTTRON**: empalma la respuesta a la demanda con el framework de agentes de edificio del PNNL que esta KB ya cataloga |
| **oadr30** | [universaldevices/oadr30](https://github.com/universaldevices/oadr30) | ⚠️ *"Universal Devices Free/MIT"* (redacción propia) | 10 / 1 | 2026-05-07 | Paquete Python OpenADR 3.0. **Permisiva en sustancia, no identificador OSI**: requiere lectura legal, no descarte |

### Capa nueva: medición y modelo de datos de DER — 12 repos permisivos nuevos

Barrido por **protocolo** (regla del pase 8), con tres términos: `SunSpec`, `IEC 62056`, `SAREF`.
Hasta aquí la KB tenía el motor de red, los entornos RL, los protocolos de carga y la capa MCP.
Faltaba **cómo se lee el medidor y el inversor, y con qué modelo de datos** — la capa que decide si
un piloto agéntico llega a tocar hardware del cliente.

Lo relevante para la caza de agentes: **`sunspec/models` (Apache-2.0, 135 ★) es el diccionario de
datos normativo de la propia alianza SunSpec**, no una implementación de terceros. Un agente que
tenga que razonar sobre inversores necesita ese vocabulario; es la pieza que convierte "leer un
registro Modbus" en "leer un campo con semántica". Lo mismo hace `saref-linkml` (BSD-3-Clause) del
lado europeo, y `Twin4Build` (MIT) es la única pieza encontrada que **une ontología con simulación
dinámica**. Las 16 filas verificadas están en `agents/top.md` y `repos/foundations.md`.

### El riesgo del pase: la capa de medición concentra las licencias no-OSI

El pase 12 encontró la licencia **revocable** (Energinet `MTB`). Este pase demuestra que **no era un
caso aislado sino una familia**, y que se concentra en la capa de consumidor/*prosumer*. Cuatro de
los repos con más tracción del barrido **no se pueden usar**, y la API informa `NOASSERTION` en todos:

- [`UtilitechAS/amsreader-firmware`](https://github.com/UtilitechAS/amsreader-firmware) — **471 ★**,
  **Fair Source License 0.9** con **`Use Limitation: 5 users`**. Un tope de cinco usuarios.
- [`bolagnaise/PowerSync`](https://github.com/bolagnaise/PowerSync) — 96 ★, **PolyForm
  Noncommercial 1.0.0**: prohíbe el uso comercial, que es exactamente lo que es un encargo.
- [`binsentsu/home-assistant-solaredge-modbus`](https://github.com/binsentsu/home-assistant-solaredge-modbus)
  — **420 ★ y ningún archivo de licencia** en ninguna rama.
- [`matthijskooijman/arduino-dsmr`](https://github.com/matthijskooijman/arduino-dsmr) — 145 ★ /
  **123 forks**, sin licencia y parado desde 2023. La proporción fork/★ de 0,85 dice que se usa
  **copiando código**, que es la peor forma de depender de un repo sin licencia.

Las cuatro tienen más estrellas que varias de las piezas limpias que sí se pueden proponer. **En
esta capa la tracción y la usabilidad legal están descorreladas**, y es la única capa de esta KB
donde eso pasa de forma sistemática.

### Términos inutilizables nuevos

- **`IEEE 1547`** (460 resultados): devuelve `PENTESTING-BIBLE` (14.028 ★), GNN para
  recomendación, *optical flow*. **Un número de norma a secas no es término de búsqueda**: "1547"
  coincide con cualquier cita o identificador. Usar el protocolo que la implementa (**IEEE 2030.5**).
- **`virtual power plant DER aggregation`** (96 resultados): diseño de proteínas, *conformal
  prediction*, Segment Anything. **Una frase genérica larga coincide con `awesome-*`**, y las listas
  curadas contienen todo el vocabulario técnico del mundo.

Misma causa en los dos: el término no es *específico del dominio* sino *frecuente en todo el corpus*.
El discriminador que funciona es el **nombre propio de un artefacto**: protocolo, ontología, formato
u organización.

---

## 2026-11-20 — pase 12 (se rompe el cero de agentes de operación de red, y lo rompe RTE; y la cola larga de MCP se midió entera: 0–4 ★)

**Titular del pase: el cero más persistente de esta KB —"ningún agente de operación de red"—
cae, y no por un repo de laboratorio: lo publica un TSO.
[`powsybl/pypowsybl-mcp`](https://github.com/powsybl/pypowsybl-mcp) (MPL-2.0, 7 ★, 2 forks, push
2026-11-18, `Copyright (c) 2026, RTE`) expone load flow, seguridad N-1 y sensibilidad como
herramientas MCP sobre pypowsybl. Es la confirmación ejecutable de T2.**

Lo que cambia respecto de los siete pases anteriores no es que apareciera "un agente más": es **de
quién viene**. Los pases 4 a 11 midieron el cero con consultas genéricas y lo atribuyeron a
inmadurez del sector. La lectura correcta, visible ahora, es que **la capa agéntica de red no se
publica en el vocabulario que la búsqueda genérica usa**: se publica dentro de la organización del
motor de red (`powsybl`, no "grid agent"), por el equipo del operador, y con un paper de posición
(arXiv 2607.14158) en vez de un anuncio. Es el mismo fallo de vocabulario que el pase 10 describió
para `StorageVET` y el 11 para `HELICS`, aplicado por fin a la categoría agéntica.

### La medición que acompaña, y es menos halagüeña

Ocho servidores MCP energéticos de la cola larga, todos verificados por API este pase:
`MCP-Energy-Hub` (MIT, 2 ★), `energyatit-mcp-server` (MIT, 1 ★), `octopus-mcp` (MIT, 1 ★),
`homewizard-mcp-server` (MIT, 1 ★), `UBEM-MCP` (BSD-3, 1 ★), `gridhub-mcp` (MIT, 0 ★),
`szl-energy-mcp` (Apache-2.0, 0 ★), `opendss-mcp-server` (MIT, 4 ★).

**Rango completo 0–4 ★; sólo uno tiene forks > 0.** Licencia y actividad son buenas (casi todo MIT o
Apache-2.0, cinco con push en 2026). Lo que falta es comunidad. El quinto pase ya lo había dicho;
este pase lo deja medido y cerrado: **en MCP energético, la procedencia institucional pesa más que
las estrellas.** `pypowsybl-mcp` con 7 ★ es proponible porque detrás está RTE; `energyatit-mcp-server`
con 1 ★ se autodescribe "first and only energy MCP server" y no es ni lo uno ni lo otro.

### El repo LATAM que parecía el hallazgo del año, y hay que decir que no lo es

[`saptiva-ai/octavius-energy-lab`](https://github.com/saptiva-ai/octavius-energy-lab) (Apache-2.0,
Saptiva, México, push 2026-11-10) se presenta como banco de evaluación de *agent harnesses* sobre
datos de **CENACE** y Low Carbon London, con Qwen3-8B local y TimesFM. Sería exactamente el repo
agéntico de origen LATAM que esta KB lleva pases pidiendo.

Se leyó el README antes de ficharlo. **El propio README dice que el dominio energético "no está
todavía en este árbol"**: los datasets y los modelos son fases futuras. Lo que existe es la
plataforma (Next.js 15, FastAPI con orquestador de tool-calling, Mongo/Redis/MinIO/Weaviate,
OpenTelemetry/Prometheus/Grafana/Loki) y una regla de método que merece citarse —**"no optimizar el
benchmark para que el harness parezca bueno"**—. 0 ★, 0 forks. Se autodescribe como "el punto de
partida".

Además anota que **los pesos de TimesFM 3.0 son de uso no comercial**, lo que cerraría la vía de
producción aunque el repo sea Apache-2.0.

**Ficha honesta: señal de mercado, no cimiento.** Hay una empresa mexicana de IA construyendo esto
con licencia permisiva y criterio de evaluación explícito; todavía no hay nada energético dentro.
**Acción para el pase 13: volver a medirlo.** Si el dominio aterriza, es el primer banco de
evaluación agéntico energético de origen LATAM y cambia el mapa de la región.

### Método: casi catalogamos un fork de 0 ★ en lugar del upstream de 238 ★

La búsqueda ofreció `CorradoMariaCaminiti/PowerMCP` con descripción completa. El verificador
(`search/repositories`) dijo `NOTFOUND`; `raw.githubusercontent.com` devolvió `200`. Las dos cosas
son ciertas: **la API de búsqueda de GitHub no indexa forks**, y eso es un fork de
[`Power-Agent/PowerMCP`](https://github.com/Power-Agent/PowerMCP) (MIT, **238 ★**, 67 forks), que
esta KB ya tenía.

**La firma `NOTFOUND` en búsqueda + `200` en raw identifica un fork.** Importa en los dos sentidos:
un `NOTFOUND` no prueba inexistencia, y —más peligroso— la verificación por `curl raw` que esta KB
adoptó tras el sexto pase **habría aceptado el fork como hallazgo**. Ver agents/top.md §1 del
duodécimo pase.

## 2026-11-20 — pase 11 (el agente de red que la KB tenía fichado como "precedente" tenía dentro una arquitectura, y el README `.adoc` es la razón de que nadie lo supiera)

**Titular del pase: el séptimo cero consecutivo en agentes de operación de red se mantiene por
consulta genérica — pero el inventario agéntico de esta KB sube de calidad sin una sola fila nueva,
porque la pieza que ya tenía estaba mal clasificada. `statnett/Talk2PowerSystem` (Apache-2.0, TSO
noruego) no es sólo un precedente: contiene una N-Shot Tool de texto-a-SPARQL sobre CIM, una
ontología para GraphDB y un conector de recuperación vectorial. Y su mitad ejecutable,
`statnett/cimsparql` (MIT), estaba sin catalogar.**

### Por qué ningún pase lo vio, y es un hallazgo de método reutilizable

El README de ese repo **no se llama `README.md`: se llama `ReadMe.adoc`** (AsciiDoc). La sonda
estándar de esta KB —`curl raw.githubusercontent.com/{repo}/main/README.md`— devuelve **404**, y un
404 de README se interpreta como "repo vacío o sin documentar". Se probaron cinco variantes
(`main/README.md`, `master/README.md`, `main/readme.md`, `main/README.rst`, `main/docs/index.md`):
las cinco, 404. El repo tiene documentación extensa, roadmap y changelog, todo en `.adoc`.

**AsciiDoc es el formato de documentación habitual en ingeniería industrial europea** (Eclipse,
consorcios IEC, TSOs). La regla operativa que se desprende, y que debería aplicarse a cualquier
medición futura de esta KB: **antes de concluir que un repo institucional europeo está vacío, probar
`ReadMe.adoc`, `README.adoc` y `README.asciidoc`**. Ver T52.

### Lo que hay dentro, verificado archivo por archivo

| Pieza | Qué es | Por qué importa |
|-------|--------|-----------------|
| `qa-dataset-ontology-schema/README.md` | **N-Shot Tool**: recupera las N preguntas más similares del *dataset* de Q&A y las pasa al chatbot **con sus plantillas SPARQL** | Es *few-shot retrieval* texto-a-SPARQL **descrito por el operador de la red**, no por un laboratorio |
| `connector.rq` | Definición de *retrieval connector* para indexar entidades de la base en una base vectorial | La capa de recuperación, explícita |
| `ontology.trig` | Ontología para almacenar el *dataset* de Q&A en **GraphDB** | El esquema de evaluación, reutilizable |
| `qa_dataset-config.ttl` | Configuración del repositorio GraphDB | Reproducible |
| `demo1/`, `data/`, `diagram/`, `docs/` | Demo, datos, diagramas | No auditados en este pase |

El *dataset* de Q&A en sí **no aparece** en ese directorio (no hay JSON/YAML/CSV de pares
pregunta-consulta visibles); la página indica "View all files", así que puede estar en otra ruta. **Se
registra como no verificado**, no como ausente.

### La fila que se añade a la cadena agéntica

| Agente / pieza | Repo | Licencia | ★ | Forks | Push | Región |
|----------------|------|----------|---|-------|------|--------|
| Consulta CIM por SPARQL desde Python | [statnett/cimsparql](https://github.com/statnett/cimsparql) | **MIT** | 10 | 7 | 2026-11-16 | EMEA |

Es la mitad ejecutable de `Talk2PowerSystem`: el mismo TSO, licencia más permisiva, **push de hace
cuatro días** (frente a mayo de 2026 del repo "vitrina"). ⚠️ 9 issues abiertas. Quien quiera montar
el patrón NL→CIM, **la dependencia es `cimsparql`; `Talk2PowerSystem` es el plano**.

### Reclasificación, con el juicio anterior intacto donde sigue siendo válido

Lo que **cambia**: `Talk2PowerSystem` pasa de *"precedente citable, no dependencia"* a
**"arquitectura de referencia copiable, publicada por un TSO bajo Apache-2.0"**.

Lo que **no cambia, y hay que seguir diciéndolo en una propuesta**: 17 ★, último push 2026-05-15,
`Roadmap.adoc` dice *"To be addressed"* y `Contributing` dice *"To Be addressed"*. **No es una base de
producto.** La única pieza agéntica/predictiva de esta KB con operación real en una *utility* sigue
siendo [`OpenSTEF/openstef`](https://github.com/OpenSTEF/openstef) (MPL-2.0, Alliander + RTE).

### El cero que se mantiene, medido por séptima vez y ahora también desde fuera de GitHub

La consulta mandada por el ciclo —`top open source AI agents energy 2026 github MIT`, en buscador
web, no en la API— devuelve **exclusivamente *frameworks* de propósito general**: OpenHands, OpenCode,
CrewAI, Hermes Agent, OpenClaw, LangGraph, AutoGen, OpenAI Agents SDK, Pydantic AI, LlamaIndex.
**Ninguno de dominio energético.** Siete pases midiendo el mismo cero por la API de GitHub, y el
buscador web —otra fuente, otro índice— devuelve el mismo resultado.

Para una conversación con cliente, esto ya se puede decir sin hedging: **no existe hoy un agente
abierto de operación de red con tracción de mercado.** Lo que existe es (a) la capa institucional
(`Power-Agent/*`, `PowerMCP`, `EnergyPlus-MCP`, `Talk2PowerSystem` + `cimsparql`), (b) la capa de
forecasting de propósito general (`timecopilot`, `chronos`), y (c) *frameworks* genéricos sobre los
que se construye. **El agente se construye; el plano, desde este pase, se puede copiar de un TSO.**

## 2026-11-20 — pase 10 (la cola larga agéntica tiene número: 33 repos en siete semanas, el mejor con 7 estrellas y sin licencia)

**Titular del pase: este pase no encontró ningún agente energético nuevo proponible, y por primera
vez puede decir cuántos hay y de qué tamaño.** La consulta `agent energy grid in:name,description
created:>2026-10-01` devuelve **33 repos creados en las últimas siete semanas**. El mejor tiene
**7 ★ y licencia `NOASSERTION`**; los cinco siguientes tienen **1, 0, 0, 0 y 0 estrellas** y
**ninguno tiene licencia**:

| Repo | Licencia | ★ | Push | Qué dice ser |
|------|----------|---|------|--------------|
| `arhamshah08/energy-hack` | ⚠️ NOASSERTION | 7 | 2026-11-16 | Pack de recursos "agent-ready" para un hack day de energía |
| `xvbohan92-ai/gridnote-energy-agent` | ⚠️ **sin licencia** | 0 | 2026-10-26 | Agente de análisis energético "evidence-backed" con **LangGraph**, sólo lectura |
| `tarrini/renewable-grid-agent` | ⚠️ **sin licencia** | 0 | 2026-10-11 | Despacho simulado de corredor renovable |
| `Likhitha-B-Y/smart-grid-energy-arbitrage-agent` | ⚠️ **sin licencia** | 0 | 2026-10-09 | Arbitraje de energía |
| `ssblip/gridmind` | ⚠️ **sin licencia** | 0 | 2026-10-11 | Multi-agente para gestión autónoma de red renovable |

Y en MCP, `mcp energy grid in:name,description created:>2026-09-01` devuelve **4 repos, los cuatro
con 0 estrellas** (`pipeworx-io/mcp-georgia-energy` y `azmartone67/dchub-claude-plugin` ya estaban
catalogados; `sohamshindework/gridpulse` se creó **hoy**).

**Lo que esto cambia, que no es poco:** hasta este pase, "no hay agente de operación de red
proponible" era una ausencia. Ahora es una **distribución medida**: hay actividad —33 repos en siete
semanas, nombres que prometen despacho autónomo y arbitraje— y **toda ella está por debajo del umbral
de proponible, y mayoritariamente sin licencia**. Es el **sexto cero consecutivo** en operación de
red, y el primero con la forma del cero descrita. Un cliente que pregunte "¿no hay ya agentes de red
open source?" tiene ahora una respuesta con número: los hay, son de una semana, de una persona y de
cero estrellas.

`gridnote-energy-agent` merece una nota aparte porque **acierta en el diseño**: LangGraph,
*evidence-backed*, y explícitamente **sólo lectura**. Es la regla de arquitectura de esta KB y la
postura de `OpenVigil` (pase 9), en un repo de cero estrellas sin licencia. **La idea correcta está
circulando; la base utilizable no.**

### Lo que sí aportó este pase a la capa agéntica: el banco de pruebas que un agente de red necesitaría

El hallazgo principal del pase 10 son dos organizaciones institucionales norteamericanas (EPRI y
Grid Protection Alliance, ~125 repos — ver `repos/trending.md`). **Ninguno de esos repos es un
agente, y conviene decirlo sin adornos.** Pero dos piezas son precondición directa de la capa
agéntica, y esta KB no las tenía:

| Repo | Licencia | ★ | Forks | Push | Por qué importa para un agente |
|------|----------|---|-------|------|-------------------------------|
| [epri-dev/Universal-Semantic-Standard-Test-Harness](https://github.com/epri-dev/Universal-Semantic-Standard-Test-Harness) | **BSD-3-Clause** | **0** | 1 | 2026-08-18 | Banco de pruebas de **interoperabilidad semántica**. Un agente que actúa sobre la red necesita exactamente esto: un arnés que compruebe que lo que entendió es lo que el modelo dice |
| [Haigutus/cim-bench](https://github.com/Haigutus/cim-bench) | **MIT** | 10 | 5 | 2026-07-16 | **Benchmarking de herramientas CIM**. Comparar implementaciones es el paso previo a dejar que un modelo elija entre ellas |
| [GridProtectionAlliance/openECA](https://github.com/GridProtectionAlliance/openECA) | **MIT** | 16 | 8 | 2026-11-15 | *Extensible Control & Analytics*: el punto de inserción de analítica en el lazo operativo. ⚠️ **20 issues abiertas** |

El patrón que esta KB viene registrando desde el pase 4 se repite con otro signo: **la capa de
evaluación llega antes que la capa de agente, y llega de las instituciones.** `PowerAgentBench` y
`PowerFM` (pase 4-5) venían de la academia; el arnés semántico de EPRI tiene **cero estrellas y tres
meses**. Cuando exista un agente de operación de red proponible, el arnés para auditarlo ya estará
escrito, en BSD-3, y nadie lo habrá mirado.

### Nota de método que afecta al descubrimiento de agentes

El pase 9 estableció "buscar la norma, no el buzzword". Este pase encontró el límite de esa regla, y
es el motivo por el que nueve pases no vieron 125 repos institucionales: **las instituciones no
nombran sus herramientas por la categoría ni por la norma, sino por el acrónimo interno del método**.
`StorageVET`, `DER-VET`, `QuESt`, `openMIC`, `openXDA`, `ProGRESS`, `SPI-Tool`. Ninguno contiene el
término de su categoría. La consulta que los encuentra es `org:epri-dev` y
`org:GridProtectionAlliance` — es decir: **cuando la oferta esperable es de investigación aplicada,
buscar la institución, no la cosa.** Ver **T47**.

Para la caza de agentes esto tiene una consecuencia directa y comprobable en el próximo pase:
conviene barrer por organización los laboratorios e institutos que ya aparecen en esta KB
(`pnnl`, `argonne-*`, `lbl-srg`, `NatLabRockies`, `equinor`, `statnett`, `alliander-opensource`,
`entsoe`) antes de volver a barrer por buzzword agéntico.

## 2026-11-20 — pase 9 (el agente que opera un activo real: 22 agentes, capa de autorización humana, y publica que no está verificado)

**Titular del pase: apareció el primer repo de esta KB que implementa T28 ("la IA asiste, no decide")
como código y no como frase de README — y que publica su propio estado como NO VERIFICADO.**
[`Ninemilo/OpenVigil`](https://github.com/Ninemilo/OpenVigil) (**Apache-2.0** confirmada en `LICENSE`
crudo, 180 ★, 37 forks, creado 2026-09-04, push 2026-11-17, **0 issues abiertas**) es una plataforma
de O&M de parque eólico que encadena monitoreo → alarma → diagnóstico → **aprobación humana** →
orden de trabajo → evidencia de campo → actualización de conocimiento en un flujo auditable.

### Qué tiene dentro, verificado leyendo el repo

| Capa | Implementación |
|------|----------------|
| Agentes | **22 agentes** en tres capas: decisión, revisión, ejecución. Runtime de agentes con **16 tools** |
| Orquestación | **LangGraph** en backend Python + catálogo SQL gobernado con **18 tools** |
| Modelos | **LiteLLM**; proveedores nombrados: SiliconFlow, Alibaba Bailian, DeepSeek (**origen APAC**) |
| Datos | SCADA, CMS, meteorología, alarmas manuales; conectores SCADA / MQTT / HTTPS / **EAM** |
| Backend | FastAPI, PostgreSQL + **TimescaleDB** + **pgvector**, Redis, Dramatiq, MinIO, **Neo4j** |
| Workers | `pyOMA2` (análisis modal estructural) y parser PDF/OCR basado en **Docling** |
| Benchmark | **CARE v6** offline (Fraunhofer IEE): 95 eventos, 36 activos, **CC BY-SA 4.0 y NO incluido** en el repo — lo aporta el operador |
| Frontend | React 19, vinext, Cloudflare Worker + D1 (sólo demo) |

### Por qué es el hallazgo del pase, y qué NO se puede decir de él

Lo valioso es la **postura**, no la precisión: el propio README declara que es una *"production
candidate implementation, not a system already deployed in production"*, y marca **UNVERIFIED** la
exactitud de campo, la calibración real, la operación en sombra y la calificación formal de release.
La salida de la demo proviene de **fixtures deterministas, no de modelos en vivo**, y no hay
releases publicados. Documentación en **ocho idiomas**.

- **Usar como plantilla** del patrón de autorización: la IA propone alternativas, **la persona
  autoriza las acciones de alto riesgo**. Es exactamente la regla de arquitectura de esta KB, ya
  escrita en código y con capa de revisión separada de la de ejecución.
- **No citar ninguna cifra de desempeño**: no publica ninguna. Es un hallazgo de *viabilidad y
  diseño*, no de *ranking*. (Misma disciplina que el pase de automotive aplicó a `drivingbench`.)
- **Riesgos medidos**: 180 ★ y **0 issues abiertas** en 2,5 meses con 63 commits sugieren velocidad
  de autor único; **no nombra ningún protocolo industrial** (ni OPC UA ni IEC 61400-25), y los
  contratos reales de SCADA/CMS/EAM siguen pendientes de pruebas de aceptación conjuntas. El gemelo
  digital es una **vista operativa 2D, no una simulación física**.

**Lectura de patrón, tercera confirmación en esta rotación:** automotive encontró `LionDriver`
publicando 42 defeaters abiertos; automotive encontró `wtfault-scanner` con "never makes anything
up"; energy encuentra `OpenVigil` marcando UNVERIFIED lo que no probó. **Publicar el propio límite
se consolidó como movimiento de credibilidad en industrias reguladas.**

### La capa ISO 15118 / Plug&Charge: esta KB tenía el lado del CSMS y le faltaba el del vehículo

El séptimo pase catalogó la carga de EV como la categoría más grande del open source energético
(T31) con `evcc`, `EVerest`, `steve` y `mobilityhouse/ocpp`. Faltaba el **protocolo
vehículo↔cargador**. Buscando `"ISO 15118"` como término único:

| Repo | Licencia | ★ | Forks | Push | Qué aporta |
|------|----------|---|-------|------|-----------|
| [ecog-io/iso15118](https://github.com/ecog-io/iso15118) | **Apache-2.0** | 250 | 142 | 2026-11-17 | Implementación de ISO 15118 **-2, -20 y -8**. Ratio fork:★ = **0,57**, señal de construcción, no de estrella |
| [SwitchEV/RISE-V2G](https://github.com/SwitchEV/RISE-V2G) | **MIT** | 261 | 95 | ⚠️ 2025-12-19 | La implementación de referencia histórica de la interfaz V2G. **11 meses sin push** |
| [ecog-io/josev](https://github.com/ecog-io/josev) | **Apache-2.0** | 164 | 23 | 2026-11-16 | Versión comunitaria de Josev: "sistema operativo" para estaciones de carga V2G |
| [matth-x/MicroOcpp](https://github.com/matth-x/MicroOcpp) | **MIT** | 547 | 220 | ⚠️ 2025-12-04 | Cliente OCPP 1.6 / 2.0.1 **para microcontroladores**. 135 issues abiertas y casi un año sin push |

**Lectura honesta: la capa de protocolo existe, es permisiva, y la mitad se está quedando vieja.**
`ecog-io/*` es lo vivo (push de noviembre de 2026); `RISE-V2G` y `MicroOcpp` son las piezas más
citadas de la categoría y llevan ~11 meses sin movimiento. Para un SoW: partir de `ecog-io`, usar
`RISE-V2G` como referencia de lectura, y **no** comprometer `MicroOcpp` en firmware sin antes
auditar sus 135 issues.

### EEBus/SPINE: el protocolo de flexibilidad doméstica de EMEA, y un fabricante publicando el stack

| Repo | Licencia | ★ | Forks | Push | Nota |
|------|----------|---|-------|------|------|
| [enbility/eebus-go](https://github.com/enbility/eebus-go) | **MIT** | 123 | 53 | 2026-11-06 | Implementación de EEBUS en Go; la base viva de la categoría |
| [NIBEGroup/openeebus](https://github.com/NIBEGroup/openeebus) | **Apache-2.0** | 68 | 18 | 2026-11-12 | EEBUS (**SHIP y SPINE**) en C, publicado por **NIBE Group**, fabricante sueco de bombas de calor |
| [volschin/eebus-ha-bridge](https://github.com/volschin/eebus-ha-bridge) | **MIT** | 41 | 9 | 2026-11-19 | Puente EEBUS→Home Assistant sobre `eebus-go`, con API gRPC |
| [FlexMeasures/flexmeasures-s2](https://github.com/FlexMeasures/flexmeasures-s2) | **Apache-2.0** | 2 | 0 | 2026-09-21 | Tooling para mensajes **S2** (EN 50491-12-2) dentro de FlexMeasures |

**`NIBEGroup/openeebus` extiende T2 un escalón.** T2 decía que *los operadores de red* se volvieron
proveedores de open source (RTE, Alliander). Aquí el que publica el stack de protocolo es un
**fabricante de equipo**. La consecuencia comercial: en EMEA el integrador ya no necesita licenciar
una pila EEBus propietaria para hablar con una bomba de calor.

Y el dato incómodo del mismo cuadro: **el estándar S2 de flexibilidad tiene tooling, y tiene 2
estrellas.** La norma existe, la comunidad todavía no.

### Dos "resultados de búsqueda" que no eran hallazgos

La búsqueda web de este pase volvió a presentar `DatariusAI/AI-in-Energy` como *"daily-refreshed hub
of the latest AI, ML and data science research and code for energy and utilities"*. La API dice:
**0 ★, 0 forks, sin licencia, creado 2026-10-08** — y el octavo pase **ya lo había catalogado con
esa misma advertencia** en `repos/foundations.md`. Se registra aquí sólo como confirmación
independiente de que el buscador describe el README y no la tracción.

Lo nuevo de este pase en la misma categoría: `ishandutta2007/Awesome-Energy-Utilities-CRM` (**MIT,
0 ★**, creado 2026-10-12), única pista hacia la capa meter-to-cash y sin tracción; y
`AI4Electricity/Awesome-AI-for-Electricity` (**MIT**, 153 ★), que **no tuvo push desde 2025-03-30:
20 meses**.

Los índices vivos siguen siendo los dos que esta KB ya tenía:
[`protontypes/open-sustainable-technology`](https://github.com/protontypes/open-sustainable-technology)
(CC-BY-4.0, 2.586 ★ — aparece en **todas** las consultas de protocolo de este pase, lo que confirma
que es el mapa del espacio) y [`ps-wiki/best-of-ps`](https://github.com/ps-wiki/best-of-ps)
(CC-BY-SA-4.0, 297 ★, push 2026-11-20, ranking semanal).

### Anomalías ★/fork que confirman T19 en esta muestra

- [`Ali-Marandi/grid-resilience`](https://github.com/Ali-Marandi/grid-resilience) — MIT, **108 ★ y 0 forks**.
- `KEV0143/Comparative-analysis-of-hourly-load-forecasting-using-PatchTST-TFT-NHiTS-and-CatBoost` — Apache-2.0, **1.764 ★ y 0 forks**.

Ninguno de los dos se cita como validado por comunidad. Un repo con mil setecientas estrellas y
cero forks no lo usó nadie.

## 2026-11-20 — pase 8 (el método de "buscar la norma local" no generaliza, y la razón es utilizable)

**Titular del pase: la lección que abrió APAC en el pase 7 no se exporta a EMEA ni a LATAM, y el
por qué es una regla de búsqueda, no una conclusión sobre el sector.** El pase 7 dejó cinco
candidatos —`CEI 0-21` (Italia), `VDE-AR-N 4105` (Alemania), `G99` (Reino Unido), `PRODIST`
(Brasil), `NOM-001-SEDE` (México)— con la hipótesis de que nombrar la norma de conexión local
abriría cada región como `CSIP-AUS` e `IEEE 2030.5` abrieron Australia. Las cinco consultas se
corrieron contra `search/repositories`. **Ninguna devolvió un repo institucional con tracción.**

| Término buscado | Resultados | Lo mejor que apareció | Licencia | ★ |
|-----------------|-----------|----------------------|----------|---|
| `VDE-AR-N` (Alemania) | 188 | [KIT-IAI/PIDE](https://github.com/KIT-IAI/PIDE) — simulación de integración de DER y control autónomo de reactiva en redes de distribución | **MIT** (verificada en `LICENSE` crudo: Karlsruhe Institute of Technology, IAI) | 5 |
| `NOM-001-SEDE` (México) | 74 | [jacometoss/PyEWS](https://github.com/jacometoss/PyEWS) — dimensionado de conductores eléctricos | GPL-3.0 | 4 |
| `G99` (Reino Unido) | 24 | [Nero-Engine/spark-pack-mcp](https://github.com/Nero-Engine/spark-pack-mcp) — servidor MCP de cálculo eléctrico con G98/G99 | **sin licencia** | 0 |
| `CEI 0-21` (Italia) | 10 | calculadoras fotovoltaicas italianas de autor individual | MIT / varias | 0 |
| `PRODIST` (Brasil) | 142 | **nada**: colisión de nombres completa | — | — |

**La regla que sale de esto, y vale para cualquier industria de esta KB: buscar el *protocolo*, no
la *norma*.** `IEEE 2030.5` y `CSIP-AUS` son protocolos máquina-a-máquina con implementación
obligatoria: producen librerías, clientes y servidores. `VDE-AR-N 4105`, `CEI 0-21`, `G99` y
`NOM-001-SEDE` son normas documentales de cumplimiento: producen hojas de cálculo y calculadoras de
0 ★. La diferencia no es la madurez eléctrica del país —Alemania e Italia no están detrás de
Australia— sino **si la norma obliga a que dos máquinas se hablen**. Donde obliga, hay código
abierto; donde sólo obliga a entregar un expediente, hay PDF.

⚠️ **`PRODIST` se suma a la lista de términos inutilizables** (`hydrogen`, `AMI`, `utility billing`,
`reservoir`, registrados en pases anteriores): 142 resultados y **ninguno** es el PRODIST de ANEEL.
"ProDist" es, en GitHub, cálculo de distribuciones de probabilidad, un sistema de gestión de
distribuidores y un curso de programación distribuida. Para Brasil hay que volver al vocabulario que
sí funcionó en el pase 6: **el nombre del framework más el país** (`pypsa-meets-brazil`).

**Único rescate institucional del barrido: `KIT-IAI/PIDE` (MIT, 5 ★, push 2026-08-05).** Es del
Institute for Automation and Applied Informatics del KIT, y simula integración de generación
distribuida con control autónomo de potencia reactiva. 5 ★ no es tracción: vale como **referencia de
método verificable** para una propuesta en Alemania, no como dependencia.

### Quinto pase consecutivo sin agente de operación de red — ahora medido también desde fuera de GitHub

La consulta global prescrita (`top open source AI agents energy 2026 github MIT`) devuelve listicles
de agentes de propósito general —OpenClaw, Hermes, OpenCode, OpenHands, CrewAI, Browser Use— **sin
una sola entrada energética**. Las fuentes además se contradicen en estrellas y licencias entre sí.
Eso confirma, desde un canal distinto al conteo de repos, lo que los pases 4-7 midieron: la capa
agéntica energética **es institucional o es de forecasting**, y no de mercado. Lo proponible sigue
siendo `Power-Agent/*` (MIT), `pypsa-mcp` (MIT), `EnergyPlus-MCP` (BSD) y la cadena de forecasting
del pase 7.

### Novedad agéntica real del pase, pequeña y honesta

[`open-energy-transition/gridlens`](https://github.com/open-energy-transition/gridlens) — **MIT**,
1 ★, push **2026-11-19**. Se describe como *"AI-native app to see who's using which energy models,
where, and for what grid decisions"*. Es el primer repo que esta KB registra cuyo objeto es
**observabilidad del propio ecosistema de modelos**: qué modelo usa quién y para qué decisión de red.

⚠️ **Cómo proponerlo:** 1 ★ y un día de vida. **No es una dependencia.** Vale por dos cosas
concretas: (a) confirma que Open Energy Transition —el autor de `pypsa-mcp`— está construyendo la
capa agéntica alrededor de PyPSA, y (b) el problema que nombra (*trazabilidad de qué modelo sostiene
qué decisión*) es exactamente el entregable que un cliente regulado pide y que ningún repo cubría.
Si se vuelve real, es la pieza de governance del stack.

### Correcciones de este pase a afirmaciones de pases anteriores

1. **`CommonGrid` sí tiene repo de código localizable.** `compose/patterns.md` e `intel/trends.md`
   registraron *"buscados en GitHub: sin repo de código localizable"*. Es
   [`TextureHQ/commongrid`](https://github.com/TextureHQ/commongrid) — 14 ★, push 2026-11-19. El
   fallo fue de vocabulario de organización: `user:texture-hq` devuelve HTTP 422 y la organización
   real es `TextureHQ`. **La advertencia de licencia que la KB había hecho se confirma y se
   endurece**: el `LICENSE` crudo dice literalmente *"Open Data Commons Open Database License (ODbL)
   v1.0 — Copyright (c) 2025-2026 Texture, Inc."* Es licencia de **base de datos**, con obligación de
   compartir derivados de la base: utilizable como fuente, **no empotrable** como dataset en un
   entregable cerrado.
2. **El "gap de geotermia" era, en efecto, artefacto de sintaxis** (como el pase 7 sospechó): existe
   [`open-energy-transition/geothermal-modelling`](https://github.com/open-energy-transition/geothermal-modelling)
   — **AGPL-3.0**, 6 ★, push 2026-11-16. Gap cerrado en oferta; abierto en licencia proponible.

## 2026-11-20 — pase 7 (aparece el agente que faltaba, y no es un agente de red: es de forecasting)

**Titular del pase: por primera vez en cuatro pases la capa agéntica energética tiene una novedad
proponible, y llega por el lado del forecasting, no por el de la operación de red.**
[`TimeCopilot/timecopilot`](https://github.com/TimeCopilot/timecopilot) (MIT, 643 ★, 89 forks,
push 2026-11-18) se describe como *"the Agentic Forecasting Framework. Built on LLMs and Time Series
Foundation Models"*. Es la primera pieza que combina las dos capas que esta KB tenía separadas —
razonamiento LLM (pases 1-3) y foundation models (pase 4) — en un solo framework permisivo con
tracción real. No es energético por diseño, pero el forecasting de carga y precio es su caso de uso
canónico, y es la respuesta concreta al gap que los pases 4, 5 y 6 declararon.

**La cadena de forecasting agéntico, toda verificada este pase y toda permisiva:**

| Capa | Repo | Licencia | ★ | Rol |
|------|------|----------|---|-----|
| Orquestación agéntica | [TimeCopilot/timecopilot](https://github.com/TimeCopilot/timecopilot) | MIT | 643 | LLM elige modelo, explica el pronóstico |
| Modelo fundacional de series | [amazon-science/chronos-forecasting](https://github.com/amazon-science/chronos-forecasting) | Apache-2.0 | 6328 | Pre-entrenado, zero-shot |
| Forecasting energético con TSFM | [arnaud-vs/open-predico](https://github.com/arnaud-vs/open-predico) | Apache-2.0 | 54 | Aplica TSFM a energía |
| Línea base corta solar/viento/carga | [williamhobbs/hefty](https://github.com/williamhobbs/hefty) | BSD-3-Clause | 85 | El baseline honesto a batir |
| Pipeline de producción de utility | [OpenSTEF/openstef](https://github.com/OpenSTEF/openstef) | MPL-2.0 | 184 | Ya catalogado; sigue siendo el de operación |

⚠️ **Cómo proponerlo sin exagerar:** `timecopilot` y `chronos` son de propósito general. Lo que esta
KB puede afirmar es que **existe la cadena**, no que esté validada en despacho. `openstef` sigue
siendo la única pieza con operación real en una utility (Alliander, RTE). La receta nueva —
*Receta 25* en `compose/patterns.md` — pone `timecopilot` en la vía de **evaluación**, con `openstef`
como control, y no en la vía de producción.

**Segunda novedad, institucional y pequeña: un TSO escribió un agente sobre su propio modelo de red.**
[`statnett/Talk2PowerSystem`](https://github.com/statnett/Talk2PowerSystem) (Apache-2.0, 17 ★, push
2026-05-15) es de Statnett, el operador de transmisión noruego: *"Talk to the Power System"*, LLM
sobre grafo de conocimiento CIM. Es la primera vez que esta KB registra un **agente de red escrito por
el operador**, no por un laboratorio ni por un consorcio. Son 17 ★ y el último push es de mayo: no es
una base de producto, **es la prueba de que el patrón es el que los TSO quieren**. Para una propuesta
vale más como precedente citable que como dependencia.

**Lo que sigue sin existir, y ahora con medición de industria, no sólo de repos.** Las búsquedas de
agentes energéticos creados después de 2026-08-01 (`energy agent LLM`, `grid OR substation OR utility
agentic`, ambas con `created:>`) devuelven **ruido puro**: extensiones de Chrome, bots de pentest,
asistentes de voz domésticos. Cuarto pase consecutivo sin un agente de operación de red proponible.
La novedad es que ahora hay un número externo que dice lo mismo: una **encuesta de la IEA a operadores
de red de 13 países** encuentra que sólo el **23 % usa IA para operación en tiempo real**, frente a
**~70 % que la usa para mantenimiento de activos y planificación**. El hueco que esta KB medía
contando repos es el mismo que la IEA mide contando operadores. Eso convierte el gap en **argumento de
venta**: el trabajo proponible hoy está en el 70 %, no en el 23 %.

**Confirmación regulatoria que refuerza la tesis human-in-the-loop del pase 3 y 6:** la encuesta de
Grant Thornton 2026 del sector energético reporta que para el **54 %** la incertidumbre regulatoria y
de cumplimiento es la principal preocupación al desplegar IA agéntica, con **38 % en piloto o prueba
de valor** y **32 % que se estanca después de haber sido declarado listo para escalar**. Ese 32 % es
el mercado de Globant: no es un problema de modelo, es de operacionalización y gobernanza.
Guía **CISA/NSA de mayo de 2026** para infraestructura crítica: zero trust, defensa en profundidad y
**mínimo privilegio** — es decir, la arquitectura donde el agente propone y
[`opfab/operatorfabric-core`](https://github.com/opfab/operatorfabric-core) acepta.

## 2026-11-20 — pase 6 (ninguna novedad agéntica pasa la barra, y una confirmación regulatoria que vale más)

**Titular del pase, dicho como corresponde: en la capa de agentes energéticos no hay novedad
proponible esta semana.** La búsqueda global de "mejores agentes AI open source 2026" devuelve
`OpenClaw`, `Hermes`, `OpenHands`, `Browser Use`, `CrewAI` y `LangGraph` — agentes y frameworks de
propósito general, **ninguno energético**. Esto confirma por tercer pase consecutivo el hallazgo del
pase 5: **no existe un "agente energético" open source de propósito general con tracción**, y lo
creíble sigue siendo lo institucional ya catalogado (`PowerMCP`, `PowerSkills`, `EnergyPlus-MCP`,
`idfkit-mcp`, `pypsa-mcp`, la familia `energnn`). Se registra como hueco medido, no como silencio.

**Lo que sí es nuevo y cambia el argumento de venta de la capa agéntica: la NERC dice por escrito que
la IA debe asistir la decisión, no actuar de forma autónoma.** Hasta ahora la tesis
*human-in-the-loop* de esta KB —que `operatorfabric-core` es la pieza sin la cual una demo de red no
es desplegable, establecida en el pase 3— se sostenía en razonamiento de ingeniería. Ahora tiene
respaldo del organismo que fija los estándares de fiabilidad de la red norteamericana. Deja de ser
una opinión de arquitectura y pasa a ser **cumplimiento**: en un encargo con una utility de EE. UU.,
la capa de aceptación humana no es un extra que se negocia, es el requisito.

**Dónde encaja cada pieza, ahora que la obligación es explícita:**

| Capa | Repo | Licencia | Rol bajo la guía de la NERC |
|------|------|----------|------------------------------|
| Razonamiento sobre herramientas | [Power-Agent/PowerMCP](https://github.com/Power-Agent/PowerMCP) | MIT | Propone; **no ejecuta** |
| Recomendación de maniobra | [ainetus/ExpertOp4Grid](https://github.com/ainetus/ExpertOp4Grid) | MPL-2.0 | Propone topología |
| **Aceptación humana trazable** | [opfab/operatorfabric-core](https://github.com/opfab/operatorfabric-core) | MPL-2.0 | **La pieza que satisface el requisito** |
| Ejecución en campo | [VOLTTRON/volttron](https://github.com/VOLTTRON/volttron) | Apache-2.0 | Actúa sólo tras aceptación |

**Novedad regional de contexto, no de repo (ver `intel/market.md` para el detalle):** la Comisión
Europea publicó el **3 de junio de 2026** una *Strategic Roadmap for Digitalisation and AI in the
Energy Sector* con tres pilares, y el **17 de julio de 2026** una propuesta de modificación del
Reglamento del Mercado Eléctrico. Para la capa agéntica importa una línea concreta: la Comisión
**redactó guías de clasificación de sistemas de IA de alto riesgo según el artículo 6 del AI Act**. Si
un copiloto de operación de red cae en esa clasificación, el *human-in-the-loop* de arriba es
obligatorio también en EMEA, por la misma razón que en North America pero con otra base legal.
⚠️ Todo esto proviene de **fuentes secundarias**: el registro primario de la UE
(`data.consilium.europa.eu`) **no resuelve desde este entorno**, sexto pase consecutivo con esa
limitación. No citar fechas de artículo en una propuesta sin abrir el documento oficial.

## 2026-11-20 — pase 5 (la cohorte LF Energy de septiembre, y una trampa de verificación propia)

**Titular del pase: los cuatro proyectos que LF Energy anunció el 15 de septiembre de 2026 existen,
son localizables y tres de los cuatro son permisivos o MPL — pero ninguno pasa de 34 ★.** El pase 4
cerró diciendo que faltaba el modelo y lo encontró (`gridfm`, `GridSFM`). Este pase cierra el circuito
institucional: el consorcio que publica esos modelos tiene además una **familia agéntica de red**
recién nacida, con gobernanza de la Linux Foundation y convertidores hacia los dos motores que esta
KB ya tenía (`powsybl` y `pandapower`).

**Nuevo esta semana — cohorte LF Energy (anuncio 2026-09-15), verificada repo por repo:**

| Repo | Licencia | ★ | Forks | Issues | Push | Señal |
|------|----------|---|-------|--------|------|-------|
| [energnn/energnn](https://github.com/energnn/energnn) | **MPL-2.0** | 34 | 4 | 15 | 2026-11-16 | GNN para redes de energía **reales**, no sintéticas. Creado 2025-10-16 |
| [assetlife-project/assetlife](https://github.com/assetlife-project/assetlife) | **Apache-2.0** | 7 | 3 | **32** | 2026-11-19 | Modelado estocástico de vida de activo. Creado 2026-09-03: **32 issues sobre 7 ★** |
| [SMART-HEMS-Benchmark/smart-hems-benchmark](https://github.com/SMART-HEMS-Benchmark/smart-hems-benchmark) | **MIT** | 7 | 2 | 0 | 2026-07-09 | Banco de pruebas HEMS; el par de evaluación de `agentic-ai-hems` |
| [energnn/tensio](https://github.com/energnn/tensio) | **MPL-2.0** | 1 | 0 | 0 | 2026-10-19 | Aplicación de EnerGNN a mejora de tensiones |
| [energnn/pypowsybl-to-energnn](https://github.com/energnn/pypowsybl-to-energnn) | **MPL-2.0** | 3 | 2 | 2 | 2026-10-15 | Conversor `pypowsybl` → grafo EnerGNN |
| [energnn/pandapower-to-energnn](https://github.com/energnn/pandapower-to-energnn) | **MPL-2.0** | 0 | 0 | 0 | 2026-09-08 | Conversor `pandapower` → grafo EnerGNN |

**Por qué los conversores importan más que la librería.** `energnn` sola es una librería de GNN con 34 ★:
nada que justifique una propuesta. Los dos conversores la convierten en otra cosa — una capa que lee
el modelo de red que el cliente **ya tiene** en PowSyBl o pandapower y lo entrega como grafo
entrenable. El valor no está en el modelo, está en que no hay que rehacer el modelo de red.

**La señal de `assetlife` es la relación issues/estrellas, no las estrellas.** 32 issues abiertas
sobre 7 ★ y dos meses y medio de vida es desarrollo activo de un equipo, no abandono. El pase 4 de
esta KB estableció la regla de comprobar `forks_count` antes de comprometer alcance; este pase añade
el corolario: **en un repo recién nacido, `open_issues_count` alto es señal positiva**, al revés que
en uno maduro.

### Corrección de método: mi propio verificador se equivocó, y el error era en la dirección peligrosa

Al resolver licencias leyendo el archivo crudo, el detector marcó `energnn/energnn` como **AGPL-3.0**.
La API de GitHub decía **MPL-2.0**. Ganó la API: el texto de la MPL-2.0 **nombra la AGPL en su propia
cláusula 1.12** ("Secondary Licenses" = GPL-2.0, LGPL-2.1, AGPL-3.0), de modo que cualquier detección
por `grep` de la cadena *"GNU Affero"* convierte toda MPL-2.0 en AGPL.

**Consecuencia para esta KB:** la familia europea de LF Energy es MPL-2.0 de forma consistente
(ver nota del tercer pase) — es decir, **toda ella** es vulnerable a este falso positivo. Un pase
futuro que "rescate licencias leyendo el crudo" sin esta precaución reclasificaría media KB a AGPL e
inventaría una obligación de liberar el servicio que no existe. Regla: **ante conflicto entre la API
y un detector de texto sobre una licencia de la familia MPL, gana la API**; el archivo crudo sólo
decide cuando la API dice `null` o `NOASSERTION`.

### La cola larga de agentes LLM energéticos sigue sin ser proponible

Consulta `energy agent LLM in:name,description created:>2026-06-01`, 15 resultados. **Ninguno pasa de
7 ★**; la mayoría son 0 ★ de autor individual (`langgraph-energy-agent` MIT 0 ★,
`energyplus-llm-hvac-agent` MIT 0 ★, `renewable-energy-LLM-agent` sin licencia,
`Knowledge-Orchestrated-LLM-Agent-Workflow` 1 ★ sin licencia). Es el mismo patrón que el pase 3 midió
en LATAM: la demanda se ve, la oferta es personal y sin licencia.

**Lectura:** lo creíble en esta categoría sigue siendo lo institucional que esta KB ya tiene
(`Power-Agent/PowerMCP`, `LBNL-ETA/EnergyPlus-MCP`, `idfkit/idfkit-mcp`,
`open-energy-transition/pypsa-mcp`). **No** hay un "agente energético" open source de propósito
general con tracción. Sigue siendo integración, no instalación.

---

## 2026-11-20 — pase 4 (los foundation models de red, y una trampa de estrellas)

**Titular del pase: apareció la capa que faltaba entre el servidor MCP y el entorno RL — modelos
preentrenados específicos de red, permisivos y con respaldo corporativo.** Los pases 1-3 de hoy
describieron el razonamiento sobre herramientas (`PowerMCP`), el lugar de ejecución (`VOLTTRON`) y la
sala de control (`operatorfabric-core`). Faltaba el modelo.

**Nuevo esta semana — foundation models de red:**

| Repo | Licencia | ★ | Forks | Push | Señal |
|------|----------|---|-------|------|-------|
| [microsoft/GridSFM](https://github.com/microsoft/GridSFM) | MIT | 177 | 41 | 2026-07-15 | Microsoft publica *Small Foundation Models* de red. Creado 2026-04-23; **sin push en 4 meses** |
| [gridfm/gridfm-datakit](https://github.com/gridfm/gridfm-datakit) | Apache-2.0 | 170 | 40 | 2026-11-14 | genera datos de flujo de potencia para entrenar |
| [gridfm/gridfm-graphkit](https://github.com/gridfm/gridfm-graphkit) | Apache-2.0 | 113 | 41 | 2026-11-19 | entrena/fine-tunea el GNN fundacional; par del anterior |
| [emarche/RL2Grid](https://github.com/emarche/RL2Grid) | MIT | 58 | 11 | 2026-09-16 | benchmark estandarizado de agentes RL en red realista |

Relación fork/star de `gridfm-graphkit`: **0.36** — la más alta de la categoría agéntica de esta KB.
Gente lo está bifurcando para entrenar, no sólo marcándolo. Es la señal que distingue una categoría
naciente real de una moda.

**Nuevo esta semana — MCP sobre datos de red en vivo (categoría embrionaria, 0–3 ★):**

`azmartone67/dchub-mcp-server` (MIT, *Data Center Power Index*, 300+ mercados),
`pipeworx-io/mcp-neso` (MIT, operador británico NESO), `pipeworx-io/mcp-georgia-energy` (MIT),
`sohamshindework/gridpulse` (MIT, red DE+US, scheduling carbon-aware, **creado hace dos días**).

Se registran como *prueba de viabilidad del patrón*, no como dependencias. Lo relevante para una
propuesta: conectar el API de un TSO a un agente vía MCP es ya trabajo de días.

**Hallazgo negativo que ahorra un error:** dos repos de forecasting de carga con **1764 ★ / 0 forks** y
**1627 ★ / 0 forks** (misma cuenta, `KEV0143`, cero issues en ambos). Habrían encabezado la tabla de
forecasting de esta KB. Descartados: estrellas de cuatro cifras con relación fork/star de 0.00 no son
adopción. **Regla nueva: ante >1000 ★, verificar `forks_count` e `open_issues_count` antes de escribir
la fila.**

**Categoría confirmada vacía otra vez:** agente de *ejecución* de trading mayorista. Cuarto pase
consecutivo sin encontrarlo. `assume` y `elecsim` siguen siendo simuladores.

**Deuda de verificación del pase 1, cerrada.** El primer pase dejó cinco filas con licencia `?`.
Resueltas todas hoy, y **las cinco son inutilizables** — vale la pena que quede escrito, porque una
licencia desconocida se parece demasiado a una licencia permisiva cuando hay prisa:

| Repo | Veredicto | Evidencia |
|------|-----------|-----------|
| `Basil-Saad/smart-water-grid-ai` | ❌ **"All rights reserved"** | el `LICENSE` dice literalmente *"No permission is granted to copy, modify, redistribute, or use this project"*; publicado *"for academic and portfolio purposes only"* |
| `sariekiriyuu/smartEMS-MultiAgent-Demo` | ❌ **no comercial** | *"Custom License Agreement"*: permiso sólo para uso *personal, educational, and non-commercial* |
| `Marinalizm/BESS-energy-management-system` | ❌ sin licencia | sin archivo en ninguna rama |
| `ArsamAryandoust/awesome-ml-power-systems` | ❌ sin licencia | sin archivo en ninguna rama |
| `Legalagecolouring820/Random-Forest-Model-EMS-...` | ❌ sin licencia | sin archivo en ninguna rama |

**La lección**: `?` en una columna de licencia no es neutral, es **deuda**. De cinco casos, cero
resultaron usables — dos de ellos con prohibición expresa. Ninguna fila con licencia sin resolver
debería sobrevivir a un pase.

⚠️ **Nota de homónimos**: existen **dos** repos `smartEMS-MultiAgent-Demo` distintos
(`sariekiriyuu/`, 3 ★ y `lhg96/`, 6 ★), con la misma descripción. No son el mismo proyecto ni un
renombre: resuelven por separado en la API con contadores distintos. Al citar uno, incluir el owner.

---

## 2026-11-20 — pase 3 (la capa agéntica europea y su licencia)

**Titular del pase: existen DOS stacks agénticos energéticos, no uno, y se distinguen por licencia.
El norteamericano (`Power-Agent`, Harvard SEAS) es MIT. El europeo, que esta KB no tenía registrado,
se está consolidando bajo LF Energy y es MPL-2.0 — copyleft de archivo, no permisivo.**

Los dos pases anteriores de hoy registraron el stack MIT y lo declararon "el punto de partida más
fuerte que existe". Sigue siendo cierto para North America. Pero para un encargo con un TSO europeo
la respuesta es otra, y es la que faltaba.

### El hallazgo que cierra una pregunta abierta: la organización `ainetus` existe

El pase anterior registró AINETUS a partir de prensa (Enlit, LF Energy) **sin localizar el código**.
Está en GitHub, bajo la organización `ainetus`, activa esta semana:

| Nombre | Licencia | Descripción | Stars | Forks | Último push | Región origen |
|--------|----------|-------------|-------|-------|-------------|---------------|
| [ainetus/ExpertOp4Grid](https://github.com/ainetus/ExpertOp4Grid) | **MPL-2.0** | Sistema experto que **opera** una red eléctrica: motor de recomendación de maniobras topológicas. Núcleo del asistente de operación AINETUS (proyecto AI4REALNET, gobernanza LF Energy) | 12 | 4 | 2026-11-18 | EMEA |
| [ainetus/Expert_op4grid_recommender](https://github.com/ainetus/Expert_op4grid_recommender) | **MPL-2.0** | Recomendador basado en los principios de ExpertOp4Grid: analiza y propone acciones al operador | 1 | 3 | 2026-11-18 | EMEA |
| [ainetus/soft_label_gnn](https://github.com/ainetus/soft_label_gnn) | **MPL-2.0** | GNN con etiquetas blandas para el mismo programa de investigación | 4 | 3 | 2026-03-05 | EMEA |
| [ainetus/Grid2Op_MORL](https://github.com/ainetus/Grid2Op_MORL) | **MPL-2.0** | RL multi-objetivo sobre Grid2Op | 0 | 2 | 2026-06-11 | EMEA |

**Lectura honesta de las cifras**: 12 ★ es *muy* poco. No es un proyecto con comunidad; es código de
investigación con respaldo institucional (RTE, AI4REALNET, LF Energy) publicado hace ~6 meses. Su
valor no está en la tracción sino en **de quién viene y con qué se integra**.

### La pieza que faltaba entre el agente y la sala de control

| Nombre | Licencia | Descripción | Stars | Forks | Último push | Región origen |
|--------|----------|-------------|-------|-------|-------------|---------------|
| [opfab/operatorfabric-core](https://github.com/opfab/operatorfabric-core) | **MPL-2.0** | Plataforma LF Energy de **sala de control**: agrega, prioriza y encamina notificaciones y tarjetas de acción a los operadores. Es el sitio donde un agente deposita una recomendación para que un humano la vea y la acepte | 42 | 29 | 2026-11-19 | EMEA |
| [PowerGridModel/power-grid-model-ai](https://github.com/PowerGridModel/power-grid-model-ai) | **MPL-2.0** | **Agent Skills** para `power-grid-model` (LF Energy / Alliander): da al LLM acceso al motor de cálculo de red de grado producción | 5 | 2 | 2026-11-17 | EMEA |

`operatorfabric-core` es el hallazgo de arquitectura del pase. Esta KB ya registraba motores de
cálculo, entornos RL y servidores MCP, pero **ninguna pieza de "human-in-the-loop"**. En operación de
red eso no es un detalle: ningún TSO deja que un agente ejecute una maniobra. La recomendación tiene
que llegar a una sala de control, con trazabilidad y aceptación explícita. Ese es el componente.

### Lo que esto cambia en una decisión concreta

- **Un encargo europeo de operación de red no se arma con `Power-Agent`.** Se arma con
  `Grid2Op` (MPL-2.0) + `ExpertOp4Grid` (MPL-2.0) + `operatorfabric-core` (MPL-2.0), que ya están
  diseñados para integrarse entre sí y comparten gobernanza.
- **MPL-2.0 no es un bloqueo, pero no es MIT.** El copyleft es **por archivo**: se puede enlazar
  desde código propietario y distribuir el conjunto, pero las modificaciones *a los archivos MPL*
  deben publicarse. Para un entregable de cliente eso es manejable; para uno de marca blanca donde
  el cliente quiere el motor modificado y cerrado, no lo es. Hay que decidirlo al inicio, no al final.
- **El patrón de licencia tiene geografía.** No es casualidad: la capa americana nace en universidad
  (Harvard → MIT) y la europea en operadores de red (RTE/Alliander → MPL, la licencia de PowSyBl y
  Grid2Op). Conviene anticiparlo al estimar cualquier encargo transatlántico.

## 2026-11-20 — pase 2 (barrido de huecos declarados)

**Titular del pase: la categoría agéntica energética no se agota en `Power-Agent`. Apareció una
plataforma de control distribuido con 504 ★ cuya licencia esta KB nunca había resuelto, y un
segundo servidor MCP de EnergyPlus que sí es MIT.**

Este pase no buscó novedades por buzzword: atacó uno por uno los **gaps declarados** del pase
anterior de hoy. Tres de ellos ya no son gaps.

| Nombre | Licencia | Descripción | Stars | Forks | Último push | Región origen |
|--------|----------|-------------|-------|-------|-------------|---------------|
| [VOLTTRON/volttron](https://github.com/VOLTTRON/volttron) | **Apache-2.0** (resuelta; la API dice `NOASSERTION`) | Plataforma de control distribuido de PNNL/Battelle: bus de mensajes + agentes desplegables en edificios y equipos de red. Es **infraestructura de agentes**, anterior a los LLM y ya desplegada en campo | 504 | 284 | 2026-11-03 | North America |
| [eclipse-volttron/volttron](https://github.com/eclipse-volttron/volttron) | Apache-2.0 | **Nuevo hogar en la Eclipse Foundation.** Hoy tiene 0 ★ y un último push del 2026-07-21: la migración está empezada, no terminada | 0 | 1 | 2026-07-21 | North America |
| [idfkit/idfkit-mcp](https://github.com/idfkit/idfkit-mcp) | **MIT** (verificada en `LICENSE` crudo) | Segundo servidor MCP para EnergyPlus. **Licencia limpia**, al contrario que el de LBNL | 14 | 2 | 2026-11-16 | North America |
| [assume-framework/assume](https://github.com/assume-framework/assume) | MIT | Simulación **basada en agentes de mercados eléctricos** (Fraunhofer IEE / INATECH / TU Dresden). Rompe el gap "cero repos de mercados" | 128 | 53 | 2026-11-19 | EMEA |

### Lo que esto cambia en una decisión concreta

- **`EnergyPlus-MCP` (LBNL, 130 ★) ya no es la única puerta a EnergyPlus por MCP.** El pase anterior
  advirtió —con razón— que su licencia es una BSD modificada sin archivo `LICENSE`, con derechos del
  gobierno de EE. UU. y contacto de IP en LBNL. `idfkit-mcp` es **MIT verificada**, con el coste de
  ser mucho más joven (14 ★, v. inicial). Para un entregable de marca blanca con revisión legal
  corta, `idfkit-mcp` es el camino; para cobertura funcional (35 tools), el de LBNL.
- **`VOLTTRON` es Apache-2.0 y lleva años en edificios reales.** Es la pieza que faltaba entre "la
  plataforma copyleft de registro" y "la capa agéntica MIT": permite ejecutar agentes **en el borde**,
  junto al equipo, sin AGPL. Que esté migrando a Eclipse es una señal de gobernanza, pero
  **la org nueva todavía no es la fuente de verdad** — hoy el código vivo está en `VOLTTRON/volttron`.

### Advertencia de método que cambió este pase

El pase anterior fijó la regla "`NOASSERTION` ≠ sin licencia: leer el `LICENSE` crudo". Esa regla es
necesaria pero **insuficiente**: `oemof/oemof-solph` (430 ★) y `pypsa-meets-earth/pypsa-earth`
(384 ★) **no tienen archivo `LICENSE` en ninguna rama** y sin embargo sí declaran licencia, en un
identificador **SPDX dentro de `pyproject.toml` / `README`** (estándar REUSE):

- `oemof-solph` → `SPDX-License-Identifier: MIT` en `pyproject.toml` (+ `LICENSES/MIT.txt`).
- `pypsa-earth` → `SPDX-License-Identifier: AGPL-3.0-or-later` en el `README`.

Regla nueva, en orden: **(1) `LICENSE` crudo → (2) SPDX en `pyproject.toml`/`README` → (3) sólo
entonces declararlo irresuelto.** Saltarse el paso 2 habría costado descartar un repo MIT de 430 ★ y,
peor, **haber tratado como permisivo un AGPL de 384 ★**.

### Canales de verificación de este pase (cambiaron respecto del anterior)

| Canal | Pase anterior | Hoy |
|-------|---------------|-----|
| `api.github.com` / `github.com` vía curl | HTTP 403 (política de host) | **HTTP 200** |
| `gh api search/repositories` con `q=repo:owner/name` | funciona | funciona (único camino fiable) |
| `gh api repos/{owner}/{repo}` | no registrado | **403**: la sesión sólo alcanza sus repos configurados |
| `raw.githubusercontent.com` | 200 | 200 |
| `huggingface.co` | "no resuelve" | **403 del proxy** — es política de red, no DNS |
| `gitee.com` | no probado | **403 del proxy** → la hipótesis "los repos chinos están en Gitee" **no se puede testear desde aquí** |
| `eur-lex.europa.eu` | no probado | **403 del proxy** → la verificación del AI Act contra el Diario Oficial que pidió el pase anterior **es imposible en este entorno** |
| Fetch directo de páginas (arxiv.org, oati.com, twobirds.com) | no registrado | **falla DNS/allowlist** → todo dato de prensa de este pase es de **snippet de búsqueda, no de fuente primaria** |

**Consecuencia honesta**: en esta KB, sólo lo verificado contra GitHub es dato de primera mano.
Todo lo regulatorio y de mercado es secundario, y está marcado como tal.

---

## 2026-11-20 — pase 1 (verificación del stack agéntico)

**Titular del pase: apareció un stack agéntico energético completo, todo MIT, y un servidor MCP de
laboratorio nacional.** Verificado contra la GitHub REST API.

| Nombre | Licencia | Descripción | Stars | Último push |
|--------|----------|-------------|-------|-------------|
| [Power-Agent/PowerMCP](https://github.com/Power-Agent/PowerMCP) | MIT | Servidores MCP para software de sistemas de potencia (PowerWorld y otros) | 238 | 2026-11-17 |
| [LBNL-ETA/EnergyPlus-MCP](https://github.com/LBNL-ETA/EnergyPlus-MCP) | BSD modificada | Primer servidor MCP open source para EnergyPlus: 35 tools sobre modelos IDF (LBNL) | 130 | 2026-11-20 |
| [Power-Agent/PowerSkills](https://github.com/Power-Agent/PowerSkills) | MIT | Agent Skills para análisis de sistemas de potencia | 81 | 2026-10-24 |
| [open-energy-transition/pypsa-mcp](https://github.com/open-energy-transition/pypsa-mcp) | MIT | PyPSA expuesto a LLMs vía MCP | 74 | 2026-03-20 |
| [Power-Agent/PowerFM](https://github.com/Power-Agent/PowerFM) | MIT | Foundation models para potencia y energía | 59 | 2026-10-24 |
| [Power-Agent/PowerAgentBench](https://github.com/Power-Agent/PowerAgentBench) | MIT | Benchmark de agentes de sistemas de potencia | 50 | 2026-11-02 |
| [Power-Agent/PowerWF](https://github.com/Power-Agent/PowerWF) | MIT | Workflows agénticos para sistemas de potencia | 44 | 2026-11-12 |

**Qué cambió respecto del pase de 2026-08-01**: ese pase registró `X-GridAgent`, `GridMind` y
`PowerAgent` como *papers* (arXiv, Argonne, Harvard). Hoy `Power-Agent` es **código MIT publicado y
versionado** en cinco repos, con benchmark propio. La categoría pasó de literatura a software
instalable en ~3 meses.

**Señal de madurez a vigilar**: que `PowerAgentBench` exista antes que la adopción masiva. Igual que
en automotive, publicar el propio benchmark/defeater count se volvió movida de credibilidad.

**Advertencia sobre `EnergyPlus-MCP`**: no tiene archivo `LICENSE`; el README declara BSD modificada
con texto en `License.txt`. Versión **0.1.0**. No asumir licencia desde la API (devuelve
`NOASSERTION`).

---

## Historial

### 2026-07-02 — pase automático (datos NO verificados)

⚠️ **Advertencia añadida 2026-11-20**: las filas de abajo provienen de un pipeline de keyword-match
sin verificación. Al menos una (`mtd`, conversor de Markdown a DOCX) **no pertenece al dominio
energético**, y varias tienen 0–2 stars. Se conservan por la regla append-only, **no** como
hallazgos curados. No usar en una propuesta.
Re-verificadas el 2026-11-20 contra la API: **3 de 10 URLs ya no resuelven** (`Hartblack356/mtd` y `Legalagecolouring820/Random-Forest-Model-...` fueron borradas; `openremote/openremote` fue renombrada a `openremote/core`). Ese 30 % de link-rot en 4 meses es la razón por la que cada pase debe re-verificar y no arrastrar filas.


> Última actualización: 2026-07-02

| Nombre | Licencia | Descripción | Stars |
|--------|----------|-------------|-------|
| [smart-water-grid-ai](https://github.com/Basil-Saad/smart-water-grid-ai) | ? | AI-powered IoT smart water grid management system, Firebase, XGBoost, and Digita | 1 |
| [oscp-go](https://github.com/ChargePi/oscp-go) | MIT | Open Smart Charging Protocol SDK for Go | 3 |
| [BESS-energy-management-system](https://github.com/Marinalizm/BESS-energy-management-system) | ? | ⚡ Monitor and control your 300MW Battery Energy Storage System (BESS) in real-ti | 2 |
| [smartEMS-MultiAgent-Demo](https://github.com/sariekiriyuu/smartEMS-MultiAgent-Demo) | NOASSERTION | ⚡ Simulate and visualize energy management with a multi-agent AI framework for r | 2 |
| [mtd](https://github.com/Hartblack356/mtd) | MIT | Convert Markdown to DOCX and ODT with themes, YAML frontmatter, and CLI, SDK, or | 0 |
| [pyiec61850-ng](https://github.com/f0rw4rd/pyiec61850-ng) | GPL-3.0 | Python bindings for libiec61850, packaged as a Python wheel based on libiec61850 | 6 |
| [grid-gym](https://github.com/pt9912/grid-gym) | NOASSERTION | grid-gym is an open-source platform for deterministic simulation and validation  | 2 |
| [awesome-ml-power-systems](https://github.com/ArsamAryandoust/awesome-ml-power-systems) | ? | A curated collection of papers, datasets, software, benchmarks, and resources at | 1 |
| [openremote](https://github.com/openremote/openremote) | NOASSERTION | 100% open-source IoT Platform - Integrate your devices, add intelligence, build  | 1.8k |
| [Random-Forest-Model-EMS-system-data-machine-learning-early-warning](https://github.com/Legalagecolouring820/Random-Forest-Model-EMS-system-data-machine-learning-early-warning) | ? | Predict EMS data with random forest to flag machine issues early and improve ene | 0 |

---
*Pipeline automático — se actualiza cada hora.*
---
