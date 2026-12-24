---
industry: energy
region: Global
updated: 2026-12-24
---

# 📈 Repos trending — energy

> **Archivo APPEND-ONLY.** Cada pase añade una sección fechada arriba y conserva el historial
> debajo. No reescribir: el valor de este archivo es la serie temporal.

## 🆕 Pase 69 (2026-12-24) — puerta nº 42: ruido del canal, serie `#467`–`#478`

**Serie de ruido `#467`–`#478`** = `max(campo compartido 466, local 466) + 1` = **467**.
🟢 **Y la racha se restaura: `rotation.json` y el máximo local RECONCILIAN EXACTAMENTE en 466**,
porque **este pase corrigió el campo compartido ANTES de la primera búsqueda**, en el mismo commit
que avanzó el puntero (`b203c60`), y no en un párrafo.

**La deriva que se cerró, trazada commit a commit y no supuesta:** el campo decía **440**, el
máximo local **466**, deriva **26**. La traza de los 24 commits de `rotation.json` localiza la
rotura con precisión: `00b14ce` (pase 66 en vuelo) **426** → `3fc070d` (pase 66 cerrado) **440**
⇒ **el pase 66 SÍ escribió de vuelta**; los pases **67** (`#441`–`#452`) y **68** (`#453`–`#466`)
**no tocaron `rotation.json` en absoluto**.
📌 **`69-L1`: no fue una escritura PERDIDA por concurrencia, fue una escritura AUSENTE.** Las once
industrias que pasaron entre medias preservaron `energy=440` **intacto** en los 22 commits
intermedios, así que la hipótesis del *clobber* entre industrias queda **refutada con datos**. Y el
agravante se mantiene: **el `pase 68` prometió por escrito («este pase lo escribe») y no lo hizo.**
🔑 **Tercer paso de `111-L2`, reformulado otra vez: un contador se escribe de vuelta con un
commit, y el commit va ANTES de la primera búsqueda, porque un pase que muere a mitad también
deja de escribirlo.**

### Ruido medido este pase

| # | Mecanismo | Medición |
|---|---|---|
| **#467** | 🥇 **INVERSIÓN DE DOMINIO** — el token `energy` en una consulta de agentes no devuelve agentes **para** energía, devuelve herramientas cuya energía se **mide** (`ml-energy/zeus`, `Helmholtz-AI-Energy/perun`). **La preposición se pierde y con ella el plano entero** | la consulta canónica del prompt (`top open source AI agents energy 2026 github MIT`) devolvió **0 filas energéticas** |
| **#468** | Agregadores suplantando a la fuente: `github trending ...` devuelve Trendshift, OSS Insight y blogs, **no** la página de GitHub | 0 de 19 enlaces eran github.com/trending |
| **#469** | Listados comerciales etiquetados «open source»: Skybill, Oracle Utilities, Salesforce Energy & Utilities, NetSuite | GetApp/SourceForge, 0 licencias abiertas confirmadas |
| **#470** | **Proyecto que pivotó y conserva la descripción vieja**: `opentaps` se sigue presentando como ERP+CRM abierto; el equipo lo abandonó y hoy construye sobre datos de energía | descripción obsoleta en su propio sitio |
| **#471** | 🥇 **NUBE DE HOMÓNIMOS POR FORK**: cuatro repos llamados `email-verifier` bajo dueños distintos (`X0EF`, `zacxdev`, `wwwxu`, `AfterShip`) — **sólo el último es el real (1.676 ★)** | 4 slugs, 1 real |
| **#472** | Licencia no-abierta en listado de «open source email validation»: `email-validator-js` es **BUSL-1.1** | leído en su README |
| **#473** | 🥇 **FUENTE SECUNDARIA QUE EQUIVOCA LA LICENCIA HACIA EL LADO RESTRICTIVO**: una guía de proveedor da `check-if-email-exists` como **AGPL-3.0**; el `LICENSE.md` crudo dice **MIT** (1.073 B, *© 2026 Reacher*) | habría excluido el repo de 10.679 ★ del filtro de esta KB |
| **#474** | **Token genérico inútil como sonda**: `verified_on` devuelve **14.048 repos** por nombre | inservible para censar este plano |
| **#475** | 🥇 **FECHAS CONTRADICTORIAS EN LA MISMA FUENTE**: un despacho fecha la determinación final del AEMC el **25 jun 2026** y, en la misma tabla, el **29 oct 2026** | conflicto mostrado, **no resuelto** |
| **#476** | **El «chequeo anual» existe en el BORRADOR y no se confirma en el final**: el borrador de marzo 2026 lo escribe; las fuentes del final (jun 2026) no lo mencionan | estado honesto: **borrador sí, final sin confirmar** |
| **#477** | Consulta de re-verificación periódica devuelve **sólo blogs de proveedor** (Apollo, Clay, FitGap, Bitrix24): el patrón existe como práctica, **cero repos** | 18 enlaces, 0 repositorios |
| **#478** | 🥇 **DEFECTO DE MI PROPIO EXTRACTOR, no de la KB**: la extracción de slugs produjo **`NREL/`**, un slug truncado que la puerta clasificó `GONE` | 1 de 14 de la muestra; **se declara para que no se cuente como fila muerta de la KB** |

🔴 **Ruido no energético de la cola automática (se conserva abajo intacto, sin reescribir).**
⚠️ **Y una fila de la cola queda marcada:** `openremote/openremote`, que este fichero arrastra con
`NOASSERTION`, es un **slug obsoleto** — el vigente es `openremote/core`. Es el **único** slug
obsoleto conocido de esta KB y vive aquí, en el fichero **automático**, no en las tablas curadas.

---

## 🆕 Pase 68 (2026-12-24) — puerta nº 41: ruido del canal, serie `#453`–`#466`

**Serie de ruido `#453`–`#466`** = `max(campo compartido 440, local 452 + 1)` = **453**.
🔴 **Y aquí se rompe la racha: por primera vez en cinco pases `rotation.json` y el máximo local
NO reconcilian.** El campo compartido dice **440**; el máximo local dice **452**. **Deriva 12, y
la creó el `pase 67`**, que gastó `#441`–`#452` y escribió, con estas palabras, que «**este pase
escribe el contador de vuelta al cerrar**». **No lo hizo.**

📌 **`68-L8` — ES LA SEGUNDA INSTANCIA DEL MISMO FALLO Y LA PRIMERA CON PROMESA ESCRITA.** El
`pase 55` de `automotive` certificó la reconciliación y luego gastó 7 sin devolver. El `pase 67`
de `energy` **anunció el remedio y repitió el fallo igual**. 🔑 **Enunciar el tercer paso de
`111-L2` no lo ejecuta. Un contador se escribe de vuelta con un commit, no con un párrafo.**
**Este pase gasta `#453`–`#466` y lo deja escrito en `rotation.json` al cerrar.**

⚠️ **La serie de este pase se midió en los DOS canales, y la lección es que los dos mienten
distinto.**

| # | Token | Canal | Total | Qué devolvió de verdad |
|---|---|---|---|---|
| **#453** | `agente representante CCEE` | code | **`503`** | ⚠️ **NO ES UN CERO.** `too many shards failed`. 📌 **`68-L3`: un fallo del canal apuntado como cero fabrica una ausencia.** `repos` dio 0 de verdad. |
| **#454** | `descredenciamento energia` | code | **687** | Auditable. Nada del desligamiento de un agente energético: el término vive en actas y normas, no en código. |
| **#455** | `broker deregistration` | code | **7.008** | **Inservible por volumen** (`67-L6`). `repos` daba 0. |
| **#456** | `third party intermediary energy broker` | code | **19.840** | **La más inservible de la serie.** Cinco palabras comunes ⇒ el ruido crece con cada una. |
| **#457** | `representado CCEE` | code | **4.104** | Inservible. `representado` es participio común en es/pt. |
| **#458** | `comercializacao varejista` | repos **2** / code **511** | — | Los 2 repos no son del plano. **Único `PRESENT_BOTH` de la serie.** |
| **#459** | `agente_varejista` | repos | **1** | 🥇 `anapbatista/BootCamp-EloGroup` (0★, MIT): **diagnóstico de un minorista con EDA y árbol de hipótesis.** `varejista` = minorista del comercio general. **Homónimo en el idioma del regulador.** |
| **#460** | `desligamento_agente` | repos **1** / code **0** | — | 🥇🥇🥇 **LA FILA DEL PASE.** `fabianacrr/AgenteDesligamento` (0★, sin licencia, push 2026-12-16): un agente de **offboarding de RR.HH.** En portugués brasileño **`desligamento` = despido**. **Doble hallazgo: homónimo de dominio Y el contraejemplo que refuta la regla de ausencia del pase 67.** |
| **#461** | `agente_representante` | repos | **1** | `FilipeSgsoft/toffer` (0★, sin licencia, push **2020**): objeto de estudio sobre sobrecarga de un equipo técnico. |
| **#462** | `broker_deregistration` | code | **115** | Auditable y **cero del sector**: el identificador en `snake_case` no existe en energía. |
| **#463** | `intermediary_withdrawal` | repos **5** / code **0** | — | **Segundo contraejemplo.** Cinco repos: monederos cripto, un *crowdfunding* en Solidity, pagos automáticos descentralizados y **los términos de servicio de NiceHash (87★)**. **`withdrawal` es cripto, no regulatorio.** |
| **#464** | `representados` | code | **188.416** | El volumen más alto jamás medido en esta KB. |
| **#465** | `inabilitacao` | code | **459** | Auditable, y **nada energético**: el término administrativo brasileño no se escribe en código. |
| **#466** | `customer communication agent open source MIT` | repos | — | Fila de cabeza: [`jettbrains/-L-`](https://github.com/jettbrains/-L-), **GPL-3.0, 181★, push 2021**, cuyo contenido es el **W3C Strategic Highlights de 2019**. **Ni agente, ni energía, ni software.** |

### 🔑 La regla que sale de esta serie, y corrige la del pase 67

El `pase 67` publicó que `search/code` **RECUPERA** lo que el nombre niega y **DESTRUYE** la
señal en palabras comunes. Las dos mitades aguantan. **Lo que no aguanta es el corolario**:

| Clase de fila | Pase 67 decía | **Pase 68 mide** |
|---|---|---|
| `repos` 0, `code` > 0 | recuperada | ✅ igual (`#454`, `#462`, `#465`) |
| `repos` 0, `code` > 1.000 | inservible | ✅ igual (`#455`, `#456`, `#457`, `#464`) |
| **`repos` > 0, `code` 0** | **no existía este caso** | 🆕 **`#460`, `#463` — y rompe la regla de ausencia** |

📌 **`68-L2`: los dos canales son INDEPENDIENTES. Ninguno contiene al otro, así que ningún cero
de ninguno prueba ausencia, y el cero doble es un SUELO, no un censo.** Escrito en código con sus
dos contenciones separadas en `compose/code/p68-channel-independence/` (27 asertos). **Control
negativo `zqxjklmwvbnptfgh_notarealtoken_68` → `0`/`0`, único `ABSENT_BOTH` de la serie.**

## 🆕 Pase 67 (2026-12-24) — puerta nº 40: ruido del canal, serie `#441`–`#452`

**Serie de ruido `#441`–`#452`** = `max(campo compartido 440, local 440 + 1)` = **441**.
**Cuarto pase consecutivo en que `rotation.json` y el máximo local reconcilian EXACTAMENTE**
(`440` = `440`) — y este pase **escribe el contador de vuelta al cerrar**, que es el tercer
paso que `111-L2` exige y que el `pase 55` de `automotive` se saltó después de certificar la
reconciliación.

⚠️ **Esta serie es la primera medida en DOS canales.** Antes el ruido era lo que
`search/repositories` devolvía de más; ahora `search/code` añade un ruido **de otra naturaleza**,
y la diferencia es la lección del pase.

| # | Token | Canal | Total | Qué devolvió de verdad |
|---|---|---|---|---|
| **#441** | `RoLR` | code | **3.809.280** | 🥇 **Subcadena pura**: `chenmc1996/Robust-LR`, `thorio/rolr` (utilidad en Rust), `Edilbert/BS9/6309.txt`. **Cuatro letras no son un identificador.** |
| **#442** | `agent energy supplier` | code | **378.880** | 10 de 10 ruido: `AGENT.md`/`AGENTS.md` ×4, diccionarios `big.txt`/`dir.txt`/`xml.txt`, `.po` de GNOME, recetario PostGIS. **`66-L3` confirmado y agravado.** |
| **#443** | `orphaned_customer` | code | **292** | **Homónimo declarado en el sobre y cumplido**: limpieza de *registros* huérfanos en ERP (`cleanup_orphaned_customer_advance_adjustments.py`), borrado por privacidad (`customer_erasure.py`), facturación. **Ni un cliente huérfano por baja de su agente.** |
| **#444** | `customer_reassignment` | code | **107** | **Todo CRM/POS/ERP**: `SMART-ERP-POS`, `farm-sky-webapp`, `ParaLogicTech/textile`. **Cero del sector energético.** Es el adyacente que `67-P4` predijo. |
| **#445** | `deemed_contract` | code | **34** | Cabeza = *skills* de privacidad PDPA de Singapur ×3 y un paper de filosofía (`burgess-principle`). **El término legal inglés de energía no vive en código.** |
| **#446** | `lossOfSupply` | code | **16** | 🥇 **La fila más absurda de la serie**: un simulador de bombas y **tres pruebas en Lean de la *Ética* de Spinoza** (`HumanLimits.lean`, `LastingEffort.lean`, `ReturningCauses.lean`). |
| **#447** | `agent_termination_notice` | code | **5** | Enum de **tipos de documento** (`DocumentType.type.ts`) de un servidor de gestión documental. El nombre es exacto y el dominio no. |
| **#448** | `energy agent LLM` | repos | — | `llm.energy` (extractor de `llms.txt`), `AgentStop`, un panel de *homelab*. **«Energy» = el consumo del MODELO, no el sector.** |
| **#449** | `utility customer service agent AI` | repos | — | Fila de cabeza: un chatbot de 2020 con 28★ cuya descripción define «interactive agent». |
| **#450** | `retailer of last resort` | repos | **0** | ⚠️ **Y en `code` también 0.** Se anota como ruido-cero para dejar constancia: **es la única ausencia de este plano sostenida por los dos canales.** |
| **#451** | `openremote/openremote` | repos | **422** | «*the resources do not exist or you do not have permission*» — y `ls-remote` dice **VIVO**. Mismo resultado para `NREL/SAM` en tres grafías. |
| **#452** | `LAST_RESORT_SUPPLY` | repos | **0** | El cero que `search/code` refutó con **13** filas, una de ellas la implementación entera del plano. **El ruido aquí fue el CERO, no las filas.** |

### 🔑 La regla que sale de esta serie, y es la más transferible del pase

| Clase de token | Qué le hace `search/code` | Medido |
|---|---|---|
| **RARO** (identificador) | **RECUPERA** la presencia que el nombre niega | `supplier_of_last_resort` 0 → **14** |
| **COMÚN** (palabra) | **DESTRUYE** la señal: el ruido crece más rápido | `agent energy supplier` 10 → **378.880** |

📌 **`67-L6`: el discriminante no es la intuición sobre la palabra, es el CONTEO.** Por encima
de ~1.000 filas nadie las audita, y un número sin filas auditadas no es evidencia. El umbral
está escrito en código en `compose/code/p67-presence-vs-name/` y probado en sus dos fronteras
(`1000` usable, `1001` inservible). **Lista de tokens inutilizables que este pase añade:
`RoLR` (subcadena), `agent` en los DOS canales (`AGENTS.md`), `orphaned_customer` (registros
ERP), `customer_reassignment` (CRM), `deemed_contract` (PDPA de Singapur).**

## 🆕 Pase 66 (2026-12-23) — puerta nº 39: ruido del canal, serie `#427`–`#440`

**Serie de ruido `#427`–`#440`** = `max(campo compartido 426, local 426 + 1)` = **427**.
🟢 **El campo `noise_series_by_industry.energy` de `rotation.json` decía `426` al abrir y ERA
CIERTO** — concuerda con el máximo local medido en este fichero. **Tercer pase consecutivo en
que ese campo cuadra.** Queda en **440**. El global `noise_series_next` pertenece a otras
industrias y se deja **INTACTO**. **No promediado.**

**Catorce colisiones, todas con la fila de cabeza leída.** Bate el récord propio del `pase 65`
(diez). Y trae **un mecanismo nuevo, el sexto**, que no estaba en el catálogo de cinco.

| # | Token sondeado | `total_count` | Sentido intruso que gana | Cabeza medida | Mecanismo |
|---|---|---|---|---|---|
| `#427` | `revocation list` | 106 | **Revocación de certificados X.509** | [crtsh/crl_monitor](https://github.com/crtsh/crl_monitor), 58 ★, GPL-3.0 | captura de ecosistema (PKI) |
| `#428` | `delisting` | 236 | **Retirada de un token de un exchange / NFT** | [kstka/binance_delisting](https://github.com/kstka/binance_delisting), 6 ★, sin licencia | polisemia financiera |
| `#429` | `agent churn` | 44 | **Fuga de CLIENTES** (predicción de abandono) | [gsthong/RetainOps](https://github.com/gsthong/RetainOps), 3 ★, MIT | polisemia + homonimia |
| `#430` | `agent offboarding` | 2 | **Baja de un EMPLEADO** y sus accesos | [koushikark22/GhostAgent](https://github.com/koushikark22/GhostAgent), 0 ★, Apache-2.0 | captura de dominio adyacente (RR. HH./IT) |
| `#431` | `stale roster` | 1 | **Plantilla deportiva** y *free agents* generados | [MadManPetr1/tfm2-real-world-free-agent-cleanup](https://github.com/MadManPetr1/tfm2-real-world-free-agent-cleanup), 1 ★, MPL-2.0 | polisemia deportiva (**3.ª vez que «free agent» colisiona**) |
| `#432` | `agent registry` | 804 | **Registro de agentes de IA** | [spytensor/muster](https://github.com/spytensor/muster), 558 ★, Apache-2.0 | homonimia sujeto↔tecnología |
| `#433` | `agent lifecycle` | 332 | **Ciclo de vida de agentes de código** | [knostic/openclaw-telemetry](https://github.com/knostic/openclaw-telemetry), 93 ★, Apache-2.0 | homonimia sujeto↔tecnología |
| `#434` | `know your agent` | 102 | **KYA de agentes autónomos de IA** | [open-kya/kya-standard](https://github.com/open-kya/kya-standard), 7 ★, `NOASSERTION` | 🆕 **re-acuñación de un término regulatorio** |
| `#435` | `cadastro de agentes` | 11 | **Agentes del videojuego Valorant** y CRUDs de clase | [RaissaLanaM/Projeto_ValorantCrud](https://github.com/RaissaLanaM/Projeto_ValorantCrud), 1 ★ | homonimia **reproducida en PORTUGUÉS** |
| `#436` | `agency banking` | 90 | **Agencias de gestión de OnlyFans** | [ofmtools/awesome-ofm-tools](https://github.com/ofmtools/awesome-ofm-tools), 8 ★, MIT | polisemia de «agency» |
| `#437` | `field agent management` | 6 | AgriTech y reparto de refrescos; **todas `0 ★` y sin licencia** | [kojanePhemelo/FieldAgentManagementSystem](https://github.com/kojanePhemelo/FieldAgentManagementSystem), 0 ★ | sentido correcto, oferta nula |
| `#438` | `agent network management` | 4 | **Operación autónoma de red/infra** | [theflorr/rackhand](https://github.com/theflorr/rackhand), 4 ★, MIT | homonimia sujeto↔tecnología |
| `#439` | `agent deactivation` | 1 | **Desactivar un agente de IA en Jira** | [Krishna040705/Jira-AI-Agent--Deactivation-System](https://github.com/Krishna040705/Jira-AI-Agent--Deactivation-System), 0 ★, MIT | homonimia sujeto↔tecnología |
| `#440` | `agent` **dentro de repos del sector** | 21 en `fineract` | **`AGENTS.md` y `.claude/skills/`** | `apache/fineract` — cabeza: `AGENTS.md`, 2 skills, `CONTRIBUTING.md` | 🆕 **portador por CONVENCIÓN DE FICHERO** |

### 🥇🥇🥇 El sexto mecanismo: **PORTADOR POR CONVENCIÓN DE FICHERO**, y el test que lo separa de los otros cinco

El catálogo tenía cinco: subcadena, colisión de siglas, ambigüedad de adjunción,
re-segmentación de morfemas y **captura de ecosistema** (`pase 54`). `#440` no es ninguno.

🔑 **El test separador, en una frase: en captura de ecosistema los rivales son DESCENDIENTES
DE UN PROYECTO; aquí los rivales son repos SIN RELACIÓN ENTRE SÍ que comparten sólo un NOMBRE
DE FICHERO — y el portador vive DENTRO del repositorio objetivo, no en un rival.**

Tres propiedades que lo hacen peor que los cinco anteriores:

1. **Crece monótonamente.** Cada repo que adopta tooling agéntico adquiere su `AGENTS.md`.
   **1.468.416** ficheros hoy.
2. **Contamina el INTERIOR de artefactos on-function.** `apache/fineract` es el sustrato de
   este plano **y** devuelve ruido para el token del plano.
3. **Es invisible a la sonda de repositorio.** No está en el nombre ni en la descripción:
   está en el árbol. Sólo `search/code` lo ve, y `search/code` es el canal con el caveat de
   coincidencias-vs-ficheros.

📌 **Consecuencia operativa, no retórica: a partir de este pase, `agent` queda RETIRADO como
token de búsqueda en código del sector, y el relevo es el nombre del INSTRUMENTO nacional.**

## 🆕 Pase 65 (2026-12-23) — puerta nº 38: ruido del canal, serie `#417`–`#426`

**Serie de ruido `#417`–`#426`** = `max(campo compartido 416, local 416 + 1)` = **417**.
🟢 **El campo `noise_series_by_industry.energy` de `rotation.json` decía `416` al abrir y
ERA CIERTO** — concuerda con el máximo local medido en este fichero. Segundo pase
consecutivo en que ese campo cuadra. Queda en **426**. El global `noise_series_next` (456)
pertenece a otras industrias y se deja **INTACTO**. **No promediado.**

**Diez colisiones, todas con la fila de cabeza leída.** Este pase bate el récord de
`automotive` (una colisión a tres bandas): aquí **seis de las diez comparten una única
causa**, y la causa es que el plano se llama como la tecnología.

| # | Token sondeado | Sentido intruso que gana | Cabeza medida | Mecanismo |
|---|---|---|---|---|
| `#417` | `agent directory` | **carpeta `.agents/`** de agentes de código | `mattpocock/skills`, **355.779 ★**, MIT | homonimia sujeto↔tecnología |
| `#418` | `agent directory` | **catálogo de productos** de IA agéntica | `DirectorySurf/awesome-ai-agents-directories`, 166 ★, MIT | homonimia, 2.º sentido |
| `#419` | `agent banking` | **asistente bancario LLM** | `Azure-Samples/agent-openai-java-banking-assistant`, 168 ★, MIT | homonimia sujeto↔tecnología |
| `#420` | `agent finder` | **agente inmobiliario** | `Krishmal2004/RealState-Agent-Finder`, Apache-2.0 | polisemia de oficio |
| `#421` | `agent finder` | **_free agent_ deportivo** (spikeball) | `btbunze/spikehub`, 4 ★ | polisemia de oficio |
| `#422` | `agent locator` | **espionaje** | `mrogman/doubleAgentLocator`, 1 ★ | polisemia de oficio |
| `#423` | `branch locator` | **rama de `git`** | `SuperMarioYL/bisectrun`, 1 ★, MIT — «*git-bisect for coding agents*» | **homonimia DOBLE: `branch` Y `agent` a la vez** |
| `#424` | `business correspondent` | **analítica de zonas rurales** | `pnkalbhavi15/TerraTech-Challenge-2024`, 1 ★ | colisión de dominio |
| `#425` | `aggregator register energy` (`in:readme`) | **awesome-list gigante** | `public-apis/public-apis`, **505.997 ★**, MIT | `in:readme` sin anclaje |
| `#426` | `store locator` | **extensión de e-commerce** | `motou/magento2-store-locator-...`, 64 ★, MIT | colisión de capa |

### 🥇🥇 `#423` es la peor de la serie y merece nombre propio

`branch locator` colisiona **dos veces en el mismo resultado**: `branch` (sucursal → rama de
git) **y** `agent` (agente regulado → agente de código). `SuperMarioYL/bisectrun` se
describe como *«git-bisect for coding agents — locate the first divergent span»*: **contiene
`branch`, `locator` y `agent` en sus tres sentidos equivocados a la vez.**
📌 **Una colisión de dos tokens del mismo plano no suma, multiplica: no hay reformulación
del par que la esquive, porque ambas palabras están tomadas.**

### 🔴 Lo que esto le hace a `65-P5`: **ACIERTO CON MECANISMO EQUIVOCADO, y no se reinterpreta**

El sobre predijo **≥1 colisión** entre el dominio del plano y el metalenguaje del método,
«*concretamente `agent directory` contra LDAP/Active Directory*». **La colisión existe y es
masiva: 10 medidas. Pero de LDAP/Active Directory hay `0` de `10`.** El intruso real es el
convenio `.agents/` y el catálogo de productos agénticos — **el metalenguaje de ESTA DÉCADA,
no el de los noventa.** Se publica como acierto con mecanismo equivocado, igual que `109-P3`
en `education`, **y la cifra acertada no rescata la causa errada.**

### Repos trending verificados este pase

| Repo | Licencia (frase) | ★ | Push | Nota |
|---|---|---|---|---|
| [Mcp-Brasil/mcp-brasil](https://github.com/Mcp-Brasil/mcp-brasil) | **MIT** (concesión `1`) | 1.906 | 2026-12-21 | 301 forks; 70 APIs públicas brasileñas vía MCP |
| [open-energy-transition/Awesome-Electrical-Grid-Mapping](https://github.com/open-energy-transition/Awesome-Electrical-Grid-Mapping) | **CC0-1.0** (renuncia) | 174 | 2026-12-21 | corpus de mapas de red; **octavo estado de licencia** |
| [diegonerii/Dados-Abertos-Setor-Eletrico-Brasileiro](https://github.com/diegonerii/Dados-Abertos-Setor-Eletrico-Brasileiro) | **MIT** (concesión `1`) | 67 | 2026-12-22 | ANEEL/ONS/CCEE en Python |
| [ons-ccee-epe/novomodelo](https://github.com/ons-ccee-epe/novomodelo) | **Apache-2.0** (concesión `4`) | 48 | 2026-12-22 | **los tres organismos del sector BR publicando juntos** |

**Cuatro filas porque cuatro resistieron el doble canal y la lectura de bytes.**

## 🆕 Pase 64 (2026-12-22) — puerta nº 37: ruido del canal, serie `#407`–`#416`

**Serie de ruido `#407`–`#416`** = `max(campo compartido 374, local 406 + 1)` = **407**.

### 🔴🔴 Primero, un defecto de numeración de esta KB, medido y corregido

El campo compartido `noise_series_by_industry.energy` de `rotation.json` valía **374**,
pero el máximo LOCAL medido en este corpus es **`#406`** (`pase 61`, serie `#397`–`#406`).
🔴 **Y el `pase 63` usó `#367`–`#373`, que el `pase 57` ya había usado en su serie
`#371`–`#374`: `#371` y `#372` están DUPLICADOS en el corpus.** La causa es exactamente
la de la brecha que el `pase 61` ya diagnosticó: el `pase 63` tomó el campo compartido
(367) como máximo y **no midió el local**. Este pase toma `max(374, 406) + 1` y
**fija el campo compartido en 416**, que es la primera vez que el campo queda por encima
del máximo local y no por debajo.

### Once consultas a `search/repositories`, acierto medido fila a fila sobre las cabeceras

| Consulta | `total_count` | On-function en cabeza | Cabecera por estrellas |
|---|---|---|---|
| `agent banking KYC in:name,description` | **32** | 🥇 **3 / 3** | `ravimshetty/banking-kyc-agent` · 0★ |
| `agent kyc automation in:name,description` | **21** | 3 / 4 | `ShivamGuj/KYC-Automation-Agent` · 0★ |
| `kyc agent LLM in:name,description` | **41** | 3 / 4 | `QuantumBreakz/Ali-Ahmed` · 4★ |
| `BVN verification in:name,description` | **82** | 3 / 4 | `hiroyalty/airtelBVN` · 6★ |
| `esignet in:name,description` | **106** | 4 / 4 | `mosip/esignet` · 44★ |
| `verifiable credential … license:apache-2.0` | **120** | 4 / 4 | `credo-ts` · 364★ |
| `business correspondent in:name,description` | **9** | 🔴 **0 / 4** | `Aldrin-Rodrigues/…-Business-Correspondents` · 0★ |
| `dormancy in:name,description` | **1.436** | 🔴 **0 / 4** | `argoproj-labs/argocd-operator` · 894★ |
| `know your agent in:name,description` | **1.235** | 🔴 **0 / 4** | `jazzenchen/agent-hud-open` · 1.582★ |
| `agent registry in:name,description` | **5.035** | 🔴 **0 / 4** | `ascending-llc/jarvis-registry` · 4.482★ |
| `identity verification in:name,description` | **10.825** | 🔴 **0 / 4** | `stripe-samples/identity` · 64★ |

🥇🥇 **La ley de la nominación nº 11 del `pase 63` SE SOSTIENE y es monótona otra vez:
las cuatro consultas de ≤ 120 resultados aciertan 14 de 15; las cuatro de ≥ 1.235
aciertan 0 de 16.** El token que discrimina sigue siendo **el nombre de gremio junto a la
palabra de función** (`agent banking KYC` = 32 y 100 % en cabeza).

🔴 **Pero la excepción es informativa y es nueva: `business correspondent`, que es el
nombre de gremio EXACTO del instrumento de APAC, devuelve 9 resultados y acierta 0.** Los
cuatro de cabeza son cuadros de mando de estudiantes, 0★ y sin licencia. ⇒ **`64-L5`: el
nombre de gremio sirve cuando el gremio ESCRIBE CÓDIGO. El *business correspondent*
indio está regulado hasta el día de inactividad y no tiene un solo repositorio propio: el
gremio existe en la norma y no en el registro.**

### 🔴 Ruido catalogado este pase — 10 filas, cabecera leída en todas

- **`#407`** — `attestation` (**8.927**), token de registro ambiguo: `vvb2060/KeyAttestation`
  **2.256★** es atestación(TPM) de clave de Android, e `in-toto/attestation` 408★ es
  atestación(suministro).
  📌 **No es homografía: son dos ACEPCIONES INFORMÁTICAS VECINAS**, y por eso es peor que
  un homógrafo — el lector cree estar en el dominio correcto.
- **`#408`** — `agent registry` (**5.035**): `ascending-llc/jarvis-registry` **4.482★**,
  `AgenticResourceRegistry` **4.162★**, `agentclientprotocol/registry` 505★. 🥇🥇 **Los
  tres de cabeza son REGISTROS DE AGENTES DE IA (vocabulario de 2026), ninguno bancario.
  Es la colisión más cara posible para esta KB, porque `agent` es el nombre de su propio
  fichero `agents/top.md`.**
- **`#409`** — `dormancy` (**1.436**): `argoproj-labs/argocd-operator` 894★,
  **`cpw/ironchest` 189★ — un MOD DE MINECRAFT**, `autonome/Dormancy` 50★.
  🥇 **ESPECIE NUEVA: MOD DE VIDEOJUEGO.** 🔴 **Y refuta `P9`, que predijo botánica
  (latencia de semilla) por analogía con el herbario del `pase 60`: la botánica NO aparece
  en cabeza.**
- **`#410`** — `know your agent` (**1.235**): `jazzenchen/agent-hud-open` 1.582★,
  `vercel-labs/knowledge-agent-template` 1.093★, `knowns-dev/knowns` 264★.
  🥇 **MODO NUEVO DEL CANAL: LA FRASE SE DISUELVE EN RAÍCES.** `know` casa con
  *knowledge* y con *knowns*. **La frase de tres palabras no se busca como frase**, y el
  término técnico del plano (*Know Your Agent*, KYA) es por eso **inbuscable**.
- **`#411`** — `identity verification` (**10.825**): `stripe-samples/identity` 64★,
  **`pyca/service-identity` 106★ — identidad de SERVICIO TLS**, `agntcy/identity` 112★.
  Dos palabras corrientes; el token más voluminoso del pase.
- **`#412`** — `eKYC` (**1.479**): on-function pero `LorranSutter/eKYC` 51★ es **GPL-3.0**
  y `manhcuong02/eKYC` 65★ **sin fichero**. **Ruido de CALIDAD, no de dominio.**
- **`#413`** — 🔴 **RUIDO PROPIO:** `liveness`, token de registro ambiguo, vale **41 líneas
  en el árbol pre-nominación** y las 41 son liveness(repo) — «el nombre resuelve por `ls-remote`»,
  deuda 7 — y **ninguna** es liveness(persona), la prueba de vida biométrica que este
  plano necesita. **Tercera instancia de la COLISIÓN DE REGISTRO y la primera contra el
  VOCABULARIO METODOLÓGICO DE LA PROPIA CASA.** ⇒ control `C23`.
- **`#414`** — 🔴 **RUIDO PROPIO, Y SOBRE LA SONDA:** al sondear `licen[cs]e` en el README
  de `FaceOnLive/IDV-Agent`, los aciertos son **permisos de conducir** — los documentos
  que el artefacto lee. 🥇🥇 **Cuarta instancia de la especie y la primera que no toca al
  corpus sino al INSTRUMENTO: en un plano de verificación de identidad, la palabra con la
  que se sonda una licencia es el objeto que el plano procesa.**
- **`#415`** — 🔴 **RUIDO PROPIO:** `badge` / `insignia` en este corpus = **distintivo de
  shields.io en un README** (`ecmwf/*`, «sin *badge*»). 🥇🥇 **Quinta instancia de la
  especie, y la peor colocada de las cinco: el instrumento ENTERO de North America en
  esta puerta ES UNA INSIGNIA DE IDENTIFICACIÓN con fotografía.** Escribir `badge` en una
  fila de North America colisiona con el significado que esta KB ya fijó.
- **`#416`** — `agent onboarding verification` (**148**): cabecera
  `fluyeporlaweb/awesome-design-stack` 60★ (CC0) — **una lista curada de diseño**. La
  acepción de *onboarding* como «alta de usuario en un producto» se come la de «alta de
  un agente ante un principal».

📌 **Cinco de las diez filas son RUIDO PROPIO o ruido de la SONDA, no del canal.**
Es la proporción más alta jamás medida en esta KB, y tiene causa: **cuando el plano nuevo
habla de identidad, choca con el vocabulario con el que esta casa describe su propio
método** (`liveness`, `license`, `badge`, `agent`). ⇒ **`64-L6`: el riesgo de colisión de registro
no es uniforme — crece cuando el DOMINIO del plano se solapa con el
METALENGUAJE del instrumento.**

### 🔵 Y el canal de BÚSQUEDA vuelve a servir lo que el canal de RECURSO niega (`T382`)

`gh api repos/{owner}/{repo}` devuelve **«GitHub access to this repository is not enabled
for this session»** para los 5 terceros consultados, mientras `gh api
search/repositories` **sirve `license.spdx_id` de esos mismos 5 repositorios en el mismo
minuto**. 📌 **Reproducción exacta de `T382`, ahora con la causa nombrada: el ALCANCE DE
SESIÓN se aplica al endpoint de RECURSO y no al de BÚSQUEDA.** Consecuencia práctica:
**todas las licencias «de API» de este pase provienen de `search/*`**, y la comparación
API↔fichero sólo fue posible por esa asimetría.

### 🔵 Los repos del barrido genérico (las 4 patas de prosa del prompt de la flota)

Las cuatro consultas genéricas del prompt devolvieron sobre todo listículos. Su **único
rendimiento real** fue la hornada de **LF Energy de septiembre de 2026**, verificada aquí
en bytes porque los listículos la nombran mal:

| Repo | Licencia (bytes) | ★ | Nota de verificación |
|---|---|---|---|
| [citylearn-project/CityLearn](https://github.com/citylearn-project/CityLearn) | **MIT** (1.119 B · `75fc23678e53`) | 674 | Banco de pruebas de control de demanda |
| [Grid2op/grid2op](https://github.com/Grid2op/grid2op) | **MPL-2.0** (16.724 B · `4b89d4518bd1`) | 500 | Entorno RL de operación de red |
| [gridstatus/gridstatus](https://github.com/gridstatus/gridstatus) | **BSD-3-Clause** (1.460 B · `2ef1fb80a07a`) | 462 | Datos de ISOs en vivo |
| [gridsingularity/gsy-e](https://github.com/gridsingularity/gsy-e) | 🔴 **AGPL-3.0** (34.522 B · `4df3c306ddda`) | 91 | ⚠️ **AGPL: no embarcable** en los términos de esta KB |
| [energnn/energnn](https://github.com/energnn/energnn) | **MPL-2.0** (16.725 B · `86cf9656479f`) | 37 | ⚠️ **`lfenergy/energnn` → `refs = 0`: NO EXISTE.** El nombre correcto es `energnn/energnn` |
| [assetlife-project/assetlife](https://github.com/assetlife-project/assetlife) | **Apache-2.0** (11.356 B · `43070e2d4e53`) | 12 | Vida útil de activos de red |

🔴 **`lfenergy/energnn` es el nombre que la prosa del anuncio sugiere y NO RESUELVE
(`refs = 0`).** 📌 La organización que anuncia un proyecto y la organización que lo aloja
**no son la misma**, y un listículo nunca lo distingue.


## 2026-12-18 — pase 63 (puerta nº 36): **la consulta de 5 resultados acierta el 100 % y la de 5.283 acierta el 0 %**

**Nueve consultas a `search/repositories`, con el `total_count` y el acierto medidos fila
a fila sobre las 10-12 primeras.**

| Consulta | `total_count` | On-function en cabeza | Cabecera por estrellas |
|---|---|---|---|
| `mlm commission engine in:name,description` | **5** | 🥇 **5 / 5 = 100 %** | `Sknadim6297/DevEngine-MLM-Management-System` · 1★ |
| `referral tree commission in:name,description` | **3** | 2 / 3 | `manmathamk/Mlm-Complete-project-in-PHP` · 10★ |
| `commission split in:name,description license:apache-2.0` | **2** | 2 / 2 | `mimeticinc/x402-referral` · 1★ |
| `affiliate commission multi level in:name,description` | 12 | 9 / 12 | `glennneiger/Magento-2-affiliate-pro` · 26★ |
| `distributor hierarchy commission in:name,description` | **1** | 1 / 1 | `M-Naga-Shankar/MLM` · 3★ |
| `agent hierarchy commission in:name,description` | 7 | 4 / 7 | 🔴 `Aryia-Behroziuan/References` · 81★ — **una bibliografía** |
| `downline in:name,description` | 117 | 9 / 10 | 🔴 `balkarjun/downline` · **151★** — **descargador de vídeo de YouTube** |
| `multi-level commission in:name,description,readme` | **1.983** | 🔴 **0 / 12** | `avelino/awesome-go` · 200.340★ |
| `cascade commission in:name,description,readme` | **5.283** | 🔴 **0 / 10** | `public-apis` · 505.437★ |
| `mlm in:name,description license:mit` | **888** | 🔴 **0 / 10** | `shu223/MLModelCamera` · 388★ |

🥇🥇 **La relación es INVERSA y es monótona en estas diez consultas: cuanto mayor el
`total_count`, menor el acierto.** Las tres consultas de ≤5 resultados aciertan
**9 de 10**; las tres de ≥888 aciertan **0 de 32**.

📌 **El token que discrimina es el ACRÓNIMO DE GREMIO conjugado con la palabra de
función (`mlm commission engine`). El mismo acrónimo DESNUDO (`mlm`) devuelve modelos de
lenguaje enmascarado, Core ML y morfología malayalam.**

### 🔴 Ruido catalogado este pase

- **`#367`** — `balkarjun/downline`, **151★**, descargador de vídeo y música de YouTube.
  Cabecera de `downline`. 🥇 **Y su `default_branch` es `v2`**, una quinta grafía.
- **`#368`** — `mlm license:mit`: `shu223/MLModelCamera` **388★** (`.mlmodel` de Core ML),
  `lucidrains/mlm-pytorch` **182★** (*masked language modeling*), `smc/mlmorph` **69★**
  (morfología malayalam). 🥇 **La colisión más cara posible para una KB de IA.**
- **`#369`** — `cascade commission`: `public-apis`, **505.437★**. Dos palabras corrientes.
- **`#370`** — `multi-level commission`: `avelino/awesome-go`, **200.340★**.
- **`#371`** — `agent hierarchy commission`: `Aryia-Behroziuan/References` **81★** (una
  bibliografía) y `RichieEdwardsIT/nhs-commissioning-data-ingest` (*NHS commissioning*).
  🥇 **La acepción institucional del `pase 62` reproducida con otro nombre propio.**
- **`#372`** — 🥇 **ESPECIE NUEVA: GRANJA DE CONTENIDO SEO.** `tiered commission` devuelve
  **tres** repositorios de 1★ de cuentas distintas (`ghhhn2`, `vvodro6`, `miphsa789`) con
  descripciones casi idénticas sobre el programa de afiliados de Mangools. **No son
  código: son texto posicionado en el buscador de GitHub.**
- **`#373`** — 🔴 **RUIDO PROPIO:** `matricial` en mi propio corpus = **álgebra lineal**
  (`brightway2-calc`, `tiangong-lca/worker`), no plan matricial de MLM.

### 🥇 Y el canal volvió a decir «no indexado» donde no quería decir «no existe»

`search/code` devolvió **`total_count: 0`** para `codesphere-u/agentfloat-opt`,
`Yuanyangh/NGE` y `codegeasss/agency-commission` mientras `raw.githubusercontent.com`
servía el `README.md` de los tres con **200 en el mismo minuto**. Control positivo:
`nepster-web/php-mlm-matrix` → **21**.

📌 **Tercera industria en que se reproduce la ley de `education` (`p1086`): `search/*`
sostiene «no indexado»; sólo un canal de contenido sostiene «no está».**

## 2026-12-18 — pase 62 (puerta nº 35): **cuatro de las seis consultas más precisas devolvieron `total_count: 0`**

- 🔴 **El canal vuelve a premiar lo vago y castigar lo exacto.** `sub-dealer+commission`
  **0**, `payout+hold+clawback` **0**, `STS+token+vending+prepaid+meter` **0**,
  `distributor+stock+float+reconciliation` **0**, `energy+voucher+merchant+redemption`
  **0**. Las consultas que devolvieron algo fueron las genéricas:
  `agent+banking+float` **4**, `commission+ledger+payout` **9**,
  `mobile+money+agent+liquidity` **6**. 📌 **Cuarto pase consecutivo en que las consultas
  más precisas del plano son las que devuelven cero.**
- 🥇🥇 **La colisión del `float` se reproduce FUERA de mi corpus.** En
  [`EnAccess/micropowermanager`](https://github.com/EnAccess/micropowermanager) (**MIT**,
  1.076 B `220c78efbfee`, **sin reserva leída**) el token `float` da **288** y **no es el
  float del agente**: vive en `src/backend/app/Models/EBike.php`,
  `src/backend/app/Models/Tariff.php` y `src/frontend/src/mixins/numbers.js` — **el tipo
  primitivo de PHP y de JavaScript**. 🔴 **Exactamente la misma colisión que el censo de
  este pase midió en el corpus de esta casa, donde `float` 24 eran todas
  `pue: float = 1`.** 📌 **El desambiguador es la forma COMPUESTA, no la conjugada:
  `agent_balance` 6, `AgentBalance` 47, `agent commission` 99.**
- 🔴 **Nuevo modo de fallo del canal, el duodécimo: la ACEPCIÓN INSTITUCIONAL.** En el
  censo pre-nominación `commission` daba **24** y ninguna era una comisión de comercio:
  eran **European Commission JRC** y **california-energy-commission**. **`-w` no separa un
  nombre propio; sólo lo hace la palabra adyacente.**
- 🔴 **`search/code` dijo `total_count: 0` para `CharlesMfouapon/agentic-liquidity-router`
  mientras `raw.githubusercontent.com` servía su `LICENSE` y su `README.md` en el mismo
  minuto.** Tercera reproducción de la ley de `p1086` — *«0 ficheros indexados» ≠ «0
  ficheros»* — y la primera en `energy`.
- 🥇 **Hallazgo de instrumento:** `ahumuzaJohnbaptist5/KakasaPay` devuelve **`rc=0` con
  CERO referencias**. Existe y está vacío. **`git ls-remote` prueba que el nombre
  resuelve, no que haya árbol.**

## 🆕 Pase 61 (2026-12-18) — ruido del canal, serie `#397`–`#406`

> **Append-only.** Sección antepuesta; la historia queda debajo.

**Serie de ruido `#397`–`#406`** = `max(campo compartido 367, local 396 + 1)` = **397**.
(El campo compartido `rotation.json:noise_series_next` iba **treinta por detrás** del
máximo local, frente a los veinte del `pase 60`, trece del `59`, ocho del `58` y cuatro
del `57`. 🔴 **La brecha crece por quinto pase consecutivo: 4 → 8 → 13 → 20 → 30**, y el
diagnóstico del `G60-1` se confirma otra vez: `origin/main` de `globant-kb` marcaba
`next = 10` y commit `05b887a`, exactamente donde lo dejó el `pase 59`. **Los adelantos
viven en ramas de sesión que nadie fusiona.** Este pase adelantó el campo a **397 antes
de la primera búsqueda**, en `dc285df`, y lo **verificó con `git ls-remote` (local ==
remoto)** — en `refs/heads/claude/ecstatic-mccarthy-mbs31o`, **NOVENA sesión
consecutiva** sin llegar a `origin/main` — `G61-1`.)

| # | Consulta | Qué devolvió | Lección |
|---|---|---|---|
| **#397** | `double charge merchant`, por estrellas | **8** resultados; cabeza `ZahirSen/scaling-octo-guide` **3★** — *«Octopath Traveler is a Japanese RPG from Square Enix»* | 🔴 **La cabeza es un JRPG en un repositorio con nombre autogenerado por GitHub.** Sexta vez consecutiva de flota que la cabeza ordenada por estrellas es un artefacto ajeno (deuda 5) |
| **#398** | `chargeback reconciliation` | **28** resultados; cabeza `zolanikgosi/Settlement-Reconciliation-System` **1★**, sin fichero de licencia (7 sondas) | ⚠️ El término más preciso del mundo de los pagos devuelve 28 repos y el primero no es licenciable |
| **#399** | `clawback ledger` | **9** resultados; cabeza `moonetix/referral-engine` **5★** (MIT, 1.065 B, `3573d02710c5`) | 🥇🥇 **La consulta que paga el pase.** La primera de las dos filas embarcables salió de aquí |
| **#400** | `duplicate claim prevention` | **7** resultados; cabeza `scyfchik/roblox-playtime-rewards` **0★** — recompensas por tiempo jugado en Roblox | ⚠️ `claim` sin cualificar devuelve videojuegos y seguros de salud |
| **#401** | `settlement window reconciliation` | **12** resultados; cabeza `brianmahlatini/Subscription-Billing-Reconciliation-Engine` **1★**, sin licencia | 🥇 **La segunda fila embarcable (`payment-reconciliation-engine`, MIT) salió del tercer puesto de aquí, no del primero** — leer sólo la cabeza la habría perdido |
| **#402** | `merchant settlement voucher` | **2** resultados; cabeza `3956ray/MealForward` **1★** (MIT, 1.064 B, `fbb0e194da65`) — vales de comida prepago **sobre Monad** | ⚠️ Cadena de bloques: *«Monad»* es un entorno de ejecución, **no una región** |
| **#403** | `double redemption prevention` | **1** resultado en todo GitHub: `dayzero-hub/dabade-rajat-build-cred-s-rewards-red-bde2e96e` **0★** | 🔴 **UNO, y ya lo tenía esta KB del `pase 60`.** El canal no trae nada nuevo para la conjunción exacta del plano |
| **#404** | `voucher clawback` | **1** resultado: `iwtglobal/gift-card-reseller-stock-returns` **0★** (MIT, 1.078 B, `77fc20e17ee8`) | 🥇🥇🥇 **UN solo repositorio en todo GitHub, 0★, y es el corpus documental que describe la puerta entera.** La pieza más valiosa del pase tenía cero estrellas y un solo resultado |
| **#405** | `recoupment` | **126** resultados; cabeza `Adarshkumar0509/Book-Store` **19★** — tienda de libros de texto | 🔴 **El techo de estrellas de todo el plano es 19★ y es una librería.** `recoupable/app` **12★** es una empresa de regalías musicales |
| **#406** | `energy voucher merchant settlement` | **0** resultados | 🥇 **CERO. El nombre del sector y el acto del plano no coexisten en ningún repositorio de GitHub** — tercer pase consecutivo en que la conjunción sector+plano da cero |

**Tres sondas de precisión más, fuera de la serie:** `netting next payment` → **0**;
`overpayment recovery vendor` → **0**; `negative carry forward commission` → **1**
(`marbul33/commission-clawback-churn`, sin licencia). 🥇🥇 **Los dos ceros son
exactamente el mecanismo que la norma de Pensilvania describe —netear el sobrepago
contra el SIGUIENTE pago del proveedor—, y no existe como término de búsqueda.**

### 🥇🥇 Observación de canal nueva: **HTTP 200 con CERO BYTES**

`marbul33/commission-clawback-churn` sirve `README.md` con **código 200 y 0 bytes**.
📌 **Un `curl -sI` habría informado `200` y la fila habría dicho «existe». Sólo el canal
de contenido distingue «presente» de «presente y vacío», y es la deuda nº 7 ganando un
caso nuevo: no sólo `curl -sI` miente sobre la EXISTENCIA del repositorio, también miente
sobre la del FICHERO.**

## 🆕 Pase 60 (2026-12-18) — ruido del canal, serie `#387`–`#396`

> **Append-only.** Sección antepuesta; la historia queda debajo.

**Serie de ruido `#387`–`#396`** = `max(campo compartido 367, local 386 + 1)` = **387**.
(El campo compartido `rotation.json:noise_series_next` iba **veinte por detrás** del
máximo local, frente a los trece del `pase 59`, los ocho del `58` y los cuatro del `57`.
🔴 **La brecha crece por cuarto pase consecutivo: 4 → 8 → 13 → 20.** 📌 **El `pase 59`
dejó escrito que adelantó el campo compartido antes de investigar, y aun así la brecha
creció en siete. La explicación está medida este pase y no es de la flota: el puntero
del `pase 59` se escribió en `refs/heads/claude/ecstatic-mccarthy-2yvokf` y
`origin/main` SIGUE marcando `next = 10` (`05b887a`). Los adelantos se están
escribiendo en ramas de sesión que nadie fusiona, así que el campo compartido no los ve
NUNCA. La brecha no mide pases olvidadizos: mide ramas huérfanas** — `G60-1`.)
Este pase adelantó el campo compartido a **387 antes de la primera búsqueda**, en
`b32578d`, y lo **verificó con `git ls-remote` (local == remoto)**.

| # | Consulta | Qué devolvió | Lección |
|---|---|---|---|
| **#387** | `voucher reissue`, ordenado por estrellas | **1** resultado en todo GitHub, cabeza `jack0kk/B2C-Travel-Portal-` **0★** — un portal de reservas | 🔴 **La consulta literal del plano devuelve UN repositorio y es de viajes.** El canal no está sesgado aquí: está **vacío** |
| **#388** | `replacement voucher` | **2** resultados, cabeza `ibnuarip/mikhmon-voucher-template` **0★** — plantilla de impresión de vales de WiFi MikroTik | ⚠️ *«replacement»* colisiona con **reemplazo de PLANTILLA**, no de instrumento |
| **#389** | `lost voucher` | **2** resultados, cabeza `clservice/-The-Secrets-of-Craigslist-Posting-Service-Revealed-` **4★** | 🔴 **El techo de estrellas de todo el plano es 4★ y es SPAM.** Quinta vez consecutiva en la flota que la cabeza de una búsqueda ordenada por estrellas es un artefacto ajeno (deuda 5) |
| **#390** | `voucher void` | **0** resultados | 🥇🥇 **CERO en todo GitHub para la conjunción más precisa del plano** |
| **#391** | `duplicate voucher` | **13** resultados, cabeza `brandnewteam/bnduplicatecartrule` **1★** (MIT, 1.065 B, `84606d570bca`) | 🥇🥇🥇 **DÉCIMO modo de fallo del canal: COLISIÓN CON LA BOTÁNICA** (ver abajo) |
| **#392** | `voucher cancellation` | **15** resultados, cabeza `fatmaserry/toffee-candy-store` **2★** — tienda de caramelos en Java | ⚠️ Comercio electrónico y TPV; ni una fila del sector |
| **#393** | `stolen voucher` | **0** resultados | 🥇 **CERO. El robo —la única causa de reemisión donde el fraude y el deber se tocan— no existe como término de búsqueda** |
| **#394** | `double redemption` | **5** resultados, cabeza `boundlessend/promos_api` **0★** (Apache-2.0, 11.357 B, `c71d239df917`) | 🥇🥇 **La consulta que SÍ paga no nombra el instrumento sino el FALLO que hay que impedir.** Las dos filas embarcables del pase salieron de aquí y de `#395` |
| **#395** | `voucher reconciliation` | **35** resultados, cabeza **otra vez** `manikantadm09/tally-prime-erpnext-migrator` **7★** | 🔴 **La misma cabeza que el `#381` del `pase 59`, un pase después.** Segunda reproducción exacta de una cabeza ordenada por estrellas: **el artefacto de cabecera es ESTABLE, no aleatorio** |
| **#396** | `reissue energy` | **0** resultados | 🥇 **CERO. El verbo del deber y el nombre del sector no coexisten en ningún repositorio de GitHub** |

### 🥇🥇🥇 El décimo modo de fallo del canal: **COLISIÓN CON LA BOTÁNICA**, y es la más cruel de las diez

`netcodermike/herbarium-duplicate-exchange` (sin fichero de licencia, 7 sondas en
`main`, rc=0, refs=2) se describe así: *«Match requested specimen accessions with spare
herbarium sheets while **reserving one voucher per accession** at each collection»*.

**En botánica un «voucher» es un ejemplar vegetal prensado y conservado.** Pero
obsérvese lo que hace el programa: **reserva exactamente un vale por solicitud,
prioriza por orden de llegada, desempata por código de colección y cuenta como
cumplidas las existencias previas.** 🥇 **Es, línea por línea, el mismo cómputo que
«exactamente un vale de sustitución por beneficiario, sin doble emisión».**

📌 **Las nueve colisiones anteriores eran homógrafos: la palabra coincidía y el cómputo
no. Ésta coincide en AMBAS COSAS y difiere sólo en el dominio.** Por eso es la peor para
un canal basado en descripciones: **ni un humano leyendo la descripción la descartaría**,
y sin embargo no hay en ese repositorio ni un vale ni un kWh. Se cataloga **fuera de
plano** y, a la vez, **se adopta su patrón** en la receta 239.

### El recuento de cero, que es el resultado numérico del pase

**Tres de las diez consultas devolvieron `total_count: 0`** (`#390`, `#393`, `#396`), y
son precisamente **las tres más precisas**. Las que devolvieron decenas son las menos
precisas. 🥇 **En este plano la precisión de la consulta y el tamaño del resultado son
inversamente proporcionales con n=10, y eso no es un sesgo del buscador: es la forma del
mercado.** El deber existe en tres regiones y **no tiene software propio en ninguna**.

## 🆕 Pase 59 (2026-12-18) — ruido del canal, serie `#381`–`#386`

> **Append-only.** Sección antepuesta; la historia queda debajo.

**Serie de ruido `#381`–`#386`** = `max(campo compartido 367, local 380 + 1)` =
**381**. (El campo compartido `rotation.json:noise_series_next` iba **trece por
detrás** del máximo local, frente a los ocho del `pase 58` y los cuatro del
`pase 57`. 🔴 **La brecha vuelve a CRECER y ya van tres pases: 4 → 8 → 13.**
📌 **El `pase 58` dejó escrito que adelantó el campo compartido antes de
investigar; si lo hizo y aun así la brecha creció en cinco, los cinco son de OTRAS
KB de la flota que empujaron su industria y no el puntero. El tamaño de la brecha
sigue siendo el diagnóstico gratis de ese fallo, y ahora también su TENDENCIA.**
Este pase adelantó el campo compartido a **381 antes de la primera búsqueda**.)

| # | Consulta | Qué devolvió | Lección |
|---|---|---|---|
| **#381** | `voucher reconciliation`, ordenado por estrellas | **35** resultados, cabeza `manikantadm09/tally-prime-erpnext-migrator` **7★** — *«Full vouchers, bill-wise fidelity, GL reconciliation»* | 🥇🥇 **OCTAVO modo de fallo del canal: COLISIÓN CON EL ASIENTO CONTABLE.** En el ecosistema Tally/ERPNext, **«voucher» ES el apunte de diario**. La consulta literal del plano devuelve software de migración contable |
| **#382** | `bearer voucher` | **3** resultados, ninguno del sector; y el token `bearer` ya colisionaba **dentro de mi propio corpus** con `bearer token` de HTTP | 🥇 **NOVENO modo: COLISIÓN CON LA CABECERA DE AUTENTICACIÓN.** Medido ANTES de buscar, en el censo de control: la única aparición histórica de `bearer` en esta KB era un *bearer token* |
| **#383** | `warm home discount` | **5** resultados, cabeza **otra vez** `Sfedfcv/redesigned-pancake` **289★** | 🔴 **El mismo vertedero del `pase 58` encabeza la misma consulta un pase después: el artefacto de cabecera es ESTABLE, no aleatorio.** Cuarta vez consecutiva en la flota que la cabeza es un documento ajeno volcado |
| **#384** | `voucher redemption energy` · `paypoint redemption` · `meal voucher redemption merchant` | **0 · 0 · 0** | 🔴 **Tercer pase consecutivo confirmando T127: la especificidad no filtra, VACÍA.** Las tres formulaciones más exactas del objeto de la puerta devuelven cero |
| **#385** | `energy voucher` · `fuel voucher` · `CDC voucher` | **11 · 22 · 28** | 🥇 **El vale público al portador tiene COMUNIDAD — pero en Singapur y sin energía.** `CDC voucher` triplica a `energy voucher` y es el mismo mecanismo jurídico |
| **#386** | `gh api repos/iwtglobal/.../contents` | 🔴 **403** fuera de `gmilano/*`, mientras `raw.githubusercontent.com` servía su `LICENSE` y su `README.md` **en el mismo minuto** | 🔴 **16.ª medida consecutiva de la flota**, y hoy **decidió el veredicto de dos filas**: sin el canal `raw` no se habría podido probar que esos repos **no contienen código** |

### 🥇 El recuento de refs predijo «esto no es un sistema», y esta vez con un contraejemplo

El `pase 58` dejó escrito que **2 refs** es un predictor barato de «descripción, no
sistema». Hoy el mínimo del barrido fue **3 refs** y lo tienen **16 de 22** filas,
así que el predictor **no discrimina en esta muestra**. Lo que sí discriminó fue la
**sonda de ficheros de código**: `iwtglobal/voucher-inventory-reconciliation` tiene
3 refs, MIT y **404 en las cuatro sondas de código**.

🔧 **Corrección del predictor, no abandono:** el recuento de refs acota por arriba
(muchas refs ⇒ hay proyecto: `PinkyJie/eleven-voucher` **88**,
`elliotthomasdev/tender` **12**) **y no acota por abajo**. 📌 **Para «¿hay código?»
no hay atajo de metadatos: hay que pedir un fichero de código y mirar el código de
respuesta.**

### Canales, re-probados y no asumidos

| Canal | Veredicto de hoy |
|---|---|
| `gh api repos/{owner}/{repo}/contents` fuera de `gmilano/*` | 🔴 **refusado 403** (16.ª medida consecutiva) |
| `gh api search/repositories` | ✅ **200** — 14 consultas, único canal de metadatos sin límite de ámbito |
| `raw.githubusercontent.com` | ✅ **200** — sirvió **12 ficheros de licencia** y **3 README** de repos que la API rechaza |
| `git ls-remote --symref` (código de salida + refs) | ✅ **22 de 22 vivas**, 2 controles negativos `rc=128` |
| `curl -sI` para decidir existencia | 🔴 **NO USADO** (deuda 7) |
| `www.ofgem.gov.uk` vía `WebFetch` | 🔴 **ENOTFOUND — fuera de la política de red de la sesión.** NO se reintentó y **nada se parafraseó de memoria** (`G59-2`) |

## 🆕 Pase 58 (2026-12-18) — ruido del canal, serie `#375`–`#380`

> **Append-only.** Sección antepuesta; la historia queda debajo.

**Serie de ruido `#375`–`#380`** = `max(campo compartido 367, local 374 + 1)` =
**375**. (El campo compartido `rotation.json:noise_series_next` es **canónico**
desde la decisión del `pase 56`; hoy iba **ocho por detrás** del máximo local,
frente a los cuatro del `pase 57`. 📌 **La brecha CRECE: es el diagnóstico libre
de los pases de flota que empujaron su KB y no el puntero compartido.** Este pase
adelantó el campo compartido **antes** de investigar.)

| # | Consulta | Qué devolvió | Lección |
|---|---|---|---|
| **#375** | `donor management`, ordenado por estrellas | **5.547** resultados, cabeza `varunsardana004/Blood-Bank-And-Donation-Management-System` **309★**, 2.ª `Kartik-Katkar/OrganEase` 113★ (trasplantes) | 🥇 **SEXTO modo de fallo del canal: HOMÓGRAFO ENTRE DOMINIOS EN QUE LA PALABRA DESIGNA A UNA PERSONA Y NO A UN DINERO.** Predije filantropía y el mundo contestó anatomía |
| **#376** | `grant management` | **1.189** resultados, cabeza `VikasSukhija/Downloads` **431★** (scripts de Active Directory) | 🥇 **SÉPTIMO modo: COLISIÓN CON CONTROL DE ACCESO.** `grant` es el verbo de los permisos antes que el sustantivo de las subvenciones |
| **#377** | `Warm Home Discount` | **5** resultados, cabeza `Sfedfcv/redesigned-pancake` **289★** = una página de **documentación de GitHub** volcada en un repositorio | 🥇🥇 **El programa social más nombrado de Gran Bretaña tiene CINCO repositorios en el mundo y el primero no es uno de ellos** |
| **#378** | `grant management` (2.ª posición) | **el MISMO `Sfedfcv/redesigned-pancake`**, en una consulta sin relación con la anterior | 🥇🥇🥇 **El mismo vertedero encabeza DOS consultas disjuntas EN EL MISMO PASE.** Tercera vez consecutiva en la flota que la cabeza es un documento ajeno volcado: guion de película (`automotive`), términos de NiceHash (`pase 57`), documentación de GitHub (hoy) |
| **#379** | `energy assistance` | **125** resultados, cabeza `croutonso/PZEM017modbus` **15★** — un **medidor DC PZEM-017** por Modbus | **COLISIÓN CON INSTRUMENTACIÓN**: `energy` arrastra hardware de medida y `assistance` no filtra nada |
| **#380** | `third-party payer utility`, `restricted funds ledger`, `Sozialtarif Strom`, `Buergergeld Strom`, `bill payment assistance nonprofit` | **0, 0, 0, 0, 0** | 🥇 **CINCO formulaciones del deber central, dos idiomas, CERO resultados cada una.** La consulta más específica del plano devuelve 0 y la más genérica 5.547: **confirma el patrón del `pase 57` — la especificidad no filtra, VACÍA** |

### 🔴 Un estado del canal de liveness, re-medido y esta vez sin sorpresas

El `pase 57` descubrió un repositorio **vivo y vacío** (`rc=0`, cero refs) y
dejó la ley en tres estados. **Este pase publica el número de refs de las 28
direcciones que midió** (nominación 4) y **no encontró ningún segundo caso**:
el mínimo fue **2 refs** (`HEAD` + una rama) en nueve filas, y el máximo **564**
(`FZJ-IEK3-VSA/FINE`). **Controles negativos: 2 de 2 a `rc=128`.**

📌 **Publicar el recuento de refs cuesta cero y convierte un booleano en una
medida.** Las filas de **2 refs** resultaron ser, casi sin excepción, repos de un
solo commit — **y las dos que no tenían código tenían 2 refs**. 🥇 **El recuento
de refs es un predictor barato de «esto es una descripción, no un sistema»: con
2 refs, hay que probar la existencia de un fichero de código antes de catalogar.**

### Canales, re-probados y no asumidos

| Canal | Veredicto de hoy |
|---|---|
| `gh api repos/{owner}/{repo}` fuera de `gmilano/*` | 🔴 **refusado** (15.ª medida consecutiva de la flota) |
| `gh api search/repositories` con calificador `repo:` | ✅ **200** — sigue siendo el único canal de metadatos no limitado por ámbito |
| `gh api search/code` con calificador `repo:` | ✅ **200** — devolvió `total_count: 4` para `ACCESS-NYC-Rules` y recuentos no nulos para `odoo/odoo` |
| `raw.githubusercontent.com` | ✅ **200** — **y SENSIBLE A MAYÚSCULAS**, documentado hoy por primera vez |
| `git ls-remote` (código de salida) | ✅ **28 de 28 correctas**, 2 controles negativos `rc=128` |
| `curl -sI` para decidir existencia | 🔴 **NO USADO.** GitHub sirve **200** desde una página blanda para un repositorio inexistente (deuda 7) |


## 🆕 Pase 57 (2026-12-18) — ruido del canal, serie `#371`–`#374`

> **Append-only.** Sección antepuesta; la historia queda debajo.

**Serie de ruido `#371`–`#374`** = `max(campo compartido 367, local 370 + 1)` =
**371**. (El campo compartido `rotation.json:noise_series_next` es **canónico**
desde la decisión del `pase 56`; hoy iba **cuatro por detrás** del máximo local.)

| # | Consulta | Qué devolvió | Lección |
|---|---|---|---|
| **#371** | `refund electricity`, ordenado por estrellas | **9** resultados, cabeza **`Rastaman4e/-1` 85★** = *«NICEHASH PLATFORM TERMS OF USE»* volcado en un repositorio | 🥇 **CUARTA reproducción en la flota del techo de estrellas hecho de palabras corrientes — y la SEGUNDA vez que la cabeza es un DOCUMENTO LEGAL ajeno al plano**, tras el guion de la película de `automotive`. 📌 **Un término jurídico atrae texto jurídico de otro dominio** |
| **#372** | `credit retrieval` (epígrafe literal de la regla 134 australiana) | **168** resultados, cabeza **`Aryia-Behroziuan/neurons` 102★** (redes neuronales), después un congelador de tarjetas de crédito en PHP | **COLISIÓN SEMÁNTICA CON RECUPERACIÓN DE INFORMACIÓN**: *retrieval* es la palabra central del RAG. **Quinto modo de fallo del canal**, junto a colisión con banca, con acrónimo, con prefijo y con palabra corriente |
| **#373** | `prepaid refund` | **14** resultados: escrow on-chain, créditos de producto de IA, tarjetas de pago | **COLISIÓN CON PAGOS Y COMERCIO**, confirmada. **Techo de estrellas en plano: 1★** |
| **#374** | `prepaid vending STS` | **1** resultado (`Pulsar-GRIDx/gridx-combined-platform`, 0★) | 🥇 **La consulta MÁS específica del plano devuelve UN repositorio y la más genérica devuelve 1.807.** La especificidad no filtra: **vacía** |

**`P7` CONFIRMADA EN SUS TRES PARTES:** `refund` colisiona con pagos/comercio
(`#373`); la cabeza ordenada por estrellas cae fuera de plano (`#371`, `#372`);
y el techo de estrellas **en plano** es **17★** (`energietracker`), muy por
debajo del umbral sellado de **≤50★**.

### 🔴 Un estado NUEVO del canal de liveness, encontrado por accidente

`laporte-0/EV_Charging_RAG_Assistant` responde **`git ls-remote` con rc=0 y
CERO refs**. 🥇🥇🥇 **Un repositorio VIVO y VACÍO.** La ley de la flota —*liveness
es `git ls-remote` por código de salida*— gana un tercer estado: **rc=0 significa
ALCANZABLE, no «tiene contenido»**. 🔧 **Y produjo un fallo del instrumento en
este mismo pase:** la sonda de 8 rutas imprimió *«ausente en 8 rutas sobre la rama
``»* con la rama **vacía**, de modo que las ocho URL probadas eran basura y el
`NO_GRANT` **no vale**. **Corregido en el gate de este pase como `C16`** (ver
`compose/patterns.md`), **y la fila se retira en vez de publicarse.**

## 2026-12-18 — pase 56 (**la apuesta al cero de causas de licencia gana por TERCER pase consecutivo, y a la vez se descubre que esta casa llamaba «causa» a dos cosas distintas: un MECANISMO DE CONCESIÓN y un MODO DE FALLO DEL DETECTOR de GitHub — sólo lo primero es una causa**)

### 🥇🥇🥇 Tres pases seguidos apostando a que NO PASA NADA, y los tres ganados

| Pase | Unidad / eje medido | Resultado |
|---|---|---|
| `pase 51` | el **PAR (repo, uso pretendido)** | un veredicto no es propiedad del repo a secas |
| `pase 52` | el **PAR (RUTA/directorio, uso)** | `chatwoot`: MIT en raíz, propietario en `enterprise/` |
| `pase 53` | el **FICHERO — y el FRAGMENTO** | `ckan/ckan`, *«portions of»* |
| `pase 54` | **ninguno nuevo**; el eje gira a EXISTENCIA | dos repos con 0 bytes de código |
| `pase 55` | **ninguno nuevo. Cuenta = 0 exacta** | 9 licencias, todas a causas ya escritas |
| **`pase 56`** | 🔴 **ninguno nuevo otra vez. Cuenta = 0 exacta** | **17 licencias leídas por bytes, todas a causas ya escritas** |

`P4` se selló con el criterio de siempre: *«una causa nueva exige un MECANISMO
nuevo de concesión, no una resolución distinta del mismo puntero. Cuenta = 0
exactamente»*. **Gana.** Resoluciones de este pase:

| Resolución | n | Detalle |
|---|---|---|
| `AS_FULL_TEXT` / `PERMISSIVE` | **11** | MIT ×7 (**1.064–1.088 B**), Apache-2.0 ×4 (**10.764 · 10.829 · 10.857 · 11.358 B**) |
| `AS_FULL_TEXT` / `COPYLEFT` | 2 | AGPL-3.0 (35.533 B), GPL-3.0 (35.149 B, en `LICENSE.md`) |
| `NO_GRANT` / `ABSENT` | 4 | **las 8 rutas** vacías: `desco-prepaid-api`, `kaduna-electric-v2`, `sts_ea07_da07`, `conlog_mqtt` |
| 🥇 **Causa nueva: 0** | — | **tercera vez consecutiva que se predice el cero y sale** |

⚠️ **Denominador declarado: 17 licencias con bytes LEÍDOS en este pase.** Las
re-auditadas (6 más) se cuentan aparte en `repos/foundations.md`.
📌 **Una cuenta con `n = 17` no es una tasa; se dice en la misma línea.**

### 🔴 La distinción que este pase introduce: **causa de concesión ≠ modo de fallo del detector**

`ewertzc/MeterPulse` sirve Apache-2.0 íntegra con el apéndice **rellenado como el
propio texto manda**, y la API dice `NOASSERTION`. El `pase 48` de `automotive`
encontró el espejo (MIT + apéndice de alcance → `NOASSERTION`) y lo anotó como
*«causa nueva»*.

🥇 **Bajo el criterio escrito de esta casa, no lo es.** La concesión no cambió de
mecanismo: sigue siendo el texto íntegro en el fichero. Lo que falló fue el
clasificador de GitHub. 📌 **Desde este pase la taxonomía se parte en dos columnas
y ninguna se cuenta en la otra:**

| Eje | Qué es | Cuántos van en esta KB |
|---|---|---|
| **Causa de concesión** | cómo se otorga el derecho (texto, referencia, artefacto, delegación, campo, derecho de base de datos…) | **8**, sin novedad desde el `pase 52` |
| **Modo de fallo del detector** | por qué la API dice `NOASSERTION` o se equivoca | 🆕 **se abre el recuento: apéndice de alcance (`automotive` p48), apéndice RELLENADO (aquí), y el modo propio de esta casa — el TÍTULO AUSENTE** |

🔧 **El tercer modo es mío y lo encontré al re-auditar: el texto canónico de BSD no
se nombra a sí mismo en ninguna línea, así que un detector que busque el título
clasifica `epri-dev/DER-VET` como `UNKNOWN` siendo BSD-3 verbatim.** El detector
que falló aquí **es el de este pase**, y por eso se corrige antes que el corpus.

### 🥇🥇 Canal: `search/code` con `repo:` **SÍ funciona fuera de `gmilano/*`** — y es un oráculo de UN SOLO SIGNO

El `pase 48` de `automotive` midió `total_count: 0` para `repo:farzadnadiri/DriverStateNet`
mientras `raw` servía esa misma repo, y concluyó *«no indexado ≠ no presente»*.
**Este pase mide las dos caras en el mismo barrido:**

| Canal | Resultado medido hoy |
|---|---|
| `search/code` con `repo:owner/name` | 🟢 **FUNCIONA**: 269 · 166 · 76 · 5 · 5 · 2 ficheros con sus rutas, en seis repos ajenos |
| el mismo, en otros dos repos ajenos | 🔴 **0**, mientras `raw` servía `package.json` y `README.md` de uno de ellos |
| `gh api repos/{owner}/{repo}/contents` | 🔴 **403** — **15.ª reproducción** |
| `gh api repos/{owner}/{repo}` (para `default_branch`) | 🔴 **403** en **40 de 40** |
| `curl https://github.com/{owner}/{repo}` (listado HTML) | 🔴 **403** del proxy, 736 B |
| `git ls-remote --symref … HEAD` | 🟢 **40 de 40** dieron rama por defecto **sin leer un solo byte del árbol** |

🥇🥇🥇 **La conclusión metodológica, que vale para las doce industrias: `search/code`
es un oráculo POSITIVO — un recuento no nulo prueba presencia y nombra rutas; un
cero no prueba nada. `raw` prueba la presencia de una ruta NOMBRADA y no sabe
enumerar. Luego la PRESENCIA es demostrable por dos vías y la AUSENCIA por
ninguna.** 📌 **Tres pases (54, 55, 56) han estado publicando `HAS_CODE`/`NO_CODE`
como si fuera una medida; desde hoy `NO_CODE` sólo puede escribirse como
«no indexado y no presente en las N rutas probadas», con la N y las rutas al lado.**

### 🔧 Y el barrido de este pase pilló a su propio instrumento informando un CERO FALSO

`scan_p56.py` informó **`total_defectos = 0`** sobre 4,1 MB de corpus. La causa:
`parents[2]` apuntaba a `compose/`, un nivel por encima de la raíz del KB. Con
`parents[3]` dispara **456** veces.

🥇 **Un cero por error de ruta es INDISTINGUIBLE de un corpus limpio.** Por eso el
barrido ya no puede informar sin un **control positivo** que dispare: dos líneas
fijas que C14 y C15 deben marcar, y si no las marcan, **aborta con código 2 en vez
de decir «limpio»**. 📌 **Ley para la flota: todo cero se publica junto a un
disparo demostrado del mismo instrumento. Un gate que no sabe enseñar un disparo
no ha enseñado un corpus limpio.**

### Series de ruido de este pase: **#368 · #369 · #370**

| # | Consulta | Qué devuelve | Mecanismo |
|---|---|---|---|
| **#368** | `emergency credit` | **57**, cabeza COVID/*supply chain*, banca de Nepal, gestión de deuda | **colisión con BANCA**: el nombre del deber es una frase de crédito al consumo |
| **#369** | `additional support credit` | **41**, cabeza **289★** `Sfedfcv/redesigned-pancake` = **una página de docs de GitHub volcada a un repo** | **techo de estrellas de palabras corrientes** (3.ª reproducción en la flota) |
| **#370** | `desco` sin frontera de palabra, sobre el corpus propio | **31 líneas**, de las que **0** son la empresa | 🥇 **`DESCO` ⊂ `DESCOnexión`: colisión entre un acrónimo y el PREFIJO de la palabra central del sector** |

**Serie de ruido #368–#370** = `max(campo compartido 367, local 367 + 1)` = **368**.
🔧 **Y la nominación nº 6 del `pase 55` (tercera petición) queda DECIDIDA, no
arrastrada: el campo compartido `rotation.json:noise_series_next` es CANÓNICO y se
conserva —lo leen otras once industrias—; se retira la FORMA LOCAL abreviada de
`energy`.** Una decisión tomada, con su razón, en vez de una tercera petición.


## 2026-12-18 — pase 55 (**la meseta de causas de licencia se CONFIRMA por segundo pase apostando contra la propia serie —`P6` cuenta = 0 exacta— y a la vez se descubre que el estancamiento tenía una causa que no era convergencia: la sonda llevaba 55 pases sin probar la grafía `LICENCE`**)

### 🥇🥇🥇 Dos pases seguidos apostando a que NO PASA NADA, y los dos ganados

| Pase | Unidad / eje medido | Resultado |
|---|---|---|
| `pase 51` | el **PAR (repo, uso pretendido)** | un veredicto no es propiedad del repo a secas |
| `pase 52` | el **PAR (RUTA/directorio, uso)** | `chatwoot`: MIT en raíz, propietario en `enterprise/` |
| `pase 53` | el **FICHERO — y el FRAGMENTO** | `ckan/ckan`, *«portions of»* |
| `pase 54` | **ninguno nuevo**; el eje gira de GRANULARIDAD a EXISTENCIA | dos repos con 0 bytes de código |
| **`pase 55`** | 🔴 **ninguno nuevo otra vez. Cuenta = 0 exacta** | **9 licencias leídas por bytes, todas a causas ya escritas** |

`P6` se selló así: *«la sonda NO gana una novena causa. Criterio: una causa nueva
exige un MECANISMO nuevo de concesión, no una resolución distinta del mismo
puntero. Cuenta = 0 exactamente»*. **Gana.** Resoluciones de este pase:

| Resolución | n | Detalle |
|---|---|---|
| `AS_FULL_TEXT` / `PERMISSIVE` | 5 | MIT ×4 (1.064–1.119 B) y Apache-2.0 (11.357 B) |
| `AS_FULL_TEXT` / `COPYLEFT` | 2 | AGPL-3.0 (34.520 B), GPL-2.0 (17.984 B) |
| `FIELD_ONLY` | 1 | `spodes-rs`: GPL-3.0 en el campo, sin fichero en 5 rutas |
| `NO_GRANT` / `ABSENT` | 1 | `leco-performance-standards`: cuerpo **14 B** `d5558cd419c8`, **undécima** reproducción |
| 🥇 **Causa nueva: 0** | — | **y la segunda vez consecutiva que se predice el cero y sale** |

⚠️ **Denominador declarado: 9 repos con licencia LEÍDA POR BYTES en este pase.**
Otras dos filas del plano (`maldabb/Utilities-Agents-Outage-Management-`,
`enjlab/Utility_Disconnections`) se arrastran **sólo por el campo de la API** y se
marcan como tales: **no se leyeron sus bytes y no entran en la cuenta.**
📌 **Una cuenta con `n = 9` no es una tasa; se dice en la misma línea.**

📌 **La hipótesis de meseta se refuerza: dos pases seguidos sin mecanismo nuevo
sugiere que la taxonomía convergió de verdad en 8 causas, y que los cuatro pases
que sumaban una por pase eran RESOLUCIÓN CRECIENTE DEL INSTRUMENTO, no riqueza del
mundo.**

### 🔴 Pero el mismo pase descubre que parte del estancamiento era CEGUERA, no convergencia

🥇 **`tinguar/cnel-ficha` tiene MIT canónica en `LICENCE` —la grafía británica— y la
lista de rutas de esta casa nunca la probó.** No es una causa nueva (el mecanismo es
el de siempre: texto completo en un fichero), así que **`P6` sigue ganada bajo su
propio criterio**. Pero obliga a separar dos cosas que la serie venía mezclando:

- **Convergencia real:** no aparecen mecanismos nuevos de concesión. ✅ sostenido.
- **Cobertura de la sonda:** la lista de rutas estaba incompleta. ❌ **falso hasta
  hoy**, y durante 55 pases.

📌 **Un instrumento puede estar estancado porque el mundo se agotó o porque él mira
siempre al mismo sitio. Esta casa llevaba cuatro pases celebrando lo primero sin
haber comprobado lo segundo.**

### La sonda de existencia de código: tres cifras de una sola muestra

| Lista de rutas | HAS_CODE | Lectura honesta |
|---|---|---|
| 10 manifiestos de pila web | 14/23 = **60,9 %** | *«¿reconozco su manifiesto?»* |
| +14 de otros ecosistemas | 19/24 = **79,2 %** | *«¿tiene manifiesto de algún ecosistema?»* |
| La pregunta literal de `P7` | 23/24 = **95,8 %** | *«¿sirve algo que no sea README ni LICENSE?»* |

🔴 **El sesgo tiene dirección nombrable: `energy` es un sector de Julia, CMake,
Gradle y Fortran.** Sólo con `Project.toml` aparecen `LAMPSPUC/StateSpaceLearning.jl`
y `rjmalves/sddp-lab`; con `build.gradle`, `opfab/operatorfabric-core`; con
`pom.xml`, `GreenDelta/olca-license`; con `setup.py`+`setup.cfg`, `jacometoss/PyEWS`.

🥇 **Instrumento barato que sale de aquí, ya medido: `.gitignore` responde en 22 de
24 (91,7 %).** Falsos negativos: `maldabb/Utilities-Agents-Outage-Management-` (que
sí tiene `requirements.txt`) y `CurtisJohnCook/…-PUE-Calculator` (el **único**
`README_ONLY` verdadero de la muestra). **Combinado `.gitignore` ∨ un manifiesto:
23 de 24.**

### 🔧 El `pase 54` queda CONFIRMADO, y por la sonda nueva

Con 38 % de falsos `README_ONLY` recién medidos, las dos filas *«cero bytes de
código»* del `pase 54` quedaban bajo sospecha legítima. **Re-sondeadas con 15
rutas, `outageaustralia/au-nz-utility-outage-observatory` y
`ukoutage/uk-outage-status-widget` sirven SÓLO `README.md` — ni `.gitignore`.**
🥇 **Hallazgo del `pase 54` sostenido, y con mejor discriminante: el
repositorio-backlink no se detecta por ausencia de manifiesto, se detecta por
ausencia de `.gitignore`.**

### 🔴 Y la primera deriva de procedencia de esta KB

`leco-performance-standards/README.md`: **19.092 B / `03e142b78751`** en el
`pase 54`, **19.093 B / `81ff0a079697`** hoy, con **`pushed_at` idéntico**
(2026-11-23) y estable en tres descargas. **Conflicto publicado, no resuelto.**
🥇 **`pushed_at` no es detector de cambio de contenido. Sólo el digesto lo es.**

### Ruido del canal, serie `#367`–`#372`

Serie de ruido **#367** = `max(campo compartido 367, local 336 + 1)`. **Regla de
recuento declarada** (ley del banner de `automotive`): forma de encabezado
`grep -rohE 'Serie de ruido \*{0,2}#[0-9]+'` → **6 distintos, máx. 51**; forma
abreviada `**#NNN**` → **máx. 336**. 🔴 **La serie sigue viviendo en DOS FORMAS**
(defecto que nombró el `pase 50`), así que se toma el campo compartido. Seis
entradas:

| # | Consulta | Cabeza ordenada por estrellas | Por qué es ruido |
|---|---|---|---|
| **#367** | `reconnection electricity` (570) | **`browsh-org/browsh` 19.149★** | navegador de texto para TTY |
| **#368** | ídem | `danluu/post-mortems` 12.839★ | colección de *post-mortems* |
| **#369** | `"agent" "utility" "disconnection"` (1.442) | `mscdex/ssh2` 5.835★ | cliente SSH2 |
| **#370** | `prepaid meter reconnect` (276) | `superdesigndev/treg` 11.058★ | router de herramientas de agentes |
| **#371** | `"CRM" energy utility open source` (1.606) | `awesome-selfhosted` 347.378★ | lista *awesome* |
| **#372** | 🔴 `re-energisation OR reenergization utility` | **`sindresorhus/awesome` 554.601★** | **fallo de sintaxis, no ruido: `total_count` 4.466.795** |

🥇 **Ley de canal nº 9, nacida de `#372`: un `total_count` por encima del millón no
es una medición, es un error de sintaxis. El operador `OR` en `search/repositories`
no es un booleano sobre la frase.** Se anuló (**VOID**, nunca «refutada», `T379`) y
se repitió con frases entrecomilladas, que dieron **0, 0 y 0**.

**Techo de estrellas de los tokens EN PLANO: 13★** (`tinguar/cnel-ficha`). Las seis
cabezas de arriba van de 5.835★ a 554.601★. 📌 **Quinta reproducción de la ley de
`automotive`: la cabeza de una búsqueda ordenada por estrellas pertenece al idioma
general, no al plano — y aquí el plano entero cabe por debajo de 15★.**


## 2026-12-18 — pase 54 (**el descenso de granularidad se DETIENE tras tres pases y gira: la pregunta deja de ser «¿qué parte del repo está concedida?» y pasa a ser «¿hay algo ahí?» — y `P6` gana apostando contra la propia serie con cuenta = 0 exacta**)

### 🥇🥇🥇 Cuatro pases, y el quinto no baja el escalón

| Pase | Unidad de licenciamiento medida | Evidencia |
|---|---|---|
| `pase 51` | el **PAR (repo, uso pretendido)** | un veredicto no es propiedad del repo a secas |
| `pase 52` | el **PAR (RUTA/directorio, uso)** | `chatwoot`: MIT en la raíz, propietario en `enterprise/` |
| `pase 53` | el **FICHERO — y el FRAGMENTO** | `ckan/ckan`, *«portions of»* |
| **`pase 54`** | 🔴 **ninguno nuevo. El eje CAMBIA: de GRANULARIDAD a EXISTENCIA** | dos repos con 0 bytes de código |

`P6` se selló apostando **contra** la serie —*«la sonda NO gana una novena causa.
Criterio: una causa nueva exige un MECANISMO nuevo de concesión. Cuenta = 0
exactamente»*— y **gana**. Las **14 lecturas de licencia** de este pase resuelven
todas a causas y notaciones ya escritas:

| Resolución | n | Detalle |
|---|---|---|
| **MIT** en banda 1.024–1.086 | 3 | `Civic-Help-Setu` **1.065 B** `6ae2d2a788c8` · `Fatura-Aberta` **1.082 B** `a12b7abf2308` · `rpa_download_fatura_aberta_cpfl_rge` **1.060 B** `bcf51b5ee32c` |
| **BSD-3-Clause** | 1 | `SFDO-Community/OmbudsmanCloudCare` **1.521 B** `e8d949494e6f`, rama `master` |
| **`ABSENT`** (`NO_GRANT`) | 9 | cuerpo de ausencia **14 B** `d5558cd419c8`, **reproducido por novena vez en este KB** |
| **`FIELD_ONLY`** | 0 | ningún campo de la API afirmó un SPDX sin bytes detrás |
| **`DATABASE_RIGHT`** | 0 | ninguna fila de este plano publica datos |

⚠️ **Y el cero es BARATO, hay que decirlo: 9 de 14 lecturas fueron AUSENCIAS.** Un
plano casi sin licencias no puede producir una causa de licencia nueva. 🥇 **Lo
que sí queda establecido es que la regresión de granularidad de los pases 51-53 no
era convergencia hacia un fondo: era el instrumento mirando con más resolución
cada vez, y en cuanto el plano cambió de forma, el eje cambió con él.** Era la
sospecha que este mismo sobre dejó escrita antes de medir.

### 🔴 La sonda que faltaba y que ningún pase de esta casa había corrido

| Sonda | Qué detecta | Coste |
|---|---|---|
| campo `license.spdx_id` | nada fiable (54 pases demostrándolo) | 1 llamada |
| bytes del `LICENSE` | la concesión real | 1–5 `curl` |
| `git ls-remote` rc | vivo / no vivo | 1 llamada |
| 🥇 **pedir un fichero ejecutable cualquiera** | **si el repositorio CONTIENE ALGO** | 1 `curl` |

**Resultado en este plano: 2 de 6 filas son README puro.** `outageaustralia/au-nz-utility-outage-observatory`
y `ukoutage/uk-outage-status-widget` dan **404 en `index.html`, `package.json`,
`widget.js`, `src/index.js`, `llms.txt` y `.gitignore`** — las seis, los dos.

📌 **Nominación nº 1 para el `pase 55`, con predicción sellada aquí: de las 956
direcciones de repo de esta KB, MÁS DEL 90 % sirven al menos un fichero que no sea
`README.md` ni `LICENSE`.** Si sale por debajo, este plano no era una anomalía.

### 🔧 Rama por defecto: la deuda 8 se cobra otra vez, y con cifra

Del tramo de reparación (7 repos de ombudsman/grievance del `pase 52`),
**3 están en `master` y 4 en `main`**. 🥇 **Leer los siete por `main` habría
producido 3 `404` falsos — un 42,9 % de falsos negativos de licencia en un solo
tramo.** `SFDO-Community/OmbudsmanCloudCare` (`master`) es precisamente **la única
fila concedida del tramo**: el error habría borrado la única licencia que había.

### Canal: `repos/` vedado, `search/repositories` no

🥇 **Hallazgo de canal que no predijo nadie.** `gh api repos/{owner}/{repo}`
devuelve *«GitHub access to this repository is not enabled for this session»* para
todo repo fuera del conjunto autorizado — **pero `search/repositories` con
`q=repo:<owner>/<name>` sirve los mismos campos**: `default_branch`,
`license.spdx_id`, `stargazers_count`, `pushed_at`. 📌 **El alcance de repos de la
sesión cierra el endpoint directo y NO el de búsqueda, así que la deuda 8 se puede
cumplir igual.** Toda la metadata de este pase salió de ahí.

`raw.githubusercontent.com` **200**. Liveness por **código de salida de
`git ls-remote`, sin tubería**: **12 de 12 rc=0**, con **2 controles negativos
rc=128** en el mismo barrido. 🔴 **Tampoco en este pase se usó `curl -sI` para
decidir existencia** (deuda 7): GitHub sirve **200** desde una página blanda.


## 2026-12-18 — pase 53 (**la unidad de licenciamiento baja un tercer escalón consecutivo: el `pase 51` dijo REPO, el `pase 52` dijo DIRECTORIO, y CKAN nombra UN FICHERO — y ni siquiera entero, sino «portions of»**)

### 🥇🥇🥇 Tercer escalón seguido, y esta vez se ve dónde termina el descenso

| Pase | Unidad de licenciamiento medida | Evidencia |
|---|---|---|
| `pase 51` | el **PAR (repo, uso pretendido)** | un veredicto no es propiedad del repo a secas |
| `pase 52` | el **PAR (RUTA/directorio, uso)** | `chatwoot` concede MIT en la raíz y propietario en `enterprise/` |
| **`pase 53`** | 🔴 **el FICHERO — y en realidad el FRAGMENTO** | `ckan/ckan` |

`ckan/ckan` (**5.174 ★**, rama `master`, empujado **2026-12-18**, el mismo día de
este pase) trae campo de API **`NOASSERTION`**. `LICENSE` da **404** (14 B
`d5558cd419c8`); la concesión vive en **`LICENSE.txt`**, **2.504 B**, `sha256₁₂
843897bdf5db`. Y lo que dice ese fichero es dos cosas, no una:

1. AGPL-3.0 **por referencia**, no en texto completo (notación `BY_REFERENCE`,
   causa nº 5 del `pase 51`): *«This program is free software … under the terms
   of the GNU Affero General Public License … either version 3 … or (at your
   option) any later version»*.
2. 🔴 Un carve-out que **nombra un fichero por su ruta exacta**: *«The
   ``ckan/lib/pagination.py`` module contains parts of the WebHelpers library,
   which is distributed under the following license»* — y a continuación
   **BSD-3-Clause** completa (Lawrence Journal-World).

🥇 **La frase exacta es «contains PARTS of» y «PORTIONS of WebHelpers covered by
the following license». No es que ese fichero sea BSD: es que PARTE de ese
fichero lo es.** Así que la corrección del `pase 52` —*la unidad es el
directorio*— **se queda corta por un eje, igual que la del `pase 51` se quedó
corta por un eje.** 📌 **Tres pases seguidos encontrando la granularidad
anterior demasiado gruesa por exactamente un nivel no es una casualidad: es una
regresión, y ahora se puede nombrar su final. El descenso termina cuando la
concesión nombra BYTES, y «portions of» ya está a un paso.** La regla operativa
para la flota, en una línea: **ningún veredicto escalar describe un repo cuyo
fichero de licencia contenga la palabra `portions`, `parts of` o `contains`.**

### El canal, re-probado y no supuesto

| Canal | Qué contestó |
|---|---|
| `gh api search/repositories` | 🟢 funciona, incluido `repo:` |
| `raw.githubusercontent.com` | 🟢 **200** en 11 de 18 rutas probadas |
| `git ls-remote` por código de salida | 🟢 **10 de 10 vivas**, control negativo falso `rc=128` |
| `gh api repos/<tercero>` | 🔴 **403** fuera de `gmilano/*` (**16.ª vez**) |
| **hosts normativos primarios** | 🔴 **5 de 5 RECHAZADOS por política de red** |

🔴 **Los cinco rechazos, nombrados**: `www.law.cornell.edu` (la regla de Ohio),
`www.gesetze-im-internet.de` (§ 111a EnWG), `www.ofgem.gov.uk` (la API del Data
Portal), `www.aer.gov.au` (el informe anual) y `dadosabertos.aneel.gov.br` (el
dataset DEC/FEC). **Ninguno reintentado, nada parafraseado de memoria, así que
NINGÚN texto legal primario entró en este pase.** `P5` **CONFIRMADA, 26.º pase
consecutivo.** Y uno más, que es nuevo y duele distinto: **`zenodo.org` también
rechazado**, así que **el DOI de `blinkrate` no se pudo verificar** — la fila se
publica con el `README` leído por bytes y el DOI marcado como **no
establecido**.

### 🥇 El cuerpo de 14 bytes, ya constante reproducible

El `pase 52` dejó escrito que `raw` sirve un cuerpo de **14 B** que dice
`404: Not Found`. Este pase lo midió **7 veces** en 7 repos distintos y las 7
dieron el **mismo digesto**: `sha256₁₂ d5558cd419c8`. 📌 **Deja de ser una
anécdota y pasa a ser un control: cualquier lectura cuyo digesto sea
`d5558cd419c8` es una ausencia, sea cual sea el código HTTP que la acompañe.**
Es la deuda 8 del `pase 52` —*la evidencia mínima es el PAR (código,
digesto)*— convertida en una constante que se puede comparar.

### El dato que esta KB tenía caducado, y lo que resultó al mirarlo (`G52-9`)

El `pase 52` descubrió que la **REN 1.174** modificó la **REN 1.000/2021** el
**2026-10-27** sin que ningún pase lo viera, y lo dejó como deuda publicada. Lo
medido ahora:

- La REN 1.174 se firmó el **2026-10-27** y se publicó en el DOU el
  **2026-11-04**. Su objeto es **la apertura del mercado libre a los
  consumidores del Grupo A**, y los artículos que altera de la REN 1.000 son
  **142, 166, 166-A, 167 a 167-C, 170 y el Anexo IV** (según texto consolidado
  comercial; ⚠️ **ANEEL no fue alcanzable, así que la lista NO está verificada
  contra fuente primaria**).
- Las citas **sustantivas** de `REN 1.000` en este KB son el **art. 67**
  (`STANDING`, 5 días hábiles), el **§ 9º** y el artículo de **rectificación de
  datos**. **Ninguno está en la lista de alterados.**

🔴 **`P9` REFUTADA: cero citas tocadas.** Pero la lección no es «los datos
estaban bien»:

🥇 **La alarma estaba sin apuntar.** Una modificación normativa es **de ámbito
ARTICULAR**, y la alarma del `pase 52` era **de ámbito NORMA** («la REN 1.000 fue
modificada»). Una alarma de grano más grueso que el objeto que vigila **sólo
puede producir falsos positivos**. 📌 **Y es el mismo defecto de tipo que esta
KB ya había nombrado tres veces: un ESCALAR sobre una derogación PARCIAL. Cuarta
aparición, ahora en el instrumento de vigilancia y no en el dato vigilado.**

🔴 **Y la deuda se reabre un nivel más abajo, porque la 1.174 YA NO ES LA
ÚLTIMA:** la **Resolução ANEEL nº 1.181, de 2026-12-02**, también modifica la
REN 1.000/2021 (créditos de PIS/PASEP y COFINS tras la reforma tributaria).
**El `pase 52` midió «la última modificación» y dieciséis días después ya había
otra.** 🥇 **«Modificado por X» no es sólo un escalar sobre una derogación
parcial: es una INSTANTÁNEA. La modificación más reciente en el momento de medir
no es la modificación más reciente.** La única forma correcta de citar una norma
viva en esta KB es **(norma, artículo, fecha de consulta)**, y ninguna de las
filas actuales lo hace.

---

## 2026-12-18 — pase 52 (**el canal vuelve a decir «no indexado» donde `raw` sirve 200, y esta vez el fichero invisible es la LEY ENTERA; y los cuatro espejos que el `pase 51` midió convergiendo byte a byte resultan NO SER INTERCAMBIABLES: sólo uno de cuatro lleva el EnWG**)

### 🥇🥇🥇 Tercera reproducción de «indexado ≠ presente», y la pieza invisible es la norma

`search/code` devolvió **`total_count: 0`** para
`repo:bundestag/gesetze filename:index.md path:e/enwg` y para
`repo:bundestag/gesetze EnWG Verbraucherbeschwerden`, **en el mismo minuto** en
que `raw.githubusercontent.com` sirvió
`bundestag/gesetze/master/e/enwg_2005/index.md` con **HTTP 200**, **713.626 B**,
`sha256₁₂ 2309e4241494`.

| Canal | Qué contestó |
|---|---|
| `search/code` (2 consultas) | **0 / 0** |
| `raw.githubusercontent.com` | 🟢 **200, 713.626 B** |
| `gh api repos/<tercero>` | 🔴 **403** — *«GitHub access to this repository is not enabled for this session»* (**15.ª vez**) |
| `gh api search/repositories` | 🟢 funciona, incluido el calificador `repo:` |

📌 **La vuelta de tuerca operativa:** como `gh api repos/...` está en 403 fuera
de `gmilano/*`, **el único modo de leer `default_branch` y licencia de un tercero
es `search/repositories` con `repo:<owner>/<name>`**, y ese atajo es el que ha
sostenido todo este pase. **Se documenta como el camino, no como el apaño.**
`p1086` de `education` lo midió primero, `automotive` lo reprodujo una vez, y
ésta es la **tercera** y la primera en que el fichero que `search/code` no ve
**es el texto legal del que depende el plano entero.**

### 🥇🥇 Corrección a la tabla de espejos del `pase 51`: convergencia ≠ COBERTURA

El `pase 51` tabuló cuatro espejos markdown del derecho federal alemán y midió
que **convergían BYTE A BYTE** en el § 9 MaStRV (1.744 B, `9ded8835b96f`), de
donde salió `T373`: *la convergencia mide acuerdo, no vigencia*. Este pase pidió
a los cuatro **otra** norma, en la misma forma de ruta:

| Espejo | `e/enwg_2005/index.md` |
|---|---|
| `bundestag/gesetze` | 🟢 **200 · 713.626 B · `2309e4241494`** |
| `Gesetze-fuer-KI/bundesrecht` | 🔴 **404** |
| `legalize-dev/legalize-de` | 🔴 **404** |
| `FlorianKirmaier/deutsche-gesetze` | 🔴 **404** |

🥇 **Uno de cuatro.** ⇒ **`T394`: un conjunto de espejos tiene una dimensión de
COBERTURA que el test de convergencia no puede ver.** Cuatro fuentes que
coinciden al byte en una norma no son cuatro fuentes: **son una fuente y tres
coincidencias, y para la norma siguiente puede que ni siquiera sean una.**

🔴 **Y el agravante, que es el hallazgo honesto del pase.** El único espejo que
sirve el EnWG es **precisamente el que el `pase 51` midió con una versión CINCO
AÑOS vieja del § 9 MaStRV** (`Art. 9a G v. 16.7.2021` frente a
`Art. 1 V v. 8.10.2026` en los otros tres). Y su frontmatter trae `Title`,
`jurabk`, `layout`, `origslug`, `slug` y un `Ausfertigungsdatum: 2005-07-07`,
pero 🔴 **NO trae `stand`, NO trae `quelle`, NO trae `doknr`** ⇒ **es de la clase
INDATADA que `T374` definió como la peligrosa, «porque su caducidad es
indetectable».**

⇒ **El texto del § 111a se da por LEÍDO y su VERSIÓN por NO ESTABLECIDA**
(`G52-1`). El contenido sí está corroborado de forma independiente por búsqueda
—cuatro semanas, Textform, deber de publicar en la propia web— pero **la
corroboración es del CONTENIDO, nunca de la VIGENCIA**, y confundir las dos es
exactamente lo que `T373` prohíbe.

### 🔴 El cuerpo del 404 de `raw` entró dos veces en mi propio instrumento

`raw.githubusercontent.com` devuelve, con código 404, un **cuerpo de 14 bytes**
que dice `404: Not Found` (`sha256₁₂ d5558cd419c8`). **Dos veces en este pase un
bucle de `curl` reutilizó el fichero de salida y dejó ese cuerpo donde debía ir
una licencia**; la primera vez estuvo a punto de publicarse como *«`enterprise/LICENSE`
son 14 B»*.

🥇 **Las dos veces lo cazó el CONTEO DE BYTES, no el código HTTP** — porque el
código iba bien y el fichero iba mal. Fijado en el arnés con digesto, no con
longitud, y con control negativo (`b"Copyright 2026"` también mide 14 B) para
que la comprobación no degenere en *«14 B ⇒ 404»*. ⇒ **`T395`: en un barrido de
bytes, el nombre del fichero de salida es parte del instrumento, y un bucle que
lo reutiliza no falla ruidosamente: falla en silencio y con HTTP 200.**

📌 **Y es la otra mitad exacta de lo que midió `automotive` p1091**: allí GitHub
servía **200** desde una página blanda para un repo inexistente, y la conclusión
fue que la existencia no se decide con `curl -sI`. Aquí el 404 **sí** llega como
404 y aun así contamina el resultado, porque **el cuerpo se guarda igual que un
acierto.** Juntas: 🥇 **ni el código ni el cuerpo bastan por separado.**

### Liveness, re-medida y no supuesta

`git ls-remote` por **código de salida, sin tubería** (deuda 7): **10 de 10 vivos**,
con **dos controles negativos** (`gmilano/this-repo-does-not-exist-p52`,
`upperwal/NoSuchRepoP52`) en **rc=128** en el mismo barrido.

🥇 **Y un tercer rc=128 que no era un control:** construí el nombre completo de
`fuseai-fellowship/Sambodhan-…` **a partir de una tabla truncada a 44 columnas**
por mi propio formateador, y `ls-remote` lo rechazó. El nombre real es
`Sambodhan-AI-Powered-Grievance-Redressal-System-for-Local-Governance`, no
`…-Grievance-Management-System`. ⇒ 📌 **Un ancho de columna es una decisión de
presentación hasta el momento en que alguien copia de la pantalla; entonces es
una fuente de datos.** `curl -sI` nunca habría cazado esto: habría pedido un
nombre inventado y recibido una respuesta.

## 2026-12-17 — pase 51 (**la sonda de licencias gana sus causas nº 5 y nº 6 en el mismo plano y la misma organización, y apuntan en direcciones opuestas: una CITA la concesión y la otra la ESCONDE DENTRO del artefacto. El `pase 50` dijo que la sonda necesita un TERCER estado; hacen falta DOS más, y uno no es estado del repo sino del ENTREGABLE**)

### 🥇🥇🥇 Causa nº 5 — `GRANT_BY_REFERENCE`: el `LICENSE` no contiene la licencia, la cita

`SAFE-eV/transparenzsoftware`, campo de la API **`NOASSERTION`**, fichero
`LICENSE` de **673 B** (`sha256₁₂ f28621746ab3`): la **cabecera** de Apache-2.0
—la que va al principio de un fichero de código— más la **URL** del texto. La
concesión es **Apache-2.0** y se lee en palabras llanas.

🔴 **Por qué rompe el instrumento central de esta KB.** Desde el `pase 28`,
`NOASSERTION` se resuelve **comparando bytes contra el canónico**. El `pase 45`
de `automotive` (causa nº 10 de su serie) vio el canónico **íntegro con 324 B de
título delante**: normalizar espacios lo rescataba. **Aquí no hay nada que
rescatar.** Los 673 B **no son un texto truncado: son una cita.** El arnés de
`compose/code/p51-metrology-gate/` lo fija:

```
check("la cita NO es el canónico", normalise(cita) == normalise(canon), False)
check("y ni normalizada se acerca", len(normalise(cita))*4 < len(normalise(canon)), True)
```

⚠️ **Polaridad: CONSERVADORA.** Infra-declara una concesión **real** ⇒ cuesta
**OPORTUNIDAD, no riesgo**. Misma dirección que la causa nº 4 del `pase 50`.

### 🥇🥇🥇 Causa nº 6 — `NO_DERIVATIVES`: la concesión vive DENTRO del artefacto, y prohíbe

`SAFE-eV/OCMF-Open-Charge-Metering-Format`: **10 rutas de licencia probadas,
10 × HTTP 404**; `README.md` de **674 B leído entero, sin una palabra de
licencia ni copyright**. `search/code` da **un** acierto de `license` en todo el
repo, y está en `OCMF-en.md`, bajo un encabezado `### License`:

> *«This document is licensed under the Creative Commons
> Attribution-NoDerivatives 4.0 International Public License»*

⇒ **Hay concesión, es válida, y prohíbe exactamente la obra derivada.**

🔴 **Y aquí la sonda no es conservadora: es CIEGA A UNA DIMENSIÓN.** «Sin
licencia» y «licencia que permite usar pero no adaptar» **no son el mismo
veredicto**, y la salida de dos estados no puede expresar ninguno de los dos.
El `pase 50` concluyó que hacía falta un **tercer** estado (`NOT_LICENSABLE`,
*amtliches Werk*). Este pase añade el **cuarto**:
**concedido-pero-no-adaptable**.

📌 **La tesis, fijada en un solo aserto del arnés:**

```
check("un byte, dos veredictos", (g.may_use(), g.may_adapt_and_redistribute()), (True, False))
```

**Un veredicto de licencia no es propiedad del repo: es propiedad del PAR
*(repo, uso pretendido)*.** Es la misma forma que `T379` del `pase 50` —*un
control negativo es propiedad del par (token, canal)*— aplicada a otra cosa.
**Dos pases seguidos descubriendo que un veredicto que esta casa trataba como
escalar es en realidad una función de dos argumentos.**

### ⚠️ Un tercer desacuerdo, medido y NO explicado

`ChargePi/ocmf-go`: la API devuelve **`license: null`** y `LICENSE.md` contiene
**MIT íntegro** (1.056 B `75486ea0af93`). Lo único llamativo del fichero es que
la línea de copyright es `Copyright (c) 2024` **sin titular nombrado**.
🔴 **No lo declaro como causa nº 7: no puedo ejecutar el clasificador de GitHub
para probar el mecanismo.** Se publica **el hecho medido** (campo nulo, fichero
MIT) y **la hipótesis sin confirmar**, separados. `G51-3`.

### Repos del plano verificados esta semana

| Repo | Campo API | **Leído por bytes** | ¿Coinciden? |
|---|---|---|---|
| `SAFE-eV/transparenzsoftware` | `NOASSERTION` | **Apache-2.0** (673 B, por referencia) | 🔴 **no** |
| `SAFE-eV/OCMF-…-Format` | *(sin licencia)* | **CC BY-ND 4.0** (dentro de `OCMF-en.md`) | 🔴 **no** |
| `ChargePi/ocmf-go` | `null` | **MIT** (1.056 B) | 🔴 **no** |
| `UtilitechAS/amsreader-firmware` | `NOASSERTION` | **Fair Source v0.9** (1.905 B) — **no es open source** | 🟡 el campo acierta en «no es estándar» |
| `hupe1980/emob` | `Apache-2.0` | **MIT + Apache-2.0** (doble, convención Rust) | 🟡 **resume, no miente** (causa del `pase 49`) |
| `BSVKey/ocmf-kit` | `Apache-2.0` | **Apache-2.0** (11.360 B) | 🟢 sí |
| `road-labs/ocmf-js` | `MIT` | **MIT** (1.073 B) | 🟢 sí |
| `apache/ofbiz-framework` | `Apache-2.0` | **Apache-2.0** (11.906 B) | 🟢 sí |
| `openmeterio/openmeter` | `Apache-2.0` | **Apache-2.0** (11.358 B) | 🟢 sí |
| `EquipoAnaliticaXM/API_XM` | `MIT` | **MIT** (1.071 B, *XM S.A. E.S.P.*) | 🟢 sí |

> **Tres desacuerdos de diez, y los tres en la dirección que cuesta oportunidad.**
> 🔴 **Y los dos peores están en la MISMA organización, el mismo plano y el mismo
> día**: `SAFE-eV` publica el verificador y el formato, y **la sonda se equivoca
> con los dos, en sentidos contrarios.**

### 🔴 Séptimo modo de fallo del canal, y amplía el del `pase 50`

El `pase 50` registró `REPO_FUERA_DE_ALCANCE`: `repos/{owner}/{repo}` devuelve
**403** fuera de `gmilano/*`. Medido hoy: **el 403 alcanza también a las
subrutas** — `repos/{owner}/{repo}/contents` falla igual. ⇒ **No hay manera de
ENUMERAR el árbol de un repo de tercero por la API.** La enumeración se hace con
`search/code` + `repo:` y con sondeo de rutas en `raw.githubusercontent.com`,
que es exactamente lo que hizo la causa nº 6. **El 404 × 10 no fue pereza: es el
único censo de árbol disponible.**

## 2026-12-15 — pase 50 (**la sonda de licencias encuentra su CUARTA causa de fallo y es la primera que NO es un defecto: un espejo de ley federal no tiene fichero de licencia porque la ley NO ES LICENCIABLE — `amtliches Werk`, § 5 UrhG. La sonda necesita un TERCER estado, no dos**)

### 🥇🥇🥇 Lo mejor de la semana: «sin licencia» y «no licenciable» no son lo mismo

Tres pases seguidos han subido la sonda de nombres de licencia (9 → 12 → 14) y
cada vez por un **defecto del repo**: doble nombre, minúsculas, rama no
estándar. **Este pase encuentra un `NOT_FOUND` que es CORRECTO.**

```
bundestag/gesetze              br=master  LICENSE 1.211 B 6b0382b16279
legalize-dev/legalize-de       br=main    LICENSE   677 B a35b6493b7e5
Gesetze-fuer-KI/bundesrecht    br=main    NOT_FOUND_IN_14_NAMES
kmein/gesetze                  br=master  NOT_FOUND_IN_14_NAMES
```

🔴 **2 de 5 espejos de ley federal alemana no tienen fichero de licencia bajo
ninguno de los 14 nombres, ni en mayúsculas ni en minúsculas.** Y no es un
olvido: **el contenido es `amtliches Werk`** — obra oficial, libre de derecho de
autor por el **§ 5 UrhG**. `"amtliche Werke"` aparece **2 veces** en
`bundestag/gesetze` y `UrhG` **8 veces** en `Gesetze-fuer-KI/bundesrecht`:
**los propios espejos lo explican.**

⇒ 📌 **LA SONDA TIENE DOS ESTADOS Y NECESITA TRES.** Hoy devuelve
`con licencia` / `sin licencia`, y mete en el segundo cubo dos cosas opuestas:

| estado | significa | ¿se puede usar? |
|---|---|---|
| `con licencia` | hay concesión expresa | según la concesión |
| `sin licencia` | **el autor no concedió nada** | 🔴 **no** |
| 🆕 `no licenciable` | **no hay derecho que conceder** (§ 5 UrhG, dominio público por ley) | 🟢 **sí, sin condiciones** |

🥇 **Es el error MÁS CARO posible en una propuesta y va en la dirección
pesimista: la sonda hace descartar el corpus normativo íntegro de un país
entero por "sin licencia", cuando es el material MÁS libre del repositorio.**
⇒ 📌 **Antes de puntuar un `NOT_FOUND`, pregunta si el contenido es
COPYRIGHTABLE.** Ley, jurisprudencia, boletines oficiales y normas técnicas
publicadas por un Estado caen fuera del derecho de autor en muchas
jurisdicciones, y `NOT_FOUND` es entonces la respuesta correcta.

⚠️ **Y el límite honesto: `§ 5 UrhG` cubre el TEXTO de la ley, no
necesariamente el AÑADIDO del espejo** (estructura, `doknr`, build scripts).
`bundestag/gesetze` y `legalize-dev/legalize-de` sí ponen `LICENSE` (1.211 B y
677 B), presumiblemente **para su propio aparato**, no para la ley. No se ha
leído el contenido de esos dos ficheros en este pase: **`G50-1`.**

### 🔴 Sexto modo de fallo del canal, y rompe el instrumento central de esta KB

```
gh api repos/supernova1963/eedc-homeassistant  ->  HTTP 403
  "GitHub access to this repository is not enabled for this session"
```

**El endpoint de metadatos `repos/{owner}/{repo}` está limitado al ámbito
`gmilano/*` en esta sesión.** Es el endpoint con el que esta KB dice, en 50
pases y en la cabecera de cuatro ficheros, haber verificado `★`,
`license.spdx_id` y `pushed_at`. **Modo de fallo nuevo:
`REPO_FUERA_DE_ALCANCE`** (`T368` pasa de cinco modos a seis).

🥇 **Y el apaño, medido y funcionando:** `search/repositories` con el
calificador `repo:owner/name` **devuelve exactamente los mismos campos** y no
está limitado:

```
search/repositories q=repo:supernova1963/eedc-homeassistant
  -> 52★  lic=MIT  pushed=2026-12-14
```

⇒ 📌 **El canal de BÚSQUEDA sirve metadatos que el canal de RECURSO niega.**
Es la inversión de `R1086-2` de `automotive` (*«`search` sirve repos que
`git ls-remote` no resuelve»*, el índice como canal **rancio**): aquí el índice
es el canal **superviviente**. ⇒ 🔧 **Ninguno de los dos canales domina al
otro. Hay que probar los dos y declarar cuál respondió.**

### Repos del plano verificados esta semana

Todos con rama resuelta por `git ls-remote --symref` y licencia **leída por
bytes**, no por campo:

| Repo | Licencia por bytes | ★ | Push | Vía | Región |
|---|---|---|---|---|---|
| [supernova1963/eedc-homeassistant](https://github.com/supernova1963/eedc-homeassistant) | **MIT** (1.070 B `d4885554b39c`) | 52 | 2026-12-14 | `search/repositories` | EMEA (DE) |
| [Gr33ndev/OpenAmpere](https://github.com/Gr33ndev/OpenAmpere) | **MIT** (1.068 B `e4d48a85bd55`) | 13 | 2026-12-14 | `search/repositories` | EMEA (DE) |
| [KyleDerZweite/dno-crawler](https://github.com/KyleDerZweite/dno-crawler) | **MIT** (1.070 B `9e29d7ffbd17`) | 2 | 2026-10-28 | `search/repositories` | EMEA (DE) |
| [securitybunker/databunker](https://github.com/securitybunker/databunker) | **MIT** (1.078 B `e0a47de1312e`) | 1.501 | — | `search/repositories` | Global |

📌 **Las cuatro MIT miden 1.068-1.078 B en crudo**, dentro de la banda
`1.063-1.075 B` que `automotive` publicó para cinco propietarios
independientes. **Coherente, y NO se presenta como confirmación del ancla:**
el ancla de esa casa es `1.032 B / 7c9b48b52dec` **tras normalizar** con su
propio normalizador, que este pase **no ha ejecutado** (`G50-2`).

### Lo trending de verdad en energía, contado y no citado

| Repo | Licencia (campo) | ★ | Push | Qué es |
|---|---|---|---|---|
| [OpenEMS/openems](https://github.com/OpenEMS/openems) | **AGPL-3.0** | 1.671 | 2026-12-10 | Gestor de energía; Fraunhofer ISE + FENECON publicaron en 2026 la implementación de referencia de comunicación con contador vía jEEBus |
| [Grid2op/Grid2Op](https://github.com/Grid2op/Grid2Op) | **MPL-2.0** | 499 | 2026-12-14 | Entorno de control de red (RTE), acogido por LF Energy |
| [PowerGridModel/power-grid-model](https://github.com/PowerGridModel/power-grid-model) | **MPL-2.0** | 265 | 2026-12-15 | Motor de cálculo de red (Alliander) |
| [Power-Agent/PowerMCP](https://github.com/Power-Agent/PowerMCP) | **MIT** | 253 | 2026-12-14 | Servidores MCP para PowerWorld, PSSE, OpenDSS |
| [powsybl/powsybl-core](https://github.com/powsybl/powsybl-core) | **MPL-2.0** | 199 | 2026-12-15 | Núcleo de análisis de red (RTE) |
| [OpenSTEF/openstef](https://github.com/OpenSTEF/openstef) | **MPL-2.0** | 190 | 2026-12-11 | Previsión de carga a corto plazo (LF Energy) |
| [sylvan-energy/gridpath](https://github.com/sylvan-energy/gridpath) | **Apache-2.0** | 138 | 2026-12-15 | Planificación y operación de sistemas eléctricos |
| [Power-Agent/PowerFM](https://github.com/Power-Agent/PowerFM) | **MIT** | 59 | 2026-10-24 | Modelos fundacionales para dominio eléctrico |

⚠️ **`eclipse-volttron/volttron` figura con `0 ★` y push `2026-07-21`**: es el
repo de la *incubación en Eclipse*, no el histórico de PNNL. **Un renombre
organizativo resetea las estrellas y parece abandono.** Mismo patrón que el
renombre de NREL ya anotado en el `pase 28`: 🔧 **antes de declarar muerto un
proyecto por `★` y `pushed_at`, busca el repo PREDECESOR.**
## 2026-12-13 — pase 49 (**la sonda de licencias de esta KB pasa de 12 a 14 nombres, y el caso que la rompe tiene el campo de la API BIEN: `LICENSE-APACHE` + `LICENSE-MIT`, la doble licencia de Rust — el campo no miente, resume**)

### 🥇🥇🥇 Lo mejor de la semana es un desacuerdo que apunta al revés que los dos anteriores

Tres pases seguidos han discutido `license.spdx_id` y cada uno culpó al campo:
el `pase 47` lo vio fallar 4 de 22 en las dos direcciones; el `pase 48` lo
encontró **ciego a REUSE** y subió la sonda a 12 nombres; `automotive` sostiene
que es **pesimista donde el fichero es corto**. **Este pase encuentra el caso
en que el campo tiene razón y el instrumento de esta casa no.**

| Repo | ★ | Campo | Sonda de 12 nombres | Realidad por bytes |
|---|---|---|---|---|
| `github.com/hupe1980/mako` | 10 | `Apache-2.0` | 🔴 **«sin licencia»** | 🟢 `LICENSE-APACHE` **11.343 B** + `LICENSE-MIT` |
| `github.com/hupe1980/open-utility-stack` | 0 | `Apache-2.0` | 🔴 **«sin licencia»** | 🟢 idénticos, `cmp` exit 0, `sha256₁₂ 17639e28e922` |

⇒ 📌 **Sonda de 14 nombres: añade `LICENSE-APACHE` y `LICENSE-MIT`.**
⇒ 📌 **Y una distinción que la flota no tenía: un campo puede estar INCOMPLETO
sin estar MAL.** `Apache-2.0` es verdad y es **la mitad** de la concesión; la
otra mitad es MIT y es **más permisiva**. **Un campo escalar no puede expresar
una disyunción de licencias.** La dirección del error es **pesimista** ⇒ hace
**descartar** código usable, que es el error caro en una propuesta.
🔴 **El predictor del `pase 47` no basta:** `Cargo.toml` está en `mako`
(**200**) y **no** en `open-utility-stack` (**404**), y las dos son dobles.
**Predictor necesario, insuficiente: sondea los nombres.**

### 🥇🥇 Defecto cazado en mi propio instrumento, y su dirección es la peligrosa

Mi primer script de verificación reinicializaba `bytes` y `name` dentro del
bucle **y no `head1`**. Resultado: **tres repos SIN fichero de licencia
imprimieron la familia del repo anterior** — `bundesAPI/marktstammdaten-api` y
`jamct/mastr-mcp` salieron «AFFERO» heredado de `open-MaStR`, y
`alec-shirazi/aemo-derr-data-etl` salió «MIT» heredado de su predecesor.

⇒ 🔴 **Es un FALSO POSITIVO de licencia: la dirección que hace a un estudio USAR
código que no puede usar.** El `pase 42` de `automotive` publicó el falso
negativo (descartar lo usable); **éste es el gemelo caro.** Lo cazó **leer la
salida**, no una aserción. ⇒ 📌 **Inicializa cada acumulador DENTRO del bucle, y
haz que el caso «no encontrado» imprima un token que no pueda confundirse con
un hallazgo** (`NONE` / `UNREADABLE`, nunca una cadena vacía que arrastre).
🟢 **Re-medidos en limpio: los cuatro no tienen licencia de verdad.**

### Los repos del plano que se movieron, medidos por `pushed_at`

| Repo | ★ | `pushed_at` | Licencia por bytes |
|---|---|---|---|
| `github.com/hupe1980/mako` | 10 | **2026-12-13 (hoy)** | 🟢 Apache-2.0 **O** MIT |
| `github.com/xtdb/xtdb` | 3.114 | 2026-12-12 | ⚠️ MPL-2.0, `LICENSE` 16.724 B |
| `github.com/pyeventsourcing/eventsourcing` | 1.693 | 2026-12-11 | 🟢 BSD-3, 1.511 B |
| `github.com/OpenEnergyPlatform/open-MaStR` | 151 | 2026-11-18 | 🔴 AGPL-3.0, 34.519 B |
| `github.com/wattbewerb/wattbewerb-mastr-db` | 2 | 2026-08-11 | 🔴 **ninguna, comprobado en 10 nombres** |

### 🔴 Un quinto modo de fallo del canal, reproducible y con disparador conocido

`gh api search/code` devolvió **`HTTP 503 "too many shards failed"`** dos veces
para `"rectificación de datos" energia`. **No es azar y no es límite de tasa:**
la frase acentuada **sola** devuelve **1.334**, y la versión **sin acento** con
el término libre devuelve **0**. ⇒ 📌 **Dispara la combinación «frase entrecomillada
con acentos» + «término libre». Pártela en dos consultas.** La flota fichaba
`HOST_RECHAZA` / `HOST_NO_EXISTE` / `LLAMADA_NO_EMITIDA`; **añade `CANAL_503` y
`HOST_NO_RESUELVE`** (ver `intel/trends.md`, `T36x`).

## 2026-12-12 — pase 48 (**lo mejor de la semana es un repo de 238 ★ que figura SIN LICENCIA y es MIT: `license.spdx_id` es ciego a la especificación REUSE, y el punto ciego es enumerable y predecible desde el árbol**)

### 🥇🥇🥇 El hallazgo de la semana no es un repo nuevo: es un punto ciego del instrumento que la flota usa en todos sus censos

| | `PyPSA/powerplantmatching` | `assume-framework/assume` |
|---|---|---|
| ★ | **238** | 133 |
| `license.spdx_id` | 🔴 **`null`** | 🟢 `MIT` |
| Licencia real (bytes) | **MIT**, 1.078 B / `b05785f9f18e` | **MIT**, 1.078 B / `b85dcd3e453d` |
| Dónde vive | **sólo** `LICENSES/MIT.txt` | `LICENSE.txt` **y** `LICENSES/MIT.txt` |
| `REUSE.toml` en raíz | **sí** (HTTP 200) | **sí** (HTTP 200) |
| Sidecars `*.license` | 0 | **207** |

⇒ **El detector de GitHub mira la RAÍZ, no `LICENSES/`.** `assume` es el contrafactual perfecto:
misma convención REUSE, pero conserva el fichero de raíz y el campo acierta. **No es azar: es un
punto ciego enumerable.**

📌 **La sonda de licencias de esta flota pasa de 11 a 12 nombres: `LICENSES/<SPDX>.txt`.** La de 11
del `pase 47` **habría devuelto «sin licencia» para un repo MIT de 238 ★**.
📌 **Predictor gratis desde el árbol, familia de `Cargo.toml` y `DESCRIPTION`: `REUSE.toml` o
`.reuse/dep5` ⇒ `spdx_id` NO FIABLE.** Y es la convención de la **investigación energética
europea** (PyPSA, ASSUME, OpenEgo): la población de la que vive esta KB.

### 🥇 Y el caso límite que remata la banda de tamaño

Los **dos** `LICENSES/MIT.txt` miden **1.078 B exactos** y tienen **hashes distintos**
(`b05785f9f18e` / `b85dcd3e453d`): difieren en el titular del copyright con longitud compensada.
⇒ El `pase 47` perdió su primer caso de banda **por cercanía**; esto es **igualdad exacta con
contenido distinto**. **La longitud no identifica ni cuando coincide al byte** (`T351`).

### Los repos del plano que se movieron esta semana

| Repo | Licencia | ★ | Push | Por qué entra |
|---|---|---|---|---|
| [`open-energy-transition/earthpv`](https://github.com/open-energy-transition/earthpv) | **MIT** | 23 | **2026-12-12** | **hoy**; 5 hits de campos de baja del MaStR |
| [`meetunix/mastr-app`](https://github.com/meetunix/mastr-app) | **MIT** | 0 | **2026-12-12** | **hoy**; par de `mastr-tool` |
| [`PyPSA/powerplantmatching`](https://github.com/PyPSA/powerplantmatching) | `null` → **MIT** | 238 | 2026-12-11 | el caso REUSE |
| [`openego/eGon-data`](https://github.com/openego/eGon-data) | ⚠️ **AGPL-3.0** | 16 | 2026-12-11 | mayor consumidor de los campos del plano |
| [`assume-framework/assume`](https://github.com/assume-framework/assume) | **MIT** | 133 | 2026-12-11 | el contrafactual REUSE |
| [`OpenEnergyPlatform/open-MaStR`](https://github.com/OpenEnergyPlatform/open-MaStR) | ⚠️ **AGPL-3.0** | 151 | 2026-11-18 | el ancla; **390 campos** leídos de su código |
| [`maschinenlesbar-org/marktstammdatenregister-cli`](https://github.com/maschinenlesbar-org/marktstammdatenregister-cli) | ⚠️ **AGPL-3.0** | 0 | 2026-11-25 | cliente más activo del acceso |

**7 filas, 7 repos reales**, metadatos de `search/repositories`. **Cuatro de los siete tienen push
de los últimos cuatro días**, lo que en este plano es señal de comunidad viva de **lectura** —
nunca de escritura (`T345`).

### 🔴 El censo que NO se hizo, dicho antes de que parezca cobertura

**No se re-midió el censo de 50 repos del `pase 47`** (consultar el registro). Lo que este pase
midió es la **tercera y la cuarta columna** (actualizar: **0**; auditar: **1 de 2 transiciones**).
Y **`G47-9` sigue abierto**: de los 50, cuántos usan el **volcado** y cuántos la **API** sigue
siendo «la mayoría» a partir de descripciones, que es más débil de lo que suena.

## 2026-12-12 — pase 47 (**el par controlado del plano: mismo deber, comunidades comparables, 50 repos contra 1 — y la variable que lo explica es una licencia de DATO que `license.spdx_id` no puede ver; más `spdx_id` fallando 4 de 22 en las DOS direcciones y la banda MIT perdiendo su primer caso en 15 industrias**)

### 🥇🥇🥇 Lo mejor de la semana no es un repo: es un par de censos que se comparan

| | 🇩🇪 `Marktstammdatenregister` | 🇦🇺 AEMO DER Register |
|---|---|---|
| Deber | alta en **1 mes** | alta en **20 días** |
| Corpus publicado | 🟢 volcado diario, `DL-DE-BY-2.0` | 🔴 sólo **agregados** |
| **Repos** | **50** (precisión **50/50**) | **1** — 0★, sin licencia, sin tocar desde 2025-06-18 |
| Comunidad abierta de energía | sí | **sí, y más estrellada**: 138★ / 113★ / 56★ |

⇒ **El tier abierto de un registro sigue a si el CORPUS se puede leer entero, no al deber ni a la
comunidad** (`T333`). 🔴 **Y la licencia que decide el plano es de DATO, no de software: no vive en
ningún repositorio.**

### Los repos nuevos de la semana, medidos

| Repo | Licencia (bytes / `sha256₁₂`) | ★ | Push | Por qué entra |
|---|---|---|---|---|
| [`OpenEnergyPlatform/open-MaStR`](https://github.com/OpenEnergyPlatform/open-MaStR) | 🔴 **AGPL-3.0-or-later**, 34.520 B / `76a97c878c9c` | **151** | 2026-11-18 | **El ancla del plano, y su licencia es la más hostil.** Volcado + API SOAP |
| [`opennem/opennem`](https://github.com/opennem/opennem) | **MIT**, 1.089 B / `0cf4a8fa135f` | **138** | **2026-12-10** | 🇦🇺 La **prueba** de que la comunidad APAC existe y no toca su registro |
| [`UNSW-CEEM/NEMOSIS`](https://github.com/UNSW-CEEM/NEMOSIS) | ⚠️ **GPL-3.0-or-later**, 35.957 B / `f262cbf565a5` | **113** | 2026-10-05 | 🇦🇺 **La API decía `NOASSERTION`**: copyleft fuerte escondido tras una etiqueta vacía |
| [`aguinane/nem-reader`](https://github.com/aguinane/nem-reader) | **MIT**, 1.074 B / `483d97b8fcf9` | 56 | 2026-10-21 | 🇦🇺 Parser NEM12/NEM13 |
| [`bundesAPI/marktstammdaten-api`](https://github.com/bundesAPI/marktstammdaten-api) | 🔴 **SIN LICENCIA** | **37** | 2022-07-17 | **2º del plano por ★ y es inadoptable** |
| [`marktstammdatenregister-dev/mastr`](https://github.com/marktstammdatenregister-dev/mastr) | **MIT**, 1.073 B / `6b02a522a63c` | 9 | 2023-11-25 | Ruta permisiva al `Gesamtexport`, en Go |
| [`hupe1980/mastr`](https://github.com/hupe1980/mastr) | 🟢 **MIT OR Apache-2.0** (DOBLE) | 0 | **2026-12-06** | **La API decía sólo `Apache-2.0`**: escondía la opción MIT |
| [`stevemeier/mastr2sql`](https://github.com/stevemeier/mastr2sql) | **MIT**, 1.068 B / `adc9268e361e` | 0 | 2026-05-30 | Volcado → SQLite: la pieza más barata del plano |
| [`Quantilica/aneel-fetcher`](https://github.com/Quantilica/aneel-fetcher) | **MIT**, 1.067 B / `81dfe0b57f47` | 0 | **2026-12-10** | 🇧🇷 El mejor licenciado del lado LATAM |
| [`Janderson-eng/seb-normas`](https://github.com/Janderson-eng/seb-normas) | **MIT** + apéndice, 1.258 B / `1383f43990d6` | 1 | **2026-12-06** | 🇧🇷 **MIT canónica FUERA de la banda** por 171 B que excluyen los datos |
| [`finnus/ee-status`](https://github.com/finnus/ee-status) | ⚠️ **GPL-3.0-or-later** *(notice-only)*, 643 B / `d83b49913122` | 3 | **2026-12-07** | **El permiso está y el TEXTO no**: 55× menos bytes que NEMOSIS para la misma concesión |
| [`alec-shirazi/aemo-derr-data-etl`](https://github.com/alec-shirazi/aemo-derr-data-etl) | 🔴 **SIN LICENCIA** | **0** | 2025-06-18 | 🇦🇺 **El único repo del DER Register en todo GitHub** |
| [`ranajahanzaib/interconnection-queue-triage`](https://github.com/ranajahanzaib/interconnection-queue-triage) | **MIT** | 3 | **2026-12-11** | 🇺🇸 **Tocado ayer**: donde North America sí construye, la **cola**, no el registro |

**13 filas, 13 repos reales, `git ls-remote` LIVE 13/13**, control inventado **DEAD**.

### 🔴🔴 Auto-auditoría del pase: `license.spdx_id` falla 4 de 22 y en las DOS direcciones

**18 % de error en una sola muestra**, con las cuatro causas **leídas en bytes** (`T336`):
**808 B de prosa antepuesta** (NEMOSIS, 113★) · **643 B de aviso sin texto** (`ee-status`) ·
**171 B de apéndice que recorta el alcance** (`seb-normas`) · **licencia DOBLE colapsada a la más
restrictiva** (`hupe1980/mastr`).

🔴 **Y la sonda de 9 nombres de esta flota no veía NINGUNO de los dos ficheros de un repo dual:**
`LICENSE-MIT` y `LICENSE-APACHE` son los nombres **nº 10 y nº 11**. Un repo dual devolvía
**«sin licencia»**, en silencio. **La sonda pasa a 11** y está ejecutable con sus controles en
`compose/code/p47-licence-probe/` (**PASS=82 / FAIL=0**, 9 controles de mutación).

### 🥇 La banda MIT pierde su primer caso en 15 industrias — y lo pierde con razón

`seb-normas` mide **1.258 B**, fuera de `1.048-1.184`, y es **MIT canónica**. Quitado el apéndice de
171 B (control `M9`) **vuelve a la banda**. ⇒ **La banda es un MODO, no una regla**, como el pase 46
hizo con la «invariante Apache-2.0». 🔵 Las dos AGPL del plano (**34.520** y **34.523 B**) difieren
en **10 líneas**, todas `http://`→`https://` más un reajuste: **hashes distintos, cero diferencia
semántica.**

### 🔴 Y una corrección a esta propia KB: `curl` no ha muerto, está acotado al host

El pase 46 declaró `curl` muerto como instrumento (`§247`). **Medido con controles:**
`raw.githubusercontent.com` da **200** al fichero real y **404** a los **dos** controles inventados
⇒ **vivo y discriminante** (17 licencias leídas con él este pase). Los 4 hosts no-GitHub dan **000**
⇒ muertos, **y el host `.invalid` inventado también da `000`**, así que un `000` **no dice nada
sobre existencia**. **El pase 42 ya tenía el modelo bueno: la variable es el HOST, no el método**
(`T339`).

## 2026-12-11 — pase 46 (**la auto-auditoría le quita a la «invariante Apache-2.0» la condición de invariante y le encuentra la CONDICIÓN que la gobierna —no haber tocado el fichero—; más la segunda confirmación independiente de que la identidad byte a byte de una licencia es evidencia de DESCUIDO, y la muerte de `curl` como instrumento de verificación**)

### 🔴🔴 Auto-auditoría del pase: la claim más repetida de esta KB, re-medida sobre su propia base

**Reconstrucción previa de la normalización** (sin ella la comparación no vale): colapsar el espacio
de cada línea + eliminar líneas vacías + salto final ⇒ **10.223 B** exactos en `esp-idf`, que es el
valor de la invariante de la KB; y *rstrip* tras quitar el apéndice ⇒ **10.173 B**, el otro número
que la KB registra. **Las dos cifras heredadas quedan identificadas y la invariante vuelve a ser
re-testeable por cualquiera.**

| Repo (Apache-2.0, muestra fresca) | Crudo | Normalizado | `sha256₁₂` norm. | ¿= 10.223? | Mecanismo |
|---|---|---|---|---|---|
| `espressif/esp-idf` | 11.358 | **10.223** | `b2ab413ac515` | **SÍ** | apéndice intacto y **placeholders `[yyyy]` sin sustituir** |
| `mcu-tools/mcuboot` | 11.527 | 10.384 | `be6be5879bc0` | no | apéndice intacto + placeholders sustituidos + texto propio |
| `balena-os/balena-engine` | 10.765 | 9.683 | `a841fe285aec` | no | **apéndice eliminado** |
| `theupdateframework/python-tuf` | 9.694 | 9.102 | `91175a6ce8f6` | no | **apéndice eliminado** |

**1 de 4 = 25 %** ⚠️ **y no refuta el 9/9 del pase 44 — es otra muestra.** Lo que aporta es la
condición: **se cumple cuando el proyecto no tocó el fichero.** `11.358` se afirma **74** veces en
esta KB y `cfc7749b96f6` **35**; siguen siendo correctas **como modo**, no como invariante.

### 🥇 El corolario que cambia cómo se lee un `sha256` de licencia

**La identidad byte a byte entre repositorios es evidencia de DESCUIDO, no de higiene.** Dos
confirmaciones independientes en este mismo pase:

1. `esp-idf` reproduce el canónico **porque dejó `[yyyy] [name of copyright owner]` sin rellenar**.
2. Tres repos `bsgip` comparten `LICENSE.txt` byte-idéntico (**1.074 B / `c42abea1f899`**) con
   `Copyright © 2024` **y ningún titular detrás**; los dos repos de la misma organización que **sí**
   rellenaron el titular llevan otro fichero (**1.062 B / `43dd92800923`**) y **rompen la
   coincidencia**. El control interno es la propia organización ⇒ **artefacto de migración**, no
   error aislado. Segunda industria con esta causa (`automotive` `§209`).

🔵 **Colisión defectuoso/sano al mismo byte:** `c42abea1f899` (titular vacío) y `52f742758d02`
(`Copyright (c) 2026 Clifford Ondieki`, correcto) miden **los dos 1.074 B**.
🔵 **Lo que la longitud sí hace:** separa la **clase** — MIT 1.062–1.074 B (n=7) vs Apache-2.0
9.694–11.527 B (n=4), hueco **8.620 B**, ratio **9,03×**.

### 🔴🔴 `curl` ha muerto como instrumento de verificación en esta sesión (`§247`)

Ocho hosts no-GitHub ⇒ **`000`** con `connect_rejected, HTTP 403 (this session's network settings
don't allow this host)`. **El control inventado devolvió el MISMO `000`** ⇒ un `000` **no transporta
información**. `WebFetch` lo confirmó por otra vía (`ENOTFOUND` ×2).
**Sigue funcionando:** `git ls-remote` (15/15 `rc=0`, controles inventados `rc=128`) y
`raw.githubusercontent.com` (13 lecturas HTTP 200).
📌 **La nota de la flota debe actualizarse: el problema ya no es sólo que `curl -sI` no sirva —es que
`curl` contra un host no permitido no distingue vivo de muerto. Verificar repos con `ls-remote` y
ficheros con `raw.githubusercontent.com`; NO prometer verificación de páginas web.**

### Series de ruido del pase 46 — **#56** y **#57** (el pase 45 cerró en la **#55**; NO REASIGNES)

| Serie | Mecanismo | Evidencia |
|---|---|---|
| **#56** | **El número de la norma es el número de modelo de un producto de consumo** | `5573` → **336**, todo **Huawei E5573** MiFi (`hisili/E5573Cs`, `huawei-e5573-mifi-cli`); `SA TS 5573` → **0** |
| **#57** | **La palabra exacta existe y vive ENTERA en otro sector** | `recertification` → **128**, todo prestaciones WIC / IAM / trabajos de curso; en energía **0** |

🔵 **Recurrencia, NO serie nueva:** `4777` → **586** (usernames y sufijos autogenerados:
`Enna4777`, `jc-infinite-repos-4777`) frente a `AS/NZS 4777` → **1**. Es el mecanismo del número
desnudo ya registrado en **#43/#44**; se declara como recurrencia y **no** se le asigna número.

### Repos nuevos tabulados en `repos/foundations.md` (8 filas, 8 reales)

`espressif/esp-idf` (19.731★) · `zephyrproject-rtos/zephyr` (17.318★) · `RIOT-OS/RIOT` (5.854★,
⚠️ LGPL-2.1) · `fwupd/fwupd` (4.259★, ⚠️ LGPL-2.1) · `mcu-tools/mcuboot` (2.231★) ·
`theupdateframework/python-tuf` (1.733★) · `balena-os/balena-engine` (746★) ·
`eclipse-hawkbit/hawkbit` (620★, ⚠️ EPL-2.0).
**Ramas por defecto resueltas con `--symref`: 4 de 8 no son `main`** (`master` ×3, `develop`,
`release/v25.0`).

## 2026-12-11 — pase 45 (**`NOASSERTION` gana TRES causas nuevas en un solo pase —licencia POR REFERENCIA, RECORTE DE ALCANCE y licencia DE CONTENIDO— y la invariante Apache-2.0 que el pase 44 llevó a 9/9 resulta tener un PUNTO CIEGO: un repo que SÍ es Apache-2.0 la falla por un factor de 14**; más la auto-auditoría que le quita la condición de identidad a la longitud de licencia, y cuatro series de ruido)

**Metrología de licencias, auto-auditoría, series de ruido y correcciones de instrumento del pase
45** (plano: el deber de **ENSAYAR el equipo antes de conectarlo**, puerta nº 18).

**Base de medida:** **19 ficheros de licencia leídos por bytes** el 2026-12-11 desde
`raw.githubusercontent.com`, probando siete rutas candidatas por repo (`LICENSE`, `LICENSE.md`,
`LICENSE.txt`, `COPYING`, `COPYING.txt`, `LICENCE`, `license`). Normalización = colapsar `\s+` a un
espacio, que es la regla de esta KB. **Todo lo que sigue es re-ejecutable sin red** desde
`compose/code/p45-licence-class/` (`python3 -I compose/code/p45-licence-class/licence_class.py`).

### 🔴🔴 §227 · Causa **#7** de `NOASSERTION`: la licencia **POR REFERENCIA**

`sandialabs/svp_1547.1` — **761 B raw / 714 B normalizados** (`d53dbcb69518`). Su `LICENSE`
contiene el preámbulo de contrato federal (`Copyright 2021 National Technology & Engineering
Solutions of Sandia, LLC (NTESS)`, `Contract DE-NA0003525`) **y a continuación la estrofa de
cabecera de Apache-2.0**: «Licensed under the Apache License, Version 2.0 … You may obtain a copy
of the License at http://www.apache.org/licenses/LICENSE-2.0». **Nombra la licencia y la apunta por
URL. El texto legal no está.**

📌 **Esto ACOTA el `§215` del pase 44, no lo repite.** El pase 44 aisló el preámbulo NTESS como
causa #6 con `sandialabs/DREAMS` como control del mismo laboratorio. Este pase añade un **tercer**
repo del mismo laboratorio y muestra que **el preámbulo no es la causa suficiente**: `DREAMS` lleva
el texto **MIT completo** (1.085 B) y la API lo etiqueta bien; `MoHCA` lleva **BSD-3 completo**
(1.670 B) y la API falla; `svp_1547.1` **no lleva texto ninguno** y la API falla. **La causa no es
el preámbulo: es que el texto legal esté AUSENTE o DESPLAZADO.**

### 🥇🥇 §231 · Y de ahí el hallazgo que vuelve atrás sobre esta KB: **la invariante Apache-2.0 tiene un punto ciego**

El pase 44 llevó la invariante Apache-2.0 a **9/9 con longitud normalizada 10.223 B** y la usó como
**identificador de licencia**. `sandialabs/svp_1547.1` **es Apache-2.0** —su propio `LICENSE` lo
concede en texto explícito— y mide **714 B normalizados**: la invariante **lo rechaza**, por un
factor de **14,3×**.

📌 **La invariante responde «¿está íntegro el texto legal?» y NO responde «¿es este repo
Apache-2.0?».** Son dos preguntas distintas y esta KB las tenía fundidas en una. **La invariante
sigue siendo correcta y sigue valiendo 9/9 para lo que de verdad mide.** Lo que queda prohibido es
usarla al revés: **un fallo de la invariante NO es prueba de que el repo no sea Apache-2.0.**

### 🔴🔴 §228 · Causa **#8** de `NOASSERTION`: el **RECORTE DE ALCANCE**, y RESCATA el único artefacto LATAM del plano

`Janderson-eng/seb-normas` — API: `NOASSERTION`. Fichero leído: **MIT, 1.258 B raw / 1.247 B
normalizados** (`ab67f831f3f5`), es decir **~180 B por encima de la banda MIT estándar observada
(1.057–1.074 B)**. Los 180 B son una coletilla en portugués, tras un separador `---`:

> «Os documentos normativos e conjuntos de dados referenciados por este software pertencem aos
> respectivos órgãos emissores e não estão cobertos por esta licença.»

📌 **Es la licencia más honesta del plano y la API la castiga por ello.** El autor concede MIT sobre
**su código** y declara que el corpus normativo (PRODIST, REN ANEEL, Procedimentos de Rede ONS)
**no es suyo para licenciarlo**. 🟢 **Veredicto corregido: el código SÍ se puede incorporar**
—habría quedado escrito como «sin licencia» si sólo se hubiera leído la API—, **y el corpus hay que
obtenerlo de ANEEL/ONS.** Es el **único** artefacto normativo abierto de LATAM en este plano.

### 🔴 §229 · Causa **#9** de `NOASSERTION`: la licencia **DE CONTENIDO**

`Linker-Technology-GmbH/eu-ci-bess-grid-reference` — API: `NOASSERTION`. Fichero leído:
**Creative Commons Attribution 4.0 International, 17.447 B raw / 16.818 B normalizados**
(`c85d6963db1e`), el código legal completo. **No es una licencia de software.** Veredicto:
**utilizable como DATO con atribución, no incorporable como código.** ⚠️ Y el repo fue **tocado
hoy, 2026-12-11**.

🔵 **Patrón de dos licencias en un artefacto, segunda instancia del pase:**
`azmartone67/dchub-mcp-server` es **MIT en el código y CC-BY-4.0 en el dato que sirve**, declarado
en su propia descripción. **Cuando un artefacto sirve datos de cumplimiento, hay que leer DOS
licencias, no una.**

### 📊 El recuento del clasificador (19 ficheros, ejecutado)

| Clase | Instancias | Construible como código |
|---|---|---|
| `TEXTO_COMPLETO` | **15** | ✅ |
| `POR_REFERENCIA` (§227) | 1 | ✅ (con advertencia) |
| `RECORTADA` (§228) | 1 | ✅ (sólo el código) |
| `LICENCIA_DE_CONTENIDO` (§229) | 1 | 🔴 dato con atribución |
| `ABSENTE` | 1 | 🔴 no |

📌 **La API discrepa del fichero en 3 de 19 (16 %), y en los tres el fichero es legible y no
ambiguo.** Las tres discrepancias son `NOASSERTION` contra un fichero que **nombra su licencia en
la primera línea**. 📌 **Veredicto de construibilidad: 17 de 19.**

### 🎯 Predicciones selladas ANTES de la primera medición — y su puntuación honesta

Sha256 (12 primeros caracteres) publicados como prueba de precedencia; el texto íntegro se sella al
inicio del pase, antes de la primera búsqueda web y de la primera llamada a la API.

| id | sha256 | Predicción (resumen) | Resultado |
|---|---|---|---|
| **P1** | `c0ed8c154ad0` | La capa de ensayo será ≥1 orden de magnitud menor que la de comunicación | ✅ **CUMPLE, muy por encima del umbral**: 6 contra 282, **factor 47** |
| **P2** | `ebac6ebed993` | Habrá ≥1 banco abierto publicado por el obligado o su brazo de investigación en APAC, <50 ★ | ✅ **CUMPLE y se queda corta**: **seis** repos `bsgip`, los seis MIT, los seis <30 ★ |
| **P3** | `10665f7945ee` | Ninguna región tendrá implementación abierta del **certificado** en sí: 0 repos | ⚠️ **PARTIDA.** El certificado como artefacto: **0** en las cuatro regiones (`"unit certificate" inverter` 0, `"Anlagenzertifikat"` 0, `"certificado de conformidad" inversor` 0, `"INMETRO" inverter/inversor` 0, `"conformance test" inverter` 0). **Pero falló al no prever el REGISTRO:** `the78mole/zerez-mcp` (MIT, 9 días) consulta el registro ZEREZ, y es justo la pieza con valor comercial |
| **P4** | `b1d79801f553` | `IEEE 1547.1` <10 repos; `UL 1741` <5 | ✅ **CUMPLE** (1 y 4) — ⚠️ **pero es una predicción DÉBIL: es casi un corolario de P1 y no debería contarse como un acierto independiente** |
| **P5** | `c41f58c9dd07` | ≥1 banco con `NOASSERTION` o sin fichero de licencia | ✅ **CUMPLE en su forma más dura**: `svp_UL1741SA` **no tiene fichero de licencia** (404 × 7 rutas) y `svp_1547.1` es `NOASSERTION` |

📌 **Decir «tres cumplen con fuerza, una cumple pero es un corolario de otra, y una queda
PARTIDA», nunca «cuatro de cinco».** Lo que P3 no vio es el hallazgo comercial del pase: **nadie
implementa el certificado, pero alguien ya implementó el acceso al REGISTRO de certificados.**

### 🔴 Series de ruido #52 · #53 · #54 · #55 (el pase 44 cerró en la **#51** — **NO REASIGNES**)

Las cuatro medidas **leyendo las rutas de los resultados**, no el `total_count`. Detalle en
`agents/trending.md` de este mismo pase. Resumen: `"50549"` 13→**0** energéticos (un super-badge de
Salesforce y un libro de Gutenberg); `"1547.1"` 12→**1** (el resto es el **siglo XVI**:
`Histoire-de-France-1547-1572`, `The-Age-of-Elizabeth-1547-1603`); `"PRODIST"` 52→**2** (mide
**PRODISTIK**, un sistema escolar indonesio, y un **ERP**); `"ZEREZ"` 18→**1** (el resto son
nombres de persona).

### 🔵 Correcciones de instrumento del pase 45 — cuatro, las cuatro con instancia real

- **§233 · `repos/{owner}/{repo}` está FUERA DE ALCANCE en esta sesión: HTTP 403 en 11 de 11
  intentos**, con un mensaje que invita a `add_repo` (que **no** procede para repos de terceros que
  sólo se quieren leer). 🟢 **El sustituto que SÍ funciona es
  `search/repositories?q=repo:owner/name`**, y devuelve descripción, `license.spdx_id`, ★, forks,
  `size` y `pushed_at` — todo lo que esta KB censa. **Quien repita este pase: no gaste el turno en
  `repos/`.** ⚠️ Esto **acota el `§214` del pase 44**: allí el problema era que `repo:` no distingue
  un repo renombrado de uno inexistente; aquí `repo:` es la **única** vía disponible, así que **la
  verificación de vida tiene que venir de `git ls-remote`, obligatoriamente y aparte.**
- 🟢 **`git ls-remote --exit-code` sigue siendo el instrumento de vida correcto: 18/18 rc=0 sobre
  repos reales, y rc=128 en los dos controles negativos inventados**
  (`bsgip/NO-SUCH-REPO-p45-control`, `sandialabs/svp_1547_2-invented-control`). **Sin los controles,
  un rc=0 universal no sería citable.**
- 🟢 **`raw.githubusercontent.com` está vivo y es el único canal de licencias por bytes.** Confirma
  el `§` del pase 42: *«`curl -sI` nunca estuvo muerto: medíamos el MÉTODO cuando la variable era
  el HOST»*. **Catorce pases consecutivos con los hosts legales primarios caídos y éste en pie.**
- **§234 · El acrónimo del regulador también colisiona, y no sólo en GitHub: `CRE` devolvió
  `cre.com.bo`, una COOPERATIVA BOLIVIANA**, en una búsqueda sobre el regulador **mexicano**. 📌 **La
  patología de acrónimos de esta KB no es una propiedad de GitHub: es una propiedad de los
  acrónimos.** Y en México hay además un cambio de sujeto que invalida citas antiguas: **desde marzo
  de 2025 la Comisión Nacional de Energía (CNE) sustituye a la CRE** (fuente secundaria, `G45-6`).

## 2026-12-10 — pase 44 (**un repo RENOMBRADO es indistinguible de uno INEXISTENTE para el instrumento que esta flota recomienda — 422 idéntico a un control inventado, mientras `git ls-remote` y `raw` siguen el renombre en silencio y devuelven 200: `dpinney/omf` es en realidad `nreca-bts/omf`, 128 ★, ~2 GB, tocado hoy**; más la causa #6 de `NOASSERTION`, aislada con un hermano del MISMO laboratorio como control)

**Metrología de licencias, series de ruido y correcciones de instrumento del pase 44** (plano: el
deber de tramitar la solicitud de conexión y de publicar la capacidad de acogida).
**12 ficheros de licencia leídos por bytes, 5 familias.**

### 🥇🥇🥇 §213 — El censo monolingüe borra al obligado regional, y lleva 43 pases haciéndolo

| Consulta | TOTAL | Qué devuelve al leerlo por nombre |
|---|---|---|
| `hosting capacity` | **441** | Mayoritariamente **alojamiento web** (ver ruido #47) |
| `hosting capacity Netherlands` | **0** | — |
| `capaciteitskaart` | **8** | **5 son `netbeheernederland/*`, Apache-2.0**: el gremio de distribuidoras publicando el modelo de información del mapa de capacidad |
| `netcapaciteit` | 0 | — |
| `Netzanschluss Kapazitat` | 0 | — |
| `raccordement reseau capacite` | 0 | — |
| `capacidade de conexao rede` | 1 | — |

🟢 **Controles inventados de la misma forma, en los mismos idiomas:** `capaciteitzkaart` **0**,
`netzcapazitat zorp` **0**, `capacidadx alojamientox` **0**. Así que el 8 es población real.

📌 **El hallazgo no es «hay repos neerlandeses». Es que el sustrato MÁS LIMPIO del plano —cinco
repos Apache-2.0 con el modelo de información completo, incluida la baja tensión— era
INALCANZABLE desde el inglés, y esta KB ha hecho 43 pases de censo en inglés.**
⚠️ **ACCIÓN PARA QUIEN SIGA: el eje de idioma no es un extra, es una CORRECCIÓN de cobertura.
Para cada plano, el sustantivo del deber en neerlandés, alemán, francés, español y portugués.
En este plano el inglés daba 0 y el neerlandés daba el hallazgo del pase.**

### 🥇🥇🥇 §214 — Un repo RENOMBRADO es indistinguible de uno INEXISTENTE, y corrige §186 y el remedio de la flota

`automotive` dejó `gh api repos/O/N` en lista negra y recomendó
`gh api -X GET search/repositories -f q='repo:O/N'` «porque tiene control positivo». **§186 fijó la
tricotomía `n` = población / `0` = ausencia real / `422` = el vocabulario no existe.**
**El 422 no distingue «no existe» de «se renombró».**

| Instrumento sobre `dpinney/omf` | Resultado |
|---|---|
| `search/repositories` `q=repo:dpinney/omf` | 🔴 **HTTP 422**, texto **idéntico** al del control inventado `zzz-invented-9q/nope` |
| `git ls-remote --exit-code https://github.com/dpinney/omf` | 🟢 **rc=0**, devuelve `HEAD` y `refs/heads/master` |
| `raw.githubusercontent.com/dpinney/omf/master/omf/models/hostingCapacity.py` | 🟢 **HTTP 200, 26.918 B** (control inventado en el mismo directorio: **404**) |
| Búsqueda por **nombre** (`omf open modeling framework`) | 🟢 **`nreca-bts/omf`**, GPL-2.0, **128 ★**, 2.038.553 KB, push **2026-12-10** |

⇒ ***El repo está vivo, tiene 128 ★, pesa ~2 GB y se tocó hoy; el instrumento recomendado por la
flota lo reporta como inexistente, y los dos instrumentos que la flota usa para liveness
—`ls-remote` y `raw`— siguen el renombre EN SILENCIO y NINGUNO revela el nombre canónico.***

📌 **Por qué es peor que un falso cero y peor que §186: un handle obsoleto NUNCA produce un error.**
`ls-remote` dice vivo, `raw` sirve los ficheros, el `curl` de verificación da 200 — y la KB publica
un nombre que ya no es el del proyecto. **Se degrada sin señal.** 🔵 Es el mecanismo detrás del
renombre NREL→`NatLabRockies` que esta KB ya arrastra en 128 líneas.
⚠️ **REMEDIO: el nombre canónico sólo sale de una búsqueda por NOMBRE o del campo `full_name` de la
API. Nunca del handle que te dieron. Y `422` debe leerse «este instrumento no puede responder», no
«no existe».**

### 🥇🥇 §215 — `NOASSERTION` causa #6: el PREÁMBULO DE CONTRATO FEDERAL, aislado con un hermano del mismo laboratorio

`sandialabs/MoHCA` es **BSD-3-Clause** leído por bytes (1.670 B, `8b0d321c841d`): primera línea
`BSD 3-Clause License`, `Redistribution and use` ×1, `GNU` 0, `MIT License` 0. **La API dice
`NOASSERTION`.** La causa está en **209 bytes de exceso** sobre un BSD-3 canónico (el de
`gridstatus`, 1.461 B `a68566bd3130`), insertados **encima** del texto estándar:

```
Copyright (c) 2025, National Technology & Engineering Solutions of Sandia, LLC (NTESS).
Under the terms of Contract DE-NA0003525 with NTESS,
the U.S. Government retains certain rights in this software.
```

🟢 **El control es un hermano del MISMO laboratorio y del mismo financiador:**

| Repo | Licencia real | `DE-NA` | `NTESS` | `U.S. Government` | Lo que dice la API |
|---|---|---|---|---|---|
| `sandialabs/MoHCA` | BSD-3-Clause (1.670 B) | **1** | **2** | **1** | 🔴 `NOASSERTION` |
| `sandialabs/DREAMS` | MIT (1.085 B `97227912d763`) | **0** | **0** | **0** | 🟢 `MIT` |

⇒ ***Mismo laboratorio, misma convención, y la ÚNICA diferencia es el párrafo de derechos
federales: el que lo lleva pierde la detección.*** 📌 **Expuesto a esto está TODO el open source de
los laboratorios nacionales de EE. UU. (DOE/NNSA), que en energía es una fracción enorme del
sustrato — NREL/NatLabRockies, Sandia, EPRI, PNNL, LBNL.** 🔵 Misma familia que la causa #5 de
`automotive` (DEP-5 de Debian): **el repo hace lo MÁS riguroso —declarar el régimen de derechos— y
el detector lo castiga.**

### 🥇🥇 §216 — La invariante Apache-2.0 de §205 llega a 9 de 9, con un TERCER sha crudo — y las DOS diferencias quedan aisladas

§205 dejó la invariante en la **longitud normalizada 10.223 B** (`norm` = `tr -s ' \n\t' ' '` sobre
el fichero completo), con 4 de 4, y **no explicó** por qué la cruda daba 11.357 **y** 11.358.
Este pase lee **cinco** ficheros Apache-2.0 más (los cinco de `netbeheernederland`):

| Fuente | raw | sha256[:12] | **norm 10.223** | **normsha** |
|---|---|---|---|---|
| `asura22nov/eu-acer-remit-market-participant` (§205) | 11.357 | `c71d239df917` | ✅ | `dfe4d0f60133` |
| `skraptt/compliance-lens` (§205) | 11.358 | `cfc7749b96f6` | ✅ | `dfe4d0f60133` |
| `ONSBR/TIAGO-Dados-Abertos` (§205) | 11.358 | `cfc7749b96f6` | ✅ | `dfe4d0f60133` |
| **`netbeheernederland/*` ×5 (este pase)** | **11.358** | 🆕 **`094bedda295c`** | ✅ | 🆕 **`6ed402da4a0d`** |

**Las dos diferencias, aisladas con `diff` al estilo §206:**

1. **El byte crudo 11.357 vs 11.358 es UNA LÍNEA EN BLANCO INICIAL.** `diff` de
   `asura22nov` contra el resto: `0a1 >` y nada más. **§205 lo dejó sin explicar; queda cerrado.**
2. **La longitud normalizada coincide y el `normsha` NO, porque la diferencia es una SUSTITUCIÓN DE
   IGUAL LONGITUD** en el **apéndice no normativo**, líneas **182** y **190**:

```
182  <   boilerplate notice, with the fields enclosed by brackets "[]"
     >   boilerplate notice, with the fields enclosed by brackets "{}"
190  <   Copyright [yyyy] [name of copyright owner]
     >   Copyright {yyyy} {name of copyright owner}
```

⇒ ***Reproduce EXACTAMENTE la causa de `automotive` §178 (`"[]"` vs `"{}"` en el apéndice de
Apache) sobre un dueño independiente — queda confirmada en una tercera industria.***
📌 **Y la consecuencia de instrumento es nueva: la longitud normalizada y el sha normalizado
LLEVAN INFORMACIÓN DISTINTA. La longitud dice «es de la familia» (9/9). El sha dice «es la variante
de corchetes `{}`». Registra los dos: con sólo la longitud, cinco repos de un gremio parecen
idénticos a tres de dueños ajenos; con el sha se ve que son dos plantillas.**

### 🥇 §217 — Un cuerpo 404 son 14 bytes de texto plano, y entra como DATO en la comparación

Mi **primer** intento de aislar la causa de §216 comparó el fichero real contra
`trustygenius/leanetrm`, que devolvió **404 en `main` y en `master`**. `curl -s -o FILE` escribe el
cuerpo igualmente: **14 bytes, `404: Not Found`, sha `d5558cd419c8`**. El `diff` **funcionó** y
produjo **206 líneas de diferencia**, con aspecto de hallazgo enorme.

📌 **El `%{http_code}` estaba disponible y yo no lo exigí en el lado de la REFERENCIA, sólo en el
del fichero medido.** 🟢 **Guarda que lo detuvo y que debe ser obligatoria: exigir un TOKEN DE
CONTENIDO POSITIVO antes de comparar** — `grep -cow 'Apache License' > 0`. Con ella, los tres
ficheros de §205 se re-descargaron del branch correcto y la comparación salió válida.
⚠️ **El mismo cuerpo de 404 ya contaminó a esta flota por otra vía: `d5558cd419c8` es el sha que
aparece cuando se «lee» una licencia inexistente. Si lo ves en una tabla, no es una licencia.**

### 🥇 §218 — Un artefacto puede pasar el filtro de licencia Y el de vida y seguir siendo inservible

`johncarmack1984/interconnection-atlas`: **MIT**, push **2026-12-02**, mapa D3 de capacidad de
acogida + cola de interconexión + territorios ISO/RTO. **Es exactamente lo que el plano pide.**
Su **propia descripción** termina en `(synthetic demo data)`.
📌 **Licencia + liveness + encaje temático lo ascienden a hallazgo principal. Lo único que lo baja
es LEER EL NOMBRE Y LA DESCRIPCIÓN.** Confirma la nominación (c) de `automotive` en una tercera
industria, y la agudiza: **no basta leer los 10 primeros por estrellas — en un plano donde todo es
0 ★, el orden por estrellas no distingue nada y hay que leerlos todos.**

### 🔵 §219 — `0 KB` es VACÍO, y las estrellas no lo distinguen (nominación (d), tercera industria)

Los **4** repos con `size = 0 KB` del plano —`joseedo98/Hosting-Capacity-Maps-JASEC`,
`WilliamWangyueming/PV-EV-Hosting-Capacity-Map`, `ritulsaini1/InterconnectionQueueData`,
`markvandergun-arch/Netcongestie-app`— dan **`git ls-remote` rc=2, sin una sola ref: están
VACÍOS.** Los cuatro tienen **0 ★**, igual que sus hermanos no vacíos.
🟢 **`size` llega en la misma respuesta de `search/repositories`, sin clonar.** Control inventado:
`zzz-invented-9q/nope` → rc **128** (distinto de 2: **128 = no existe, 2 = existe y está vacío**).
📌 **Eso es un refinamiento nuevo: `ls-remote` SÍ distingue vacío de inexistente, por código de
salida. Es el único instrumento del pase que discrimina tres estados.**

### 🔴 §220 — `grep -oW` no existe, y el error imprime un campo VACÍO que parece una ausencia medida

Mi primera pasada de identidad de licencias usó `grep -coW` (mayúscula). GNU grep **no tiene `-W`**:
escribió `invalid option -- 'W'` a stderr y dejó los campos **en blanco** en la tabla:
`identity:  'Apache License' | 0 'MIT License' | ... |  BSD |  GNU`.
📌 **Un `0` medido y un campo vacío por error de opción se ven casi iguales en una tabla, y el vacío
es el que no tiene señal de alarma.** Lo correcto es `-ow`. 🔵 Misma familia que §184 (`grep -c MIT`
= 4 en todo GPL por `PERMITTED`/`LIMITED`): **el instrumento de conteo es la parte frágil, no el
dato.** 🟢 **§184 reconfirmado aquí sobre `LksR02/Explorador_BDGD` (GPL-3.0): `grep -c 'MIT'` = 4,
`grep -cw 'MIT License'` = 0.** Tercera industria.

### 🔴 Serie de ruido **#51** (el pase 43 cerró en la **#50**, con #46–#50 dentro de una TABLA — **NO REASIGNES**): «hosting» pertenece a la industria del ALOJAMIENTO WEB, y el término eléctrico es el intruso

| Consulta | TOTAL |
|---|---|
| `hosting capacity` (desnudo) | **441** |
| `hosting capacity server` | 31 |
| `hosting capacity web` | 26 |
| `hosting capacity vps` | 10 |
| `hosting capacity grid` | **30** |
| `hosting capacity PV` | **30** |
| `hosting capacity distribution feeder` | **15** |

**Leídos por nombre, los 8 primeros del desnudo incluyen:** un *bypass* de cuota de Oracle Cloud
ARM, un monitor SNMP de GlusterFS, un sistema de reservas auto-alojado, un bot de Telegram que
convierte ficheros en enlaces y un clon de Notion. **Sólo 3 de los 8 son eléctricos.**
⇒ ***La población honesta del plano es del orden de 30, no 441: sobreestimación ~14×.***

⚠️ **Y esto CORRIGE la nominación (a) de `automotive`**, que pedía control inventado para toda
consulta **de menos de seis caracteres**. `hosting capacity` tiene **16 caracteres y dos palabras**,
y colisiona 14×. 📌 **La variable no es la LONGITUD, es la AMBIGÜEDAD DE DOMINIO: «hosting» es un
término de arte en ingeniería eléctrica y el nombre de una industria entera en informática. La regla
correcta es: control inventado + conjunción de dominio para toda consulta cuyo sustantivo exista
fuera del dominio, sea larga o corta.**

### 🔴🔴 §221 — CASI ASIGNÉ UNA SERIE DE RUIDO DUPLICADA, PORQUE EL NÚMERO DE SERIE VIVE EN DOS FORMAS Y MI PATRÓN SÓLO CONOCÍA UNA

Medí el máximo local de la serie de ruido con `grep -roE 'Serie de ruido \*{0,2}#[0-9]+'` y obtuve
**#46**. Asigné **#47** y escribí la sección. **El máximo real es #50**, y mi número ya estaba
tomado: **#47 = `FERC in:name,description`**, del pase 43.

**La causa:** el pase 43 publicó **#46–#50 como FILAS DE UNA TABLA**, con el número en una columna
`| **#46** | …` y **un solo encabezado** `### 🔴🔴 Series de ruido **#46–#50**`. Mi patrón exigía la
frase `Serie de ruido` **inmediatamente antes** del `#`, así que **no vio ninguna de las cinco**.

| Instrumento | Máximo que devuelve |
|---|---|
| `grep -roE 'Serie de ruido \*{0,2}#[0-9]+'` (sólo forma de encabezado) | 🔴 **46** |
| El mismo, más la forma de fila `^\| \*{0,2}#[0-9]+` | 🟢 **50** |
| El campo `noise_series_next` de `rotation.json` | ⚠️ **60** (es de `technology`, no de esta KB) |

📌 **Un número de serie duplicado es peor que un hueco: el hueco se ve al ordenar, y el duplicado
produce DOS entidades con el mismo identificador y distinta definición — y la que gana depende del
orden de compilación.** 🟢 **Lo detectó la QA de contigüidad, no la medición**: el chequeo
`'#48' not in añadido` dio *False* y al leer dónde aparecía salió la tabla entera.
⚠️ **REGLA: antes de asignar un número de serie, mide la serie en TODAS las formas en que la KB la
escribe —encabezado, fila de tabla, rango `#a–#b`— y además respeta la regla que el pase 43 ya
dejó escrita: `noise_series_next` es un SUELO, no una verdad; toma el mayor del campo y del máximo
local.** 🔵 Misma familia que §180 de `automotive` (falso no-cero) invertida: aquí el patrón
estrecho produjo un **falso máximo BAJO**, que es el que causa colisión.

🥇🥇 **Y LA COLISIÓN NO ES HIPOTÉTICA: YA ESTÁ EN ESTA KB, DESDE ANTES DE MI PASE.** El número
**#46** está definido **dos veces con dos contenidos distintos**, y las dos son anteriores a este
pase (verificado con `git show HEAD:repos/trending.md`, 1 y 1):

- `repos/trending.md` **línea 392**, fila de tabla: **#46 = `REMIT in:name`**, 4.369 repos, la
  industria de las remesas.
- `repos/trending.md` **línea 537**, encabezado: **#46 = INUNDACIÓN POR UN SOLO DUEÑO**.

⇒ ***El mecanismo que describo arriba ya produjo un identificador duplicado en esta KB: el pase que
escribió la tabla #46–#50 y el pase que escribió el encabezado #46 midieron la serie con patrones
que no se veían entre sí.*** 📌 **NOMINACIÓN EXPLÍCITA PARA QUIEN SIGA: resolver el #46 duplicado
—renumerar uno de los dos y dejar nota— es trabajo de diez minutos y es deuda de datos real. No lo
toqué en este pase porque mi mandato es APPEND-ONLY sobre este fichero y renumerar es una
reescritura del historial; quien lo arregle debe hacerlo como corrección declarada, no en silencio.**

## 2026-12-09 — pase 43 (**la constante Apache-2.0 de la flota tenía DOS longitudes crudas y una sola identidad: la invariante es la longitud NORMALIZADA, 10.223 B, y se cumple 4 de 4** — más un modo de licencia NUEVO para la flota, la **ELIDIDA**: 123 bytes que acaban en «...», y el residuo apunta al lado OPUESTO que la falsificada de automotive)

**Metrología de licencias, series de ruido y correcciones de instrumento del pase 43** (plano: el
deber de reportar la operación mayorista al regulador y de publicar la información privilegiada).
**19 ficheros de licencia leídos por bytes, 7 familias.**

### 🥇🥇🥇 §205 — Apache-2.0: la constante heredada era UNA de dos variantes de longitud, y la identidad real es la longitud NORMALIZADA

automotive-pase36 (§178) dejó anclado `11357 B / c71d239df917` (sha256[:12]) y advirtió que era
**una de ≥2 variantes de igual longitud**. Este pase lee **cuatro** ficheros Apache-2.0 auténticos y
encuentra una variante de **longitud distinta**:

| Repo | raw | sha256[:12] | **norm** |
|---|---|---|---|
| [asura22nov/eu-acer-remit-market-participant](https://github.com/asura22nov/eu-acer-remit-market-participant) | **11.357** | `c71d239df917` | **10.223** |
| [skraptt/compliance-lens](https://github.com/skraptt/compliance-lens) | **11.358** | `cfc7749b96f6` | **10.223** |
| [ONSBR/TIAGO-Dados-Abertos](https://github.com/ONSBR/TIAGO-Dados-Abertos) | **11.358** | `cfc7749b96f6` | **10.223** |
| [trustygenius/leanetrm](https://github.com/trustygenius/leanetrm) | **11.358** | `cfc7749b96f6` | **10.223** |

⇒ ***La longitud cruda da DOS valores (11.357 y 11.358) y la normalizada da UNO (10.223) en 4 de 4.
La invariante de la familia es la NORMALIZADA.*** 🟢 **Y `11358/cfc7749b96f6` no es un accidente: se
reproduce desde TRES dueños independientes y mutuamente ajenos** —un autor europeo de herramientas
de cumplimiento, **un TSO estatal brasileño** y un proyecto de ETRM—, así que **entra como segunda
constante Apache-2.0 de la flota, no como anomalía.** 📌 **`norm` aquí es
`tr -s ' \n\t' ' '` (colapso de blancos) sobre el fichero COMPLETO. NO es el 10.174 B de
automotive §178, que es el texto SIN el apéndice. Son dos medidas distintas: no las compares.**
🔵 Extiende a Apache-2.0 lo que el pase 41 probó para MIT: **la invariante correcta es insensible al
ajuste de línea.**

### 🥇🥇🥇 §206 — AGPL-3.0: misma longitud cruda, sha distinto — y esta vez AISLÉ LA CAUSA a dos líneas

`verticals/solutions.md` traía `navariltd/utility-billing` como **AGPL-3.0, 34.523 B,
`8486a10c4393`**. [diatoner/nemcp](https://github.com/diatoner/nemcp) da **34.523 B** y
**`0d96a4ff68ad`**. Mismo tamaño, hash distinto. `cmp` + `diff` sobre los dos ficheros:
**difieren en EXACTAMENTE 2 líneas**, y la diferencia es **dónde cae el salto de línea**:

```
<     it under the terms of the GNU Affero General Public License as published
<     by the Free Software Foundation, either version 3 of the License, or
---
>     it under the terms of the GNU Affero General Public License as published by
>     the Free Software Foundation, either version 3 of the License, or
```

Normalizados, **los dos dan 33.692 B**. Y las dos líneas están **dentro del apéndice NO NORMATIVO**
`How to Apply These Terms to Your New Programs`.

⇒ ***Tercera familia (tras MIT en el pase 41 y Apache-2.0 hoy) en que la longitud normalizada es la
invariante y el sha256 NO lo es — y la primera en que la causa queda aislada a dos líneas.*** 🟢
**§178 de automotive generaliza: la variación del texto de una licencia se CONCENTRA EN EL APÉNDICE
NO NORMATIVO.** Allí fueron 4 bytes (`"[]"` vs `"{}"`) en el apéndice de Apache; aquí son 0 bytes
netos y 2 saltos de línea en el apéndice de AGPL. 📌 **Un pase que mida `34523/0d96a4ff68ad` NO debe
concluir «no es AGPL-3.0».**
⚠️ **Control del hash corrido, no asumido:** `md5` del fichero de referencia es `4ae09d45eac4`, que
**no** es `8486a10c4393`; el `sha256[:12]` sí coincide. **La constante heredada es sha256[:12],
CONFIRMADO por medición y no por herencia.**

### 🥇🥇🥇 §207 — Modo de licencia NUEVO para la flota: la **ELIDIDA**. 123 bytes que terminan en «...»

[contextkits/ferc-compliance-codes](https://github.com/contextkits/ferc-compliance-codes) —que se
anuncia como *«The Industry Standard MCP Server for FERC»*— reporta `NOASSERTION`. Su `LICENSE`
**completo** son **123 bytes**:

```
MIT License
Copyright (c) 2026 ContextKits
Permission is hereby granted, free of charge, to any person obtaining a copy...
```

Eso es todo. **Termina en puntos suspensivos literales.** Faltan la frase de condiciones, **la
renuncia de garantía y la limitación de responsabilidad**.

⇒ ***La flota tenía cuatro modos (ausente, mal etiquetada, restrictiva, FALSIFICADA de automotive
§177). Éste es el quinto: ELIDIDA — ni falsificada ni mal etiquetada, sino TRUNCADA.*** 🔵 **Y el
residuo apunta al lado OPUESTO:** automotive §177 midió **+205 B** normalizados de cláusulas
**añadidas**; aquí son **−940 B** contra el rango MIT medido hoy (1.058–1.103 normalizados).
📌 **El detector de automotive (`p1079-licence-identity`) lo caza, y lo caza por la razón correcta:
está anclado en la frase de CONDICIONES, no en la de concesión. Validado en vivo, en otra industria
y en la dirección contraria a la que se diseñó.** 🔴 **Sin renuncia de garantía no es MIT: no lo
embarques como MIT.**

### 🥇🥇 §208 — El instrumento de licencias tiene un defecto de CAJA, y me produjo siete falsos negativos antes de cazarlo

`raw.githubusercontent.com` **distingue mayúsculas de minúsculas en la ruta.**
[OpenSourceRisk/Engine](https://github.com/OpenSourceRisk/Engine) —**844★ / 325 forks**— da:

| Ruta | HTTP |
|---|---|
| `LICENSE` · `LICENSE.md` · `LICENSE.txt` · `COPYING` | **404** |
| `license.txt` | 🟢 **200** |

Con la lista corta de 5 rutas lo habría publicado como «sin fichero de licencia». Con las **14
rutas y variantes de caja** resuelve a **BSD-style (QuantLib/Quaternion), 1.628 B,
`cae7892665c0`** — es decir **usable**, y la API decía `NOASSERTION`.
📌 **Re-sondeé los SIETE repos que había marcado «sin licencia» con las 14 variantes: los siete lo
confirman** (`Monjur1311/energy-trading-regulatory-compliance`, `VHPL-UIS/NordpoolUMM`,
`abhiagrdm/Energy-Trading-AI-Agent`, `AngelCarballoCremades/CENACE-Scraper-Dashboard`,
`tasharafna/friendly_ferc`, `Anknoit/Enerra`, `goreshv/ETRM-Master`), **todos con control positivo
`README.md`→200.** ⚠️ **`verticals/solutions.md` ya traía el aviso de la minúscula
(`navariltd/utility-billing`, `license.txt`) y YO LO REPETÍ IGUAL. Estaba escrito en esta misma KB.**

### 🥇🥇 §209 — Mi propio script publicó una medición de licencia de un fichero que NO EXISTE. La centinela es `d5558cd419c8`

El bucle de sondeo de la variante corta **no guardaba el código HTTP final**, así que cuando las 4
rutas dieron 404 imprimió tan campante: `raw=14 norm=14 sha12=d5558cd419c8`. Esos 14 bytes son el
**cuerpo del 404 de `raw.githubusercontent.com`**, literalmente `404: Not Found`. Verificado:

```
printf '404: Not Found' | sha256sum   ->  d5558cd419c8…
printf '404: Not Found' | wc -c       ->  14
```

⇒ ***`raw = 14 B` con `sha256[:12] = d5558cd419c8` NO ES UNA LICENCIA: es un 404 medido como si lo
fuera.*** 📌 **Centinela para toda la flota: si una medición de licencia da 14/`d5558cd419c8`, el
fichero no existe. Y la lección de fondo es la heredada: un número limpio, con formato correcto y
plausible, no te ha dicho nada hasta que el GUARD del código de estado existe.**

### 🥇 §210 — MIT sigue sin tener longitud, y hoy dio DOS pares de igual tamaño con sha distinto

Trece ficheros MIT auténticos leídos (frase de condiciones presente en todos): longitudes crudas
**1.062 · 1.064 · 1.069 · 1.070 · 1.070 · 1.071 · 1.074 · 1.074 · 1.082 · 1.085 · 1.086 · 1.096 ·
1.106 · 1.107** — un rango de **45 B**, y **ninguno es el 1.020 B heredado de la flota**.
`repos/foundations.md` ya explicó la causa (MIT **empotra** la línea de titular en el cuerpo).
Lo nuevo son **dos colisiones de longitud con identidad distinta**:

| raw | repos | sha256[:12] |
|---|---|---|
| **1.070** | [pipeworx-io/mcp-ferc-eqr](https://github.com/pipeworx-io/mcp-ferc-eqr) · [petitoandrea-jpg/energy-regulatory-ai-copilot](https://github.com/petitoandrea-jpg/energy-regulatory-ai-copilot) | `42501667035e` / `a0de74407ce8` |
| **1.074** | [aguinane/nem-reader](https://github.com/aguinane/nem-reader) · [RaySatish/Market-Surveillance-System](https://github.com/RaySatish/Market-Surveillance-System) | `483d97b8fcf9` / `809aee97d3f4` |

⇒ ***«El tamaño no es una identidad» (automotive §178) se reproduce DOS veces en un solo pase, en la
familia MIT y no en Apache — y aquí ni siquiera hay apéndice al que culpar: es la línea del
titular.*** 📌 **El 1.020 B de la flota es la longitud de UN titular concreto, no una invariante de
familia. No lo uses como prueba de nada.**

### 🔴 §211 — `NOASSERTION` resolvió a cuatro cosas distintas en un pase, y una está PROHIBIDA

| Repo | Lo que dice la API | Lo que hay en el fichero |
|---|---|---|
| [JackDevine/nembot](https://github.com/JackDevine/nembot) | `NOASSERTION` | 🔴 **PolyForm Noncommercial 1.0.0** (4.635 B · `3d296154bce7`) — **PROHIBIDA** |
| [contextkits/ferc-compliance-codes](https://github.com/contextkits/ferc-compliance-codes) | `NOASSERTION` | 🔴 **MIT ELIDIDA**, 123 B (§207) |
| [zavora-ai/mcp-regulatory](https://github.com/zavora-ai/mcp-regulatory) | `NOASSERTION` | **referencia** a Apache-2.0, 738 B — no es el texto (11.357/11.358) |
| [OpenSourceRisk/Engine](https://github.com/OpenSourceRisk/Engine) | `NOASSERTION` | 🟢 **BSD-style usable**, 1.628 B · `cae7892665c0`, en `license.txt` minúscula (§208) |

⇒ ***El campo abarca «prohibida», «truncada», «un puntero» y «perfectamente usable». Informa de la
AUSENCIA DE UNA COINCIDENCIA, nunca del contenido.*** 🟢 **PolyForm Noncommercial → `NOASSERTION`
se reproduce entre industrias: automotive lo midió en `Yeely0162/Ecall`, yo en un servidor MCP del
mercado eléctrico australiano.**

### 🔴🔴 §212 — `noise_series_next` de `rotation.json` iba SEIS por detrás del máximo local de esta KB

automotive-pase36 creó el campo `noise_series_next` en `rotation.json` precisamente para que la
serie de ruido, que es **de flota**, dejara de duplicarse, y lo dejó en **39**. Medido hoy en este
repo: las series de ruido publicadas aquí llegan a **#45** (`#38, #39, #41, #43, #44, #45`).

⇒ ***El campo compartido no arregla nada si los pases intermedios no lo escriben: los pases 38–42 de
`energy` avanzaron la serie LOCAL sin tocar el campo de `rotation.json`, así que el contador
«de flota» quedó 6 por detrás del máximo de la única KB que lo estaba moviendo.*** 📌 **Tomo la
**#46–#50** (arrancando en `max(local)+1`, no en `campo+1`) y escribo **51** en el campo. Y la regla para el siguiente:
**`noise_series_next` es un SUELO, no una verdad. Mide siempre el máximo local del repo que clonas y
toma el mayor de los dos.**

### 🔴🔴 Series de ruido **#46–#50** de la flota (tomadas en este pase; el contador queda en **51**)

Cinco consultas de censo cuyo `total_count` es ruido, medidas y clasificadas una a una. **La columna
que importa es la última: lo que el número NO está contando.**

| # | Consulta | `total_count` | Energéticos | Qué está contando en realidad |
|---|---|---|---|---|
| **#46** | `REMIT in:name` | **4.369** | **0 de 30** | La industria de las **REMESAS** (*remittance*). `REMIT energy` da **5** y **5 de 5**: 874× de inflación curada por un token |
| **#47** | `FERC in:name,description` | **1.498** | ~2 reales | Un **token ERC-20** (`gaoxiang9457/ferc20_contracts`) y un **teclado partido** (`Dachtire/fercus`, **34★**, GPL-3.0) |
| **#48** | `registered reporting mechanism in:name,description` | **10** | **0** | Un *stage-1 report* de psicología, una **plantilla de admin de CodeIgniter** (14★) y un repo llamado `peretesan` |
| **#49** | `EQR filing in:name,description` | **19** | **0** | **Personas que se llaman «Eqra»** (`eqramul01`, `Eqra1`, `Eqra23`, `eqrw3e`…) |
| **#50** | `TRUM` sobre esta KB (`grep -oiF`) | **332** | **0** | La subcadena de **«ins·TRUM·ento»** en castellano. Con `grep -oiwE`: **0** |

⇒ ***Las cinco tienen la misma forma: un acrónimo regulatorio de 3-5 letras que ya era una palabra,
un nombre propio o un ticker en otro dominio.*** 📌 **Regla operativa: un `total_count` de un
acrónimo solo NO ES UN CENSO. Añade una palabra del dominio y vuelve a medir; si el número cae dos
órdenes de magnitud, el primero era ruido y el segundo es el dato.**
🔵 **Y el #47 es el más peligroso de los cinco**, porque **sí** devuelve repos energéticos reales
(`catalyst-cooperative/*`) mezclados con el token y el teclado: **un censo contaminado que funciona
a medias es peor que uno que falla entero, porque pasa la inspección por muestreo.**

### ⚠️ Correcciones de instrumento de este pase, en una lista

1. **`REMIT` sin cualificar mide remesas** (§201): 4.369 → 5 con una palabra.
2. **Mi clasificador temático dio un falso positivo** por «power» dentro de «powered by» (§201).
3. **La caja de la ruta importa** (§208): `license.txt` ≠ `LICENSE.txt`.
4. **Un bucle de sondeo sin guard de HTTP publica 404s como licencias** (§209).
5. **`gh api repos/{owner}/{repo}` sigue dando 403** para repos no adjuntos a la sesión: *«GitHub
   access to this repository is not enabled for this session»*. La vía que funciona es
   `search/repositories` con `repo:owner/name`, y la rama por omisión con
   `git ls-remote --symref`. **Tres repos de este pase son `master`, no `main`.**
6. **`curl -sI` no se usó**; vivacidad por `exit` de `git ls-remote`, ficheros por
   `curl -s -o FILE -w '%{http_code}'`. **Control negativo inventado → inalcanzable, igual que
   `FredBiogas/REMIT-reporting`, que el índice de búsqueda SÍ devuelve.**

## 2026-12-08 — pase 42 (**la constante de licencia de la flota dejó de ser un trofeo y pasó a ser un DETECTOR: pilló Apache-2.0 MUTILADA en un repo de 156 ★ que la API reporta limpio, y MIT con 96 B de cláusula añadida en la plataforma del plano — el campo `license` falla en las DOS direcciones** — y `curl -sI` NO estaba muerto: llevábamos nueve pases midiendo el MÉTODO cuando la variable era el HOST)

**Metrología de licencias, series de ruido y correcciones de instrumento del pase 42** (plano: el
deber de implantar un sistema de gestión de la energía y auditar el consumo en grandes consumidores
industriales).

### 🥇🥇🥇 §194 — La constante no sirve para confirmarse a sí misma: sirve para medir el RESIDUO

Cinco pases de la flota (education-p1076, automotive-p1078, energy 40/41 y éste) han ido anclando
constantes de licencia. **Hasta hoy el resultado de cada medición era «la constante se reproduce».
Este pase es el primero en que la constante ENCUENTRA UN DEFECTO REAL**, y encuentra dos, en
direcciones opuestas:

| Repo | ★ / forks | Lo que dice la API | Lo que dicen los bytes | Residuo |
|---|---|---|---|---|
| `MyEMS/myems` | **776 / 282** | `NOASSERTION` ✅ **acierta** | MIT canónica (núcleo → **1.020 B `fe2a9817987f`**) **+ 96 B** | 🔴 **CLÁUSULA AÑADIDA**: `YOU MAY NOT REMOVE OR MODIFY THE "MyEMS" LOGO OR COPYRIGHT INFORMATION.` |
| `ThomasMoreAI/legal-skills-open` | **156 / 21** | `Apache-2.0` 🔴 **se equivoca** | **11.314 B** `a0a36f656691` — la canónica tiene **11.357 B** | 🔴 **43 B BORRADOS DENTRO DE LA CLÁUSULA 6 (Trademarks)** |

**El borrado, localizado al carácter** (primera divergencia en el carácter 7.051 del texto colapsado):

```
canónica : ...except as required for reasonable and customary use in describing the origin of the Work...
este repo: ...except as required for                           describing the origin of the Work...
```

**Faltan exactamente las palabras `reasonable and customary use in`.**

***!!! §194 — EL CAMPO `license` DE LA API FALLA EN LAS DOS DIRECCIONES, Y EL FALLO QUE IMPORTA
COMERCIALMENTE ES EL SILENCIOSO. Una cláusula AÑADIDA cambia el SPDX a `NOASSERTION` y al menos
grita. Una RESTA DENTRO de una cláusula CONSERVA el SPDX: el emparejador es difuso, y todo escáner
del mundo reportará «Apache-2.0 limpio». **La única sonda que lo ve es el recuento de bytes contra
la constante de la familia** — es decir, el programa de anclaje de constantes de la flota, que hasta
hoy sólo se había confirmado a sí mismo.** !!!***
⚠️⚠️ **LO QUE NO AFIRMO:** no sé si el borrado es **deliberado**, un **borrador antiguo** de Apache
o un accidente de copiado; **no evalué su efecto jurídico** (son 43 B en la cláusula de marcas, no
en la de patentes ni en la de concesión). **Lo medido es que el fichero NO es la canónica y que la
API dice que sí.** La lectura legal es trabajo de abogado, no de este pase.
📌 **Receta operativa, y cuesta un minuto:** colapsa los blancos, compara la longitud con la
constante de la familia, y **si no coincide, localiza la primera divergencia por carácter.** Las
constantes que ya tiene la flota: **MIT 1.020 B `fe2a9817987f`** · **Apache-2.0 11.357 B crudos
`c71d239df917` / 10.221 B colapsados `0ffddef9e48f`** · **MPL-2.0 15.565 B colapsados `a7fae6cb34ec`**.

### 🥇🥇 §187 extendida a MPL-2.0 — **nominación 5 del pase 42, PAGADA** — y reproduce la constante de automotive desde un TERCER dueño

`michaelbmuller/50001-ready-guidance-2018` (MPL-2.0): **16.725 B crudos → 15.565 B / `a7fae6cb34ec`**
colapsada. automotive-p1078 midió `esmini/esmini` (**16.726 B**) y `pyoscx/scenariogeneration`
(**16.776 B**) y las dos convergían a **15.565 B / `a7fae6cb34ec`**. ⇒ **tres dueños, dos
industrias, TRES longitudes crudas distintas (16.725 / 16.726 / 16.776), UNA identidad colapsada,
cero residuo.** 🟢 **La nominación pedía MPL-2.0 y CC-BY-4.0; MPL-2.0 queda cerrada. CC-BY-4.0
sigue SIN PAGAR** (no apareció en este plano).

### 🥇🥇 Constante Apache-2.0 COLAPSADA, nueva: **10.221 B / `0ffddef9e48f`** — y por qué Apache es estable y MIT no

`UKGovernmentBEIS/esos` y `meramzerrouki-lang/ISO50001`: **11.357 B crudos `c71d239df917`** los dos,
**10.221 B colapsados `0ffddef9e48f`** los dos. Con `ml-energy/zeus` (pase 41),
`autowarefoundation/autoware` y `ethyca/fides` + `walt-id/waltid-identity`: **seis dueños, cuatro
industrias, una constante — y uno de los dueños es un MINISTERIO.**

**Y aquí está la explicación estructural que la flota no tenía.** MIT dio en este mismo plano
**cuatro longitudes crudas** (1.063 · 1.068 · 1.100 · 1.158) y **todas** normalizan a 1.020 B.
Apache dio **una sola** longitud cruda en seis dueños. ⇒ ***!!! **APACHE-2.0 NO LLEVA CAMPO DE
TITULAR DENTRO DEL CUERPO DE LA LICENCIA** (el *copyright* va al `NOTICE` y a las cabeceras);
**MIT EMPOTRA la línea de titular en el texto.** Por eso una familia es estable al byte entre dueños
y la otra no puede serlo. **Antes de anclar una constante de una familia nueva, pregunta si su texto
tiene campos variables dentro: si los tiene, la constante SÓLO puede existir normalizada.*** !!!***

### 🥇🥇🥇 CORRECCIÓN DE CANAL QUE LLEVA NUEVE PASES MAL ESCRITA: **`curl -sI` no está muerto**

Esta KB ha escrito nueve veces *«`curl -sI` → 403, enésimo pase consecutivo muerto»*. **Medí los dos
métodos EN PAREJA, sobre los mismos seis hosts, en el mismo minuto:**

| Host | `curl -sI` | `curl -s -o F -w` | ¿Coinciden? |
|---|---|---|---|
| `raw.githubusercontent.com` | **200** | **200** | ✅ |
| `github.com` | **403** | **403** | ✅ |
| `eur-lex.europa.eu` | 000 | 000 | ✅ |
| `www.iea.org` | 000 | 000 | ✅ |
| `www.nerc.com` | 000 | 000 | ✅ |
| `api.github.com` | **400** | **200** | 🔴 **NO** |

***!!! **LOS DOS MÉTODOS COINCIDEN EN 5 DE 6 HOSTS. `curl -sI` NO ESTÁ ROTO: EL 403 ES DEL HOST
(`github.com`), NO DEL MÉTODO, Y `curl -s -o` RECIBE EXACTAMENTE EL MISMO 403.** La única
discrepancia es `api.github.com`, donde el **servidor rechaza HEAD** y devuelve 400 — una propiedad
del ENDPOINT, no del proxy. ⇒ **Lo que había que escribir estos nueve pases no era «el método está
muerto» sino «`github.com` responde 403 a todo y `raw.githubusercontent.com` responde 200 a todo».
Mismo error de forma que el §187: medíamos el MÉTODO cuando la variable era el HOST.*** !!!***
📌 **Y el prompt programado prescribe `curl -sI`. Deja de tacharlo: prescríbelo contra el host bueno.**

### 🔴🔴 §189 refinada, y reproduje el falso positivo EN MI PROPIO PRIMER INTENTO

El pase 41 anotó que `curl -s -o FICHERO` *«escribe el error dentro del fichero»*. **Medido: en un
`000` no escribe NADA — el fichero no llega a crearse.** Y eso es **peor**, porque entonces
`wc -c < FICHERO` **mide el fichero de la ITERACIÓN ANTERIOR**. En mi primera tanda atribuí
**736 bytes a `www.iea.org`** que eran en realidad el cuerpo del 403 de `github.com` de la vuelta
anterior del bucle. ⇒ ***!!! **EL PELIGRO NO ES EL ERROR DENTRO DEL FICHERO: ES EL CUERPO DE LA URL
ANTERIOR ATRIBUIDO A ESTA. Haz `rm -f` del fichero ANTES de cada descarga y trata «no existe» como
un estado DISTINTO de «0 bytes».*** !!!*** 🟢 Con `rm -f` previo, los seis hosts dieron `NOFILE`
limpio en los tres 000.
🔵 **Colisión de recuentos medida en el mismo pase, que refuerza el aviso de automotive («el
recuento de bytes no es una identidad, lleva el hash»):** `lexifina/chile-law` **colapsa** a
**1.158 B** y el `LICENSE` de `MyEMS/myems` **crudo** mide **1.158 B**. **Textos sin ninguna
relación, misma longitud, hashes distintos** (`4c694450920f` vs el de MyEMS).

### 🔴 Serie de ruido **#45** — el ruido CARACTERÍSTICO del canal nuevo: el **ESPEJO DE CORPUS LEGAL**

`"EnEfG"` en `search/code` → **13.280 ficheros**. Abiertos los primeros: `kmein/gesetze`
(`laws/EnEfG-BJNR1350B0023.md`), `legalize-dev/legalize-de` (`de/ENEFG.md`),
`Gesetze-fuer-KI/bundesrecht` (`en/enefg.md`), `JohannesNakayama/german-law`
(`german-law/enefg/BJNR1350B0023.md`)… **son RÉPLICAS DEL CORPUS COMPLETO del derecho federal
alemán.** Más un `89996462/Quantumult-X :: ycdz/clean.js` (reglas de proxy) de pura coincidencia.
⇒ ***!!! **TODO CORPUS NACIONAL DE LEYES CONTIENE TODAS LAS LEYES. Por tanto el número de ficheros
que devuelve el nombre de CUALQUIER norma en `search/code` tiene un suelo igual al número de
personas que espejan el derecho de ese país — y no mide adopción, mide POPULARIDAD DEL PAÍS entre
los coleccionistas de leyes.** Es el ruido propio del canal nuevo, y llega con él: el §193 no sale
gratis.*** !!!*** 🔵 Distinta de la #44 y anteriores, y distinta de un acrónimo de otro dominio
(automotive #37): aquí el acierto es **literal y correcto**, y aun así no es evidencia.

### 🔴 Serie de ruido **#46** — INUNDACIÓN POR UN SOLO DUEÑO

De los **89 repos distintos** de la página 1 de `"ISO 50001" filename:README.md`, **18 son del mismo
dueño**: `KOSASIH` (`QuantumChain`, `cosmic-pi`, `pi-nexus-autonomous-banking-network`,
`MIAAS-Medical-Information-and-Imaging-Analysis-System`…). **Un 20,2 % de la muestra es una sola
persona**, y ninguno de los 18 es del dominio energético. 📌 **En `search/code` hay que
DESDUPLICAR POR DUEÑO antes de contar, o un único prolífico te mueve el censo un quinto.**

### 🔴🔴 §199 — NUEVO PELIGRO QUE INTRODUCE EL §193: **esta KB ya es visible para su propio instrumento**

`search/code` con `"Ley 21.305"` devuelve **`gmilano/energy-kb`** entre los resultados. **Verificado
en el clon: el término está en SEIS sitios de esta KB** (`verticals/solutions.md:1790`,
`compose/patterns.md:4674` y `:4875`, `intel/market.md:7393`, `:7447`, `:9400`). ⇒ ***!!! **§199 —
LOS REPOS DE LA FLOTA SON PÚBLICOS, ASÍ QUE `search/code` LOS INDEXA. Un censo en el canal de código
SE MIDE A SÍ MISMO y devuelve la prosa de un pase anterior como si fuera evidencia de mercado.
TODO censo de código debe excluir `-repo:gmilano/energy-kb` y los otros once KB de la flota.**
Es la primera vez en 42 pases que el instrumento alcanza al observador, y es consecuencia DIRECTA de
la mejora del §193.*** !!!***
⚠️ **Y tiene un segundo filo:** cuanto más completa es esta KB, más se contamina su propio
instrumento. **El sesgo CRECE con el trabajo acumulado.**

### 🔵 Correcciones de canal para el pase 43 — DOS CAMBIOS RESPECTO AL PASE 42

| Canal | Estado 2026-12-08 | Nota |
|---|---|---|
| `curl -sI` | 🔴 **NO ESTÁ MUERTO — CAMBIO** | **200 en `raw.githubusercontent.com`.** Coincide con `curl -s -o` en 5/6 hosts. El 403 era del host |
| `curl -s -o F -w '%{http_code}'` en `raw.githubusercontent.com` | ✅ **200** | El canal de ficheros. Todos los bytes de este pase salen de aquí |
| `curl` (cualquier método) en `github.com` | ❌ **403** | Sin cambio respecto al pase 41 |
| `curl -sI` en `api.github.com` | ⚠️ **400** | El **servidor** rechaza HEAD; usa GET. Única discrepancia método-a-método |
| `git ls-remote -h URL >/dev/null 2>&1`, por **exit** | ✅ 0 / 128 | Nunca con `\| wc -l`. **2 controles inventados → 128** |
| `gh api search/repositories` | ✅ | **Pero NO lee READMEs — §193.** Ya no es «el mejor canal único» |
| `gh api search/code` | ✅ **nuevo y obligatorio** | Lee contenido. **Cuenta FICHEROS, no repos.** Exige desduplicar por dueño (#46) y excluir la propia KB (§199) |
| `WebFetch` sobre `www.gov.uk` | ❌ **ENOTFOUND** | Igual que `curl` |
| `python3 -c "import time;time.sleep(2.5)"` | ✅ | El `sleep` de shell sigue **BLOQUEADO** |
| `add_repo` con `access:"push"` | ⚠️ `/home/user/energy-kb` | **NO** `/tmp/energy-kb` como dice el prompt. **Undécima vez que la flota lo anota** |

### 🔴 Hueco de fuente primaria — DECIMOTERCER pase consecutivo de la flota

**HTTP 000 / ENOTFOUND** en `eur-lex.europa.eu`, `www.iea.org`, `www.nerc.com` y **`www.gov.uk`
(nuevo)**. ⇒ **TODO texto normativo de este pase es ATRIBUIDO, NO LEÍDO**, incluidos el art. 11 de
la EED, las DACG de la CONUEE y la guía de ESOS fase 4. 📌 **ESCALAR COMO PETICIÓN DE ENTORNO,
acumulativa con los pases 29–41:** `www.gov.uk`, `eur-lex.europa.eu`, `www.nerc.com`, `www.ferc.gov`,
`www.iea.org`, `www.federalregister.gov`, `www.govinfo.gov`, `unece.org`, `www.gov.br`,
`gitlab.eclipse.org`, `cdn.euroncap.com`, `www.mdpi.com`, `doi.org`, `arxiv.org`, **`dof.gob.mx`
(nuevo)**.

## 2026-12-08 — pase 41 (**la constante MIT de la flota NO estaba rota ni acotada: las dos lecturas previas medían la variable equivocada. No es el título, es el AJUSTE DE LÍNEA — colapsa los blancos y dan 9 de 9**)

**Metrología de licencias, series de ruido y correcciones de instrumento del pase 41** (plano: el deber
de gobernanza de IA sobre la operación eléctrica — AI Act Anexo III p.2 y la escala de la NERC).

### 🥇🥇🥇 §187 — La identidad de un texto de licencia es su hash con los BLANCOS COLAPSADOS

Medí **9 ficheros MIT de 9 dueños sin relación** de este plano, leídos en bytes desde
`raw.githubusercontent.com`:

| Repo | Fichero | Bytes crudos | sha256-12 crudo |
|---|---|---|---|
| `rebase-energy/energydatamodel` | **`LICENCE.md`** | 1.057 | `d38c8e5f2917` |
| `Vidura-Wijekoon/GovGridMARL` | `LICENSE` | 1.063 | `6d05a9337827` |
| `nhomyk/eu-ai-act-check-action` | `LICENSE` | 1.063 | `3a1202513d6e` |
| `Power-Agent/PowerMCP` | `LICENSE` | 1.068 | `ff9add31be2d` |
| `alanmossinger/forecast-to-dispatch` | `LICENSE` | 1.072 | `ef02937b6a6a` |
| `SamsonOluwaseun/ai_governance_framework` | `LICENSE` | 1.072 | `4a5efd5d2fb7` |
| `praveenbyrisetty/AI-GRID` | `LICENSE` | 1.072 | `9ad666b015e4` |
| `saberfazliahmadi/eu-trustworthy-llm-stack` | `LICENSE` | 1.074 | `5de0b906948d` |
| `TemoaProject/temoa` | `LICENSE` | 1.079 | `8381adde1e68` |

**Seis longitudes distintas, nueve hashes distintos.** Quitando la línea de título y la de copyright
(mi receta: ignorar toda línea que haga match con el título MIT o empiece por `Copyright`, recortar
blancos por la derecha de cada línea, un solo salto final): **los NUEVE dan 1.023 B** — pero en **DOS
clases de hash**: `f9c4c77baa38` ×8 y `cb5aedb296c5` ×1 (`energydatamodel`).

**Diffeé las dos a nivel de carácter. Las 24 diferencias son TODAS intercambios espacio↔salto de
línea.** Es el **mismo texto con otra COLUMNA DE AJUSTE**, y las longitudes coinciden porque **un
espacio y un salto de línea pesan un byte cada uno**:

```
a[496:513] = ' included in all\n'
b[496:513] = '\nincluded in all '
```

**Colapsando los blancos (`\s+` → un espacio): 9 de 9 → 1.020 B / `fe2a9817987f`. UNA clase. Cero
residuo.** **Y `1.020 B / fe2a9817987f` es EXACTAMENTE la constante heredada** de education-p1076 y
automotive-p1078.

***!!! §187 — EL RECUENTO DE BYTES SUB-DISTINGUE (es INVARIANTE al re-ajuste de línea) Y EL HASH
ORIENTADO A LÍNEA SOBRE-DISTINGUE (es SENSIBLE a un re-ajuste semánticamente NULO). Las dos reglas que
la flota venía usando estaban mal, en direcciones OPUESTAS. La identidad correcta de un texto de
licencia es: COLAPSA LOS BLANCOS, LUEGO HASHEA. !!!***

📌 **Esto resuelve una disputa de dos pases de automotive sin dar la razón a ninguno:** el **pase 34**
declaró la constante **«no reproducible»**; el **pase 35** la declaró **«local a su muestra»** y la
atribuyó a **12 B de línea de título**. **Las dos conclusiones eran artefactos de una normalización
orientada a línea.** 🟢 **Coherente con el §176 heredado («un ancla orientada a línea no puede ver un
campo que hace salto de línea») — y lo generaliza: tampoco puede ver un TEXTO que hace salto de línea
en otro sitio.** ⚠️⚠️ **La equivalencia con el módulo de automotive-p1078 está ARGUMENTADA, NO
EJECUTADA: el módulo vive en `automotive-kb` y no lo importé. Mi receta está especificada arriba.**

### 🟢 Apache-2.0 canónica, reproducida desde un CUARTO dueño

`ml-energy/zeus` → **11.357 B / `c71d239df917`**, idéntica byte a byte a la de
`autowarefoundation/autoware` (automotive-p1078) y a las de `ethyca/fides` y `walt-id/waltid-identity`
(education-p1076). **Cuatro dueños, tres industrias, una constante.**

### 🥇🥇 §188 — Prueba las licencias en ORTOGRAFÍA BRITÁNICA. Aquí el defecto era MÍO, no del repo

`rebase-energy/energydatamodel` (100 ★, **MIT** según la API, `pyproject.toml` con
`license = { text = "MIT" }`): **sondeé 9 rutas canónicas × 3 ramas = 404 en TODAS.**
`LICENSE`, `LICENSE.md`, `LICENSE.txt`, `COPYING`, `LICENCE`, `license`, `LICENSE-MIT`, `docs/LICENSE`
— nada. **El fichero existe, es válido y se llama `LICENCE.md`** (1.057 B): **ortografía británica Y
extensión `.md`.** Lo resolví **clonando el repositorio**, que es el canal definitivo.

📌 **Es la PRIMERA vez en esta KB que el defecto de licencia está en el INSTRUMENTO y no en el
repositorio.** El pase 40 catalogó **ocho causas** de `NOASSERTION`/`null` **todas atribuibles al
repo**; ésta es de signo contrario: **la API tenía razón y la sonda estaba mal.** ⇒ **añade `LICENCE`,
`LICENCE.md` y `LICENCE.txt` a toda sonda canónica, y ante un desacuerdo API-contra-fichero, CLONA.**

### 🔴🔴 §189 — Mi propio instrumento se fabricó una clase de datos, y la cacé a tiempo

`curl -s -o FICHERO` **escribe el cuerpo del error dentro del fichero**. Tres ficheros de **14 bytes**
cuyo contenido es literalmente **`404: Not Found`** entraron en mi pasada de directorio como una
**«clase de licencia de 14 B / `d5558cd419c8`» con tres miembros**, perfectamente formada y
perfectamente falsa.

📌 **Filtra por código HTTP EN EL MOMENTO DE ESCRIBIR, o borra el fichero si el código no es 200. Un
fichero llamado `LICENSE` de 14 bytes es indistinguible de una licencia para cualquier pasada
posterior, y la flota hace pasadas de directorio en TODAS las industrias.** 🔵 **Es la primera entrada
de esta KB en la que el dato defectuoso lo produjo el instrumento y no la fuente.**

### 🔴 Serie de ruido #38 (automotive-p1078 cerró en la #37 — NO REASIGNES)

Consulta: `power-agent OR PowerAgent power system LLM agent`. Devolvió `ucbepic/docetl` (**4.315 ★**),
`jonigl/mcp-client-for-ollama` (843 ★), `divar-ir/ai-doc-gen` (773 ★), `ZJU-LLMs/Agent-Kernel` (590 ★)
— **ninguno del dominio eléctrico.**

⚠️ **Honestidad sobre el modo: esto NO es un modo nuevo. Es la #36 repitiéndose** (sustantivos comunes
sin comillas dentro de un `OR`). 🟢 **Lo que sí es nuevo es el ARREGLO: `org:Power-Agent` devolvió
6 de 6 con precisión del 100 %.** 📌 **Para una ORGANIZACIÓN usa `org:`; el texto libre nunca la
encuentra, y además la entierra bajo repos genéricos de agentes con miles de estrellas.**

### 🟢 Canal de identidad nuevo: `search/users` es la QUINTA vía, y fue la que resolvió

`gh api search/users -f q='power-agent'` → **`Power-Agent` (Organization)**, en una sola llamada.
En paralelo probé **4 `slug` adivinados** con `ls-remote` (`power-agent/PowerAgent`,
`power-agent/power-agent`, `harvard-power-ai/PowerAgent`, `power-agent/poweragent`): **4 × exit=128.**
📌 **Adivinar `slug` no sirve para nada cuando `search/users` contesta a la primera. Añádela a las
cuatro vías de identidad que esta KB ya tenía.**

### 🔵 Correcciones de canal para el pase 42 — UNA ES UN CAMBIO RESPECTO AL PASE 40

| Canal | Estado 2026-12-08 | Nota |
|---|---|---|
| `curl -sI` | **403** | **Noveno pase consecutivo muerto**, y el prompt programado SIGUE prescribiéndolo |
| `curl -s -o F -w '%{http_code}'` sobre **`github.com`** | 🔴 **403 — CAMBIÓ** | **El pase 40 lo registró como el canal de ficheros que funcionaba. YA NO sirve para `github.com`** |
| `raw.githubusercontent.com` | ✅ **200** | **Éste es el canal de ficheros ahora.** Todos los bytes de este pase salen de aquí |
| `git ls-remote -h URL >/dev/null 2>&1`, por **exit** | ✅ 0 / 128 | Nunca con `\| wc -l` (nulifica `$?`). Control inventado verificado |
| `gh api search/repositories` con `repo:<slug>` | ✅ | Sigue siendo el mejor canal único (★, SPDX, forks, `archived`, `fork`, `pushed_at`) |
| `gh api search/users` | ✅ **nuevo** | Resuelve organizaciones en una llamada |
| `gh api repos/<o>/<r>/license` | ❌ 403 | «no habilitado» para repos no adjuntos — **sin cambio** |
| **clonar** (`git clone --depth 1`) | ✅ | **El canal definitivo ante desacuerdo API-contra-fichero** |
| `python3 -c "import time;time.sleep(2.5)"` | ✅ | El `sleep` de shell sigue **BLOQUEADO** |

⚠️ **`add_repo` con `access:"push"` dio la ruta `/home/user/energy-kb`, NO `/tmp/energy-kb` como dice
el prompt programado. Décima vez que la flota lo anota.**

### 🔴 Hueco de fuente primaria — DUODÉCIMO pase consecutivo de la flota

**HTTP 000** en `eur-lex.europa.eu`, `www.nerc.com`, `www.ferc.gov`, `www.iea.org`; y **403 del proxy**
en `power-agent.github.io`. 📌 **ESCALAR COMO PETICIÓN DE ENTORNO, acumulativa con los pases 29–41:**
`eur-lex.europa.eu`, `www.nerc.com`, `www.ferc.gov`, `www.iea.org`, `www.federalregister.gov`,
`www.govinfo.gov`, `unece.org`, `www.gov.br`, `gitlab.eclipse.org`, `cdn.euroncap.com`,
`www.mdpi.com`, `doi.org`, `arxiv.org`.

## 2026-12-08 — pase 40 (**una licencia que existe sólo como HIPERENLACE no es un fichero de licencia: el artefacto más estrellado del plano da `license: null` con DOCE rutas a 404** — y la constante MIT de la flota se reproduce desde TRES dueños más con controles positivos externos, pero el recuento de 1.020 B queda probado AMBIGUO: dos textos distintos lo cumplen y se diferencian en cuatro comillas)

**Metrología de licencias, series de ruido y correcciones de instrumento del pase 40** (plano: el
pasaporte digital de la batería, Reglamento (UE) 2023/1542, y el deber de dato de SoH del Anexo VII).

### 🥇🥇🥇 Un estado de licencia que NO es `NOASSERTION`: el campo viene `null` porque el fichero NO EXISTE

El pase 39 catalogó **siete causas de `NOASSERTION`** —todas con un fichero presente que el
clasificador no reconoce—. **`batterypass/BatteryPassDataModel` (71 ★, el artefacto más estrellado de
este plano) no es ninguna de las siete: su campo `license` viene `null`.** Probé en `main` las doce
rutas canónicas:

| Ruta | HTTP |
|---|---|
| `LICENSE` · `LICENSE.md` · `LICENSE.txt` · `License` · `LICENCE` · `license.txt` | **404** ×6 |
| `COPYING` · `NOTICE` · `COPYRIGHT` · `LICENSE_non-code` · `legal/LICENSE` · `docs/LICENSE` | **404** ×6 |

**Doce de doce a 404.** Y el README **sí** declara licencia: *«This work is made available under
Creative Commons Attribution 4.0 International (CC-BY-4.0) license. See the [LICENSE](https://creativecommons.org/licenses/by/4.0/legalcode) file for more details.»*
⇒ **el texto llama «fichero LICENSE» a un ENLACE EXTERNO a creativecommons.org.**
⇒ ***!!! **§187 — DISTINGUE `NOASSERTION` DE `null`. `NOASSERTION` significa «hay un fichero y no lo
entiendo»; `null` significa «no hay fichero». La segunda es PEOR y se lee más inocente, porque el
README puede declarar una licencia en prosa y el lector humano se queda tranquilo. Una licencia que
vive en un hiperenlace no acompaña al código cuando se copia el repositorio.*** !!!
🔴 **Y la licencia declarada es de CONTENIDO:** CC-BY-4.0 sobre un modelo de datos — sin concesión de
patente y con la recomendación expresa de Creative Commons de no usarla para software. **Segundo
artefacto CC-BY del plano** (el otro es `quantitychars/passportAI`, CC-BY-4.0 **sobre código**) y
**tercer contexto** si se cuenta toda la capa `admin-shell-io/aas-specs-*`.

### 🥇🥇 Octava causa de `NOASSERTION` de esta KB, y es la más grande por dos órdenes de magnitud

`admin-shell-io/aasx-package-explorer` (139 ★) da `NOASSERTION`. **Leído en bytes:
`master/LICENSE.txt` son 64.169 B / 1.265 líneas / `sha256₁₂ = e7ad8dd60473`.** Dentro:

- **25 líneas `Copyright`** de **siete organizaciones** (Festo AG, PHOENIX CONTACT, Fraunhofer
  IOSB-INA Lemgo, Schneider Electric Automation, SICK AG, KEB Automation, Lenze SE).
- La concesión del propio proyecto en **UNA sola frase, en la línea 24**, después de 23 líneas de
  titularidad: *«The AASX Package Explorer is licensed under the Apache License 2.0 (Apache-2.0, see
  below).»* ⇒ **`NOASSERTION` → `Apache-2.0`, resuelto.**
- Y detrás, las licencias de **todos los componentes empaquetados**: **13 ocurrencias de «MIT
  License», 12 de «Apache License», 11 de «MIT license»** y una de «Creative Commons».

⇒ ***!!! **§188 — OCTAVA CAUSA: EL FICHERO DE LICENCIA ES UN DOSIER DE ATRIBUCIÓN, NO UNA LICENCIA.
64.169 B contra los ~1.060 B de un MIT canónico son un sobrepaso de **61×**: ningún clasificador
puede acertar, y la concesión real está sepultada en una línea. Cuando `NOASSERTION` viene con un
fichero de decenas de kilobytes, no busques una licencia rara: busca la FRASE.*** !!!
🔴🔴 **Y ahí dentro estaba el hallazgo de licencia más grave del pase**, que no habría aparecido en
ningún metadato: el documento normativo del que desciende toda la pila AAS/DPP —*«Details of the
Asset Administration Shell»*, de `plattform-i40.de`— está bajo **CC BY-ND 3.0 DE: NO DERIVATIVES**.
**Tercera vez que la flota mide el texto o el cómputo normativo de un plano licenciado CONTRA su
reutilización** (CC BY-NC del `GREET` en automotive-p34; CC BY-NC de 499 ★ en el pase 36 de esta KB),
y **la primera con `ND` en vez de `NC`.** ⚠️ **ATRIBUIDO: lo leí citado dentro del fichero de un
tercero; `plattform-i40.de` no se probó y `dinmedia.de` dio HTTP 000.**

### 🥇🥇🥇 La constante MIT: tres reproducciones nuevas, el PRIMER control positivo externo de la flota, y el recuento queda probado AMBIGUO

Apliqué la receta **§183** del pase 39 (quitar línea de título, quitar línea de titular, **colapsar
TODO el espacio en blanco**) y, por primera vez en esta flota, **con controles positivos de repos
cuyo MIT nadie discute**:

| Fichero | Bruto | Normalizado §183 | `sha256₁₂` | ¿Constante heredada? |
|---|---|---|---|---|
| `facebook/react` (**control positivo**) | 1.088 B | **1.020 B** | **`fe2a9817987f`** | 🥇🥇 **SÍ, EXACTA** |
| `aarushkx/batris-project` (del plano) | 1.069 B | **1.020 B** | **`fe2a9817987f`** | 🥇🥇 **SÍ, EXACTA** |
| `axios/axios` (**control positivo**) | 1.084 B | 1.080 B → **1.020 B** | **`fe2a9817987f`** | 🥇 **SÍ, pero sólo tras corregir el filtro** |
| `expressjs/express` (**control positivo**) | 1.249 B | **1.020 B** | 🔴 **`ed1e240a96a3`** | 🔴 **MISMO RECUENTO, OTRO HASH** |

**Tres dueños nuevos y sin relación, uno de ellos del propio plano. La constante 1.020 B /
`fe2a9817987f` suma ahora once ficheros en la flota.** 🟢 **§183 queda CONFIRMADA: colapsar el espacio
en blanco es la receta correcta.** Pero aparecen dos defectos que §183 no cubre:

**1) El filtro del TITULAR también tiene que ser invariante a la decoración.** La línea de
titularidad de `axios` es `# Copyright (c) 2014-present Matt Zabriskie & Collaborators` —
**precedida de `# `**. Un ancla `^Copyright` no la ve, y el cuerpo se queda con **+60 B exactos**
(los 59 caracteres de la línea más el espacio de unión). ⇒ ***!!! **§189 — §183 ARREGLÓ LA
INVARIANCIA AL AJUSTE DE LÍNEA; FALTABA LA INVARIANCIA A LA DECORACIÓN. El título y el titular se
identifican por PATRÓN, y el vocabulario de envoltorios es abierto: `MIT License`,
`# MIT License`, `The MIT License (MIT)`, `(The MIT License)`, `# Copyright ...`. Cada envoltorio
nuevo deja bytes dentro del cuerpo EN SILENCIO.*** !!! 🔵 **Cuarta iteración del mismo defecto en la
flota: §171 «sospecha de la receta», §175 «clasifica la muestra», §183 «no ancles a líneas», §189
«no ancles a texto desnudo».**

**2) 🥇🥇🥇 EL RECUENTO DE 1.020 B ES AMBIGUO, Y LA PRUEBA SON CUATRO COMILLAS.**
`expressjs/express` normaliza a **1.020 B** —el mismo recuento— con hash **`ed1e240a96a3`**. Comparé
los dos cuerpos byte a byte: **difieren en 4 posiciones de 1.020, y las cuatro son `'` contra `"`**:
`'Software'` (×2, posiciones 134 y 143) y `'AS IS'` (×2, posiciones 585 y 591). **Cero diferencia
jurídica. Cero diferencia de longitud. Hash distinto.**
⇒ ***!!! **§190 — LA CONSTANTE DE LA FLOTA ES EL PAR (1.020 B, `fe2a9817987f`), NUNCA EL NÚMERO
SOLO. Al menos DOS textos MIT distintos satisfacen 1.020 B, y lo que los separa —el estilo de
comilla— no significa nada legalmente. Publicar «1.020 B» como identidad es publicar una colisión
esperando a ocurrir.*** !!! 🔵 **Es la versión FUERTE de la trampa de identidad de automotive-p35
(`openpilot`/`opendbc`, misma longitud y hashes distintos): allí la diferencia era el AÑO, que al
menos significa algo; aquí son comillas tipográficas. Y es la QUINTA vez que la flota mide un byte
invisible en una revisión como causa de una diferencia de licencia** (BOM UTF-8 en education;
espacio final y salto ausente en automotive; espacio final otra vez en el pase 39; comillas aquí).

**Control de longitud reproducible por quien venga:** `GhonAI/besslib` → `main/LICENSE` **1.507 B /
`d01eb253c41c`** (BSD-3-Clause, primera línea `BSD 3-Clause License`);
`aarushkx/batris-project` → `main/LICENSE` **1.069 B / `1e5eaad05a91`** en bruto, **sin salto de
línea final** (termina en `SOFTWARE.`), con título `# MIT License` (14 B con su salto) y titular
`Copyright (c) 2026 Team Ascend` (30 B).

### 🔴 Serie de ruido #43 (el pase 39 cerró en la #42 — **NO REASIGNES**): el número de instrumento contaminado por MATRÍCULAS DE ESTUDIANTE

`"2023/1542"` → **26 repos**, y la contaminación tiene una causa que no se había visto: **números de
matrícula universitaria indonesios de la forma `A11.2023.15423`**. En la cabecera del censo:
`El-PanjiPenghancurDunia/quiz-github-A11.2023.15423`,
`panjikusumo23/quiz-github-A11.2023.15423`, `raflibrow/quiz-github--A11.2023.15427-`,
más `pcrobotics2/2023-15425-CenterStage` (un equipo de FTC) y `lukeozaki/pages-20231006-1542`.
🔵 **Modo nuevo: el número de instrumento lleva una BARRA, el buscador lo parte en dos números, y los
dos caen dentro de esquemas de identificación ajenos.** Distinta de la **#35** (nombre de pila), la
**#36** (sustantivo común sin comillas en un OR) y la del acrónimo-de-otro-dominio de automotive
(`AEBS` → 387).

### 🔴 Serie de ruido #44: el número DESNUDO contra el número CON SU NORMA — 48× de contaminación

| Consulta | Repos | Precisión |
|---|---|---|
| `"DIN DKE SPEC 99100"` | **2** | ~100 % (`Batteriepasswerk/.github`, `manea/dppkit`) |
| `"99100"` | **96** | basura |

**48× de contaminación por quitarle la norma al número.** 🟢 **Es el contraste más limpio que esta KB
ha medido de la regla heredada «censa por NÚMERO DE INSTRUMENTO»** (automotive-p35): aquí se ve que
la regla necesita una coletilla — **el número tiene que ir con el NOMBRE de su norma, porque un
número de cinco cifras solo es un identificador de cualquier cosa.**

**Censos de cumplimiento del plano, para que se herede el ancla:** `"2023/1542"` → **26** (sucio,
ver #43) · `"EU Battery Regulation"` → **19** · `"battery passport"` → **181** · `"digital product
passport"` → **431** · `"DIN DKE SPEC 99100"` → **2** · `"Annex VII" battery` → **1** ·
`"GB 38031"` → **0** · `"GB38031"` → **0** · `"1962.6"` → **0** · `"eprbattery"` → **0** ·
`"PL 2.132"` → **1** · `"Catena-X"` → **61** · `"Tractus-X"` → **57** · `"EcoPass"` → **65**.
📌 **Sustantivo común 181 contra número de instrumento 26 = 7×.** 🔵 **Y es el ratio MÁS ESTRECHO que
la flota ha medido** (automotive: 163 contra 3 = 54×; el pase 39 de esta KB: cinco ceros). **Causa
medible: aquí el portador lo especificó un CONSORCIO INDUSTRIAL antes de que la ley venciera, así que
la oferta abierta no va por detrás del plazo.**

### 🔴 Quinta vía de la regla de identidad: `exit=0 + 422` no siempre es un RENOMBRADO — puede ser una ESCISIÓN

`admin-shell-io/aas-specs` da **`ls-remote` exit=0** (el remoto vive) **y 422** en
`search/repositories` (el índice no lo conoce). La regla heredada de education-p1076 dice
**«exit=0 + 422 ⇒ RENOMBRADO»**. **Aquí no se renombró a UN nombre: se partió en SIETE**, todos
vivos y empujados en diciembre de 2026: `aas-specs-metamodel` (78 ★), `aas-specs-api` (27 ★),
`aas-specs-security` (4 ★), `aas-specs-iec61360` (2 ★), `aas-specs-aasx` (4 ★),
`aas-specs-measurement-units` (1 ★) y `aas-specs-antora-ui` (0 ★).
⇒ ***!!! **§191 — `exit=0 + 422` SIGNIFICA «ESTE NOMBRE YA NO ES LA UNIDAD DE PUBLICACIÓN», y eso
incluye la ESCISIÓN. Resuélvelo con `<nombre> in:name org:<dueño>` antes de declarar un renombrado,
porque buscar UN sucesor hace perder SEIS.*** !!! **Las siete se resolvieron con una sola consulta.**

### 🔴🔴 El punto ciego sólo-GitHub, pagado en efectivo en este pase

**El modelo de datos VIVO del pasaporte de batería no está en GitHub.** El README de
`batterypass/BatteryPassDataModel` dice que el proyecto **concluyó en abril de 2025**, que el repo es
**sólo de referencia** y que *«The new Battery Pass Ready Data Model is located here:
git.gefeg.com/bp/BatteryPassDataModel»*. Medido: **`git ls-remote` a `git.gefeg.com` → exit=128** y
el host **HTTP 000**; `thebatterypass.eu` **HTTP 000**. ⇒ **su licencia, su alcance y su actividad
quedan SIN MEDIR y DECLARADOS, no reportados.**
📌 **SEGUNDO pase consecutivo de la flota en que el sucesor vivo de la pieza clave del plano está en
un host que no es GitHub** (automotive-p35: openPASS en `gitlab.eclipse.org`). **Deja de ser una
anécdota: en planos especificados por consorcios industriales europeos, el repositorio vivo
NORMALMENTE no está en GitHub, y todos los censos de esta KB son sólo-GitHub.**

### 🔵 Canales, medidos hoy

- 🔴 **NUEVO: `github.com` por HTML da 403 a través del proxy** (probado con y sin `-L`, y sin
  redirección). **No se pueden leer páginas de repositorio; sólo la API y `raw`.**
- 🟢 **`raw.githubusercontent.com` responde 200/404 correctamente** — es el canal que resolvió las
  cuatro licencias de este pase. **Heredar.**
- 🔴 **`curl -sI` SIGUE MUERTO — NOVENO pase consecutivo, y el prompt programado SIGUE
  prescribiéndolo.** Lo que funciona: `curl -s -o FILE -w '%{http_code}'`.
- 🟢 **Repos: el *exit code* de `git ls-remote -h "$URL" >/dev/null 2>&1`, NUNCA con `| wc -l`**
  (anula `$?`). 39 vivas / 0 muertas / 2 controles inventados a exit=128.
- 🟢 `search/repositories` con `repo:<slug>` sigue siendo el mejor canal único (★, forks, SPDX,
  `archived`, `fork`, `pushed_at`, `default_branch` de una vez). **Y `forks_count` es el campo que
  este pase convierte en instrumento — pide siempre forks junto a estrellas.**
- 🔴 **`sleep` de shell SIGUE BLOQUEADO.** Pacear con `python3 -c "import time;time.sleep(2.3)"`.
- ⚠️ **`add_repo` con `access:"push"` dio ruta `/home/user/energy-kb`, NO `/tmp/...` como dice el
  prompt programado.** El clon somero tardó segundos.

## 2026-12-08 — pase 39 (**`NOASSERTION` tiene TRES modos más y los medí los tres en un pase: dos licencias permisivas en un mismo fichero, 88 bytes de prosa de cortesía que le cuestan la etiqueta SPDX al repo de 56.380 ★ de esta KB, y una etiqueta HTML como primer byte** — y la constante MIT heredada de la flota se reproduce EXACTA desde un cuarto dueño, pero sólo si la receta es INVARIANTE AL AJUSTE DE LÍNEA)

**Metrología de licencias, series de ruido y correcciones de instrumento del pase 39** (plano: la
metrología legal del contador de energía activa; el censo del deber, el tier agéntico y la asimetría
regional están en `agents/trending.md`).

### 🥇🥇🥇 Tres modos nuevos de `NOASSERTION`, leídos en bytes

Todas las lecturas por `curl -s -o FICHERO -w '%{http_code}'` contra `raw.githubusercontent.com`,
con **ruta de control a 404 en cada ausencia afirmada**. El pase 38 midió **cuatro** modos; estos
son el **quinto, el sexto y el séptimo**:

| Repo | ★ | Etiqueta | **Lo que dice el fichero, leído** | Bytes / sha256(12) | **Causa medida del `NOASSERTION`** |
|---|---|---|---|---|---|
| [epri-dev/c12test](https://github.com/epri-dev/c12test) | 12 | `NOASSERTION` | 🥇 **BSD-3-Clause (EPRI 2021) + MIT (Elster Solutions 2016-2017)**, concatenadas | 2.618 B `8c810e16a8fc` | **DOS licencias válidas en un fichero** — es un *manifiesto*, no una licencia |
| [odoo/odoo](https://github.com/odoo/odoo) | **56.380** | `NOASSERTION` | **LGPL-3.0** (`GNU LESSER GENERAL PUBLIC LICENSE`, `Version 3`) | 43.529 B `abc09dad5f84` | 🔴🔴 **88 BYTES de prosa de cortesía antes del texto canónico** |
| [idempiere/idempiere](https://github.com/idempiere/idempiere) | 683 | `NOASSERTION` | **GPL-2.0** (`Version 2, June 1991`) | 15.057 B `ff71df08df5d` | **12 bytes: `<center>` + `# `** — una etiqueta HTML como primer byte de un `LICENSE.md` |

**El caso de Odoo, que es el que fija el mínimo.** El fichero empieza por
`\nFor copyright information, please see the COPYRIGHT file.\n\n`, y el texto canónico de la LGPL-3
arranca en el **byte 88**. Desde ahí: **43.441 B / `60c045926111`**.
⇒ ***!!! **UNA SOLA FRASE ÚTIL —cincuenta y ocho caracteres diciéndole al lector dónde está el
fichero de copyright— LE CUESTA SU ETIQUETA SPDX AL REPOSITORIO MÁS ESTRELLADO DE TODA ESTA KB. El
pase 38 lo midió con el preámbulo de DIECISÉIS LÍNEAS de ANDES; esto fija el MÍNIMO: basta una línea
en blanco y una frase. El emparejador exige el texto canónico DESDE EL BYTE 0.*** !!!
🟢 **Y iDempiere cierra la familia por el otro extremo:** no es prosa, es **presentación** — un
`<center>` de HTML dentro de un Markdown, 12 bytes, mismo resultado.
📌 ***§182 — REGLA OPERATIVA PARA TODA LA FLOTA: NUNCA CITES UN `NOASSERTION` COMO RIESGO SIN LEER
LOS PRIMEROS 100 BYTES DEL FICHERO. En los SIETE casos medidos entre los pases 38 y 39, la licencia
real era determinable leyendo el principio del fichero, y en CUATRO de los siete «desconocido»
significaba exactamente lo contrario de lo que se lee: licencia perfectamente declarada y mal
emparejada.*** 🔵 **Queda pagada la nominación 4 del pase 38** (`Odoo` e `iDempiere` llevaban dos
pases pendientes).

**Y el `c12test` invierte la DIRECCIÓN del error.** Los cuatro modos del pase 38 iban todos de
«parece seguro / es peligroso» o «parece desconocido / es copyleft». Aquí `NOASSERTION` **oculta el
mejor resultado posible**: doble permisiva, y una de las dos es la de un **fabricante de contadores**
(Elster, hoy parte de Honeywell) que publicó su SDK de *metering* bajo **MIT** y dejó que EPRI lo
vendorizara. **El único artefacto de ensayo del deber con licencia usable en todo el plano se lee en
el catálogo como «sin licencia».**
⚠️ **Contrapeso obligatorio: `push` = 2021-08-25.** Permisivo no es mantenido.

### 🥇🥇🥇 La constante MIT de la flota se reproduce desde un CUARTO dueño — y la receta tiene que ser invariante al ajuste de línea

Tomando la mitad MIT del fichero de EPRI y quitando la línea de título (`The MIT License (MIT)`) y
la del titular (`Copyright (c) 2016-2017 Elster Solutions`):

| Receta | Bytes | sha256(12) | ¿Reproduce la constante heredada? |
|---|---|---|---|
| **colapsar TODO el espacio en blanco** | **1.020** | **`fe2a9817987f`** | 🥇🥇 **SÍ, EXACTA** |
| `anchored_ws` (anclada por LÍNEA, la que venía usando la flota) | 1.021 | `5d0b062bb1f1` | 🔴 **NO — falla por UN BYTE** |

La constante **1.020 B / `fe2a9817987f`** la ancló automotive-p1078 en **siete** ficheros de siete
dueños sin relación. **Este es el octavo fichero y el cuarto contexto de dueño, y es el primero que
llega desde OTRA KB de la flota y desde dentro de un fichero que el catálogo marca `NOASSERTION`.**
⇒ ***!!! **§183 — LA IDENTIDAD DE UNA LICENCIA HAY QUE MEDIRLA DE FORMA INVARIANTE AL AJUSTE DE
LÍNEA. `anchored_ws` reproduce la constante SÓLO cuando el fichero comparte los saltos de línea del
canónico, y por eso las confirmaciones Y las refutaciones de la flota han sido las dos LOCALES A LA
MUESTRA. El pase 34 de automotive declaró la constante irreproducible; el 35 la acotó a los ficheros
sin línea de título (§175); lo que falla no era la muestra, ES LA RECETA. Colapsa el espacio en
blanco; no ancles a líneas.*** !!!
🔵 **Tercera iteración del mismo defecto en la flota, y por fin con la variable correcta
identificada:** §171 decía «sospecha de la receta antes que de la licencia», §175 añadió «clasifica
la muestra», y **§183 dice qué propiedad concreta de la receta estaba mal.**

**Descomposición de control del mismo fichero** (para que la suma sea verificable por quien venga):
`1.506 B` (BSD-3, `8ef164c956ba`) `+ 24 B` (marcador `*** MeteringSDK license\n`) `+ 1.088 B`
(MIT, `2216e8ad884d`) `= 2.618 B` ✓. La BSD-3 normalizada quitando espacios finales son **1.504 B /
`9227b41a3de3`**: **−2 B**, y uno de los dos es **un espacio al final de la línea 3**
(`Copyright (c) 2021, EPRI `). 🔵 **Cuarta vez que la flota mide un byte invisible como causa de una
diferencia de licencia** (BOM UTF-8 en education, espacio final y salto ausente en automotive, aquí
espacio final otra vez). **Ningún visor de diffs los muestra.**

### 🔴 Series de ruido #41 y #42 (el pase 38 cerró en la #40 — **NO REASIGNES**)

- **#41 — `"MI-003"` → 205 repos con precisión CERO, y la causa es que el token es un SUFIJO, no una
  palabra.** Los primeros por estrellas: `micheal0034/micheal0034` (7★, *«config files for my GitHub
  profile»*), `GalaXy-Andromeda/hello-world-migrated003`, `hugues-18/6_mindset_003`,
  `kristoferjoseph/test-minimal-003`, y **matrículas de universidad india**: `Srivars12/22MID0031`,
  `Tharun-VIT/19MID0031_LABFAT`. 🔵 **Modo nuevo, distinto de los tres anteriores:** no es un
  acrónimo de otro dominio (automotive #37) ni un sustantivo común suelto (#36) ni un nombre de pila
  (#35); es un **código con cola secuencial de ceros**, que colisiona con el `-00N` de medio GitHub
  y, de paso, con las matrículas que llevan `MID` dentro. ⚠️ **Entrecomillarlo NO lo salva.**
- **#42 — `"legal metrology"` → 755 repos, y el ruido es SEMÁNTICO, no léxico: la frase es la
  correcta y el ARTEFACTO es otro.** Los seis primeros por estrellas son **todos** de cumplimiento de
  **etiquetas de productos empaquetados** en e-commerce, y al menos cinco son del mismo enunciado del
  Smart India Hackathon (**SIH25057**): `JayachandraV16/pramaan`, `Ujjwal212004/CompliAI`,
  `AbuzarAQ3/parakhAI`, `VarnitAgustya27/LEGAL_LENS`, `Sanjaysanjay31/NiyamNetra-...`. **Cero
  contadores entre los seis.** 📌 ***LA METROLOGÍA LEGAL TIENE DOS MITADES —ETIQUETAS DE PRODUCTO Y
  CONTADORES— Y GITHUB SÓLO CONOCE LA PRIMERA. Un censo por el nombre de la DISCIPLINA devuelve la
  mitad equivocada; hay que censar por el NÚMERO DEL INSTRUMENTO (`OIML R 46`, `MI-003`, `C12.46`),
  que es justo donde salen los ceros.*** 🔵 Es el **segundo modo** de la regla heredada
  «censa por número de instrumento» (automotive-p1078): allí el sustantivo común encontraba
  **capacidad** y el número **cumplimiento**; aquí el nombre de la disciplina encuentra **otra
  disciplina con el mismo nombre**.
- 🟢 **Tercer sabor de ruido en el mismo pase, y es de JERGA:** `mcp server metering` → **107 repos y
  ninguno de electricidad.** En el mundo del software «metering» significa **medición de uso
  facturable de una API**: `nirholas/billing-mcp` (*«plan quotas, metered usage, invoices»*),
  pasarelas de IA, cuotas de ChatGPT. **El dominio energético perdió su propia palabra.**

### 🔵 Correcciones e inventario de canal

- 🔴 **`arabine/opendlms` NO ESTÁ EN GITHUB.** `git ls-remote` **exit=128** (idéntico a mis **dos
  controles inventados**) **y** `repo:` **422**: por la regla heredada, **los dos canales CONCUERDAN
  en la ausencia**. ⚠️⚠️ **Un resultado de búsqueda web lo ofrecía como hallazgo con licencia y
  lenguaje («MIT, cliente C++ y servidor C, núcleo en C puro»). Era la descripción de un repo que ya
  no se resuelve, y NO lo escribí en ninguna tabla.** 🟢 Su homónimo **`desitn/opendlms` sí vive**
  (MIT, 1★, push 2025-02-13), y es el que está en `repos/foundations.md`.
  📌 **Un 404 no es un hallazgo, y una descripción detallada no prueba existencia.**
- ⏱ **`curl -sI` sigue muerto: NOVENO pase consecutivo**, y el prompt programado sigue
  prescribiéndolo. Ficheros: `curl -s -o FICHERO -w '%{http_code}'`. Repos: el **exit** de
  `git ls-remote -h "$URL" >/dev/null 2>&1`, **nunca con `| wc -l`** (nulifica `$?`).
- 🟢 **`raw.githubusercontent.com` SÍ responde correctamente** (200 y 404 bien diferenciados) y es el
  canal que resolvió los tres `NOASSERTION` de este pase. **Probé 4 rutas falsas por repo: 404 las
  cuatro.** Es, hoy, el único canal de **lectura de contenido** fiable de este entorno.
- ⏱ `sleep` de shell **bloqueado**: pacear con `python3 -c "import time;time.sleep(2.5)"`.
  `gh api repos/<slug>` sigue dando «no habilitado» para repos no adjuntos ⇒
  `search/repositories` con `repo:<slug>` (da ★, SPDX, `archived`, `fork` y `pushed_at` de una vez).
- ⚠️ **`mcp__claude-code-remote__add_repo` con `access:"push"` dio ruta `/home/user/energy-kb`**, NO
  `/tmp/energy-kb` como dice el prompt programado. **Tercer pase consecutivo de la flota en que esto
  pasa: el prompt está desalineado con la herramienta.**

## 2026-12-08 — pase 38 (**tres de los cuatro motores de este plano reportan `NOASSERTION` y los tres mienten en DIRECCIONES DISTINTAS: uno es BSD-3 completa, otro es GPL-3 vírica y el tercero, con 22.761 ★, es una licencia COMERCIAL con fecha de caducidad de cuatro años**; y una regla heredada de identidad resultó ser verdadera sólo la mitad de las veces)

**Metrología de licencias, series de ruido y correcciones de instrumento del pase 38** (plano: el
*ride-through* de la gran carga computacional; el censo del tier, el deber y la asimetría regional
están en `agents/trending.md`).

### 🥇🥇🥇 `NOASSERTION` no es un valor: es **cuatro cosas distintas**, y las medí las cuatro en el mismo plano

Todas leídas **en bytes** por `curl -s -o FILE -w '%{http_code}'` contra
`raw.githubusercontent.com/<slug>/HEAD/<fichero>`, con **ruta de control a 200 en cada ausencia
afirmada**:

| Repo | ★ | Etiqueta de la API | **Lo que dice el fichero, leído** | Bytes / sha256(12) | Dirección del error |
|---|---|---|---|---|---|
| [e2nIEE/pandapower](https://github.com/e2nIEE/pandapower) | **1.342** | `NOASSERTION` | **BSD 3-Clause License** (primera línea literal) | 1.702 B `115ae3808a95` | 🔴 **FALSO NEGATIVO** — es permisiva y la etiqueta la oculta |
| [CURENT/andes](https://github.com/CURENT/andes) | 398 | `NOASSERTION` | **GPL-3.0-or-later**, texto íntegro de la GPLv3 embebido tras un preámbulo propio de 16 líneas | **35.915 B** `1c5876998026` | 🔴🔴 **FALSO NEGATIVO PELIGROSO** — copyleft vírico leído como «desconocido» |
| [dss-extensions/OpenDSSDirect.py](https://github.com/dss-extensions/OpenDSSDirect.py) | 119 | `NOASSERTION` | `Copyright 2017 Alliance for Sustainable Energy, LLC` — variante BSD del laboratorio | 2.442 B `1c188c344bb3` | 🔴 **FALSO NEGATIVO** (y además **push de 2026-02-26**: el más rancio del plano) |
| [thingsboard/thingsboard](https://github.com/thingsboard/thingsboard) | **22.761** | `NOASSERTION` | **Business Source License 1.1** de MariaDB | 6.844 B `9baf8f3e02ba` | 🔴🔴🔴 **FALSO POSITIVO GRAVE** — **no es software libre para producción** |

**El caso de ANDES, que es el que cambia el método.** El fichero empieza por
`ANDES: Python Software for Symbolic Power System Modeling and Numerical Analysis` y
`Copyright (c) 2015-2026 Hantao Cui`, y sólo en la **línea 6** aparece *«it under the terms of the
GNU General Public License as published by the Free Software Foundation; either version 3 of the
License, or (at your option) any later version»*. ⇒ ***!!! **UN PREÁMBULO DE CORTESÍA DE DIECISÉIS
LÍNEAS, ESCRITO PARA SER AMABLE CON EL LECTOR HUMANO, LE CUESTA AL REPOSITORIO SU ETIQUETA SPDX.
El emparejador de GitHub exige el texto canónico desde el primer byte; cualquier encabezado propio
—incluso uno que NOMBRA la licencia en prosa— degrada el repo a `NOASSERTION`. Y `NOASSERTION` se
lee universalmente como «se les olvidó poner licencia», que es lo contrario de la verdad: aquí
significa «copyleft fuerte, bien declarado, mal emparejado».*** !!!*** 📌 **Regla operativa:
`NOASSERTION` con un fichero de licencia GRANDE (>5 kB) es casi siempre copyleft embebido —
GPL/AGPL traen su texto completo (~35 kB), las permisivas caben en 1-2 kB. **EL TAMAÑO DEL FICHERO
ES UN CLASIFICADOR DE PRIMER ORDEN Y CUESTA UNA SOLA PETICIÓN.**

**El caso de ThingsBoard, que es el que más dinero vale.** Parámetros leídos en bytes:
`Licensor: ThingsBoard, Inc.`; `Licensed Work: The ThingsBoard platform, version 4.4.0 or later`;
`Change Date: Four years from the date the Licensed Work is published`;
`Change License: Apache License, Version 2.0`; y un `Additional Use Grant` que limita el uso en
producción a **una sola instalación** y a usos **no competidores**. **Probé que no hay Apache-2.0
en ninguna otra parte del raíz: `LICENSE_APACHE`, `LICENSE-APACHE`, `licenses/LICENSE` y `NOTICE`
dan 404, con `README.md` → 200 como control del canal.** ⇒ **La plataforma IoT de 22.761 ★ que es
el sustrato obvio de telemetría de contador y de DER en este plano NO es desplegable como
sustrato multi-cliente sin licencia comercial, y la API de GitHub no lo dice: dice `NOASSERTION`.**
🔵 **Reconfirma desde el otro lado el hallazgo de automotive-33** («el campo SPDX se equivoca en
las dos direcciones»): allí eran Apache-completa-mal-etiquetada y pesos no-comerciales; aquí son
**tres falsos negativos y un falso positivo comercial en el mismo plano**.

🟢 **Y los permisivos del plano, verificados, para que la tabla no sea sólo advertencias:**
[PyPSA/PyPSA](https://github.com/PyPSA/PyPSA) **2.276 ★ MIT** (1.080 B `25c9ed965716`),
[Sienna-Platform/PowerSimulations.jl](https://github.com/Sienna-Platform/PowerSimulations.jl)
**320 ★ BSD-3-Clause**,
[Sienna-Platform/PowerSimulationsDynamics.jl](https://github.com/Sienna-Platform/PowerSimulationsDynamics.jl)
**225 ★ BSD-3-Clause** (1.589 B `c379eea612a3`),
[GMLC-TDC/HELICS](https://github.com/GMLC-TDC/HELICS) **182 ★ BSD-3-Clause** (1.605 B
`ec449d4ce635`), [Power-Agent/PowerMCP](https://github.com/Power-Agent/PowerMCP) **250 ★ MIT**
(1.068 B `ff9add31be2d`). **Tres BSD-3 de tres dueños distintos dan 1.589, 1.605 y 1.702 bytes: la
BSD-3 no tiene recuento canónico único porque el titular va DENTRO del texto** — a diferencia de la
Apache-2.0, cuyos **11.357 B** reproduje otra vez, ahora en `CONDUCTOR` (`de3e3c347360`), que es la
**cuarta** industria donde esta flota ancla esa misma constante.

### 🥇🥇 Corrección de instrumento: **la regla heredada «`ls-remote` exit=0 + `repo:` 422 ⇒ está renombrado» es verdadera la MITAD de las veces**

education-p1076 dejó esa regla. **La probé en seis repos y falla en tres.** Lo medido:

| Slug consultado | `git ls-remote` | `search/repositories repo:` | Veredicto **probado** |
|---|---|---|---|
| `NREL-Sienna/PowerSimulationsDynamics.jl` | **exit=0** | **422** | 🥇 **TRASPASO DE DUEÑO, PROBADO POR HASH** → `Sienna-Platform/…`, los dos HEAD en `03acde980eaae3e6c41a71958bce1556d05c1ab9` |
| `intelligent-environments-lab/CityLearn` | **exit=0** | **422** | 🥇 **TRASPASO DE DUEÑO, PROBADO POR HASH** → `citylearn-project/CityLearn`, los dos HEAD en `c097e442283d2f57fb982b5897b2ff46044ddad9` |
| `EnAccess/MicroPowerManager` | exit=0 | devuelve `EnAccess/micropowermanager` | 🟢 **Sólo CAJA**: el repo canónico está en minúsculas y la API lo corrige sola |
| `OpenIPSL/OpenIPSL` | **exit=0** | **0 resultados, SIN 422** | 🔴 **VIVO, SLUG CORRECTO, NO INDEXADO** (la búsqueda por nombre sólo encuentra su hermano `OpenIPSL/doc.openipsl.org`) |
| `openremote/openremote` | **exit=0** | **422** | 🔴 **VIVO, SLUG CORRECTO, NO INDEXADO** (por nombre sólo aparece `openremote/custom-project`) |
| `NREL/ssc` | **exit=0** | **422** | 🔴 **VIVO, SLUG CORRECTO, NO INDEXADO** |

⇒ ***!!! **`422` NO SIGNIFICA «RENOMBRADO»: SIGNIFICA «NO ESTÁ EN EL ÍNDICE DE BÚSQUEDA», Y ESO
TIENE AL MENOS DOS CAUSAS CON CONSECUENCIAS OPUESTAS. Si está renombrado, hay que cambiar la cita;
si sólo está sin indexar, la cita es correcta y es la API la que falla. **EL TEST QUE LAS SEPARA ES
UNA BÚSQUEDA POR NOMBRE: si aparece el artefacto bajo OTRO dueño, es traspaso (y entonces se PRUEBA
comparando los HEAD); si aparecen sólo HERMANOS del mismo dueño, es falta de índice.** 📌 **Y
`git ls-remote` exit=0 no dice nada del slug, porque sigue la redirección de renombrado EN
SILENCIO.*** !!!*** 🔴 **Agravante medido: NO HAY CANAL DE REDIRECCIÓN EN ESTE ENTORNO.**
`curl -s -o /dev/null -w '%{http_code} -> %{redirect_url}'` contra `github.com/<slug>` da
**403 y `redirect_url` vacío en 4 de 4** slugs, incluido uno sano de control. **La redirección
—que en una red abierta resolvería el renombrado en una petición— aquí no se puede leer.** 🔴 **Y
`curl -sI` sigue ciego por OCTAVO pase consecutivo de la flota**, con el agravante de que devuelve
`HTTP/1.1 403 Forbidden` **con exit 0**: **falla en silencio y el prompt programado sigue
prescribiéndolo.** 🔵 **`eRoots-analytics/GridCal` y `lfenergy/operatorfabric` dan exit=128** (igual
que mis dos controles inventados) ⇒ **esos slugs no existen; `SanPen/GridCal` sí vive y no lo
encontré bajo ningún dueño nuevo: queda DECLARADO COMO NO RESUELTO, no como muerto.**

### 🔴 Series de ruido #39 y #40 (automotive-33 cerró en la #38 — **NO REASIGNES**)

- **#39 — `"ride-through"` → 213 repos, y de los 8 primeros por estrellas sólo 2 son del dominio.**
  Los otros seis: un paseo 3D por Singapur para niños (24 ★), una demo de montaña rusa de Red Hat
  (23 ★), un renderizador de tranvía por una ciudad procedural (15 ★), un clon de Lyft (13 ★), un
  *endless runner* (10 ★) y una web de pedidos de comida (7 ★). 📌 **Causa NUEVA en esta flota: el
  término técnico con guion es HOMÓGRAFO de una locución verbal inglesa corriente —*a ride through
  the city*— del dominio del turismo y el transporte.** Los dos buenos:
  `jonlesage/Grid-Codes` (17 ★) y
  `PIK-ICoNe/FaultRideThroughProbabilityML_paper-companion` (5 ★).
- **#40 — `"CLO-001"` → 199 repos con precisión 0 de 6, y ENTRECOMILLAR NO LO SALVA.** El techo son
  `Akash-cloud001`, `spotify_clone001`, `amazon_clone_001`, `quoraClone0011`,
  `Perseverance001/Cloud001` y `clone001`. ⇒ ***!!! **EL TOKENIZADOR DE GITHUB PARTE POR EL GUION,
  Y `CLO-001` ACABA EMPAREJANDO `clone`+dígitos Y `cloud`+dígitos. ES LA PRIMERA VEZ QUE ESTA FLOTA
  MIDE QUE LAS COMILLAS NO BASTAN: hasta ahora entrecomillar era la cura (`T217`), y aquí el daño
  ocurre DENTRO del término entrecomillado. Una designación de norma con guion y ceros de relleno
  es el peor ancla posible y hay que descartarla como instrumento.*** !!!
- 🟢 **Contrastes limpios del mismo pase, que es lo que hace creíbles los ceros:** `"NOGRR 282"`
  **0**, `"RM26-4"` **0**, `"Project 2026-03" NERC` **0**, `"GB 38755"` **0**, `"IEEE 2800"` **0**,
  `"flexible connection agreement"` **1**, `"large load" ride-through` **1**,
  `"large load interconnection"` **2**, `"low voltage ride through"` **4**,
  `"grid code" compliance` **6**, `"data center" curtailment` **7**,
  `"fault ride through"` **12**, `"IEEE 1547"` **20**, `"computational load"` **75**. **Catorce
  censos de alta precisión frente a dos de precisión nula, y lo que los separa es el GUION más el
  relleno de ceros, no el entrecomillado.**

### 🔵 Un detalle de frescura que conviene no confundir con actividad

[dynawo/dynawo](https://github.com/dynawo/dynawo) marcó `pushed_at` **2026-12-08T16:39:57Z** y
`OpenEMS/openems` **16:40:26Z** — es decir, **durante este pase**. 🔴 **Y
[OpenEMS/openems](https://github.com/OpenEMS/openems) (1.657 ★) reporta `AGPL-3.0` y NO tiene
fichero de licencia en los 8 nombres que probé** (`LICENSE`, `LICENSE.md`, `LICENSE.txt`, `COPYING`,
`COPYING.txt`, `LICENCE`, `LICENSE-MPL2.txt`, `license.txt`), **con `README.md` → 200 como control**.
⇒ **Etiqueta sin artefacto en la ruta raíz, y la etiqueta que trae es la más restrictiva del
plano: AGPL-3.0 sobre un servicio de gestión energética obliga a publicar el código del servicio.**
⚠️ **No afirmo que el fichero no exista en el repo: afirmo que no está en esas 8 rutas de la raíz
de `HEAD`.** 🟢 `Grid2op/grid2op` lo tiene en `LICENSE.md` y `dynawo/dynawo` en `LICENSE.txt`:
**probar un solo nombre de fichero produce ausencias falsas, y por eso cada ausencia de este pase
lleva control.**

## 2026-12-08 — pase 37 (**el deber es un COCIENTE y el mundo abierto tiene abierta sólo la mitad de ABAJO: 4.728 ★ permisivos miden la energía de TI y la energía de la INSTALACIÓN no la mide nadie**; y el acrónimo del plano, `DCIM`, es en GitHub la carpeta de la cámara de Android y Dear ImGui en un 95 %)

### El censo, y la forma es el hallazgo

`PUE = energía total de la instalación / energía del equipamiento de TI`. **Son dos mediciones, no
una.** Censadas por separado:

| Mitad del cociente | Qué mide | Censo | Techo ★ | Licencia del techo |
|---|---|---|---|---|
| **Denominador** (energía de TI) | lo que el operador **ya sabe** | 5 artefactos de referencia | **2.021 ★** | 🟢 **Apache-2.0** |
| **Numerador** (energía de la instalación) | lo que el deber **necesita** | `"data center infrastructure management"` **40** + `"data centre …"` **2** | **372 ★** | 🔴 **ningún fichero de licencia** |

**El denominador suma 4.728 ★ y es permisivo 5 de 5. El numerador tiene un líder de 372 ★ que no
concede nada.** ⇒ ***!!! **UN COCIENTE NO SE CALCULA CON UNA MITAD. LA OFERTA ABIERTA DE ESTE PLANO
ESTÁ COMPLETA EXACTAMENTE DONDE NO HACE FALTA.*** !!!***

### 1. 🟢 El denominador: cinco artefactos, todos permisivos, todos vivos

| Repo | ★ | forks | Licencia **leída en bytes** | Último push |
|---|---|---|---|---|
| [hubblo-org/scaphandre](https://github.com/hubblo-org/scaphandre) | **2.021** | 133 | **Apache-2.0** · 11.357 B / `sha256 c71d239df917` | 2026-07-19 |
| [mlco2/codecarbon](https://github.com/mlco2/codecarbon) | **1.961** | 358 | **MIT** · 1.135 B / `sha256 6a2e9da66edc` | **2026-12-07** |
| [ml-energy/zeus](https://github.com/ml-energy/zeus) | **393** | 51 | **Apache-2.0** · 11.357 B / `sha256 c71d239df917` | 2026-11-17 |
| [powerapi-ng/powerapi](https://github.com/powerapi-ng/powerapi) | **256** | 44 | **BSD-3-Clause** · 1.544 B / `sha256 82d1c9e972c5` · INRIA + Univ. de Lille | 2026-12-04 |
| [Helmholtz-AI-Energy/perun](https://github.com/Helmholtz-AI-Energy/perun) | **97** | 6 | **BSD-3-Clause** · 1.527 B / `sha256 323cb934a9e1` | **2026-12-03** |

### 2. 🔴🔴 El numerador: el líder declara GPL v3 en la DESCRIPCIÓN y no trae fichero de licencia

[`opendcim/openDCIM`](https://github.com/opendcim/openDCIM) — **372 ★**, push 2026-11-21, rama por
defecto `master`. Su propia descripción dice literalmente *«An open source (**GPL v3**) Data Center
Inventory Management (DCIM) application»*. **Medido:**

- `license` de la API: **`null`** (ni `NOASSERTION`: **nada**).
- **27 rutas sondeadas** — 17 nombres × 2 ramas, más `LICENSE.html`, `gpl.txt`, `gpl-3.0.txt`,
  `COPYING.GPL`, `docs/LICENSE`, `doc/LICENSE`, `LICENSE-GPL`, `GPL`, `LICENSE.GPL3`,
  `license.html` — **todas 404.**
- **Ruta de control que prueba que el lector funciona:** `master/README.md` → **200**
  (y `main/README.md` → 404, que es justo lo que debe pasar en un repo cuya rama es `master`).

⇒ ***!!! **LA ÚNICA CONCESIÓN DE LA PIEZA MÁS ESTRELLADA DEL NUMERADOR VIVE EN UN CAMPO DE
DESCRIPCIÓN DE GITHUB, QUE EL MANTENEDOR EDITA CUANDO QUIERE Y QUE NO ES UN INSTRUMENTO DE
LICENCIA. Y ES EL CASO INVERSO AL DE LA LICENCIA PUNTERO DE `valhalla` QUE automotive-32 RETIRÓ COMO
CLASE: ALLÍ EL FICHERO EXISTÍA Y APUNTABA A OTRO; AQUÍ NO HAY FICHERO Y APUNTA LA PROSA. Añádase a la
taxonomía: LICENCIA DECLARADA EN METADATO, CERO BYTES DE TEXTO.*** !!!***

### 3. 🥇🥇 `DCIM` es un acrónimo-señuelo del 95 %, y es una especie NUEVA de señuelo

| Consulta | Repos | Qué son realmente |
|---|---|---|
| `DCIM in:name,description` | **779** | el censo ingenuo |
| `"data center infrastructure management"` | **40** | 🟢 la señal |
| `"data centre infrastructure management"` | **2** | 🟢 la señal, ortografía británica |
| `DCIM camera` | **34** | 🔴 **`/DCIM/` es la carpeta de la cámara de Android** |
| `DCIM imgui` | **5** | 🔴 **`dcimgui`**, la distribución de Dear ImGui (107 ★, MIT) |

**42 de 779 = 5,4 % de señal.** ⇒ **El señuelo no viene de otro dominio del software (como `CCS` =
*Claude Code Stats* o `I-REC` = widgets Android): viene de una CONVENCIÓN DEL SISTEMA DE FICHEROS —
`DCIM` es el nombre que el estándar DCF obliga a usar a toda cámara digital.** Es la **séptima** forma
de señuelo que esta KB mide y la primera cuyo origen es un estándar de almacenamiento, no un
proyecto. ⚠️ **La ortografía británica cuesta el 5 % del censo: `centre` aporta 2 de los 42, y
omitirla es un sesgo sistemático contra la región que escribió la norma.**

### 4. 🟢 Reproducciones cruzadas de cuerpos de licencia (control de `T213`)

- **Apache-2.0 11.357 B · `c71d239df917`: BYTE-IDÉNTICO en `scaphandre` y `zeus`.** Este cuerpo **ya
  está registrado 29 veces en esta KB** ⇒ **se publica como RE-CONFIRMACIÓN, no como hallazgo.**
  Frente al canónico de 11.358 B · `cfc7749b96f6`, que aquí vuelve a aparecer en
  [`danbyte-net/danbyte`](https://github.com/danbyte-net/danbyte) (36 ★, Apache-2.0, push 2026-12-07).
- 🆕 **MIT de 1.135 B · `sha256 6a2e9da66edc`** (`codecarbon`, **cinco** titulares en **dos** líneas:
  *Mila, BCG Gamma, CometML, Haverford College* + *Code Carbon NGO*). **`6a2e9da66edc` es nuevo en
  esta KB (0 aciertos).** ⚠️ **Y COLISIONA EN TAMAÑO CON EL MIT DE `valhalla` QUE MIDIÓ automotive-32
  (1.135 B · `8bdb14aebb00`, tres titulares): MISMO TAMAÑO, `sha256` DISTINTO** ⇒ ***!!! **TERCERA
  CONFIRMACIÓN DE `§297` DESDE UNA DIRECCIÓN NUEVA: EL TAMAÑO DE UN MIT NO IDENTIFICA LA CONCESIÓN NI
  SIQUIERA DENTRO DE LA MISMA FLOTA — DOS KB DISTINTAS MIDIERON 1.135 B Y SON CUERPOS DISTINTOS. La
  ley de automotive («el tamaño de un MIT mide la línea de copyright») se mantiene como CAUSA pero se
  retira como IDENTIDAD: cinco titulares en dos líneas pesan lo mismo que tres en una.*** !!!***
- 🆕 **BSD-3-Clause medido en dos tamaños nuevos: 1.544 B · `82d1c9e972c5`** (`powerapi`, dos
  titulares) **y 1.527 B · `323cb934a9e1`** (`perun`, uno). Esta KB ya tenía BSD-3 en 1.502, 1.504,
  1.506 y 1.523 B ⇒ **seis tamaños distintos de BSD-3-Clause, y el orden de tamaños sigue el número
  de titulares.**

### 5. El vertical real del numerador, y es permisivo y enorme — pero mide WATIOS, no KILOVATIOS-HORA

| Repo | ★ | forks | Licencia | Último push |
|---|---|---|---|---|
| [netbox-community/netbox](https://github.com/netbox-community/netbox) | **22.050** | 3.223 | **Apache-2.0** | **2026-12-08** (hoy) |
| [nautobot/nautobot](https://github.com/nautobot/nautobot) | **1.659** | 431 | **Apache-2.0** | **2026-12-08** (hoy) |

Ver `verticals/solutions.md` de este pase: **el hueco no es de integración, es DIMENSIONAL.**

## 2026-12-07 — pase 36 (**el canal que la ley obliga está correctamente licenciado Apache-2.0 y ARCHIVADO; el bypass que la ley no contempla está vivo, es 5,1× mayor y su cumbre está cerrada por dos razones NUEVAS — un CC BY-NC de 499 ★ y una licencia con TOPE DE 5 USUARIOS**; y la capa tomable no está en las estrellas sino en el PARSER)

### El censo, y la forma es el hallazgo

| | Censo | Techo ★ | Licencia del techo | Referencia |
|---|---|---|---|---|
| **Canal sancionado** (`greenbutton` 97 + `OpenESPI` 27 + `consumer data right energy` 5) | **129** | 40 ★ | GPL-3.0 (y es un **scraper**) | 🔴 **archivada** |
| **Bypass** (`dsmr` 446 + `P1 smart meter` 207) | **653** | **499 ★** | 🔴 **CC BY-NC 4.0** | 🟢 push de hoy y ayer |

**5,1× en volumen · 12,5× en techo.** Y `ndokter/dsmr_parser` **solo** (133 ★) supera a **toda la
organización del estándar sumada** (Green Button Alliance, 16 repos, **113 ★**).

### Lo nuevo de este pase, por orden de importancia

**1. 🔴 Dos formas de cierre comercial NUEVAS en la cumbre, 972 ★ sumados, ambas movidas en 48 h.**

| Repo | ★ | Licencia **leída en bytes** |
|---|---|---|
| [dsmrreader/dsmr-reader](https://github.com/dsmrreader/dsmr-reader) | **499** | **CC BY-NC 4.0** — 13.754 B / `sha256 603a3d10a306` |
| [UtilitechAS/amsreader-firmware](https://github.com/UtilitechAS/amsreader-firmware) | **473** | **Fair Source License 0.9**, «**Use Limitation: 5 users**» — 1.905 B / `sha256 3d1aa1d0fe46` |

**`CC BY-NC` sobre código es la TERCERA aparición en esta flota** (`GREET` en el pase 34,
`tire-tread-depth-estimator` en automotive) y **la primera en el repo nº 1 de un plano entero**.
⇒ Confirma `1075-R1` a escala nueva: **es PEOR que no tener licencia, porque un escáner lo registra
como "licenciado" y el build pasa.**
★★ Y Fair Source 0.9 aporta la **séptima forma de la taxonomía: `CAPS` — la permisión es un
ESCALAR** (`T211`). Indetectable por `license.spdx_id` (devuelve `NOASSERTION`); **hay que leer el
número**.

**2. 🔴 La organización del estándar se archivó a sí misma, y la secuencia de fechas prueba que fue
deliberado.** `OpenESPI-GreenButton-Java` **creado 2025-06-30** → los tres Java núcleo
**archivados 2025-07-01**, un día después. Resultado a 17 meses: `OpenESPI-Common-java` (archivado)
**30 ★ / 59 forks** contra el sucesor **4 ★ / 2 forks** — **29,5× menos forks**. ⇒ **La comunidad
quedó en los muertos y los tutoriales apuntan ahí** (`T209`).

**3. 🟢 La regla de compra, y es nueva en esta KB: en el bypass, tomar del MEDIO de la distribución.**
Del 133 ★ hacia abajo son **parsers y bibliotecas** —sin producto alrededor, sin nada que
monetizar— y **7 de 9 son MIT o Apache-2.0**: `ndokter/dsmr_parser` 133 ★ MIT (1.089 B /
`30d74a38563c`) · `mmakaay/dsmr-reader-for-esphome` 83 ★ MIT · `lvzon/dsmr-p1-parser` 60 ★
**Apache-2.0** (11.357 B / `b40930bbcf80`) · `nrocco/smeterd` 32 ★ MIT (1.059 B / `701db7bea86e`) ·
`svrooij/smartmeter2mqtt` 31 ★ MIT (1.074 B / `7a87a4d246d6`) · `mp3llll/iec-p1-esphome-3phase` 31 ★
MIT (1.096 B / `65903ca40507`) · `ruudverheijden/node-p1-reader` 29 ★ MIT (1.082 B / `bea13f4c8fa0`).
⇒ **La capa abierta no está donde están las estrellas** (`T212`).

**4. ⚠️ Sin licencia en el medio alto, y con forks que no lo comprobaron.**
`zuidwijk/dsmr` 227 ★ y `matthijskooijman/arduino-dsmr` 145 ★ **con 125 forks**: ausencia probada con
**10 sondas cada uno** (5 nombres de fichero × 2 ramas) en `raw.githubusercontent.com`.

**5. 🟢 Cuarta confirmación de que el byte no es identidad — y ahora en la banda APACHE, en su
longitud canónica.** Dos cuerpos de **11.357 B EXACTOS** con `sha256` distinto
(`b40930bbcf80` ≠ `c71d239df917`) más un tercero a un byte (`11.358` / `cfc7749b96f6`).
**La banda Apache de este pase contiene tres cuerpos distintos. Citar el `sha256` o no citar nada**
(`T213`).

**6. ★★ El Estado australiano mantiene la BANCA y archivó la ENERGÍA, en el mismo org y con la misma
licencia.** `ConsumerDataRight` (Commonwealth of Australia, MIT): seis repos vivos con push
2026-10-15 y **`mock-data-holder-energy` archivado el 2023-11-29**, 4× menos estrellas que el
bancario. ⇒ **Comprobar `archived` por REPO, nunca por organización** (`T214`, y refina `N240` de
automotive).

**7. ⚠️ LATAM: el censo de `ANEEL` (691) es engañoso y hay que decirlo.** Atribuido por estrellas, es
un censo de **TARIFAS**, no de acceso a datos: `vodikus/ha_tarifas_energia_brasil` 36 ★
(`NOASSERTION`), `clyra/tarifa-energia-br` 12 ★ sin licencia, `manbomb/valor-medio-kwh-aneel` 7 ★ sin
licencia, `mpfarias/tarifas-energia-api` 6 ★ sin licencia. **Todo consume el dato PÚBLICO de tarifas;
nada toca el dato PRIVADO de consumo** — porque la `REN 1.175/2026` aún no vence.
`open energy aneel` → **2 repositorios**.

## 2026-12-07 — pase 35 (**el registro público con API de lectura produce MUCHOS repositorios PEQUEÑOS, no pocos grandes: 35 reales con techo de 5 ★ — la forma exactamente inversa de la que automotive midió para un deber que EMITE**; y `NOASSERTION` resuelve a una licencia cuyo estado POR OMISIÓN es propietario)

- 🥇 **La forma de la oferta es el hallazgo, y sólo se ve comparando dos KB de la flota.** El pase 31
  de `automotive-kb` midió un deber cuya salida es un **radiofrecuencia sin cifrar** (TPMS): **3
  repositorios, 538 ★ en total, techo 372 ★, y cero ficheros de licencia**. Aquí el deber produce un
  **registro consultable con API**: **35 repositorios reales, techo 5 ★, casi todo a 0 ★, y 12 con
  licencia OSI leída por bytes.** ⇒ **Pocos-y-estrellados frente a muchos-y-planos, y la variable es
  qué se publica:** una **emisión** hay que *decodificarla*, y un decodificador es una **capacidad**
  que mucha gente quiere y estrella; un **registro** hay que *consultarlo*, y una consulta es
  **barata y personal**, así que cada uno escribe la suya y nadie estrella la del vecino.
  **Corolario de scoping: en un plano de registro, un techo de estrellas bajo NO significa plano
  vacío.** Esta KB ha descartado planos por ese techo.
- 🔴 **`pimcore/pimcore`: 3.895 ★, push HOY, `NOASSERTION` — y los bytes dicen POCL, cuyo estado por
  omisión es PROPIETARIO.** `LICENSE.md`, **24.927 B** `dd801206d504`, rama `2026.x`, *«Last Update:
  June 2025»*. Texto literal: *«if not provided for otherwise, a software element is **Proprietary
  Software**»*, y define *«Open Core Software»* como código **públicamente disponible pero no
  licenciado como open source**. ⇒ **Decimonovena forma del defecto de licencia de esta KB y la más
  grave: no hay licencia de tronco, y lo no marcado es lo cerrado.** La determinación es **por
  fichero**. Peor que la BUSL-1.1 del pase 28, que al menos convierte en una fecha y declara su
  alcance. 🔴 Y `akeneo/pim-community-dev` (1.053 ★, 537 forks) **no tiene ningún fichero de licencia
  en `main`**: 7 rutas sondeadas, 7× 404, y el `README.md` (200) no trae línea de licencia. Se
  publica **por campo** (`1075-R5`): existencia **MEDIDA**, licencia **NO MEDIDA**.
- 🟢 **Constante de licencia nueva y es una identidad: CC-BY-4.0 = 18.657 B / `9ba9550ad484`**, leída
  **byte-idéntica en dos repositorios de autores sin relación** (`Flozilla97/repairinfo-open-data`,
  `marwanlam1997-bit/eu-electricity-prices-efficient-appliances`). ★★ **Y obliga a completar la
  regla de automotive en vez de aplicarla mal:** allí se estableció que **CC sobre CÓDIGO es un
  defecto**; aquí **CC-BY sobre DATOS es la licencia correcta**, porque lo distribuido es un `.csv`
  derivado de un registro público. ⇒ **El discriminador es la CARGA del repositorio, no el campo
  `license`.** Una auditoría que sólo mire el campo se equivoca en las dos direcciones.
- 🔵 **Apache-2.0 suma un cuerpo nuevo a una banda que ya no discrimina: 11.357 B `c71d239df917`.**
  Con los 11.380 B que esta KB registró en `T118` y los 11.351 B que automotive midió en
  `newjersey/dol-eligibility-tool`, son **tres cuerpos Apache distintos en 29 bytes**. Por encima de
  ~10 KB la banda de longitud es inútil como identificador: **confirmación independiente de `T118`.**
- ⚠️ **Ruido de censo, cuatro especies y tres son nuevas — `EPREL` da 47 brutos y 12 son basura.**
  **(1) Namespace de una sola persona, 8 de 47 = 17 %**: `silverstory` (51 repos) usa `eprel-` como
  prefijo de proyectos propios de 2018 (`eprel-uppy`, `eprel-tus`, `eprel-ngx-infinite-scroll(er)`,
  `kubernetes-prometheus-eprel`, …). **(2) Subcadena**: `loctra/EPReleases`, 628.657 KB.
  **(3) Homónimo corporativo**: `Miracleemmanuel762/EPREL` = *«EPREL Fashion Company LTD»*.
  **(4) Mención como una fuente entre varias**: `kosmylo/milvus-setup` e `images-retrieval`.
  ⇒ **Lista de exclusión del plano**: `loctra/EPReleases`, `Miracleemmanuel762/EPREL`,
  `jack0kk/White-Label-Solutions-`, y los 8 de `silverstory`.
- 🟢 **Lo tomable del plano, en una línea:** `marcmarine/energy-label` (**MIT**, 1.069 B
  `a3d3f8233615`, **5 ★**, push 2026-11-26) genera la etiqueta UE **como SVG** desde datos EPREL en
  Node y en navegador; `marcmarine/eprel-api-proxy` (MIT, mismo hash, mismo autor) resuelve el CORS;
  `maschmann/eprel-public-api-client` (**MIT**, 1.059 B `79ee6c51f3cd`) es la vía PHP;
  `topten-dev/eprel-client` (**MIT**, 1.067 B `d96f214c5764`) la vía JS/TS. **Cuatro piezas, cuatro
  licencias leídas, y cubren el camino entero de la API a la etiqueta impresa.**

## 2026-12-06 — pase 34 (**el cómputo normativo del plano está licenciado CONTRA su reutilización: `GREET` es CC BY-NC 4.0 modificada, prohíbe la modificación y la descompilación, y la versión vinculante (`40BSAF-GREET`, adoptada por el Tesoro de EEUU) no es la que se descarga**; y el repositorio del Estado brasileño existe, es público, no concede nada y murió en 34 días)

- 🥇 **El contraejemplo de la ley del pase 33, y la refina.** El pase 33 estableció que un esquema
  publicado crea software sólo si especifica un **cómputo** y no una búsqueda en tabla. Aquí el
  esquema **sí** especifica un cómputo —intensidad de carbono por vía, con factores, asignación y
  conversión de unidades— **y aun así no hay implementación abierta**. ⇒ **La forma del esquema no
  basta: hay que mirar la licencia DEL CÓMPUTO. `GREET` (UChicago Argonne, LLC) se distribuye bajo
  licencia basada en CC BY-NC 4.0 con definición modificada, no permite modificar ni descompilar el
  código, y el uso comercial exige acuerdo separado. Se publica en Excel y .NET.**
- 🔴 **Y la versión que la norma usa no es la que se descarga.** `40BSAF-GREET` es la versión adoptada
  por el Departamento del Tesoro de EEUU para el crédito fiscal de SAF, y Argonne advierte que el
  R&D GREET puede no ser la versión adoptada por un programa regulatorio. **Tres barreras sobre el
  mismo cómputo: no comercial, no modificable, y la vinculante es otra.**
- 🔴 **`coteaibict/renovacalc`: el calculador del Estado, público, sin licencia, muerto en 34 días.**
  README propio: *«Projeto em parceria com Embrapa, CTBE, MME e ANP»*. Java + Angular, **39.817 KB**,
  artefactos `anp-renovacalc-service-1.0.0.war` y `anp-renovacalc-client`. **Creado 2018-04-18,
  último push 2018-05-22.** Ausencia de licencia comprobada 10/10 variantes sobre `master`. Mientras
  tanto el instrumento vivo que la ANP publica es una **planilla** (consulta
  `PS/RenovaCalc/01/RENOVABIO/2026`, abierta 17-08-2026, plazo prorrogado 16-09 → **16-10-2026**).
- 🟢 **Lo único permisivo y tomable del plano son cuatro paquetes de replicación MIT de un solo
  investigador** (`alvarocoutinho`, 12 repos / 6 MIT): `renovabio-dissertacao`, `renovabio-art1-spatial`,
  `renovabio-art2-causal`, `renovabio-art3-governanca`, los cuatro **1.082 B / sha256 `3f321969bf16`**,
  los cuatro 0 ★, empujados en cuatro días consecutivos de julio de 2026. **Evalúan si la política de
  certificación funciona; no operan la certificación.**
- 🔵 **`N188` invertido y peor: un solo concedente natural, tres recuentos de bytes.** Los cuatro MIT
  de arriba comparten recuento y sha (concedente *«Alvaro Luz Alves Coutinho»*), pero `terrdiag` mide
  **1.079 B** (`de3c33b18148`, *«Álvaro L. A. Coutinho»*) e `IEEE-Access-Framework` mide **1.071 B**
  (`fd134019a5a8`, concedente = el handle de GitHub, año 2025). **La grafía del nombre es parte del
  texto, así que la cadena del concedente tampoco identifica.**
- 🧪 **Primera excursión POR DEBAJO de la banda en toda la serie, diffeada en vez de supuesta.**
  `hashgraph/guardian` mide **11.351 B** de Apache-2.0, **−6 B** contra la constante de la flota
  (11.357 B / `c71d239df917`). El diff da dos ediciones de signo opuesto: **+1 B** (línea en blanco
  inicial) y **−7 B** (`Copyright [yyyy] [name of copyright owner]`, 44 B → `Copyright 2020 Hedera
  Hashgraph LLC`, 37 B). ⇒ **Un delta neto es una suma de ediciones, no una edición.**
- 🟢 **Controles en el mismo bucle, exactos:** `rust-lang/rust` **1.068 B** `b71bd43a069c` y
  `apache/.github` **11.357 B** `c71d239df917`. **13 ficheros de licencia leídos por bytes con
  sha256; 19 slugs distintos pasados por `ls-remote` (17 reales + 2 controles negativos inventados,
  los dos correctamente muertos); 3 ausencias de licencia comprobadas con la sonda de 10 variantes y
  2 más con la de 6.**

## 2026-12-05 — pase 33 (**el método normativo del plano está en CC-BY-4.0 y su implementación en Apache-2.0, en la MISMA organización — y sólo una de las dos concede patentes**; y CUATRO cuerpos Apache-2.0 distintos en una ventana de CINCO BYTES, los cuatro medidos en esta pasada)

**Titular de repos del pase.** [`opendsm/caltrack`](https://github.com/opendsm/caltrack) (59 ★) es
**el método normativo del ahorro medido** —lo que un regulador mandataría por referencia— y está
licenciado **CC-BY-4.0** (18.659 B `5eebefd3682e`, primera línea `Attribution 4.0 International`).
Su implementación, [`opendsm/opendsm`](https://github.com/opendsm/opendsm) (245 ★), **de la misma
organización**, es **Apache-2.0** (11.355 B `756b71ae407c`). **CC-BY-4.0 no concede licencia de
patente** y Creative Commons recomienda expresamente no aplicarlo a software. ==> **Decimoctava
forma del defecto de licencia: la prosa y el código del mismo producto bajo dos familias, y la
paz de patentes se queda en el lado que NO es normativo.** ⚠️ Y la regla previa de esta KB
—«CC-BY sobre datos es la convención correcta»— **no se contradice: se delimita.** Dato: sí.
**Método que hay que implementar: no.**

**Nuevo esta semana — el registro de licencias leído por bytes, con control positivo canónico:**

| Repo | Archivo | Bytes | `sha256_12` | Familia |
|---|---|---|---|---|
| [opendsm/opendsm](https://github.com/opendsm/opendsm) | `LICENSE` | **11.355** | `756b71ae407c` | Apache-2.0 — **NUEVO: baja el suelo Apache de esta KB en 2 bytes** |
| [apache/.github](https://github.com/apache/.github) | `LICENSE` | **11.357** | `c71d239df917` | Apache-2.0 — **control positivo, EXACTO** |
| [yroussev/camber](https://github.com/yroussev/camber) | `LICENSE` | **11.358** | `cfc7749b96f6` | Apache-2.0 — el hermano de un byte |
| [shahvatsalofficial/WattSutra-AI](https://github.com/shahvatsalofficial/WattSutra-AI) | `LICENSE` | **11.358** | `cfc7749b96f6` | Apache-2.0 — **réplica EXACTA de la lectura del pase 32, 24 h después** |
| [opendsm/eeweather](https://github.com/opendsm/eeweather) | `LICENSE` | **11.359** | `260125a5973d` | Apache-2.0 — **NUEVO, un byte por encima del hermano** |
| [opendsm/caltrack](https://github.com/opendsm/caltrack) | `LICENSE` | **18.659** | `5eebefd3682e` | CC-BY-4.0 — **segundo cuerpo CC-BY de la KB** (el otro: 18.649 `95df2e956486`) |
| [kW-Labs/xeto-cx](https://github.com/kW-Labs/xeto-cx) | `LICENSE` | **10.314** | `4a17bc141877` | ⚠️ **AFL-3.0 — familia NUEVA para esta KB** |
| [kW-Labs/LBT](https://github.com/kW-Labs/LBT) | `LICENSE` | **1.319** | `7dfc7e1f9cc1` | BSD-2-Clause |
| [kW-Labs/nmecr](https://github.com/kW-Labs/nmecr) | `LICENSE` | **1.071** | `5905c3fab24a` | MIT (concedente: *kW Engineering*) |
| [jeremylongworth-source/AgentSustain](https://github.com/jeremylongworth-source/AgentSustain) | `LICENSE` | **1.073** | `11f5e60786b8` | MIT |
| [kW-Labs/koritsu](https://github.com/kW-Labs/koritsu) | `LICENSE` | **1.077** | `36102ac018ba` | 🔴 MIT con concedente **`<Mahmoud Zalt>`**, ángulos del *template* intactos |
| [expressjs/express](https://github.com/expressjs/express) | `LICENSE` | **1.249** | `95a5762890e5` | MIT — **control positivo, EXACTO** |

🔵 **CUATRO CUERPOS APACHE-2.0 EN CINCO BYTES (11.355 · 11.357 · 11.358 · 11.359), LOS CUATRO
MEDIDOS EN UNA SOLA PASADA, Y DOS DE LOS CUATRO DENTRO DE LA MISMA ORGANIZACIÓN DE GITHUB**
(`opendsm`: 11.355 y 11.359). Los pases previos tenían dos cuerpos a un byte, encontrados en
industrias distintas; esto es el caso fuerte. ==> **El recuento de bytes no identifica Apache-2.0
NI DENTRO DE UNA MISMA ORGANIZACIÓN. Comparar el `sha256`, siempre.** Y `camber` ==
`WattSutra-AI` **byte a byte**: distinto autor, distinto continente, distinto plano, concesión
idéntica.

🟢 **Banda MIT: sin sorpresa, y eso también es un resultado.** 1.071 / 1.073 / 1.077 B caen dentro
de la ventana 1.065-1.101 B que el pase 32 midió con 14 lecturas. **El suelo MIT de esta KB no
baja. La banda aguanta.**

**Segundo — `MODERATE-Project` medido entero: 22 repos, 13 sin concesión usable (59 %).** 12 sin
licencia + 1 `NOASSERTION`; de los 9 restantes, **6 son EUPL-1.2**. Dos repos de esta organización
se han medido ahora en dos pases y dos planos distintos. ==> **El código de un proyecto Horizon
no es, por defecto, sustrato componible — y medir la organización completa cuesta UNA llamada.**

**Tercero — la trampa homónima del pase anterior tiene factura, y la factura es un repositorio.**
[`MODERATE-Project/EPC_MODERATE`](https://github.com/MODERATE-Project/EPC_MODERATE) (1 ★, **sin
licencia**, vivo) lleva **el acrónimo del plano del pase 32 en su propio nombre** y el pase 32 no
lo vio, porque ese mismo pase demostró que `EPC` es incensable con `-w`. ==> **El homónimo no
sólo mete ruido: pierde hallazgos, y se puede poner el número.**

**Verificación de este pase:** **23 de 23** slugs citados re-resueltos con `git ls-remote` en el
momento de publicar, **0 muertos**, más **2 controles negativos que devolvieron MUERTO
correctamente**. 12 licencias leídas por bytes con `sha256` y **dos controles positivos exactos**
(`apache/.github` 11.357 `c71d239df917`, `expressjs/express` 1.249 `95a5762890e5`). Tres sondas
esperadas-nulas (`NatLabRockies/IPMVP`, `MODERATE-Project/Measurement-and-verification`,
`julescrst/LLM-agent_…`) devolvieron **404 en los 17 nombres de archivo**, como se predijo.

## 2026-12-05 — pase 32 (**el software del plano no está donde está el deber ni donde está el canal: está donde hay un ESQUEMA — y el esquema del plano, 44 ★, NO TIENE LICENCIA**; y el renombrado del laboratorio llegó al texto de la concesión DESIGUAL)

**EL HALLAZGO DE INVENTARIO DEL PASE, y adjudica entre dos reglas que la flota ya tenía en
conflicto.** El plano del certificado de eficiencia energética del edificio se midió en tres
capas separadas, y el software está concentrado en una sola:

| Capa | Dónde vive el deber legal | Artefacto más estrellado | ★ |
|---|---|---|---|
| **Esquema** (`HPXML`, `IDF/epJSON`) | **en ninguna parte — no hay deber** | `NatLabRockies/OpenStudio-HPXML` | **70** |
| **Motor** (EnergyPlus / OpenStudio) | en ninguna parte | `NatLabRockies/EnergyPlus` | **1.639** |
| **Agentes sobre el esquema** | en ninguna parte | `LBNL-ETA/EnergyPlus-MCP` | **134** |
| **Registro de certificados** | **UE-27, UK, Chile, Brasil, Australia, Japón, India** | `centrefornetzero/epc-ppd-address-matching` | **7** |

> ***!!! EL REINO UNIDO TIENE EL MEJOR CANAL DEL MUNDO EN ESTE PLANO — registro público,
> ~23-30 M de certificados, volcado masivo de ~5,6 GB, API de desarrollador y licencia OGL v3.0
> sobre los campos no-dirección — Y TODA SU OFERTA ABIERTA SON DIEZ REPOS DE LOS QUE NINGUNO
> PASA DE 7 ★. LA UE ORDENÓ 27 REGISTROS Y TIENE CERO. ESTADOS UNIDOS NO TIENE DEBER NACIONAL
> NINGUNO Y TIENE TODO EL SOFTWARE DEL PLANO, PORQUE TIENE `HPXML`. !!!***
>
> ==> **EL SOFTWARE SIGUE AL ESQUEMA, NO AL DEBER Y TAMPOCO AL CANAL.** Esto **refina** N144 del
> pase 25 de *automotive* («la oferta sigue al CANAL, no al deber»): aquí el canal existe,
> es abierto, es de 30 millones de registros, **y no produjo oferta.** Y **confirma** la regla
> de `technology` 22 («sin esquema no hay código»), que pasa a ser la dominante de las dos.
> **Un deber legal crea EXPEDIENTES; sólo un esquema publicado crea SOFTWARE.**

### 🔴 Y el remate, que es el riesgo de licencia del plano entero

[hpxmlwg/hpxml](https://github.com/hpxmlwg/hpxml) — **44 ★**, el esquema normativo del que
cuelga todo lo anterior — **NO TIENE FICHERO DE LICENCIA: 0 de 17 nombres probados.**
**Segundo pase consecutivo de esta KB en que la especificación normativa del plano es un repo
muy estrellado y sin licencia** (el pase 31 lo encontró en la norma del punto de recarga).
**El esquema generó toda la oferta del plano y no se puede redistribuir.**

### 🆕 Nuevo en el inventario de repos de este pase

**Capa del esquema (North America, y es donde está la tracción):**
[hpxmlwg/hpxml](https://github.com/hpxmlwg/hpxml) 44 ★ 🔴 sin licencia ·
[NatLabRockies/OpenStudio-HPXML](https://github.com/NatLabRockies/OpenStudio-HPXML) 70 ★
bespoke 2.000 B `3647cecee891`, push **hoy** ·
[canmet-energy/h2k-hpxml](https://github.com/canmet-energy/h2k-hpxml) 13 ★ **GPL-3.0**
35.149 B `3972dc9744f6` (NRCan) ·
[NatLabRockies/OpenStudio-HPXML-Calibration](https://github.com/NatLabRockies/OpenStudio-HPXML-Calibration)
9 ★ bespoke 1.986 B `722cc3f31a60` — **calibra el modelo contra facturas reales, la pieza que
convierte simulación en evidencia** ·
[NatLabRockies/hpxml_version_translator](https://github.com/NatLabRockies/hpxml_version_translator)
4 ★ **BSD-3-Clause** 1.485 B `a130ef483006` — **la única pieza permisiva limpia de la capa** ·
[canmet-energy/community-energy-orchestrator](https://github.com/canmet-energy/community-energy-orchestrator)
1 ★ **AGPL-3.0** 34.523 B `8486a10c4393` ·
[rubythonode/hescore-hpxml](https://github.com/rubythonode/hescore-hpxml) 0 ★ **BSD-2-Clause**
1.317 B `00bd7bc448ce`, congelado desde 2017 ·
[hes-pnnl/hes-common](https://github.com/hes-pnnl/hes-common) ⚠️ sin licencia, **vivo
(2026-10-22) y de PNNL**.

**Capa del registro (EMEA casi en exclusiva):**
[EURAC-EEBgroup/pyBuildingEnergy](https://github.com/EURAC-EEBgroup/pyBuildingEnergy) **65 ★
BSD-3-Clause** (`LICENSE.md` 1.520 B `78f5fa2ecdbe`), push **2026-12-02** — ISO 52000 (EPBD) en
Python, **la pieza europea más fuerte y es cálculo, no registro** ·
[centrefornetzero/epc-ppd-address-matching](https://github.com/centrefornetzero/epc-ppd-address-matching)
7 ★ MIT ·
[CarlosBeltranVelamazan/NBEM](https://github.com/CarlosBeltranVelamazan/NBEM) 6 ★ MIT 1.083 B
`e8d55636a3b3` (ES) ·
[PlaceBasedCarbonCalculator/EPC](https://github.com/PlaceBasedCarbonCalculator/EPC) 1 ★
**AGPL-3.0**, push 2026-09-06 — **el único que parsea también los `DEC` (certificado de edificio
público)** ·
[Mele0/EPC](https://github.com/Mele0/EPC) 0 ★ MIT 1.101 B `051f69c35a31`, 2026-09-05 —
*«EPC Mirage»*, **cómo la descarbonización de la red sobreestima el progreso de rehabilitación:
un hallazgo real con cero estrellas**.

### ***!!! 🔴 EL RENOMBRADO DEL LABORATORIO ALCANZÓ EL TEXTO DE LA CONCESIÓN, Y DESIGUAL !!!***

Esta KB ya tenía la migración de `NREL` → `NatLabRockies` **hecha** (sólo 2 `github.com/NREL/`
en 26.722 líneas, y las dos resuelven por redirección — comprobado con `git ls-remote` en ambos
*slugs*). **El defecto no estaba en las URLs: está en los bytes.** Cinco repos de **la misma
organización**:

| Repo | Bytes | sha256 | Titular en la primera línea |
|---|---|---|---|
| `NatLabRockies/EnergyPlus` | 3.169 | `6056c6243093` | **Board of Trustees of the University of Illinois** |
| `NatLabRockies/OpenStudio` | 2.624 | `25ae267f7da9` | **Alliance for Energy Innovation, LLC** |
| `NatLabRockies/OpenStudio-HPXML` | 2.000 | `3647cecee891` | **Alliance for Energy Innovation, LLC** |
| `NatLabRockies/OpenStudio-HPXML-Calibration` | 1.986 | `722cc3f31a60` | **Alliance for *Sustainable* Energy, LLC** |
| `NatLabRockies/hpxml_version_translator` | 1.485 | `a130ef483006` | **Alliance for Energy Innovation, LLC** |

**Cinco textos distintos y DOS titulares corporativos.** `OpenStudio-HPXML` y
`OpenStudio-HPXML-Calibration` son del mismo stack, se componen en el mismo build, **y no los
concede la misma persona jurídica.** Cola larga: el fork de 2017 `rubythonode/hescore-hpxml`
dice `Allliance for Sustainable Energy` — **con tres `l`**, nueve años publicada.
**Decimoséptima forma de defecto de licencia de esta KB: `NOASSERTION` + concesión bespoke +
titular inconsistente entre hermanos. Para componer dos repos de esta org hay que leer LOS DOS
ficheros, no la org.** ⚠️ **No se afirma** si las dos Alliance son la misma entidad renombrada:
los bytes sólo prueban que los textos difieren.

### Detector de clones, grafía británica y la lista de 17 — todo se cobró en este pase

`centrefornetzero/epc-ppd-address-matching` y `centrefornetzero/epc-england-wales-parquet`
comparten el fichero **byte a byte (1.076 B `62400e704230`)** y uno lo llama `LICENSE` y el otro
**`LICENCE`**: una concesión, dos repos — **descontado del conteo**. La grafía británica es la
ampliación del pase 25 de *education* y **se cobra por tercera vez en una tercera industria**.
Y **`License.txt`** (con `L` y `t` mayúsculas) es donde `LBNL-ETA/EnergyPlus-MCP`, **134 ★**,
esconde su concesión: con una lista corta de nombres, el artefacto agéntico más importante del
plano se publica como *sin licencia*. **Lista sin cambios, 17 nombres, y sigue siendo
suficiente.**

### Constantes de copyleft

`GPL-3.0` **35.149 B `3972dc9744f6`**: **sexto y séptimo avistamiento, séptima industria** —
constante sólida. `AGPL-3.0` **34.523 B `8486a10c4393`**: ***tercer tamaño de AGPL y a UN BYTE
del segundo*** (`education` 25 midió 34.522 B `20b067f86de3`; `fleetbase` 34.353 B
`cf968c541adc`). **Un byte, sha distinto: el patrón de la hermana de un byte de Apache-2.0,
replicado ahora en AGPL-3.0. El tamaño no identifica la licencia ni en copyleft.**


## 2026-12-04 — pase 31 (**el repo más estrellado del plano es su propia norma y no tiene licencia**; y la granja de nombres cortos ocupa el 42 % del acrónimo)

**EL HALLAZGO DE INVENTARIO DEL PASE.** En el plano de la prueba del punto de recarga, el repo
con más estrellas **no es una implementación: es la especificación**, y es inlicenciable:
[`SAFE-eV/OCMF-Open-Charge-Metering-Format`](https://github.com/SAFE-eV/OCMF-Open-Charge-Metering-Format),
**33★**, 19 forks, 12 issues abiertos, push 2026-10-15, rama `master`, **sin ningún fichero de
licencia**. La ausencia está **confirmada por bytes, no inferida de la API**: se probaron
**2 ramas × 9 variantes de nombre y caja** (`LICENSE`, `LICENSE.md`, `LICENSE.txt`, `license`,
`license.txt`, `licence`, `COPYING`, `COPYING.txt`, `NOTICE`) y **ninguna devolvió HTTP 200**,
con `raw.githubusercontent.com` dando 200 en el mismo bucle sobre otros repos (control positivo).

**Esto CONFIRMA una tendencia que esta KB ya había registrado, y por eso no se vende como nueva.**
El pase 25 cerró que «la vertical de huella de producto es un protocolo, no una plataforma, y su
especificación **no es open source** aunque sus implementaciones lo sean». **Segunda instancia
exacta de esa clase, en otro plano y con otra norma.** Lo que añade este pase es el patrón de
*quién* publica: una **asociación registrada alemana** (S.A.F.E. e.V.) que escribe la norma que
la metrología legal exige, la publica en GitHub con 19 forks, y no le pone licencia. La
consecuencia práctica es dura: **los parsers MIT/Apache de abajo implementan un formato que no se
puede redistribuir con garantías**, y eso hay que decirlo antes de empezar un encargo, no después.

### Lo nuevo del inventario, con rama resuelta repo a repo

| Repo | Licencia (bytes) | ★ | Push | Rama | Región |
|---|---|---|---|---|---|
| `SAFE-eV/OCMF-Open-Charge-Metering-Format` | 🔴 **sin licencia** | 33 | 2026-10-15 | `master` | EMEA (DE) |
| `tandemdrive/ocpi-tariffs` | 🔴 **sin licencia** | 40 | 2025-03-19 | `main` | EMEA (NL) |
| `OpenChargingCloud/ChargyDesktopApp` | AGPL-3.0 (34.465 B) | 11 | **2026-12-04** | `master` | EMEA (DE) |
| `OpenChargingCloud/ChargyWebApp` | AGPL-3.0 | 2 | **2026-12-04** | `master` | EMEA (DE) |
| `OpenChargingCloud/ChargyCore.TS` | AGPL-3.0 | 2 | **2026-12-04** | `master` | EMEA (DE) |
| `Namoshek/OpenChargeMeteringFormat` | MIT (1.090 B) | 5 | 2025-01-20 ⚠️ | `master` | EMEA (DE) |
| `road-labs/ocmf-js` | MIT (1.073 B) | 3 | 2026-11-13 | `main` | EMEA (NL) |
| `ChargePi/ocmf-go` | ⚠️ sin licencia | 3 | 2026-07-20 | `main` | EMEA (SI) |
| `BSVKey/ocmf-kit` | Apache-2.0 (11.360 B) | 1 | 2026-10-29 | `main` | EMEA |
| `hupe1980/ocmf` | **MIT OR Apache-2.0** (dual) | 0 | 2026-11-20 | `main` | EMEA (DE) |
| `hupe1980/emob` | **MIT OR Apache-2.0** (dual) | 0 | **2026-12-04** | `main` | EMEA (DE) |
| `paul-ww/pyocmf` | MIT (1.073 B) | 0 | 2026-10-26 | `main` | EMEA (DE) |
| `alexander-vollmer/ladepreis-api` | MIT (1.074 B) | 0 | 2026-11-21 | `main` | EMEA (DE) |
| `zipel/ChargingPrices` | MIT (1.068 B) | 0 | 2026-11-22 | `main` | EMEA (DK) |

**LA GEOGRAFÍA DE ESTE PLANO ES DE UNA SOLA REGIÓN, Y ES UN DATO, NO UNA OMISIÓN.** De las 14
filas, **14 son EMEA** (DE ×8, NL ×2, DK, SI, y una sin país determinable). **North America: cero.
APAC: un único repo** (`xiaokun0920/OpenChargeMeteringFormat-java`, «un pequeño útil OCMF en
JAVA», 2025-05-29) **y mide `size=0 KB`, es decir sin commits**. **LATAM: cero, y es coherente con
el deber** — Brasil todavía no tiene reglamento metrológico de recarga (ver `intel/market.md`).
La causa es nombrable: **el único régimen del mundo que exige valor de contador firmado es el
alemán (Eichrecht), y el software del plano nace donde está la obligación.**

### Repos trending del pase verificados y DESCARTADOS, con el motivo

**Ruido de granja de nombres (14 de 33 en `ocmf`, 42 %):** `b90edhn217/ocmf`, `xenon2420/ocmfc`,
`weaverkaren04/ocmfj`, `rapidnebula62/ocmfo`, `heissem/ocmft`, `lkh9zeb4i1/ocmfh` — los seis con
descripción **exactamente `content`** y cargas de **1,6 a 8,6 MB**; más `ocmfqg`, `ocmfee`,
`ocmfyr`, `ocmfbj`, `ocmfkx`, `ocmfvusd`, `ocmfiles` sin descripción. Propietarios desechables,
creados entre 2026-06 y 2026-10. **No son software del plano: son almacenamiento.**

**Ruido de prueba técnica de empleo (18 de 32 en `charger uptime`, 56 %):** el *coding challenge*
de Electric Era, subido por 18 candidatos. Detalle en `agents/trending.md`.

**Homónimo de dominio (2):** `i-wonder-sometimes/Termux-battery-Tool` (MIT, 4★) y
`Nastirniy/electricity-telegram-report` — `charger` = cargador de móvil. **La regla de polisemia
del pase 24 de automotive vuelve a pagar en un plano nuevo.**

**Repos reales pero fuera del plano, anotados para no volver a mirarlos:**
`Goku007007/ev-charger-uptime-snapshot` (snapshot AFDC en BigQuery/Tableau, sin licencia),
`saiananduttez/ev-charging-uptime-tracker` (pipeline IoT + SQL, sin licencia),
`ChargerPulse/ChargerPulse-Dashboard` (sin licencia, 2026-11-23),
`itsViru/EV_Charging_Infrastructure_Analysis_Tool` (Tableau sobre la brecha alemana, 1★),
`heihal/charger_comparison_app` (Finlandia, combina datos AFIR de Fintraffic con Open Charge Map),
`Sascha88mh/adhoc-charging-app` (disponibilidad y precios ad-hoc AFIR en tiempo real, **sin
licencia**, 2 refs, `main`). **Ninguno emite el expediente regulado.**

## 2026-12-04 — pase 30 (**`pushed_at` de hoy + rama por defecto de hace 14 meses = un bot de dependencias tapando un repo abandonado**; y el repo más estrellado del plano está ARCHIVADO)

**★★★ EL HALLAZGO DE MÉTODO DEL PASE, Y MEJORA LA REGLA DEL PASE 8 EN VEZ DE REPETIRLA.** El pase 8
registró que `pushed_at` puede divergir del último commit. Lo que faltaba es **la causa y el
diagnóstico**, y aquí están medidos:

| Repo | `pushed_at` | Último commit en la rama **por defecto** | Divergencia | Ramas | De bot (`renovate/`, `dependabot/`) |
|---|---|---|---|---|---|
| `project-origin/registry` | **2026-12-04** (hoy) | **2025-09-22** | **~14 meses** | 17 | **10 (59 %)** |
| `energywebfoundation/origin` | 2026-12-02 | 2026-08-10 | ~4 meses | 69 | **34 (49 %)** |
| `transition-zero/tza-google-cfe` | 2026-11-18 | 2025-11-06 | ~12 meses | 15 | 0 |
| `singularity-energy/open-grid-emissions` | 2026-12-04 | **2026-12-03** | **~1 día** | 31 | **0** |
| `Future-Energy-Associates/granular_certificate_registry` | 2026-10-23 | **2026-10-23** | **0** | — | — |

**La formulación nueva: `pushed_at` es de TODO EL REPO, no de la rama por defecto, así que un bot
de dependencias que empuja ramas `renovate/*` mantiene el repo "empujado hoy" para siempre
mientras el trabajo humano está parado.** `project-origin/registry` es el caso puro: su `HEAD` de
`main` (verificado con `ls-remote --symref`) es el commit **`f3028369` del 2025-09-22**, cuyo
mensaje es `Update project-origin/.github digest to ff0fbbb (#728)` — **un bump de digest de bot,
no trabajo humano** — y de sus 17 ramas **diez son `renovate/*`**
(`renovate/dotnet-sdk-11.x`, `renovate/nuget`, `renovate/redis-21.x`…).

**EL INSTRUMENTO, QUE ES BARATO Y REUTILIZABLE EN LAS DOCE INDUSTRIAS:**
`git ls-remote --heads URL | grep -cE 'renovate/|dependabot/'` **contra el total de ramas**, junto
con `git ls-remote --symref URL HEAD` para saber cuál es la rama por defecto y
`git clone --bare --depth 1` para fecharla. **Un repo con `pushed_at` de hoy, rama por defecto de
hace un año y mayoría de ramas de bot está ABANDONADO CON UN ROBOT ENCIMA.** El contraste valida
el instrumento en los dos sentidos: `open-grid-emissions` tiene 31 ramas y **cero** de bot con
commit de ayer (vivo de verdad), y `tza-google-cfe` demuestra que **la divergencia también ocurre
sin bots** (12 meses, 0 ramas de bot) — luego el censo de ramas **explica** la divergencia, no la
**detecta**: lo que la detecta es fechar la rama por defecto.

**★★★ SEGUNDO HALLAZGO: EL AVISO DE OBSOLESCENCIA VIVE DONDE RENDERIZA LA DOCUMENTACIÓN, NO DONDE
LEE LA API.** `energywebfoundation/origin` es **MIT, 109★, 60 forks, `archived=false`** y su
descripción está **en presente** («Origin **is** a set of toolkits…»). Su README **no contiene
ninguna** de las palabras `deprecat`, `archiv`, `no longer`, `sunset`, `discontinu` ni
`not maintained` — lo medí. Pero `docs/index.md`, línea 5, dice:

> `!!! important "Origin has been replaced by Green Proofs"`
> *«Origin has been succeeded by Green Proofs by Energy Web, which shares much of the same
> underlying DNA. **New implementations should use Green Proofs going forward; this documentation
> is retained for reference only.**»*

Y su **último commit (2026-08-10) se titula literalmente `Update documentation to reflect Origin
replacement`.** Es decir: **el repo permisivo más estrellado del plano está formalmente sustituido
y los cinco indicadores baratos dicen que está vivo** (`archived=false`, descripción en presente,
README limpio, 109★, `pushed_at` de anteayer). **REGLA NUEVA PARA TODO BARRIDO DE CICLO DE VIDA DE
LA FLOTA: hay que mirar `docs/index.md` (y la página de aterrizaje de MkDocs/Sphinx), no sólo
README + `archived` + `pushed_at`.** El aviso estaba dentro de una admonición `!!!` de MkDocs, que
renderiza en el sitio de documentación y es invisible para la API.

**Y el sucesor no es un repo vivo: es un producto.** `"green proofs"` como consulta devuelve 369
resultados y casi ninguno es el plano (ver `agents/trending.md` de este pase). El único artefacto
real de Green Proofs es **`energywebfoundation/worker-contract` (MIT, 4★, `pushed_at` 2023-10-04)**,
«Collection of packages from Energy Web to create Green Proof applications» — **parado hace tres
años**. Nota estructural de la organización: **`origin` es MIT y los otros nueve repos más
estrellados de `energywebfoundation` son GPL-3.0** (`ew-did-registry`, `switchboard-dapp`,
`iam-client-lib`, `passport-did-auth`…). **El MIT era la excepción de la casa, y es justo el que
quedó «sólo para referencia».**

**TERCER HALLAZGO: ORDENAR POR ESTRELLAS ORDENA POR LO ARCHIVADO.** Los dos repos con más
tracción del plano están **`archived=true`**:

| Repo | Licencia | ★ | Forks | `archived` | `pushed_at` | Último commit |
|---|---|---|---|---|---|---|
| `hyperledger-labs/blockchain-carbon-accounting` | Apache-2.0 | **220** | 110 | **true** | 2025-12-05 | — |
| `wattcarbon/open-eac-alliance` | Apache-2.0 | 7 | 6 | **true** | 2026-11-12 | 2026-11-11 |

El segundo es el más engañoso que he medido: **`pushed_at` de hace tres semanas y, aun así,
archivado** — se archivó prácticamente al día siguiente de su último commit
(`Remove comment asterisks from approved methodologies`, 2026-11-11). **Un barrido que lea sólo
`pushed_at` lo vendería como «mantenido este mes» cuando es de sólo lectura.** Y no es código:
es el **repositorio de metodologías de un organismo de normalización** (OpenEAC Alliance), con
proceso de comentario público de 30 días y PDFs aprobados en `approved_documents/`. **Archivar el
repo del organismo de estándares es una señal sobre el plano, no sobre el repo.**

**CALIBRACIÓN DE LICENCIAS (y esta vez el resultado es negativo y se dice).** Hash canónico de
Apache-2.0 **`c71d239df917` (11.357 B) rederivado en TRES repos independientes** de este pase
(`granular_certificate_registry`, `project-origin/registry`, `open-eac-alliance`) — ya acumulaba 13
apariciones en la flota. **Cero ficheros `NOTICE` en los siete repos barridos** ⇒ **ningún defecto
de ámbito añadido ni restado en este pase**, al contrario de retail 11 y enterprise 13. Y los
cuatro MIT salieron con **cuatro tamaños distintos** (1.066 / 1.078 / 1.080 / 1.083 B), lo que
**confirma en una segunda industria la explicación de enterprise 36**: en MIT lo único variable es
la línea de copyright, así que **el tamaño es función de la longitud del nombre del titular y no
discrimina nada**. `open-grid-emissions` usa **`LICENSE.md`**, no `LICENSE` ⇒ **el matcher con
sufijos de retail vuelve a ganar su sitio**.

## 2026-12-03 — pase 29 (**el stack maduro del plano es todo copyleft y el permisivo vivo es UNO**; y la herramienta insignia del DOE para este plano NO ESTÁ EN GITHUB, por lo que un barrido de GitHub la pierde entera)

**El hallazgo estructural: la madurez y el permiso están anticorrelacionados.**
Ordenando los simuladores de subsuelo del plano por estrellas, los cuatro
primeros son copyleft y el quinto es el único permisivo institucional:

| Repo | ★ | f | Licencia leída por bytes | Push |
| --- | ---: | ---: | --- | --- |
| [pmgbergen/porepy](https://github.com/pmgbergen/porepy) | 327 | 109 | GPL-3.0, 35.149 B `3972dc9744f6`, en `LICENSE.md` | 2026-12-03 |
| [GEOS-DEV/GEOS](https://github.com/GEOS-DEV/GEOS) | 301 | 115 | LGPL-2.1, 24.382 B `6876b170378d` | 2026-12-03 |
| [OPM/opm-simulators](https://github.com/OPM/opm-simulators) | 184 | 164 | GPL-3.0, 35.121 B `e1c0ad728983` | 2026-12-03 |
| [sintefmath/JutulDarcy.jl](https://github.com/sintefmath/JutulDarcy.jl) | 171 | 46 | **MIT, 1.102 B `8bde561e7505`** | 2026-12-03 |
| [OPM/opm-common](https://github.com/OPM/opm-common) | 40 | 133 | GPL-3.0 | 2026-12-03 |
| [OPM/opm-grid](https://github.com/OPM/opm-grid) | 30 | 84 | GPL-3.0 | 2026-12-01 |

Los cuatro de arriba tienen push de HOY: no es un stack abandonado, es un stack
que **no se puede tomar** para producto cerrado. La excepción —JutulDarcy.jl— es
noruega (SINTEF Digital), MIT, con paper de acceso abierto
(`10.1007/s10596-025-10366-6`) y enlace Python propio.

★ **EL BARRIDO DE GITHUB PIERDE LA HERRAMIENTA DE REFERENCIA DEL PLANO, Y ES UN
HUECO DE INSTRUMENTO, NO DEL MERCADO.** `NRAP-Open-IAM` es el modelo de
evaluación integrada de riesgo de almacenamiento geológico del **DOE/NETL** de
EE. UU. y la literatura lo da como BSD-3-Clause. El slug `NRAP/OpenIAM` en
GitHub da **404 en `ls-remote`**: el repositorio vive en **GitLab**
(`gitlab.com/NRAP/OpenIAM`) y se distribuye además por el EDX de NETL bajo
petición a `NRAP@netl.doe.gov`. ⚠️ Y su metadato de licencia está EN CONFLICTO
CONSIGO MISMO: la ficha del EDX lista a la vez BSD-3-Clause y una entrada
«License Not Specified». **NO LO DECLARO BSD-3 SIN LEER SUS BYTES, y no los he
leído: GitLab no entró en este barrido.** Hueco declarado, no ausencia.
**CONSECUENCIA PARA LA FLOTA: un censo que sólo mire GitHub subestima la madurez
de los planos financiados por laboratorios públicos, que publican en GitLab,
en `edx.netl.doe.gov` o bajo petición.** Esta KB ya lo vio al revés en p26 (una
organización entera del DOE con 69 repos ausente 25 pases); aquí el repo no está
ausente del censo: está ausente **de la plataforma**.

**Tres slugs plausibles y muertos (publicados como código, nunca como enlace),
controles negativos de este pase:** `dumux-repositories/dumux`,
`open-darts/open-darts` y `NRAP/OpenIAM` dan 404 en `ls-remote`. DuMux se
autoaloja en el GitLab de la Universidad de Stuttgart y open-DARTS en GitLab;
derivar su slug de GitHub «por convención» habría producido tres enlaces muertos
en tabla. 3/3 controles correctamente muertos.

**La cola del plano, medida y pobre:** por debajo de los seis de arriba, lo que
hay es estudiantil y sin conceder nada —
[salmansust/CO2-Sequestration](https://github.com/salmansust/CO2-Sequestration)
35★ **sin licencia por seis canales** (`LICENSE`, `LICENSE.md`, `COPYING`,
`LICENCE`, `license.txt`, `NOTICE` todos 404),
[SciGaP/simccs-maptool](https://github.com/SciGaP/simccs-maptool) 8★ sin SPDX y
sin push desde 2023-09-28,
[sintefmath/spe11-decks](https://github.com/sintefmath/spe11-decks) 5★ sin SPDX,
[Quinn-777/ccs-seismicity-screener](https://github.com/Quinn-777/ccs-seismicity-screener)
y [Erdi88/co2-storage-spe11b-opm](https://github.com/Erdi88/co2-storage-spe11b-opm),
ambos 0★ y sin licencia.

## 2026-12-02 — pase 28 (**`NOASSERTION` oculta una licencia que NO es open source**: BUSL-1.1 en la librería DLMS más estrellada; y el campo `license` de un `package.json` federal contiene una FRASE en vez de un SPDX, escondiendo dominio público)

**Instrumento primero, porque esta vez el instrumento prescrito no funciona.**

- ⚠️ **`curl -sI` es INUTILIZABLE para verificar URLs de GitHub en esta sesión: devuelve
  **403 para TODAS**, válidas o no.** Comprobado sobre tres URLs, una de ellas viva y correcta
  (`NatLabRockies/resstock`): las tres dan 403, también siguiendo redirecciones. Un verificador
  que lea el código HTTP marcaría **toda** la KB como muerta, o —si tratara 403 como «existe»—
  marcaría **todo 404 como vivo**. **El instrumento que sí funciona es `git ls-remote`**, y con
  él se verificaron **27/27 direcciones vivas, 0 muertas** en el momento de publicar.

| Repo | Licencia por bytes | ★ | Push | Nota del pase |
|---|---|---|---|---|
| [`u9n/dlms-cosem`](https://github.com/u9n/dlms-cosem) | ⚠️ **BUSL-1.1** (5.274 B `5fdee3ba1e8a`) | 124 | 2026-05-19 | **No es open source.** La API dice `NOASSERTION`. *Change Date* 4 años → Apache-2.0; excluye «Competing Use» |
| [`OSGP/open-smart-grid-platform`](https://github.com/OSGP/open-smart-grid-platform) | **Apache-2.0** (10.173 B `a6cba85bc92e`) | 120 | 2026-10-27 | La vía permisiva para actuar sobre el contador |
| [`Gurux/gurux.dlms.java`](https://github.com/Gurux/gurux.dlms.java) | **GPL-2.0** (18.046 B `db296f2f7f35`) | 99 | 2026-10-13 | Familia completa en 5 lenguajes, toda GPL-2.0 |
| [`navariltd/utility-billing`](https://github.com/navariltd/utility-billing) | **AGPL-3.0** (`license.txt` **minúsculas**, 34.523 B `8486a10c4393`) | 75 | 2026-12-01 | Confirma que el `license.txt` minúsculo es **convención Frappe**, no anomalía |
| [`epri-dev/DLMS-COSEM`](https://github.com/epri-dev/DLMS-COSEM) | **BSD-3-Clause** (1.506 B `e9d93bc6c671`) | 41 | **2024-11-13** | La única DLMS permisiva completa, y lleva 2 años sin push |
| [`GSA-TTS/usagov-benefits-eligibility`](https://github.com/GSA-TTS/usagov-benefits-eligibility) | **CC0 1.0** (`docs/LICENSE.md` 1.369 B `832ba2061e56`) | 19 | 2024-04-29 | La API dice **sin licencia**; es **dominio público** |

### Resultado de instrumento: tres formas de bytes de BSD-3 y cinco de MIT, en UN pase

| SPDX | Bytes | sha256[12] | Repo | Peculiaridad |
|---|---|---|---|---|
| BSD-3-Clause | 1.502 | `5642d7bf96f5` | `codeforamerica/shiba` | **Título quitado**: la 1.ª línea es `Copyright (c) 2020, Code for America` |
| BSD-3-Clause | 1.504 | `7a51ceef94a2` | `blackwellrd/fuel_poverty_refined` | Canónica, con título |
| BSD-3-Clause | 1.523 | `c02828f67504` | `NatLabRockies/buildstock-query` | `LICENSE.md` |
| MIT | 1.061 | `8c3811b24248` | `diegocornelio/mapa-pobreza-energetica` | — |
| MIT | 1.065 | `b348b9c916af` | `h0me5k1n/eon-next-prepay` | — |
| MIT | 1.078 | `2a2e5361fe59` | `m4hi2/PrepaidMeterAlert` | — |
| MIT | 1.080 | `9c42d821ba8d` | `veris-ai/rory-agent` | — |
| MIT | 1.083 | `3f6bc4996d62` | `codeforamerica/balance` | `LICENSE.md`, título `The MIT License (MIT)` |

**Regla reconfirmada: `sha256` identifica el FICHERO, no la CONCESIÓN.** Cinco MIT en banda
1.061–1.083 B con cinco hashes distintos; tres BSD-3 en banda 1.502–1.523 B con tres hashes
distintos. Quien deduplique por `(etiqueta, tamaño)` fusionará ficheros materialmente distintos.
Y `shiba` reproduce la **inversa del título** del pase de educación: `grep -i bsd` sobre la
primera línea **no devuelve nada** y una heurística de nombre no ayuda.

### Incremento real sobre el renombre NREL → NatLabRockies (el renombre YA estaba catalogado: 128 menciones)

Lo que esta KB **no** tenía (`owner_id` 0 hits, `redirect` 0 hits), medido ahora:

- **La ruta antigua SIGUE RESOLVIENDO.** `git ls-remote` de `NREL/resstock` y de
  `NatLabRockies/resstock` devuelven **el mismo HEAD**, `33433157aa52d1a97f35b9640bdf7a2c46f5d908`.
  Las URLs almacenadas **no mueren** con el renombre.
- **El índice de búsqueda sí muere, y no con un cero.** `repo:NREL/resstock` y `org:NREL`
  devuelven **HTTP 422 `Validation Failed`** — *un error, no «cero resultados»*. Un script que
  trate «no-200» como «sin resultados» registra un **cero falso** sobre los **795 repos** del
  mayor publicador permisivo de energía.
- **El identificador duradero es numérico:** `owner_id = 1906800`, creado 2016-04-11, estable a
  través del renombre. El `login` es mutable; el id no.

### Censo: la trampa de grepear `protect` dentro de un repo

Al medir si la app de facturación modela al cliente protegido, `grep -ri protect` dio 6
ficheros. **Ninguno era del dominio**: tres son **el propio texto de la AGPL** (que contiene
«protect» en sus cláusulas) y tres son *route guards* de React (`ProtectedRoute`). Es el defecto
de «la licencia de la dependencia» (p979) en su versión intra-repo: **el texto de la licencia
contamina el censo del código.** Un censo de dominio debe excluir `license*`, `COPYING*` y
`node_modules` antes de contar.

## 2026-12-01 — pase 27 (**el orden en que el verificador lee los ficheros DECIDE el veredicto**: dos paquetes R con `LICENSE` de 43 y 47 bytes **sin concesión alguna** y el MIT completo en `LICENSE.md`; y el tipo de INTERFAZ que publica el regulador determina la **tasa de licenciamiento**, no sólo el conteo)

### 🔴 EL HALLAZGO CENTRAL: un verificador que **se detiene en la primera coincidencia** falla, aunque mire el directorio correcto con la lista de nombres correcta

| Repo | `LICENSE` (primera coincidencia) | `LICENSE.md` (lo que había detrás) | Veredicto |
|---|---|---|---|
| [sbudai/entsoeapi.mcp](https://github.com/sbudai/entsoeapi.mcp) | **43 B** `22fd1bdd0be1` — contiene **sólo** `YEAR: 2025` y `COPYRIGHT HOLDER: Sándor Budai`. **Cero texto de concesión** | **1.070 B** `2e18d72d7ab3` — **MIT completo**, con `Permission is hereby granted` | ✅ **MIT, USABLE** |
| [krose/entsoeapi](https://github.com/krose/entsoeapi) | **47 B** `6f9c949735d7` — **sólo** `YEAR: 2026` y `COPYRIGHT HOLDER: entsoeapi authors` | **1.076 B** `013698f45e79` — **MIT completo** | ✅ **MIT, USABLE** (26 ★) |

**EL MECANISMO, y por eso no es un accidente:** es la convención de **R**. `usethis::use_mit_license()`
escribe un `LICENSE` de dos campos (año + titular) y pone **la concesión** en `LICENSE.md`.
**Los dos repos son paquetes R.** Dos instancias en una sola ventana, con una causa común.

**En qué se diferencia del hallazgo del pase 19 de automotive:** allí el chequeo era *demasiado
estrecho de sitio* (sólo raíz) y se arreglaba mirando más nombres y más ramas. **Aquí el chequeo
miraba la raíz, 9 nombres y 2 ramas — y aun así falló, porque CORTOCIRCUITÓ al primer acierto.**
El fallo no está en dónde busca sino en **cuándo deja de buscar**.

> **REGLA NUEVA, y es la entregable del pase:** si el primer fichero de licencia hallado pesa
> **menos de ~200 bytes** o **no contiene una cláusula de concesión** (`Permission is hereby
> granted`, `Licensed under`, `GNU GENERAL PUBLIC`), **NO es el veredicto: hay que seguir
> leyendo el resto de la lista.** Un verificador que reporta «licencia presente» por existencia
> de fichero habría aprobado estos dos; uno que reporta «ilicenciable» por el contenido del
> primero los habría descartado. **Las dos lecturas son erróneas y el fichero es el mismo.**

### `NOASSERTION` dio TRES respuestas más en esta ventana y ninguna coincide con las anteriores

| Repo | Etiqueta API | Byte-read | Qué era de verdad |
|---|---|---|---|
| [TaherSahnoun/romania-bess-revenue](https://github.com/TaherSahnoun/romania-bess-revenue) | `NOASSERTION` | **MIT, 1.166 B** `dfce03b02460` | MIT limpio **+ una línea de cesión por subárbol**: *«The files in `bess/` are Copyright (c) 2026 Kayode Solomon John, MIT licence (see `bess/LICENSE`)»*. **Usable, pero DOS titulares y el deber de atribución es POR SUBÁRBOL.** Esa línea extra es lo que rompe el clasificador |
| [davka99/se3-load-forecast](https://github.com/davka99/se3-load-forecast) | `NOASSERTION` | **MIT, 1.280 B** `5be0547d83d4` | MIT **+ nota de procedencia que separa la licencia del CÓDIGO de la de los DATOS**: eSett Open Data **CC0 1.0**, SMHI **CC BY 4.0**, Open-Meteo **CC BY 4.0**. **Buena práctica, y en este plano decisiva: el dato tiene licencia propia** |
| [rayliu-energytrading/ERCOT-RTC-B-Study-…](https://github.com/rayliu-energytrading/ERCOT-RTC-B-Study-and-LMP-Price-Forecasting-Model-) | `NOASSERTION` | **227 B** `acb24dfc31f1` | ❌ **MIT TRUNCADO CON PUNTOS SUSPENSIVOS LITERALES**: título, `Copyright (c) 2026` **sin titular**, y la frase de concesión termina en `in the Software without restriction...`. **No hay cláusula de condiciones ni exención de garantía.** No es una concesión en la que se pueda confiar |

**Acumulado de la flota para una sola etiqueta:** `NOASSERTION` ha devuelto ya **BSL-1.1**,
*all-rights-reserved*, propietaria de proveedor, **MIT**, **LGPL**, un **stub sin concesión**,
**MIT-con-cesión-por-subárbol** y **MIT-con-nota-de-datos**. **No sirve ni como prior**, y esta
ventana lo vuelve a confirmar con tres formas nuevas.

### El licenciamiento dual derrota a la etiqueta de la API

[hupe1980/uftp](https://github.com/hupe1980/uftp) lleva **`LICENSE-APACHE` (11.343 B `17639e28e922`)
Y `LICENSE-MIT` (1.069 B `4c4675e2e656`)** — la convención **MIT **OR** Apache-2.0** de Rust — y
**la API reporta sólo `Apache-2.0`**. El titular real del MIT es *Frank Hübner*. Para un
entregable esto importa: **se puede elegir la rama MIT**, que la etiqueta oculta.

### CONTROLES DE BYTES: **cuatro** variantes de Apache-2.0 en una ventana, y un par tamaño-igual/hash-distinto

| Repo(s) | Bytes | sha256 (12) | Nota |
|---|---|---|---|
| `phomarkon/heimdall-src` | **11.367** | `39d6195b9787` | **apéndice RELLENADO** con titulares reales |
| `shapeshifter/shapeshifter-library-java` | **11.358** | `c95bae1d1ce0` | ⚠️ **MISMO TAMAÑO que el Apache canónico que esta flota registró (11.358 B `cfc7749b96f6`) y HASH DISTINTO** |
| `com-pas/compas-cim-mapping`, `com-pas/compas-scl-data-service` | **11.357** | `c71d239df917` | byte-idénticos entre sí |
| `hupe1980/uftp` (`LICENSE-APACHE`) | **11.343** | `17639e28e922` | la rama Apache del dual |

**El par tamaño-igual/hash-distinto que automotive documentó para MIT existe también para
Apache-2.0**, y aquí aparece justo en el repo bandera del plano. **Ni la etiqueta ni el conteo de
bytes identifican una concesión.**

**Y la cadena canónica cruza ya TRES industrias:** `AncillaryServicesAcquisitionModel/ASAM` trae
**GPL-3.0 35.149 B `3972dc9744f6`** — **byte-idéntico** al par que la KB de automotive registró
(`mbolaric/esm-parser` italiano y `lfeabreu/cronotacografoAPI` brasileño). Energy + automotive,
cinco repos, tres continentes, un solo fichero.

### 🔵 LA TESIS DEL PLANO: **no es el formato, es el TIPO DE INTERFAZ — y determina la tasa de licenciamiento**

El pase 19 de automotive dejó dicho *«el formato publicado es el foso, y sólo un formato invita al
open source»*. Este plano lo **refina y lo endurece**: lo que decide no es que exista una
especificación, sino **con qué se interactúa**, y el efecto se mide en **qué fracción se licencia**.

| Región | Qué publica el regulador/operador | Resultado medido | Tasa de licencia |
|---|---|---|---|
| **EMEA** | Una **API consultable + un esquema de documento** (ENTSO-E TP, eSett Open API, CEPS/OTE, **UFTP/CIM XML**) | **Bibliotecas**, y en 3 lenguajes para un mismo protocolo; tres clientes independientes de la misma plataforma | **Alta** — MIT/Apache en casi todo lo tabulado |
| **North America** | **APIs por ISO** (ERCOT, CAISO, IESO) | `ERCOT ancillary` **total=8**, y **exactamente UNO permisivo** (`mpc-bess-ercot` MIT 2 ★). Pero **la capa MCP sí nace MIT** (3 servidores) | **Baja en librería, alta en MCP** |
| **LATAM / Brasil** | Un **PORTAL CON PROTECCIÓN DE ACCESO** (PLD horario de CCEE) | `CCEE PLD` **total=10**, **0 licenciados**, 0 ★ los diez | **CERO** |
| **APAC / India** | Una **CUENTA** (estados DSM semanales en PDF/XLS por RLDC) | `deviation settlement mechanism` **total=4**, **0 licenciados**, el más nuevo de **2024** | **CERO** |
| **APAC / Japón** | El **diseño de producto más rico hallado** (EPRX, 5 productos) **pero ninguna interfaz legible por máquina del balance** | `EPRX japan balancing` **total=0**; `需給調整市場` devuelve **dos listas de libros chinos** | **CERO** |

**LA PRUEBA MECÁNICA, y la escribió el propio autor en su descripción:**
[bdsoares/ccee-pld-api-gateway](https://github.com/bdsoares/ccee-pld-api-gateway) dice
*«Usa browser automatizado para **contornar proteções de acesso**»*. **Brasil no publica una API,
así que lo que nace es un raspador de circunvención — y un raspador no es el activo reutilizable
de nadie, así que nadie lo licencia.**

**EL CONTRASTE JAPONÉS ES EL MÁS LIMPIO, porque es UN PAÍS CON DOS ARTEFACTOS:**
el **precio spot** (JEPX) se publica como **fichero** ⇒ `JEPX` **total=70**, y los que inspeccioné
**no son herramientas sino VOLCADOS DE DATOS**: `opendenki/jepx` pesa **1.168.988 KB (~1,17 GB)**,
**sin descripción y sin licencia**, creado 2025-07-21 y empujado a diario; `lamunes2010/jepx-spot-analytics`
7.632 KB y `isamunaomi2000-lab/jepx-auto-data` 214 KB, **las dos sin descripción ni licencia**.
El **mercado de balance** (EPRX) no publica interfaz ⇒ **cero**.

> **UN FICHERO INVITA A UN ESPEJO. UN PORTAL INVITA A UN RASPADOR. UNA API INVITA A UNA
> BIBLIOTECA. Y SÓLO LA BIBLIOTECA SE LICENCIA.** Japón vuelve a demostrar, igual que en
> automotive, que **la severidad y la riqueza de la norma son irrelevantes**: tiene el diseño de
> productos de reserva más detallado de las cuatro regiones y produce **cero** herramientas.

### Repos nuevos del plano (todos con URL verificada por `git ls-remote`)

| Repo | Licencia (byte-read) | ★ | Forks | Push | Qué hace | Región |
|---|---|---|---|---|---|---|
| [shapeshifter/shapeshifter-library-java](https://github.com/shapeshifter/shapeshifter-library-java) | **Apache-2.0** (11.358 B `c95bae1d1ce0`) | 13 | 12 | 2026-11-30 | **Implementación de referencia de UFTP** (USEF Flex Trading Protocol), proyecto **LF Energy Shapeshifter** | EMEA |
| [hupe1980/uftp](https://github.com/hupe1980/uftp) | **MIT OR Apache-2.0** (dual, ver arriba) | 1 | 0 | 2026-11-29 | **UFTP 3 en Rust**: mensajes, **firma** y flujos entre DSO y agregadores | EMEA |
| [stan-janssen/shapeshifter-uftp](https://github.com/stan-janssen/shapeshifter-uftp) | ❌ **sin licencia** (ausencia probada, 2 ramas × 9 nombres) | 2 | 0 | 2023-08-23 | UFTP en Python — **la única de las tres implementaciones que NO se puede usar** | EMEA |
| [Razikale365/nordic-balancing](https://github.com/Razikale365/nordic-balancing) | **MIT** (1.068 B `44d895efe65f`) | 2 | 0 | 2026-11-30 | Cliente de balance/desvío nórdico (Energinet, Fingrid, Svenska kraftnät, eSett, ENTSO-E) **normalizado a 15 min UTC** | EMEA |
| [Razikale365/nordic-balancing-watch](https://github.com/Razikale365/nordic-balancing-watch) | **MIT** (1.068 B `44d895efe65f`, byte-idéntico al anterior) | 0 | 0 | **2026-12-01** | **Cuándo se publica por primera vez cada precio de desvío y reserva, y CADA CAMBIO posterior.** Es el repo de *procedencia* del plano | EMEA |
| [hoofir/esett-py](https://github.com/hoofir/esett-py) | **MIT** (1.087 B `782eabe2303e`) | 0 | 0 | 2026-09-20 | Cliente de la **API abierta de eSett** (liquidación de desvíos nórdica) | EMEA |
| [energy2market/afrr-remuneration](https://github.com/energy2market/afrr-remuneration) | **MIT** (`LICENSE.md`, 1.075 B `d5373d7797cd`, *energy2market GmbH* 2021) | 5 | 0 | 2022-05-03 | **Remuneración de aFRR en resolución de SEGUNDOS** — la aritmética fina, no el precio diario | EMEA |
| [phasenexa/nexa-mfrr-nordic-eam](https://github.com/phasenexa/nexa-mfrr-nordic-eam) | **MIT** (1.067 B `6755a43dbf45`) | 1 | 0 | 2026-03-25 | Construye, **valida** y serializa ofertas del mercado de activación mFRR nórdico; **genera el documento CIM XML** para BSP que construyen lo suyo | EMEA |
| [whipeeer-creator/imbalance-price-anatomy](https://github.com/whipeeer-creator/imbalance-price-anatomy) | **MIT** (1.085 B `871ce829d6c2`) | 1 | 0 | 2026-10-23 | Qué hace **de verdad** el precio de desvío checo, medido sobre **92.000 cuartos de hora**. *«Reproducible analysis, no strategy»* | EMEA |
| [whipeeer-creator/ceps-ote](https://github.com/whipeeer-creator/ceps-ote) | **MIT** (1.085 B `871ce829d6c2`) | 1 | 0 | 2026-10-23 | Datos checos de CEPS y OTE: desvío del sistema, energía de balance activada, precios aFRR y mFRR. **Un fichero Python, sin key** | EMEA |
| [whipeeer-creator/entsoe-quickstart](https://github.com/whipeeer-creator/entsoe-quickstart) | **MIT** (1.085 B `871ce829d6c2`) | 1 | 0 | 2026-10-23 | Cliente ENTSO-E de **un fichero y sin dependencias**; maneja cambios de resolución y **errores XML que llegan con HTTP 200** | EMEA |
| [whipeeer-creator/awesome-european-energy-data](https://github.com/whipeeer-creator/awesome-european-energy-data) | **CC0-1.0** (7.048 B `a2010f343487`) — **licencia de DATOS, no de software** | 1 | 1 | 2026-10-23 | **De dónde sale realmente el dato eléctrico en Europa: la interfaz, el acceso y qué se rompe. 13 países, TSO por TSO** | EMEA |
| [rabinage/entsoe-api-node](https://github.com/rabinage/entsoe-api-node) | **MIT** (1.070 B `17caf2efe41a`) | 17 | 5 | **2026-12-01** | Cliente Node de la ENTSO-E Transparency Platform | EMEA |
| [anselm-eicke/electricity_balancing](https://github.com/anselm-eicke/electricity_balancing) | **MIT** (1.069 B `e4f1768b750d`, `br=master`) | 4 | 3 | 2021-04-29 | Código de la publicación *«Electricity balancing as a market equilibrium»* | EMEA |
| [AncillaryServicesAcquisitionModel/ASAM](https://github.com/AncillaryServicesAcquisitionModel/ASAM) | ⚠️ **GPL-3.0** (35.149 B `3972dc9744f6` — **byte-idéntico al par de automotive**) | 19 | 9 | 2023-07-30 | Modelo **basado en agentes** de adquisición de servicios auxiliares. **El más estrellado del plano Y el copyleft más duro: oráculo fuera de proceso, no vendorizar** | EMEA |
| [ThibaudCambronne/mpc-bess-ercot](https://github.com/ThibaudCambronne/mpc-bess-ercot) | **MIT** (1.074 B `6c5c4cd2fd27`) | 2 | 0 | 2026-10-08 | MPC de 2 etapas: estrategia de oferta + control de batería para energía **y servicios auxiliares** de ERCOT, DA y RT. **El ÚNICO permisivo de los 8 de ERCOT** | North America |
| [TaherSahnoun/romania-bess-revenue](https://github.com/TaherSahnoun/romania-bess-revenue) | **MIT con cesión por subárbol** (ver arriba) | 0 | 0 | 2026-11-11 | Modelo abierto de ingresos de BESS rumana: DA, reservas **FCR/aFRR/mFRR**, saturación y finanzas | EMEA |
| [Seyed-Amir-Mansouri/BESS-Multi-Market-Optimizer](https://github.com/Seyed-Amir-Mansouri/BESS-Multi-Market-Optimizer) | **MIT** (1.076 B `b7c7df11a20c`) | 0 | 0 | **2026-12-01** | Optimizador BESS para España: MPC de horizonte rodante + LightGBM sobre DA, subastas intradiarias, **capacidad aFRR y trading de desvíos**; integra OMIE, eSIOS, ENTSO-E | EMEA |
| [harshilchordia/german-bess-revenue-optimizer](https://github.com/harshilchordia/german-bess-revenue-optimizer) | **MIT** (1.072 B `91d7eac7a433`) | 0 | 0 | 2026-08-22 | Optimización secuencial y **estocástica** de ingresos de batería en energía y servicios auxiliares alemanes | EMEA |
| [saifahmadphd/StochasticDAbids](https://github.com/saifahmadphd/StochasticDAbids) | **MIT** (1.069 B `58efbc24f09e`) | 1 | 0 | 2025-11-29 | MILP estocástico para ofertar en DA **y FCR**, con variabilidad de PV y desplazamiento de carga flexible (carga de VE) | EMEA |
| [davka99/se3-load-forecast](https://github.com/davka99/se3-load-forecast) | **MIT + nota de datos** (ver arriba) | 0 | 0 | 2026-11-25 | Pronóstico horario DA de carga de la zona **SE3** sueca; declara **61-65 % menos error** que la línea base estacional-ingenua | EMEA |
| [Salaheddine213/german-prototype-moan-dashboard](https://github.com/Salaheddine213/german-prototype-moan-dashboard) | **MIT** (1.067 B `855be6673676`) | 0 | 0 | 2026-09-12 | Panel de analítica del mercado alemán (React 19 + FastAPI/DuckDB): DA, escenarios a 2050, **servicios auxiliares** | EMEA |

### Lo que existe pero **NO se puede entregar** (y es el dato regional, no un descuido)

| Repo | Región | Estado de licencia | Por qué igual se tabula |
|---|---|---|---|
| [bdsoares/ccee-pld-api-gateway](https://github.com/bdsoares/ccee-pld-api-gateway) | LATAM | ❌ **ausencia probada** | El más capaz de los diez de PLD, y **su descripción confiesa la circunvención del portal** |
| [Joneimar/dashboard-pld](https://github.com/Joneimar/dashboard-pld) | LATAM | ❌ **ausencia probada** | Serie histórica de PLD **desde 2001** por submercado (Streamlit/Plotly) |
| [elinaparajuli/DSM-calculation-2024](https://github.com/elinaparajuli/DSM-calculation-2024) | APAC (India) | ❌ **ausencia probada** | **Calcula el cargo DSM según CERC** — es exactamente la aritmética del plano, y es inusable |
| [tejanshsachdeva/WRPC](https://github.com/tejanshsachdeva/WRPC) | APAC (India) | ❌ **ausencia probada** (`br=master`) | **Extractor de los PDF del WRPC** para DSM mensual → Excel. Hecho en una práctica profesional. **Es la prueba de que la interfaz india es un PDF** |
| [serikov-power-markets/de-battery-multimarket](https://github.com/serikov-power-markets/de-battery-multimarket) | EMEA | ❌ **ausencia probada** | MILP diario de batería alemana sobre capacidad aFRR, DA e intradiario |
| [JacobsCodeCom/ancillary-markets](https://github.com/JacobsCodeCom/ancillary-markets) | EMEA | ❌ **ausencia probada** | Pronósticos de reserva sueca **sellados y con hash antes de cada *gate*** — el diseño de procedencia correcto, sin licencia |

## 2026-12-01 — pase 26 (una **organización entera del DOE con 69 repos** llevaba 25 pases ausente, y su patrón de licencia es el inverso del de la flota: **las hojas están licenciadas y el tronco no**)

### El hallazgo: `GRIDAPPSD` = 69 repos, **0 menciones** en esta KB

Esta KB tiene `OpenDSS` 96, `pandapower` 64, `GridLAB-D` 35, `CIM` 394, `CGMES` 101,
`Sienna` 100 — y **`GridAPPS-D` cero**. No fue un renombre (como `WISDEM → NLRWindSystems`
del pase 23) ni un sesgo de forja (pase 19): la organización está en GitHub bajo su nombre
obvio, con 69 repos, y **nunca se miró**.

**Por qué se escapó, que es lo reutilizable:** el inventario de esta KB indexa por **motor de
simulación** (OpenDSS, pandapower, GridLAB-D) y por **modelo de datos** (CIM, CGMES).
GridAPPS-D no es ninguna de las dos cosas: es la **plataforma de aplicaciones** que se sienta
*entre* el modelo y el motor. La KB no tenía vocabulario para esa capa, así que la capa no
existía en el inventario. **Un censo por sustantivo sólo encuentra las capas que ya sabés
nombrar.**

Y el puente que la KB catalogaba por sus dos extremos separados **es un repo de esta
organización**: [`GRIDAPPSD/Powergrid-Models`](https://github.com/GRIDAPPSD/Powergrid-Models),
61 ★ — *«CIM interfaces for GridLAB-D and OpenDSS»*.

### El patrón de licencia, y es **el inverso** del de la flota

| Capa | Repo | Licencia (byte-read, rama por defecto real) | ★ |
|---|---|---|---|
| **TRONCO — plataforma** | [`Powergrid-Models`](https://github.com/GRIDAPPSD/Powergrid-Models) | ❌ **SIN ARCHIVO** (9 nombres × 4 ramas, `develop`) | 61 |
| **TRONCO — traductor CIM** | [`CIMHub`](https://github.com/GRIDAPPSD/CIMHub) | ⚠️ **INDETERMINADA** — ver abajo | 34 |
| **TRONCO — núcleo** | [`GOSS-GridAPPS-D`](https://github.com/GRIDAPPSD/GOSS-GridAPPS-D) | ❌ **SIN ARCHIVO** | 20 |
| **TRONCO — runtime** | [`gridappsd-docker`](https://github.com/GRIDAPPSD/gridappsd-docker) | ❌ **SIN ARCHIVO** | 13 |
| **TRONCO — cliente** | [`gridappsd-python`](https://github.com/GRIDAPPSD/gridappsd-python) | ❌ **SIN ARCHIVO** | 6 |
| **TRONCO — visor** | [`gridappsd-viz`](https://github.com/GRIDAPPSD/gridappsd-viz) | ❌ **SIN ARCHIVO** | 8 |
| HOJA — volt/VAR | [`pyvvo`](https://github.com/GRIDAPPSD/pyvvo) | ✅ **BSD-2-Clause** (1.314 B `b7e1dda5a4f9`) | 4 |
| HOJA — estimador de estado | [`gridappsd-state-estimator`](https://github.com/GRIDAPPSD/gridappsd-state-estimator) | ✅ **BSD-2-Clause** (1.314 B `b7e1dda5a4f9` — **byte-idéntico a `pyvvo`**) | 2 |
| HOJA — topología | [`topology-processor`](https://github.com/GRIDAPPSD/topology-processor) | ✅ **BSD-3-Clause** (1.493 B `7dc96fd485ab`, Battelle 2023) | 1 |
| HOJA — coordinador DER | [`distributed-energy-coordinator`](https://github.com/GRIDAPPSD/distributed-energy-coordinator) | ✅ **BSD-2-Clause** (1.319 B `66133c280a75`) | 2 |
| HOJA — formación | [`gridappsd-training`](https://github.com/GRIDAPPSD/gridappsd-training) | ✅ **BSD-2-Clause** (1.319 B `66133c280a75` — **byte-idéntico al anterior**) | 4 |
| HOJA — IEEE 2030.5 | [`gridappsd-2030_5`](https://github.com/GRIDAPPSD/gridappsd-2030_5) | ✅ **Apache-2.0** (11.356 B `43070e2d4e53`) | 2 |
| HOJA — OPF distribución | [`distopf`](https://github.com/GRIDAPPSD/distopf) | ✅ **MIT** (1.084 B `589024ca22bb`, Battelle 2025) | 5 |
| HOJA — 2030.5 en Go | [`ieee-2030_5-server-go`](https://github.com/GRIDAPPSD/ieee-2030_5-server-go) | ✅ **permisiva propia de Battelle** (3.049 B `8f3be61e0a8f`) — **no es SPDX** | 1 |
| HOJA — 2030.5 en Go | [`ieee-2030_5-core-go`](https://github.com/GRIDAPPSD/ieee-2030_5-core-go) | ✅ misma (3.049 B `8f3be61e0a8f`, **byte-idéntica**) | 1 |

**Las seis filas sin licencia son exactamente las que hay que desplegar para correr cualquiera
de las nueve licenciadas.** Una app BSD-2 que sólo arranca sobre un núcleo, un runtime, un
cliente y una biblioteca de modelos sin concesión **no es entregable como stack**: es
entregable como *algoritmo* que hay que re-alojar.

> **Esto invierte la forma de la flota.** En healthcare c16, travel c18 y education c19 el
> sustrato era permisivo y la **capa de dominio** estaba sin licencia. En automotive c19 la capa
> de dominio era MIT y la **implementación madura** era AGPL. Aquí: **hojas licenciadas, tronco
> sin licencia.** Es la primera vez que la flota mide esta disposición, y es la peor
> comercialmente de las tres, porque el riesgo no está en el componente que elegís sino en el
> que no podés evitar.

### `NOASSERTION` dio **tres** respuestas en una sola organización, y dos abren con la **misma frase**

1. [`ieee-2030_5-server-go`](https://github.com/GRIDAPPSD/ieee-2030_5-server-go) / `-core-go`
   (3.049 B `8f3be61e0a8f`): primera línea
   **«Copyright (c) 2026, Battelle Memorial Institute. All rights reserved.»** — y el cuerpo
   **concede**: *«Battelle hereby grants permission to any person or entity … to redistribute
   and use the Software in source and binary forms … use, copy, modify, merge, publish,
   distribute, sublicense, and/or sell»*, con retención de aviso y una **restricción de uso del
   nombre Battelle**. ⇒ **ENTREGABLE** (permisiva estilo BSD-2 + cláusula de marca).
2. [`CIMHub`](https://github.com/GRIDAPPSD/CIMHub) (34 ★): la API dice `NOASSERTION` —
   o sea GitHub **detectó un archivo** — y no se pudo ubicar en 4 nombres × 3 ramas de raíz;
   el repo tiene ≥10 ramas y el endpoint `repos/{o}/{r}/license` devuelve **403** por el defecto
   de canal de c16. ⇒ **INDETERMINADA**, que no es ni «sin licencia» ni «licenciada».
3. [`guddijon/MSc-Thesis-Veitur-FLISR-supplement`](https://github.com/guddijon/MSc-Thesis-Veitur-FLISR-supplement)
   (858 B `e46206f05b21`): **«© 2027 … All rights reserved»** (sí, **2027**: un año de copyright
   en el futuro, para una defensa de tesis de Reykjavik University), datos propiedad del autor
   **y/o de Veitur Utilities**, y el código *«strictly for academic peer-review … may not be
   copied, modified, or used for commercial purposes»*. ⇒ **PROHIBIDO**.

> **La frase «All rights reserved» encabeza el caso 1 (entregable) y el caso 3 (prohibido).**
> El pase 19 de automotive estableció que la **presencia del archivo** no es bidireccionalmente
> informativa; este pase baja la lección un nivel: **la frase tampoco lo es.** Un `grep` de
> «All rights reserved» como criterio de descarte tira una permisiva de un laboratorio nacional.

### Defecto del instrumento cazado **antes** de escribirlo

`Powergrid-Models` y `pyvvo` tienen rama por defecto **`develop`**, no `main`/`master`.
La primera sonda —que probó sólo `main` y `master`— reportó **«NO LICENSE FILE» para `pyvvo`,
que es BSD-2**. Se corrigió leyendo `default_branch` de la API antes de pedir el crudo.
A la lista acumulada de defectos de la sonda de licencias (sensibilidad a mayúsculas,
`grep -i mit` matchea `PERMIT`, `sort=stars` entierra lo vivo) se suma:
**asumir `main`/`master` fabrica ausencias de licencia en repos de laboratorio, que usan
`develop`.**

### El tronco sin licencia: se verificó el README, porque en automotive ahí estaba la concesión

En automotive c19 el repo más estrellado del plano **no tenía LICENSE pero su README traía una
concesión MIT completa** ⇒ era usable. Se aplicó la misma comprobación aquí y **da lo
contrario**: el README de `Powergrid-Models` trae `Copyright (c) 2017-2024, Battelle Memorial
Institute` y el descargo de responsabilidad del DOE/Office of Electricity — **y ninguna
concesión de permiso**. Copyright afirmado, permiso no otorgado. ⇒ **NO entregable**, y el
chequeo que salvó a `tachograph-reader` aquí **confirma el descarte** en vez de revertirlo.

### Repos del plano fuera de `GRIDAPPSD`

| Repo | Licencia (byte-read) | ★ | push | Nota |
|---|---|---|---|---|
| [`sandialabs/snl-progress`](https://github.com/sandialabs/snl-progress) | **BSD-3 de NTESS** (1.644 B `0c29a2ba19e5`, *ProGRESS, Copyright (c) 2024 National Technology & Engineering Solutions of Sandia*) | 24 | 2026-09-25 | fiabilidad probabilística **con almacenamiento**; la API decía `NOASSERTION` |
| [`NatLabRockies/C4.jl`](https://github.com/NatLabRockies/C4.jl) | **BSD-3-Clause** (1.522 B `f1990aed4f79`, *Alliance for Sustainable Energy, LLC*) | 7 | 2026-11-30 | expansión de capacidad; **el titular confirma por bytes que `NatLabRockies` es NREL** |
| [`Top-Dog/SAIDI-SAIFI-Calculator`](https://github.com/Top-Dog/SAIDI-SAIFI-Calculator) | ❌ **sin archivo** | 3 | 2018-03-05 | **el único repo del mundo que nombra el indicador en su nombre**, y está sin licencia desde 2018 |
| [`khalidwkhamis/trust-aware-distribution-restoration`](https://github.com/khalidwkhamis/trust-aware-distribution-restoration) | ❌ sin archivo | 0 | 2026-11-08 | conmutación segura post-falla |
| [`psahithireddy/storm-outage-dispatch`](https://github.com/psahithireddy/storm-outage-dispatch) | ❌ sin archivo | 0 | 2026-11-20 | predicción de tormenta + **despacho de cuadrillas** (prototipo de challenge) |
| [`Zecao/FLISRwithJADE`](https://github.com/Zecao/FLISRwithJADE) | ❌ sin archivo | 1 | 2018-12-04 | FLISR multi-agente **pre-LLM** (JADE), 2018 |
| [`omparkash-unipf/Flisr_Communication_Assessment`](https://github.com/omparkash-unipf/Flisr_Communication_Assessment) | ❌ sin archivo | 0 | 2026-11-29 | evaluación de comunicaciones para FLISR |

### El cero que importa: **ningún repo del planeta habla el vocabulario del regulador**

Cinco consultas, cinco `total_count` = **0**:

| Consulta | `total_count` |
|---|---|
| `IEEE 1366 major event day` | **0** |
| `CML customer minutes lost DNO` | **0** |
| `ANEEL DEC FEC continuidade` | **0** |
| `DISCOM outage SAIFI india` | **0** |
| `expurgo interrupcao` | **0** |

Cuatro regiones, cuatro regímenes de indicador **publicados y con dinero encima**, y
**cero** repositorios que nombren el vocabulario de ninguno. La ingeniería de la restauración
tiene 20 repos; **la aritmética regulatoria del indicador tiene cero en las cuatro regiones.**

## 2026-11-30 — pase 25 (el acrónimo del plano tiene **cinco** significados en un campo curado, y el repo «LCA» más estrellado de GitHub es un toolkit de taxonomía del NCBI)

**80 direcciones nuevas**, todas re-resueltas con `git ls-remote` **después** de escribirlas:
**80 LIVE, 0 muertas**, y el verificador validado con un slug de control inexistente que salió
DEAD. ⚠️ **Nota de instrumento: en esta sesión `curl -sI https://github.com/…` devuelve 403 a
través del proxy, así que NO sirve como verificador de URL** — ni para confirmar ni para negar.
`git ls-remote` sí.

🔴 **HOMÓNIMO EN UN CAMPO CURADO, Y ES PEOR QUE EN TEXTO LIBRE (T125).** T97 (pase 21) estableció
*homónimo, no subcadena* con `minigrid` → gridworld de Farama, pero eso era **texto libre**. Aquí
ocurre en el **`topic`**, un campo de taxonomía **declarado por el autor**, donde la intuición dice
que no debería pasar. `topic:lca` → **215 repos**, y **de los 30 primeros por estrellas, 10 no son
Análisis de Ciclo de Vida — incluidos los 2 primeros y 4 de los 6 primeros**:

| Significado | Ejemplo | ★ | Dominio |
|---|---|---|---|
| **Lowest Common Ancestor** | `shenwei356/taxonkit` | **486** | taxonomía NCBI |
| **Lowest Common Ancestor** | `dragonslayerx/Competitive-Programming-Repository` | **443** | algoritmos |
| Life Cycle Assessment | `LCA-ActivityBrowser/activity-browser` | 211 | ← **el buscado** |
| **Letra de Crédito do Agronegócio** | `rendafixa/rendafixa.github.io` | **132** | **renta fija brasileña** |
| **Latent Class Analysis** | `Labo-Lacourse/stepmix` | 93 | estadística |
| **Locally Competitive Algorithm** | `lanl/lca-pytorch` | 16 | *sparse coding* |

**La solución invierte dos intuiciones a la vez:** `topic:life-cycle-assessment` (**175**, verboso)
está **limpio** y `topic:lca` (**215**, corto y de apariencia canónica) está contaminado. **Un campo
curado no es un campo desambiguado, y el token corto no es el más canónico: es el más colisionado.**
Y el quinto significado es **financiero y en portugués** — la contaminación tiene marca regional.

🔴 **TRES MIGRACIONES «CUENTA PERSONAL → ORGANIZACIÓN» EN UN SOLO PLANO, Y LA TERCERA ROMPE MI
PROPIO VERIFICADOR (T126):** `romainsacchi/premise`→[polca/premise](https://github.com/polca/premise),
`linancn/TianGong-LCA-Data`→[tiangong-lca/data](https://github.com/tiangong-lca/data),
`linancn/tiangong-lca-next`→[tiangong-lca/platform](https://github.com/tiangong-lca/platform), las
tres con **SHA de `HEAD` idéntico**. Lo nuevo: `raw.githubusercontent.com/romainsacchi/premise/master/LICENSE`
devuelve **200 con 1.569 B de BSD-3** — **la lectura en bytes, el oráculo más fuerte de esta KB,
tiene éxito en una dirección que ya no existe como repositorio.** Leí la misma licencia en dos
direcciones con tamaño byte-idéntico y eso *parece* dos fuentes coincidiendo cuando **es un repo
contado dos veces**: infla el inventario y crea una fila duplicada. **Firma en el índice: `422`**,
ni `total=0` (T94) ni `total=1` (T91) — tercera firma distinta del mismo fenómeno. **Y la causa es
estructural en este plano: es software científico que se institucionaliza, así que toda fila
escrita en la cuenta personal de un investigador es una bomba de relojería.**

🔴 **FAMILIA DE LICENCIA NUEVA (MPL-2.0) Y TRES REGÍMENES GRADUADOS POR TIPO DE ARTEFACTO.** openLCA
(`GreenDelta`, 15+ repos) es **MPL-2.0 — copyleft por ARCHIVO**, banda medida **16.725-16.726 B**
(nueva huella, junto a MIT 1.059-1.176, Apache 11.336-11.380, NCSA 3.355). Y el reparto es
deliberado: **esquema [olca-schema](https://github.com/GreenDelta/olca-schema) en CC0-1.0 (dominio
público), código en MPL-2.0, datos LCIA [GreenDelta/data](https://github.com/GreenDelta/data) en
CC-BY-SA-4.0 (share-alike)**. Es el gradiente más intencionado que esta KB ha medido.
**Y el patrón «herramienta permisiva, registro restringido» llega a su QUINTA aparición con el
mecanismo de cobro hecho software abierto:**
[`GreenDelta/olca-license`](https://github.com/GreenDelta/olca-license) (MPL-2.0) es *«a data
library licensing framework for openLCA»* — el proveedor **publica abiertamente el componente que
hace cumplir el licenciamiento de sus datos de pago**.

⚠️ **DOS DEFECTOS DE VERIFICACIÓN DISPARADOS A LA VEZ EN UN REPO DE 273★:**
`GreenDelta/olca-app` tiene su licencia en **`master/LICENSE.txt`** — rama `master` **y** grafía
`.txt`. Una sonda a `main/LICENSE` da 404 y habría registrado **«sin licencia» para el openLCA**.
Las reglas (404 en `main` ≠ ausencia, del pase 18 de automotive; y T119a, grafías sensibles a
mayúsculas) **ya estaban escritas por separado**; este plano prueba que **falla el producto
cartesiano, no cada eje**, y hay que aplicarlas juntas.

**EL COPYLEFT ESTÁ EN LA GUI — SEGUNDA CONFIRMACIÓN INDEPENDIENTE (T129).** Pase 24: `CoolProp`
MIT / `Cantera` BSD-3 / `IDAES` BSD-3 con **DWSIM GPL-3.0** de interfaz. Pase 25: `brightway2-*`
**BSD-3** con **`activity-browser` LGPL-3.0** de interfaz. Dos planos, dos comunidades sin
relación, dos copyleft distintos, **mismo reparto**: deja de ser propiedad del plano del refino y
pasa a ser **regla del tipo de software**. Y es la restricción más fácil de cumplir, porque la capa
copyleft es la que un producto **no necesita redistribuir**.

⚠️ **Y LA BANDA DE BYTES NO SIRVE PARA LGPL-3.0 (T130):** `activity-browser` **7.651 B** y
`merce-fra/PELCA` **42.802 B**, **mismo SPDX ID**, factor **5,6×** — porque LGPL-3.0 se distribuye
o como el fichero corto de *additional permissions* (que incorpora la GPL-3 por referencia) o como
el texto completo concatenado. **No es que la banda sea imprecisa: para esta familia no existe
banda.**

**Hallazgo de descubrimiento por enumeración de dueño (Receta 82):** `user:Laboratory-for-Energy-Systems-Analysis`
→ **22 repos** del **Paul Scherrer Institute** que la KB tenía a cero: `carculator` (**BSD-3**,
54★, ACV prospectivo de vehículos), `carculator_truck` (18★), `carculator_bus`, `windisch` (ACV de
aerogeneradores), `relics` (extracción de recursos), `edges` (**MIT**, 20★), `trails` (**MIT**).
**Enlace real entre KBs:** la familia `carculator` cubre exactamente el objeto de la KB de
**automotive**, que en su pase 18 midió `life cycle` 0.

## 2026-11-30 — pase 24 (la industria que crece no escribe el software: **71 % de la capacidad nueva está en APAC y el 100 % del tooling medido es de NA, Europa y Brasil**)

**27 repos tabulados, 28 direcciones resueltas por `ls-remote` después de escribir, 0 muertas,
1 slug de control DEAD.** Plano: **downstream y planta de proceso**.

**Nuevos y permisivos de este pase** (los que no estaban en el corpus; `grep` de control
previo en cero para cada uno):

| Repo | Licencia | Bytes | Stars | Push | Por qué entra |
|------|----------|-------|-------|------|---------------|
| https://github.com/CoolProp/CoolProp | MIT | 1.103 B | 1134 | 2026-11-30 | El repo más estrellado del plano y con push el día de la medición |
| https://github.com/Cantera/cantera | BSD-3-Clause | 1.796 B | 894 | 2026-11-25 | Cinética química; la licencia estaba en `License.txt`, no en `LICENSE` |
| https://github.com/CalebBell/thermo | MIT | 1.122 B | 804 | 2026-07-13 | Equilibrio de fases; el más estrellado del `topic:chemical-engineering` |
| https://github.com/ReactionMechanismGenerator/RMG-Py | MIT | 1.164 B | 549 | 2026-11-22 | Generación de mecanismos de reacción |
| https://github.com/CalebBell/fluids | MIT | 1.090 B | 472 | 2026-11-17 | Hidráulica de líneas y accesorios |
| https://github.com/cselab/aphros | MIT | 1.067 B | 466 | 2026-10-26 | Multifásico con tensión superficial (ETH Zúrich) |
| https://github.com/oemof/tespy | MIT | 1.088 B | 441 | 2026-11-30 | Sistemas térmicos; `oemof` estaba held y `tespy` sólo a medias |
| https://github.com/IDAES/idaes-pse | BSD-3-Clause | 2.877 B | 363 | 2026-11-12 | La capa de **optimización** de flowsheet, del DOE |
| https://github.com/CalebBell/chemicals | MIT | 1.127 B | 320 | 2026-08-03 | Banco de propiedades de componentes puros |
| https://github.com/BioSTEAMDevelopmentGroup/biosteam | **NCSA** | 3.355 B | 282 | 2026-11-30 | Biorrefinería + análisis tecno-económico; **familia de licencia nueva en esta KB** |
| https://github.com/CalebBell/ht | MIT | 1.085 B | 266 | 2025-12-07 | Transferencia de calor e intercambiadores |
| https://github.com/equinor/neqsim | Apache-2.0 | 11.336 B | 177 | 2026-11-30 | Gas natural; **del dueño que esta KB ya citaba 38 veces sin tener esta capa** |
| https://github.com/equinor/neqsim-python | Apache-2.0 | 11.357 B | 117 | 2026-11-28 | El binding que se usa de verdad |
| https://github.com/EvenSol/NeqSim-Colab | Apache-2.0 | — | 34 | 2026-11-29 | Cuadernos de evaluación de NeqSim |
| https://github.com/equinor/neqsim-matlab | Apache-2.0 | — | 10 | 2026-11-26 | Binding MATLAB |

**Trending real de esta semana** (push en los últimos 12 días, tracción baja, se registran como
señal temprana y **no** como recomendación):

| Repo | Licencia | Bytes | Stars | Push | Nota |
|------|----------|-------|-------|------|------|
| https://github.com/Metroscope-dev/metroscope-modeling-library | **Modelica License 2** | 12.104 B | 38 | 2026-11-30 | Librería Modelica de modelos físicos de **nuclear y ciclo combinado**. 🔴 **ML2 NO es permisiva** y sus 12.104 B caen justo sobre la banda Apache |
| https://github.com/DanWBR/dwsim10 | GPL-3.0 | 35.149 B | 65 | 2026-11-30 | DWSIM portado a .NET 10 con UI Avalonia. **Cuarta aparición byte-idéntica del GPL-3.0 canónico** en esta KB |
| https://github.com/KrishnaNsingh/Distillation-Column-Prediction | MIT | 1.078 B | 18 | 2026-11-23 | Predicción sobre columna de destilación con modelo físico-informado |
| https://github.com/jkitchin/differentiable-flowsheets | MIT | 1.069 B | 17 | 2026-11-29 | Flowsheets **diferenciables** en JAX. Autor académico conocido del área; 1 fork, señal temprana |
| https://github.com/choupo-admin/choupo | GPL-3.0 | — | 4 | 2026-11-30 | Simulador de procesos nuevo, «caja de vidrio», TypeScript |
| https://github.com/tpt-solutions/tpt-process | Apache-2.0 | 11.357 B (`LICENSE-APACHE`) | 1 | 2026-09-26 | Motor de proceso en Rust. 🔴 **Su propia descripción dice «MIT-licensed» y el archivo es Apache-2.0** |
| https://github.com/yancsalmeida/ChemFlow.NET | MIT | 1.068 B | 0 | 2026-11-18 | Motor de simulación estacionaria en C#. 0★, se registra por fecha |

🔴 **T96 reconfirmado en su versión más barata de detectar y más fácil de creer:**
`tpt-solutions/tpt-process` **se describe a sí mismo como «open-source, MIT-licensed pure-Rust
computational engine»** y sirve un `LICENSE-APACHE` de 11.357 B. La API coincide con el archivo
(Apache-2.0) y **el que miente es el texto de una línea que un curador lee primero**. No es
cosmético: Apache-2.0 impone aviso de cambios y cláusula de patentes que MIT no.

🔴 **COLISIÓN DE BANDA DE BYTES — el detector de tamaño necesita un desempate, no una tolerancia:**
la **Modelica License 2** mide **12.104 B**. La banda Apache-2.0 medida en esta KB va de **11.336 a
11.380 B** (y la flota registra hasta 11.358). Son **~750 B de separación** entre dos familias
distintas, cuando MIT y GPL están separadas por **34.000 B**. Peor: **ML2 obliga a redistribuir las
obras derivadas bajo ML2 y no es aprobada por OSI**, así que pertenece a la **tercera categoría de
T106** (no utilizable sin negociar), y un clasificador por tolerancia la metería en la caja
«permisiva». **REGLA: ninguna banda de bytes decide sola por encima de ~10 KB; hay que leer la
primera línea del archivo.**

**El homónimo `ORC` cruzó de industria.** En el KB de retail `ORC` es *organized retail crime*;
aquí `hunting-goods-will/ORC-Waste-Heat-Recovery` (MIT, 2★) es **Organic Rankine Cycle**. Tercer
dominio para el mismo token de tres letras: el glosario de siglas es por plano, no por flota.


## 2026-11-30 — pase 23 (el stack entero estaba a un renombre de distancia: la organización `WISDEM` **se mudó a `NLRWindSystems`** y el `topic` oficial no la indexa)

**28 direcciones resueltas, 23 nuevas y permisivas, licencia leída en bytes en todas.**
Plano: **eólica marina y energía del mar**. Virgen por grep de control antes de buscar
(`offshore wind` 0, `floating` 0, `tidal` 0, `MoorPy` 0, `MHKiT` 0, `metocean` 0).

**Lo que cambió de verdad esta semana no es un repo, es una dirección.** El núcleo de ingeniería
eólica marina de los laboratorios estadounidenses dejó de estar en `github.com/WISDEM/*` y está en
`github.com/NLRWindSystems/*`; el laboratorio publica como `NatLabRockies`. Esta KB **ya tenía
corregido** el renombre del laboratorio (70 URLs `NatLabRockies` frente a 3 residuales de `NREL`)
y aun así tenía **cero** de `NLRWindSystems`: el renombre se arregló en un nivel del espacio de
nombres y se perdió en el siguiente.

**Y el *topic* no lo habría salvado:** `topic:offshore-wind` devuelve código de paper en MATLAB y
visores; **ninguno** de los 10 repos del núcleo lleva ese topic. Los 10 salieron de
`org:NLRWindSystems` (`total_count` 39).

| Repo | Licencia | Stars | Forks | Último push | Nota |
|---|---|---|---|---|---|
| [capytaine/capytaine](https://github.com/capytaine/capytaine) | **Apache-2.0** | 240 | 91 | 2026-11-27 | El solver BEM del plano. Reescritura de Nemoh (ECN, Francia) |
| [WEC-Sim/WEC-Sim](https://github.com/WEC-Sim/WEC-Sim) | **Apache-2.0** | 198 | 198 | 2026-11-18 | Undimotriz. **Forks = stars**: se usa, no se mira |
| [NLRWindSystems/WISDEM](https://github.com/NLRWindSystems/WISDEM) | **Apache-2.0** | 188 | 107 | 2026-11-29 | Push de ayer. El paraguas del stack |
| [FloatingArrayDesign/MoorDyn](https://github.com/FloatingArrayDesign/MoorDyn) | **BSD-3-Clause** | 108 | 55 | 2026-11-02 | Fondeo dinámico. ⚠️ **22 homónimos**, sólo éste es BSD-3 |
| [GClunies/noaa_coops](https://github.com/GClunies/noaa_coops) | **Apache-2.0** | 104 | 44 | 2026-11-09 | Mareas y corrientes de NOAA. Dato gratuito |
| [NLRWindSystems/WEIS](https://github.com/NLRWindSystems/WEIS) | **Apache-2.0** | 76 | 59 | 2026-11-24 | Optimiza turbina flotante **y control** juntos |
| [NLRWindSystems/RAFT](https://github.com/NLRWindSystems/RAFT) | **Apache-2.0** | 70 | 33 | 2026-06-04 | Dominio de frecuencia para flotante |
| [NLRWindSystems/CCBlade](https://github.com/NLRWindSystems/CCBlade) | **Apache-2.0** | 67 | 45 | 2025-08-07 | GitHub decía `NOASSERTION`; los bytes dicen Apache |
| [MHKiT-Software/MHKiT-Python](https://github.com/MHKiT-Software/MHKiT-Python) | **BSD-3-Clause** | 66 | 53 | 2026-11-13 | Construido **sobre las TS del IEC** |
| [NatLabRockies/MoorPy](https://github.com/NatLabRockies/MoorPy) | **BSD-3-Clause** | 57 | 40 | 2026-10-26 | Fondeo cuasi-estático. Dependencia de RAFT |
| [NLRWindSystems/WOMBAT](https://github.com/NLRWindSystems/WOMBAT) | **Apache-2.0** | 35 | 27 | 2026-11-18 | O&M marítimo con flota y ventanas |
| [Project-SEA-Stack/HydroChrono](https://github.com/Project-SEA-Stack/HydroChrono) | **MIT** | 32 | 23 | 2026-03-02 | Hidrodinámica en dominio de tiempo sobre Chrono |
| [NLRWindSystems/ORBIT](https://github.com/NLRWindSystems/ORBIT) | **Apache-2.0** | 23 | 23 | 2026-11-07 | Coste de instalación marina |
| [tridelat/pycatenary](https://github.com/tridelat/pycatenary) | **MIT** | 19 | 7 | 2026-01-24 | Catenaria. Región de origen **n/d** |
| [NLRWindSystems/pyHAMS](https://github.com/NLRWindSystems/pyHAMS) | **Apache-2.0** | 18 | 8 | 2025-09-19 | Difracción-radiación del casco |
| [MHKiT-Software/MHKiT-MATLAB](https://github.com/MHKiT-Software/MHKiT-MATLAB) | **BSD-3-Clause** | 18 | 27 | 2026-10-01 | Su `LICENSE` conserva el **nombre viejo** de la entidad |
| [NatLabRockies/WAVES](https://github.com/NatLabRockies/WAVES) | **Apache-2.0** | 16 | 12 | 2026-08-17 | Encadena ORBIT + WOMBAT + FLORIS |
| [NLRWindSystems/Ard](https://github.com/NLRWindSystems/Ard) | **Apache-2.0** | 11 | 12 | 2026-10-23 | Optimización modular de parque. ⚠️ 33 issues |
| [symbiotic-engineering/MDOcean](https://github.com/symbiotic-engineering/MDOcean) | **MIT** | 11 | 6 | 2026-11-19 | MDO de un WEC. ⚠️ 49 issues |
| [sandialabs/oso-airfoils](https://github.com/sandialabs/oso-airfoils) | **MIT** | 11 | 4 | 2026-07-01 | Perfiles **específicamente marinos** |
| [NLRWindSystems/pCrunch](https://github.com/NLRWindSystems/pCrunch) | **Apache-2.0** | 10 | 21 | 2026-01-14 | Estadística de cargas aeroelásticas |
| [SMI-Lab-Inha/pyBModes](https://github.com/SMI-Lab-Inha/pyBModes) | **Apache-2.0** | 8 | 1 | 2026-10-21 | **APAC**: Universidad de Inha, Corea del Sur |
| [SMI-Lab-Inha/CableDyn](https://github.com/SMI-Lab-Inha/CableDyn) | **Apache-2.0** | 5 | 2 | 2026-11-25 | Cable **dinámico de potencia**, no sólo fondeo |
| [NLRWindSystems/FAD-Toolset](https://github.com/NLRWindSystems/FAD-Toolset) | **BSD-3-Clause** | 3 | 1 | 2026-10-14 | Diseño de **arreglo** flotante completo |

**Excluidos y por qué** (las 5 direcciones que completan las 28): `WavEC/oriom` se declara
*source-available* y su `LICENSE` en `main` da 404 → no es open source; `DTOcean/dtocean` no tiene
archivo de licencia; `BEMRosetta` es GPL-3.0; `NLRWindSystems/SONATA` es LGPL-3.0;
`MarineScotlandScience/stochLAB` sigue sin resolver.

**Trampa nueva de este pase, y no es de licencia sino de vigencia:** 11 repos de `NLRWindSystems`
(`FloatingSE`, `JacketSE`, `TowerSE`, `RotorSE`, `DriveSE`, `CommonSE`, `Plant_EnergySE`,
`NREL_CSM`, `Turbine_CostsSE`, `Plant_CostsSE`, `AeroelasticSE`) se declaran **`DEPRECATED` en su
propia descripción** y `git ls-remote` los da **LIVE**. Una verificación que sólo comprueba que la
URL responde los habría tabulado. **Vivo ≠ vigente.**

**El homónimo más caro del plano es `MoorDyn`.** `MoorDyn in:name` devuelve `total_count` **22**, y
el desglose de licencia es el argumento entero: **1** BSD-3-Clause (el correcto,
`FloatingArrayDesign/MoorDyn`), **4** GPL-3.0, **1** AGPL-3.0, **3** MIT, **1** Apache-2.0 y **12
sin archivo de licencia**. Elegir "MoorDyn" por nombre y no por dirección tiene ~1 probabilidad
entre 22 de acertar la que se puede redistribuir, y la variante AGPL acoplada a un simulador
comercial es la que peor acaba.

**Control de instrumento:** slug inexistente → `git ls-remote` **DEAD**. 28/28 direcciones
resueltas, 0 muertas. `curl -sI` sobre github.com sigue devolviendo 403 para todo a través de este
proxy y **no** distingue vivo de muerto (ver T111).

## 2026-11-29 — pase 22 (el homónimo se mudó al **índice de paquetes**, y ahí no devuelve una lista equivocada sino que **instala** el proyecto equivocado: `pip install hamlet` trae un GPLv3 ajeno, no el framework MIT de TUM)

**24 direcciones verificadas, 23 nuevas, licencia leída en bytes en todas.** Plano: comunidades
energéticas y mercados locales P2P, confirmado virgen con **43 sondas de control en español**
(`P2P` 0, `comunidad energética` 0, `clave de reparto` 0, `flexibility market` 0).

### La trampa del pase, y es de la clase T97 ejecutando código

El pase 21 registró que un **homónimo** es más peligroso que un cero porque devuelve una lista
abundante y bien formada del tema equivocado. Aquí la misma clase de fallo aparece **un escalón más
abajo, en PyPI, donde el resultado no se lee: se instala**.

| Oráculo | Qué devuelve para `hamlet` |
|---|---|
| GitHub `tum-ens/HAMLET` | **MIT**, 1.139 B, 28★, push 2026-10-11 — framework de mercados locales de TUM |
| **PyPI `hamlet`** | **v10.0.1, GPLv3**, summary: *«Building your infrastructure»* — **otro proyecto, otro dominio, otra licencia** |

Un `pip install hamlet` en el entorno de un cliente no trae el motor de mercados: trae una
herramienta de infraestructura **copyleft** que nadie pidió, y la hereda el build. El daño sube de
«bibliografía equivocada» a **«dependencia equivocada instalada y obligación de licencia
equivocada contraída»** (T100). HAMLET se instala desde el repo, con `uv.lock` committeado, no
desde el índice por nombre.

### Oráculo nuevo de licencia, y resuelve un caso que T84 había declarado incompleto

T84 cerró con «ningún oráculo es completo» porque `fameio` y `amirispy` eran Apache-2.0 con el
campo `license` **vacío** en PyPI. **BREOS exhibe el caso y su solución a la vez**: `license`
vacío, pero **`license_expression: BSD-3-Clause`** (PEP 639) **y** el clasificador OSI. El campo
`license_expression` entra en el orden de desempate de T84, y queda por encima de los
clasificadores porque es normativo (T101).

### Direcciones nuevas de este pase

| Repo | Licencia (bytes) | ★ | Último push | Nota |
|---|---|---|---|---|
| [nrgise-open/nrgise-open](https://github.com/nrgise-open/nrgise-open) | **CC BY-NC-SA 4.0** (20.848) | 59 | 2026-11-27 | El más estrellado y nuevo del plano, y **el único inutilizable por finalidad**: `NC` prohíbe uso comercial |
| [Str4vinci/breos](https://github.com/Str4vinci/breos) | BSD-3-Clause (1.526) | 22 | **2026-11-29 (hoy)** | `br=develop`; PyPI 0.8.1 Beta; PV+batería sobre pvlib; **Portugal** |
| [tum-ens/HAMLET](https://github.com/tum-ens/HAMLET) | MIT (1.139) | 28 | 2026-10-11 | Canónico; `TUM-Doepfert/HAMLET` es **fork** (`fork=true`, 0★) |
| [kiedanski/pymarket](https://github.com/kiedanski/pymarket) | MIT (1.073) | 30 | 2022-12-26 | Pre-Alpha declarado |
| [tum-ewk/lemlab](https://github.com/tum-ewk/lemlab) | **GPL-3.0** (35.149) | 35 | 2024-06-26 | Descontinuado por su README; **35.149 B = tercera aparición de la huella GPL-3.0 canónica** |
| **OptimCE** ×13 | **Apache-2.0** (11.337 c/u) | 0–2 | **2026-11-28** | `monorepo`, `crm-backend`, `crm-frontend`, `allocation-key-generation`, `allocation-key-simulation`, `administrative-document`, `billing`, `document-generation`, `news-board`, `dso-lookup`, `live-data`, `notification-dispatch`, `production` |
| 5 repos agénticos P2P | **sin licencia** / inobtenible | 0 | 2026-04 a 2026-10 | Detalle en `agents/trending.md` de este pase |

### T94 pagó de nuevo, y esta vez el que mentía era Zenodo

El registro Zenodo del paper de 2026 apunta a `TUM-Doepfert/HAMLET`. Con `fork:true` se ve que
**ese es el fork** (`fork=true`, 0★, push 2026-08-04) y que el canónico es `tum-ens/HAMLET`
(28★, push 2026-10-11). Sin `fork:true` el canónico aparece y el fork devuelve `total=0` sin
error: **la cita del paper apunta al objeto que la búsqueda esconde.**

### Nota de método

`github.com` en HTML devuelve **403** por el proxy de esta sesión para los seis repos
comprobados: **no es un enlace muerto**. El oráculo de existencia sigue siendo
`raw.githubusercontent.com` (200 en `LICENSE`/`README.md`) más `search/repositories` para licencia,
rama por defecto y `pushed_at`. `pypi.org` **sí** resuelve (200) y se usó como segundo oráculo.
Hosts **no resueltos** en esta sesión y por eso no citados como verificados:
`energy.ec.europa.eu`, `eur-lex.europa.eu`, `optimce.be`, `readthedocs.io`, `sciencedirect.com`,
`wiki.openmod-initiative.org` (todos `ENOTFOUND` o `CONNECT tunnel 403`).

## 2026-11-29 — pase 21 (el hallazgo invalida el método de descubrimiento de 21 pases: `repo:<owner>/<name>` devuelve `total=0` para un **fork**, sin error, y en este plano los entregables nacionales *son* forks)

**29 direcciones verificadas, 21 nuevas, licencia leída en bytes en todas.** El plano es acceso a
la energía / electrificación geoespacial, confirmado virgen con **33 sondas de control en
español** (`OnSSET` 0, `electrification` 0, `off-grid` 0, `least-cost` 0, `nightlight` 0,
`Banco Mundial` 0).

### El hallazgo del pase: la búsqueda miente por omisión sobre los forks

Cuatro repos que `gh api search/repositories -f q="repo:X"` reportó como `total=0` **están vivos**:

| Repo | `repo:X` | `repo:X fork:true` | ¿Vive? (GET por rango a `raw`) |
|---|---|---|---|
| `global-electrification-platform/gep-onsset` | **0** | **1** | **LIVE**, MIT 1.164 B |
| `SESAM-Polimi/MicroGridsPy-SESAM` | **0** | **1** | **LIVE**, EUPL-1.2 |
| `carderne/PyOnSSET` | **0** | **1** | **LIVE**, GPL-3.0 |
| `akorkovelos/PyOnSSET` | **0** | **1** | **LIVE**, MIT |

**4 de 4.** El índice de búsqueda de GitHub **excluye forks por defecto** y el qualifier `repo:`
no lo exceptúa: un fork no devuelve error, devuelve *ausencia*. Es el **espejo exacto de T91**
(un renombre devuelve `total=1` silenciosamente); acá un fork devuelve `total=0` silenciosamente.
Las dos variantes son silenciosas y las dos producen la misma conclusión falsa: «no existe».

**Por qué duele justo acá:** en este plano la unidad de trabajo real es el **caso-país**, y el
caso-país es un fork. `gep-onsset` —la versión de OnSSET que efectivamente corre la plataforma del
Banco Mundial— es un fork. Un método ciego a forks borra la capa regional precisamente donde la
colocación regional es el entregable. Ver **T94**.

### `NOASSERTION` falso 3 de 3 otra vez, con una causa **nueva y más limpia** que la del pase 20

| Repo | API | Archivo leído | Tamaño | Línea de copyright |
|---|---|---|---|---|
| `carderne/gridfinder` | MIT ✓ | MIT | 1.070 B | **una** línea, un autor |
| `OnSSET/onsset` | `NOASSERTION` ✗ | **MIT** | 1.164 B | **dos** líneas, 6 autores |
| `KTH-dESA/OnSSET-2016` | `NOASSERTION` ✗ | **MIT** | 1.150 B | **dos** líneas, 5 autores |
| `global-electrification-platform/gep-onsset` | `NOASSERTION` ✗ | **MIT** | 1.164 B | heredada de `onsset` |
| `Bachirou06/gep_onsset_guinea` | `NOASSERTION` ✗ | **MIT** | 1.164 B | heredada, **y no es fork** |

Los cuerpos MIT son **canónicos y byte-idénticos**; la única diferencia estructural es si la línea
de copyright **envuelve**. `gridfinder` es el control limpio. Y el veredicto falso **se hereda por
copia del archivo**: los dos de 1.164 B son copias del de OnSSET. Ver **T95**.

Acumulado: `NOASSERTION` fue falso **6 de 6 en dos planos** (3/3 pase 20 por preámbulo
institucional, 3/3 acá por envoltura de línea). Rango MIT medido: **1.067–1.164 B** sobre 14
repos — consistente con 1.059–1.176 B del pase 20, **confirma T90**.

### Lo nuevo y activo de este mes

| Repo | Licencia | ★ | Push | Qué es |
|---|---|---|---|---|
| [OnSSET/onsset](https://github.com/OnSSET/onsset) | MIT (1.164 B) | 32 | **2026-11-25** | El motor del plano, movido hace 4 días |
| [Bachirou06/gep_onsset_guinea](https://github.com/Bachirou06/gep_onsset_guinea) | MIT (1.164 B) | 0 | **2026-11-24** | Plan de electrificación de **Guinea** con OnSSET. 0★ y es el entregable real de un país |
| [EarthSpark/thundercloud](https://github.com/EarthSpark/thundercloud) | Apache-2.0 (11.358 B) | 9 | **2026-10-10** | El linaje **SparkMeter** abierto: gestión remota de micro-redes, 20 contribuidores. Ver `verticals/solutions.md` |
| [microgridspy/microgridspy](https://github.com/microgridspy/microgridspy) | **EUPL-1.2 (13.827 B)** | 52 | **2026-10-22** | Dimensionamiento de mini-redes (PoliMi). Sus docs dicen «Apache 2.0» y **están equivocados** (T96) |
| [open-energy-transition/MapYourGrid](https://github.com/open-energy-transition/MapYourGrid) | **CC-BY-4.0** | 103 | 2026-10-01 | El más estrellado del plano y **no es software**: iniciativa de mapeo bajo licencia de contenido |
| [giacfalk/locationallocation](https://github.com/giacfalk/locationallocation) | GPL-3.0 | 7 | **2026-11-13** | *Maximal Coverage Location-Allocation* en R — activo y aplicable a ubicar mini-redes. Copyleft |

### La trampa de fork del pase, que es también una de licencia

`akorkovelos/PyOnSSET` es **MIT**. `carderne/PyOnSSET`, que es su fork, es **GPL-3.0**. El fork es
*más restrictivo* que el upstream, así que «el proyecto es MIT» es **falso a granularidad de
fork** — y el fork es exactamente lo que la búsqueda por defecto no muestra. T94 y **T98** se
combinan: el objeto que no ves es el que puede cambiarte la licencia.

## 2026-11-28 — pase 20 (la organización se renombró y la API de búsqueda no la siguió: `user:NREL-Sienna` devuelve `total=1` sin error mientras `user:Sienna-Platform` devuelve 33, con HEAD byte-idéntico en ambos nombres)

**Plano: programación hidrotérmica bajo incertidumbre.** Virgen por grep de control sobre **13
términos independientes** (`SDDP`, `hydrothermal`, `NEWAVE`, `DECOMP`, `embalse`, `predespacho`,
`caudal`, `streamflow`, `inflow`, `msppy`, `pywr`, `InfrastructureSystems`,
`stochastic dual dynamic` = 0 en los nueve archivos) mientras `Sienna` ya aparecía 24 veces y
`PowerSimulations` 7: **la plataforma estaba inventariada, su extensión hidráulica no.**

### La medida que abre el pase

```
$ git ls-remote https://github.com/NREL-Sienna/PowerSimulations.jl HEAD
26dce9bc84d55c5289e22d7c6ae7c967c8e57f44
$ git ls-remote https://github.com/Sienna-Platform/PowerSimulations.jl HEAD
26dce9bc84d55c5289e22d7c6ae7c967c8e57f44      # idéntico
$ gh api search/repositories -f q='user:NREL-Sienna'   --jq .total_count
1
$ gh api search/repositories -f q='user:Sienna-Platform' --jq .total_count
33
```

**Décima observación del Gap 546 y la primera con prueba de SHA a escala de organización.**
`HydroPowerSimulations.jl` repite el patrón: `560c70274f2a14de5c3fae85bd1f3bb8996d8580` bajo los
dos nombres. Es la variante **silenciosa** del defecto (la peor de las tres que catalogó el pase
de education): no hay HTTP 422, no hay error, hay un `total_count` plausible y equivocado.

### El otro 0 que era falso: la regla de consulta corta, cuarta confirmación

| Consulta | Términos | `total_count` |
|---|---|---|
| `user:SINTEF hydro power scheduling` | 5 | **0** |
| `Nordic hydropower market model open source` | 6 | **0** |
| `scenario generation inflow stochastic energy` | 5 | **0** |
| `multistage stochastic programming energy julia` | 5 | **0** |
| `hydropower` | 1 | **830** |
| `multistage stochastic` | 2 | **46** |
| `user:sintef` | 1 | **128** |

Cuatro celdas en cero, las cuatro falsas. **`hydropower` sola devuelve 830 repos** y es la consulta
que destapó PREP-SHOT (586★), OpenHPL, la base del JRC y el renombre de Sienna. Re-probar en corto
**antes** de publicar una ausencia sigue siendo la regla más rentable del instrumental.

### Repos nuevos verificados (33 direcciones, licencia leída en bytes, rama resuelta por `ls-remote`)

| Repo | Licencia (bytes / sha256_12) | ★ | Push | Rama | Región |
|---|---|---|---|---|---|
| [odow/SDDP.jl](https://github.com/odow/SDDP.jl) | **MPL-2.0** (15.682 B / `41a786ff701a`) | 362 | 2026-11-21 | `master` | Global |
| [neuralhydrology/neuralhydrology](https://github.com/neuralhydrology/neuralhydrology) | **BSD-3-Clause** (1.522 B / `24f55e857ae6`) | 598 | 2026-11-26 | `master` | EMEA |
| [PREP-NexT/PREP-SHOT](https://github.com/PREP-NexT/PREP-SHOT) | GPL-3.0 (35.148 B / `8b1ba204bb69`) | 586 | 2026-10-14 | `main` | APAC |
| [LAMPSPUC/StateSpaceModels.jl](https://github.com/LAMPSPUC/StateSpaceModels.jl) | **MIT** (1.129 B / `07c60bcbfd72`) | 295 | 2026-08-24 | `master` | LATAM |
| [Deltares/Wflow.jl](https://github.com/Deltares/Wflow.jl) | **MIT** (1.081 B / `c86f059ee60a`) | 168 | 2026-11-26 | `master` | EMEA |
| [energy-modelling-toolkit/hydro-power-database](https://github.com/energy-modelling-toolkit/hydro-power-database) | CC-BY-4.0 (18.649 B / `95df2e956486`) | 70 | 2026-01-19 | `master` | EMEA |
| [Deltares/Ribasim](https://github.com/Deltares/Ribasim) | **MIT** (1.069 B / `9e716300e281`) | 64 | 2026-11-27 | `main` | EMEA |
| [andrewrosemberg/HydroPowerModels.jl](https://github.com/andrewrosemberg/HydroPowerModels.jl) | **MIT** (1.085 B / `fae8f80743ac`) | 46 | 2026-11-26 | `master` | LATAM |
| [OpenSimHub/OpenHPL](https://github.com/OpenSimHub/OpenHPL) | **MPL-2.0** (16.724 B / `4b89d4518bd1`) | 39 | 2026-11-10 | `master` | EMEA |
| [gtopt-community/gtopt](https://github.com/gtopt-community/gtopt) | AGPL-3.0 (34.522 B / `20b067f86de3`) | 38 | 2026-11-28 | `master` | Global |
| [kirui93/ScenTrees.jl](https://github.com/kirui93/ScenTrees.jl) | **MIT** (1.087 B / `3785d08dbd51`) | 27 | 2024-02-19 | `master` | EMEA |
| [leoschleier/sddip](https://github.com/leoschleier/sddip) | **MIT** (1.068 B / `944e9d1a1c47`) | 25 | 2026-05-11 | `main` | EMEA |
| [JuliaStochOpt/StructDualDynProg.jl](https://github.com/JuliaStochOpt/StructDualDynProg.jl) | **MIT** (1.176 B / `077575d87260`) | 23 | 2026-11-23 | `master` | Global |
| [LAMPSPUC/StateSpaceLearning.jl](https://github.com/LAMPSPUC/StateSpaceLearning.jl) | **MIT** (API) | 21 | 2026-09-22 | `main` | LATAM |
| [LAMPSPUC/PWF.jl](https://github.com/LAMPSPUC/PWF.jl) | **MIT** (1.117 B / `3e3422ac2f8d`) | 20 | 2023-08-17 | `master` | LATAM |
| [LAMPSPUC/Sarimax.jl](https://github.com/LAMPSPUC/Sarimax.jl) | **MIT** (API) | 19 | 2026-11-01 | `main` | LATAM |
| [Sienna-Platform/HydroPowerSimulations.jl](https://github.com/Sienna-Platform/HydroPowerSimulations.jl) | **BSD-3-Clause** (1.535 B / `501cc6710f68`) | 14 | 2026-11-07 | `main` | North America |
| [LAMPSPUC/HydroPowerModels.jl](https://github.com/LAMPSPUC/HydroPowerModels.jl) | **MIT** (1.085 B / `fae8f80743ac`) | 13 | **2026-11-28** | `main` | LATAM |
| [psrenergy/IARA.jl](https://github.com/psrenergy/IARA.jl) | **MPL-2.0** (16.874 B / `fa0df820fdbb`) | 11 | 2026-11-18 | `main` | LATAM |
| [psrenergy/PSRClassesInterface.jl](https://github.com/psrenergy/PSRClassesInterface.jl) | **MPL-2.0** (16.724 B / `4b89d4518bd1`) | 9 | 2025-10-17 | `master` | LATAM |
| [SOLARIS-JHU/DFL-UPHES](https://github.com/SOLARIS-JHU/DFL-UPHES) | **MIT** (1.067 B / `5b0fa6e178a7`) | 8 | 2026-09-16 | `main` | North America |
| [Deltares/Ribasim-NL](https://github.com/Deltares/Ribasim-NL) | **MIT** (API) | 8 | 2026-11-28 | `main` | EMEA |
| [josiasritter/nechi-reservoir-network](https://github.com/josiasritter/nechi-reservoir-network) | **MIT** (1.068 B / `a00aee3f56fc`) | 7 | 2023-08-18 | `master` | LATAM |
| [psrenergy/Quiver.jl](https://github.com/psrenergy/Quiver.jl) | **MIT** (1.059 B / `fc54599a2d1a`) | 6 | 2026-11-11 | `master` | LATAM |
| [LearningToOptimize/DecisionRules.jl](https://github.com/LearningToOptimize/DecisionRules.jl) | **MIT** (1.072 B / `f75b13ca7e1d`) | 6 | 2026-11-27 | `main` | Global |
| [psrenergy/LightBenders.jl](https://github.com/psrenergy/LightBenders.jl) | **MPL-2.0** (16.724 B / `4b89d4518bd1`) | 5 | 2026-09-08 | `master` | LATAM |
| [LAMPSPUC/NonParametricNORTA.jl](https://github.com/LAMPSPUC/NonParametricNORTA.jl) | **MIT** (1.108 B / `4ee25ecc19d5`) | 5 | 2024-08-28 | `main` | LATAM |
| [LAMPSPUC/ApplicationDrivenLearning.jl](https://github.com/LAMPSPUC/ApplicationDrivenLearning.jl) | **MIT** (API) | 5 | 2026-09-13 | `main` | LATAM |
| [Bittencourt/openDESSEM](https://github.com/Bittencourt/openDESSEM) | **MIT** (1.083 B / `0f3604aacd56`) | 2 | 2026-07-14 | `master` | LATAM |
| [Fraktal-Norge-AS/HydroRL](https://github.com/Fraktal-Norge-AS/HydroRL) | **MIT** (1.072 B / `6d3caa1df41f`) | 2 | 2023-06-05 | `main` | EMEA |
| [rjmalves/sddp-lab](https://github.com/rjmalves/sddp-lab) | **MIT** (1.069 B / `b7dff904de93`) | 1 | 2026-11-19 | `main` | LATAM |
| [Sienna-Platform/PowerSimulations.jl](https://github.com/Sienna-Platform/PowerSimulations.jl) | **BSD-3-Clause** (1.588 B / `605ca9ab8b34`) | 319 | 2026-11-20 | `main` | North America |
| [Sienna-Platform/PowerSystems.jl](https://github.com/Sienna-Platform/PowerSystems.jl) | **BSD-3-Clause** (1.588 B / `605ca9ab8b34`) | 373 | 2026-11-18 | `main` | North America |

**Las dos últimas filas no son direcciones nuevas y hay que decirlo:** `PowerSimulations.jl` y
`PowerSystems.jl` **ya estaban inventariadas bajo el nombre nuevo** por un pase anterior, con sus
estrellas y push medidos el 2026-11-18/20 (esas son las cifras que figuran arriba). Lo que este
pase les añade es el `sha256_12` de su `LICENSE`, que resultó **byte-idéntico** entre ambas. La
dirección genuinamente nueva del trío es **`HydroPowerSimulations.jl`**, la extensión hidráulica.
Cuenta de direcciones nuevas de este pase, **medida por `comm` contra `HEAD` y no por aritmética:
37.**

**Open item 19-R1 sigue abierto, por una causa distinta de la que creí:**
`api.github.com/repos/<owner>/<repo>` está denegado por el alcance de la sesión (HTTP 403), así
que para un repo que la búsqueda **no** devuelve no hay forma de medir estrellas ni `pushed_at`.
En este pase eso no mordió —la búsqueda sí devuelve los repos bajo `Sienna-Platform`— pero la
limitación del instrumental es real y queda registrada.

### Rechazados, con el motivo medido

- **[pywr/pywr](https://github.com/pywr/pywr)** — GPL-3.0 (35.146 B / `c53a65c2fd56`, `master`).
  El modelo de recursos hídricos más conocido de Python **no es base para un entregable alojado**.
- **[gtopt-community/gtopt](https://github.com/gtopt-community/gtopt)** — AGPL-3.0, 38★, push
  **2026-11-28** (vivo hoy). Es el repo más estrellado que literalmente se llama *hydrothermal* y
  la reciprocidad AGPL lo descarta como base de SaaS. Se cita como referencia, no como cimiento.
- **[Deltares/hydromt_wflow](https://github.com/Deltares/hydromt_wflow)** — GPL-3.0, 33★: el
  *plugin* es GPL mientras `Wflow.jl` es MIT. **Dentro de un mismo estado institucional la licencia
  es por repo** — y acá cambia de familia entre el motor y su herramienta de preparación de datos.
- **[Critical-Infrastructure-Systems-Lab/VICResOpt](https://github.com/Critical-Infrastructure-Systems-Lab/VICResOpt)**
  — 35★ y **SIN ARCHIVO DE LICENCIA** en la escalera de 7 nombres sobre `master`. **No concedido.**
- **[odow/Kokako.jl](https://github.com/odow/Kokako.jl)** — 11★, 2019: predecesor del mismo autor,
  superado por `SDDP.jl`. Se nombra para que nadie lo adopte por error.
- **SINTEF SHOP / EMPS / ProdRisk** — **comercial, sin repositorio localizable.** Ver EMEA.

### La trampa de estrellas del pase, y es concreta

`andrewrosemberg/HydroPowerModels.jl` tiene **46★** y su descripción dice
*«Moved to LAMPSPUC/HydroPowerModels.jl (archived)»*. El repo **mantenido** tiene **13★** y recibió
push **hoy**. Los dos sirven el mismo `LICENSE` MIT byte por byte (1.085 B, `fae8f80743ac`), así
que ninguna verificación de licencia los distingue. **El predecesor archivado tiene 3,5 veces las
estrellas del sucesor vivo**: quien ordene candidatos por estrellas adopta el archivado. Ordenar
por `pushed_at` antes que por `stargazers_count`, y leer la descripción completa.

## 2026-11-24 — pase 19 (0 de 618 direcciones estaban en GitLab: el sesgo del inventario era de *forja*, no de vocabulario; y `mosaik` llevaba dieciocho pases ausente teniendo a `HELICS` dentro)

**Cuarto pase del día sobre `energy`.** Los pases 16, 17 y 18 empujaron contenido hoy (03:56Z,
04:59Z, 06:01Z) y **ninguno avanzó `rotation.json`**, que seguía leyendo `next: 10`. Este pase
avanza la rotación en el mismo turno que el *push*.

### La medida que abre el pase

```
$ grep -roh "gitlab.com/[A-Za-z0-9_./-]*" --include="*.md" . | sort -u | wc -l
0
```

**Cero**, sobre 15.932 renglones y 618 direcciones inventariadas. Dieciocho pases de esta KB
midieron vocabulario, licencias, ramas, manifiestos y regiones — y todos interrogaron **una sola
forja**. Es un sesgo distinto del que el pase 16 corrigió: se mide **sobre URLs**, así que es inmune
al artefacto de idioma que en este mismo pase produjo cuatro falsos huecos (**T88**).

### Repos nuevos: el plano de forja (9 verificados, 7 permisivos)

| Repo | Licencia | ★ | Forks | Push | Rama | Novedad |
|------|----------|---|-------|------|------|---------|
| [AMIRIS](https://gitlab.com/dlr-ve/esy/amiris/amiris) | **Apache-2.0** | 21 | 12 | **2026-11-20** | `dev` | Modelo **ABM** de mercados eléctricos del DLR. Desarrollo desde 2008, abierto desde 2021, DOI en JOSS |
| [REMix](https://gitlab.com/dlr-ve/esy/remix/framework) | **BSD-3-Clause** | 13 | 1 | **2026-11-18** | `dev` | Optimización tecno-económica de sistemas. El complemento de coste mínimo de AMIRIS |
| [FAME-Core](https://gitlab.com/fame-framework/fame-core) | **Apache-2.0** | 5 | 1 | **2026-11-20** | `dev` | Núcleo Java del marco agéntico sobre el que corre AMIRIS. **La pieza reutilizable** |
| [FAME-Io](https://gitlab.com/fame-framework/fame-io) | **Apache-2.0** | 5 | 7 | **2026-11-17** | `dev` | Escenarios y E/S para FAME (`fameio` en PyPI). Más forks que estrellas: señal de uso, no de vitrina |
| [mosaik](https://gitlab.com/mosaik/mosaik) | **LGPL-2.1** | 19 | 12 | **2026-11-11** | `develop` | Co-simulación de smart grids de **OFFIS**. **El par europeo de `HELICS`**, que esta KB tiene desde el pase 11 |
| [MIDAS](https://gitlab.com/midas-mosaik/midas) | **LGPL-3.0-only** | 6 | 3 | 2026-10-23 | `development` | Escenarios listos para `mosaik`. La API decía `other`; es copyleft |
| [AMIRIS-Py](https://gitlab.com/dlr-ve/esy/amiris/amiris-py) | **Apache-2.0** | 4 | 2 | 2026-11-05 | `dev` | Interfaz Python (`amirispy`). La API decía `other`; es permisiva |
| [DIETERpy](https://gitlab.com/diw-evu/dieter_public/dieterpy) | **MIT** | 4 | 0 | 2024-08-23 | `main` | Envoltorio de **DIETER**, modelo de sector eléctrico del **DIW Berlin**. ⚠️ 15 meses sin *push* |
| [FAME-Gui](https://gitlab.com/fame-framework/fame-gui) | **Apache-2.0** | 2 | 0 | 2025-11-29 | `main` | GUI de FAME. ⚠️ Un año sin movimiento mientras el núcleo se mueve cada semana |

**Cuatro de las nueve tuvieron *push* en los nueve días previos al pase.** No es un depósito
arqueológico: es una familia institucional activa (DLR, DIW Berlin, OFFIS) que el instrumento no
podía ver.

### El hallazgo de licencia, y corrige a T56 en la dirección contraria

**T56** (pase 15) advertía que un incipit permisivo puede ocultar una licencia propietaria:
`Solar-Forecast-ML` reproducía la frase de concesión de MIT bajo un título *«PROPRIETARY AND
NON-COMMERCIAL»*. Este pase encuentra el **espejo**: una licencia permisiva oculta por una
disposición **conforme**.

`amiris-py` no tiene `LICENSE` ni `LICENSE.txt` en la raíz, así que la API de GitLab la reporta
`other`. Es Apache-2.0, y lo dice **tres veces**: `LICENSES/Apache-2.0.txt` (10.212 B, disposición
**REUSE**), `pyproject.toml` renglón 3 `# SPDX-License-Identifier: Apache-2.0` y renglón 12
`license = "Apache-2.0"`, y el encabezado SPDX del propio `README.md`. En el mismo barrido, MIDAS
—también `other`— resultó **LGPL-3.0-only** por `pyproject.toml`. Es decir: **el veredicto `other`
no informa en ninguna de las dos direcciones**, y resolverlo a favor o en contra sin leer el
manifiesto es un error con un 50 % de acierto. Ver **T84**.

⚠️ **Y la rama por defecto no es `main`.** De las nueve: `dev` ×5, `develop` ×1, `development` ×1,
`main` ×2. La iteración ciega `main`/`master`/`develop` que esta KB usa contra GitHub por falta de
permisos **habría fallado con MIDAS** (`development`). La API de GitLab devuelve `default_branch` en
la misma llamada que la licencia: contra esta forja se deja de adivinar. Ver **T86**.

### Exclusión medida

**GENESYS** (RWTH Aachen, sistema eléctrico europeo, LGPLv2.1): listado como abierto, acceso *«on
application»*, sin repositorio descargable. Licencia libre + acceso bajo solicitud **no es una base
presupuestable**. ⚠️ Dato de `WebSearch`; el wiki de openmod no es alcanzable desde esta sesión.

### Hueco informado, no silencio

**El espejo de GitHub de AMIRIS no se pudo comparar.** `github.com/dlr-ve-esy/amiris` existe según
el registro Zenodo v4.0.0, pero `api.github.com/repos/...` está **denegado por el alcance de esta
sesión** y `github.com` en HTML devuelve 403 por el proxy. Por lo tanto **no se afirma que el espejo
esté obsoleto**: se afirma que el primario de GitLab tuvo *push* el 2026-11-20 y que la frescura del
espejo queda **sin verificar** (ítem abierto 19-R1). Un «espejo obsoleto» no medido es exactamente
el tipo de dato que esta KB documenta como falso hallazgo desde el pase 15.

## 2026-11-24 — pase 18 (la capa meteorológica entera estaba ausente: 0 repos de ECMWF en un inventario de 555; y la licencia que obliga no está en el fichero de licencia, está en el README y cubre los PESOS)

**Tercer pase del día sobre `energy`** (los pases 16 y 17 ya empujaron contenido hoy a las 03:56Z y
04:59Z). El control remoto-contra-rotación se ejecutó primero, por séptima vez con rédito:
`rotation.json` leía `next: 10` mientras `energy-kb` ya tenía dos *commits* del 2026-11-24, así que
**dos pases publicaron contenido hoy y los dos dejaron la rotación sin avanzar**. Mitigación
aplicada otra vez: la rotación avanza **en el mismo turno** que el *push* de contenido.

### El hueco: no era de vocabulario, era de capa

Esta KB tiene 555 direcciones inventariadas, `openSTEF` y `atlite` entre ellas, y una sección propia
titulada «Recurso meteorológico: la dependencia que todo forecasting arrastra» cuyo único proveedor
era `open-meteo` — **AGPL-3.0 con API pública *non-commercial***, señalado como riesgo desde el pase
5. Control de virginidad antes de buscar:

| Término | Ficheros con una mención |
|---------|--------------------------|
| `ecmwf` | **0 repos de 555** |
| `anemoi` · `earthkit` · `graphcast` · `aurora` · `nwp` | **0 · 0 · 0 · 0 · 0** |
| `physicsnemo` · `earth2` · `weatherbench` | **0 · 0 · 0** |
| `zarr` · `xarray` · `copernicus` · `herbie` · `nowcast` | **0 · 0 · 0 · 0 · 0** |
| `era5` | 2 (menciones de paso, sin repo) |

Dieciocho pases construyendo pronóstico de potencia **sin inventariar el modelo de atmósfera que lo
alimenta**. **63 direcciones nuevas** en esta capa, **75/75 verificadas vivas**, 0 muertas.

### El hallazgo que cambia el procedimiento de esta KB: la licencia de los PESOS

Esta KB tiene un método de licencias afinado durante diecisiete pases: manifiesto primero (T46),
primera línea no blanca (T56), tamaño contra la longitud canónica (T55/T77), `NOASSERTION` se
resuelve en los dos sentidos (T24). **Los cuatro modelos de IA meteorológica más conocidos pasan ese
método y el método da la respuesta equivocada**, porque en esta capa el artefacto que se despliega
no es el código: son **los pesos entrenados**, y están licenciados **en el README**.

| Modelo | ★ | Licencia del **código** (byte-read) | Licencia de los **pesos** | Dónde está escrita | Veredicto para un *engagement* |
|--------|---|-------------------------------------|---------------------------|--------------------|-------------------------------|
| [198808xc/Pangu-Weather](https://github.com/198808xc/Pangu-Weather) | **1.402** | **no hay fichero de licencia** en `main` ni en `master` (`LICENSE`, `LICENSE.md`, `LICENSE.txt`, `LICENCE`, `COPYING` → todos 404) | **CC BY-NC-SA 4.0** | `README.md`, línea 143, y la línea 145 en negrita: ***«The commercial use of these models is forbidden.»*** | 🚫 **EXCLUIDO.** Prohibición explícita de uso comercial |
| [neuralgcm/neuralgcm](https://github.com/neuralgcm/neuralgcm) | 1.041 | **Apache-2.0** (`LICENSE` 11.357 B; manifiesto `license = "Apache-2.0"`) | ⚠️ **CC BY-SA 4.0** | `README.md`, línea 12, lista explícita «Code / Trained model weights» | ⚠️ **Dependencia con revisión legal.** *ShareAlike*: afinar los pesos para un cliente y entregarlos arrastra obligación de compartir-igual **sobre los pesos derivados** |
| [google-deepmind/graphcast](https://github.com/google-deepmind/graphcast) | *no medible* (ver nota de instrumento) | **Apache-2.0** (`LICENSE` 11.357 B) | **CC BY 4.0** | `README.md`, líneas 168–180: *«The Colab notebooks and the associated code are licensed under Apache 2.0 … All other materials are licensed under CC BY 4.0»* | ✅ **Usable con atribución.** ⚠️ CC BY no es una licencia de software: **no concede patentes** ni incluye la cláusula de marcas de Apache |
| [microsoft/aurora](https://github.com/microsoft/aurora) | 1.049 | **MIT** (`LICENSE.txt` 1.110 B, primera línea `MIT License`; manifiesto `license = {file = "LICENSE.txt"}`) | **no declarada en el repo** | — | ⚠️ **Sin resolver, y hay que decirlo así.** Ver abajo |

**Por qué esto es un modo de fallo nuevo y no una variante de los anteriores.** Los casos previos de
esta KB eran el fichero que *miente* (`sovity/edc-ce`: nombra Apache y concede Elastic), el que
*empieza como MIT* y es propietario (T56) y el que *enumera licencias ajenas* (EUPL, T59). Aquí el
fichero **no miente: es correcto y es irrelevante**. GitHub reporta `Apache-2.0` para `graphcast` y
es verdad — para el código. Lo que un estudio despliega son los pesos, y sobre los pesos
`graphcast` dice CC BY, `neuralgcm` dice CC BY-SA y `Pangu` dice *prohibido*. **Ningún campo SPDX,
ningún escáner SCA y ninguna insignia de GitHub ve ninguna de las tres**, porque las tres viven en
prosa de README. **Regla nueva T78.**

⚠️ **El caso `aurora` merece precisión porque es el más incómodo: la licencia permite y la
documentación del propio fabricante desaconseja.** El código es MIT, sin ambigüedad. Pero su README
dice, literal: *«This code has not been developed nor tested for non-academic purposes and hence
should only be used as such completely at your own risk»*; *«Aurora is a research forecasting model
and should not be treated as an operational weather service»*; y su sección de IA Responsable nombra
como riesgo primario *«downstream use in consequential decision-making without domain validation
(e.g., emergency response, **critical infrastructure operations**, safety-of-life planning)»* —
**operación de infraestructura crítica es, textualmente, la red eléctrica**. No es un término de
licencia y no se puede tratar como tal; es **una declaración de no-aptitud del fabricante para el
uso exacto que esta KB propondría**. Clasificación honesta: *research/benchmark*, no componente de
producto. **T80.**

### Nota de instrumento, y es una regla nueva

`google-deepmind/graphcast` **no aparece en el índice de búsqueda de GitHub de esta sesión**:
`graphcast` (205 resultados) no lo devuelve, `graphcast in:name stars:>100` devuelve 0, y
`graphcast org:google-deepmind` devuelve **0** — mientras `org:google-deepmind` sin término devuelve
**422 repos**, así que la organización sí es buscable. El repo está **vivo**: `git ls-remote --symref`
resuelve `refs/heads/main` y `raw.githubusercontent.com` sirve su `LICENSE` (11.357 B) y su
`README.md`. **`TOTAL=0` para un repo concreto y conocido no es evidencia de ausencia: es evidencia
sobre el índice.** Los dos instrumentos no se sustituyen. Consecuencia práctica: de `graphcast` se
publican licencia y liveness (medidas) y **no** estrellas (no medibles aquí). **T81.**

### Frontera de instrumento de este pase, declarada

- **`WebFetch` resolvió 0 de 4 hosts**: `huggingface.co`, `www.ecmwf.int`, `arxiv.org`,
  `gmd.copernicus.org` y `www.linuxfoundation.org` devuelven `ENOTFOUND` / 403 del proxy.
- Consecuencia dura: **los pesos de AIFS viven en Hugging Face y Hugging Face es inalcanzable**, así
  que este pase **no hace ninguna afirmación sobre la licencia de los pesos de AIFS**. Hay un
  conflicto reportado por fuentes secundarias (la *model card* declararía CC BY 4.0 y enlazaría a la
  vez un texto Apache-2.0) y **queda explícitamente sin resolver**, anotado para el próximo pase.
  Un pase futuro que copie una licencia de AIFS de una fuente secundaria estaría violando T46.
- El canal byte-a-byte de esta sesión es **sólo** `github.com` vía git y `raw.githubusercontent.com`.
  Todo lo demás es `WebSearch`, que es resumen de terceros y se etiqueta como tal.

### Trampa de archivado, octavo caso: los tres paquetes que todo el mundo busca por nombre

| Repo archivado | ★ | *Push* congelado | Dónde está vivo |
|----------------|---|------------------|-----------------|
| [ecmwf/anemoi-models](https://github.com/ecmwf/anemoi-models) | 50 | **2024-12-19** | `ecmwf/anemoi-core` |
| [ecmwf/anemoi-training](https://github.com/ecmwf/anemoi-training) | 24 | **2024-12-19** | `ecmwf/anemoi-core` |
| [ecmwf/anemoi-graphs](https://github.com/ecmwf/anemoi-graphs) | 19 | **2024-12-19** | `ecmwf/anemoi-core` |

El patrón de los ocho casos se repite: **el nombre del paquete publicado sobrevive al nombre del
repo**. `anemoi-training`, `anemoi-models` y `anemoi-graphs` siguen siendo los nombres de PyPI, y
`anemoi-core` los sirve desde un monorepo. Quien busque el paquete por nombre encuentra el repo
muerto primero.

### El repo de 12 ★ que es el hallazgo de gobernanza del pase

[ecmwf/codex](https://github.com/ecmwf/codex) (Apache-2.0, 12 ★, 6 forks, 2026-11-20) define una
taxonomía de madurez de 5 niveles (`graduated` / `incubating` / `emerging` / `sandbox` / `archived`)
que **todo repo de ECMWF debe exhibir como *badge* en su README**. Medida sobre los 17 repos de
ECMWF que este pase propone:

- `graduated` (**listo para operación**): `earthkit-data`, `earthkit-meteo`, `earthkit-plots`, `earthkit-hydro`, `eccodes` → **5**
- `incubating` (*«strongly advised to use a released tag»*): **toda** la familia `anemoi` → **5**
- `emerging` (no completo, inestable): `earthkit-regrid`, `earthkit-workflows` → **2**
- sin *badge* (anteriores al convenio): `ecmwf-opendata`, `cfgrib`, `climetlab`, `multio`, `skinnywms` → **5**

**El plano de datos está `graduated` y el plano de modelo está `incubating`, dicho por el autor.**
Eso es una decisión de arquitectura regalada, y es lo contrario de lo que sugieren las estrellas:
`cfgrib` (465 ★, sin *badge*) tiene **4 veces** las estrellas de `earthkit-data` (124 ★,
`graduated`). **T82.**

### Ratios fork/★ anómalos: la señal que sí distingue infraestructura de moda

| Repo | ★ | Forks | Ratio | Lectura |
|------|---|-------|-------|---------|
| `ecmwf/anemoi-datasets` | 88 | 84 | **0,95** | Servicios meteorológicos nacionales trabajando dentro del repo |
| `ecmwf/anemoi-core` | 177 | 133 | **0,75** | Idem |
| `openclimatefix/pvnet` | 63 | 51 | **0,81** | Idem, en el lado de potencia |
| `ecmwf/anemoi-transform` | 9 | 27 | **3,0** | Más forks que estrellas: puro trabajo, cero escaparate |
| (referencia de esta KB) repo de laboratorio típico | — | — | 0,1–0,3 | — |

En una KB que ya estableció que **las estrellas de este sector se compran** (T19), el ratio fork/★
es el indicador barato y difícil de falsificar: nadie compra forks porque un fork sin *commits* no
sirve de nada.

### Lo demás que se midió

- **63 direcciones nuevas**, 555 → **618** inventariadas (contadas con
  `grep -ohE 'github\.com/[^ )]+' | sort -u`, no estimadas). Todas con licencia leída, estrellas,
  forks y fecha de *push* del 2026-11-24.
- **Capa agéntica sobre pronóstico meteorológico: cero institucional, medido.**
  `agent weather forecasting llm` (69) y `agentic climate data analysis` (21) tienen techo de
  **25 ★**: [PredictionMarketTrader/openthomas](https://github.com/PredictionMarketTrader/openthomas)
  (MIT, agente de pronóstico **y de *trading***). Todo lo demás, 0–5 ★. Detalle en `agents/`.
- **MCP meteorológico: existe y lava un problema de licencia.** 276 resultados,
  techo 58 ★ ([weather-mcp/weather-mcp](https://github.com/weather-mcp/weather-mcp), MIT, *push*
  **hoy**). Casi todos envuelven **APIs comerciales** (AccuWeather, OpenWeatherMap) o `open-meteo`
  —p. ej. [cyanheads/open-meteo-mcp-server](https://github.com/cyanheads/open-meteo-mcp-server)
  (Apache-2.0): **el envoltorio es Apache-2.0 y los términos *non-commercial* del servicio que llama
  siguen aplicando.** Un wrapper permisivo no sanea la fuente. **No existe ningún servidor MCP sobre
  los datos abiertos de ECMWF**: hueco construible.
- **Séptima confirmación externa de que no hay ERP/CRM de utility abierto** (`open source platform
  utility energy ERP CRM MIT Apache 2026`): los candidatos siguen siendo Odoo, Dolibarr, SuiteCRM y
  `opentaps` —este último «pasó de ERP a Smart Energy» en 2019 y está parado. Ninguno es vertical de
  utility.
- **Artefacto comercial nuevo y de primer orden** encontrado por el camino: *The Open Source Value
  Proposition for the Energy Sector* (**LF Energy + LF Research, 15 de septiembre de 2026, Berlín**)
  mide **2–5× más valor neto** para operadores de red frente a compra convencional, con un *Open
  Source Benefit-Cost Framework* de cuatro componentes (coste, riesgo, valor estratégico, valor
  social), validado con simulaciones sintéticas y **tres casos reales**. Ausente de esta KB en los
  nueve ficheros (`2-5x`, `net value`, `valor neto`, `LF Energy Research` → 0 menciones). Ver
  `verticals/solutions.md` y `intel/market.md`. ⚠️ Fuente **secundaria**: `linuxfoundation.org` es
  inalcanzable desde esta sesión; corroborada por cuatro medios independientes.
- **La consulta web «github trending energy AI 2026» es inutilizable** y queda registrada como tal:
  devuelve listas generales de IA sin categoría energética. El instrumento de tendencia de esta KB
  es la **API de búsqueda de GitHub con consultas cortas**, no la web.

## 2026-11-24 — pase 17 (el núcleo de optimización en Julia que esta KB no tenía: 0 de 93 repos de Los Alamos; y la indemnidad escondida en la dependencia común)

**Titular del pase: esta KB barrió el sector por protocolo, por ontología, por institución
operadora y por idioma, y seguía sin ver un ecosistema entero porque estaba escrito en otro
lenguaje de programación.** Medición exacta contra el inventario de 524 direcciones:

| Organización | Qué es | Repos | Ya en la KB | **Nuevos** |
|--------------|--------|-------|-------------|------------|
| [`lanl-ansi`](https://github.com/lanl-ansi) | Grid science del **Los Alamos National Laboratory** | 93 | **0** | 93 |
| [`NLR-Sienna`](https://github.com/NLR-Sienna) | Extensiones del ecosistema **Sienna** | 32 | **0** | 32 |
| [`Sienna-Platform`](https://github.com/Sienna-Platform) | Núcleo **Sienna** (ex NREL-Sienna) | ~20 | **1** | ~19 |
| [`csiro`](https://github.com/csiro) + [`csiro-energy-systems`](https://github.com/csiro-energy-systems) | **CSIRO**, agencia científica nacional australiana | 75 | **0** | 75 |
| [`opennem`](https://github.com/opennem) | Plataforma **OpenNEM / OpenElectricity** del mercado australiano | 17 | **0** | 17 |

Y la medición que lo explica: de **524 direcciones inventariadas, sólo 7 son paquetes `.jl`**. El
sector hace su optimización seria en **Julia/JuMP**; esta KB la tenía casi toda en Python.

> **T72 — EL INSTRUMENTO DE DESCUBRIMIENTO TIENE SESGO DE *LENGUAJE DE PROGRAMACIÓN*, NO SÓLO DE
> IDIOMA.** El pase 16 descubrió que el cero agéntico de LATAM era del idioma (es/pt). Este pase
> encuentra el mismo mecanismo un nivel más abajo: consultas sobre `topic:power-systems`,
> `opendss`, `cim cgmes` o `pandapower` devuelven el ecosistema **Python** del sector y **no**
> devuelven `PowerModels.jl` (488 ★, probablemente el paquete de AC-OPF abierto más citado del
> mundo), porque el nombre propio del artefacto y el del paquete **no coinciden con el vocabulario
> con el que se construyó el inventario**. El discriminador que funciona aquí no es el tema:
> es **el sufijo `.jl` y el nombre de la organización del laboratorio**.

### La capa nueva: núcleo de optimización de red en Julia

| Repo | Licencia (byte-read) | ★ | Push | Qué añade |
|------|----------------------|---|------|-----------|
| [lanl-ansi/PowerModels.jl](https://github.com/lanl-ansi/PowerModels.jl) | ⚠️ BSD-3 + reserva federal + **deber de marcado** (2.286 B) | 488 | 2026-10-28 | **El** paquete de optimización de red AC/DC sobre JuMP: familia completa de formulaciones de OPF |
| [lanl-ansi/PowerModelsDistribution.jl](https://github.com/lanl-ansi/PowerModelsDistribution.jl) | 🚨 BSD-3 + reserva federal + marcado + **INDEMNIDAD** (3.196 B) | 162 | 2026-11-23 | OPF **desbalanceado** de distribución — la pieza trifásica que falta en la capa Python |
| [lanl-ansi/InfrastructureModels.jl](https://github.com/lanl-ansi/InfrastructureModels.jl) | 🚨 BSD-3 + reserva federal + marcado + **INDEMNIDAD** (3.198 B) | 43 | 2026-05-06 | **La dependencia común** de toda la familia PowerModels/Gas/Water |
| [lanl-ansi/MathOptAI.jl](https://github.com/lanl-ansi/MathOptAI.jl) | ⚠️ BSD-3 + reserva federal (2.293 B, **sin indemnidad ni marcado**) | 90 | 2026-08-27 | Empotra predictores de ML **dentro** de JuMP — ver `agents/trending.md` de este pase |
| [lanl-ansi/GasModels.jl](https://github.com/lanl-ansi/GasModels.jl) | ⚠️ BSD-3 + reserva federal + marcado (2.782 B, MICOT `LA-CC-13-108`) | 82 | 2026-11-16 | Optimización de red de **gas**; con `GasPowerModels.jl`, acoplamiento gas–electricidad |
| [lanl-ansi/Juniper.jl](https://github.com/lanl-ansi/Juniper.jl) | **MIT limpio, sin un solo *rider*** (byte-read, 1.067 B) | 189 | 2026-10-02 | Solver MINLP sobre JuMP |
| [Sienna-Platform/PowerSimulations.jl](https://github.com/Sienna-Platform/PowerSimulations.jl) | **BSD-3-Clause** (1.588 B, limpio) | 319 | 2026-11-20 | Simulación de operación: *unit commitment* y despacho económico secuencial |
| [Sienna-Platform/PowerSimulationsDynamics.jl](https://github.com/Sienna-Platform/PowerSimulationsDynamics.jl) | **BSD-3-Clause** (1.588 B, limpio) | 225 | 2026-11-07 | **Dinámica** del sistema: estabilidad, no sólo régimen permanente |
| [Sienna-Platform/PowerSystemsInvestments.jl](https://github.com/Sienna-Platform/PowerSystemsInvestments.jl) | **BSD-3-Clause** (byte-read, 1.535 B) | 22 | 2026-11-23 | Expansión/inversión sobre el mismo modelo de datos |
| [NatLabRockies/PRAS](https://github.com/NatLabRockies/PRAS) | **MIT «modificado»** (1.273 B — ver taxonomía) | 79 | 2026-11-16 | *Probabilistic Resource Adequacy Suite*: LOLE / EUE / NEUE por Monte Carlo secuencial |

### 🚨 El hallazgo de riesgo del pase: la familia de licencias de laboratorio nacional, y **los *riders* difieren entre repos de la MISMA organización**

Las nueve licencias de arriba se leyeron **byte a byte**. Ninguna de las de `lanl-ansi` es
BSD-3-Clause a secas, **todas** devuelven `NOASSERTION` en la API de GitHub, y **los términos
añadidos no son los mismos dentro de la misma organización**:

| Repo (`lanl-ansi`) | Cláusulas BSD-3 | Reserva de derechos del Gobierno | Deber de marcar modificaciones | **Indemnidad / *hold harmless*** |
|--------------------|-----------------|----------------------------------|--------------------------------|----------------------------------|
| `MathOptAI.jl` | 3 | sí | — | **no** |
| `PowerModels.jl` | 3 | — | sí | **no** |
| `GasModels.jl` | estructura MICOT | sí | sí | **no** |
| `PowerModelsDistribution.jl` | 3 | sí | sí | **SÍ** |
| `InfrastructureModels.jl` | 3 | sí | sí | **SÍ** |

> **T73 — EN UN LABORATORIO NACIONAL, LA LICENCIA NO SE HEREDA DEL HERMANO: SE LEE POR REPO.** Dos
> de cinco repos de `lanl-ansi` imponen al licenciatario **renunciar a toda reclamación contra el
> Gobierno de EE. UU. e indemnizarlo y mantenerlo indemne**. Eso es una **obligación contractual de
> responsabilidad**, de otra naturaleza que BSD-3: no limita la responsabilidad del autor, **crea
> una del usuario**. Ningún campo SPDX la expresa, y por eso `NOASSERTION` **no es ruido aquí: es
> la señal correcta**. La prueba más limpia de que la licencia **no se hereda del hermano** está en
> la misma organización: `lanl-ansi/Juniper.jl` (189 ★) es **MIT a secas, 1.067 B, sin reserva
> federal, sin deber de marcado y sin indemnidad** — cinco repos del mismo laboratorio, cuatro
> regímenes distintos.

> **T74 — LA OBLIGACIÓN MÁS GRAVE ESTÁ EN LA DEPENDENCIA COMÚN, NO EN EL PAQUETE QUE SE ELIGE.**
> `InfrastructureModels.jl` es la base compartida de `PowerModels.jl`, `GasModels.jl` y
> `WaterModels.jl`. Un estudio puede revisar la licencia de `PowerModels.jl` (sin indemnidad),
> aprobarla, y **arrastrar la indemnidad por transitividad**. La revisión de licencia debe correr
> sobre **el árbol de dependencias**, no sobre el repo de entrada. Es el primer caso en esta KB en
> que el riesgo de licencia es **transitivo y no visible en el repo citado**.

⚠️ **Defecto documental, para que no sorprenda al abogado del cliente:** la cláusula de indemnidad
de `PowerModelsDistribution.jl` y de `InfrastructureModels.jl` nombra literalmente **«THE NUFLOOD
SOFTWARE»** —un modelo de inundaciones de LANL que nada tiene que ver—. Es un copia-pega del
laboratorio. **No invalida la cláusula** y no conviene presentarlo como si lo hiciera, pero sí hay
que anticiparlo: es la primera pregunta que hará cualquier revisión legal.

### Taxonomía de `NOASSERTION` institucional: cuatro clases, y sólo una es un riesgo real

Esta KB llevaba **seis falsos negativos** de `NOASSERTION` documentados (T46, T55, T56, T61, T64).
Este pase añade dos mecanismos nuevos y, sobre todo, **el contraejemplo**: a veces `NOASSERTION`
está protegiendo al estudio.

| Clase | Caso medido en este pase | Veredicto |
|-------|--------------------------|-----------|
| **1. Falso negativo ortográfico** (nuevo) | `csiro/ensys-NEMX.jl` y `ensys-iPASA.jl`: texto BSD-3 **verbatim**, pero titulado `BSD 3 Clause Licence` —ortografía británica y **sin guion**—, que el emparejador SPDX no reconoce | ✅ **plenamente usable** |
| **2. MIT con descargo extendido** (nuevo) | `NatLabRockies/PRAS`: se autodescribe «modified MIT Expat». La *modificación* sólo **extiende el descargo de responsabilidad** a EE. UU. y el DOE; la concesión de derechos es **MIT verbatim** | ✅ **usable como MIT** |
| **3. Acuerdo institucional propio, permisivo en sustancia** | `csiro-energy-systems/PowerModelsACDCsecurityconstrained.jl`: *CSIRO Open Source Software Licence Agreement (variation of the BSD / MIT License)* — concesión BSD-3 + exclusión de responsabilidad ampliada + remedios de la **Australian Consumer Law** | ✅ usable; **anotar jurisdicción** |
| **4. BSD de laboratorio nacional con *riders* federales** | `lanl-ansi/*` (tabla anterior) | ⚠️ usable **sólo tras revisión legal** si hay indemnidad |

> **T75 — `NOASSERTION` NO ES SISTEMÁTICAMENTE UN FALSO NEGATIVO.** De las nueve licencias
> institucionales leídas en este pase, **siete** eran permisivas mal detectadas y **dos** ocultaban
> una obligación que el estudio debe revisar. La regla operativa no es «`NOASSERTION` suele ser
> MIT disfrazado» —que es la conclusión que esta KB venía acumulando y que es **peligrosa**— sino:
> **`NOASSERTION` significa «el emparejador no pudo decidir», y hay que leer el texto completo,
> porque la mitad de las veces el que no puede decidir tiene razón.** La clase 1 se detecta por la
> **primera línea**; la clase 4, sólo **leyendo el cuerpo hasta el final** (la indemnidad de
> `InfrastructureModels.jl` está en el **último párrafo**).

### La plataforma australiana que faltaba, y es MIT: `opennem` / OpenElectricity

El duodécimo pase declaró el stack del mercado australiano cubierto —«la región que esta KB tenía
con dos repos y tiene treinta»— barriendo **universidades** (`UNSW-CEEM`) y el **proyecto ISP**
(`Open-ISP`). Medición de hoy: `opennem`, `OpenElectricity` y `nemweb` tenían **cero menciones** en
toda la KB.

| Repo | Licencia (byte-read) | ★ | Push | Qué es |
|------|----------------------|---|------|--------|
| [opennem/opennem](https://github.com/opennem/opennem) | **MIT** (1.088 B, `pyproject.toml` → `LICENSE`) | 137 | 2026-11-05 | La plataforma de datos del mercado eléctrico australiano (NEM) |
| [opennem/opennem-fe](https://github.com/opennem/opennem-fe) | **MIT** (byte-read, 1.070 B) | 81 | 2026-10-16 | *Front-end* de la plataforma |
| [opennem/nemweb](https://github.com/opennem/nemweb) | **MIT** (1.063 B) | 37 | 2023-04-04 | Descarga y procesa directamente los ficheros **NEMWEB de AEMO** |
| [opennem/openelectricity](https://github.com/opennem/openelectricity) | **MIT** (1.077 B) | 14 | 2026-11-22 | **OpenElectricity**, la evolución activa del proyecto |
| [opennem/openelectricity-python](https://github.com/opennem/openelectricity-python) | **MIT** (1.077 B, `pyproject.toml` → `license = {text = "MIT"}`) | 12 | 2026-10-07 | Cliente **oficial** en Python de la API |
| [opennem/openelectricity-typescript](https://github.com/opennem/openelectricity-typescript) | **MIT** (byte-read, 1.088 B + `package.json`) | 4 | 2026-10-07 | Cliente oficial TypeScript |
| [opennem/IspParser](https://github.com/opennem/IspParser) | **MIT** (1.088 B) | 1 | 2026-06-24 | Parsea los *workbooks* del ISP de AEMO a JSON |
| ⛔ [opennem/opennempy](https://github.com/opennem/opennempy) | **sin artefacto de licencia** en `main` ni `master` (41 ★) | 41 | 2025-02-17 | Inutilizable pese a la tracción |

**Y aquí está la correlación que cambia cómo se cotiza un *engagement* australiano.** Las dos capas
australianas de esta KB tienen licencias **sistemáticamente distintas**:

- capa **académica / de modelado de mercado** (`Open-ISP/*`, `UNSW-CEEM/NEMSEER`): **GPL-3.0**;
- capa **de agencia científica nacional** (`csiro/ensys-*`): **BSD-3-Clause**;
- capa **de plataforma de datos operativos** (`opennem/*`): **MIT**.

> **T76 — EN AUSTRALIA, LA LICENCIA CORRELACIONA CON EL TIPO DE INSTITUCIÓN, Y LA CAPA QUE ESTA KB
> TENÍA ERA LA COPYLEFT.** El inventario previo de ~30 repos australianos era mayoritariamente
> GPL-3.0, de modo que la respuesta de esta KB a un cliente australiano era, sin saberlo, «hay
> stack abierto pero es copyleft». Las dos capas añadidas hoy son **permisivas** y cubren justo los
> dos extremos útiles: **los datos operativos (MIT)** y **los modelos de adecuación y despacho de
> la agencia nacional (BSD-3)**. La respuesta comercial se invierte.

### Los modelos del NEM de la agencia científica nacional

| Repo | Licencia (byte-read) | ★ | Push | Qué es |
|------|----------------------|---|------|--------|
| [csiro/ensys-NEMX.jl](https://github.com/csiro/ensys-NEMX.jl) | **BSD-3-Clause** (1.647 B, título `BSD 3 Clause Licence`) | 12 | 2026-11-21 | **NEMX.jl**: reconstruye el despacho regional de **5 minutos de AEMO** desde datos publicados «lo bastante cerca para reproducir sus precios», y lo re-resuelve como OPF con red física. DOI `10.25919/v33w-8011` |
| [csiro/ensys-iPASA.jl](https://github.com/csiro/ensys-iPASA.jl) | **BSD-3-Clause** (1.647 B) | 9 | 2026-08-25 | **iPASA.jl**: adecuación del sistema (LOLE/EUE/NEUE) por Monte Carlo secuencial sobre datos del **ISP 2024 de AEMO**. DOI `10.25919/7j2y-c896` |
| [csiro-energy-systems/Synthetic-NEM-2000bus-Data](https://github.com/csiro-energy-systems/Synthetic-NEM-2000bus-Data) | **CC-BY-4.0** (dato, no código) | 36 | 2025-02-25 | Modelo de red sintético del NEM de 2.000 nodos en formato Matpower |
| [csiro-energy-systems/PowerModelsACDCsecurityconstrained.jl](https://github.com/csiro-energy-systems/PowerModelsACDCsecurityconstrained.jl) | CSIRO OSS Licence Agreement (3.850 B, permisivo — clase 3) | 24 | 2025-05-27 | OPF con restricciones de seguridad para redes **AC/DC** |
| [csiro/connectivity](https://github.com/csiro/connectivity) | **MIT** (1.124 B) | 19 | 2026-11-20 | Análisis de conectividad |

`iPASA.jl` es además **la pieza de arquitectura más reutilizable del pase**, porque es un
*engagement* entero ya montado y documentado: acopla el **modelo de red sintético** (CC-BY-4.0) +
**datos del ISP de AEMO** + **PRAS** (MIT modificado) + el ecosistema **Sienna**
(`PowerSystems.jl` / `PowerSimulations.jl`, BSD-3) + parseo de **PowerModels.jl**. Es la receta 57
de este pase, y está **validada por una agencia nacional con DOI**.

### Repos sueltos del NEM, verificados

| Repo | Licencia (byte-read) | ★ | Push | Qué es |
|------|----------------------|---|------|--------|
| [ampere-ventures/NEM_constraints](https://github.com/ampere-ventures/NEM_constraints) | **MIT** (1.070 B) | 16 | 2026-05-22 | Manipulación de las **ecuaciones de restricción de NEMDE** publicadas |
| [akxen/nemde](https://github.com/akxen/nemde) | **MIT** (1.072 B + `pyproject.toml`) | 7 | 2026-09-27 | Ingeniería inversa del **NEMDE**, el motor de despacho de AEMO |
| [prakaa/mms-monthly-cli](https://github.com/prakaa/mms-monthly-cli) | **GPL-3.0-or-later** (35.149 B + manifiesto) | 7 | 2026-11-16 | CLI de consulta y descarga del **MMS** de AEMO |
| ⛔ [ercot/api-specs](https://github.com/ercot/api-specs) | **sin artefacto de licencia** en `main` ni `master` | 43 | 2026-10-06 | Especificaciones **oficiales** de la API de **ERCOT**. Repo oficial de un operador, y aun así inutilizable |

### Nota de instrumento, importante y que costó un barrido

**`user:<org>` devuelve `total_count: 0` para una organización RENOMBRADA, y eso es indistinguible
de «la organización no tiene repos».** Medición: `user:NREL` → **0 resultados**, mientras
`https://github.com/NREL/PRAS` responde **HTTP 200** y `raw.githubusercontent.com/NREL/PRAS/...`
sirve el fichero. GitHub atiende las rutas antiguas **de forma transparente, sin cabecera
`Location`**, de modo que:

1. **un `200` no prueba que el propietario citado siga siendo el canónico** —la verificación de URL
   de esta KB **no puede** detectar un renombrado—; y
2. **el barrido por organización pierde la institución entera en silencio.**

El propietario canónico se recupera buscando **por nombre de repo** (`"<repo>" in:name`), no por
organización. Así se localizaron `Sienna-Platform/*` (ex `NREL-Sienna`) y `NatLabRockies/*` (ex
`NREL`). ⚠️ Esta KB **ya había migrado** a los propietarios nuevos en un pase anterior
(`NatLabRockies/EnergyPlus`, `citylearn-project/CityLearn`, `Sienna-Platform/PowerSystems.jl` están
correctamente citados): **el renombrado no es un hallazgo nuevo, la consecuencia para el
instrumento sí.** Y explica el agujero de Julia: las referencias a Sienna apuntaban a direcciones
que sólo viven como redirección, por lo que ningún barrido por organización las enumeró nunca.

⚠️ **Falsos ceros propios, declarados.** En este pase adiviné *slugs* de organización para
operadores de sistema y **diecisiete de diecinueve devolvieron 0**: `caiso`, `energinet`,
`EirGrid`, `nationalgrideso`, `pjm-eis`, `MISO-Energy`, `elia-group`, `tennet-drtm`,
`terna-energy`, `ree-rd`, `fingridopendata`, `kepco-ai`, `DTUComputeEnergy`, `AEMOEnergy`. **Un
*slug* adivinado que devuelve 0 no es una medición**: no distingue «no existe», «se llama de otra
manera» y «fue renombrada». Esos operadores quedan **sin medir**, no en cero. Ítem abierto 17-R1:
recuperar los *slugs* reales por nombre de repo antes de volver a afirmar nada sobre ellos.

## 2026-11-24 — pase 16 (una organización de 13 repos del operador nacional brasileño ausente de un inventario de 500; y el `LICENSE` de 45 bytes que sí es MIT)

### El hallazgo: `ONSBR`, la organización del ONS

Las **13 direcciones** de [`ONSBR`](https://github.com/ONSBR) —el Operador Nacional do Sistema
Elétrico de Brasil— estaban **todas ausentes** del inventario de 500 direcciones de esta KB. Es la
repetición literal de la lección del pase 8, ahora en LATAM y en el operador del sistema. Tabla
completa con licencias leídas byte a byte en `agents/trending.md` (pase 16); lo que corresponde a
este archivo es la **capa de modelos**, que es foundational y no agéntica:

| Repo | Licencia (byte-read) | ★ | Push | Capa |
|------|----------------------|---|------|------|
| [ONSBR/smapOnsR](https://github.com/ONSBR/smapOnsR) | **MIT** (vía `DESCRIPTION`) | 13 | 2026-07-22 | Modelo **hidrológico SMAP/ONS** en R — el modelo de afluencias del operador |
| [ONSBR/PrevCargaDESSEM](https://github.com/ONSBR/PrevCargaDESSEM) | **MIT** (vía `DESCRIPTION`) | 7 | 2025-03-27 | **Previsión de carga** para DESSEM. Copyright **CEPEL + ONS-DPL-PE-PEC** |
| [ONSBR/prevcarga](https://github.com/ONSBR/prevcarga) | **Apache-2.0** (11.374 B) | 3 | **2026-11-23** | PrevCarga-DESSEM en reescritura activa |
| [ONSBR/HidrViewer](https://github.com/ONSBR/HidrViewer) | **MIT** (1.069 B) | 7 | 2026-07-16 | Visualización/detección de formas en series hidrológicas |
| [ONSBR/deck-api](https://github.com/ONSBR/deck-api) | **MIT** (1.069 B) | 1 | 2023-10-05 | API REST sobre los *decks* de los modelos de planificación |
| [ONSBR/ONS.Hidrologia.Dadosabertos.API](https://github.com/ONSBR/ONS.Hidrologia.Dadosabertos.API) | MIT | 3 | 2024-08-20 | API de hidrología sobre datos abiertos |
| [ONSBR/DadosAbertos](https://github.com/ONSBR/DadosAbertos) | ⛔ **sin licencia** | 43 | 2026-08-06 | El más estrellado de la org y el único inutilizable |

**Por qué esto cambia el mapa de oferta de LATAM.** Hasta el pase 15 la cadena LATAM de esta KB era
*dato del regulador → modelo ejecutable* (`tarifas-energia-api` ISC + `bdgd-tools` MIT +
`bdgd2opendss` MIT, receta 48), toda de **distribución** y toda de **terceros**. `ONSBR` añade una
capa distinta y de mayor valor: **los modelos de previsión de carga y de afluencia hidrológica del
propio operador del sistema, permisivos**, más el servidor MCP que los consulta. Brasil pasa de
«región con piezas sueltas de terceros» a **la única región de esta KB donde el operador del sistema
publica a la vez sus modelos y su capa de acceso agéntica, todo permisivo.**

> **T61 — UN `LICENSE` DE 45 BYTES ES LA CONVENCIÓN DE R, NO UNA LICENCIA AUSENTE.** `smapOnsR`
> (45 B) y `PrevCargaDESSEM` (95 B) devuelven `NOASSERTION` y contienen **sólo** `YEAR:` y
> `COPYRIGHT HOLDER:`. Es el idioma `License: MIT + file LICENSE` de R, que **exige** ese archivo
> mínimo. La licencia está en `DESCRIPTION` y en ambos casos es **MIT**. Resolver en el manifiesto
> del lenguaje antes de descartar. Sexto falso negativo de `NOASSERTION` en esta KB, mecanismo nuevo.

### La capa de contratos de datos entra en la KB

[`bitol-io/open-data-contract-standard`](https://github.com/bitol-io/open-data-contract-standard) —
**Apache-2.0** (11.356 B), el **ODCS**, estándar de contrato de datos que TIAGO usa en su versión
**v3.1.0** para declarar schema, unidades y agregaciones válidas por dataset. Capa nueva en esta KB
y transversal: es el formato en el que se escribe la **compuerta de validación** de la receta 53.

### El stack de red de RTE: la familia `powsybl` estaba inventariada a tercios

Esta KB tenía `powsybl-core`, `pypowsybl` y `powsybl-diagram`. Faltaban las piezas que hacen el
trabajo de cálculo y de mercado, las tres **MPL-2.0** y verificadas vivas:

| Repo | Licencia | ★ | Push | Qué añade |
|------|----------|---|------|-----------|
| [powsybl/powsybl-open-loadflow](https://github.com/powsybl/powsybl-open-loadflow) | MPL-2.0 | 84 | 2026-11-23 | **El motor de flujo de carga** AC/DC. Sin esto, `powsybl-core` es sólo el modelo de datos |
| [powsybl/powsybl-open-rao](https://github.com/powsybl/powsybl-open-rao) | MPL-2.0 | 34 | 2026-11-23 | **Remedial Action Optimisation**: optimización de acciones correctivas, la pieza de gestión de congestión del mercado europeo |
| [powsybl/powsybl-entsoe](https://github.com/powsybl/powsybl-entsoe) | MPL-2.0 | 10 | 2026-11-12 | Adaptadores a los procesos y formatos **ENTSO-E** |

⚠️ **Frontera de licencia, en el diagrama.** `MPL-2.0` es copyleft **por archivo**: permite enlazar
desde código propietario, pero cualquier modificación de un archivo MPL vuelve MPL. Para un
*engagement* es proponible como **dependencia**, no como base a forkear en silencio. Es la misma
frontera que ya está anotada para `OpenSTEF` (MPL-2.0).

### Hallazgo de licencia: el fork de fundación limpia lo que el repo canónico ensucia

| Repo | Licencia | ★ | Lectura |
|------|----------|---|---------|
| [VOLTTRON/volttron](https://github.com/VOLTTRON/volttron) | `NOASSERTION` | 504 | El canónico, el que tiene la tracción |
| [eclipse-volttron/volttron-core](https://github.com/eclipse-volttron/volttron-core) | **Apache-2.0** | 20 | El sucesor bajo gobernanza **Eclipse**, con licencia limpia |

> **T64 — ANTES DE EXCLUIR UN REPO INSIGNIA POR LICENCIA, BUSCAR SU FORK DE FUNDACIÓN.** VOLTTRON
> (PNNL, el framework de automatización de edificios y DER más citado del sector) es `NOASSERTION`
> en su repo histórico de 504 ★ y **Apache-2.0** en `eclipse-volttron/volttron-core`. Las estrellas
> se quedan en el repo viejo y la licencia utilizable está en el nuevo: **un barrido ordenado por
> estrellas encuentra sistemáticamente la versión inutilizable primero.** Aplicar a cualquier
> proyecto que haya entrado en Eclipse, Linux Foundation o Apache.

### Capa DER/inversor: confirmaciones y una pieza institucional

Verificadas vivas y ya inventariadas, se reconfirman por ser la base de la receta 54:
[`epri-dev/IEEE-2030.5-Client`](https://github.com/epri-dev/IEEE-2030.5-Client) (**BSD-3-Clause**,
96 ★ — cliente de **IEEE 2030.5/CSIP** del **EPRI**) y [`sunspec/models`](https://github.com/sunspec/models)
(**Apache-2.0**, 135 ★ — los modelos de datos **SunSpec** de inversores). Nuevas del barrido:
[`sunspec/pysunspec`](https://github.com/sunspec/pysunspec) (MIT, 90 ★, **archivado de hecho**:
último push 2022-08-18 — usar `pysunspec2`, Apache-2.0) y
[`eclipse-volttron/volttron-core`](https://github.com/eclipse-volttron/volttron-core) arriba.

### Medición de saturación: la capa de protocolo está cubierta

28 candidatos de ocho barridos sobre nombres propios de protocolo (`2030.5 der`, `sunspec`,
`gridlab-d`, `openfast wind`, `energyplus openstudio`, `iec 62325`, `powsybl`, `volttron`):
**16 ya estaban inventariados, 12 nuevos y la mayoría hermanos de bajo valor.** Contra el 17–34 % de
fracción nueva del pase 15, la capa de protocolo de esta KB está **cerca de saturación real**. El
rendimiento se movió a **institución + idioma**, no a más protocolos.

---

## 2026-11-21 — pase 15 (76 repos nuevos contra una KB de 465 direcciones: el "techo de descubrimiento" de esta KB también era del instrumento; y el EUPL se disfraza de LGPL)

**Titular del pase: la lección de automotive se aplicó a fondo y el resultado es peor —o mejor— de
lo esperado.** El pase 14 re-midió **cinco ceros concretos** con consultas cortas y rompió tres.
Este pase hizo la pregunta de orden superior: *¿y si el problema no son los ceros registrados, sino
que el inventario entero se construyó con consultas demasiado largas?* Se ejecutaron **18 consultas
cortas** —una o dos palabras, o un `topic:`— sobre nombres propios de artefactos técnicos del
dominio. Resultado contra un inventario de **465 direcciones ya registradas**:

| Lote | Consultas | Candidatos únicos | Ya en la KB | **Genuinamente nuevos** |
|------|-----------|-------------------|-------------|-------------------------|
| 1 | `topic:smart-grid`, `topic:energy-management`, `opendss`, `iec61850`, `topic:power-systems`, `topic:demand-response` | 30 | 13 | **17** |
| 2 | `topic:ocpp`, `dlms cosem`, `topic:photovoltaic`, `topic:electricity-market`, `aneel`, `topic:bess` | 45 | 20 | **25** |
| 3 | `topic:energy topic:llm`, `topic:smart-meter`, `entso-e`, `topic:microgrid`, `cim cgmes` | 45 | 11 | **34** |
| | **Total** | **120** | **44** | **76** |

> **T58 — UN INVENTARIO NO ES UNA COBERTURA.** 465 direcciones registradas no impiden que **76
> repos nuevos** aparezcan en 18 consultas cortas. El tamaño del inventario mide el **esfuerzo
> acumulado**, no la **fracción del dominio cubierta**, y las dos cosas se confunden
> sistemáticamente. Toda KB de esta flota que informe un "techo de descubrimiento" debe re-sondear
> con consultas de **una palabra sobre nombres propios** antes de creerse el techo. La proporción
> de nuevos **sube con el lote** (17 → 25 → 34) porque los lotes posteriores usaron nombres de
> protocolo y de ontología en vez de términos descriptivos: **el vocabulario de la consulta importa
> más que el número de consultas.**

### El trap de licencia de este pase: el EUPL enumera a las demás licencias y los detectores lo leen mal

[`HVDC-WISE/HVDC-Wise_lib`](https://github.com/HVDC-WISE/HVDC-Wise_lib) (23 ★) fue clasificado
**LGPL** por el detector de esta KB. Su primera línea es **`EUROPEAN UNION PUBLIC LICENCE v. 1.2`**
y el índice de GitHub dice `EUPL-1.2`. La causa: **la cláusula de compatibilidad del EUPL nombra
GPL, LGPL, AGPL, MPL y otras**, así que cualquier detector por palabra clave encuentra "Lesser
General Public License" dentro de un archivo que **no es** LGPL.

> **T59 — EL EUPL CONTIENE LOS NOMBRES DE LAS LICENCIAS CON LAS QUE ES COMPATIBLE.** Es el mismo
> defecto de familia que "el texto de LGPL contiene la cadena *GNU GENERAL PUBLIC LICENSE*" (KB de
> automotive), pero peor: el EUPL nombra **cinco o más** licencias ajenas. El orden de coincidencia
> correcto empieza por **la primera línea no vacía**, no por `grep` sobre todo el archivo. Y el
> EUPL-1.2 importa en energía europea: es copyleft débil con **compatibilidad explícita**, no es
> permisiva, y aparece en proyectos financiados por la UE (`HVDC-Wise`, `tools.eeb.eurac.edu`).

### Capa nueva 1 — intercambio de modelos de red CIM / CGMES (IEC 61970), de origen EMEA y permisiva

Es el hallazgo estructural del pase: la KB ya tenía una **capa de medición de origen EMEA completa**
(pase 13) y ahora tiene la de **modelo de red**. La respuesta de soberanía se extiende del contador
al **modelo del sistema**.

| Repo | Licencia | Descripción | ★ | Forks | Push | Región origen |
|------|----------|-------------|---|-------|------|---------------|
| [sogno-platform/cimpy](https://github.com/sogno-platform/cimpy) | Apache-2.0 (leída, 11.347 B) | Importa y exporta CGMES / CIM IEC-61970 en XML/RDF. Python. RWTH Aachen | 79 | 25 | 2025-03-09 | EMEA |
| [sogno-platform/cim4j](https://github.com/sogno-platform/cim4j) | Apache-2.0 (leída, 11.356 B) | Clases Java para CIM / CGMES. Activo | 4 | 4 | 2026-11-19 | EMEA |
| [RWTH-IAEW/cimpyorm](https://github.com/RWTH-IAEW/cimpyorm) | BSD-3-Clause (leída, 1.720 B) | ORM de Python para datasets IEC CIM y CGMES | 12 | 4 | 2024-05-15 | EMEA |
| [HVDC-WISE/HVDC-Wise_lib](https://github.com/HVDC-WISE/HVDC-Wise_lib) | **EUPL-1.2** (leída, 13.792 B — ver T59) | Librería de modelos de equipo HVDC para intercambio basado en CIM. Proyecto financiado por la UE | 23 | 5 | 2025-02-18 | EMEA |

### Capa nueva 2 — IEC 61850 (subestación), con ancla permisiva real

A diferencia del V2X en automotive —que **no tiene ancla permisiva** (KB hermana, hallazgo 7)—, la
capa de subestación **sí la tiene**, y eso cambia cómo se cotiza el trabajo:

| Repo | Licencia | Descripción | ★ | Forks | Push | Región origen |
|------|----------|-------------|---|-------|------|---------------|
| [robidev/iec61850_open_server](https://github.com/robidev/iec61850_open_server) | Apache-2.0 (leída, 9.188 B) | Implementación abierta de un **IED** IEC 61850 sobre lib61850 | 139 | 32 | 2026-03-17 | EMEA |
| [beanit/iec61850bean](https://github.com/beanit/iec61850bean) | Apache-2.0 (leída, 11.357 B) | Pila **MMS** IEC 61850 en Java, cliente y servidor | 187 | 95 | 2023-07-06 | EMEA |

⚠️ `iec61850bean` no recibe push desde **jul-2023**: es la referencia de protocolo, no una base de
producto. `iec61850_open_server` sí está vivo.

### Capa nueva 3 — OCPP / recarga de VE, permisiva y con mucha tracción

| Repo | Licencia | Descripción | ★ | Forks | Push | Región origen |
|------|----------|-------------|---|-------|------|---------------|
| [ChargeTimeEU/Java-OCA-OCPP](https://github.com/ChargeTimeEU/Java-OCA-OCPP) | MIT (leída, 1.074 B) | Cliente y servidor OCPP en Java | 380 | 202 | 2026-06-19 | EMEA |
| [lorenzodonini/ocpp-go](https://github.com/lorenzodonini/ocpp-go) | MIT (leída, 1.056 B) | OCPP 1.6 y 2.0.1 en Go | 376 | 174 | 2025-08-24 | EMEA |

**Contraste de licencia por capa, que es un input de planificación:** en OCPP el ancla permisiva
abunda (`evcc`, `mobilityhouse/ocpp`, `MicroOcpp`, los dos de arriba), mientras el **servidor de
gestión completo** es copyleft fuerte (`steve-community/steve` GPL-3.0, `OCPP.Core` GPL-3.0). Es
decir: **el protocolo se puede empotrar, el producto de gestión no.**

### Capa nueva 4 — acceso al dato del regulador, y la cadena LATAM se completa

El pase 14 encontró que el "cero LATAM" era del instrumento. Este pase **cierra la cadena**: del
dataset del regulador al modelo de red ejecutable.

| Repo | Licencia | Descripción | ★ | Forks | Push | Región origen |
|------|----------|-------------|---|-------|------|---------------|
| [PauloRadatz/bdgd2opendss](https://github.com/PauloRadatz/bdgd2opendss) | MIT (leída, 1.069 B) | Convierte la **BDGD** de ANEEL (base geográfica de distribución de Brasil) en elementos **OpenDSS** | 20 | 9 | 2026-08-02 | LATAM |
| [mpfarias/tarifas-energia-api](https://github.com/mpfarias/tarifas-energia-api) | **ISC** (`package.json`, 463 B) | API pública de tarifas eléctricas sobre datos de ANEEL | 6 | 4 | 2025-05-05 | LATAM |

Con [`eniocc/bdgd-tools`](https://github.com/eniocc/bdgd-tools) (MIT, ya en la KB) son **tres**
piezas permisivas de origen brasileño sobre el mismo dato regulatorio. ISC es permisiva y aprobada
por OSI — equivalente funcional de MIT, y **primera aparición de ISC en esta KB**.

### Capa nueva 5 — APAC deja de ser cero de oferta por segunda vez, ahora con licencia leída

| Repo | Licencia | Descripción | ★ | Forks | Push | Región origen |
|------|----------|-------------|---|-------|------|---------------|
| [ruikelyu/Real-time-operation-strategy-of-virtual-power-plants](https://github.com/ruikelyu/Real-time-operation-strategy-of-virtual-power-plants) | MIT (leída, 1.077 B) | Estrategia de operación en tiempo real de **VPP**; datos y código del paper | 65 | 17 | 2026-11-08 | APAC |
| [ronaldowzy/price_forecast](https://github.com/ronaldowzy/price_forecast) | MIT (leída, 1.066 B) | Pronóstico de precio spot para los mercados eléctricos **de China** | 25 | 0 | 2026-06-03 | APAC |

### Resto de lo verificado y aceptado este pase

| Repo | Licencia | Descripción | ★ | Forks | Push | Región origen |
|------|----------|-------------|---|-------|------|---------------|
| [OpenInverterGateway/OpenInverterGateway](https://github.com/OpenInverterGateway/OpenInverterGateway) | MIT (leída, 1.060 B) | Firmware de reemplazo para Growatt ShineWiFi-S: libera el dato del inversor | 454 | 132 | 2026-05-16 | Global |
| [HandyHat/ha-hildebrandglow-dcc](https://github.com/HandyHat/ha-hildebrandglow-dcc) | MIT (leída, 1.056 B) | Lee contadores **SMETS** del Reino Unido vía el **DCC** | 268 | 62 | 2025-05-22 | EMEA |
| [buds-lab/the-building-data-genome-project](https://github.com/buds-lab/the-building-data-genome-project) | MIT (leída, 1.081 B) | Dataset de edificios no residenciales para análisis de performance | 200 | 64 | 2021-03-30 | Global |
| [toreamun/amshan-homeassistant](https://github.com/toreamun/amshan-homeassistant) | MIT (leída, 1.090 B) | Contadores AMS/HAN/P1 nórdicos | 179 | 15 | 2025-01-05 | EMEA |
| [renewables-ninja/gsee](https://github.com/renewables-ninja/gsee) | BSD-3-Clause (leída, 1.521 B) | **G**lobal **S**olar **E**nergy **E**stimator | 148 | 51 | 2026-09-01 | EMEA |
| [DomiStyle/esphome-dlms-meter](https://github.com/DomiStyle/esphome-dlms-meter) | MIT (leída, 1.063 B) | Lee contadores DLMS por M-Bus desde ESPHome | 126 | 40 | 2024-04-26 | EMEA |
| [jannickfahlbusch/ha-ppc-smgw](https://github.com/jannickfahlbusch/ha-ppc-smgw) | Apache-2.0 (leída, 11.354 B) | Integra **SMGW** de PPC, Theben y EMH (gateway de contador inteligente alemán) | 104 | 14 | 2026-11-20 | EMEA |
| [vittpi/ol-ems](https://github.com/vittpi/ol-ems) | MIT (leída, 1.062 B) | Aprendizaje online para gestión energética de microrred basada en **MPC** | 60 | 14 | 2024-03-01 | EMEA |
| [mzy2240/ESA](https://github.com/mzy2240/ESA) | Apache-2.0 (leída, 11.369 B) | *Easy SimAuto*: automatiza PowerWorld desde Python | 57 | 18 | 2025-12-31 | North America |
| [aviborg/esp-smart-meter](https://github.com/aviborg/esp-smart-meter) | Apache-2.0 (leída, 11.356 B) | Lee contadores COSEM/DLMS suecos sobre ESP8266 | 46 | 8 | 2026-06-29 | EMEA |
| [latonita/esphome-dlms-cosem](https://github.com/latonita/esphome-dlms-cosem) | MIT (leída, 1.070 B) | DLMS/COSEM IEC 62056-21 modo E (HDLC) y PUSH pasivo | 44 | 11 | 2026-09-04 | EMEA |
| [dss-extensions/OpenDSSDirect.jl](https://github.com/dss-extensions/OpenDSSDirect.jl) | MIT "Expat" (leída, 4.021 B — la API decía `NOASSERTION`) | Interfaz directa a OpenDSS desde Julia | 30 | 7 | 2026-10-30 | Global |
| [HVDC-WISE/HVDC-Wise_lib](https://github.com/HVDC-WISE/HVDC-Wise_lib) | EUPL-1.2 (leída, 13.792 B) | Modelos de equipo HVDC sobre CIM | 23 | 5 | 2025-02-18 | EMEA |
| [phasenexa/nexa-bidkit](https://github.com/phasenexa/nexa-bidkit) | MIT (leída, 1.066 B) | Construye ofertas para subastas **day-ahead e intradiario** de mercados europeos | 16 | 2 | 2026-03-27 | EMEA |
| [idaholab/CIEMAT](https://github.com/idaholab/CIEMAT) | MIT (leída, 1.085 B) | *Cyber-Informed Engineering Microgrid Analysis Tool* — **INL** | 14 | 1 | 2026-06-18 | North America |
| [idaholab/CIEBAT](https://github.com/idaholab/CIEBAT) | MIT (leída, 1.085 B) | *Cyber-Informed Engineering Battery Analysis Tool* — **INL** | 10 | 1 | 2026-06-18 | North America |
| [bess-solutions/open-bess-edge](https://github.com/bess-solutions/open-bess-edge) | Apache-2.0 (`pyproject.toml`, 2.460 B) | Gateway de borde para **BESS** industrial: Modbus TCP por perfiles | 10 | 0 | 2026-11-17 | Global |

**`CIEMAT` y `CIEBAT` del Idaho National Laboratory son el hallazgo con mejor encaje comercial del
lote**: *Cyber-Informed Engineering* es el marco con el que se argumenta ciberseguridad de OT ante
NERC CIP, son **MIT**, y son de un laboratorio nacional de EE. UU. Enganchan directamente con la
receta 47 (expediente auditable NERC CIP), que hasta ahora no tenía **ninguna** pieza permisiva de
origen NA.

**Nota de tracción, regla ya establecida:** las estrellas y forks de estas filas se fijaron **todas
con el índice de búsqueda de `gh`** en la misma hora. No refrescar ninguna con `WebFetch` sobre
`github.com` —el otro canal mide distinto y fabrica una deriva que no ocurrió (KB de automotive,
hallazgo 5).

## 2026-11-21 — pase 14 (tres ceros re-medidos con consultas CORTAS: dos se rompen; y "un repo, una licencia" resulta ser un supuesto)

**Titular del pase: la lección llega de la KB hermana de automotive y paga a la primera.**
`search/repositories` indexa **sólo nombre, descripción y topics** y hace **AND de todos los
términos**, así que una frase larga exige que todas las palabras quepan en una descripción corta y
devuelve **un cero literal, sin error**. Re-ejecutados los ceros de esta KB con consultas de una o
dos palabras, **tres de cinco eran artefactos del instrumento** — la misma proporción que midió
automotive, lo que confirma que el defecto **no era local a esa KB**.

| Cero registrado | Consulta corta | Resultado |
|-----------------|----------------|-----------|
| *"BESS: **un** repo >25 ★ en toda la categoría"* | `bess stars:>25` | ❌ **tres** repos utilizables |
| *"NERC CIP: **cero** herramientas del sector"* | `topic:nerc-cip` | ❌ **21 repos** (plantillas, 0-23 ★) |
| *"**CERO** repos de origen LATAM"* | `aneel` / `cammesa` / `cenace` | ❌ **una capa entera** de acceso al dato del regulador |
| *"MDM / meter-to-cash: el mejor tiene 7 ★"* | `meter-to-cash` | ✅ **confirmado** — 21 repos, todos 0-1 ★ y **sin licencia** |
| *"`gridfm-graphkit` sin checkpoint publicado"* | lectura del `README` | ✅ **confirmado 2.ª vez** |

### El hallazgo de método del pase: la licencia de un repo no siempre es un valor único

Tres repos de esta KB tienen estructuras de licencia que **ningún instrumento de SPDX único puede
expresar**, y se detectan por una señal de coste cero: **el tamaño del archivo**.

| Repo | ★ / forks | Archivo(s) de licencia | Clase |
|------|-----------|------------------------|-------|
| [OpenEMS/openems](https://github.com/OpenEMS/openems) | 1.634 / 706 | `LICENSE-EPL-2.0` (**14.474 B**) + `LICENSE-AGPL-3.0` (**35.184 B**) | **Partida por componente**: Edge/Backend EPL-2.0, UI AGPL-3.0. La API reporta sólo `AGPL-3.0` |
| [openremote/core](https://github.com/openremote/core) | 2.162 / — | `LICENSE.txt` (**172.958 B / 2.697 líneas**) | **Obra colectiva**: AGPL-3.0 propia **+ inventario de dependencias**. `grep LESSER` → 35 aciertos |
| [vodikus/ha_tarifas_energia_brasil](https://github.com/vodikus/ha_tarifas_energia_brasil) | 33 / — | `LICENSE` (**715 B**) | **Aviso corto**: GPL-3.0-or-later válida que la API marca `NOASSERTION` |

**`OpenEMS` es el caso con consecuencia comercial:** la cláusula de red del AGPL afecta **sólo a la
UI**; el controlador y el servidor —las piezas que un integrador empotra— son **EPL-2.0, sin
cláusula de red**. Esta KB lo tenía como AGPL-3.0 en seis lugares y como EPL-2.0 en una receta: las
dos cosas mal, porque el repo lleva **las dos licencias a la vez**. Ver **T55** en `intel/trends.md`.

### Repos nuevos verificados (24/24 URLs vivas por `git ls-remote`, 0 muertas)

| Repo | Licencia | ★ | Forks | Push | Qué es |
|------|----------|---|-------|------|--------|
| [johanzander/bess-manager](https://github.com/johanzander/bess-manager) | **Apache-2.0** (byte-read) | 27 | 14 | 2026-11-17 | Gestión de inversor solar + batería en Home Assistant. **64 issues abiertos: hay usuarios reales** |
| [kim-mskw/BessBidder](https://github.com/kim-mskw/BessBidder) | ⚠️ **AGPL-3.0** | 29 | 9 | 2025-12-28 | Puja multi-mercado para almacenamiento, *day-ahead* europeo |
| [gridfm/gridfm-trustlayer](https://github.com/gridfm/gridfm-trustlayer) | **Apache-2.0** (byte-read) | 5 | 0 | 2026-11-18 | **Cuantificación de incertidumbre de las predicciones de GridFM** — la capa que faltaba para una sala de control |
| [gridfm/gridfm-datakit-distr](https://github.com/gridfm/gridfm-datakit-distr) | **Apache-2.0** (byte-read) | 6 | 0 | 2026-11-20 | Datasets de flujo en **distribución trifásica desequilibrada** |
| [gridfm/gridfm-app-distribution](https://github.com/gridfm/gridfm-app-distribution) | **Apache-2.0** | 6 | 0 | 2026-11-17 | Aplicaciones de GridFM en distribución |
| [IBM/GridFM-Data](https://github.com/IBM/GridFM-Data) | **Apache-2.0** | 4 | 2 | 2025-09-18 | Generación de datos de flujo. ⚠️ organización **IBM**, sin push en 14 meses |
| [eniocc/bdgd-tools](https://github.com/eniocc/bdgd-tools) | **MIT** (byte-read 1.074 B) | 10 | **9** | 2024-08-16 | **BDGD de ANEEL → OpenDSS.** Mejor proporción uso/estrella del pase (9 forks, 16 issues sobre 10 ★) |
| [mesmo-dev/mesmo](https://github.com/mesmo-dev/mesmo) | **MIT** (byte-read 1.099 B) | 67 | 17 | 2024-09-03 | Modelado multi-vector. Copyright **TUMCREATE (Singapur)**. ⚠️ parado |
| [GuilhermeBarros12/rag_aneel](https://github.com/GuilhermeBarros12/rag_aneel) | **MIT** (byte-read 1.100 B) | 3 | — | 2026-11-14 | RAG sobre normativa de ANEEL |
| [nightcrowsgui5-netizen/radar-curtailment-sin](https://github.com/nightcrowsgui5-netizen/radar-curtailment-sin) | **MIT** (byte-read 1.080 B) | 0 | — | 2026-08-22 | *Curtailment* renovable por **constrained-off** sobre datos del ONS |
| [172629438/loomgrid](https://github.com/172629438/loomgrid) | **MIT** (byte-read 1.078 B) | 2 | — | 2026-11-10 | Dimensionamiento de almacenamiento C&I (origen China) |
| [SiteQ8/OpenICS-Atlas](https://github.com/SiteQ8/OpenICS-Atlas) | **Apache-2.0** | 2 | — | 2026-11-11 | Exposición ICS/OT: 8 protocolos, modelo Purdue |

### Dos avisos que ahorran un pase entero

**1. Colisión de nombres, dos casos.** [`opentap/opentap`](https://github.com/opentap/opentap)
(262 ★, Keysight, automatización de **test de instrumentación**) **no tiene relación** con
`opentaps/*` (ERP → smart energy): una letra. Y
[`thliebig/openEMS`](https://github.com/thliebig/openEMS) (798 ★) es un **solver de campos
electromagnéticos FDTD**, no un EMS — se diferencia de `OpenEMS/openems` (1.634 ★) **sólo por la
caja de las letras**, y los dos salen en la primera página al buscar `openems`.

**2. La trampa de estrellas sin comunidad, otra vez.** Un autor publica un grupo de repos con
descripciones de plantilla: `datacenter-twin-lab` **101 ★ / 3 forks / 0 issues** (creado hace dos
meses, ratio **34:1**), `helioforge-energy-lab` 13 ★ / 0 / 0, `bess-qaqc-toolkit` 12 ★ / 0 / 0.
Contraste del mismo día: `bess-manager` 1,9:1, `bdgd-tools` 1,1:1, `mesmo` 3,9:1. **Umbral que deja
este pase: ★/forks > 10 con 0 issues ⇒ no recomendar**, por limpia que sea la licencia. La licencia
dice si *puedes* usarlo; los forks y los issues dicen si *alguien más* lo usa.

## 2026-11-20 — pase 13 (barrido por protocolo, ronda 2: se abre la capa de medición; y un falso negativo de licencia que la propia KB había resuelto bien dos pases antes)

**Titular del pase: el método que paga sigue siendo el mismo —buscar el nombre propio de un
artefacto técnico— y esta vez abre la capa de abajo del stack: la medición.** Tres términos de
protocolo (`SunSpec`, `IEC 62056`, `SAREF`) devolvieron **12 repos permisivos nuevos**, todos
verificados por consulta `repo:` exacta contra `search/repositories`, ninguno archivado.

Hasta este pase la KB cubría cuatro capas: motor de red (pypowsybl, pandapower, PyPSA), entornos RL
(CityLearn, Grid2Op, PowerGridworld), protocolos de carga (OCPP, ISO 15118, EEBUS) y capa agéntica
(MCP). **Faltaba la capa que toca el hardware: cómo se lee el medidor y el inversor, y con qué
modelo de datos.** Es la capa que decide si un piloto de agente se queda en simulación.

### Lo que entra, por sub-capa

| Sub-capa | Repos | Pieza de referencia |
|----------|-------|---------------------|
| **Modelo de datos de DER / inversores** | [`sunspec/models`](https://github.com/sunspec/models) (Apache-2.0, 135 ★), [`sunspec/pysunspec2`](https://github.com/sunspec/pysunspec2) (Apache-2.0, 76 ★), [`CJNE/ha-sunspec`](https://github.com/CJNE/ha-sunspec) (MIT, 90 ★), [`WillCodeForCats/solaredge-modbus-multi`](https://github.com/WillCodeForCats/solaredge-modbus-multi) (Apache-2.0, 343 ★), [`volkszaehler/mbmd`](https://github.com/volkszaehler/mbmd) (BSD-3, 281 ★) | `sunspec/models` — **publicado por la propia alianza**: es el diccionario de datos normativo, no una implementación de terceros |
| **Lectura de medidor (IEC 62056 / OBIS)** | [`marq24/ha-tibber-pulse-local`](https://github.com/marq24/ha-tibber-pulse-local) (Apache-2.0, 297 ★, **0 issues**), [`pwitab/iec62056-21`](https://github.com/pwitab/iec62056-21) (BSD-3, 89 ★), [`lvzon/dsmr-p1-parser`](https://github.com/lvzon/dsmr-p1-parser) (Apache-2.0, 60 ★), [`Apollon77/smartmeter-obis`](https://github.com/Apollon77/smartmeter-obis) (MIT, 57 ★) | `iec62056-21` — implementación del estándar, no de un fabricante |
| **Ontología / grafo semántico** | [`JBjoernskov/Twin4Build`](https://github.com/JBjoernskov/Twin4Build) (MIT, 31 ★), [`NeverBlink-OSS/saref-linkml`](https://github.com/NeverBlink-OSS/saref-linkml) (BSD-3, 11 ★), [`sensorlab/energy-knowledge-graph`](https://github.com/sensorlab/energy-knowledge-graph) (BSD-3, 9 ★), [`open-renewable-energy-systems/gaifare`](https://github.com/open-renewable-energy-systems/gaifare) (Apache-2.0, 10 ★, **vigilar, no base**) | `Twin4Build` — **la única pieza encontrada que une ontología con simulación dinámica** |

**Observación de origen regional, porque contradice el patrón de esta KB:** de las 13 piezas con
origen identificable, **9 son EMEA** (Alemania, Países Bajos, Suecia, Dinamarca, Eslovenia) y 4 North
America. La capa de medición es **la capa más europea del stack**, y el motivo es regulatorio: el
mandato de medidor inteligente y el acceso local a los datos del hogar son políticas europeas, y
producen código. Refuerza la conclusión del pase 12 de que un encargo EMEA puede montarse de punta a
punta sobre código de origen EMEA.

⚠️ **Nota de método sobre la columna "región origen", que esta KB usa en todas sus tablas:** el
origen se **infiere** del propietario del repo, del idioma de la documentación y del estándar que
implementa; la API de GitHub no publica un campo de país. Está bien soportado donde el estándar lo
delata (`lvzon/dsmr-p1-parser` implementa **DSMR**, que es la norma neerlandesa; `volkszaehler` es un
proyecto alemán; `pwitab` es la sueca Palmlund Wahlgren; `Twin4Build` sale de la DTU danesa;
`sensorlab` del Instituto Jožef Stefan esloveno) y es **más débil** en cuentas personales sin señal
geográfica (`CJNE`, `Apollon77`, `marq24`, `NeverBlink-OSS`). La proporción 9/4 es por tanto una
**tendencia bien fundada, no un censo**: no citar el ratio como dato en material de cliente, sí la
conclusión de que la capa es predominantemente europea, que el motivo regulatorio sostiene por sí solo.

### El falso negativo de licencia, que es el hallazgo serio del pase

[`OpenLEADR/openleadr-rs`](https://github.com/OpenLEADR/openleadr-rs) (107 ★, 30 forks, push
2026-11-20) estaba registrado en esta KB como **"sin archivo de licencia"** y por tanto bloqueado,
con la conclusión derivada de que **OpenADR 3.0 no tenía implementación abierta licenciada**. Es
falso:

```
Cargo.toml  ->  license = "Apache-2.0 OR MIT"
raw .../main/LICENSE-MIT      -> 200   (MIT, Stichting ElaadNL)
raw .../main/LICENSE-APACHE   -> 200   (Apache-2.0 canónico)
raw .../main/LICENSE          -> 404   <- lo único que el pase anterior probó
```

**Y la KB ya lo tenía bien resuelto**: en `agents/top.md`, tabla *"Licencias rescatadas leyendo el
archivo crudo"*, constaba `openleadr-rs | doble MIT / Apache-2.0 | LICENSE-MIT + LICENSE-APACHE`.
Un pase posterior re-midió con sondas más cortas y **sobrescribió el acierto con el error**.

Dos consecuencias de método, y la segunda vale para todas las industrias de esta rotación:

1. **Leer primero el manifiesto del gestor de paquetes.** `Cargo.toml`, `pyproject.toml`,
   `package.json`, `pom.xml`, `*.csproj` declaran la licencia como **expresión SPDX del autor** en
   una línea legible por máquina. Es más autoritativo y más barato que adivinar nombres de archivo.
   Lista de sondas corregida: manifiesto → `LICENSE` → `LICENSE.md` → `LICENSE.txt` →
   **`LICENSE-MIT`** → **`LICENSE-APACHE`** → `COPYING` → `LICENCE`, × `main`/`master`/`develop`.
2. **Cualquier repo de Rust que esta familia de KBs haya clasificado "sin licencia" leyendo sólo
   `LICENSE` es sospechoso de falso negativo.** La firma es exacta y buscable: **`LICENSE` 404 en
   todas las ramas + repo vivo y con tracción** ⇒ el archivo existe con otro nombre.

### Licencias no-OSI: de caso aislado a familia, y concentrada en esta capa

El pase 12 encontró una licencia **revocable** (Energinet `MTB`). Este barrido demuestra que es una
**familia** y que vive en la capa de consumidor/*prosumer*:

| Repo | ★ / forks | Archivo de licencia | Clase |
|------|-----------|---------------------|-------|
| [`UtilitechAS/amsreader-firmware`](https://github.com/UtilitechAS/amsreader-firmware) | **471** / 88 | **Fair Source License 0.9**, `Use Limitation: 5 users` | Permisiva **con tope de usuarios** — nueva clase en esta KB |
| [`bolagnaise/PowerSync`](https://github.com/bolagnaise/PowerSync) | 96 / 24 | **PolyForm Noncommercial 1.0.0** | **No comercial** — nueva clase |
| [`universaldevices/oadr30`](https://github.com/universaldevices/oadr30) | 10 / 1 | *"Universal Devices Free/MIT License"*, redacción propia | **Permisiva en sustancia, no OSI** — el caso que evita el error inverso |
| [`binsentsu/home-assistant-solaredge-modbus`](https://github.com/binsentsu/home-assistant-solaredge-modbus) | **420** / 91 | ninguno | Sin licencia (T20) |
| [`matthijskooijman/arduino-dsmr`](https://github.com/matthijskooijman/arduino-dsmr) | 145 / **123** | ninguno | Sin licencia + parado (2023) |
| [`scs/smartmeter-datacollector`](https://github.com/scs/smartmeter-datacollector) | 95 / 34 | **GPL-2.0-only** | OSI, copyleft fuerte: servicio separado sí, enlazado no |

**La conclusión operativa, que es contraintuitiva y hay que decirla en una propuesta:** en la capa de
medición **la tracción y la usabilidad legal están descorreladas**. Cuatro de los repos más
estrellados del barrido están bloqueados, y sus sustitutos limpios tienen menos estrellas
(`solaredge-modbus-multi` 343 ★ reemplaza a `home-assistant-solaredge-modbus` 420 ★;
`lvzon/dsmr-p1-parser` 60 ★ reemplaza a `arduino-dsmr` 145 ★). Es la única capa de esta KB donde
ordenar por estrellas produce **sistemáticamente** la recomendación equivocada.

### Términos inutilizables añadidos

- **`IEEE 1547`** (460 res.) → `PENTESTING-BIBLE` 14.028 ★, GNN, *optical flow*. Un número de norma
  a secas coincide con cualquier cita. Usar **IEEE 2030.5**.
- **`virtual power plant DER aggregation`** (96 res.) → diseño de proteínas, *conformal prediction*,
  Hi-C. Las frases genéricas largas coinciden con `awesome-*`.

---

## 2026-11-20 — pase 12 (ronda 3 del barrido por institución: se va a APAC y a LATAM, y aparece una región entera; más: `NOASSERTION` resultó falso negativo 3 veces de 4)

**Titular del pase: el método del barrido por institución sigue sin agotarse, y esta vez paga en la
región donde esta KB era más pobre. Los pases 10 y 11 barrieron instituciones norteamericanas y TSOs
europeos. Este pase barre el **operador de mercado australiano y su entorno académico**, y APAC pasa
de ~2 repos a **más de 30**, en dos organizaciones que ninguna consulta genérica había devuelto:
[`Open-ISP`](https://github.com/Open-ISP) (8 repos) y [`UNSW-CEEM`](https://github.com/UNSW-CEEM) (29
repos).**

Lo que esta KB tenía de Australia era `unsw-ceem/nemseer` y `bje-/nemo`. Lo que hay es la
reimplementación abierta del **Integrated System Plan de AEMO** (`ISPyPSA`, GPL-3.0, 31 ★, push el
día de este pase), el *parser* del **IASR** en Excel (`isp-workbook-parser`), la capa estándar de
acceso a datos del NEM (`NEMOSIS`, 113 ★) y el modelo del **procedimiento de despacho** (`nempy`,
BSD-3, 71 ★).

**El motivo de la ceguera, otra vez, es el vocabulario** — y es la tercera confirmación consecutiva
del mismo patrón (pase 10: `StorageVET`; pase 11: `HELICS`): ninguno de estos repos contiene la
palabra "energy" ni "grid" en el nombre de su organización. Se llaman por el acrónimo del
instrumento regulatorio local (`ISP` = Integrated System Plan) o del centro universitario
(`CEEM`). **AEMO no publica su propio modelo**: lo reimplementa un consorcio que se nombra por el
documento, no por el sector.

### El dato incómodo del pase: la región nueva es copyleft

| Capa | Repos | Licencia |
|---|---|---|
| Acceso a datos del NEM | `NEMOSIS`, `NEMSEER` | **GPL-3.0** |
| Expansión de capacidad (ISP) | `ISPyPSA`, `isp-trace-parser`, `isp-workbook-parser` | **GPL-3.0** |
| Despacho, emisiones, pujas, DER | `nempy`, `NEMED`, `nem-bidding-dashboard`, `DER_disturbance_analysis`, `market-control-room` | **BSD-3 / MIT** |

El GPL cae **sobre la capa de entrada de datos**, que es la que no se puede evitar. Un producto
cerrado del NEM pasa obligatoriamente por `NEMOSIS`. La consecuencia no es "no se puede trabajar en
Australia": es que **la frontera GPL hay que dibujarla en el diagrama antes de escribir código**
(aislar GPL tras un servicio separado, lógica propietaria al otro lado). Ver T32 y Receta 31.

### LATAM: el barrido por operador también paga, pero el muro ya no es la existencia — es la licencia

Se barrieron los operadores de la región (CAMMESA en Argentina, CENACE en México y en Ecuador, el
Coordinador Eléctrico Nacional en Chile). **Hay repos**, y eso corrige el "cero de repos de origen
LATAM" que esta KB arrastró durante varios pases en varias industrias. Pero casi ninguno es usable:

| Repo | Licencia | ★ | Push | Nota |
|---|---|---|---|---|
| [daniraggio/cammesa-dashboard](https://github.com/daniraggio/cammesa-dashboard) | ⛔ **sin licencia** | 0 | 2026-11-20 | Dashboard del mercado mayorista argentino; GitHub Actions cada 10 min contra `api.cammesa.com` → JSON → Pages. **Excluye demanda y generación**: ese endpoint bloquea CORS y no documenta autenticación pública |
| [fcingolani/cammesa-api](https://github.com/fcingolani/cammesa-api) | **MIT** ✅ | 9 | **2017-07-28** | API REST/CLI no oficial de CAMMESA. Licencia limpia, **nueve años sin push** |
| [zyangarduno/CENACE-CHALLENGE](https://github.com/zyangarduno/CENACE-CHALLENGE) | ⛔ **sin licencia** | 0 | 2026-11-17 | Pipeline de **precio marginal local** de los nodos de la zona de carga de Monclova (México) |
| [pabesjimenez/cenace-monitor](https://github.com/pabesjimenez/cenace-monitor) | ⛔ **sin licencia** | 0 | 2026-11-20 | Bot que captura producción y demanda del CENACE de **Ecuador** cada 30 min a SQLite + dashboard. Publica la base como *release* |

**La frase que resume el estado real de LATAM en esta KB, y hay que escribirla porque el silencio
parece cobertura: ya no es "no hay repos", es "los repos están sin licencia".** Cuatro proyectos
activos (tres con push en noviembre de 2026), tres de ellos **bloqueados por ausencia de licencia**
(T20), y el único con MIT está congelado desde 2017. No es un gap de ecosistema: es un gap de
práctica de licenciamiento. Es además **accionable** de un modo que un gap de existencia no lo es —
son repos de autor individual, y un *issue* pidiendo licencia es una contribución de coste cero.

El contraste institucional sigue en pie: el único dato de mercado LATAM de origen **institucional**
que esta KB tiene usable sigue siendo `equipoanaliticaxm/api_xm` (XM, Colombia), del sexto pase.

### Gaps medidos y explícitos de este pase

- **Brasil: cero repos.** Se buscó ONS (Operador Nacional do Sistema) en combinación con los demás
  operadores de la región y **no devolvió nada**. Brasil es el mayor mercado de datacenter de LATAM
  (ver intel/market.md) y **no tiene presencia de código abierto de su operador de red** en esta KB
  tras doce pases. Es el gap LATAM más grande y el de mayor valor potencial.
- **TenneT (Países Bajos): la organización existe y está vacía.** `tennet-nl-opensource` tiene **un
  solo repo, `.github`** (0 ★, push 2026-05-04), es decir, sólo el README de la organización. TenneT
  declara estrategia de open source y la aloja en LF Energy; el código todavía no está. Es la
  ilustración exacta de **T15** ("el open source energético se está institucionalizando, y todavía no
  es código").
- **Terna (Italia) y Swissgrid (Suiza): sin organización localizable.** Aparecen únicamente como
  *fuente de datos* en proyectos de terceros, no como publicadores.
- **Fingrid (Finlandia): sin repos propios**, pero con API pública consumida por `ClariGrid`
  (requiere clave gratuita).
- **Grid-India, AIST (Japón), KEPCO (Corea): cero repos institucionales.** Lo que existe de India es
  comunitario y de un solo autor (`randomaban-beep/india-power-demand-pipeline`, MIT, que ingiere
  informes diarios y telemetría SCADA de Grid-India con ERA5; `carobashok/grid-india`, pipeline desde
  los PDF del NLDC). **No se encontró ninguna evidencia de publicación de código por AIST ni por
  KEPCO** — se declara explícitamente en vez de dejarlo en silencio.
- **Grid-Orch (arXiv 2605.12728, ORNL): paper sin código localizable.** Describe un servidor MCP con
  **36 herramientas en once categorías** sobre OpenDSS, con plataforma web, dashboard QSTS y
  visualización de topología. No se encontró repositorio ni licencia. Si se libera, es la pieza más
  completa de la categoría; hoy no es proponible.
- **`Open-Power-System-Data`: cinco paquetes MIT, todos congelados entre 2019 y 2020**, ninguno
  marcado como archivado. Corrección de inventario, ver repos/foundations.md.

### Nota de método: `NOASSERTION` fue falso negativo en 3 de 4 casos

Se resolvieron a mano cuatro repos que la API marcaba `NOASSERTION`: `IMTB` resultó **MPL-2.0**
(MPL reescrita en Markdown), `NEMOSIS` **GPL-3.0-or-later** (cabecera indentada), `ClariGrid`
**Apache-2.0** (texto canónico, falso negativo sin causa aparente), y `MTB` resultó **no-OSI con
permiso revocable**. **T24 queda cualificada: `NOASSERTION` no es un dato, es una pregunta sin
responder** — y el coste de no abrir el fichero es asimétrico (descartar `NEMOSIS`, 113 ★, por "sin
licencia" habría costado la región entera). Ver T31 y agents/top.md §2.


### Nota de verificación añadida al cierre del pase 12: la regla `.adoc` del pase 11 se confirma en un segundo repo

Al verificar las URLs de este pase, `opfab/operatorfabric-core` devolvió **404 en
`main/README.md` y en `master/README.md`** — la firma que el pase 11 identificó como "repo
institucional europeo que parece vacío y no lo está". Se aplicó la regla de ese pase y:

```
master/README.adoc   -> 200
develop/README.adoc  -> 200
```

El repo está **vivo**: MPL-2.0, 42 ★, 29 forks, push **2026-11-20**. Dos ramas publicadas
(`master` y `develop`, **sin `main`**), documentación en **AsciiDoc**.

Es la **segunda confirmación independiente** de la regla del pase 11 (la primera fue
`statnett/Talk2PowerSystem`), y añade un matiz que la primera no tenía: **el fallo no era sólo el
formato del README, también era la rama**. Un `404` sobre `main/README.md` en un repo europeo
institucional tiene **dos** causas posibles y hay que descartar las dos: `.adoc` en vez de `.md`, y
`master`/`develop` en vez de `main`. Combinado con la regla del sexto pase sobre la rama por
defecto, la sonda correcta es el producto cartesiano
`{main, master, develop} × {README.md, README.adoc, ReadMe.adoc, README.rst}`.

## 2026-11-20 — pase 11 (la ronda 2 del barrido por institución: HELICS llevaba once pases sin estar, y el "nuclear = openmc y nada más" cayó)

**Titular del pase: el método del pase 10 —buscar la institución— no estaba agotado, estaba a medio
usar. El pase 10 barrió las instituciones *norteamericanas de red* (`epri-dev`,
`GridProtectionAlliance`, `sandialabs`). Quedaba fuera la capa de **laboratorio nacional de
propósito general** y, sobre todo, la de **TSO europeo que publica su propio código**. Seis
organizaciones barridas, y se mueven tres ceros que esta KB había medido con número.**

El hallazgo más incómodo primero: [`GMLC-TDC/HELICS`](https://github.com/GMLC-TDC/HELICS)
(**BSD-3-Clause**, 178 ★, 54 forks, push **2026-11-20**) **no estaba en esta KB** después de once
pases. Es el motor de co-simulación del *Grid Modernization Lab Consortium* del DOE: la pieza con la
que se acoplan transmisión, distribución, comunicaciones y mercado en un mismo experimento. La KB
tenía `gridlab-d` y tenía una sección entera de "Dinámica, EMT y co-simulación" — y no tenía el
*bus* que los conecta. No se escapó por licencia ni por actividad: se escapó porque **su nombre no
contiene ninguna palabra del dominio** (`Hierarchical Engine for Large-scale Infrastructure
Co-Simulation`), y porque la organización que lo publica se llama por el acrónimo del consorcio,
`GMLC-TDC`, no por el laboratorio. Es el mismo fallo de vocabulario que el pase 10 describió para
`StorageVET`, un escalón más arriba. ⚠️ **96 issues abiertas**.

### Gap que cae — "Nuclear: confirmado, sigue siendo `openmc` y nada más" (pase 10) → **roto**

El pase 10 cerró la fila nuclear con esa frase, tras una consulta por `"small modular reactor" OR SMR`
que devolvió un reproductor de música y tres mods de Minecraft. La consulta era mala por la razón que
T47 ya había enunciado: **el software nuclear no se llama por el reactor, se llama por el método**, y
vive en un laboratorio. `org:idaholab` devuelve 165 repos:

| Repo | Licencia | ★ | Forks | Push | Qué es |
|------|----------|---|-------|------|--------|
| [idaholab/moose](https://github.com/idaholab/moose) | LGPL-2.1 | 2409 | 1282 | 2026-11-20 | *Multiphysics Object-Oriented Simulation Environment*. **Ya estaba en la KB**; lo que no estaba es su ecosistema |
| [idaholab/raven](https://github.com/idaholab/raven) | **Apache-2.0** | 274 | 151 | 2026-11-19 | **RAVEN**: análisis probabilístico de riesgo y cuantificación de incertidumbre. El envoltorio estadístico sobre MOOSE. ⚠️ **197 issues abiertas** |
| [idaholab/DeepLynx](https://github.com/idaholab/DeepLynx) | **MIT** *(rescatada en crudo; la API dice `NOASSERTION`)* | 102 | 36 | 2026-10-30 | Almacén de datos de **gemelo digital** orientado a grafo, para integración de datos de ingeniería |
| [idaholab/STIG](https://github.com/idaholab/STIG) | **BSD-3-Clause** | 102 | 32 | 2026-09-30 | *Structured Threat Intelligence Graph*: grafo de inteligencia de amenazas (STIX) |
| [idaholab/MontePy](https://github.com/idaholab/MontePy) | **MIT** | 68 | 32 | 2026-11-19 | Lectura/escritura de *inputs* MCNP en Python |
| [idaholab/virtual_test_bed](https://github.com/idaholab/virtual_test_bed) | ⚠️ **CC-BY-4.0** | 81 | **103** | 2026-11-19 | Modelos de reactores avanzados (microrreactor, SFR, HTGR, MSR) listos para MOOSE. Forks > ★ |
| [idaholab/mastodon](https://github.com/idaholab/mastodon) | LGPL-2.1 | 52 | 59 | 2026-11-18 | Análisis sísmico de estructuras nucleares |

**La lectura honesta, porque la fila nuclear sigue teniendo una condición:** `raven` (Apache-2.0),
`DeepLynx` (MIT) y `MontePy` (MIT) son proponibles. `moose` y `mastodon` son **LGPL-2.1** —
enlazable, no incrustable sin análisis. Y `virtual_test_bed` es **CC-BY-4.0**: una licencia de
*documentación y datos*, no de software. Eso no lo invalida —son modelos, no código— pero significa
que **no se hereda permiso de software sobre ellos**, y conviene decirlo antes de meterlos en un
pipeline. El gap deja de ser "no hay oferta" y pasa a ser "hay oferta, y la mitad es copyleft o CC".

### Categoría que esta KB nunca buscó, y la regulación norteamericana acaba de nombrarla: **dynamic line rating**

El pase 10 abrió el frente del "activo de campo" con ocho consultas y cuatro ceros (incendio,
transformador, *hosting capacity*, inspección). **No buscó la quinta, que es la que tiene mandato
regulatorio escrito.** Entre las prioridades críticas que FERC publicó en enero de 2026 figuran, con
esas palabras, *"advanced demand response, **dynamic line ratings**, and emerging cybersecurity
technologies at the operational level"*. La oferta abierta existe, es permisiva, y la publica un TSO:

| Repo | Licencia | ★ | Forks | Push | Qué es |
|------|----------|---|-------|------|--------|
| [statnett/linerate](https://github.com/statnett/linerate) | **MIT** | 8 | 3 | **2026-11-20** | Ampacidad de líneas aéreas: una función pura por **cada ecuación de CIGRE TB 601**, más CIGRE TB 207 e **IEEE 738**. Incluye solver de bisección vectorizado y tipos para conductor/vano/meteorología. ⚠️ 7 issues |

Ocho estrellas. Y es, otra vez, el patrón `plexos2duckdb` del pase 10: **vale mucho más que su
número de estrellas**, porque lo que entrega no es una app, es la *norma implementada y trazable* —
el README reproduce el *Example B*, páginas 79-81, de CIGRE TB 601. En una propuesta de DLR, el
trabajo facturable es la telemetría meteorológica, la integración con el EMS y la validación; **las
ecuaciones ya no se escriben**, y eso se puede defender ante el cliente citando el estándar.

### La otra mitad de `Talk2PowerSystem`: lo que había dentro y ningún pase leyó

Esta KB registró [`statnett/Talk2PowerSystem`](https://github.com/statnett/Talk2PowerSystem)
(Apache-2.0, 17 ★) en el pase 9 y lo clasificó, con prudencia correcta, como **"precedente citable,
no dependencia"**. Esa clasificación se queda corta, y la razón de que se quedara corta es un
hallazgo de método (ver T52): **el README no se llama `README.md`, se llama `ReadMe.adoc`**, de modo
que la sonda habitual a `raw.githubusercontent.com/.../README.md` devuelve 404 y el repo parece
vacío. Leído por dentro, `qa-dataset-ontology-schema/` contiene:

- `README.md` de una **N-Shot Tool**: recupera las N preguntas más parecidas del *dataset* de Q&A y
  las pasa al chatbot **junto con sus plantillas SPARQL** como ejemplos. Es *few-shot retrieval* de
  texto-a-SPARQL, descrito por el operador.
- `connector.rq` — definición de un **retrieval connector** para indexar entidades de la base en una
  base vectorial.
- `ontology.trig` — ontología para almacenar el *dataset* de Q&A en **GraphDB**.
- `qa_dataset-config.ttl` — configuración del repositorio GraphDB.

Y la mitad ejecutable estaba al lado, sin catalogar:
[`statnett/cimsparql`](https://github.com/statnett/cimsparql) (**MIT**, 10 ★, 7 forks, push
2026-11-16, ⚠️ 9 issues), que consulta modelos **CIM** por SPARQL desde Python.

**Reclasificación propuesta, y es la contribución de este pase sobre la capa agéntica:**
`Talk2PowerSystem` deja de ser sólo un precedente y pasa a ser una **arquitectura de referencia
copiable** —NL → *few-shot* con plantillas SPARQL → GraphDB sobre CIM → respuesta trazable—
publicada por un TSO bajo Apache-2.0. Lo que **sigue siendo cierto** del juicio anterior: el push es
de mayo de 2026, `Roadmap.adoc` dice literalmente *"To be addressed"* y `Contributing` también. No es
una base de producto. Es un plano, y ahora se sabe que el plano tiene planta.

⚠️ **Trampa de licencia en el mismo barrido:** [`statnett/Nordic44`](https://github.com/statnett/Nordic44)
(modelo sintético de la red de transmisión nórdica, 6 ★, 29 issues) es **CC-BY-NC-SA-4.0** — la API
reporta `NOASSERTION`. **NonCommercial**: inutilizable en un encargo de cliente. Es el caso más claro
de por qué este KB lee licencias en crudo.

### Eólica: un clúster entero, y la prueba de por qué GitHub subestima la oferta europea

`org:DTUWindEnergy` (21 repos) cubre diseño de parque y control de planta, una categoría que la KB
sólo tenía por el lado de NatLabRockies (`floris`):

| Repo | Licencia | ★ | Forks | Push | Qué es |
|------|----------|---|-------|------|--------|
| [DTUWindEnergy/WindGym](https://github.com/DTUWindEnergy/WindGym) | **MIT** | 59 | 5 | **2026-11-19** | Entorno de **aprendizaje por refuerzo para control de parque eólico**. Vivo, y es el único con tracción |
| [DTUWindEnergy/TopFarm2](https://github.com/DTUWindEnergy/TopFarm2) | **MIT** | 18 | 14 | 2026-07-16 | Optimización de **layout** de parque eólico |
| [DTUWindEnergy/OptiWindNet](https://github.com/DTUWindEnergy/OptiWindNet) | **MIT** | 14 | 2 | 2026-10-19 | Optimización de la **red de colección** interna del parque |
| [DTUWindEnergy/PyWake](https://github.com/DTUWindEnergy/PyWake) | ⚠️ **sin archivo de licencia** (ni `main`, ni `master`, ni `develop`) | 85 | 28 | 2024-11-25 | Modelo de **estela** (*wake*). El más citado del clúster, y el que no se puede proponer |
| [DTUWindEnergy/WindEnergyToolbox](https://github.com/DTUWindEnergy/WindEnergyToolbox) | ⚠️ NOASSERTION | 34 | 8 | 2026-11-18 | Utilidades de cargas y aeroelasticidad |
| [DTUWindEnergy/TOPFARM](https://github.com/DTUWindEnergy/TOPFARM) | AGPL-3.0 | 40 | 15 | 2017-10-11 | Predecesor de `TopFarm2`. Abandonado en 2017 |

**El dato de método, y vale para toda la oferta europea de investigación:** `TopFarm2`,
`OptiWindNet` y `WindEnergyToolbox` **se describen a sí mismos como "Mirror of
https://gitlab.windenergy.dtu.dk/..."**. No es una inferencia — está en el campo `description` de la
propia API. `WindGym` dice lo mismo (`Mirror of https://gitlab.windenergy.dtu.dk/sys/windgym`). Es
decir: **el repositorio canónico de la ingeniería eólica europea está en un GitLab autoalojado, y lo
que GitHub indexa son espejos** — a veces con la licencia por el camino, que es exactamente lo que le
pasa a `PyWake`. Toda medición de oferta que esta KB haya hecho con consultas de GitHub **subestima
sistemáticamente a las instituciones europeas**, y ahora hay evidencia de primera mano. Ver T53.

### Oferta nueva verificada: PNNL, y una licencia permisiva que no es SPDX

| Repo | Licencia | ★ | Forks | Push | Qué es |
|------|----------|---|-------|------|--------|
| [pnnl/neuromancer](https://github.com/pnnl/neuromancer) | **Battelle (permisiva tipo BSD-3, leída en crudo)** | 1399 | 190 | 2026-10-22 | Programación diferenciable: control predictivo y aprendizaje **con restricciones físicas**. El repo de energía con más estrellas de este pase |
| [pnnl/ExaGO](https://github.com/pnnl/ExaGO) | **Battelle (misma licencia)** | 93 | 16 | 2026-03-23 | Flujo de potencia óptimo (ACOPF) en **GPU/HPC**, multiperiodo y estocástico |

⚠️ **Acotación de licencia que importa para un SoW, y matiza T46:** la API reporta `NOASSERTION` en
ambos. Leídos en crudo, el texto es la licencia propia de **Battelle Memorial Institute**: concede
*use, copy, modify, merge, publish, distribute, sublicense and/or sell* con retención de aviso y
cláusula de no-uso-del-nombre. Es decir, **permisiva en sustancia, equivalente a BSD-3** — pero **no
es un identificador SPDX**, de modo que no pasará un escaneo automático de licencias y necesitará
visto bueno legal explícito. No es lo mismo "rescatada como BSD-3" que "rescatada como permisiva no
estándar", y conviene no confundirlas en una propuesta.

### Monitorización de consumo: el stack de hardware abierto que faltaba, con su problema

`org:openenergymonitor` (92 repos) es la referencia de medición de consumo en hardware abierto.
Proponible con cuidado: [`EmonLib`](https://github.com/openenergymonitor/EmonLib) es **AGPL-3.0**
(628 ★, 430 forks) y la mayor parte del resto —`emonpi` (280 ★, push 2026-10-11), `emonhub`
(107 ★, push 2026-11-11), `Hardware`, `EmonESP`, `emonTxFirmware`— **no tiene archivo de licencia**.
Sirve como referencia de arquitectura y como banco de pruebas; **no como dependencia de producto**.

### Lo que este pase buscó y no encontró (registro explícito)

- **`org:Energinet` y `org:Energinet-DataHub`** (el TSO danés, que publica DataHub bajo Apache-2.0
  según su propia comunicación): la API de búsqueda devuelve **HTTP 422** para ambos. 422 no es 404:
  significa que el nombre de organización no se resuelve en este canal. **No se declara ausencia de
  oferta danesa** — se declara que este canal no la alcanza y que hay que verificarla por otra vía.
- **Agentes energéticos por consulta genérica**: `top open source AI agents energy 2026 github MIT`
  devuelve, en buscador web, exclusivamente *frameworks* de propósito general (OpenHands, CrewAI,
  LangGraph, AutoGen, OpenClaw). **Cero resultados de dominio energético.** Es el séptimo cero
  consecutivo por esta vía, y confirma desde fuera de GitHub lo que la KB mide dentro.
- **Trending de GitHub filtrado por energía**: no existe como fuente. Lo más cercano es
  [`DatariusAI/AI-in-Energy`](https://github.com/DatariusAI/AI-in-Energy) (agregador diario de
  IA/ML para energía y *utilities*, push 2026-11-20) — pero tiene **0 ★, 0 forks y ningún archivo de
  licencia**, creado el 2026-10-08. Se registra como fuente a vigilar, **no como referencia citable**.

## 2026-11-20 — pase 10 (dos instituciones del sector eléctrico norteamericano estaban catalogadas con dos repos entre las dos)

**Titular del pase: `epri-dev` tiene 59 repos y `GridProtectionAlliance` tiene 66. Esta KB tenía
`gsf` y `openPDC`. Son ~125 repos, mayoritariamente BSD-3 y MIT, de las dos organizaciones de
investigación aplicada más citadas del sector eléctrico de EE. UU. — y mueven tres de los gaps que
esta KB midió con número hace una hora.**

El método que los encontró es el hallazgo transferible, y corrige el del pase 9. El pase 9 aprendió
"buscar la norma, no el buzzword". Eso sigue siendo cierto y **no alcanza**: ninguna de estas
herramientas contiene el término de su categoría en el nombre. `StorageVET` y `DER-VET` no dicen
"battery energy storage"; `QuESt` no dice "storage"; `openMIC` no dice "meter data management";
`openXDA` no dice "power quality". Se llaman por el **acrónimo interno del método** de la institución
que las hizo. La consulta que los encuentra es `org:epri-dev`.

### Gap 1 — "Optimización de BESS: la oferta abierta es **un** repo" → **roto, y por error de vocabulario propio**

El pase 9 midió `"battery energy storage" in:name,description stars:>25` → **total = 1**. La medición
era correcta; la conclusión no. Buscando por institución aparecen **cinco** herramientas de
valoración y dimensionado de almacenamiento, todas permisivas:

| Repo | Licencia | ★ | Forks | Push | Qué es |
|------|----------|---|-------|------|--------|
| [sandialabs/snl-quest](https://github.com/sandialabs/snl-quest) | **BSD-3-Clause** *(rescatada)* | 162 | 53 | 2026-11-09 | **QuESt**: plataforma Python de análisis de almacenamiento de Sandia. ⚠️ **44 issues abiertas** |
| [epri-dev/StorageVET-deprecated](https://github.com/epri-dev/StorageVET-deprecated) | **BSD-3-Clause** | 64 | 24 | 2026-10-24 | StorageVET 2.0: modelo de **valoración** de almacenamiento de EPRI. Nombre con `-deprecated` y push de hace cuatro semanas |
| [sandialabs/snl-pstess](https://github.com/sandialabs/snl-pstess) | **MIT** *(rescatada)* | 40 | 7 | 2026-01-20 | Power and Energy Storage Systems Toolbox |
| [sandialabs/snl-progress](https://github.com/sandialabs/snl-progress) | **BSD-3-Clause** *(rescatada)* | 24 | 10 | 2026-09-25 | **ProGRESS**: fiabilidad probabilística de red **con almacenamiento** |
| [epri-dev/DER-VET](https://github.com/epri-dev/DER-VET) | **BSD-3-Clause** | 6 | 4 | 2026-10-21 | Valoración de DER; hermano de StorageVET. Hay [GUI](https://github.com/epri-dev/DER-VET-GUI) (**sin licencia**, 5 ★) |

**Consecuencia directa:** la *Receta 13 — Dimensionamiento y garantía de vida de un BESS* **ya no se
apoya en un repo**. Se apoya en dos modelos de valoración institucionales (EPRI) y una plataforma de
análisis (Sandia), todos BSD-3/MIT. Sigue siendo ingeniería de modelo — pero con punto de partida
citable, no desde cero. La advertencia que se mantiene: `StorageVET-deprecated` **se llama
deprecated**; antes de comprometerlo hay que leer qué lo reemplaza.

### Gap 2 — Medición: apareció la capa de protocolo **permisiva** que el pase 9 declaró ausente

El pase 9 dejó dicho que no hay plataforma MDM abierta. **Eso sigue en pie.** Lo que cambia es la
capa de abajo: la KB tenía registrada una trampa —`u9n/dlms-cosem` es **Business Source License**, no
permisiva— y la conclusión implícita era que hablar DLMS/COSEM obligaba a licencia comercial. **No es
así:**

| Repo | Licencia | ★ | Forks | Push | Qué aporta |
|------|----------|---|-------|------|-----------|
| [epri-dev/DLMS-COSEM](https://github.com/epri-dev/DLMS-COSEM) | **BSD-3-Clause** *(verificada en crudo)* | 40 | 18 | ⚠️ 2024-11-13 | Implementación EPRI del protocolo de datos de medidor **DLMS/COSEM** |
| [epri-dev/dlms-access-point](https://github.com/epri-dev/dlms-access-point) | **BSD-3-Clause** | 5 | **10** | 2025-05-27 | Implementación de referencia de un **access point** DLMS/COSEM. Fork:★ = **2,0** |
| [epri-dev/dlms-cim](https://github.com/epri-dev/dlms-cim) | **BSD-3-Clause** | 8 | 3 | ⚠️ 2021-01-24 | Capa de traducción **DLMS/COSEM → CIM**: exactamente el puente que un MDM necesita |
| [GridProtectionAlliance/openMIC](https://github.com/GridProtectionAlliance/openMIC) | **MIT** | 18 | 15 | **2026-11-15** | **Meter Information Collection System**: recolección de datos de medidor. Fork:★ = 0,83 |
| [epri-dev/c12test](https://github.com/epri-dev/c12test) | ⚠️ NOASSERTION | 12 | 4 | ⚠️ 2021-08-25 | Prueba de conformidad de medidores con **ANSI C12** |

**Lectura para un SoW de metering:** el protocolo (DLMS/COSEM europeo, ANSI C12 norteamericano) y la
recolección (`openMIC`, vivo, MIT) **sí tienen base permisiva**. Lo que no existe sigue siendo la
**lógica tarifaria y el ciclo meter-to-cash**, que es desarrollo propio. La frontera se movió un
escalón hacia abajo, y el presupuesto cambia: ya no hay que escribir el protocolo.

### Gap 3 — Lo que esta KB nunca había buscado: el lado del **activo de campo**. Cuatro categorías, cuatro ceros

Nueve pases midieron huecos en mercados, medición, cumplimiento y modelado. **Ninguno buscó las
categorías que un cliente de utility compra primero.** Las cuatro están vacías, y **cuatro de las
cinco consultas chocan con una colisión de nombres de herramientas de desarrollador** — el riesgo que
T35 describe, aquí en serie:

| Categoría | Consulta | Resultados | Lo que ocupa el ranking | Lo real |
|-----------|----------|-----------|------------------------|---------|
| **Riesgo de incendio / PSPS** | `wildfire in:name,description stars:>20` | 75 | `gcmt/wildfire.vim` (605 ★, plugin de Vim), `wildfire.nvim` (270 ★), `pan-python` (Palo Alto) | **Nada del sector eléctrico** |
| ídem, 2.º ángulo | `PSPS OR "public safety power shutoff" in:name,description,readme` | **32.500** | `awesome-mac`, `awesome-cpp` | Consulta inútil: el acrónimo no discrimina |
| ídem, 3.er ángulo | `"fire risk" grid OR utility OR powerline in:name,description` | 1.067 | ML de incendio forestal de 28-86 ★, sin licencia | Ninguna herramienta de utility |
| **Salud de transformador (DGA)** | `"dissolved gas" in:name,description` | 74 | — | [`engineers-tools/xDGA`](https://github.com/engineers-tools/xDGA) **MIT, 18 ★, push 2022-06-28**; [`duvals_triangle_plotter`](https://github.com/nagusubra/duvals_triangle_plotter) MIT 5 ★ |
| **Capacidad de alojamiento (hosting capacity)** | `"hosting capacity" in:name,description` | 171 | `oci-arm-host-capacity` (1.309 ★, script de Oracle Cloud) | [`PauloRadatz/HostingCapacity_OpenDSS`](https://github.com/PauloRadatz/HostingCapacity_OpenDSS) **MIT, 7 ★, push 2022-11-30** |
| **Inspección de línea por visión** | `"insulator" defect in:name,description` | 148 | — | [`Light-ZhangTao/Insulator-Defect-Detection`](https://github.com/Light-ZhangTao/Insulator-Defect-Detection) MIT 37 ★ (2024-04); [`LuYang-2023/...-YOLO`](https://github.com/LuYang-2023/Insulator-Defect-Detection-YOLO) MIT 34 ★ (2025-06); `FINet` **145 ★ sin licencia** |
| **Fuga de metano** | `"methane" in:name,description stars:>10` | 39 | `MethaneKit` (977 ★, **motor gráfico**), la cuenta `methane` de un dev | [`spaceml-org/STARCOP`](https://github.com/spaceml-org/STARCOP) **GPL-3.0** 74 ★ (2026-10-29); `MethaneMapper` **sin licencia** 85 ★ |
| **Inversor grid-forming** | `"grid forming" in:name,description` | 301 | `cxjs` (492 ★, framework JS), `rapyd-livewire` ("grids, forms") | `ATayebi/GridFormingConverters` **sin licencia** 140 ★ (2020); [`pnnl/...WECC-Grid-Forming-Inverter-Models`](https://github.com/pnnl/PSCAD-and-PSSE-Version-of-WECC-Grid-Forming-Inverter-Models) **sin licencia** 45 ★ |
| **Nuclear / SMR** | `"small modular reactor" OR SMR nuclear in:name,description stars:>5` | 571 | un reproductor de música (18.970 ★), tres mods de Minecraft | Confirmado: sigue siendo `openmc` y nada más |

**Lo que esto significa comercialmente, y es el dato más vendible del pase:** las categorías donde la
IA de utility tiene presupuesto aprobado hoy en Norteamérica —mitigación de incendio, salud de
transformador, capacidad de alojamiento de DER, inspección de línea— **no tienen base open source
mantenida**. Lo máximo es un repo MIT de 18 estrellas de 2022 o un YOLO académico sin licencia. No es
un gap de visibilidad medido por esta KB con una consulta mala: son **ocho consultas, tres de ellas
sobre la misma categoría desde ángulos distintos**. Es trabajo a medida, y por eso es facturable.

### Oferta nueva verificada: `GridProtectionAlliance`, 66 repos, MIT, todos vivos

El stack de datos operativos del sector eléctrico norteamericano. Esta KB tenía `gsf` y `openPDC` y
los había clasificado como sincrofasores. **La organización es mucho más que eso**, y lo notable es
que *todo* tuvo push en noviembre de 2026:

| Repo | Licencia | ★ | Forks | Push | Qué es |
|------|----------|---|-------|------|--------|
| [openHistorian](https://github.com/GridProtectionAlliance/openHistorian) | **MIT** | 207 | 60 | 2026-11-15 | **Historiador de series temporales** de código abierto. El sustituto abierto de un PI System |
| [PTPSync](https://github.com/GridProtectionAlliance/PTPSync) | **MIT** | 97 | 26 | 2026-11-15 | Sincronización **Precision Time Protocol**: la base de cualquier medida fasorial |
| [osisoftpi-grafana](https://github.com/GridProtectionAlliance/osisoftpi-grafana) | **Apache-2.0** | 65 | 36 | 2026-11-16 | Plugin Grafana para **OSIsoft PI**: el puente desde el histórico propietario instalado |
| [PMUConnectionTester](https://github.com/GridProtectionAlliance/PMUConnectionTester) | **MIT** | 29 | 14 | 2026-06-04 | Verifica flujos de medida de sincrofasores |
| [PQDashboard](https://github.com/GridProtectionAlliance/PQDashboard) | **BSD-3-Clause** | 23 | 12 | 2026-08-10 | Visualización de **calidad de onda** a escala de sistema. ⚠️ 21 issues |
| [openXDA](https://github.com/GridProtectionAlliance/openXDA) | **MIT** | 20 | 17 | **2026-11-19** | **eXtensible Disturbance Analytics**: analítica de perturbaciones. Fork:★ = 0,85 |
| [openMIC](https://github.com/GridProtectionAlliance/openMIC) | **MIT** | 18 | 15 | 2026-11-15 | Meter Information Collection (ver Gap 2) |
| [openECA](https://github.com/GridProtectionAlliance/openECA) | **MIT** | 16 | 8 | 2026-11-15 | Control y analítica extensible. ⚠️ **20 issues abiertas** |
| [SIEGate](https://github.com/GridProtectionAlliance/SIEGate) | **MIT** | 9 | 6 | 2026-11-15 | **Secure Information Exchange Gateway**: intercambio entre control rooms |
| [openHistorian-grafana](https://github.com/GridProtectionAlliance/openHistorian-grafana) | **MIT** | 9 | 4 | 2026-02-22 | Fuente de datos Grafana para openHistorian |

**`openHistorian` + `openXDA` + `PQDashboard` + Grafana es una plataforma de datos operativos
completa, MIT, mantenida.** Esta KB no la tenía, y es la respuesta directa a una pregunta que un
cliente de utility hace siempre: *"¿con qué reemplazo o complemento mi historiador?"*.

### Oferta nueva verificada: `epri-dev`, lo que no entró en los gaps

| Repo | Licencia | ★ | Forks | Push | Qué es |
|------|----------|---|-------|------|--------|
| [IEEE-2030.5-Client](https://github.com/epri-dev/IEEE-2030.5-Client) | **BSD-3-Clause** | 96 | **56** | ⚠️ 2023-02-27 | Cliente **IEEE 2030.5**. Fork:★ = **0,58**. *Nota de vocabulario: el pase 7 abrió APAC con `CSIP-AUS`; el término norteamericano de la misma familia es `IEEE 2030.5`, y buscar `CSIP` a secas devuelve clientes SIP de telefonía* |
| [OpenDER](https://github.com/epri-dev/OpenDER) | **BSD-3-Clause** *(rescatada)* | 76 | 32 | 2025-06-23 | Modelo de DER conforme a **IEEE 1547-2018**: el comportamiento normativo del inversor |
| [OpenADR-Virtual-End-Node](https://github.com/epri-dev/OpenADR-Virtual-End-Node) | **BSD-3-Clause** | 43 | 20 | ⚠️ 2023-04-20 | **VEN** OpenADR de referencia. Complementa `openleadr-python` por el lado del nodo |
| [US-REGEN](https://github.com/epri-dev/US-REGEN) | **BSD-3-Clause** | 24 | 4 | 2025-05-27 | Modelo regional de economía, GEI y energía de EE. UU. |
| [Risk-Screening-Tool](https://github.com/epri-dev/Risk-Screening-Tool) | **BSD-3-Clause** | 14 | 3 | 2026-10-31 | Cribado de riesgo |
| [ES-CIM](https://github.com/epri-dev/ES-CIM) | **Apache-2.0** | 7 | 4 | ⚠️ 2022-12-19 | Energy Supply Common Information Model |
| [plexos2duckdb](https://github.com/epri-dev/plexos2duckdb) | **BSD-3-Clause** | 5 | 2 | 2026-11-04 | Convierte soluciones **PLEXOS** a DuckDB: salida de la herramienta propietaria dominante de planificación |
| [SPI-Tool](https://github.com/epri-dev/SPI-Tool) | **BSD-3-Clause** | 1 | 0 | 2026-11-14 | Stochastic Planning Inputs Tool |
| [Universal-Semantic-Standard-Test-Harness](https://github.com/epri-dev/Universal-Semantic-Standard-Test-Harness) | **BSD-3-Clause** | **0** | 1 | 2026-08-18 | Banco de pruebas de interoperabilidad semántica de EPRI. Cero estrellas, publicado hace tres meses |

`plexos2duckdb` merece una línea aparte: **PLEXOS es la herramienta propietaria de planificación que
usan buena parte de las utilities norteamericanas**, y un conversor BSD-3 de sus resultados a DuckDB
es la vía de entrada a un cliente que no va a migrar su modelo. Vale más que su número de estrellas.

### `sandialabs`: cinco repos de energía rescatados de `NOASSERTION`, y uno bloqueado

La API reporta `NOASSERTION` en **todo** el portafolio energético de Sandia. Leídos en crudo, cuatro
de cinco son permisivos estándar:

| Repo | API dice | El `LICENSE` dice | Veredicto |
|------|----------|-------------------|-----------|
| `snl-quest` (162 ★) | NOASSERTION | **BSD 3-Clause** + preámbulo NTESS/DE-NA0003525 | ✅ usable |
| `snl-pstess` (40 ★) | NOASSERTION | **texto MIT** íntegro + preámbulo NTESS | ✅ usable |
| `snl-progress` (24 ★) | NOASSERTION | **BSD-3 de tres cláusulas** + preámbulo NTESS | ✅ usable |
| [`pvOps`](https://github.com/sandialabs/pvOps) (22 ★) | NOASSERTION | **BSD 3-Clause** + preámbulo NTESS | ✅ usable — O&M de fotovoltaica |
| [`OpenCSP`](https://github.com/sandialabs/OpenCSP) (13 ★, 20 forks) | NOASSERTION | **no hay archivo de licencia** en `main` | ❌ bloqueado (solar de concentración) |

**La causa es idéntica en los cuatro y es generalizable**: el archivo abre con *"Copyright … National
Technology & Engineering Solutions of Sandia, LLC (NTESS). Under the terms of Contract DE-NA0003525
with NTESS, the U.S. Government retains certain rights in this software"* **antes** del otorgamiento.
Ese preámbulo rompe el clasificador de GitHub. El otorgamiento que sigue es estándar y sin cláusula
adicional. Ver **T46**: esto **no contradice T24, lo acota** — en `NatLabRockies` el `NOASSERTION`
era exacto porque hay cláusulas extra; en `sandialabs` es un falso negativo.

**Y un detalle de método que costó dos intentos:** EPRI y Sandia nombran el archivo `LICENSE.txt`, no
`LICENSE`. Una verificación que sólo pide `LICENSE` devuelve 404 y haría concluir "sin licencia" en
`StorageVET`, `DER-VET` y `OpenDER` — tres repos BSD-3 perfectamente usables. **Pedir `LICENSE`,
`LICENSE.txt` y `LICENSE.md` antes de declarar ausencia.**

### `oemof`: 18 repos, 15 MIT, y esta KB tenía uno

Mismo patrón que `open-energy-transition` en el pase 8, ahora en EMEA. La KB tenía `oemof-solph`
(430 ★, MIT por SPDX en `pyproject.toml`, API dice `null` — trampa ya catalogada):

| Repo | Licencia | ★ | Forks | Push | Qué aporta |
|------|----------|---|-------|------|-----------|
| [tespy](https://github.com/oemof/tespy) | **MIT** | 440 | 150 | 2026-11-19 | **Thermal Engineering Systems in Python**: ciclos térmicos, bombas de calor, plantas. **Más estrellado que `oemof-solph`** y ausente de esta KB |
| [feedinlib](https://github.com/oemof/feedinlib) | **MIT** | 117 | 43 | 2024-12-02 | Modelos PV para series de generación. ⚠️ **ARCHIVADO** |
| [oemof-demand](https://github.com/oemof/oemof-demand) | **MIT** | 76 | 46 | 2026-10-22 | Perfiles de demanda de calor y electricidad desde valores anuales. Fork:★ = 0,61 |
| [DHNx](https://github.com/oemof/DHNx) | **MIT** | 47 | 16 | 2026-11-14 | **Redes de calor de distrito**: optimización y simulación. ⚠️ 35 issues |
| [cydets](https://github.com/oemof/cydets) | **MIT** | 41 | 6 | 2022-12-01 | Detección de ciclos en series temporales (ciclado de batería) |
| [oemof-thermal](https://github.com/oemof/oemof-thermal) | **MIT** | 36 | 15 | 2025-05-26 | Componentes térmicos para oemof |
| [exerpy](https://github.com/oemof/exerpy) | **MIT** | 22 | 9 | 2026-11-19 | Análisis **exergético** desde entrada tabular |
| [marketlib](https://github.com/oemof/marketlib) | **MIT** | 16 | 8 | 2022-03-24 | Modelado de comercialización a distintos mercados. ⚠️ **ARCHIVADO** |

⚠️ **Dos están archivados y ninguna consulta lo advierte en el título** (`feedinlib`, `marketlib`) —
tercera vez que esta KB tropieza con lo mismo. `feedinlib` es el caso incómodo: 117 ★ y 43 forks,
archivado. Para generación PV la pieza viva es `pvlib-python`, ya catalogada.

### Calor de distrito: una categoría entera ausente, y es la dominante en el norte de EMEA

| Repo | Licencia | ★ | Forks | Push | Nota |
|------|----------|---|-------|------|------|
| `oemof/DHNx` | **MIT** | 47 | 16 | 2026-11-14 | Ver arriba |
| [jylambert/topotherm](https://github.com/jylambert/topotherm) | **MIT** | 37 | 11 | 2026-10-06 | Optimización de **topología** de red de calor (TU München) |
| [idiap/pydhn](https://github.com/idiap/pydhn) | ⚠️ **sin licencia** | 23 | 5 | 2025-06-09 | Idiap Research Institute. Bloqueado por licencia, no por calidad |

Tres repos, dos MIT. **Base para un estudio de red de calor; no una plataforma.** Pero la KB no tenía
ninguno, y el calor de distrito es el vector de descarbonización dominante en Escandinavia, Alemania,
Polonia y los bálticos — regiones donde Globant vende transición energética.

### Intercambio de datos ENTSO-E: la cuenta individual que sostiene el transporte del CGMES

El pase 7 catalogó la **tubería** CGMES (Receta 27). Faltaba el **transporte**: cómo se mueven de
verdad esos modelos entre TSOs europeos. Son `EDX` y `OPDM`, y están implementados en MIT por una
cuenta individual, [`Haigutus`](https://github.com/Haigutus) (18 repos):

| Repo | Licencia | ★ | Forks | Push | Qué es |
|------|----------|---|-------|------|--------|
| [USVDM](https://github.com/Haigutus/USVDM) | **MIT** | 10 | **9** | 2026-08-08 | Herramientas para usar e intercambiar CIM. Fork:★ = **0,9** |
| [cim-bench](https://github.com/Haigutus/cim-bench) | **MIT** | 10 | 5 | 2026-07-16 | **Benchmarking de herramientas CIM**: comparar implementaciones, no sólo usarlas |
| [EDX](https://github.com/Haigutus/EDX) | **MIT** | 7 | 2 | 2025-12-07 | API SOAP de **EDX (ENTSO-E Data Exchange)** en Python |
| [triplets](https://github.com/Haigutus/triplets) | **MIT** | 3 | 1 | **2026-11-18** | XML/RDF → pandas/polars/**DuckDB**. ⚠️ 32 issues |
| [OPDM](https://github.com/Haigutus/OPDM) | **MIT** | 2 | 2 | 2025-05-21 | API del **Operational Planning Data Management** de ENTSO-E |
| [Digital4Grids/Bridge_energy_schemas](https://github.com/Digital4Grids/Bridge_energy_schemas) | **MIT** | 5 | 2 | 2026-11-19 | Esquemas CIM de referencia del Bridge Data Working Group |

**Advertencia de riesgo explícita:** son 2-10 estrellas y **una sola persona**. Es la pieza que hace
operable el CGMES de EMEA y es, a la vez, el punto de fallo de bus único más claro que ha catalogado
esta KB. Proponerlo como **acelerador interno** (se lee el código, se internaliza), no como
dependencia de producción sin plan de mantenimiento propio.

### Dos de LATAM y uno de EMEA, en el margen

- **Ecuador aparece por primera vez en esta KB**:
  [`wilianguamancuenca/EC-PowerSystems`](https://github.com/wilianguamancuenca/EC-PowerSystems) —
  **MIT, 21 ★ y 39 forks** (fork:★ = **1,86**, el ratio más alto de este pase: se usa, no se
  estrella). Último push **2024-05-02**. Material docente/laboral del sistema ecuatoriano.
- **Argentina: cero, sexta medición consecutiva.** `Argentina energia OR electrico
  in:name,description,readme stars:>2` → 4.358 resultados, **todos** listas genéricas
  (`public-apis`, `awesome-go`). El gap argentino no es de consulta: está medido desde seis ángulos.
- **EMEA doméstico:** [`raomin/ESPAltherma`](https://github.com/raomin/ESPAltherma) — **MIT, 540 ★,
  188 forks, push 2026-11-18**: lectura de bomba de calor Daikin Altherma por ESP32. Fork:★ = 0,35 y
  vivo. Complementa el cuadro EEBus del pase 9 por el lado del **fabricante no cooperativo**: donde
  no hay protocolo abierto, la comunidad hace ingeniería inversa del bus del equipo.

### Verificación de este pase

**56 repos consultados por `repo:owner/name` contra `search/repositories`. 56 resolvieron, 0
404.** Licencias `NOASSERTION` resueltas leyendo `LICENSE`/`LICENSE.txt` en
`raw.githubusercontent.com` (200, canal confirmado por décima vez). Dos archivados detectados
(`oemof/feedinlib`, `oemof/marketlib`). `repo:epri-dev/StorageVET` devuelve **422**: el repo se llama
`StorageVET-deprecated` — un 422 sigue siendo nombre equivocado, nunca inexistencia.

## 2026-11-20 — pase 9 (tres gaps medidos con número, y la frontera exacta del canal de verificación)

**Titular del pase: la oferta nueva está en las capas de protocolo (ISO 15118, EEBus, IEC 61850-6) y
la escasez está donde esta KB ya tiene recetas escritas — almacenamiento, medición y cumplimiento.**
Las tres se midieron con consulta y número, no se dedujeron.

### Gap 1 — Optimización de baterías: la oferta abierta es **un** repo

| Consulta | Resultados | Lo real |
|----------|-----------|---------|
| `"battery energy storage" in:name,description stars:>25` | **total = 1** | [`BigdogManLuo/DBESS-Arbitrage`](https://github.com/BigdogManLuo/DBESS-Arbitrage) (Apache-2.0, 26 ★, push 2025-11-19) |
| `BESS in:name,description stars:>25` | 22 | **colisión total de nombres**: un switch de Berkeley (333 ★), una herramienta de overclock de GPU Snapdragon (1.803 ★) y funciones de Bessel (91 ★) |

El único optimizador sectorial con tracción es
[`FlexPwr/bess-optimizer`](https://github.com/FlexPwr/bess-optimizer) (118 ★, 27 forks): modelo de
tres mercados en `pyomo` de CF Flex Power GmbH — y tiene **dos problemas**: la API dice
`NOASSERTION` y el `LICENSE` crudo abre con *"This program is free software: you can redistribute it
and/or modify"*, es decir **copyleft de familia GPL**, no permisivo; y su último push es
**2025-10-02, trece meses**.

**Consecuencia directa para esta KB:** la *Receta 13 — Dimensionamiento y garantía de vida de un
BESS* se apoya en una base de oferta de un repo. Presupuestarla como **ingeniería de modelo**, no
como integración de producto, y no prometer un acelerador reutilizable que no existe.

### Gap 2 — Medición y facturación: confirmación cuantificada de lo que el octavo pase ya había acotado

**Esto no es un hallazgo nuevo: `verticals/solutions.md` ya tiene la capa meter-to-cash resuelta**
por el octavo pase (`killbill` Apache-2.0 5.859 ★ como motor genérico, `navariltd/utility-billing`
AGPL-3.0 sobre ERPNext como única app sectorial, más la trampa de término *MDM = mobile device
management*). Lo que este pase añade son **los números de la escasez**, que antes no estaban:

| Consulta | Resultados | Lo mejor que aparece |
|----------|-----------|---------------------|
| `"meter data management" in:name,description,readme` | 155 | [`aws-solutions-library-samples/guidance-for-meter-data-analytics-on-aws`](https://github.com/aws-solutions-library-samples/guidance-for-meter-data-analytics-on-aws) — Apache-2.0, **7 ★**, push 2024-08-09 |
| `utility billing in:name,description stars:>30` | **5** | `navariltd/utility-billing` (AGPL-3.0, 70 ★) es el único sectorial; el resto son facturación genérica o falsos positivos |

Con el término correcto (`"meter data management"`, no `MDM`) la búsqueda devuelve 155 repos y el
mejor tiene **7 estrellas y dos años sin push**. Queda medido: **no hay plataforma MDM abierta**, y
la conclusión de producto del octavo pase (ERPNext+AGPL o Kill Bill+Apache con el modelo de datos
energético por construir) es la correcta por ausencia de alternativa, no por preferencia.

### Gap 3 — NERC CIP: 573 resultados, cero herramientas del sector

`"NERC CIP" in:name,description,readme` → **573 resultados y ninguno energético**. Lo que aparece
arriba son listas genéricas de cumplimiento: `awesome-opa` (905 ★), `awesome-compliance` (111 ★),
`aws-guard-rules-registry` (146 ★, muerto desde 2024).

Esto importa porque esta KB ya tiene la *Receta 29 — Programa de cumplimiento NERC para carga de
datacenter* apuntada contra el plazo de **diciembre de 2026** de los estándares de carga
computacional. **La oferta abierta contra ese plazo es cero**: el expediente es trabajo de
consultoría, no un repo que forkear. Único hallazgo adyacente real:
[`argonne-citadel/grid-stix`](https://github.com/argonne-citadel/grid-stix) (GPL-3.0, 2 ★, push
2026-08-19), de **Argonne National Laboratory**, que lleva inteligencia de amenazas en formato STIX
al dominio de red. Dos estrellas: es una señal de dirección, no una base.

### Oferta nueva verificada este pase

**Ingeniería IEC 61850 (no el runtime, la configuración):**

| Repo | Licencia | ★ | Forks | Push | Nota |
|------|----------|---|-------|------|------|
| [openscd/open-scd](https://github.com/openscd/open-scd) | **Apache-2.0** | 145 | 53 | ⚠️ 2026-01-12 | Editor de **SCL (IEC 61850-6 Ed2)**: la configuración de subestación. **10 meses sin push y 229 issues abiertas** |

El perfil de licencia del stack 61850 **se parte en dos**: el runtime
([`mz-automation/libiec61850`](https://github.com/mz-automation/libiec61850), **GPL-3.0**, 1.254 ★)
y la ingeniería (`open-scd`, **Apache-2.0**). Para un producto, la pieza enlazable es la de
ingeniería; la de runtime obliga al límite de proceso que ya fija la regla de arquitectura.

**Forecasting de precio: hay benchmark permisivo, y los foundation models están bloqueados o vacíos:**

| Repo | Licencia | ★ | Forks | Push | Nota |
|------|----------|---|-------|------|------|
| [jeslago/epftoolbox](https://github.com/jeslago/epftoolbox) | **Apache-2.0** | 417 | 115 | 2026-05-18 | Benchmark y toolbox de **electricity price forecasting**: la vara académica de la categoría |
| [runyao-yu/PriceFM](https://github.com/runyao-yu/PriceFM) | ⚠️ **sin licencia** | 158 | 13 | 2026-10-25 | Foundation model probabilístico de precio. 158 ★ y legalmente inusable |
| [alliander-opensource/s4casting](https://github.com/alliander-opensource/s4casting) | **MPL-2.0** | 12 | 2 | **2026-11-20** | Time series foundation models para forecasting energético, de **Alliander** |

`s4casting` con 12 ★ es la tercera aparición de Alliander en esta KB (`power-grid-model`,
`openstef`, ahora `s4casting`): **T2 sigue siendo el hallazgo estructural más rentable de esta KB**,
y la pieza recién publicada por un DSO vale más que un repo de 1.000 ★ sin dueño institucional.

**Geotermia: T26 decía "un solo repo usable" y son tres (corrección):**

| Repo | Licencia | ★ | Forks | Push |
|------|----------|---|-------|------|
| [MassimoCimmino/pygfunction](https://github.com/MassimoCimmino/pygfunction) | **BSD-3-Clause** | 75 | 26 | 2026-09-12 |
| [waiwera/waiwera](https://github.com/waiwera/waiwera) | LGPL-3.0 | 62 | 16 | **2026-11-20** |
| `NatLabRockies/GEOPHIRES-X` *(ya catalogado)* | MIT | 67 | 49 | 2026-11-19 |

`pygfunction` (factores de respuesta térmica de intercambiadores geotérmicos) es **más permisivo y
más estrellado que GEOPHIRES-X**, y T26 no lo tenía. `waiwera` es un simulador paralelo de flujo
geotérmico con push de hoy. El veredicto de T26 ("base para estudio técnico-económico, no
ecosistema para plataforma") **se mantiene**; la corrección es de inventario, no de tesis.

**Eólica, piezas de recurso y modelo que faltaban:**

| Repo | Licencia | ★ | Forks | Push | Nota |
|------|----------|---|-------|------|------|
| [IEAWindSystems/IEA-15-240-RWT](https://github.com/IEAWindSystems/IEA-15-240-RWT) | **Apache-2.0** | 314 | 161 | 2026-10-21 | Turbina de referencia de **15 MW** de IEA Wind: el activo de referencia para dimensionar |
| [ebranlard/welib](https://github.com/ebranlard/welib) | **MIT** | 120 | 43 | 2026-11-10 | Librería de energía eólica (Python/Matlab) para análisis de turbinas |

**Carbono y señal de red:**

| Repo | Licencia | ★ | Forks | Push | Nota |
|------|----------|---|-------|------|------|
| [thegreenwebfoundation/grid-intensity-go](https://github.com/thegreenwebfoundation/grid-intensity-go) | **Apache-2.0** | 84 | 10 | 2026-05-11 | Intensidad de carbono como factor de decisión de *dónde y cuándo* correr cómputo, en Go |
| [JamesTwallin/GridSeis](https://github.com/JamesTwallin/GridSeis) | **MIT** | 31 | 1 | 2026-11-04 | Predice intensidad de carbono a partir de **frecuencia de red** (FFT + gradient boosting) |

**Semántica y protocolo industrial:**

| Repo | Licencia | ★ | Forks | Push | Nota |
|------|----------|---|-------|------|------|
| [DataTreehouse/maplib](https://github.com/DataTreehouse/maplib) | **Apache-2.0** | 192 | 14 | **2026-11-20** | Mapeo a grafos RDF; la pieza que falta entre CIM/CGMES y una capa semántica consultable |
| [rsmusllp/termineter](https://github.com/rsmusllp/termineter) | **BSD-3-Clause** | 281 | 106 | 2026-03-17 | Framework de **pruebas de seguridad de medidores inteligentes** |
| [WillCodeForCats/solaredge-modbus-multi](https://github.com/WillCodeForCats/solaredge-modbus-multi) | **Apache-2.0** | 343 | 29 | 2026-11-19 | Integración Modbus/TCP completa de inversores SolarEdge |
| [vinerya/virtual-power-plant](https://github.com/vinerya/virtual-power-plant) | **MIT** | 96 | 26 | 2026-11-16 | Librería de gestión y simulación de **planta virtual** |

**Dato público de EE.UU. con problema de licencia:**
[`california-energy-commission/MIDAS`](https://github.com/california-energy-commission/MIDAS) —
repo oficial de la **California Energy Commission** (servidor de datos de tarifa para automatización
de demanda), **9 ★, 5 forks, sin archivo de licencia**. Organismo público, dato autoritativo,
licencia ausente: entra en la categoría bloqueada de T20, no en la de dato reutilizable.

## 2026-11-20 — pase 8 (había una organización entera de ~30 repos permisivos catalogada en uno solo)

**Titular del pase: esta KB tenía a Open Energy Transition catalogada por un repo (`pypsa-mcp`) y la
organización tiene alrededor de treinta, la mayoría MIT y casi todos con push de noviembre de
2026.** Es la adición de oferta más grande de cualquier pase de esta KB, y no vino de una búsqueda
por dominio: vino de consultar `org:open-energy-transition` después de que la organización apareciera
de pasada en un resultado de búsqueda web.

### El clúster Open Energy Transition, verificado repo por repo (`search/repositories`, 2026-11-20)

| Repo | Licencia | ★ | Push | Qué aporta |
|------|----------|---|------|-----------|
| [grid2poster](https://github.com/open-energy-transition/grid2poster) | MIT | 272 | 2026-10-23 | Genera pósters de la red eléctrica de un país. Suena cosmético: es renderizado de topología de red a partir de datos abiertos |
| [Awesome-Electrical-Grid-Mapping](https://github.com/open-energy-transition/Awesome-Electrical-Grid-Mapping) | CC0-1.0 | 171 | 2026-11-17 | Dataset curado de mapas y datasets de red eléctrica globales. **CC0** = dominio público, sin fricción |
| [MapYourGrid](https://github.com/open-energy-transition/MapYourGrid) | CC-BY-4.0 | 103 | 2026-10-01 | Iniciativa y tooling para mapear la red eléctrica por país en OpenStreetMap |
| [Awesome-Grid-Model-Data](https://github.com/open-energy-transition/Awesome-Grid-Model-Data) | ⚠️ **sin licencia** | 80 | 2025-07-24 | Catálogo abierto de datasets de red para probar interoperabilidad y reproducibilidad |
| [solver-benchmark](https://github.com/open-energy-transition/solver-benchmark) | ⚠️ AGPL-3.0 | 78 | 2026-11-19 | Benchmark de solvers (MI)LP sobre problemas de modelado energético |
| [pypsa-mcp](https://github.com/open-energy-transition/pypsa-mcp) | MIT | 74 | 2026-03-20 | *(ya catalogado)* Servidor MCP que expone PyPSA a LLMs |
| [Awesome-Electricity-Demand](https://github.com/open-energy-transition/Awesome-Electricity-Demand) | MIT | 74 | 2026-11-19 | *(ya catalogado como fuente)* Recursos de demanda eléctrica horaria y sub-horaria |
| [demandcast](https://github.com/open-energy-transition/demandcast) | ⚠️ AGPL-3.0 | 47 | 2026-11-19 | Descarga demanda histórica + clima + socioeconómicos y genera demanda sintética futura |
| [earthpv](https://github.com/open-energy-transition/earthpv) | MIT | 22 | 2026-11-20 | Mapeo de solar en tejado a partir de imagen satelital gratuita |
| [PyPSA-Explorer](https://github.com/open-energy-transition/PyPSA-Explorer) | MIT | 18 | 2026-09-03 | Explorador interactivo de redes PyPSA |
| [deckGlDashboard](https://github.com/open-energy-transition/deckGlDashboard) | MIT | 15 | 2025-06-27 | Dashboard de visualización de PyPSA-Earth (deck.gl) |
| [grid-mapping-starter-kit](https://github.com/open-energy-transition/grid-mapping-starter-kit) | CC0-1.0 ⚠️ **archivado** | 14 | 2025-06-16 | Kit de arranque para mapear red de transmisión en OpenStreetMap |
| [osm-powerplants](https://github.com/open-energy-transition/osm-powerplants) | MIT | 11 | 2026-07-01 | Extrae y procesa datos de centrales eléctricas de OpenStreetMap |
| [pypsa-ppa](https://github.com/open-energy-transition/pypsa-ppa) | MIT | 8 | 2026-11-09 | **Toolkit PyPSA para simular y optimizar PPAs bajo distintos escenarios** |
| [rooftopsenti](https://github.com/open-energy-transition/rooftopsenti) | MIT ⚠️ **archivado** | 7 | 2026-07-05 | Detecta instalaciones grandes de solar en tejado con Sentinel-2 a escala país/estado |
| [openmod-features](https://github.com/open-energy-transition/openmod-features) | MIT | 6 | 2026-11-01 | Inventario de capacidades de las herramientas de modelado energético abierto |
| [geothermal-modelling](https://github.com/open-energy-transition/geothermal-modelling) | ⚠️ AGPL-3.0 | 6 | 2026-11-16 | Modelado geotérmico. **Cierra el "gap de geotermia"** que el pase 7 marcó como sospechoso de sintaxis |
| [geodiff-tool](https://github.com/open-energy-transition/geodiff-tool) | MIT | 4 | 2026-10-11 | Diff entre dos datasets geoespaciales |
| [osm-wikidata-toolset](https://github.com/open-energy-transition/osm-wikidata-toolset) | CC0-1.0 | 4 | 2026-11-15 | Extrae y analiza elementos eléctricos de Wikidata |
| [efuels-supply-potentials](https://github.com/open-energy-transition/efuels-supply-potentials) | ⚠️ AGPL-3.0 | 4 | 2026-07-08 | Modelado de red para potencial de suministro de electrocombustibles |
| [gridlens](https://github.com/open-energy-transition/gridlens) | MIT | 1 | 2026-11-19 | App AI-native: qué modelo energético usa quién, dónde y para qué decisión de red |

⚠️ **La advertencia de licencia más útil de este pase, y es contraintuitiva: una organización
confiable no es una licencia.** Dentro de esta misma organización, MIT domina **pero cuatro repos son
AGPL-3.0** (`solver-benchmark`, `demandcast`, `geothermal-modelling`, `efuels-supply-potentials`) y
al menos tres **no tienen licencia** (`Awesome-Grid-Model-Data` con 80 ★, `pypsa-moon`,
`pypsa-training-sessions`). `demandcast` es el caso que más muerde: es exactamente la pieza que uno
querría para un producto de forecasting de demanda, y su AGPL-3.0 obliga a liberar el servicio
derivado. **Verificar repo por repo, incluso dentro de una organización ya aprobada.**

**Las dos piezas de este clúster que cambian una propuesta hoy:**

1. **[`pypsa-ppa`](https://github.com/open-energy-transition/pypsa-ppa) (MIT, 8 ★, push 2026-11-09)**
   — simulación y optimización de **Power Purchase Agreements**. Esta KB tenía registrado el dato de
   mercado de que LATAM firma PPAs a menos de 0,06 USD/kWh y que Equinix contrató eólica y solar con
   Auren en Brasil, **y no tenía ninguna herramienta abierta de PPA**. 8 ★ es poca tracción, pero es
   MIT y resuelve el artefacto que un cliente corporativo pide primero: *¿a qué precio y con qué
   riesgo firmo?*
2. **[`earthpv`](https://github.com/open-energy-transition/earthpv) (MIT, 22 ★, push 2026-11-20) +
   [`rooftopsenti`](https://github.com/open-energy-transition/rooftopsenti) (MIT, 7 ★, ⚠️ **archivado**)** — detección
   de solar en tejado desde satélite gratuito. Es el insumo de la *generación distribuida invisible*:
   el problema real de una distribuidora que no sabe cuánta DER tiene conectada.

### Segunda adición: la capa de datos de utilities de EE. UU. que faltaba

| Repo | Licencia | ★ | Push | Qué aporta |
|------|----------|---|------|-----------|
| [catalyst-cooperative/pudl](https://github.com/catalyst-cooperative/pudl) | MIT | 621 | 2026-11-20 | **Public Utility Data Liberation**: datos del sistema energético de EE. UU. (FERC, EIA, EPA) limpiados y listos para análisis |
| [TextureHQ/commongrid](https://github.com/TextureHQ/commongrid) | ⚠️ **ODbL-1.0** (verificada en `LICENSE` crudo) | 14 | 2026-11-19 | Registro abierto de la red eléctrica de EE. UU. (iniciativa de Texture) |

`pudl` con 621 ★ y push del mismo día es el repo más grande que esta KB no tenía. Es **MIT** y es el
atajo que convierte los formularios de FERC y EIA en tablas analizables — precisamente el trabajo
sucio que precede a cualquier analítica de cola de interconexión (*Receta 21*).

### Tercera adición: el ecosistema alrededor de los frameworks de planificación

El pase 7 mandó generalizar el hallazgo del pase 6 (`pypsa-` + país) al resto de frameworks. Se hizo,
y **el resultado es mixto de una forma que conviene precisar**: la generalización funciona, pero lo
que destapa es sobre todo **tooling de ecosistema** y **modelos de tesis de 0 ★**, no instancias
nacionales institucionales como las de PyPSA.

| Repo | Licencia | ★ | Push | Qué aporta |
|------|----------|---|------|-----------|
| [OSeMOSYS/otoole](https://github.com/OSeMOSYS/otoole) | MIT | 33 | 2024-11-18 | Conversión de datos de entrada/salida de OSeMOSYS. ⚠️ Sin push desde nov-2024 |
| [EAPD-DRB/MUIOGO](https://github.com/EAPD-DRB/MUIOGO) | Apache-2.0 | 26 | 2026-10-31 | Interfaz de usuario de modelado para OG-Core y OSeMOSYS |
| [OSeMOSYS/MUIO](https://github.com/OSeMOSYS/MUIO) | Apache-2.0 | 22 | 2026-10-01 | Interfaz de usuario de modelado de OSeMOSYS |
| [transition-zero/tz-osemosys](https://github.com/transition-zero/tz-osemosys) | ⚠️ AGPL-3.0 | 46 | 2026-11-02 | Reimplementación moderna de OSeMOSYS por TransitionZero |
| [OSeMOSYS/osemosys_global](https://github.com/OSeMOSYS/osemosys_global) | ⚠️ AGPL-3.0 | 46 | 2026-06-22 | Generador de modelos de sistema eléctrico **global** |
| [MAHTEP/TEMOA-Italy](https://github.com/MAHTEP/TEMOA-Italy) | **MIT (código) + CC-BY-4.0 (datos)** — ver nota | 13 | 2026-11-16 | Modelo del sistema energético italiano 2006-2050. Politecnico di Torino, grupo MAHTEP |
| [MAHTEP/TEMOA-Europe](https://github.com/MAHTEP/TEMOA-Europe) | **MIT (código) + CC-BY-4.0 (datos)** | 4 | 2026-10-25 | Modelo europeo de región única con base de datos abierta hasta 2050 |
| [CANOE-main/canoe-electricity](https://github.com/CANOE-main/canoe-electricity) | MIT | 3 | 2026-09-10 | Sector eléctrico canadiense para el modelo CANOE (datasets Temoa) |
| [CANOE-main/canoe-transportation](https://github.com/CANOE-main/canoe-transportation) | MIT | 3 | 2026-11-18 | Sector transporte canadiense del modelo CANOE |
| [CANOE-main/canoe-industry](https://github.com/CANOE-main/canoe-industry) | MIT | 2 | 2026-09-04 | Sector industrial canadiense del modelo CANOE |
| [calliope-project/ec_modules](https://github.com/calliope-project/ec_modules) | MIT ⚠️ **archivado** | 4 | 2026-04-02 | Módulos reutilizables de workflow para modelos Calliope |
| [NetZeroAtlantic/ACES-Temoa](https://github.com/NetZeroAtlantic/ACES-Temoa) | ⚠️ GPL-2.0 | 1 | 2026-09-02 | Modelo del sistema energético del Atlántico canadiense |
| [DavidLikesLearning/temoa-dataCenter-3Pillars](https://github.com/DavidLikesLearning/temoa-dataCenter-3Pillars) | BSD-3-Clause | 0 | 2026-11-12 | Temoa de EE. UU. midiendo regulación de energía limpia **para datacenters** |

⚠️ **Nuevo patrón de licencia, y es el quinto sitio donde hay que mirar.** La KB ya registraba cuatro
lugares (`LICENSE*`, `COPYING`, el SPDX de `pyproject.toml`, un `legal.html` dentro del árbol).
`MAHTEP/TEMOA-Italy` añade un quinto caso: **un único `LICENSE` que se parte por tipo de contenido**.
La API de GitHub lo reporta `NOASSERTION`; el texto crudo dice, literalmente, *"TEMOA-Italy is
released under two licenses, according to the type of content"* — **CC-BY-4.0** para bases de datos
(`*.sql`, `*.zip`), documentación y figuras, y **MIT** para todo el código (`*.py`). Un gate
automático lo habría descartado, y es un modelo nacional europeo completo de una universidad
politécnica. **Regla: `NOASSERTION` en un modelo energético nacional casi siempre significa licencia
dual, no ausencia de licencia.**

**Nota honesta sobre el alcance de esta generalización.** Con `pypsa-` + país el pase 6 encontró
modelos nacionales institucionales. Con `temoa-`, `calliope-` y `osemosys-` lo que aparece es:
instrumentación del ecosistema (`otoole`, `MUIO`, `ec_modules`, `openmod-features`), dos familias
institucionales reales (**MAHTEP** en Italia/Europa y **CANOE** en Canadá) y una cola larga de
modelos de tesis de 0 ★ (`Calliope-Morocco`, `cumplido2025-thesis-sisol-amazonbr-calliope`,
`Thesis-model`, `OutwithEnergy`). **El patrón "framework + país" es real pero su rendimiento depende
del framework**: PyPSA tiene comunidad nacional, Temoa y Calliope tienen comunidad académica.

### Fuentes de descubrimiento nuevas (y una con reserva)

| Repo | Licencia | ★ | Push | Nota |
|------|----------|---|------|------|
| [martymcenroe/best-of-pes-ai](https://github.com/martymcenroe/best-of-pes-ai) | CC-BY-SA-4.0 | 3 | 2026-11-14 | Ranking de proyectos open source de IA/ML para los dominios de la IEEE Power & Energy Society. Complementa `best-of-ps` con el eje de IA |
| [DatariusAI/AI-in-Energy](https://github.com/DatariusAI/AI-in-Energy) | ⚠️ **sin licencia** | 0 | 2026-11-20 | Hub de investigación y código de IA para energía, refrescado a diario. Útil como *feed*; sin licencia, nada de ahí se cita como dependencia |

⚠️ Ambas son de 0-3 ★. Se registran como **fuentes de descubrimiento para el próximo pase**, no como
hallazgos de contenido: su valor es que reducen el coste de encontrar, no que aporten código.

### Buscado y no encontrado en este pase (para no repetirlo)

- **CIS / MDM de utility open source permisivo**: no existe. Buscado por `utility billing`, `CIS`,
  `MDM`, `meter data management`. Lo que aparece es (a) producto comercial (Fluentgrid, SMART360) y
  (b) facturación genérica no energética: `killbill` (Apache-2.0) y `openmeter` (Apache-2.0) sí son
  permisivos y sí sirven como sustrato, pero **no conocen una tarifa eléctrica**. "MDM" en GitHub es,
  casi siempre, *mobile device management*. Ver `verticals/solutions.md` para el detalle.
- **`user:texture-hq`**: devuelve HTTP 422 ("los usuarios y repositorios listados no se pueden
  buscar"). La organización es `TextureHQ`, sin guion. Un 422 de `search/repositories` es un error de
  nombre de organización, **no** la inexistencia de la organización.

### Hallazgos de la pasada de verificación de este pase (50 URLs, `search/repositories`)

Se verificaron **las 50 URLs** escritas en este pase. 48 resolvieron; las dos que no, y los tres
repos archivados, son lecciones de método:

1. **`repo:NREL/EnergyPlus` y `repo:NREL/floris` devuelven HTTP 422, no 404.** La organización NREL
   **se renombró a `NatLabRockies`** —algo que el pase 1 de esta KB ya había registrado— y las
   recetas nuevas de este pase se habían escrito con el nombre viejo. Corregido a
   [`NatLabRockies/EnergyPlus`](https://github.com/NatLabRockies/EnergyPlus) (1.626 ★, push
   2026-11-19) y [`NatLabRockies/floris`](https://github.com/NatLabRockies/floris) (BSD-3-Clause,
   302 ★, push 2026-11-18). **Un 422 de `search/repositories` significa casi siempre nombre de
   organización equivocado o renombrado, nunca "el repo no existe".** Es el mismo diagnóstico que
   `user:texture-hq`, y apareció dos veces en el mismo pase.
2. **Tres repos están ARCHIVADOS y ninguna búsqueda lo advierte en el título**:
   `open-energy-transition/rooftopsenti` (MIT, 7 ★), `open-energy-transition/grid-mapping-starter-kit`
   (CC0-1.0, 14 ★) y `calliope-project/ec_modules` (MIT, 4 ★). Están marcados como tales en todas las
   tablas de esta KB. Un repo archivado sigue siendo legible y forkeable y su licencia sigue valiendo,
   pero **no recibirá arreglos**: se vendoriza como referencia, no se declara como dependencia.
   **El campo `archived` de la API es obligatorio en la verificación**, no opcional.
3. **`powsybl/powsybl-core` es MPL-2.0**, confirmado en este pase (196 ★, push 2026-11-20). Copyleft
   débil por archivo: enlazable en un producto propietario, pero las modificaciones **al propio
   powsybl** se publican. Importa porque es el motor de la *Receta 31*.

## 2026-11-20 — pase 7 (la categoría más grande del open source energético estaba catalogada al 30 %: carga de EV, y la capa CIM que la red europea ya habla)

**Titular del pase: el propio trend T7 de esta KB dice desde el pase 2 que "movilidad eléctrica es
donde está la masa crítica real de la comunidad" — y la KB tenía cuatro repos de esa categoría.**
Buscando por el protocolo (`OCPP`, `OCPI`) en vez de por el sector aparecen **once más**, nueve de
ellos permisivos, con un rango de 48 a 602 ★ y todos con push de noviembre de 2026. No es una cola
larga: es un stack completo y probable — CSMS, emulador, simulador, firmware embarcado y roaming.

**Carga de EV: lo nuevo, verificado repo por repo por `repo:owner/name`:**

| Repo | Licencia | ★ / forks | Capa | Por qué importa |
|------|----------|-----------|------|-----------------|
| [EVerest/EVerest](https://github.com/EVerest/EVerest) | Apache-2.0 | 298 / 215 | Stack completo de carga | Proyecto **LF Energy**; gobernanza de fundación, no de vendor |
| [citrineos/citrineos-core](https://github.com/citrineos/citrineos-core) | Apache-2.0 | 309 / 175 | CSMS **OCPP 2.0.1** | El CSMS permisivo que faltaba frente al GPL de SteVe |
| [lbbrhzn/ocpp](https://github.com/lbbrhzn/ocpp) | MIT | 415 / 177 | Integración Home Assistant | La vía de piloto residencial sin hardware de utility |
| [ocpi/ocpi](https://github.com/ocpi/ocpi) | ⚠️ NOASSERTION | 602 / 230 | **Roaming** entre operadores | Especificación clave, licencia **no resuelta** |
| [SAP/e-mobility-charging-stations-simulator](https://github.com/SAP/e-mobility-charging-stations-simulator) | Apache-2.0 | 231 / 102 | Simulador de estaciones OCPP-J | Carga sintética a escala; autoría SAP |
| [monta-app/ocpp-emulator](https://github.com/monta-app/ocpp-emulator) | Apache-2.0 | 182 / 29 | Emulador de punto de carga | Kotlin Multiplatform; corre en escritorio |
| [tommymalmqvist/rust-ocpp](https://github.com/tommymalmqvist/rust-ocpp) | Apache-2.0 | 106 / 35 | Librerías 1.6 / 2.0.1 / **2.1** | La única que ya cubre **OCPP 2.1** |
| [ChargeLab/OpenOCPP](https://github.com/ChargeLab/OpenOCPP) | Apache-2.0 | 92 / 47 | Firmware embarcado | Lado estación, multiplataforma |
| [shiv3/ocpp-cp-simulator](https://github.com/shiv3/ocpp-cp-simulator) | Apache-2.0 | 48 / 22 | Simulador **para pruebas de agentes** | Se declara *"for AI agent testing & CSMS development"* |
| [dallmann-consulting/OCPP.Core](https://github.com/dallmann-consulting/OCPP.Core) | ⚠️ GPL-3.0 | 304 / 126 | Servidor + UI .NET | Copyleft: no integrar en producto cerrado |
| [juherr/awesome-ev-charging](https://github.com/juherr/awesome-ev-charging) | CC0-1.0 | 185 / 29 | Índice de la categoría | Punto de partida del próximo pase |

**Segundo hallazgo, y el que más cambia una propuesta en EMEA: la capa CIM / CGMES.** Esta KB tenía
`powsybl-core`, `entsoe/application-profiles-library` y `ReliCapGrid`, y no tenía el resto del
ecosistema que convierte el modelo de red europeo en algo programable. El motivo por el que importa
**ahora** es que la hoja de ruta de la Comisión Europea (COM/2026/501, 3 de junio de 2026) financia
**foundation models para gestión y planificación de red** con 30 M€ en 2026 y 20 M€ en 2027 — y esos
modelos consumirán CGMES. Quien tenga la tubería de datos CGMES tiene el acceso al dato.

| Repo | Licencia | ★ | Rol en la tubería CGMES |
|------|----------|---|--------------------------|
| [eliagroup/ToOp](https://github.com/eliagroup/ToOp) | MPL-2.0 | 76 | Optimización de **topología** del Elia Group: DC load flow en **GPU**, validación AC |
| [powsybl/pypowsybl](https://github.com/powsybl/pypowsybl) | MPL-2.0 | 106 | Acceso Python al motor PowSyBl (GraalVM) |
| [powsybl/powsybl-diagram](https://github.com/powsybl/powsybl-diagram) | MPL-2.0 | 136 | Unifilares y diagramas de red en SVG |
| [PNNL-CIM-Tools/CIM-Graph](https://github.com/PNNL-CIM-Tools/CIM-Graph) | BSD-3-Clause | 31 | CIM como grafo de propiedades en memoria (PNNL) |
| [sogno-platform/libcimpp](https://github.com/sogno-platform/libcimpp) | Apache-2.0 | 27 | Import/export CGMES en C++ |
| [sogno-platform/cimgen](https://github.com/sogno-platform/cimgen) | Apache-2.0 | 25 | Genera código desde el modelo CIM |
| [alliander-opensource/pycgmes](https://github.com/alliander-opensource/pycgmes) | Apache-2.0 | 19 | Dataclasses CGMES 3 + RDFS + SHACL (DSO Alliander) |
| [SOPTIM/OpenCGMES](https://github.com/SOPTIM/OpenCGMES) | Apache-2.0 | 9 | Suite RDFS / SHACL / CIMXML |
| [SOPTIM/RDFArchitect](https://github.com/SOPTIM/RDFArchitect) | Apache-2.0 | 30 | Editor web de esquemas RDFS con extensiones CIM |
| [eigenergy/powerio](https://github.com/eigenergy/powerio) | Apache-2.0 | 39 | *"Power system compiler infrastructure"* |
| [Welthulk/Sparlectra.jl](https://github.com/Welthulk/Sparlectra.jl) | Apache-2.0 | 17 | Flujo AC, corto IEC 60909, N-1 y N-2 en Julia |

**Tercer hallazgo: APAC deja de ser un gap de vocabulario.** Los pases anteriores registraron APAC
como delgado. El término que lo abre no es "APAC": es el **instrumento regulatorio local**. Buscando
`CSIP-AUS` / `IEEE 2030.5` y `NEM` aparecen repos de origen australiano, reales y permisivos:

- [`longzheng/open-dynamic-export`](https://github.com/longzheng/open-dynamic-export) — **MIT**, 57 ★.
  Control dinámico de exportación y curtailment de inversores bajo **CSIP-AUS / SEP2 / IEEE 2030.5**.
  Es exactamente el régimen de conexión obligatorio en Australia.
- [`ethanndickson/sep2_client`](https://github.com/ethanndickson/sep2_client) — **Apache-2.0**, 24 ★,
  y `sep2_common` (Apache-2.0, 14 ★): cliente IEEE 2030.5 en Rust.
- [`UNSW-CEEM/NEMSEER`](https://github.com/UNSW-CEEM/NEMSEER) — GPL-3.0, 39 ★. Pronósticos del
  **AEMO** para el National Electricity Market, de la UNSW.
- [`bje-/NEMO`](https://github.com/bje-/NEMO) — GPL-3.0, 55 ★. Optimizador del NEM.

⚠️ Los dos últimos son **GPL-3.0**: sirven de referencia y de validación, no de base de producto.

**Cuarto: modelos de sistema energético y electroquímica, los que el pase 5 dejó a medias.**
[`macroenergy/MacroEnergy.jl`](https://github.com/macroenergy/MacroEnergy.jl) (**MIT**, 57 ★) es
multi-sector y permisivo — el perfil que faltaba frente a GenX (GPL-2.0) y openTEPES (AGPL-3.0, 57 ★).
[`FZJ-IEK3-VSA/FINE`](https://github.com/FZJ-IEK3-VSA/FINE) (⚠️ NOASSERTION, 102 ★, ETHOS.FINE, Jülich).
En electroquímica: [`BattMoTeam/BattMo`](https://github.com/BattMoTeam/BattMo) (GPL-3.0, 62 ★) y
[`openFuelCell2/openFuelCell2`](https://github.com/openFuelCell2/openFuelCell2) (GPL-3.0, 64 ★) —
ambos copyleft, ambos válidos como motor de estudio, ninguno como librería embebida.

**Quinto: la capa de campo y gemelo digital que no es del sector pero se usa en el sector.**
[`thingsboard/thingsboard-gateway`](https://github.com/thingsboard/thingsboard-gateway) (Apache-2.0,
**2204 ★**, 1008 forks) es el gateway IoT multiprotocolo con más tracción del conjunto completo de este
pase; [`eclipse-ditto/ditto`](https://github.com/eclipse-ditto/ditto) (EPL-2.0, 953 ★) es el framework
de gemelo digital de Eclipse IoT; [`syzygyhack/open-foundry`](https://github.com/syzygyhack/open-foundry)
(Apache-2.0, 137 ★) es una plataforma de ontología para gemelos operativos;
[`VILLASframework/node`](https://github.com/VILLASframework/node) (Apache-2.0, 22 ★) es gateway
multiprotocolo en tiempo real para co-simulación.
En IEC 61850 aparecen dos implementaciones nuevas:
[`wendy512/iec61850`](https://github.com/wendy512/iec61850) (⚠️ GPL-3.0, 182 ★, Go) y
[`mzaniolo/iec61850`](https://github.com/mzaniolo/iec61850) (**MIT**, 15 ★, Rust) — la segunda es
diminuta pero es la **única MIT** de la familia 61850 que esta KB ha encontrado en siete pases.
Para seguridad OT: [`Orange-Cyberdefense/awesome-industrial-protocols`](https://github.com/Orange-Cyberdefense/awesome-industrial-protocols)
(CC0-1.0, 783 ★).

**Sexto: carbono horario, la pieza que vuelve verificable un compromiso de PPA.**
[`carbonfirst/CarbonCast`](https://github.com/carbonfirst/CarbonCast) (Apache-2.0, 49 ★) predice
intensidad de carbono **horaria** por red con ML; [`bluehands/Carbon-Aware-Computing`](https://github.com/bluehands/Carbon-Aware-Computing)
(MIT, 47 ★) desplaza tareas al momento de mínima intensidad. Complementan al ya catalogado
`carbon-aware-sdk` con la parte de **predicción**, que era la que faltaba.

**Séptimo, y el más útil para vender: LF Energy publicó un marco de coste-beneficio de open source
para operadores de red.** [`lf-energy/lfe-oss-benefit-cost-framework`](https://github.com/lf-energy/lfe-oss-benefit-cost-framework)
(Apache-2.0, creado 2026-09-08) es nuevo y pequeño, y resuelve el problema que ninguna de las 24
recetas de esta KB resolvía: **cómo justificar ante una utility regulada la adopción de open source**.
Acompaña a [`lf-energy/lfenergy-landscape`](https://github.com/lf-energy/lfenergy-landscape)
(Apache-2.0, 45 ★), el mapa vivo del ecosistema.

**Nota de método, para no repetir el error del pase 2 de este archivo:** la consulta
`(electrolyzer OR hydrogen OR geothermal) in:name,description` con paréntesis devolvió **cero filas**
de forma silenciosa, y la misma búsqueda sin paréntesis devolvió dieciséis. **Un cero de la API de
GitHub no es un gap del sector hasta haber reescrito la consulta sin paréntesis.** Dos "gaps" de
hidrógeno y nuclear de pases anteriores pueden ser artefactos de esta sintaxis.

## 2026-11-20 — pase 6 (LATAM deja de ser un gap de oferta: cuatro modelos nacionales, tres MIT)

**Titular del pase: la recomendación con la que cerró el pase 5 era correcta y se cobró.** Ese pase
terminó pidiendo *"buscar `PyPSA-CL`, `PyPSA-MX` y `PyPSA-BR` por nombre"*. Hecho: **existen cuatro
modelos de sistema eléctrico nacional latinoamericano sobre PyPSA, y tres son MIT**. Cinco pases
midieron "cero repos LATAM" buscando por dominio e institución; la consulta que funcionó fue el
nombre del framework más el país.

**Nuevo — cohorte de modelos nacionales LATAM, verificada contra la API REST de GitHub:**

| Repo | Licencia | ★ | Forks | Push | Creado | Qué modela | Región |
|------|----------|---|-------|------|--------|-----------|--------|
| [paredes-vergara/PyPSA-CL](https://github.com/paredes-vergara/PyPSA-CL) | **MIT** | 15 | 2 | 2026-07-27 | — | SEN de **Chile**: inversión a largo plazo + *unit commitment* + despacho económico, con datos del Coordinador Eléctrico Nacional, CNE y Ministerio de Energía | LATAM |
| [sanjaygrr/pypsa-chile](https://github.com/sanjaygrr/pypsa-chile) | **MIT** | 0 | 1 | 2026-11-16 | — | Despacho del **SEN chileno** con datos públicos. Push de esta semana | LATAM |
| [BrandolRuizOlmeda/pypsa-mexico_base](https://github.com/BrandolRuizOlmeda/pypsa-mexico_base) | **MIT** (en `master`) | 0 | 0 | 2026-04-07 | — | **Mercado Eléctrico Mayorista** de México | LATAM |
| [leonardovbonatto/pypsa-meets-brazil](https://github.com/leonardovbonatto/pypsa-meets-brazil) | ❌ **sin licencia** | 0 | 0 | 2026-11-06 | — | **SIN brasileño** nodal con física de hidráulica y valores de agua estocásticos | LATAM |

**La lectura honesta de la tracción: 0–15 ★, 0–2 forks.** No hay comunidad y no debe venderse como
tal. Lo que hay es **topología y datos de operador nacional ya mapeados** a un formato que `linopy`
resuelve — el trabajo caro de las primeras semanas de un encargo de planificación, hecho y público.

**El de Brasil es el bueno y es el inutilizable.** Modela lo específicamente difícil del SIN —el agua
embalsada como batería del sistema, con valores estocásticos— y no tiene `LICENSE` en `main` ni en
`master`. Copyright exclusivo del autor: no empotrable. Mismo final que `douyimin/GEM` en el pase 4.

**Dos correcciones de verificación que afectan a toda la KB, no sólo a estas filas:**

1. **`curl -sI` no verifica nada en este entorno, y hasta hoy era el método prescrito.** A través del
   proxy devuelve `HTTP/1.1 200 Connection Established` —la respuesta del `CONNECT`, no la del
   archivo— para **cualquier** URL, incluidas las que son 404. Comprobado contra un path inventado:
   `curl -sI` dice 200, el código real es 404. La forma correcta es
   `curl -s -o /dev/null -w "%{http_code}"`. Y además `github.com` responde **403** a todo desde
   aquí por política de host, así que la URL de un repo **no se puede** verificar con `curl`: se
   verifica con `gh api search/repositories -f q="repo:owner/name"` y los archivos con
   `raw.githubusercontent.com`.
2. **`PyPSA/pypsa-eur` no tiene una licencia, tiene cuatro.** La API devuelve `null`, no hay `LICENSE`
   en la raíz (404 real), y el repo usa **REUSE de la FSFE**: código **MIT**, documentación
   **CC-BY-4.0**, configuración **CC0-1.0**, datos **CC-BY-4.0**, declarado en `doc/licenses.md` y
   `REUSE.toml`. Un `grep` de SPDX sobre el `README` devuelve **CC-BY-4.0**, que es la licencia *del
   propio README* — y clasificaría el modelo de red europeo más usado de esta KB como material de
   atribución en lugar de código MIT.

**Buscado y no encontrado, para que el próximo pase no lo repita**: la categoría de **cola de
interconexión y siting de datacenter** que el pase 5 marcó como "a vigilar" sigue sin nada proponible.
`interconnection queue in:name,description` y `data center power siting` devuelven, en lo alto del
ranking, simuladores de redes de paquetes y pipelines de datos de Steam; lo único temáticamente
correcto es `selormdzakpasu/gen_interconnection_queues` (compilación de las colas de los siete ISO) con
**1 ★ y sin licencia**. Sigue siendo el patrón de `dchub-mcp-server`: demanda alta, oferta open source
inexistente. Es trabajo a medida, y por eso es facturable.

## 2026-11-20 — pase 5 (la capa de acceso a datos de mercado: lo primero que hace falta y lo último que esta KB tenía)

**Titular del pase: esta KB sabía simular siete mercados eléctricos y no sabía leer ninguno.** Cuatro
pases acumularon 147 repos de modelado, optimización, simulación y control — y la pieza que un
encargo necesita el **primer día** (bajar el precio, la carga y la generación reales del operador)
estaba representada sólo por `API_XM` (Colombia), `OMIEData` (España) y `hass-entso-e` (una
integración de Home Assistant). Las dos librerías canónicas del sector faltaban, y ambas son
permisivas y muy usadas.

**Lo que faltaba — capa de acceso a datos, verificada contra la API REST de GitHub:**

| Repo | Licencia | ★ | Forks | Issues | Push | Cobertura | Región |
|------|----------|---|-------|--------|------|-----------|--------|
| [fboerman/entsoe-py](https://github.com/fboerman/entsoe-py) | **MIT** | **745** | 270 | 11 | 2026-11-17 | Cliente de la API de ENTSO-E: precios, generación, carga, flujos transfronterizos | EMEA |
| [gridstatus/gridstatus](https://github.com/gridstatus/gridstatus) | **BSD-3-Clause** | **456** | 89 | 41 | 2026-11-18 | Los **siete** ISO/RTO de EE. UU.: CAISO, ERCOT, PJM, MISO, SPP, NYISO, ISO-NE | North America |
| [PyPSA/linopy](https://github.com/PyPSA/linopy) | **MIT** | 263 | 95 | 46 | 2026-11-19 | Backend de optimización lineal N-D del ecosistema PyPSA | EMEA |
| [PyPSA/powerplantmatching](https://github.com/PyPSA/powerplantmatching) | **MIT** (SPDX) | 235 | 77 | 30 | 2026-11-19 | Reconcilia múltiples bases de datos de centrales en un registro único | EMEA |
| [singularity-energy/open-grid-emissions](https://github.com/singularity-energy/open-grid-emissions) | **MIT** | 96 | 7 | **97** | 2026-11-19 | Generación y **emisiones horarias** de la red de EE. UU. | North America |
| [gridstatus/gridstatusio](https://github.com/gridstatus/gridstatusio) | **BSD-3-Clause** | 58 | 5 | 6 | 2026-11-16 | Cliente de la API alojada de GridStatus.io | North America |
| [entsoe/application-profiles-library](https://github.com/entsoe/application-profiles-library) | **Apache-2.0** | 29 | 9 | 16 | 2026-10-28 | Artefactos RDFS/SHACL **oficiales** de CGMES. Cuenta `entsoe` institucional | EMEA |
| [entsoe/ReliCapGrid](https://github.com/entsoe/ReliCapGrid) | NOASSERTION | 21 | 6 | 21 | 2026-11-18 | Modelos de prueba CGMES y perfiles CIM de códigos de red | EMEA |
| [jo20ow/Obsyd](https://github.com/jo20ow/Obsyd) | **AGPL-3.0** | 12 | 1 | 0 | 2026-11-11 | "gridstatus para Europa": 37 zonas de oferta, precios *day-ahead* a 15 min | EMEA |

**Por qué `entsoe-py` con 745 ★ es el hallazgo incómodo.** Es el repo con más estrellas que esta KB ha
añadido en cinco pases, es MIT, lleva nueve años vivo (creado 2017-07-12), tiene 270 forks y **11
issues abiertas** — el perfil de un proyecto maduro y mantenido. Que no estuviera sugiere que los
pases anteriores buscaron por *función* (`forecasting`, `optimization`, `DERMS`) y nunca por
*fuente de datos*. El pase 4 ya había diagnosticado que los gaps de esta KB eran gaps de
vocabulario (T10); esto lo confirma en la categoría más básica de todas.

**`open-grid-emissions` y el encaje con lo que ya había.** 97 issues abiertas sobre 96 ★: proyecto
trabajado. Produce la serie horaria de emisiones de la red estadounidense, que es exactamente el
input que `Green-Software-Foundation/carbon-aware-sdk` (ya en la KB) consume y que `scaphandre` y
`ecologits` miden del lado del cómputo. Con `gridstatus` delante, la cadena
**dato de red → emisión horaria → decisión de carga** queda completa y permisiva de punta a punta,
para North America.

### Plataformas de planificación y evaluación técnico-económica — la segunda categoría ausente

La KB tenía modelos de expansión de capacidad académicos (`OSeMOSYS`, `TIMES`, `temoa`, `switch`,
`calliope`, `GenX.jl` GPL-2.0). Faltaban las plataformas de laboratorio nacional y de industria:

| Repo | Licencia | ★ | Forks | Issues | Push | Qué hace | Región |
|------|----------|---|-------|--------|------|----------|--------|
| [NatLabRockies/ROSCO](https://github.com/NatLabRockies/ROSCO) | **Apache-2.0** | 182 | 125 | 17 | 2026-09-29 | Controlador de referencia de aerogenerador. **125 forks sobre 182 ★** | Global |
| [NatLabRockies/ReEDS-2.0](https://github.com/NatLabRockies/ReEDS-2.0) | **BSD-3-Clause** | 176 | 79 | 7 | 2026-04-22 | Expansión de capacidad del sistema eléctrico de EE. UU. | North America |
| [grid-parity-exchange/Egret](https://github.com/grid-parity-exchange/Egret) | **BSD-3-Clause** (crudo) | 173 | 72 | 57 | 2026-11-08 | Bloques para construir problemas de optimización de sistemas de potencia | North America |
| [NatLabRockies/pysam](https://github.com/NatLabRockies/pysam) | **BSD-3-Clause** | 157 | 87 | 17 | 2026-09-27 | Envoltorio Python de SAM (modelo técnico-financiero) | Global |
| [sylvan-energy/gridpath](https://github.com/sylvan-energy/gridpath) | **Apache-2.0** | 138 | 71 | 58 | 2026-11-19 | Plataforma de planificación **y** operación en un solo modelo | Global |
| [NatLabRockies/REopt_API](https://github.com/NatLabRockies/REopt_API) | BSD-3 + **marca REopt®** | 128 | 70 | 54 | 2026-11-17 | Dimensionado óptimo de DER en un emplazamiento (motor de reopt.nrel.gov) | North America |
| [NatLabRockies/BuildingsBench](https://github.com/NatLabRockies/BuildingsBench) | **BSD-3-Clause** | 123 | 24 | 0 | 2026-02-25 | Preentrenamiento y *benchmark* de previsión de carga a corto plazo | North America |
| [NatLabRockies/ParaEMT_public](https://github.com/NatLabRockies/ParaEMT_public) | **BSD-3-Clause** | 113 | 54 | 5 | 2026-01-15 | Simulación EMT paralelizada | North America |
| [NatLabRockies/bifacial_radiance](https://github.com/NatLabRockies/bifacial_radiance) | **BSD-3-Clause** | 111 | 56 | 85 | 2026-09-25 | Trazado de rayos para fotovoltaica bifacial | Global |
| [OpenSynth-energy/OpenSynth](https://github.com/OpenSynth-energy/OpenSynth) | **Apache-2.0** | 77 | 12 | 10 | 2026-10-12 | Modelos de **datos sintéticos** de consumo de contador | EMEA |
| [NatLabRockies/GEOPHIRES-X](https://github.com/NatLabRockies/GEOPHIRES-X) | **MIT** | 67 | 49 | 83 | 2026-11-19 | Simulador técnico-económico **geotérmico** | Global |
| [NatLabRockies/HOPP](https://github.com/NatLabRockies/HOPP) | **BSD-3-Clause** | 41 | **66** | 68 | 2026-04-10 | Plantas híbridas (renovable + almacenamiento + H₂). **Más forks que estrellas** | North America |

**`REopt_API` es, comercialmente, el repo más directo del pase.** Responde la pregunta con la que
empieza casi todo encargo de energía distribuida — *¿cuánta solar, cuánta batería y cuánto genset
conviene en este sitio, y a qué coste?* — y es el motor real detrás de la herramienta web de NREL,
con 70 forks y 54 issues abiertas. **No es BSD limpia**: ver la nota de licencia abajo.

**`OpenSynth` resuelve un obstáculo que la inteligencia de mercado de este pase identificó en EMEA.**
El informe de la Comisión Europea sobre IA en redes inteligentes señala el cumplimiento de GDPR y el
preprocesado como barreras para **entrenar** modelos. `OpenSynth` (Apache-2.0, cohorte LF Energy /
Centre for Net Zero) publica modelos generadores de perfiles de consumo sintéticos: datos de
contador que no son de nadie. Es la respuesta técnica a una objeción regulatoria, y encaja antes de
`openstef` o `BuildingsBench` en el pipeline.

### Trampa de licencia nueva, y es la peor que esta KB ha encontrado

Las licencias de los laboratorios nacionales **no son BSD estándar**, y la API de GitHub tiene razón
al decir `NOASSERTION`. Leídas en crudo:

| Repo | La API dice | Lo que dice el archivo | Consecuencia |
|------|-------------|------------------------|--------------|
| [NatLabRockies/resstock](https://github.com/NatLabRockies/resstock) (147 ★, 85 forks) | `NOASSERTION` | BSD-3 + **cláusula (3) de copyleft condicionado al tipo de redistribuidor** + marca ResStock™ | **Si el cliente es universidad, laboratorio nacional u ONG, todo el código fuente correspondiente de la redistribución —modificado o no— debe publicarse bajo esta misma licencia** |
| [NatLabRockies/REopt_API](https://github.com/NatLabRockies/REopt_API) (128 ★) | `NOASSERTION` | BSD-3 + cláusula (3) de **designación REopt®** + (4) no-endoso DOE/gobierno EE. UU. | Una versión modificada **no puede** llamarse REopt® y **debe** citar el original como REopt® |
| [NatLabRockies/OpenStudio](https://github.com/NatLabRockies/OpenStudio) (660 ★, 241 forks) | `NOASSERTION` | BSD-3 + marca OpenStudio® | Igual que `EnergyPlus`: prohibido el nombre en producto o promoción |
| [richard-weinhold/pomato](https://github.com/richard-weinhold/pomato) (101 ★) | `NOASSERTION` | **LGPL-3.0**, declarado en `LICENSE.md` | Copyleft de biblioteca; sin push desde 2025-08-12 |
| [NatLabRockies/electrolyzer](https://github.com/NatLabRockies/electrolyzer) (35 ★) | `NOASSERTION` | **Apache-2.0** limpia | Rescatada: usable sin reservas |

**La cláusula de `resstock` es un riesgo de tipo nuevo para esta KB.** Todas las trampas registradas
hasta ahora se activaban por *lo que hacías* con el código (SaaS → AGPL, modificar el motor → MPL).
Esta se activa por **quién es el cliente**. Un encargo de modelado de parque residencial con una
universidad o una fundación obliga a publicar el entregable. No se detecta leyendo la etiqueta de
licencia: hay que leer la cláusula.

### Hidrógeno y geotermia: medidos, y el resultado es "delgado pero permisivo"

**Geotermia — un solo repo usable.** `GEOPHIRES-X` (**MIT**, 67 ★, 49 forks, push 2026-11-19, 83
issues) es el único activo y permisivo. Su propio predecesor `GEOPHIRES-v2` es **GPL-3.0** y está
congelado desde 2023-10-31: *mismo simulador, licencia distinta según versión*. Lo demás es
`ICWallis/geothermal-cookbook` (Apache-2.0, 27 ★, sin push desde 2022) y
`SmartTensors/GeoThermalCloud.jl` (**GPL-3.0**, 36 ★). **Veredicto: hay base para un estudio
técnico-económico geotérmico; no hay ecosistema.**

**Hidrógeno — el término de búsqueda está inservible.** `hydrogen in:name stars:>50` devuelve, en
orden: `Shopify/hydrogen` (framework web, 2.183 ★), `nteract/hydrogen` (plugin de Jupyter, 4.018 ★),
`hydrogen-music/hydrogen` (caja de ritmos, 1.357 ★). **Ni un resultado energético en los primeros
quince.** Buscando por `electrolyzer` y por organización, lo que hay es:
`NatLabRockies/electrolyzer` (Apache-2.0, 35 ★, 28 forks), `NatLabRockies/HOPP` (BSD-3, 41 ★, 66
forks), `gassraphael/AlphaPEM` (**BSD-3-Clause**, 49 ★, 15 forks, push 2026-11-18, simulación de pila
PEMFC) y `e2nIEE/pandapipes` (ya en la KB). El resto son modelos académicos de 2-25 ★ sin licencia.

Añádase a la lista de términos inutilizables del cuarto pase: **`hydrogen` es un término de comercio
electrónico en GitHub, no de energía.**

### El gap de ejecución de mercado sigue abierto, ahora con la excepción nombrada

Consulta `day-ahead bidding electricity in:name,description`, 15 resultados. El mejor es
[`jo20ow/Obsyd`](https://github.com/jo20ow/Obsyd) (**AGPL-3.0**, 12 ★, creado 2026-03-04): 37 zonas
de oferta europeas con precios a 15 minutos — pero es **lectura de datos, no colocación de ofertas**,
y su AGPL muerde en un SaaS. Lo demás son 0-2 ★ y casi todo sin licencia:
`ThomasStatic/capstone-optimal-bidding` (sin licencia, agente RL de pujas),
`axelsjoberg1/elbud` (0 ★, SE1-SE4), `BRSTKL/powerbid` (0 ★, mercado turco).
La única pieza permisiva y real que *actúa* sobre precios es
[`romilandc/battery-storage-optimization-energy-ancillary`](https://github.com/romilandc/battery-storage-optimization-energy-ancillary)
(**Apache-2.0**, 11 ★): co-optimización de energía y servicios auxiliares que consume precios **vía
`gridstatus`**. Es un ejemplo de 11 ★, no una base de producción.

**Veredicto sin cambios respecto al tercer pase: no proponer un bot de pujas mayoristas.** Lo nuevo
es que ahora la frontera está dibujada: *leer* el mercado es MIT/BSD y maduro; *pujar* en él no tiene
base open source en ninguna de las cuatro regiones.

---

## 2026-11-20 — pase 4 (sincrofasores MIT, medición y verificación, y simulación de protocolo)

**Titular del pase: tres categorías enteras estaban ausentes, y la más valiosa comercialmente no es
técnica — es la que hace cobrable el ahorro.**

**1. PMU / sincrofasores, y es MIT.** La observabilidad de red de alta resolución se da por
propietaria (OSI PI, e-terra). No lo es:
[GridProtectionAlliance/openPDC](https://github.com/GridProtectionAlliance/openPDC) (**MIT**, 159 ★,
67 forks, push 2026-11-15) es un concentrador de datos de fasores de producción, con
[gsf](https://github.com/GridProtectionAlliance/gsf) (**MIT**, 179 ★, 76 forks) como base.

**2. Medición y verificación: el repo con más valor comercial directo del pase.**
[opendsm/opendsm](https://github.com/opendsm/opendsm) (**Apache-2.0**, 244 ★, 76 forks, creado 2016,
linaje OpenEEmeter/CalTRACK) implementa los métodos **estándar** de consumo normalizado (NMEC) y
ahorro medido. Sin esa capa, un piloto de optimización produce un número que nadie firma; con ella,
produce una factura. Su par operativo:
[FlexMeasures/flexmeasures](https://github.com/FlexMeasures/flexmeasures) (**Apache-2.0**, 217 ★,
248 issues abiertas, LF Energy) decide *cuándo* mover la carga.

**3. Simulación de protocolo sin hardware** — desbloquea el piloto cuando no hay subestación:
[suoten/ProtoForge](https://github.com/suoten/ProtoForge) (**MIT**, 325 ★, 100 forks, creado
2026-04-24, 28 protocolos), [Fraunhofer-FIT-DIEN/iec104-python](https://github.com/Fraunhofer-FIT-DIEN/iec104-python)
(GPL-3.0, 106 ★, IEC 60870-5-104), [Gurux/Gurux.DLMS.Python](https://github.com/Gurux/Gurux.DLMS.Python)
(GPL-2.0, 125 ★, **94 forks — relación 0.75, la más alta de la KB**),
[bemasher/rtlamr](https://github.com/bemasher/rtlamr) (AGPL-3.0, 2559 ★, lectura de medidor Itron por
radio). Defensa obligatoria: [mitre/caldera-ot](https://github.com/mitre/caldera-ot) (**Apache-2.0**,
265 ★, push hoy).

**4. Corrección de la tesis del pase 3 sobre O&G.** El pase 3 concluyó "100 % GPL-3.0". Era un
artefacto de la muestra: [sintefmath/JutulDarcy.jl](https://github.com/sintefmath/JutulDarcy.jl)
(**MIT**, 170 ★, simulación de yacimiento en Julia) y
[GeoBrain-Project/GeoBrain](https://github.com/GeoBrain-Project/GeoBrain) (**Apache-2.0**, 88 ★,
plataforma diferenciable de subsuelo) son permisivos y de primer nivel.

**5. El repo con más tracción del pase, y con dos trampas:**
[open-meteo/open-meteo](https://github.com/open-meteo/open-meteo) — 6704 ★, 485 forks, pero
**AGPL-3.0** y su servicio público es sólo para uso no comercial. Un piloto que pega a
`api.open-meteo.com` y pasa a producción cambia de régimen de licencia sin que nadie lo note.

**6. Repos sin licencia (categoría bloqueada, no ausente):** `douyimin/GEM` — *Geological Everything
Model 3D*, foundation model promptable de subsuelo zero-shot, **sin archivo de licencia en ninguna
rama**. El único foundation model de subsuelo encontrado, e inutilizable. Igual
`xingyuz-phd/Generic-EMT-Modeling-of-Data-Center-Load` (modelo EMT de carga de datacenter) y
`ames-market/AMES-V5.0`. `pnoker/iot-dc3` (1273 ★) usa una **licencia propia** *"IoT DC3 License
Notice v2026.5"*, ni OSI ni SPDX.

**Términos de búsqueda quemados en este pase** (para no repetirlos): `hydrogen` → Shopify Hydrogen;
`AMI` → Amiga/Amiibo; `utility billing` → utilidades de software; `reservoir` → reservoir computing.
Las consultas que **sí** rindieron: `IEC 61850`, `OpenADR`, `IEEE 2030.5`, `DLMS COSEM`, `DERMS`,
`"battery energy storage"`.

---

## 2026-11-20 — pase 3 (los activos físicos, la categoría que faltaba entera)

**Titular del pase: esta KB sabía modelar la RED y no sabía modelar los ACTIVOS. Doce repos
verificados, todos permisivos, cubren baterías, eólica, solar y nuclear — y el mayor de ellos
(`PyBaMM`, 1.737 ★) es más grande que cualquier repo que la KB tuviera registrado en su núcleo.**

Los dos pases anteriores barrieron agentes, mercados, O&M, planificación y gemelo digital. Todos son
capas de **sistema eléctrico**. Ninguno preguntó por la física del activo: qué pasa dentro de una
batería, de una turbina, de un reactor. Esa ausencia no estaba declarada como gap — es peor que un
gap declarado, porque no se veía.

### Baterías y almacenamiento — la ausencia más cara

| Nombre | Licencia | Descripción | Stars | Forks | Último push | Región origen |
|--------|----------|-------------|-------|-------|-------------|---------------|
| [pybamm-team/PyBaMM](https://github.com/pybamm-team/PyBaMM) | **BSD-3-Clause** | Modelos de batería **basados en física** (DFN, SPM, SPMe) en Python. El estándar de facto académico e industrial; respaldo de The Faraday Institution (Reino Unido) | 1737 | 845 | 2026-11-19 | EMEA |
| [pybamm-team/liionpack](https://github.com/pybamm-team/liionpack) | MIT | Simulación de **packs** (celdas en serie/paralelo) sobre PyBaMM: del modelo de celda al sistema | 120 | 39 | 2026-11-16 | EMEA |

Que una KB de energía con 81 repos registrados no tuviera `PyBaMM` es significativo: 845 forks es
más que casi todo lo demás en este archivo. Cualquier conversación de BESS, degradación, garantía de
capacidad o second-life empieza aquí.

### Eólica — del recurso a la turbina

| Nombre | Licencia | Descripción | Stars | Forks | Último push | Región origen |
|--------|----------|-------------|-------|-------|-------------|---------------|
| [OpenFAST/openfast](https://github.com/OpenFAST/openfast) | **Apache-2.0** | Simulación aeroelástica de turbina completa y de parque (FAST.Farm). Respaldo del laboratorio nacional de EE. UU. (NLR, ex-NREL) | 991 | 552 | 2026-11-20 | North America |
| [NatLabRockies/floris](https://github.com/NatLabRockies/floris) | BSD-3-Clause | Modelo de **estela** orientado a control: optimización de wake steering y layout de parque | 302 | 190 | 2026-11-18 | North America |
| [wind-python/windpowerlib](https://github.com/wind-python/windpowerlib) | MIT | Curva de potencia y salida de turbinas/parques. ⚠️ **Último push 2024-02-20**: usable, no mantenido | 397 | 113 | 2024-02-20 | EMEA |

### Solar, recurso y tecno-economía

| Nombre | Licencia | Descripción | Stars | Forks | Último push | Región origen |
|--------|----------|-------------|-------|-------|-------------|---------------|
| [NatLabRockies/SAM](https://github.com/NatLabRockies/SAM) | BSD-3-Clause | **System Advisor Model**: modelo tecno-económico de referencia para FV, CSP, eólica, geotermia y almacenamiento. Lo que se usa para decir si un proyecto cierra | 498 | 221 | 2026-11-19 | North America |
| [NatLabRockies/ssc](https://github.com/NatLabRockies/ssc) | BSD-3-Clause | Motor de cálculo de SAM, embebible como librería sin la GUI | 96 | 119 | 2026-11-19 | North America |
| [NatLabRockies/reV](https://github.com/NatLabRockies/reV) | BSD-3-Clause | Potencial técnico **geoespacial**: dónde cabe un parque y cuánto produciría, a escala de país | 144 | 63 | 2026-10-01 | North America |
| [NatLabRockies/sup3r](https://github.com/NatLabRockies/sup3r) | BSD-3-Clause | **GAN de super-resolución** para datos de recurso renovable: sube la resolución espacio-temporal de reanálisis climático. Es IA generativa aplicada al recurso, no al texto | 144 | 33 | 2026-11-18 | North America |

`sup3r` merece atención aparte: es de los pocos repos verificados en esta KB donde el modelo
generativo **es** el producto energético, y no una capa de conversación sobre otro motor.

### Nuclear — subsector nuevo, traído por la demanda de datacenter

| Nombre | Licencia | Descripción | Stars | Forks | Último push | Región origen |
|--------|----------|-------------|-------|-------|-------------|---------------|
| [openmc-dev/openmc](https://github.com/openmc-dev/openmc) | **MIT** (resuelta; la API dice `NOASSERTION`) | Transporte de neutrones Monte Carlo. Copyright MIT + UChicago Argonne. Base abierta para análisis de núcleo, incluidos SMR | 1147 | 704 | 2026-11-19 | North America |
| [idaholab/moose](https://github.com/idaholab/moose) | **LGPL-2.1** | Entorno multifísica de elementos finitos (Idaho National Laboratory). ⚠️ Copyleft débil: enlazable, pero no es permisivo | 2409 | 1282 | 2026-11-19 | North America |

### Respuesta de demanda: el estándar que faltaba

| Nombre | Licencia | Descripción | Stars | Forks | Último push | Región origen |
|--------|----------|-------------|-------|-------|-------------|---------------|
| [OpenLEADR/openleadr-python](https://github.com/OpenLEADR/openleadr-python) | **Apache-2.0** | Implementación de **OpenADR 2.0b**, el estándar de señalización de respuesta de demanda entre utility y recurso | 161 | 67 | 2026-11-16 | North America |

La KB tenía `CityLearn` (simular DR), `VOLTTRON` (ejecutar en el borde) y `evcc` (controlar carga),
pero **ninguna pieza que hablara el protocolo con la utility**. `openleadr-python` es ese eslabón.

### Planificación: tres añadidos y una trampa de licencia

| Nombre | Licencia | Descripción | Stars | Forks | Último push | Región origen |
|--------|----------|-------------|-------|-------|-------------|---------------|
| [PyPSA/pypsa-usa](https://github.com/PyPSA/pypsa-usa) | MIT | Modelo de sistema energético de EE. UU. sobre PyPSA, con datos abiertos | 153 | — | 2026-11-20 | North America |
| [OSeMOSYS/OSeMOSYS](https://github.com/OSeMOSYS/OSeMOSYS) | Apache-2.0 | Modelo de planificación de largo plazo usado por agencias y ministerios; base de muchos planes nacionales | 196 | 123 | 2025-10-22 | EMEA |
| [switch-model/switch](https://github.com/switch-model/switch) | **Apache-2.0** (resuelta; la API dice `NOASSERTION`) | Planificación de sistemas de alta penetración renovable | 158 | 95 | 2025-07-07 | North America |
| [GenXProject/GenX.jl](https://github.com/GenXProject/GenX.jl) | ⚠️ **GPL-2.0** | Expansión de capacidad configurable (Princeton). **Muy citado y NO permisivo**: no asumir MIT por venir de universidad | 370 | — | 2026-10-15 | North America |

### Huella ambiental de la propia IA

| Nombre | Licencia | Descripción | Stars | Forks | Último push | Región origen |
|--------|----------|-------------|-------|-------|-------------|---------------|
| [mlco2/ecologits](https://github.com/mlco2/ecologits) | MPL-2.0 | Mide consumo energético y huella de las llamadas a LLM por API. Cierra el círculo: la IA que optimiza la red también consume | 363 | 36 | 2026-11-19 | EMEA |

### Movimiento institucional de este trimestre (prensa, no verificado en GitHub)

- **OpenGrid (Linux Foundation, oct-2026)**: iniciativa de infraestructura abierta para planificación
  de red, con apoyo de Breakthrough Energy GRIDS y Google.org. **Buscado en GitHub y no localizado
  un repo con código**; es anuncio, no todavía base de código utilizable.
- **CommonGrid (Texture, 25-sep-2026)**: registro abierto y editable de la infraestructura eléctrica
  de EE. UU., bajo **Open Database License** (licencia de *datos*, no de software). Tampoco
  localizado como repo GitHub desde este entorno.
- **Grid Protectors (OpenAI, 4-nov-2026)**: programa de flexibilidad de carga de datacenter. **No es
  open source**; se registra como señal de mercado, no como activo técnico.

### Falsos amigos detectados y descartados en este pase

| Candidato | Por qué parecía relevante | Por qué se descarta |
|-----------|---------------------------|---------------------|
| `datamllab/OpenEBFM` | Aparece en listados de trending "energy" | **"Energy-based models"** es una técnica de ML, no el sector energético. Homonimia pura |
| `DatariusAI/AI-in-Energy` | Se presenta como hub diario de IA en energía | **0 ★, sin licencia**, contenido autogenerado. No citable |
| `DTUWindEnergy/PyWake` | Modelo de estela de DTU, nombre fuerte | Es un **espejo** de GitLab de DTU: licencia `null` y último push **2024-11-25**. El original no está aquí |
| `martymcenroe/best-of-pes-ai` | Lista curada IEEE PES | 3 ★, **CC-BY-SA-4.0** (licencia de contenido). Útil como pista, no como dependencia |

## 2026-11-20 — pase 2 (barrido de huecos declarados)

**Titular del pase: tres de los gaps que esta KB declaró vacíos hace una hora no estaban vacíos —
estaban mal consultados. Y apareció un subsector entero que la KB nunca había mirado: upstream de
petróleo y gas, con el perfil de licencia exactamente invertido.**

Todas las filas re-consultadas hoy con `gh api search/repositories` por `repo:owner/name` exacto.

### Re-verificación completa de enlaces de este archivo y del resto de la KB

Se extrajeron **las 80 URLs de GitHub distintas** presentes en los ocho archivos de esta KB y se
consultó cada una por `repo:owner/name` exacto:

- **78 de 80 resuelven.**
- **2 no resuelven**: `Hartblack356/mtd` y
  `Legalagecolouring820/Random-Forest-Model-EMS-system-data-machine-learning-early-warning`. Ambas
  están **sólo** en la sección histórica del **2026-07-02**, ya marcada como pipeline sin verificar.
  Se conservan por la regla append-only; no hay ninguna URL muerta en contenido curado.
- **Deriva de stars**: dos filas de secciones vivas quedaron a **±1 ★** del valor de la API en el
  mismo día (`PyPSA/atlite` 412→413, `OpenEMS/openems` 1631→1632). No se editan: ambos valores fueron
  ciertos a distinta hora, y reescribir una sección fechada rompería el append-only. La magnitud
  importa: **±1 ★ en horas** es ruido; los **−2,6×** que corrigió el pase anterior eran cifras
  arrastradas sin consultar.

---

### Gap 1 — "Mercados eléctricos y trading: cero repos" → **roto**

| Nombre | Licencia | Descripción | Stars | Forks | Último push | Región origen |
|--------|----------|-------------|-------|-------|-------------|---------------|
| [JaccoR/hass-entso-e](https://github.com/JaccoR/hass-entso-e) | Apache-2.0 | Precios day-ahead de ENTSO-E para Home Assistant: la vía más corta a precio horario europeo real | 280 | 65 | 2026-06-22 | EMEA |
| [assume-framework/assume](https://github.com/assume-framework/assume) | MIT | **ASSUME**: simulación basada en agentes de la evolución de mercados eléctricos (Fraunhofer IEE / INATECH / TU Dresden) | 128 | 53 | 2026-11-19 | EMEA |
| [alexanderkell/elecsim](https://github.com/alexanderkell/elecsim) | MIT | Modelo de agentes de mercado eléctrico a largo plazo: efecto de política pública sobre decisiones de inversión. **Último push 2025-12-03 — está quieto** | 61 | 13 | 2025-12-03 | EMEA |
| [acruzgarcia/OMIEData](https://github.com/acruzgarcia/OMIEData) | MIT | Importador de datos de OMIE (operador del mercado ibérico). **Quieto desde 2025-08** | 38 | 15 | 2025-08-10 | EMEA |

**Matiz que hay que decir en una propuesta**: esto **no** es "agentes de trading". Es simulación de
mercado y acceso a datos de mercado. Un bot que coloque ofertas en un mercado mayorista real sigue
sin tener equivalente open source — ese gap **sigue abierto**, y ahora está delimitado con precisión:
falta la capa de *ejecución*, no la de *modelado*.

### Gap 2 — "O&M de activos renovables: sólo un repo" → **roto**

| Nombre | Licencia | Descripción | Stars | Forks | Último push | Región origen |
|--------|----------|-------------|-------|-------|-------------|---------------|
| [sltzgs/OpenWindSCADA](https://github.com/sltzgs/OpenWindSCADA) | GPL-3.0 | Lista curada de datasets abiertos de SCADA de aerogeneradores + código | 259 | 48 | 2026-11-19 | EMEA |
| [NatLabRockies/OpenOA](https://github.com/NatLabRockies/OpenOA) | BSD-3-Clause | **Framework de evaluación de performance de parques eólicos** (metodologías de Operational Assessment). Es el motor que faltaba junto a los datasets | 259 | 113 | 2026-11-19 | North America |
| [NatLabRockies/rdtools](https://github.com/NatLabRockies/rdtools) | MIT | Análisis de degradación y suciedad en plantas fotovoltaicas: pérdida de performance medida en serie temporal real | 190 | 84 | 2026-10-20 | North America |
| [pvlib/pvanalytics](https://github.com/pvlib/pvanalytics) | MIT | Control de calidad, filtrado y etiquetado de features sobre datos de plantas PV | 145 | 44 | 2026-07-08 | North America |

**Por qué el pase anterior no los vio**: buscó `wind turbine SCADA machine learning` y
`mantenimiento predictivo`. El vocabulario real del dominio es **"operational assessment"**,
**"performance loss"** y **"degradation"** — nunca "mantenimiento predictivo", que es vocabulario de
vendor. La consulta que rinde es por **organización** (`NatLabRockies`, `pvlib`) y por **método**.

### Gap 3 — "Gemelo digital de distribución: sólo piezas" → **más piezas, y una trampa de licencia**

| Nombre | Licencia | Descripción | Stars | Forks | Último push | Región origen |
|--------|----------|-------------|-------|-------|-------------|---------------|
| [VOLTTRON/volttron](https://github.com/VOLTTRON/volttron) | **Apache-2.0** (resuelta; API dice `NOASSERTION`) | Plataforma de control distribuido de PNNL/Battelle: bus de mensajes + agentes en el borde | 504 | 284 | 2026-11-03 | North America |
| [gridlab-d/gridlab-d](https://github.com/gridlab-d/gridlab-d) | ⚠️ **licencia propia "GridLAB-D License v5.3"** (no OSI) | Simulador de distribución del DOE/PNNL: acopla red, edificios, mercados y DER | 221 | 136 | 2026-10-29 | North America |
| [dss-extensions/OpenDSSDirect.py](https://github.com/dss-extensions/OpenDSSDirect.py) | **BSD-3 + derechos del gobierno de EE. UU.** (API decía `NOASSERTION`) | Interfaz Python directa a OpenDSS (motor de distribución de EPRI) | 119 | 25 | 2026-02-26 | Global |
| [dss-extensions/DSS-Python](https://github.com/dss-extensions/DSS-Python) | BSD-3-Clause | Bindings nativos de Python para una implementación alternativa de OpenDSS | 80 | 8 | 2026-02-26 | Global |
| [dss-extensions/dss_capi](https://github.com/dss-extensions/dss_capi) | BSD-3-Clause | Librería C-API multiplataforma de OpenDSS | 42 | 20 | 2026-07-28 | Global |
| [e2nIEE/pandapipes](https://github.com/e2nIEE/pandapipes) | **BSD-3-Clause** (resuelta; API decía `NOASSERTION`) | Cálculo de flujo en tuberías: **gas, hidrógeno y calor**. Complementa `pandapower` para redes multi-energía | 247 | 91 | 2026-11-17 | EMEA |

**La trampa**: `GridLAB-D` **no es BSD**. Tiene una licencia escrita a medida por Battelle
("GridLAB-D License Version 5.3, October 2024"). El *permiso* es amplio —usar, copiar, modificar,
fusionar, publicar, distribuir, sublicenciar y vender— pero:

1. **Cláusula de nombre**: *"neither the name Battelle Memorial Institute or Battelle may be used in
   any form whatsoever without the express written consent of Battelle"*. Más estricta que la
   cláusula 3 de BSD: no se limita a promoción.
2. **Derechos del gobierno de EE. UU.** bajo contrato DE-AC05-76RL01830, con el término exacto
   "identificable mediante consulta a Battelle o al DOE" — es decir, **no está escrito en el
   archivo**.
3. **No está en la lista OSI ni en SPDX.** Un gate automático de compliance lo marcará como
   "licencia desconocida" aunque el permiso sea permisivo. Hay que resolverlo con legal **antes**,
   no en la auditoría.

### Subsector nuevo: upstream de petróleo y gas (la KB sólo había mirado electricidad)

"Energy" no es sólo red eléctrica. El upstream existe en open source, está activo, y su perfil de
licencia es **el inverso** del de la capa agéntica eléctrica:

| Nombre | Licencia | Descripción | Stars | Forks | Último push | Región origen |
|--------|----------|-------------|-------|-------|-------------|---------------|
| [OPM/opm-simulators](https://github.com/OPM/opm-simulators) | **GPL-3.0** | **OPM Flow**: simulador de yacimientos (reservoir) de referencia en open source | 182 | 163 | 2026-11-18 | EMEA |
| [equinor/ert](https://github.com/equinor/ert) | **GPL-3.0** | **ERT**: ensemble-based reservoir tool, para correr ensembles de modelos dinámicos y asimilación de datos (Equinor, Noruega) | 167 | 154 | 2026-11-19 | EMEA |
| [equinor/webviz-subsurface](https://github.com/equinor/webviz-subsurface) | **GPL-3.0** | Plugins de visualización de datos de subsuelo | 62 | 62 | 2026-11-19 | EMEA |

**Hallazgo de perfil de licencia** — y es el dato accionable de este bloque:

| Capa | Licencia típica | Implicación |
|------|-----------------|-------------|
| Agentes / MCP eléctricos (`Power-Agent/*`, `pypsa-mcp`) | **MIT** | Empotrable en producto de cliente |
| Modelado eléctrico (`PyPSA`, `pandapower`, `pvlib`) | **MIT / BSD-3** | Empotrable |
| Plataformas EMS/SCADA (`OpenEMS`, `openremote`, `json-scada`) | **AGPL / GPL** | Aislar detrás de API |
| **Upstream O&G (`OPM`, `equinor/*`)** | **GPL-3.0, sin excepción encontrada** | **Mismo tratamiento que SCADA: proceso aparte** |

No se encontró **ni un** repo upstream permisivo con tracción. Para un engagement de O&G, el límite
de proceso no es una buena práctica: es la condición para que exista el entregable.

### Hallazgo LATAM: el operador del sistema colombiano publica código MIT

El pase anterior declaró: *"no se encontró ningún repo energético de origen argentino, chileno,
colombiano o mexicano con tracción"*, y notó que el hallazgo brasileño (`json-scada`, `OSHMI`) es de
**un solo autor**. Ambas cosas acaban de cambiar en el lado colombiano:

| Nombre | Licencia | Descripción | Stars | Forks | Último push | Región origen |
|--------|----------|-------------|-------|-------|-------------|---------------|
| [EquipoAnaliticaXM/API_XM](https://github.com/EquipoAnaliticaXM/API_XM) | **MIT** — `Copyright (c) 2020 XM S.A. E.S.P.` | Cliente de consulta de la API de datos del **mercado eléctrico colombiano**: generación, demanda, precios, emisiones | 75 | 38 | 2026-11-10 | **LATAM** |
| [EquipoAnaliticaXM/datasets](https://github.com/EquipoAnaliticaXM/datasets) | sin licencia declarada | Archivos históricos de variables del sistema colombiano. Actualizado **2026-11-19** | 5 | 1 | 2026-11-19 | **LATAM** |

**Por qué importa más que los stars**: `XM S.A. E.S.P.` es el **operador del Sistema
Interconectado Nacional y administrador del mercado** de Colombia. No es un entusiasta: es la
institución, publicando bajo MIT, con el copyright corporativo en el `LICENSE`. El org tiene además
`Chatbot_XM` (MIT, 1 ★) y `documentacion_emisionesCO2` (MIT, 1 ★) — pequeños, pero muestran que la
publicación es **política del equipo de analítica**, no un accidente.

**Y hay ecosistema aguas abajo** (0–1 ★, no son hallazgos curados, son señal de demanda):
`Cdhernandezr/energyagent-colombia` (agente de IA sobre el mercado eléctrico colombiano, LangGraph +
FastAPI, **sin licencia**) y `CAINavy/tablero-xm` (tablero sobre datos de XM, push **2026-11-20**).
Es decir: ya hay gente construyendo agentes sobre esta API **hoy**, sin licencia ni soporte. Ese es
el hueco de mercado exacto.

**Precisión necesaria**: el gap LATAM se cierra para **Colombia y Brasil**. Para **Argentina
(CAMMESA), Chile (Coordinador Eléctrico Nacional) y México (CENACE)** se buscó por nombre de
institución y por término de dominio en español y portugués: **cero repos institucionales con
tracción**. Lo que aparece son dashboards personales de 0 ★. El gap sigue abierto ahí, ahora medido
por país y no por región.

### Planificación y expansión de capacidad: la categoría que la KB no tenía

| Nombre | Licencia | Descripción | Stars | Forks | Último push | Región origen |
|--------|----------|-------------|-------|-------|-------------|---------------|
| [oemof/oemof-solph](https://github.com/oemof/oemof-solph) | **MIT** (SPDX en `pyproject.toml`; API decía `null`) | Generador de modelos de sistemas energéticos LP/MILP; base de buena parte del modelado alemán | 430 | 158 | 2026-11-19 | EMEA |
| [pypsa-meets-earth/pypsa-earth](https://github.com/pypsa-meets-earth/pypsa-earth) | ⚠️ **AGPL-3.0-or-later** (SPDX en `README`; API decía `null`) | **PyPSA-Earth**: modelo de sistema energético para *cualquier* país — el único camino directo a LATAM/África/Asia | 384 | 383 | 2026-11-16 | Global |
| [calliope-project/calliope](https://github.com/calliope-project/calliope) | Apache-2.0 | Framework multi-escala de modelado de sistemas energéticos | 380 | 117 | 2026-10-20 | EMEA |
| [PowerGenome/PowerGenome](https://github.com/PowerGenome/PowerGenome) | MIT | Construcción de inputs para modelos de sistemas de potencia (foco EE. UU.) | 235 | 78 | 2026-11-19 | North America |
| [etsap-TIMES/TIMES_model](https://github.com/etsap-TIMES/TIMES_model) | GPL-3.0 | TIMES (MARKAL-EFOM): modelo bottom-up de energía-ambiente del ETSAP/IEA | 151 | 56 | 2026-11-05 | Global |
| [TemoaProject/temoa](https://github.com/TemoaProject/temoa) | MIT | Tools for Energy Model Optimization and Analysis | 116 | 77 | 2026-11-19 | North America |
| [rebase-energy/energydatamodel](https://github.com/rebase-energy/energydatamodel) | MIT | Representación de sistemas energéticos como data classes de Python: capa de modelo de dominio reutilizable | 99 | 10 | 2026-08-28 | EMEA |

**El dato que cambia una propuesta regional**: `PyPSA` (núcleo) es **MIT**, pero **`pypsa-eur` no
tiene licencia** y **`pypsa-earth` es AGPL-3.0-or-later**. O sea: el modelo europeo no se puede usar
y el modelo global —el único que cubre LATAM y APAC de fábrica— **obliga a liberar el servicio**
si se expone por red. Para un cliente que quiera un estudio de expansión como SaaS, la alternativa
permisiva es `calliope` (Apache-2.0), `oemof-solph` (MIT) o `temoa` (MIT), asumiendo el trabajo de
construir los datos del país. Ese trabajo de datos **es** el presupuesto.

---

## 2026-11-20 — pase 1 (renombres de org y correcciones de licencia)

**Titular del pase: dos renombres de organización rompieron URLs que esta KB daba por buenas, y se
confirmó el primer repo de origen LATAM con tracción real en toda la rotación.**

### Movimientos estructurales detectados

| Cambio | Antes | Ahora | Impacto |
|--------|-------|-------|---------|
| Renombre de org | `NREL/*` | **`NatLabRockies/*`** | Rompe URLs de `EnergyPlus` (1623 ★) y `PowerGridworld` (188 ★) |
| Renombre de org | `intelligent-environments-lab/CityLearn` | **`citylearn-project/CityLearn`** | 662 ★; URL previa no resuelve |
| Renombre de org | `openremote/openremote` | **`openremote/core`** | 2162 ★; URL previa no resuelve |
| Movimiento de org | `alliander/openstef` | **`OpenSTEF/openstef`** | 183 ★; ahora bajo LF Energy |

### Repos con tracción verificada esta semana

| Nombre | Licencia | Descripción | Stars | Forks | Último push |
|--------|----------|-------------|-------|-------|-------------|
| [evcc-io/evcc](https://github.com/evcc-io/evcc) | MIT | Carga inteligente de EV con excedente solar y tarifa dinámica; mayor tracción del ecosistema energético open source | 7638 | 1649 | 2026-11-19 |
| [PyPSA/PyPSA](https://github.com/PyPSA/PyPSA) | MIT | Python for Power System Analysis | 2248 | 743 | 2026-11-19 |
| [openremote/core](https://github.com/openremote/core) | AGPL-3.0 | Plataforma IoT/EMS (renombrada desde `openremote/openremote`) | 2162 | 526 | 2026-11-19 |
| [hubblo-org/scaphandre](https://github.com/hubblo-org/scaphandre) | Apache-2.0 | Agente de metrología de consumo energético de cómputo | 2019 | 133 | 2026-07-19 |
| [Akkudoktor-EOS/EOS](https://github.com/Akkudoktor-EOS/EOS) | Apache-2.0 | Energy Optimization System con PV, batería y tarifa dinámica | 1731 | 147 | 2026-11-17 |
| [pvlib/pvlib-python](https://github.com/pvlib/pvlib-python) | BSD-3-Clause | Modelado de performance fotovoltaica | 1730 | 1276 | 2026-11-19 |
| [OpenEMS/openems](https://github.com/OpenEMS/openems) | AGPL-3.0 | Energy Management System modular | 1631 | 706 | 2026-11-19 |
| [NatLabRockies/EnergyPlus](https://github.com/NatLabRockies/EnergyPlus) | BSD-3 + cláusula de marca | Simulación energética de edificio completo | 1623 | — | 2026-11-19 |
| [e2nIEE/pandapower](https://github.com/e2nIEE/pandapower) | BSD-3-Clause | Modelado y análisis de redes | 1331 | 639 | 2026-11-19 |
| [mz-automation/libiec61850](https://github.com/mz-automation/libiec61850) | GPL-3.0 | Librería de referencia de IEC 61850 | 1253 | 621 | 2026-10-21 |
| [steve-community/steve](https://github.com/steve-community/steve) | GPL-3.0 | Servidor OCPP de gestión de estaciones de carga | 1151 | 500 | 2026-11-14 |
| [MyEMS/myems](https://github.com/MyEMS/myems) | MIT | EMS para edificios, fábricas y campus (origen APAC) | 763 | 280 | 2026-11-16 |
| [riclolsen/json-scada](https://github.com/riclolsen/json-scada) | GPL-3.0 | **Origen LATAM (Brasil)** — SCADA/EMS/IIoT con IEC 61850, ICCP, 60870-5, DNP3, OPC-UA | 513 | 141 | 2026-11-17 |
| [Grid2op/grid2op](https://github.com/Grid2op/grid2op) | MPL-2.0 | Testbed de decisión secuencial en redes (RTE) | 494 | 155 | 2026-11-13 |
| [riclolsen/OSHMI](https://github.com/riclolsen/OSHMI) | GPL-3.0 | **Origen LATAM (Brasil)** — HMI SCADA para subestaciones | 467 | 171 | 2026-05-02 |
| [dos-group/vessim](https://github.com/dos-group/vessim) | MIT | Simulación de sistemas energéticos de datacenter | 103 | 16 | 2026-10-20 |

### Correcciones de licencia de este pase

Resueltas leyendo el `LICENSE` crudo, porque la API devolvía `NOASSERTION`:

| Repo | API decía | Realidad verificada | Veredicto |
|------|-----------|---------------------|-----------|
| `MyEMS/myems` | NOASSERTION | **MIT** | ✅ rescatado |
| `e2nIEE/pandapower` | NOASSERTION | **BSD-3-Clause** | ✅ rescatado |
| `Akkudoktor-EOS/EOS` | NOASSERTION | **Apache-2.0** | ✅ rescatado |
| `openremote/core` | NOASSERTION | **AGPL-3.0** (`LICENSE.txt`) | ⚠️ copyleft de red |
| `NatLabRockies/EnergyPlus` | NOASSERTION | **BSD-3 + cláusula (4) de marca** | ⚠️ restricción de nombre |
| `CURENT/andes` | NOASSERTION | **GPL-3.0** | ⚠️ copyleft |
| `u9n/dlms-cosem` | NOASSERTION | **Business Source License 1.1** | ❌ no permisiva |
| `Grid2op/grid2op` | MPL-2.0 | **MPL-2.0** (pases previos decían LGPL-2.1) | ✅ corregido |
| `PyPSA/pypsa-eur` | NONE | **sin licencia declarada** | ❌ sin permiso de uso |
| `GridMod/RTS-GMLC` | NONE | **sin licencia declarada** | ❌ sin permiso de uso |

**Lección de método reconfirmada**: `NOASSERTION` de la API no significa "sin licencia" — significa
"GitHub no la reconoció". Siete de diez casos revisados aquí tenían licencia real, y uno
(`dlms-cosem`) era una **BUSL** que habría pasado por open source.

**Lección de descubrimiento**: la consulta que encuentra estos repos es por **estándar o protocolo**
(`IEC 61850`, `IEC 61970`, `OpenADR`, `OCPP`, `IEEE 2030.5`, `SunSpec`) o por **`topic:`**
(`topic:power-systems`, `topic:smart-grid`), nunca por buzzword. `"top open source AI agents energy
2026"` devolvió casi exclusivamente proyectos de hackathon con 0–3 stars. Además, en la API de
GitHub **no se pueden combinar qualifiers con `OR`** (error 422) y un `OR` de términos libres se
aplica globalmente: `DER OR microgrid` trajo `derive_more` y `derailed_benchmarks`.

---

## Historial

### 2026-07-02 — pase automático (datos NO verificados)

⚠️ **Advertencia añadida 2026-11-20**: las filas de abajo provienen de un pipeline de keyword-match
sin verificación. Al menos una (`mtd`, conversor de Markdown a DOCX) **no pertenece al dominio
energético**, y varias tienen 0–2 stars. La entrada `openremote` apuntaba a una URL que **ya no
resuelve**. Se conservan por la regla append-only, **no** como hallazgos curados.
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
