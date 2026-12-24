---
industry: energy
region: Global
updated: 2026-12-24
---

# 🏗️ Repos fundacionales — energy

> Bases sobre las cuales construir: licencia abierta, comunidad activa, mantenimiento verificado.
> Todas las filas verificadas contra la GitHub REST API el **2026-11-20**.

## Pase 69 (2026-12-24) — puerta nº 42: **los cimientos de esta puerta NO son energéticos y por primera vez eso es una VENTAJA — la verificación de contacto es un problema resuelto que sólo hay que apuntar**

En las cuarenta y una puertas anteriores, «los cimientos no son energéticos» fue siempre una
queja. **Aquí es el hallazgo.** Verificar que un correo, un teléfono o una dirección siguen
siendo válidos es un problema **genérico, maduro y permisivamente licenciado**; el deber
regulatorio que lo exige es **energético y nuevo**. La intervención es el cable entre los dos, y
es de semanas.

### Los cimientos, verificados hoy por dos canales y con la licencia leída en crudo

| Repo | Licencia | ★ | Push | Por qué es cimiento de esta puerta | Región |
|---|---|---|---|---|---|
| [reacherhq/check-if-email-exists](https://github.com/reacherhq/check-if-email-exists) | **MIT** | 10.679 | 2026-12-16 | El verificador abierto más adoptado: MX, SMTP, catch-all, cuentas de rol, **sin enviar nada**. Usable en lote sobre un padrón entero | EMEA (FR) |
| [AfterShip/email-verifier](https://github.com/AfterShip/email-verifier) | **MIT** | 1.676 | 2026-12-24 | Biblioteca Go embebible en un servicio; la vía permisiva para un verificador propio | APAC (HK) |
| [securitybunker/databunker](https://github.com/securitybunker/databunker) | **MIT** | 1.503 | 2026-12-17 | Bóveda de dato personal con **caducidad, consentimiento y traza auditable**: donde vive el `verified_at` y su prueba | EMEA |
| [openremote/core](https://github.com/openremote/core) | NOASSERTION ⚠️ | 2.243 | 2026-12-24 | Reglas de notificación multicanal sobre activos: el **despachador** al que se le pone delante el verificador | EMEA (NL) |
| [RohanNagar/jmail](https://github.com/RohanNagar/jmail) | **MIT** | 195 | 2026-12-24 | Validación estricta de sintaxis en Java: la capa barata que filtra antes de gastar una consulta SMTP | North America |
| [EquipoAnaliticaXM/API_XM](https://github.com/EquipoAnaliticaXM/API_XM) | **MIT** | 79 | 2026-11-25 | Ancla institucional LATAM re-verificada: prueba de que el canal público de la región responde | LATAM (CO) |

**Seis filas reales por encima del mínimo de cinco. Cero filas de cabecera, cero filas de
ejemplo.** ⚠️ `openremote/core` se publica **con su defecto a la vista**, no limpio: su
`LICENSE.txt` son **172.958 B** de licencias concatenadas (`affero` 17, GPL desnuda 26,
`Apache License` 36) — es un **inventario**, no una licencia. **No se recomienda como base
concedida hasta resolver la adjudicación fichero a fichero** (`69-L3`).

### 🔑 El cambio de nombre del cimiento, y por qué esta tabla se escribe con `openremote/core`

Hasta hoy esta KB escribía **`openremote/openremote`**, y `git ls-remote` lo confirmaba vivo en
cada pase. **Lo confirmaba mal:** git sigue la redirección del renombre en silencio. El slug
vigente es **`openremote/core`**, y los dos resuelven al mismo `HEAD` (`111b8927f144…`),
**que es la prueba del renombre por contenido**. La fila de arriba es la primera de esta KB
escrita con el nombre canónico. Ver `compose/code/p69-stale-slug-gate/`.

🔧 **Regla portable para la flota: antes de descartar un repo por «abandonado» busca su
predecesor (lección de `volttron`, ya en este fichero), y antes de escribir su URL busca su
SUCESOR.** Son el mismo fallo —el renombre— visto desde los dos extremos, y esta KB llevaba
registrado sólo uno de los dos.

### 🔴 Lo que NO es cimiento aquí, dicho para que no se lea como cobertura

- **No hay repositorio energético de verificación de contacto.** Ninguno de los 1.428 slugs
  catalogados en esta KB implementa la función para un punto de suministro.
- **No hay cimiento para la verificación POR CRUCE DE PADRONES**, que es la forma que eligió
  Brasil (coincidencia CadÚnico/BPC ↔ unidad consumidora). Es la variante del deber con **más
  norma y menos código** del plano.
- **No hay cimiento para constatar la ENTREGA de un aviso regulado** (acuse, rebote duro,
  reintento por segundo canal), que es lo que North America sí obliga. Los verificadores de
  arriba comprueban que una dirección *podría* recibir; ninguno certifica que *recibió*.

## Pase 68 (2026-12-24) — puerta nº 41: **los cimientos de este plano existen, son MIT y están en LATAM — y el artefacto más cercano al caso no tiene licencia, por segundo pase consecutivo**

**Los cimientos del plano del corredor son brasileños, y no por casualidad: Brasil es la única
de las cuatro regiones que escribe el deber** (ver `intel/market.md`). Donde hay norma hay
padrón, y donde hay padrón hay quien lo lee.

### 🥇🥇🥇 `diegonerii/Dados-Abertos-Setor-Eletrico-Brasileiro` — la base del plano

- **★ 101 · MIT · push 2026-12-22 · VIVO (`git ls-remote` rc=0)**
- Licencia leída cruda: **`main/LICENSE.txt`, 1.053 B, `sha256₁₂ 9a859e28bd7f`** — cuerpo
  canónico MIT.
- ⚠️ **Y aquí `67-L5` se cobró su primera pieza: el fichero NO existe como `LICENSE`.** Sólo
  como **`LICENSE.txt`**. Una enumeración que probara sólo `LICENSE` habría declarado este
  repo **sin licencia** y lo habría descartado: es el repo con más estrellas del plano.
- **Qué es:** biblioteca Python para acceder, recolectar y tratar los datos abiertos del sector
  eléctrico brasileño. **Es la puerta de entrada al padrón de agentes de ANEEL/CCEE**, que es
  justo el objeto que el deber de este plano mueve.

### Las demás filas, todas verificadas en este pase

| Repo | ★ | Licencia (leída cruda) | Bytes · `sha256₁₂` | Push | Papel en el plano |
|---|---|---|---|---|---|
| [`diegonerii/Dados-Abertos-Setor-Eletrico-Brasileiro`](https://github.com/diegonerii/Dados-Abertos-Setor-Eletrico-Brasileiro) | 101 | **MIT** (`main/LICENSE.txt`) | 1.053 · `9a859e28bd7f` | 2026-12-22 | **El padrón**: acceso a los datos abiertos del sector |
| [`Quantilica/aneel-fetcher`](https://github.com/Quantilica/aneel-fetcher) | 0 | **MIT** (`main/LICENSE`) | 1.067 · `81dfe0b57f47` | 2026-12-23 | Colector y conversor Lake/Hive de datos abiertos de ANEEL |
| [`luscaarmstrong1/mercado-livre-energia-simulador`](https://github.com/luscaarmstrong1/mercado-livre-energia-simulador) | 0 | **MIT** (`master/LICENSE`) | 1.062 · `2907d5e82cf6` | 2026-10-18 | **La vía de vuelta**: simulador regulatorio de migración **ACR ⇄ ACL**, que es exactamente a dónde cae el cliente cuando su agente se desliga |
| [`paulomeneghelli/spirit-energy-platform`](https://github.com/paulomeneghelli/spirit-energy-platform) | 0 | **MIT** (`main/LICENSE`) | 1.072 · `b7193f6d2717` | 2026-07-27 | Automatiza la integración de una comercializadora: el lado del agente |
| [`CaioNepomuceno2/gd-hosting-capacity`](https://github.com/CaioNepomuceno2/gd-hosting-capacity) | 0 | **MIT** (`main/LICENSE`) | 1.088 · `dbe9a6513e37` | 2026-11-06 | Lado distribuidora: saturación de transformadores con GD solar |
| [`apache/ofbiz-framework`](https://github.com/apache/ofbiz-framework) | 1.190 | **Apache-2.0** | — | 2026-12-24 | **El libro de clientes y contratos**: a quién hay que avisar |
| [`e2nIEE/pandapower`](https://github.com/e2nIEE/pandapower) | 1.355 | **BSD** (la API decía `NOASSERTION`) | 1.702 · `115ae3808a95` | 2026 | El área de red, que decide el responsable de suministro |

**Siete filas, siete repos VIVOS por `git ls-remote`, cero filas de cabecera o de ejemplo.**
El control negativo (`gmilano/no-existe-control-negativo-68`) devolvió **rc=128**, como debe.

### 🔴 `alexmotaflows/notebook-pdc-ccee` — el más cercano al caso, y es inembarcable

- **★ 0 · push 2026-10-27 · VIVO** · **SIN FICHERO DE LICENCIA en 6 grafías × 2 ramas**
  (`LICENSE`, `LICENSE.md`, `LICENSE.txt`, `COPYING`, `license`, `LICENCE` × `main`, `master`).
- **Qué es:** un *notebook* de **PDC de la CCEE** — los Procedimentos de Comercialização, que es
  donde vive literalmente el deber de notificar a los representados.
- 🔑 **Segundo pase consecutivo en que el artefacto MÁS CERCANO AL DEBER no tiene concesión**
  (el `pase 67` midió lo mismo en `heke99/gridex-ops-platform`). 📌 **No es mala suerte: quien
  implementa el detalle normativo de un mercado concreto está escribiendo para sí mismo, y no
  publica una licencia porque no espera que nadie más lo use.**

## Pase 67 (2026-12-24) — puerta nº 40: **el único artefacto del mundo que implementa el caso DECLARA EN SU CABECERA que no envía nada — y no tiene licencia**

**Los cimientos de este plano son uno solo, y hay que decir lo que le pasa antes de nombrarlo.**

### 🥇🥇🥇 `heke99/gridex-ops-platform` — la implementación existe, es seria, y es inembarcable

Plataforma de operaciones de mercado eléctrico **sueca**, que implementa **`sistahandsleverans`**
(suministro de último recurso) bajo la **Elmarknadslagen (2026:1281), 11 kap. 26–32 §§ y
12 kap. 4–6 §§, en vigor 2027-07-01**.

| Campo | Valor medido |
|---|---|
| Repo | [`heke99/gridex-ops-platform`](https://github.com/heke99/gridex-ops-platform) |
| ★ / forks | **0 / 0** |
| Licencia | 🔴 **NINGUNA** — `LICENSE`, `LICENSE.md` y `license` dan **HTTP 404** |
| Push / creación | **2026-12-24** (hoy) / 2026-03-24 |
| Lenguaje | PLpgSQL |
| Vida | `git ls-remote` **rc=0 VIVO** |
| Migración leída | `supabase/migrations/20261223100000_last_resort_supply_cases.sql`, **51.521 B** |

Lo que la migración construye, leído byte a byte: tabla `last_resort_area_sources` con
procedencia (`source_reference`, `publisher`, `published_on`, `retrieved_on`), **restricción de
cuatro ojos** (`reviewed_by` ≠ `registered_by`), expedientes en `customer_cases` con
`source_business_process = 'last_resort_supply'`, historial en `customer_case_events` y tareas
en `customer_operation_tasks` con tipos `last_resort_urgent_review`, `last_resort_request`,
`last_resort_takeover`, **`last_resort_information`** y `last_resort_contract_followup`.

🔑 **Y entonces la cabecera dice esto:**

> `-- Beslutet fattas av lib/ediel/rulebook/lastResort.ts. Databasen sparar underlag,`
> `-- utfall och regelutgåva […]. Ingenting skickas härifrån.`
> — «**Nada se envía desde aquí.**»

El `rulebook` (`lib/ediel/rulebook/lastResort.ts`, 9.162 B) **sí calcula el deber de informar**:

```ts
// B.INM: preserve the notification and information duties even while
// investigating the message type.
inform: c.direction === 'injection' ? 'producer' : 'user', urgency: 'as_soon_as_possible',
```

📌 **`67-L4`: el aviso está DECIDIDO y no está ENVIADO, y la frontera está escrita por el
propio autor.** El sistema calcula **a quién** hay que informar (`'producer' | 'user'`), **con
qué urgencia**, con qué **borrador** (`draft`, hasta 4.000 caracteres) y para **qué día**
(`dueOn`/`dueAt`, con el fin de día de Estocolmo calculado en un solo sitio). **Lo único que no
hace es mandarlo.** 🥇 **Es el hueco de producto mejor delimitado de las 40 puertas: no hay que
descubrirlo ni diseñarlo, hay que escribir el último tramo de una tubería que ya existe.**
⚠️ **Y no se puede partir de él: sin fichero de licencia no hay concesión, y 0★ no es comunidad.**

### Los cimientos embarcables, y por qué estos

Verificados contra `search/repositories` y con la licencia **leída byte a byte**;
`NOASSERTION` resuelta en el fichero, adjudicando **AGPL antes que GPL** y excluyendo
`affero` del acierto de GPL (lección heredada de `automotive`).

| Repo | ★ | Licencia (fuente de la adjudicación) | Push | Papel en este plano |
|---|---|---|---|---|
| [apache/ofbiz-framework](https://github.com/apache/ofbiz-framework) | 1.190 | **Apache-2.0** (API) | 2026-12-24 | **El sustrato CRM/ERP**: cartera de clientes, contratos y el actor al que reasignar |
| [eclipse-volttron/volttron-core](https://github.com/eclipse-volttron/volttron-core) | 20 | **Apache-2.0** (API) | 2026-12-19 | Bus de agentes del DOE; **el carril sectorial** donde colgar el aviso |
| [powsybl/powsybl-core](https://github.com/powsybl/powsybl-core) | 199 | **MPL-2.0** (API) | 2026-12-23 | Framework de software de sistemas de potencia; copyleft **débil por fichero** |
| [OpenSTEF/openstef](https://github.com/OpenSTEF/openstef) | 192 | **MPL-2.0** (API) | 2026-12-22 | Previsión a corto plazo; la pieza que el sucesor necesita el día 1 |
| [e2nIEE/pandapower](https://github.com/e2nIEE/pandapower) | 1.355 | **BSD** (`LICENSE`, 1.702 B, `115ae3808a95`) — la API decía `NOASSERTION` | 2026-12-18 | Modelado y análisis de red |
| [singularity-energy/open-grid-emissions](https://github.com/singularity-energy/open-grid-emissions) | 96 | **MIT** (API) | 2026-12-23 | Datos horarios de generación y emisiones de las redes de EE. UU. |
| [ml-energy/zeus](https://github.com/ml-energy/zeus) | 394 | **Apache-2.0** (API) | 2026-11-17 | Medición del consumo de cargas de IA |

**7 filas reales, todas vivas por `ls-remote`.** Control negativo
(`gmilano/no-existe-este-repo-67`) → **rc=128, muerto como debe**.

### 🥇🥇 Dos defectos de método que esta puerta se cazó a sí misma (`67-P10`)

1. **El nombre del fichero de licencia no es el CASO: es la EXTENSIÓN.** `65-L3` prescribió
   variar mayúsculas y ortografía. **No basta.** `openremote/openremote` y
   `mandinger/fork-ha-octopus-spain` sólo entregan su licencia en **`LICENSE.txt`**; con la
   escalera de nombres del `pase 65` los dos habrían salido «sin licencia». **2 de 7 ficheros
   leídos este pase necesitaron la extensión.** 📌 **`67-L5`: la enumeración de rutas debe
   recorrer `{LICENSE, LICENSE.md, LICENSE.txt, COPYING, license}` o subestima la concesión.**
2. **`search/repositories` devuelve `422` para repos VIVOS.** `openremote/openremote` y
   `NREL/SAM` dan *«the resources do not exist or you do not have permission»* en las tres
   grafías probadas, y **`ls-remote` dice `rc=0` para los dos**. ✅ **Réplica del `§667` de
   `automotive` en una segunda industria: el `422` confunde ausencia con prohibición y NO es
   prueba de muerte.** La vida sigue siendo `git ls-remote`.

## Pase 66 (2026-12-23) — puerta nº 39: **la MÁQUINA DE ESTADOS del deber ya existe, madura y bajo Apache-2.0 — lo que no existe es su PROYECCIÓN PÚBLICA, y por eso el hueco no está donde la nominación lo puso**

**La base de este plano son dos piezas que no se tocan:** una **máquina de estados de
alta/baja** (que el sector tiene, probada y en producción) y una **superficie pública
consultable** (que no tiene nadie).

### 🥇🥇🥇 `66-L4` — el hueco no es el ESTADO, es la PROYECCIÓN del estado

Medido en `apache/fineract` (2.751 ★, 3.154 forks, Apache-2.0, push **2026-12-23**):

| Sonda (`search/code`) | Coincidencias |
|---|---|
| `staff` | **378** |
| `isActive` | **307** |
| `loanOfficer` | **115** |
| `suspend` | **23** |
| `m_staff` | **28** |
| `agent` | **21** ⚠️ y la cabeza es `AGENTS.md` + `.claude/skills/` |

🔑 **El primitivo de estado está completo: hay plantilla, hay bandera de actividad, hay
suspensión y hay oficial de campo.** Lo que no hay es un endpoint que PUBLIQUE esa plantilla
al cliente, ni un campo con **fecha** de inactivación. **El deber de este plano no pide una
máquina de estados nueva: pide exponer la que ya está escrita.**

🔴 **Y el sujeto está desplazado:** `fineract` modela **`staff`** (empleado de la institución),
no el **agente tercero regulado**. El token `agent` vale 21 y casi todo es tooling de IA.
**El estado correcto sobre el sujeto equivocado, sin superficie pública: tres piezas, y
sólo una está puesta.**

### 🔴 Y el mejor artefacto del sector energético NO modela la baja — medido, no supuesto

`EnAccess/micropowermanager` (32 ★, **MIT**, push 2026-12-23) es, desde el `pase 62`, la
plataforma que esta KB acredita como modelo del agente energético (`agent` = **353**,
`agent commission` = 99, `AgentBalance` = 47).

| Sonda | Coincidencias | Dónde vive de verdad |
|---|---|---|
| `agent` | **353** | el modelo del agente, real |
| `deactivat` | **10** | ⚠️ `Models/Message.php`, `docs/usage-guide/sms.md`, locales `en/fr/pt/ar/bu.json`, `MessageDeliveryStatusTest.php` |
| `is_active` | 14 | — |
| `suspend` | **0** | — |
| **`agent` + `deactivate` juntos** | **0** | **no coexisten en ningún fichero** |

📌 **`66-L5`: su `deactivat*` es de ENTREGA DE SMS y de registro de empresa, no de agentes.**
Los aciertos en los cinco ficheros de locales son dos palabras sueltas dentro de un JSON de
traducción — **el defecto exacto que `63` y `64` midieron (coincidencias ≠ ficheros, y un solo
fichero grande infla el recuento)**. La plataforma que mejor modela la CUENTA del agente **no
tiene primitivo de BAJA**.

### 🥇🥇 La inversión del pase: **la colisión contenía la pieza que el plano necesitaba**

`#427` (`revocation list`, 106) se clasificó como ruido: devuelve PKI, no agentes. **Pero el
sentido intruso es exactamente el primitivo que falta**, porque el instrumento de North
America es una **credencial física** y lo que una credencial necesita para poder darse de baja
es una **lista de revocación**.

📌 **`66-L6`: es la primera vez en 39 puertas que el sentido INTRUSO de una sonda aporta el
componente del plano en vez de estorbarlo.** La regla que sale: **antes de descartar una
colisión, preguntar si el dominio intruso resolvió el MISMO problema abstracto** — PKI lleva
treinta años revocando credenciales emitidas a terceros, que es, abstraído, este deber entero.

### Las once filas, con la licencia leída byte a byte

| Repo | ★ | Forks | Licencia (fichero, bytes, `sha256`) | Push | Para qué sirve en este plano |
|---|---|---|---|---|---|
| [apache/fineract](https://github.com/apache/fineract) | 2.751 | 3.154 | **Apache-2.0** — `APACHE_LICENSETEXT.md`, `master`, 749 B, `1420334db7dc` | 2026-12-23 | **El sustrato.** Máquina de estados de alta/baja/suspensión |
| [Mcp-Brasil/mcp-brasil](https://github.com/Mcp-Brasil/mcp-brasil) | 1.907 | 302 | **MIT** (API) | 2026-12-21 | 70 APIs públicas brasileñas como herramientas MCP — el carril del agente |
| [bjorn2404/jQuery-Store-Locator-Plugin](https://github.com/bjorn2404/jQuery-Store-Locator-Plugin) | 486 | 222 | **MIT** — `license.txt` **(minúsculas)**, 1.055 B, `f7ae36a05ed6` | 2024-12-22 | El localizador genérico; no sabe qué es un agente regulado |
| [openMF/web-app](https://github.com/openMF/web-app) | 411 | 1.113 | **MPL-2.0** — `LICENSE`, 16.725 B, `1f256ecad192` | 2026-12-23 | UI de Mifos X: pantallas de plantilla y oficinas |
| [openMF/mifos-mobile](https://github.com/openMF/mifos-mobile) | 368 | 879 | **MPL-2.0** (API) | 2026-12-23 | App de cliente — el lado que CONSULTARÍA el padrón |
| [openMF/mifos-x-field-officer-app](https://github.com/openMF/mifos-x-field-officer-app) | 248 | 715 | **MPL-2.0** — **`LICENCE`** ⚠️ *grafía británica*, 4.886 B, `b9aa300122f3` | 2026-12-23 | App del oficial de campo: el agente en el terreno |
| [diegonerii/Dados-Abertos-Setor-Eletrico-Brasileiro](https://github.com/diegonerii/Dados-Abertos-Setor-Eletrico-Brasileiro) | 86 | 5 | **MIT** (API) | 2026-12-22 | ANEEL/ONS/CCEE en Python — **el lector natural del padrón de REN 1174** |
| [crtsh/crl_monitor](https://github.com/crtsh/crl_monitor) | 58 | 9 | GPL-3.0 (API) | 2026-05-13 | Vigila listas de revocación — el patrón de «padrón que caduca» |
| [EnAccess/micropowermanager](https://github.com/EnAccess/micropowermanager) | 32 | 29 | **MIT** — `LICENSE`, 1.076 B, `220c78efbfee` | 2026-12-23 | Cuenta y comisión del agente energético — **sin baja** |
| [stripe/krl](https://github.com/stripe/krl) | 30 | 10 | **MIT** — `LICENSE`, 1.075 B, `392ea27ac3e9` | 2025-04-03 | Lista de revocación de claves OpenSSH en Go |
| [digitalbazaar/vc-revocation-list](https://github.com/digitalbazaar/vc-revocation-list) | 10 | 8 | **BSD-3-Clause** — `LICENSE`, 1.503 B, `667132317265` | 2024-08-03 | **Revocación de credenciales verificables: el primitivo que el plano pedía** |

⚠️ **`w3c-ccg/vc-status-rl-2020` (8 ★) se deja FUERA de la tabla**: `NOASSERTION` sin resolver
y último push **2021-04-20** (68 meses). Vive citado aquí y no adjudicado.

## Pase 65 (2026-12-23) — puerta nº 38: **la enumeración de rutas no agotó por nombre, agotó por MAYÚSCULAS — y el remedio que `64-L3` prescribe falla por la misma causa**

**La base de este plano son dos capas que no se conocen:** el **sustrato de datos** del
sector (que ya publica padrones) y el **localizador genérico** (que sabe dibujar puntos en
un mapa y no sabe qué es un agente regulado).

### 🥇🥇🥇 `65-L3` — antes de declarar agotada una enumeración de rutas, VARÍA EL CASO

Adjudicando `bjorn2404/jQuery-Store-Locator-Plugin` (**486 ★**), la API decía `MIT` y mi
enumeración de rutas —`LICENSE`, `LICENSE.md`, `LICENSE.txt`, `COPYING`— dio **404 en las
cuatro**. Veredicto provisional: *«sin fichero de licencia alcanzable»*, es decir una
discrepancia API↔fichero más.

🔑 **Era falso, y el defecto estaba en MI PUERTA: el fichero se llama `license.txt`, en
MINÚSCULAS.** `raw.githubusercontent.com` distingue mayúsculas de minúsculas, así que
`LICENSE.txt` y `license.txt` son rutas distintas y la mía no existía.

🥇 **Y lo que convierte esto en ley y no en anécdota: `64-L3` manda que, cuando el glob se
agote, se lea el README, «que NOMBRA la ruta». Aquí el README TAMBIÉN daba 404** — porque
también está en minúsculas (`readme.md`). **El remedio heredado habría fallado por
exactamente la misma causa que el defecto que venía a reparar.** Medido: `README.md` → 404,
`readme.md` → **200, 39.703 B**.

📌 **El orden correcto es: (1) variar el CASO, (2) sólo entonces el README, (3) sólo entonces
el manifiesto del paquete** (`package.json` lo declaraba también: `"license": "MIT"`, línea 27).

✅ **Control aplicado al otro candidato sin licencia:** `lucascastro1412/monitor-tarifas-aneel`
se re-sondeó con **las nueve variantes de caso**. Ninguna existe salvo `README.md`.
**Su «sin licencia» SÍ es un hecho medido, no un artefacto de mi enumeración** — y se puede
afirmar precisamente porque la sonda se arregló antes de usarla.

### Fundacionales de este plano

| Repo | Licencia (por frase de concesión) | ★ | Push | Capa | Por qué es base |
|---|---|---|---|---|---|
| [Mcp-Brasil/mcp-brasil](https://github.com/Mcp-Brasil/mcp-brasil) | **MIT** (concesión `1`) | 1.906 | 2026-12-21 | sustrato de acceso | 70 APIs públicas brasileñas tras un servidor MCP. El carril de lectura del padrón de ANEEL. |
| [diegonerii/Dados-Abertos-Setor-Eletrico-Brasileiro](https://github.com/diegonerii/Dados-Abertos-Setor-Eletrico-Brasileiro) | **MIT** (concesión `1`) | 67 | 2026-12-22 | sustrato sectorial | ANEEL + ONS + CCEE en una librería Python. **La base del deber de LATAM.** |
| [ons-ccee-epe/novomodelo](https://github.com/ons-ccee-epe/novomodelo) | **Apache-2.0** (concesión `4`) | 48 | 2026-12-22 | modelo oficial | Repo conjunto de **ONS, CCEE y EPE** — los tres organismos del sector, publicando en abierto. |
| [open-energy-transition/Awesome-Electrical-Grid-Mapping](https://github.com/open-energy-transition/Awesome-Electrical-Grid-Mapping) | **CC0-1.0** (**RENUNCIA**, `8`; concesión `0`) | 174 | 2026-12-21 | corpus de datos | Mapas y datasets de red eléctrica mundial. Ver la nota de licencia abajo. |
| [bjorn2404/jQuery-Store-Locator-Plugin](https://github.com/bjorn2404/jQuery-Store-Locator-Plugin) | **MIT** (concesión `1`, en `license.txt` minúsculo) | 486 | 2024-12-22 | localizador genérico | El localizador permisivo más estrellado y vivo. **No sabe qué es un agente regulado.** |
| [googlearchive/js-store-locator](https://github.com/googlearchive/js-store-locator) | **Apache-2.0** (concesión `4`) | 373 | 2016-09-07 | localizador genérico | ⚠️ **ARCHIVADO** (`archived: true`). Se incluye como antecedente, no como base viva. |

**Seis filas, las seis verificadas por doble canal.** `lucascastro1412/monitor-tarifas-aneel`
se deja FUERA de la tabla pese a estar vivo y ser del plano: `0 ★`, sin licencia confirmada
por las nueve variantes de caso. **Sin concesión no es base de nada.**

### 🔴 Octavo estado de licencia de la flota: un instrumento VÁLIDO y COMPLETO que no contiene concesión alguna porque RENUNCIA

`open-energy-transition/Awesome-Electrical-Grid-Mapping` (7.048 B, `sha256 a2010f343487`)
da **`0` en `Permission is hereby granted`, `0` en `Apache License`, `0` en MIT con
frontera** — y mi escalera lo declaró **SIN CONCESIÓN**, que es un veredicto equivocado.
Es el **CC0 1.0 Universal** íntegro: `8` aciertos en `waive|public domain`.
📌 **CC0 no concede: RENUNCIA. Una escalera de adjudicación sin peldaño de RENUNCIA
mis-declara todo dominio público**, y la mía no lo tenía al abrir el pase. Se añadió y se
re-corrió con control positivo y negativo plantados. **Distinto del séptimo estado de
`education` (un `LICENSE` completo que es un VERSO y no concede nada): aquí el fichero
concede nada porque YA HA RENUNCIADO, y eso es permisivo, no restrictivo.**

## Pase 64 (2026-12-22) — puerta nº 37: **una enumeración de 45 rutas declaró SIN LICENCIA a un proyecto de la Apache Software Foundation, y lo resolvió el README**

**Toda fila:** liveness(repo) por `git ls-remote`, discriminador **`refs ≥ 1`**; licencia
por **lectura en BYTES** con enumeración de **15 rutas × 3 ramas**, publicando tamaño y
`sha256_12`.

### Los 13 cimientos del plano: el sustrato de la credencial verificable

| Repo | Licencia (bytes) | ★ | Para qué sirve en la puerta nº 37 |
|---|---|---|---|
| [apache/fineract](https://github.com/apache/fineract) | **Apache-2.0** ⚠️ en **`APACHE_LICENSETEXT.md`** (749 B · `1420334db7dc`) | **2.748** | 🥇 El núcleo bancario del agente: cliente, cuenta, *teller*, jerarquía de oficinas. **La base de todo el plano** |
| [digital-credential-frameworks/credo-ts](https://github.com/digital-credential-frameworks/credo-ts) | **Apache-2.0** (11.605 B · `7923f373da6f`) | 364 | Agente de credencial verificable en TypeScript: emitir, portar y **presentar** la prueba del sub-agente |
| [openMF/mifos-x-field-officer-app](https://github.com/openMF/mifos-x-field-officer-app) | **MPL-2.0** ⚠️ en **`LICENCE`** (grafía británica, 4.886 B · `b9aa300122f3`) | 248 | 🥇 La app del **oficial de campo**: el sub-agente de la India y de Nigeria, ya modelado |
| [hyperledger-aries/aries-framework-go](https://github.com/hyperledger-aries/aries-framework-go) | **Apache-2.0** (11.356 B · `c5accbbd8546`) | 237 | Agente Aries en Go: DIDComm, emisión y verificación |
| [opencrvs/opencrvs-core](https://github.com/opencrvs/opencrvs-core) | ⚠️ **MPL-2.0 POR FICHERO** (18.493 B · `3a95b3dd8960`) — **la API dice `NOASSERTION`** | 125 | Registro civil: la fuente de verdad del nombre que el sub-agente dice tener |
| [mosip/mosip](https://github.com/mosip/mosip) | **MPL-2.0** (16.724 B · `4b89d4518bd1`) | 90 | Plataforma de identidad nacional. **El BVN/NIN nigeriano y el Aadhaar indio son esta forma** |
| [anoncreds/anoncreds-rs](https://github.com/anoncreds/anoncreds-rs) | **Apache-2.0** (10.809 B · `a19351e698f4`) | 90 | Credencial con **divulgación selectiva**: probar «soy sub-agente autorizado» sin revelar el expediente |
| [digital-credential-frameworks/askar](https://github.com/digital-credential-frameworks/askar) | **Apache-2.0** (10.775 B · `613e52929489`) | 89 | Almacén de secretos y claves del agente |
| [bcgov/issuer-kit](https://github.com/bcgov/issuer-kit) | **Apache-2.0** (11.357 B · `aff1d3b1740b`) | 49 | 🥇 Kit de **emisor** de un gobierno real (Columbia Británica): el principal que acredita al agente |
| [trustbloc/vcs](https://github.com/trustbloc/vcs) | **Apache-2.0** (11.356 B · `c5accbbd8546`) | 49 | Servicio de credencial verificable: emisor + verificador como servicio |
| [mosip/esignet](https://github.com/mosip/esignet) | **MPL-2.0** (16.724 B · `4b89d4518bd1`) | 44 | OIDC sobre identidad nacional: el **login** del sub-agente contra el registro del Estado |
| [fsi-sandbox/bvn-verifier-client-app-js](https://github.com/fsi-sandbox/bvn-verifier-client-app-js) | **MIT** (1.085 B · `578eeb969030`) | 1 | 🥇🥇 **El único artefacto del corpus que toca el BVN**, el identificador exacto que exige el instrumento de EMEA |
| [openMF/mifosX-PGS_v2](https://github.com/openMF/mifosX-PGS_v2) | **MPL-2.0** ⚠️ **talón de 192 B** en `LICENSE.md` (`d186aa11e4c5`) | 1 | 🥇🥇 **PAYGo Solar sobre Mifos: la junta exacta entre el sector ENERGÉTICO y la banca de agentes** |

**13 de 13 vivos.**

### 🥇🥇🥇 Titular: `apache/fineract`, 2.748★, declarado SIN LICENCIA por 45 sondas de ruta

La enumeración de **15 rutas × 3 ramas** (`LICENSE`, `LICENSE.txt`, `LICENSE.md`,
`LICENCE`, `license`, `COPYING`, `NOTICE`, `legal/LICENSE`, `licenses/LICENSE`…) devolvió
**404 en las 45**. Una ampliación a 12 nombres más, sobre la rama por defecto real
(`develop`, leída con `git ls-remote --symref`), devolvió **404 en las 12**.

**Lo resolvió el README**, cuya sección `LICENSE` dice literalmente:
*«This project is licensed under Apache License Version 2.0»* y **enlaza la ruta**:
**`APACHE_LICENSETEXT.md`** — 749 B, `sha256_12 1420334db7dc`, texto
*«…to you under the Apache License, Version 2.0…»*.

📌 **`64-L3`, y es una REGLA DE PROCEDIMIENTO, no una anécdota: cuando la enumeración de
rutas agota sin acierto, LA SIGUIENTE SONDA NO ES OTRA RUTA — ES EL README, que NOMBRA la
ruta.** Esto cierra por el otro extremo la lección `51-L5` de `automotive` («la
enumeración de rutas sub-reporta, siempre en la dirección de descartar un activo
usable»): `automotive` amplió el glob a 18 rutas y encontró una; aquí **ninguna ampliación
del glob habría encontrado `APACHE_LICENSETEXT.md`**, porque el nombre no pertenece a la
familia. 🔴 **Un glob tiene techo; el README tiene la respuesta.**

⚠️ **Y ni siquiera esa ruta trae el texto canónico:** 749 B frente a los 11.356–11.357 B
de un Apache-2.0 completo. **Es una cabecera de concesión de la ASF, no la licencia.**
La concesión es real y el texto no está: **dos hechos distintos, publicados por separado.**

### 🔴 Segunda discrepancia API↔fichero, en la misma dirección que TODAS las anteriores

`opencrvs/opencrvs-core`: **la API dice `NOASSERTION`; el fichero dice Mozilla Public
License 2.0**, 18.493 B. El canónico de MPL-2.0 mide **16.724 B** (medido tres veces en
este mismo pase: `mosip/mosip`, `mosip/esignet`, `Grid2op/grid2op`). Sobran **1.769 B**.

🥇 **Esto REPRODUCE sobre un instrumento NUEVO la causa que el `pase 61` aisló para el
`NOASSERTION`: no es la grafía del fichero ni la retención de derechos, sino la MERA
PRESENCIA de cualquier cosa alrededor del texto canónico.** El `pase 61` lo probó sobre
MIT y GPL-3.0; aquí se cumple sobre **MPL-2.0**. `openMF/mifosX-PGS_v2` da el caso
simétrico: **192 B**, es decir el texto canónico AUSENTE y sólo el encabezado — y la API
también lo deja en `NOASSERTION`. **Sobrar y faltar producen el mismo veredicto de API.**

**Tasa de discrepancia de este pase: 2 de 29 artefactos leídos en bytes = 6,9 %.**
📌 Es el **SEGUNDO dato de la flota** para la nominación nº 3 de `automotive` («adoptar la
puerta 8 de `P666` en otra industria y publicar la tasa»): `automotive` midió **21,4 %**
sobre 14 repos, `energy` mide **6,9 %** sobre 29. **Con n=2 la tasa no es una tasa, pero
la DIRECCIÓN es 5 de 5: el error siempre sub-reporta.**

### 🥇 Un digest identifica organización sólo si es raro — y UN BYTE lo rompe

Nominación nº 7 del `pase 63`, pagada con dos medidas nuevas y opuestas:

- **`c5accbbd8546` (11.356 B)** aparece en `aries-framework-go` **y** `trustbloc/vcs`:
  **misma estirpe** (TrustBloc/SecureKey). ✅ El digest SÍ predice organización.
- 🔴 **Pero `assetlife-project/assetlife` mide TAMBIÉN 11.356 B con digest
  `43070e2d4e53`** — y `ecmwf/*`, ya en este corpus, también. **El TAMAÑO no identifica.**
- 🔴 **Y `energnn/energnn` mide 16.725 B — UN BYTE más que el MPL canónico de 16.724 B —
  con un digest COMPLETAMENTE distinto (`86cf9656479f` vs `4b89d4518bd1`).**

📌 **`64-L4`: un salto de línea final convierte una licencia idéntica en dos digests
distintos, y un tamaño compartido cubre al menos dos textos distintos. El digest
SOBRE-discrimina y el tamaño INFRA-discrimina: hacen falta los dos, y aun así sólo
concluyen cuando el digest es RARO.** `4b89d4518bd1`, con tres organizaciones sin relación
en este solo pase (MOSIP, Grid2op), es la plantilla de MPL-2.0 y **no predice nada**.


## Pase 63 (2026-12-18) — puerta nº 36: **los cimientos de la cascada existen y están partidos en dos: la FORMA tiene licencia una sola vez, el PLAN ninguna**

**Criterio de esta sección:** un cimiento es lo que se adopta sin reescribir. Para la
puerta nº 36 eso significa **una estructura de árbol cuyas dimensiones sean parámetros**,
porque las cuatro regiones mueven un número y no un significado (`T435`).

**Liveness por `git ls-remote` según código de salida** (deuda 7): **19 de 19 rc=0**, con
**2 controles negativos rc=128**. `default_branch` por `--symref` **antes del primer
byte** (deuda 8). Licencia con la **sonda de siete grafías**, publicando bytes, digest y
alcance por separado (deuda 4).

### Los cimientos EMBARCABLES

| Repositorio | `code_licence` (bytes, `sha256₁₂`) | `scope_claim` | Runtime declarado | Profundidad del árbol | Rama · refs | Para qué sirve en la puerta nº 36 |
|---|---|---|---|---|---|---|
| [`nepster-web/php-mlm-matrix`](https://github.com/nepster-web/php-mlm-matrix) · 60★ | **MIT**, `LICENSE.md`, 1.098 B, `68c5bf1ff7aa` | **sin reserva leída** | `php >=7.2`, **sin framework** | 🥇 **PARAMETRIZADA** (`getDepth()`, `getPow()`) | `master` · rc=0 · refs=7 | 🥇🥇🥇 **El cimiento del pase**: el plan matricial como librería, con anchura y profundidad en el constructor |
| [`EnAccess/micropowermanager`](https://github.com/EnAccess/micropowermanager) | **MIT**, `LICENSE`, 1.076 B, `220c78efbfee` | **sin reserva leída**; `data_terms` n/a | `php ^8.5`, `laravel/framework ^12.0` (en `src/backend/`) | 🔴 **profundidad 1**, medida: `sub-agent` = 1 | `main` · rc=0 · refs=1.061 | La cuenta de cada nodo, ya en producción en el sector |
| [`jobmetric/laravel-affiliate`](https://github.com/jobmetric/laravel-affiliate) · 5★ | **MIT**, `LICENCE.md`, 1.098 B, `a51405f870c5` | **sin reserva leída** | `php >=8.0.1`, `laravel/framework >=9.19` | ⚠️ **no declara profundidad** | `master` · rc=0 · refs=3 | El único paquete Laravel de comisión compatible con la plataforma del sector |
| [`keithbrink/affiliates-spark`](https://github.com/keithbrink/affiliates-spark) · 25★ | **MIT**, `LICENSE`, 1.077 B, `78495cb11bd7` | **sin reserva leída** | `illuminate/database >=5` | ⚠️ **no declara profundidad** | `master` · rc=0 · refs=59 | Pago de comisiones a referidores sobre Laravel Spark |
| [`codesphere-u/agentfloat-opt`](https://github.com/codesphere-u/agentfloat-opt) · 0★ | **MIT**, `LICENSE`, 1.116 B, `787081917c24` | **sin reserva leída** | `pyproject.toml` **200** | ⚠️ **no aplica, no es un árbol** | `main` · rc=0 · refs=3 | Rebalanceo caja↔e-float **por nodo**: el *newsvendor* no se agrega hacia arriba |
| [`mimeticinc/x402-referral`](https://github.com/mimeticinc/x402-referral) · 1★ | **Apache-2.0**, `LICENSE`, 11.324 B, `50e6751797c5` | **sin reserva leída** | `package.json` **200** | ⚠️ **no declara profundidad** | 🥇 **`upstream-base`** · rc=0 · refs=6 | Reparto de referidos demostrable en cadena, sobre `coinbase/x402` |
| [`hyz-is/arandu-affiliate`](https://github.com/hyz-is/arandu-affiliate) · 0★ | **MIT**, `LICENSE.md`, 1.082 B, `3d72531b7eb3` | **sin reserva leída** | `go.mod` **200** | ⚠️ **no declara profundidad** | `develop` · rc=0 · refs=28 | Árbol de referidos vitalicio en Go, si el stack no es PHP |

### 🥇 La banda de bytes de la MIT, corregida por SEGUNDA industria

Rango MIT medido aquí: **1.068 – 1.116 B** sobre **11 ficheros**. La banda que
`automotive` publica es **1.024 – 1.086 B**: **4 de estos 11 la superan por arriba y los
cuatro son MIT canónica**, porque la línea de copyright es de longitud variable.
📌 **La corrección que `automotive` pagó en su `pase 48` queda REPRODUCIDA en `energy`:
la banda detecta un puntero de menos de 1 kB y NUNCA debe rechazar un fichero por largo.**

### 🔧 Y una corrección a la nominación nº 6 del `pase 62`: el digest predice ORGANIZACIÓN sólo si es RARO

| Digest | Apariciones previas en este corpus | Qué predice |
|---|---|---|
| `c71d239df917` (Apache, 11.357 B) | **68** | 🔴 **NADA. Es la plantilla Apache que GitHub emite.** Aquí la trae `isaac-easie/boda-boda-fare-splitter`, sin relación alguna con `CharlesMfouapon/agentic-liquidity-router`, que la traía en el `pase 62` |
| `77fc20e17ee8` (MIT, 1.078 B) | **18** | 🟢 **El molde `iwtglobal`**: MIT canónica, contenido en PROSA, reserva *«Educational material only»* en el README |

🥇 **El discriminador no es que el digest se repita, sino que sea RARO.** Y la familia
Apache tiene **al menos dos longitudes en circulación** — 11.324 B y 11.357 B —, de modo
que **una banda de bytes para Apache sería tan falsa como lo era la de MIT**.

### 🔴 Un defecto del propio instrumento, corregido antes de publicar

`jobmetric/laravel-affiliate` tiene el fichero en `LICENCE.md` **y el texto dice
*«The MIT Licence (MIT)»***. La sonda de siete grafías acertó el NOMBRE DEL FICHERO y
falló el TEXTO, porque su expresión regular sólo contemplaba `MIT License`.
📌 **Catorcavo modo de fallo del canal: una sonda anglocéntrica en el CUERPO después de
haber sido políglota en el NOMBRE. Se corrigió antes de publicar la fila; si no, esta KB
habría registrado «licencia desconocida» sobre una MIT canónica.**

## Pase 62 (2026-12-18) — puerta nº 35: **los cimientos del comercio-como-contraparte ya estaban puestos, y los puso la plataforma del propio sector**

**La medida que da la vuelta al plano.** La nominación que definió esta puerta afirmaba
que *«de 13 artefactos, sólo `hotspot-ledger` modela la cuenta del comercio y no tiene
licencia»*. **Medido contra `EnAccess/micropowermanager` — MIT, 1.076 B `220c78efbfee`,
sin reserva leída, ya catalogado por esta casa — la afirmación es FALSA:**

| Token en `search/code` | Apariciones | Dónde vive |
|---|---|---|
| `agent` | **353** | `src/backend/app/Models/Agent.php` |
| `agent commission` | **99** | `src/frontend/src/modules/Agent/Commission/AgentCommissionList.vue` |
| `AgentBalance` | **47** | migraciones de inquilino |
| `commission` | **103** | `docs/usage-guide/agents/commission-and-balance.md` |
| `agent_balance` | **6** | `2020_07_13_132006_create_agent_balance_histories_table.php` |
| `payout` | **28** | `docs/usage-guide/agents/overview.md` |
| `sub-agent` | 🔴 **1** | — **AQUÍ SÍ está el hueco real** |

🥇🥇🥇 **El hueco que la nominación buscaba existe, pero no es el que nombró.** La cuenta
del comercio está construida, probada y en producción. **Lo que NO está es la JERARQUÍA:
`sub-agent` = 1.** 📌 **Una nominación puede acertar en que hay un hueco y equivocarse
en cuál; por eso la nominación se MIDE antes de usarse y no se hereda como hecho.**

### 🥇 El rastro de migraciones es el hallazgo, no la tabla

| Migración | Fecha | Qué dice |
|---|---|---|
| `create_agent_balance_histories_table` | **2020-07-13** | nace el histórico de saldo del agente |
| `add_commission_credited_to_agent_receipt_details_table` | **2026-07-17** | la comisión acreditada pasa a ser un campo del RECIBO |
| `simplify_agent_balance_field` | **2026-07-21** | se SIMPLIFICA el campo de saldo |
| `drop_redundant_agent_due_columns` | **2026-07-21** | se ELIMINAN las columnas «due» redundantes |
| `remove_duplicate_agent_balance_histories` | **2026-07-30** | se eliminan históricos DUPLICADOS |

🥇🥇 **Seis años de convergencia hacia UNA representación del saldo del agente, y en
julio de 2026 tres migraciones en catorce días para quitar duplicados y columnas
redundantes.** 📌 **Esto es evidencia empírica de cuál es el modelo de datos correcto,
publicada como migraciones: no hay que inventar la cuenta del comercio, hay que LEER
SEIS AÑOS DE CORRECCIONES de la única que existe. Es el cimiento más barato de este
plano y estaba dentro de casa.**

### Los cimientos de fuera del sector, verificados en bytes

| Repo | Papel de cimiento | `code_licence` (bytes, `sha256₁₂`) | `scope_claim` | Rama · refs | Región |
|---|---|---|---|---|---|
| [`Eomaxl/Double-Entry-Ledger-Engine`](https://github.com/Eomaxl/Double-Entry-Ledger-Engine) | Partida doble estricta, inmutable, multidivisa, en Go — el primitivo del saldo | **Apache-2.0**, 11.357 B, `d5367c8d6ce2` | **sin reserva leída** | `main` · rc=0 · refs=2 | ⚠️ **ATRIBUCIÓN REHUSADA** |
| [`zanehu-ai/pg-ai-payment-guardrails`](https://github.com/zanehu-ai/pg-ai-payment-guardrails) | Bloqueo de fila y FIFO estricto en PostgreSQL — el candado del saldo | **MIT**, 1.064 B, `a78d4e95a645` | **sin reserva leída** | `main` · rc=0 · refs=2 | ⚠️ **ATRIBUCIÓN REHUSADA** |
| [`neverundo/aact`](https://github.com/neverundo/aact) | Atribución y liquidación de comisiones, autoalojado | **MIT**, 1.063 B, `99c06d115519` | **sin reserva leída** | `master` · rc=0 · refs=2 | ⚠️ **ATRIBUCIÓN REHUSADA** |
| [`bamideleadedeji/pos-terminal-reconciliation`](https://github.com/bamideleadedeji/pos-terminal-reconciliation) | Conciliación diaria de caja y float de agente | **MIT**, 1.073 B, `6119ffa3e4f4` | **sin reserva leída** | `master` · rc=0 · refs=2 | ⚠️ **ATRIBUCIÓN REHUSADA** |
| [`CharlesMfouapon/agentic-liquidity-router`](https://github.com/CharlesMfouapon/agentic-liquidity-router) | Enrutado de liquidez entre raíles de *mobile money* | **Apache-2.0**, 11.357 B, `c71d239df917` | **sin reserva leída** | `main` · rc=0 · refs=2 | **EMEA** — NGN, XOF, MTN, Orange Money en el README |

🔴 **No embarcables, y por qué:** [`openfiliate/openfiliate`](https://github.com/openfiliate/openfiliate)
es **Elastic 2.0 salvo `sdks/` y `cli/openfiliate/`, que son MIT** — fuente-disponible en
el núcleo; [`flexprice/flexprice`](https://github.com/flexprice/flexprice) es **AGPL-3.0**,
copyleft de red. **Ambas quedan fuera de la política MIT/Apache/BSD de esta casa, y se
publican precisamente para que nadie las descubra tarde.**

## Pase 61 (2026-12-18) — puerta nº 34: **`P6` se parte por la población POR SEGUNDA VEZ CONSECUTIVA, y el `G60-8` se cierra tras un falso cierre propio que vale más que el barrido**

**Las tres columnas obligatorias** (`code_licence` leída en bytes · `data_terms` ·
**¿código ejecutable?**) se mantienen.

### La regla de recuento, escrita antes de contar (deuda 10, nominación nº 6 del `pase 60`)

```sh
# Sonda de licencia de SIETE grafías, por fila, sobre la rama MEDIDA con --symref:
for n in LICENSE LICENSE.md LICENCE LICENCE.md license license.md COPYING; do
  curl -s -o f -w '%{http_code}' "https://raw.githubusercontent.com/$REPO/$BRANCH/$n"
done   # primer 200 gana; se publican bytes y sha256_12 de ESE fichero
# Liveness y rama, SIEMPRE antes del primer byte:
git ls-remote --symref "https://github.com/$REPO" HEAD   # veredicto por CODIGO DE SALIDA
```

**Ficheros `.md` barridos en el censo de control: 46 en `HEAD` (`9bbf2f9`) / 44 en
`9df7636`** (árbol anterior a la nominación). **Direcciones sondeadas: 13**, más **1
plataforma del `G60-8`** y **2 plataformas re-medidas**. Liveness **13 de 13 (rc=0)**,
**2 controles negativos rc=128** en el mismo barrido.

### Las 13 filas del plano, con los TRES veredictos y la evidencia por fila

| Repo | `code_licence` (bytes, `sha256₁₂`) | `data_terms` | ¿Código ejecutable? | Rama · refs | En función (§2 del sobre) |
|---|---|---|---|---|---|
| [`moonetix/referral-engine`](https://github.com/moonetix/referral-engine) | **MIT**, 1.065 B, `3573d02710c5` | n/a | 🟢 **sí**: ESM sin dependencias + PHP 8.1, npm y Packagist, CI | `main` · rc=0 · refs=6 | 🟢 **SÍ** — *clawback* con campo `uncollected` y saldo `{pending, available}` |
| [`tt8r8z2vfd-glitch/payment-reconciliation-engine`](https://github.com/tt8r8z2vfd-glitch/payment-reconciliation-engine) | **MIT**, 1.074 B, `324fa2a7acef` | n/a | 🟢 **sí**: `requirements.txt` 200 (pandas), `docs/METHODOLOGY.md` 200 | `main` · rc=0 · refs=2 | 🟢 **SÍ** — enlace reversión↔abono, lote contra filas, desplazamiento de día de liquidación |
| [`iwtglobal/voucher-channel-inventory-allocation`](https://github.com/iwtglobal/voucher-channel-inventory-allocation) | **MIT**, 1.078 B, `77fc20e17ee8` | n/a | 🔴 **no** (6 sondas → 404) | `main` · rc=0 · refs=2 | 🟢 **SÍ, y es la descripción más exacta del plano** — un serial no se vende dos veces entre canales |
| [`iwtglobal/reseller-commission-settlement`](https://github.com/iwtglobal/reseller-commission-settlement) | **MIT**, 1.078 B, `77fc20e17ee8` — **mismo fichero por digest** | n/a | 🔴 **no** (6 sondas → 404) | `main` · rc=0 · refs=2 | 🟢 **SÍ** — devengo y **neteo** en jerarquía multinivel |
| [`iwtglobal/gift-card-reseller-stock-returns`](https://github.com/iwtglobal/gift-card-reseller-stock-returns) | **MIT**, 1.078 B, `77fc20e17ee8` — **mismo fichero por digest** | ⚠️ **el README reserva alcance: *«Educational material only»*, y el `LICENSE` no lo dice** | 🔴 **no** (10 sondas → 404) | `main` · rc=0 · refs=2 | 🟢 **SÍ** — crédito aguas arriba con comisión ya pagada |
| [`degee147/hotspot-ledger`](https://github.com/degee147/hotspot-ledger) | 🔴 **sin fichero** (7 grafías + `LICENSE.txt` + `license.txt`; `backend/package.json` 200 **sin campo `license`**) | n/a | 🟢 sí (Express/Mongo/React, `docker-compose.yml`) | `main` · rc=0 · refs=2 | 🟢 **SÍ — y es la pérdida del pase**: ventana de maduración de **72 h** sobre la parte del comercio |
| [`marbul33/commission-clawback-churn`](https://github.com/marbul33/commission-clawback-churn) | 🔴 **sin fichero** (7 sondas) | n/a | 🔴 **contenido NO establecido**: `README.md` sirve **200 con 0 bytes** | `main` · rc=0 · refs=2 | ⚠️ adyacente declarado: el nombre promete *negative carry-forward*, el repositorio no prueba nada |
| [`T-mayne/RailIQ`](https://github.com/T-mayne/RailIQ) | **MIT**, 1.069 B, `4ea9737103ac` | n/a | ⚠️ no establecido | `main` · rc=0 · refs=4 | ⚠️ adyacente: orquestación de pagos por tarjeta, no hay comercio redentor |
| [`Liyuk/incentive-ledger`](https://github.com/Liyuk/incentive-ledger) | **MIT**, 1.062 B, `c5291a19c13a` | n/a | ⚠️ no establecido | `main` · rc=0 · refs=6 | ⚠️ adyacente: libro de incentivos (efectivo/puntos/derechos) |
| [`3956ray/MealForward`](https://github.com/3956ray/MealForward) | **MIT**, 1.064 B, `fbb0e194da65` | n/a | ⚠️ no establecido | `main` · rc=0 · **refs=157** | ⚠️ adyacente: vale de comida prepago sobre Monad |
| [`Beanstown/ClaimFlow`](https://github.com/Beanstown/ClaimFlow) | **MIT**, 1.069 B, `f80ca664a387` | n/a | ⚠️ no establecido | `main` · rc=0 · refs=2 | 🔴 **NO** — siniestros de hipoteca; `claim` es el de un seguro |
| [`zolanikgosi/Settlement-Reconciliation-System`](https://github.com/zolanikgosi/Settlement-Reconciliation-System) | 🔴 **sin fichero** (7 sondas) | n/a | ⚠️ no establecido | `main` · rc=0 · refs=2 | ⚠️ adyacente: cotejo esperado/real de liquidaciones |
| [`AshokRana25/healthcare-claims-integration`](https://github.com/AshokRana25/healthcare-claims-integration) | 🔴 **sin fichero** (7 sondas) | n/a | ⚠️ no establecido | `main` · rc=0 · refs=2 | 🔴 **NO** — sanidad; el `claim` del `#400` |

**`P5` ACCURATE con su `n` al lado:** de los ficheros legibles, **7 de 7 son MIT = 100 %**
— ⚠️ **`n = 7 ≤ 10`, luego NO es una tasa** (deuda 11) y se dice en la misma línea. Los
7 son canónicos: **21 líneas, 0 filetes horizontales, 0 líneas tras `SOFTWARE.`**
**6 de 13 filas no tienen fichero de licencia.**

### 🔴 `P6` REFUTADA bajo la población del plano y ACCURATE bajo la población barrida — y es la SEGUNDA vez consecutiva

Se publican **las dos lecturas** y no se elige (nominación nº 8 del `pase 60`):

| Población | `default_branch` distintos | Filas fuera de `main` | Veredicto de `P6` |
|---|---|---|---|
| Las **13 filas del plano** | **1** (`main`) | **0** | 🔴 **REFUTADA en sus dos mitades** |
| Las **16 direcciones barridas** (+ `odoo/odoo` `20.0`, `gridsingularity/gsy-e` `master`, `EnAccess/micropowermanager` `main`) | **3** (`main`, `20.0`, `master`) | **2** | 🟢 **ACCURATE** |

📌 **`P6` se partió por la población en el `pase 60` y se ha vuelto a partir hoy: n=2.
La causa no es la medida, es la REDACCIÓN — la predicción fija el umbral y no fija el
censo. Corrección para el `pase 62`: toda predicción numérica debe nombrar su POBLACIÓN
en el propio sobre, o no es puntuable.**

### 🥇🥇🥇 `G60-8` cerrado — y el falso cierre que precedió al cierre vale más que el barrido

El `G60-8` decía que `gridsingularity/gsy-e` estaba *«ausente de esta KB en 60 pases»*.
Mi primera medición sobre `HEAD` devolvió **`gsy-e` 7** y **`gridsingularity` 7**, y
estuve a punto de declarar el gap refutado. Medido contra el árbol **anterior a la
nominación** (`9df7636`): **`gsy-e` 0, `gridsingularity` 0**. **Las 7 apariciones son la
nota de gap del propio `pase 60`.**

📌 **Regla nueva: una nota de gap FABRICA sus propias apariciones en el corpus. Preguntar
«¿sigue ausente X?» contra `HEAD` después de haber anotado el gap devuelve siempre
«presente». El CIERRE de un gap se mide contra el árbol que precede a la nota — que es
exactamente la regla que la nominación nº 7 del `pase 59` dio para los CENSOS, y que hoy
se demuestra aplicable también a los CIERRES.**

**Barrido, ya que estaba nominado:**

| Plataforma | Licencia leída por bytes | Rama · refs | `chargeback` | `clawback` | `settlement` | `voucher` | Veredicto |
|---|---|---|---|---|---|---|---|
| [`gridsingularity/gsy-e`](https://github.com/gridsingularity/gsy-e) | **AGPL-3.0**, `LICENSE`, 34.523 B, `0d96a4ff68ad` | 🔴 **`master`** · rc=0 · **refs=2.030** | **0** | **0** | 72 | **0** | 🔴 **Fuera del foco MIT/Apache/BSD, y fuera del plano**: sus 72 `settlement` son la **liquidación del DESVÍO**, la colisión del §1 reproducida en un tercer artefacto |

**`G60-8` CLOSED:** presente, viva, AGPL-3.0, **cero vocabulario de la puerta**.

## Pase 60 (2026-12-18) — puerta nº 33: **la nominación nº 4 del `pase 59` queda REFUTADA por medición, y la causa del `NOASSERTION` queda AISLADA: no es la grafía del fichero ni la ausencia de concesión, es la PRESENCIA DE CUALQUIER COSA detrás del texto canónico**

**Las tres columnas obligatorias de las nominaciones 5 y 6 se estrenan aquí**:
`code_licence` (leída en bytes), `data_terms`, y **¿código ejecutable?**.

### La regla de recuento, escrita antes de contar (deuda 10)

```sh
# Sonda de licencia de SIETE nombres, por fila, sobre la rama MEDIDA con --symref:
for n in LICENSE LICENSE.md LICENCE LICENCE.md license license.md COPYING; do
  curl -s -o f -w '%{http_code}' "https://raw.githubusercontent.com/$REPO/$BRANCH/$n"
done   # primer 200 gana; se publican bytes y sha256_12 de ese fichero
```

**Ficheros `.md` barridos en el censo de control: 44 en `HEAD` / 42 en `67fe331`.**
**Direcciones sondeadas: 12.** Liveness **12 de 12 (rc=0)**, **2 controles negativos
rc=128** en el mismo barrido.

### Las 12 filas, con los TRES veredictos y la evidencia por fila

| Repo | `code_licence` (bytes, `sha256₁₂`) | `data_terms` | ¿Código ejecutable? | Rama · refs | En función (§2 del sobre) |
|---|---|---|---|---|---|
| [`boundlessend/promos_api`](https://github.com/boundlessend/promos_api) | **Apache-2.0**, 11.357 B, `c71d239df917` | n/a — no publica datos | 🟢 **sí**: `app/ alembic/ tests/`, pytest, Dockerfile | `main` · rc=0 · refs=2 | 🟢 **SÍ** — límites de activación, ventanas de validez, **snapshot del código en la activación** |
| [`jaykrishna316/PAAP`](https://github.com/jaykrishna316/PAAP) | **MIT**, 1.057 B, `75054b6a08e1` | n/a — no publica datos | 🟢 **sí**: `examples/paapv2-separated-demo/run.js` | `main` · rc=0 · refs=2 | 🟢 **SÍ** — *nullifiers* con ámbito = **anulación sin titular** |
| [`Sammy949/reliefvault`](https://github.com/Sammy949/reliefvault) | **MIT**, 1.427 B, `790bb5ebb399` — 🔴 la API dice `NOASSERTION` | n/a | 🟢 sí (fila del `pase 59`) | `main` · rc=0 · refs=2 | ⚠️ adyacente: resuelve el CANJE, no la reemisión |
| [`dayzero-hub/dabade-rajat-build-cred-s-rewards-red-bde2e96e`](https://github.com/dayzero-hub/dabade-rajat-build-cred-s-rewards-red-bde2e96e) | **sin fichero** (7 sondas en `main`) | n/a | ⚠️ no establecido | `main` · rc=0 · refs=2 | ⚠️ adyacente: API de *claims* idempotente, guarda contra doble reclamación |
| [`Homebound-Remit/homebound-remit`](https://github.com/Homebound-Remit/homebound-remit) | **MIT**, 1.072 B, `cb4811fb9ba2` | n/a | ⚠️ no establecido | `main` · rc=0 · refs=4 | ⚠️ adyacente: paga la factura de servicios desde remesa |
| [`s1166921-png/voucher-preflight`](https://github.com/s1166921-png/voucher-preflight) | **MIT**, 1.060 B, `be7d51bd6ae2` | n/a | ⚠️ no establecido | `main` · rc=0 · refs=2 | 🔴 **NO** — `凭证` = asiento contable chino |
| [`brandnewteam/bnduplicatecartrule`](https://github.com/brandnewteam/bnduplicatecartrule) | **MIT**, 1.065 B, `84606d570bca` | n/a | ⚠️ no establecido | `main` · rc=0 · refs=2 | 🔴 **NO** — duplicar un cupón de PrestaShop |
| [`netcodermike/herbarium-duplicate-exchange`](https://github.com/netcodermike/herbarium-duplicate-exchange) | **sin fichero** (7 sondas en `main`) | n/a | 🟢 **sí**: `python app.py sample.json`, `check.py` | `main` · rc=0 · refs=2 | 🔴 **NO** — y es el hallazgo de canal del pase (ver `repos/trending.md`) |
| [`AlexNull22/6375-voucher-reconciliation`](https://github.com/AlexNull22/6375-voucher-reconciliation) | **sin fichero** (7 sondas en `main`) | n/a | 🔴 **no establecido** — 7 rutas a 404 e índice de `search/code` = 0 | `main` · rc=0 · refs=2 | ⚠️ clase «repositorio como *backlink*» (`pase 54`) |
| [`nitinarya09/Voucher-Reconciliation`](https://github.com/nitinarya09/Voucher-Reconciliation) | **sin fichero** (7 sondas en `main`) | n/a | ⚠️ no establecido | `main` · rc=0 · refs=2 | ⚠️ adyacente al `pase 59`, no a éste |
| [`1192128256/voucher-reconciliation-tool`](https://github.com/1192128256/voucher-reconciliation-tool) | **sin fichero** (7 sondas en `main`) | n/a | ⚠️ no establecido | `main` · rc=0 · refs=2 | ⚠️ adyacente al `pase 59`, no a éste |
| [`gridsingularity/gsy-e`](https://github.com/gridsingularity/gsy-e) | **AGPL-3.0**, 34.523 B, `0d96a4ff68ad` | n/a | 🟢 sí (91★ medidos con `search/repositories`) | 🔴 **`master`** · rc=0 · refs=**2.030** | 🔴 **NO** — fuera de plano, pero ver `G60-8` |

### 🥇🥇🥇 La nominación nº 4 pedía siete nombres de licencia. Se usaron los siete y rescataron CERO filas

**Las 6 filas con licencia legible respondieron las 6 al PRIMER nombre, `LICENSE`.**
Ni `LICENCE`, ni `license.md`, ni `COPYING` aportaron una sola fila. 🔴 **`P7`
REFUTADA en su primera mitad, y la refutación es útil**: el `pase 59` dedujo «cinco
nombres pierden filas» de **un** caso británico (`Ofgem` es el regulador más citado de
esta KB, así que la grafía `LICENCE` parecía estructural). **Hoy, con n=12, la sonda
ancha no pagó.** 📌 **No se retira la sonda —cuesta seis `curl` y el caso británico fue
real— pero se retira la EXPECTATIVA: la grafía no es un modo de fallo frecuente, es un
modo de fallo CARO cuando ocurre.**

### 🥇🥇🥇 Y la segunda mitad de `P7` también cae — lo que descubre la causa REAL

`P7` predijo **≥1 fila con `LICENSE` presente que NO concede derechos** (nominación 5).
**Medido: 0 de 6.** Las seis conceden. **Lo que falla no es el fichero: es la INSIGNIA.**

`Sammy949/reliefvault` sirve **1.427 B** (`790bb5ebb399`, byte a byte lo mismo que leyó
el `pase 59`) y la API de GitHub lo marca **`NOASSERTION`**. Leído entero, el fichero es
**MIT canónica en sus tres partes** más un apéndice `THIRD-PARTY NOTICES` que dice que
el CSS del tema viene de Microsoft PowerToys, **también MIT**.

🥇 **Aquí se AÍSLA la causa, porque hay dos casos y dicen lo contrario:**

| caso | qué hay detrás del texto canónico | ¿retiene derechos? | insignia de la API |
|---|---|---|---|
| `farzadnadiri/DriverStateNet` (`automotive` p1091) · 1.402 B, `cd2ae37d4180`, `main` | un *carve-out* que excluye un dataset | 🔴 **SÍ, retiene** | `NOASSERTION` |
| `Sammy949/reliefvault` (aquí, 1.427 B, `790bb5ebb399`) | un aviso de terceros que **no retiene nada** | 🟢 **NO, no retiene** | `NOASSERTION` |

🔧 **La fila de `automotive` NO se citó de memoria: se re-leyó hoy en bytes** (`raw.githubusercontent.com`, 200, rama `main` medida con `--symref`) y da **1.402 B exactos, `cd2ae37d4180`** — byte a byte lo que aquel pase publicó. 🥇 **Primera verificación cruzada entre dos KB de la flota, y la cita sobrevive.** 📌 **La pidió el gate, no yo: `C19` disparó sobre mi propia tabla porque la cita llevaba bytes y no llevaba digest. Se midió en vez de bajar el control.**

📌 **Dos semánticas opuestas, la misma insignia. Luego `NOASSERTION` no informa sobre
si hay derechos retenidos: informa sobre si el fichero termina donde termina la
plantilla.** 🔴 **Una decisión de aprovisionamiento que lea la insignia como «dudoso»
rechaza un MIT limpio y acepta lo que no debe. La corrección es barata y obligatoria:
partir el fichero en el primer filete horizontal y leer la mitad de ABAJO** (deuda 3 de
`automotive`, que aquí se confirma con el segundo caso y por fin con el contraste).

### Tasa de licencia, con su `n` en la misma línea (deuda 11)

**5 MIT + 1 Apache-2.0 de 6 ficheros legibles = 83,3 % MIT.** `P5` sellada en ≥80 %:
**ACCURATE**. ⚠️ **`n = 6 ≤ 10`, luego esto NO es una tasa** y se dice aquí, no en una
nota al pie. **5 de 12 filas no tienen fichero de licencia en ninguna de las siete
grafías**, lo que es la cifra que de verdad decide si hay algo que embarcar.

## Pase 59 (2026-12-18) — puerta nº 32: **la etiqueta «sin licencia» es falsa MUCHO MENOS a menudo de lo que esta KB venía diciendo, y la causa es que dos pases midieron PRESENCIA DE FICHERO y lo llamaron CONCESIÓN**

**Cuota heredada `G58-6` cumplida: 12 direcciones históricas re-auditadas.**

### La regla de recuento, escrita antes de contar (deuda 10)

```sh
grep -rhoE '\[`?[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+`?\]\(https://github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+\)[^|]*\|[^|]*(sin licencia|SIN LICENCIA|NO_GRANT|NOLIC)' \
  --include='*.md' . | grep -oE 'github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+' | sed 's|github.com/||' | sort -u
```

⚠️ **Esta línea devuelve 56, no las 116 del `pase 58`.** Son **regex distintas y por
tanto poblaciones distintas**: *el número sólo es comparable con su regex*. 🔴 **Y
se declara el límite: NO puedo garantizar que mi cuota de 12 sea disjunta de la que
auditó el `pase 58`, porque aquel pase no publicó cuáles.** Se nombra en vez de
suponerse. **Ficheros `.md` barridos: 42** (nominación 1).

### Las 12, re-auditadas en la rama MEDIDA y con DOS veredictos por fila (deuda 4)

| # | Dirección | Rama medida | ¿Fichero? | Bytes | ¿CONCEDE? |
|---|---|---|---|---|---|
| 1 | [`dutracaue/tarifa-social`](https://github.com/dutracaue/tarifa-social) | `main` | 🔴 No (6 sondas) | — | 🔴 **No** |
| 2 | [`EL-BID/analise-cadunico`](https://github.com/EL-BID/analise-cadunico) | `main` | ✅ `LICENSE.md` | 15.309 B | 🟡 **SÍ** — licencia propia del **BID**: *«non-exclusive, worldwide, royalty-free»*, con **restricción de sublicencia (§5.4)** |
| 3 | [`Papa-13/energy-poverty-detection-ml`](https://github.com/Papa-13/energy-poverty-detection-ml) | `main` | 🔴 No (6 sondas) | — | 🔴 **No** |
| 4 | [`ChargePi/ocmf-go`](https://github.com/ChargePi/ocmf-go) | `main` | ✅ `LICENSE.md` | 1.056 B | ✅ **SÍ — MIT** (dentro de banda) |
| 5 | [`Energinet-SimTools/MTB`](https://github.com/Energinet-SimTools/MTB) | `main` | ⚠️ `LICENSE.md` | 1.472 B | 🔴 **NO CONCEDE NADA** — ver abajo |
| 6 | [`EquipoAnaliticaXM/datasets`](https://github.com/EquipoAnaliticaXM/datasets) | `main` | 🔴 No (6 sondas) | — | 🔴 **No** |
| 7 | [`GRIDAPPSD/CIMHub`](https://github.com/GRIDAPPSD/CIMHub) | 🔴 `master` | ✅ 🔴 `license.md` **minúsculas** | 3.190 B | ✅ **SÍ** — Battelle, estilo BSD-3 |
| 8 | [`KushaagraBhatnagar/nivaran`](https://github.com/KushaagraBhatnagar/nivaran) | `main` | 🔴 No (6 sondas) | — | 🔴 **No** |
| 9 | [`MODERATE-Project/Measurement-and-verification`](https://github.com/MODERATE-Project/Measurement-and-verification) | `main` | 🔴 No (6 sondas) | — | 🔴 **No** |
| 10 | [`UKGovernmentBEIS/beis-business-energy-efficiency-sme-alpha`](https://github.com/UKGovernmentBEIS/beis-business-energy-efficiency-sme-alpha) | 🔴 `master` | 🔴 No (6 sondas) | — | 🔴 **No** |
| 11 | [`bundesAPI/marktstammdaten-api`](https://github.com/bundesAPI/marktstammdaten-api) | `main` | 🔴 No (6 sondas) | — | 🔴 **No** |
| 12 | [`hpxmlwg/hpxml`](https://github.com/hpxmlwg/hpxml) | `main` | 🔴 No (6 sondas) | — | 🔴 **No** |

### 🔴🔴🔴 El resultado, y refuta una afirmación que esta KB llevaba dos pases repitiendo

**Fichero presente: 4 de 12 = 33,3 %. CONCEDE: 3 de 12 = 25,0 %.** ⚠️ **`n = 12`:
esto no es una tasa, es un recuento** (deuda 11), y se dice en la misma línea.

📌 **Tres cuotas, tres números: 54,5 % (`pase 57`) · 58,3 % (`pase 58`) · 33,3 %
(hoy).** Las dos primeras concordaban entre sí y **la tercera las parte casi por la
mitad.** 🥇 **La hipótesis que lo explica es un defecto de MEDIDA, no de muestra: si
aquellos dos pases contaron FICHERO PRESENTE y lo publicaron como CONCESIÓN, están
inflados exactamente por la clase que hoy aparece por primera vez.**

### 🥇 Sexta causa de «sin licencia» falso — y la primera en que la etiqueta tenía RAZÓN

`Energinet-SimTools/MTB` sirve un `LICENSE.md` de **1.472 B** en la rama por
defecto. **No es una licencia.** Es un aviso titulado *«Information concerning the
use of the Model Test Bench»* y su punto 5 dice: *«All intellectual property
rights, including copyright to the MTB remains at Energinet in accordance with
applicable Danish law.»* **Concede cero derechos de reproducción o
redistribución.**

🥇 **PRESENCIA DE FICHERO ≠ CONCESIÓN.** Las cinco causas anteriores explicaban por
qué un repo *con* licencia se lee como *sin* licencia. **Ésta es la inversa: un
fichero que se lee como licencia y no lo es.** 🔧 **Por eso esta tabla publica dos
columnas y no una, y por eso la cifra honesta de hoy es 25,0 % y no 33,3 %.**

### 🥇 «Licencia institucional a medida» no es un veredicto: es una orden de leer

`EL-BID/analise-cadunico` (15.309 B, sin cuerpo canónico debajo) tiene el perfil
exacto que el **T124** catalogó con `wbcsd/data-exchange-protocol` — y **cae del
lado contrario**: el BID concede *«non-exclusive, worldwide, royalty-free … to
reproduce, distribute, publicly perform»*, mientras WBCSD concedía **sólo no
comercialmente**. 📌 **El discriminador del T124 («¿hay cuerpo canónico debajo?»)
detecta la CLASE y no el VEREDICTO. Dentro de la clase hay que leer el verbo de la
concesión, y está en el §1, no en el título.**

### 🔧 La causa raíz de `G58-6` se amplía: rama, extensión **y CAJA Y GRAFÍA**

- **Rama:** 2 de 12 fuera de `main` (`GRIDAPPSD/CIMHub`, `UKGovernmentBEIS/…`).
- **Extensión:** 3 de los 4 ficheros son `LICENSE.md`, no `LICENSE`.
- **Caja:** `GRIDAPPSD/CIMHub` lo sirve como **`license.md`, en minúsculas**.
- 🥇 **Grafía:** fuera de esta cuota, `clodhub/voucher-codes` lo sirve como
  **`LICENCE`** — **grafía británica, sexta variante de nombre**, y una sonda de
  cinco nombres la habría perdido.

**La sonda mínima defendible pasa a ser de siete nombres** (`LICENSE`, `LICENSE.md`,
`LICENSE.txt`, `COPYING`, `license`, `LICENCE`, `NOTICE`) **sobre la rama medida con
`--symref`**, y así se corrió hoy en las 22 filas del plano.

## Pase 58 (2026-12-18) — puerta nº 31: **la causa raíz del «sin licencia» falso NO es la caja de la ruta: es la RAMA y la EXTENSIÓN, y hay una tercera rama por defecto que ninguna sonda anterior previó**

**Cuota heredada `G57-6` cumplida: 12 direcciones históricas re-auditadas.**

### La regla de recuento, escrita antes de contar (deuda 10)

Población extraída con la línea reproducible heredada del `pase 57`, sin
modificarla:

```sh
grep -rhoE '\| *\[?`?[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+`?\]?\(https://github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+\)[^|]*\|[^|]*(NO_GRANT|sin licencia|SIN LICENCIA|NOASSERTION)' \
  --include=*.md . | grep -oE 'github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+' | sed 's|github.com/||' | sort -u
```

Devuelve **116** direcciones (el `pase 57` midió 101 con la misma línea; el Δ=15
son las filas que el propio `pase 57` añadió). **Cuota de hoy: las 12 primeras en
orden alfabético**, criterio declarado antes de medir para que el próximo pase
sepa cuáles faltan: quedan **104**.

### El resultado: `P10` ACERTADA y el `pase 57` REPRODUCIDO

| Medida | Valor |
|---|---|
| Direcciones re-auditadas | **12** |
| Vivas (`git ls-remote` rc=0) | **12 de 12** |
| 🔴 **Que SÍ sirven una concesión** | **7 de 12 = 58,3 %** |
| `NO_GRANT` confirmado sobre 15 rutas | 5 de 12 |

**`P10` selló *«>50 % siguen vivas Y sirven concesión»* y salió 58,3 %, contra el
54,5 % del `pase 57`.** 🥇 **Dos pases independientes, dos cuotas disjuntas, dos
mayorías: la anotación «sin licencia» de este corpus es FALSA MÁS VECES QUE
VERDADERA, y ya no es un hallazgo de un pase sino una propiedad medida de la
casa.**

### 🥇🥇🥇 Y esta vez sí hay causa raíz, porque se descartó la plausible primero

Este pase empezó encontrando que **`raw.githubusercontent.com` distingue
mayúsculas de minúsculas** (`readme.md` → 200, `README.md` → 404 en
`NYCOpportunity/ACCESS-NYC-Rules`). Era la explicación evidente del 54,5 %.
🔴 **Y es FALSA: re-probadas 8 filas con 25 variantes de caja, se rescataron
CERO.** La causa real está en las otras dos dimensiones de la ruta:

| Causa del falso `NO_GRANT` | Evidencia de hoy |
|---|---|
| 🔴 **RAMA POR DEFECTO distinta de `main`** | **`FZJ-IEK3-VSA/FINE` sirve en `develop`** — ni `main` ni `master`. **564 refs, MIT de 1.975 B en `LICENSE.txt`.** Cualquier sonda que asuma `main` recibe 404 en todas las rutas |
| 🔴 **EXTENSIÓN del fichero** | `ChargePi/ocmf-go` → **`LICENSE.md`**; `DTUWindEnergy/WindEnergyToolbox` y `FZJ-IEK3-VSA/FINE` → **`LICENSE.txt`**; `Energinet-SimTools/IMTB` → **`LICENSE.md`**. **Cuatro de los siete rescates estaban en una extensión, no en `LICENSE` a secas** |
| ⚪ Caja de la ruta | **Defecto REAL, efecto CERO en esta cuota** |

🥇 **`develop` es una TERCERA rama por defecto y ninguna sonda de los pases 42–57
la contempló.** 🔧 **Deuda nueva para la flota: la rama se MIDE con
`--symref` y nunca se asume, ni siquiera entre `main` y `master`.** Esto cierra de
verdad el diagnóstico que el `pase 55` abrió con *«lista de rutas incompleta»* y
que el `pase 57` dejó abierto.

### Los siete repos fundacionales rescatados — licencia real, leída por bytes

Todos vivos, todos con concesión, todos mal anotados hasta hoy por este corpus.

| Repo | Licencia (BYTES, ruta · tamaño) | Rama | refs | Qué es |
|---|---|---|---|---|
| [`CURENT/andes`](https://github.com/CURENT/andes) | **GPL**, `LICENSE`, 35.915 B | 🔴 `master` | **426** | Simulación de estabilidad de sistemas de potencia en Python; el simulador académico de referencia. **Copyleft: no embarcable sin liberar** |
| [`FZJ-IEK3-VSA/FINE`](https://github.com/FZJ-IEK3-VSA/FINE) | **MIT**, `LICENSE.txt`, 1.975 B | 🔴🔴 **`develop`** | **564** | Framework de optimización de sistemas energéticos del Forschungszentrum Jülich. **MIT y con 564 refs: el mejor rescate de la cuota** |
| [`DTUWindEnergy/WindEnergyToolbox`](https://github.com/DTUWindEnergy/WindEnergyToolbox) | **GPL**, `LICENSE.txt`, 620 B | 🔴 `master` | 195 | Utilidades de energía eólica de la DTU. **Copyleft** |
| [`GRIDAPPSD/CIMHub`](https://github.com/GRIDAPPSD/CIMHub) | 🔴 **NO_GRANT confirmado** (15 rutas, `master`) | 🔴 `master` | 100 | Conversión de modelos CIM de red. **100 refs y ninguna concesión: el riesgo más grande de la cuota** |
| [`Energinet-SimTools/MTB`](https://github.com/Energinet-SimTools/MTB) | 🔴 **NO_GRANT confirmado** (15 rutas, `main`) | `main` | **304** | Banco de ensayo de modelos del TSO danés **Energinet**. **304 refs sin concesión** |
| [`Energinet-SimTools/IMTB`](https://github.com/Energinet-SimTools/IMTB) | **Mozilla Public**, `LICENSE.md`, 14.907 B | `main` | 10 | El hermano **interactivo** del anterior — **y SÍ concede, MPL** |
| [`AlexanderHoogsteyn/ClariGrid`](https://github.com/AlexanderHoogsteyn/ClariGrid) | **Apache License**, `LICENSE`, 10.322 B | `main` | 41 | Herramienta de análisis de red. **Apache-2.0: embarcable** |
| [`ChargePi/ocmf-go`](https://github.com/ChargePi/ocmf-go) | **MIT**, `LICENSE.md`, 1.056 B | `main` | 21 | Implementación Go del formato **OCMF** de medida de carga. **MIT: embarcable, y el `pase 51` lo necesitaba** |
| [`FlexPwr/bess-optimizer`](https://github.com/FlexPwr/bess-optimizer) | **GPL**, `LICENSE`, 35.850 B | `main` | 9 | Optimizador de baterías en red. **Copyleft** |
| [`DatariusAI/AI-in-Energy`](https://github.com/DatariusAI/AI-in-Energy) | 🔴 **NO_GRANT confirmado** (15 rutas, `main`) | `main` | 2 | Colección «IA en energía». 2 refs |
| [`EL-BID/analise-cadunico`](https://github.com/EL-BID/analise-cadunico) | 🔴 **NO_GRANT confirmado** (15 rutas, `main`) | `main` | 14 | 🥇 **Análisis del CadÚnico brasileño — el registro del que SALE la elegibilidad a la Tarifa Social — publicado por el BID.** **Exactamente sobre la puerta nº 31 y sin concesión** |
| [`EquipoAnaliticaXM/datasets`](https://github.com/EquipoAnaliticaXM/datasets) | 🔴 **NO_GRANT confirmado** (15 rutas, `main`) | `main` | 2 | Datasets del operador colombiano **XM** |

**Doce filas reales, doce vivas, siete rescatadas.** 🔴 **Tres de los cinco
`NO_GRANT` confirmados tienen 100, 304 y 14 refs y son de un TSO, un consorcio de
red y el BID: el riesgo de licencia de esta KB no está en los repos abandonados,
está en los INSTITUCIONALES.** 📌 **Una institución publica para que la leas, no
para que la embarques, y no se molesta en decirlo.**

### 🥇 Y el más doloroso de la cuota

**`EL-BID/analise-cadunico`** analiza el **CadÚnico**, el registro de hogares de
baja renta del que Brasil deriva automáticamente el derecho a la Tarifa Social
desde la MP 1.300/2025. **Es el sustrato de datos exacto de esta puerta, lo
publica el Banco Interamericano de Desarrollo, está vivo con 14 refs — y no
concede nada en 15 rutas.** 📌 **Para un estudio: hay que pedir permiso, y el
interlocutor es una institución multilateral que probablemente lo conceda si se
pregunta. Nadie ha preguntado porque la fila estaba anotada como «sin licencia» y
se leía como «abandonado».**


## Pase 57 (2026-12-18) — puerta nº 30: **la anotación «sin licencia» de esta propia KB es FALSA más veces que verdadera — 24 de 44 direcciones re-auditadas SÍ sirven una concesión**

**Cuota heredada `G56-9` cumplida: 44 direcciones re-auditadas** (las 44 que
quedaban de las 84 anotadas sin licencia).

### 🔴 La regla de recuento, escrita antes de contar (deuda 10)

La población se extrajo con **una sola línea reproducible** sobre los ocho
ficheros de contenido:

```sh
grep -rhoE '\| *\[?`?[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+`?\]?\(https://github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+\)[^|]*\|[^|]*(NO_GRANT|sin licencia|NOASSERTION)' \
  --include=*.md . | grep -oE 'github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+' | sed 's|github.com/||' | sort -u
```

Devuelve **101** direcciones, no las 84 que anotó el `pase 56`. 📌 **La
discrepancia NO se promedia ni se corrige en silencio: el `pase 56` contó con otro
criterio y no lo dejó escrito, que es exactamente el defecto que la deuda 10 vino a
cerrar.** La cuota de hoy son **las 44 últimas en orden alfabético C de esas 101**,
criterio declarado para que el próximo pase sepa cuáles faltan.

### El resultado, y es el peor dato que esta casa se ha medido a sí misma

| Medida | Valor |
|---|---|
| Direcciones re-auditadas | **44** |
| Vivas (`git ls-remote` rc=0) | **44 de 44** |
| 🔴 **Que SÍ sirven una concesión en `raw`** | **24 de 44 = 54,5 %** |
| Sin concesión en 8 rutas | 20 de 44 |
| **Fuera de `main`** | **17 de 44 = 38,6 %** |

🥇🥇🥇 **`P5` CONFIRMADA y por cinco veces el umbral: se selló *«>10 %»* y salió
54,5 %.** 📌 **La lectura no es que la predicción acertara, sino que la etiqueta
«sin licencia / `NOASSERTION`» de este KB es ERRÓNEA MÁS VECES QUE ACERTADA.**
Entre las 24 recuperadas hay piezas de primera línea del sector:
`odoo/odoo` (**MIT**, 43.529 B, rama **`20.0`**), `thingsboard/thingsboard`
(**MIT**, 6.844 B, rama `master`), `e2nIEE/pandapower` (**BSD**, 1.702 B, rama
`develop`), `switch-model/switch` (**Apache**, 11.529 B), `u9n/dlms-cosem`
(**MIT**, 5.274 B), `openmc-dev/openmc` (**MIT**, 1.133 B, rama `develop`),
`idempiere/idempiere` (**GPL**, 15.057 B), `odow/SDDP.jl` y `psrenergy/IARA.jl`
(**MPL**), `global-electrification-platform/gep-onsset` (**MIT**, 1.164 B).

### 🥇🥇 Dos CAUSAS NUEVAS de concesión ilegible, y las dos invierten el veredicto

**Causa nº 4 — LA CONCESIÓN TRUNCADA.**
[`idaholab/DeepLynx`](https://github.com/idaholab/DeepLynx) sirve un `LICENSE` de
**73 B** (`sha256₁₂ f9ab43fc52ca`) cuyo contenido completo es:

```
MIT License

Copyright (c) 2000 Battelle Energy Alliance, LLC
SOFTWARE.
```

🔴 **El fichero NOMBRA MIT y no CONCEDE NADA**: falta la frase operativa
*«Permission is hereby granted, free of charge…»* y queda sólo la última palabra
del descargo de garantía. Probado además que no hay concesión en otro sitio:
`LICENSE.md`, `NOTICE` y `COPYRIGHT` dan **404** y el `README.md` (13.549 B) no
contiene la frase. 📌 **Una fila que leyera sólo el TÍTULO habría embarcado esto
como MIT.** (El año, `2000`, tampoco cuadra con el repositorio.)

**Causa nº 5 — LA CONCESIÓN POR REFERENCIA, REPARTIDA EN DOS FICHEROS.**
[`sbudai/entsoeapi.mcp`](https://github.com/sbudai/entsoeapi.mcp) sirve un
`LICENSE` de **43 B** (`sha256₁₂ 22fd1bdd0be1`) que dice **sólo**
`YEAR: 2025` y `COPYRIGHT HOLDER: …`. La concesión está en **otro fichero**:
su `DESCRIPTION` declara `License: MIT + file LICENSE`. 🥇 **Convención de
paquete R: la licencia COMPLETA son dos ficheros, y ninguno de los dos basta.**

🔧 **Consecuencia doble, y las dos corrigen a esta casa:** *«hay fichero de
licencia»* **no** implica *«hay concesión»* (`DeepLynx`), y *«no hay fichero de
licencia en 8 rutas»* **no** implica *«no hay concesión»* (`entsoeapi.mcp`
tendría concesión aun sin `LICENSE`). 📌 **La sonda de 8 rutas debe ampliarse con
`DESCRIPTION`, `pyproject.toml`, `package.json` y `Cargo.toml`, que es donde los
ecosistemas declaran la licencia. Nominado para el `pase 58`.**

### 🔴 Y una refutación de este pase sobre la rama

**`P9` REFUTADA: las trece filas NUEVAS del plano están TODAS en `main`** (0 de
13 fuera), mientras la re-auditoría del corpus antiguo da **17 de 44 = 38,6 %**
fuera de `main`, con ramas que ninguna convención anticipa:
`entsoe/ReliCapGrid` → **`cgmes-3.0_ncp-2.5_tc-2.1`**, `ocpi/ocpi` →
**`2.3.0/release/core`**, `odoo/odoo` → **`20.0`**, `kW-Labs/dirtyRepo` →
**`vi-assets`**. 🥇 **La diversidad de rama no es una propiedad del CORPUS sino de
la EDAD del repositorio: lo que se publica hoy nace en `main`.** 📌 **Luego la
deuda 8 (medir la rama antes del primer byte) es BARATA en un plano nuevo y
CARA en una re-auditoría — y es justo en la re-auditoría donde nadie la aplica.**

## Las bases de la puerta nº 29: **la ejecución del prepago está madura y abierta (STS/IEC 62055-41, PAYGO), el DEBER otra vez no existe — y lo nuevo es que el FORMATO DE HILO cuantiza la cantidad que el deber manda entregar** (añadido en el pase 56, 2026-12-18)

**Plano:** la **puerta nº 29** — el deber hacia el cliente de prepago que se queda
sin saldo. Licencias **leídas por bytes de FICHERO** en `raw.githubusercontent.com`,
**rama por defecto medida ANTES del primer byte** con `git ls-remote --symref`,
**ninguna** tomada del campo de la API sin contrastar, cada fila con **RUTA, bytes
y `sha256₁₂`** más el segundo veredicto `data_terms`, y **`HAS_CODE` resuelto por
`search/code` con `repo:`** (no por manifiestos en la raíz: ver la nota de canal).

🔴 **El resultado que manda, dicho primero.** De **12 filas** del plano, **8 son
EMBARCABLES** (licencia permisiva **y** código presente) — la cosecha más alta de
las últimas cinco puertas. **Pero 7 de las 8 son de la capa de EJECUCIÓN o del lado
del CLIENTE.** 🥇 **Del lado del OBLIGADO hay exactamente DOS filas con código, y
la que lleva la cifra de crédito de emergencia dentro está `NO_GRANT`.**

| Repo | ★ | Rama | `code_licence` · RUTA · bytes · `sha256₁₂` | `data_terms` | Código | Capa · Región (y su prueba) |
|---|---|---|---|---|---|---|
| [`nxtgrid/nxt-sts`](https://github.com/nxtgrid/nxt-sts) | 3 | `main` | ⚠️ **AGPL-3.0** · `LICENSE` · **35.533 B** · `606b624f93b8` | n/d | `HAS_CODE` (**269 ficheros**) | 🥇 **OBLIGADO · ejecución.** Microservicio Spring Boot que genera tokens **STS (IEC 62055-41)**: `TOP_UP_KWH`, `CLEAR_CREDIT`, `CLEAR_TAMPER`, `SET_POWER_LIMIT`. *«used in production»*. 🔴 **Región REHUSADA** |
| [`king-auf/kaduna-electric-v2-upgraded`](https://github.com/king-auf/kaduna-electric-v2-upgraded) | 0 | `main` | 🔴 **`NO_GRANT`** · ausente en **las 8 rutas** | n/d | `HAS_CODE` (`package.json` por `raw`; **0 indexados**) | 🥇 **OBLIGADO · deber.** Venta de tokens **con sistema de crédito/préstamo**: tope vivo **₦20.000**, emisión única **₦5.000**, **bloqueo de compra mientras haya crédito pendiente**, libro mayor separado. **EMEA** por moneda (₦) y por distribuidora nombrada (Kaduna Electric, Nigeria) |
| [`EnAccess/OpenPAYGO-Token`](https://github.com/EnAccess/OpenPAYGO-Token) | **32** | `main` | ✅ **Apache-2.0** · `LICENSE` · **10.857 B** · `46d4cf2bb5ab` | n/d | `HAS_CODE` | **Ejecución.** Sistema de tokens PAYGO agnóstico de hardware. ⚠️ **Deslinde: PAYGO desbloquea el APARATO, el prepago de red habilita el SUMINISTRO** |
| [`EnAccess/OpenPAYGO-python`](https://github.com/EnAccess/OpenPAYGO-python) | 18 | `main` | ✅ **MIT** · `LICENSE` · **1.088 B** · `537a50c520bd` | n/d | `HAS_CODE` | **Ejecución.** ⚠️ **1.088 B, DOS por encima del tope de banda MIT, y canónica** |
| [`EnAccess/OpenPAYGO-HW`](https://github.com/EnAccess/OpenPAYGO-HW) | 14 | `main` | ✅ **Apache-2.0** · `LICENSE` · **10.829 B** · `c99f8b5da1c2` | n/d | `HAS_CODE` | **Ejecución (hardware).** Tercer recuento Apache distinto del pase |
| [`EnAccess/OpenPAYGO-go`](https://github.com/EnAccess/OpenPAYGO-go) | 3 | `main` | ✅ **MIT** · `LICENSE` · **1.076 B** · `220c78efbfee` | n/d | `HAS_CODE` | **Ejecución.** 🥇 **Digesto IDÉNTICO al de `micropowermanager`** |
| [`EnAccess/Cicada-FW`](https://github.com/EnAccess/Cicada-FW) | 25 | `main` | ✅ **MIT** · `LICENSE` · **1.065 B** · `771db4ce7a3a` | n/d | `HAS_CODE` | **Ejecución.** Módulo IoT de comunicaciones para acceso a la energía |
| [`tindNan/OPENPAYG-node`](https://github.com/tindNan/OPENPAYG-node) | 2 | `main` | ✅ **Apache-2.0** · `LICENSE` · **11.358 B** · `cfc7749b96f6` | n/d | `HAS_CODE` | **Ejecución.** Port a Node del token de EnAccess. 🥇 **Difiere de `cB-Sigma/dlms` (11.357 B) en UN BYTE: un salto de línea inicial** |
| [`rorygallagher2024/ha-powerni-ble`](https://github.com/rorygallagher2024/ha-powerni-ble) | 2 | `main` | ✅ **MIT** · `LICENSE` · **1.071 B** · `1ba494217bbc` | n/d | `HAS_CODE` | **Cliente.** Lee por **Bluetooth** el contador de teclado de Power NI. **EMEA** (Irlanda del Norte, nombrada en la descripción) |
| [`itconor/powerni-keypad-plus-mqtt`](https://github.com/itconor/powerni-keypad-plus-mqtt) | 1 | `main` | ✅ **MIT** · `LICENSE` · **1.064 B** · `dacaecea9aee` | n/d | `HAS_CODE` | **Cliente.** El MISMO contador, por **RFCOMM → MQTT**. **EMEA** |
| [`ashaibani/eon-next-integration`](https://github.com/ashaibani/eon-next-integration) | 1 | `main` | ✅ **MIT** · `LICENSE` · **1.066 B** · `4437c6b4372a` | n/d | `HAS_CODE` | **Cliente.** Saldos de *smart prepay* de E.ON Next. **EMEA** (GB, comercializadora nombrada) |
| [`bixbd/desco-prepaid-api`](https://github.com/bixbd/desco-prepaid-api) | **11** | `main` | 🔴 **`NO_GRANT`** · ausente en **las 8 rutas** | 🔴 no concedidos | `HAS_CODE` (**5 ficheros**: `examples/balance.py`, `tests/test_balance.py`) | **Cliente · documentación.** API pública **no oficial** de DESCO (Daca). **APAC** por utility nombrada. **El techo de estrellas del plano** |

**Liveness:** `git ls-remote` por **código de salida, sin tubería** — **19 de 19
rc=0**, con **2 controles negativos inexistentes rc=128** en el mismo barrido.
🔴 **No se usó `curl -sI` para decidir existencia:** GitHub sirve **200** desde una
página blanda. **`default_branch` medido con `--symref` ANTES del primer byte.**

### 🥇🥇🥇 El hallazgo fundacional: el FORMATO DE HILO cuantiza el deber

`nxtgrid/nxt-sts` documenta, con el detalle de quien lo tuvo que implementar, tres
restricciones del token STS que **ninguna norma del plano menciona**:

| Restricción medida en el repo | Consecuencia sobre el deber |
|---|---|
| El crédito viaja en **décimas de kWh** (pasos de 0,1 kWh), empaquetado en un campo de **16 bits** | Un crédito de emergencia expresado en **dinero** debe convertirse a kWh **y luego truncarse**. Nadie regula el redondeo |
| Sólo hay **16 valores posibles de `RND`** | **Vender varias veces al mismo contador dentro del mismo minuto los agota.** Un reintento automático de la pasarela puede quedarse sin token |
| Existe `CLEAR_CREDIT` como tipo de token | El obligado puede **retirar** crédito del contador: la capacidad técnica es simétrica, el deber no |

🥇 **Y aquí está el puente con `intel/trends.md` (`T410`): el deber de esta puerta
se expresa en CUATRO UNIDADES distintas según la región —dinero con tope (Texas),
una FÓRMULA sobre el consumo del propio cliente (Australia), una ENERGÍA (Brasil,
20 kWh) y NINGÚN NÚMERO (Gran Bretaña)— y el único formato de hilo abierto que
existe sólo sabe hablar de kWh en décimas.** 📌 **La incompatibilidad no es
jurídica ni de producto: está en 16 bits.**

### 🔴 Región REHUSADA, y se publica la negativa

`nxtgrid/nxt-sts` **no recibe región**. Sus 269 ficheros no nombran país, moneda,
utility ni dominio de ejemplo; el paquete Java es `co.nxtgrid`, y un `.co` **no es
una prueba de jurisdicción**. STS domina en África y Asia, pero *«domina en»* no es
*«este repo es de»*. 🥇 **Deuda 18 cumplida: antes que atribuir por el nombre del
autor, se rehúsa y se dice.**

### 🔧 La re-auditoría del catálogo con cuota (nominación nº 1 del `pase 55`): **6 de 40 = 15,0 %**

**Cuota declarada y cumplida: 40 direcciones**, las primeras por orden alfabético
de las **84** anotadas en este KB como *sin licencia / `NO_GRANT`*, con **8 rutas** por dirección. Rama medida con
`--symref` antes de leer; **8 rutas** probadas por dirección; **40 de 40 vivas**.

| Dirección re-auditada | Veredicto nuevo · RUTA · bytes · `sha256₁₂` | Por qué fallaba antes |
|---|---|---|
| [`epri-dev/DER-VET`](https://github.com/epri-dev/DER-VET) | 🥇 ✅ **BSD-3-Clause** · `LICENSE.txt` · **1.550 B** · `aa1b59868295` (© 2024 **EPRI**) | **la RUTA** (`.txt`) |
| [`ChargePi/ocmf-go`](https://github.com/ChargePi/ocmf-go) | ✅ **MIT** · `LICENSE.md` · **1.056 B** · `75486ea0af93` | **la RUTA** (`.md`) |
| [`GRIDAPPSD/gridappsd-state-estimator`](https://github.com/GRIDAPPSD/gridappsd-state-estimator) | ✅ **BSD-2-Clause** · `LICENSE` · **1.315 B** · `3e4ef67c6bc3` | 🔴 **la RAMA** (`master`) |
| [`WillCodeForCats/solaredge-modbus-multi`](https://github.com/WillCodeForCats/solaredge-modbus-multi) | ✅ **Apache-2.0** · `LICENSE` · **11.343 B** · `b40ec9b1f330` | la ruta/rama |
| [`Light-ZhangTao/Insulator-Defect-Detection`](https://github.com/Light-ZhangTao/Insulator-Defect-Detection) | ✅ **MIT** · `LICENSE` · **1.064 B** · `ba528ecaf139` | la ruta/rama |
| [`LuYang-2023/Insulator-Defect-Detection-YOLO`](https://github.com/LuYang-2023/Insulator-Defect-Detection-YOLO) | ✅ **MIT** · `LICENSE` · **1.072 B** · `59e04d4368e4` | la ruta/rama |

🥇 **`P5` CONFIRMADA: 15,0 % > 10 % sellado.** La reparación más valiosa es
**`epri-dev/DER-VET`**, porque EPRI es un actor nombrado del sector y esta KB lo
tenía anotado como *no concedido* siendo **BSD-3 verbatim**.

🔴 **Y la causa NO fue la que predijo el `pase 55`.** La grafía británica `LICENCE`
**no dio ni un acierto en estas 40**. Lo que pagó fue:

| Causa real del falso «sin licencia» | n de 6 |
|---|---|
| **La RUTA** (`LICENSE.md`, `LICENSE.txt`) | 2 |
| **La RAMA** (no era `main`) | ≥1 confirmado |
| `LICENCE` (la causa estrella del `pase 55`) | 🔴 **0** |

📌 **Y el dato estructural que sale de medir la rama de las 40: `main` 29 ·
`master` 10 · `develop` 1. El 27,5 % del catálogo anotado como «sin licencia» (ocho rutas) NO
ESTÁ EN `main`, de modo que una sonda que asuma `main` lee 404 en las ocho rutas y
lo apunta como ausencia.** `P9` confirmada con holgura.

### 🔧 Corrección a la provenance de esta casa: **un digesto identifica el FICHERO, no la CONCESIÓN**

Dos mediciones de este pase, en direcciones opuestas:

| Medición | Qué prueba |
|---|---|
| `tindNan/OPENPAYG-node` **11.358 B** `cfc7749b96f6` vs `cB-Sigma/dlms` **11.357 B** `c71d239df917`; `diff` = **un salto de línea inicial** | **La misma concesión con dos digestos.** Un byte cosmético y el huella no se parece en nada |
| `EnAccess/OpenPAYGO-go` y `EnAccess/micropowermanager`: **1.076 B** `220c78efbfee` **idénticos** | **Dos repositorios con un digesto.** Contar concesiones por digesto **subcuenta repos** |
| Apache-2.0 leída cinco veces: **10.764 · 10.829 · 10.857 · 11.343 · 11.358 B** | **Ninguna banda de bytes sirve para Apache.** La banda es un olfato, nunca una identidad |

🔧 **Regla nueva, ejecutable: si el digesto ha de identificar una CONCESIÓN, se
computa sobre texto normalizado (sin blancos de cabecera ni de cola); si ha de
identificar un FICHERO, sobre los bytes crudos. Y SE DICE CUÁL.** Esta casa llevaba
once pases conflando las dos cosas.


## Las bases de la puerta nº 28: **la capa de EJECUCIÓN está madura y abierta (DLMS/COSEM), la capa del DEBER no existe, y entre las dos hay un abismo de licencias — cinco filas embarcables, ninguna del obligado** (añadido en el pase 55, 2026-12-18)

**Plano:** la **puerta nº 28** — el deber de reconectar en plazo tras un corte
lícito. Todas las licencias **leídas por bytes** en `raw.githubusercontent.com`,
**rama por defecto pedida ANTES de leer** (deuda 8), **ninguna** tomada del campo
de la API sin contrastar, cada fila con **RUTA, bytes y `sha256₁₂`** más el segundo
veredicto `data_terms` (nominación nº 2 del `pase 53`).

🔴 **El resultado que manda, dicho primero.** De **10 filas** del plano, **5 son
EMBARCABLES** (licencia permisiva **y** código presente), pero **las 5 son de la
capa de EJECUCIÓN o del lado del CLIENTE**. 🥇 **La capa del DEBER —calcular el
plazo, saber si se cumplió, responder por ello— tiene exactamente UNA
implementación en el mundo y está `NO_GRANT`.** Lo embarcable no hace falta
construirlo; lo que hace falta no está concedido.

| Repo | ★ | Rama | `code_licence` · RUTA · bytes · `sha256₁₂` | `data_terms` | Código | Capa |
|---|---|---|---|---|---|---|
| [`cB-Sigma/dlms`](https://github.com/cB-Sigma/dlms) | 0 | `main` | ✅ **Apache-2.0** · `LICENSE` · **11.357 B** · `c71d239df917` | n/d | `HAS_CODE` | **Ejecución.** Cliente DLMS/COSEM en Go puro: HDLC, *wrapper*, *gateway*, **security suites 0-2**, firma general, bloques |
| [`EnAccess/OpenSmartMeter`](https://github.com/EnAccess/OpenSmartMeter) | **28** | `main` | ✅ **MIT** · `LICENSE` · **1.119 B** · `43493a1612c6` | n/d | `HAS_CODE` | **Ejecución.** Medidor de prepago GSM, OEM-agnóstico, **con API personalizable**. ⚠️ **1.119 B > 1.086 B del límite de banda MIT y es canónica** |
| [`GoldRay19/Civic-Help-Setu`](https://github.com/GoldRay19/Civic-Help-Setu) | 1 | `main` | ✅ **MIT** · `LICENSE` · **1.066 B** · `551a031d85e1` | n/d | `HAS_CODE` | **Cliente.** Auditor de legalidad del corte (India) + tabla de SoP con regla y compensación |
| [`tinguar/cnel-ficha`](https://github.com/tinguar/cnel-ficha) | 13 | `main` | 🔧 ✅ **MIT** · 🥇 **`LICENCE`** · **1.064 B** · `dd97a8a9b89f` | n/d | `HAS_CODE` | **Cliente.** Ficha de cortes de CNEL (Ecuador). **Reclasificada en este pase: estaba anotada como ausencia** |
| [`OpenEnergyPlatform/open-MaStR`](https://github.com/OpenEnergyPlatform/open-MaStR) | **151** | 🔴 **`develop`** | ⚠️ **AGPL-3.0-or-later** · `LICENSE.md` · **34.520 B** · `76a97c878c9c` | 🥇 ✅ **DL-DE-BY-2.0** (atribución), © Bundesnetzagentur | `HAS_CODE` | **Dato.** `G49-7` decidida: **el dato es permisivo y el código no** |
| [`madhuragamage/leco-performance-standards`](https://github.com/madhuragamage/leco-performance-standards) | 0 | `main` | 🔴 **`NO_GRANT`** · ausente en 4 rutas · cuerpo **14 B** `d5558cd419c8` | n/d | `HAS_CODE` | 🥇 **DEBER. La única del mundo.** Reloj de `RECONNECTION` arrancado por el pago |
| [`veris-ai/rory-agent`](https://github.com/veris-ai/rory-agent) | 10 | `main` | ✅ **MIT** · `LICENSE` · **1.080 B** · `9c42d821ba8d` | sintéticos por declaración propia | `HAS_CODE` | **Agéntica (pre-corte).** 8 pilas de voz sobre un flujo de cobros |
| [`gvtret/spodes-rs`](https://github.com/gvtret/spodes-rs) | 2 | `main` | ⚠️ **GPL-3.0 `FIELD_ONLY`** · sin fichero en 4 rutas; `Cargo.toml` presente | n/d | `HAS_CODE` | **Ejecución.** Pila DLMS/COSEM en Rust puro (IEC 62056) |
| [`Bubblyworld/gurux-dlms-ts`](https://github.com/Bubblyworld/gurux-dlms-ts) | 0 | 🔴 **`master`** | ⚠️ **GPL-2.0** · `LICENSE` · **17.984 B** · `edaef632cbb6` | n/d | `HAS_CODE` | **Ejecución.** Build **WASM** de Gurux DLMS con interfaz TypeScript |
| [`enjlab/Utility_Disconnections`](https://github.com/enjlab/Utility_Disconnections) | 0 | `main` | 🔴 **`NO_GRANT`** | 🔴 no concedidos | — | **Dato (NA).** *Utility Disconnection Dashboard* del Energy Justice Lab (heredado del `pase 28`) |

**Liveness:** `git ls-remote` por **código de salida, sin tubería** — **12 de 12
rc=0**, con **2 controles negativos rc=128** en el mismo barrido.
🔴 **Este pase tampoco usó `curl -sI` para decidir existencia**: GitHub sirve **200**
desde una página blanda para un repositorio que no existe (deuda 7).

### 🥇🥇🥇 La base que de verdad hace falta no es software: es la MATRIZ DE ARRANQUE DEL RELOJ

Las diez filas de arriba resuelven dos problemas (hablar con el medidor; informar al
cliente) y **ninguna** resuelve el del plano. Y lo que falta **no es un repo**: es
una tabla que, para cada jurisdicción, diga **qué acto arranca el reloj y cuándo se
le reconoce**:

| Jurisdicción | Acto que arranca | Reconocimiento |
|---|---|---|
| UK | pago / plan / aceptar prepago | **al inicio del siguiente horario laboral** si es fuera de hora |
| Brasil | pago comunicado o compensado en sistema | **día hábil 08:00–18:00**; si no, **08:00 del siguiente hábil** |
| California | orden de reconexión **o** recepción del pago | **lo que ocurra antes** |
| Texas | pago | 🔴 **arranca el plazo de la PETICIÓN del comercializador a la distribuidora, no el de la reconexión** |
| Alemania | **dos actos**: decae el motivo **y** se reembolsan los costes | *«unverzüglich»*, **sin cifra** |
| Australia | acto del cliente | **ventana de 10 días hábiles sobre el CLIENTE**; vencida, se resuelve el contrato |

📌 **Un motor construido con «plazo = 24 h» acierta el número y falla el deber en
cinco de seis jurisdicciones.** El `pase 54` descubrió que el **importe** es un
precio con fecha de vigencia; éste descubre que el **arranque** es una regla de
calendario laboral. 🥇 **Dos puertas seguidas en que la aritmética es trivial y toda
la dificultad está en un dato de referencia que nadie publica como tal.**

### 🔧 Corrección del instrumento contra el corpus, y van tres sondas en un pase

**Antes de cerrar ninguna fila** se corrigieron las sondas (deuda 9):

1. **`LICENCE`** no estaba en la lista de rutas → `cnel-ficha` pasa de ausencia a
   MIT canónica. **Reclasificación, no hallazgo nuevo.**
2. **`README.rst`** no estaba → `open-MaStR` **sí** tiene README (**9.384 B**
   `1f9c72b38f1d`); el `README.md` devuelve el cuerpo de ausencia de 14 B.
3. **Manifiestos no-web** no estaban → la cifra de existencia de código subió de
   **60,9 %** a **95,8 %** sobre la misma muestra de 24.

🔴 **Y una consecuencia de catálogo que hay que decir aunque incomode: toda fila de
esta KB anotada como «sin licencia» antes del pase 55 se midió con una lista de
rutas que no incluía `LICENCE`.** No se re-auditan aquí las 1.346 direcciones; se
**nomina** y se fija cuota (abajo). **`gvtret/spodes-rs` se deja como `FIELD_ONLY`
tras comprobar que tampoco tiene `LICENCE`.**

### Ramas por defecto: 2 de 10 no están en `main`

`Bubblyworld/gurux-dlms-ts` en **`master`** y
🔴 **`OpenEnergyPlatform/open-MaStR` en `develop`** — un proyecto de 151★ cuya rama
por defecto **no es `main` ni `master`**, y cuyo propio README **enlaza a una
tercera rama, `production`**. 📌 **Tres candidatas a «rama oficial» en un mismo
repositorio: `default_branch` es una respuesta de la API, no un hecho del proyecto.**


## Las bases de la puerta nº 27: TRES filas son embarcables y sólo DOS son base — y la base que de verdad hace falta no está en ningún repo del mundo: una TABLA DE PRECIOS CON FECHA DE VIGENCIA (añadido en el pase 54, 2026-12-18)

**Plano:** la **puerta nº 27** — el deber de compensar automáticamente al cliente
cuando el indicador se incumple. Todas las licencias **leídas por bytes** en
`raw.githubusercontent.com`, **en la rama por defecto pedida ANTES de leer**
(deuda 8), **ninguna** tomada del campo de la API, y cada fila con **RUTA, bytes y
`sha256₁₂`** más el segundo veredicto `data_terms` (nominación nº 2 del `pase 53`).

🔴 **El resultado que manda, dicho primero:** de las 6 filas del plano, **3 son
EMBARCABLES** (licencia permisiva **y** código presente: `Civic-Help-Setu`,
`Fatura-Aberta` y `rpa_download_fatura_aberta_cpfl_rge`, las tres MIT), pero **sólo
2 son BASE** —las dos primeras—, y **ninguna de las dos calcula lo que el obligado
debe pagar**. La única que sí lo calcula (`leco-performance-standards`) **no tiene
licencia**.

🔧 **Corrección del instrumento contra el corpus, y en este pase va en la dirección
contraria a la habitual: la escribió mal la PROSA y la cazó el GATE.** La primera
redacción de esta sección decía *«sólo 2 son embarcables»*, confundiendo dos
predicados distintos: **`is_embarkable` es licencia + código, y da 3; «ser base» es
un juicio de alcance, y da 2.** El `--autotest` de
`compose/code/p54-automatic-compensation/` falló contra esta frase y la frase cedió.
🥇 **Primer pase en varios en que el gate dispara sobre la prosa NUEVA del propio
pase y no sobre la notación del corpus viejo.**

### Las 2 bases embarcables

| Base | `code_licence` · RUTA · bytes · `sha256₁₂` | `data_terms` | Región | Para qué sirve de verdad |
|---|---|---|---|---|
| [`GoldRay19/Civic-Help-Setu`](https://github.com/GoldRay19/Civic-Help-Setu) | **MIT** · `LICENSE` · **1.065 B** · `6ae2d2a788c8` | sin cláusula de datos | APAC (India) | El **motor de cifrado estatutario** ya escrito: `src/services/electricityConsumerService.js` (**17.221 B** `97ed278d9e90`) con `SOP_COMPENSATION_BENCHMARKS` y `calculateSopCompensation(...)`. Se reutiliza la ESTRUCTURA (benchmark → regla → desglose), no las cifras. |
| [`grupo-8-residencia/Fatura-Aberta`](https://github.com/grupo-8-residencia/Fatura-Aberta) | **MIT** · `LICENSE` · **1.082 B** · `a12b7abf2308` | sin cláusula de datos | LATAM (Brasil) | El **lado lectura de la factura**: OCR + RAG + motor de reglas sobre la factura residencial, con corpus de normas que ya incorpora **PRODIST Módulo 8** y **REH ANEEL 3.614/2026** (PR #139). Es donde se engancha la verificación de «¿llegó el crédito?». |

### Las 4 que NO son base, y por qué

| Repo | Motivo de exclusión |
|---|---|
| [`madhuragamage/leco-performance-standards`](https://github.com/madhuragamage/leco-performance-standards) | 🔴 **`NO_GRANT`** — ausente en 5 rutas canónicas (14 B `d5558cd419c8`). **Es el mejor artefacto del plano y no se puede usar.** Sirve como **especificación legible**, no como dependencia. |
| [`eniodefarias/rpa_download_fatura_aberta_cpfl_rge`](https://github.com/eniodefarias/rpa_download_fatura_aberta_cpfl_rge) | MIT (**1.060 B** `bcf51b5ee32c`) pero el alcance es **descargar un PDF de una sola distribuidora**. Utilidad, no base. |
| [`outageaustralia/au-nz-utility-outage-observatory`](https://github.com/outageaustralia/au-nz-utility-outage-observatory) | 🔴 **cero bytes de código** (404 en 6 rutas) + `NO_GRANT`. |
| [`ukoutage/uk-outage-status-widget`](https://github.com/ukoutage/uk-outage-status-widget) | 🔴 **cero bytes de código** (404 en 6 rutas) + `NO_GRANT`. |

### 🥇🥇🥇 La base que no existe en ningún repo del mundo: la TABLA DE IMPORTES CON FECHA DE VIGENCIA

Es el hallazgo central de la puerta (`T403`). El importe de esta puerta **no es un
parámetro de contrato: es un precio regulado que se revaloriza por calendario**.

| Jurisdicción | Importe conocido | Cuándo se mueve |
|---|---|---|
| UK · supplier GSOP | **£40** por incumplimiento | marco en revisión; Ofgem estudia ligarlo a inflación y añadir **pagos repetidos**; revisión comprometida para **principios de 2027** |
| UK · supplier GSOP (contador inteligente) | **£40** × 3 estándares nuevos | **en vigor desde el 23-02-2026**; el 4.º estándar (caso «dumb meter» 90 días) **aplazado** |
| UK · DNO (doméstico, corte >12 h) | 🔴 **NO ESTABLECIDO** — £95 / £100 / £75 en tres fuentes | **cada 1 de abril, indexado a CPIH** (3,2 %, aplicación obligatoria 01-04-2026); **el redondeo dejó los tramos de £45 sin cambiar** |
| Michigan | **44 $/día** (desde 42 $) | **cada 1 de octubre**; subió el **01-10-2026** |
| India · Rule 11 Rules 2020 | **₹10/h (mín. ₹100/día)**, **₹150/día**, **₹500/semana** | sin fecha de vigencia publicada junto a la cifra |
| Victoria (AU) · GSL | importes fijos del código de distribución | fijados en el código del ESC; vigentes para cortes **desde el 01-07-2021** |
| Brasil | fórmula (indicador, límite, exceso) | crédito **hasta 2 meses tras el período de apuración** |

🔴 **No se puede «revalorizar todo por el IPC»: hay que llevar la TABLA PUBLICADA,
por año y por tramo.** Una regla de indexación **no sustituye a un dato**, y el
redondeo británico de 2026 lo demuestra dentro de una sola jurisdicción.

**Forma mínima de esa base, y es pequeña:**

```yaml
# compensation_rates/uk_dno_2026_27.yaml
jurisdiction: UK
obligor_class: DNO
norm: "Electricity (Standards of Performance) Regulations"
article: "GSOP — supply interruption"
effective_from: 2026-04-01          # la pata que falta en TODO artefacto medido
source_consulted: 2026-12-18        # el triple de la nominación nº 1 del pase 53
indexation: CPIH
indexation_applied: 3.2
rounding_note: "tramos de £45 sin cambio por redondeo"
status: NOT_ESTABLISHED             # £95 / £100 / £75 en conflicto; ofgem.gov.uk rechazado
tiers: []                           # vacío ANTES que inventado
```

🥇 **El campo `status: NOT_ESTABLISHED` con `tiers: []` es el entregable honesto de
este pase: una tabla que declara su propio vacío vale más que una tabla con la
cifra de alguna guía.** Es la misma disciplina que `source_completeness` de
`AGENTS.md` M8, bajada al nivel de una fila de precio.


## Las bases del lado LECTOR: siete pipelines reales, y la licencia del plano no es de código sino de BASE DE DATOS (añadido en el pase 53, 2026-12-18)

**Plano:** la **puerta nº 26** — el deber de publicar la estadística del propio
incumplimiento. Todas las licencias de abajo están **leídas por bytes** en
`raw.githubusercontent.com`, **en la rama por defecto pedida a
`search/repositories` ANTES de leer** (deuda 8), y **ninguna** se tomó del campo
de la API. Cada fila cita **RUTA** (nominación nº 1 del `pase 52`).

🔴 **El resultado que manda, dicho primero:** no hay base del obligado. Las
siete bases reales del plano son **del lado de quien LEE la estadística**, y la
mayoría de ellas son brasileñas.

### 🥇🥇🥇 La causa nº 8 de la sonda: `DATABASE_RIGHT` — la concesión no recae sobre el copyright del CÓDIGO sino sobre el DERECHO DE BASE DE DATOS

`victorfreiredeveloper/tarifas-aneel-odbl` sirve un `LICENSE` de **25.278 B**
(`sha256₁₂ 607680718977`) que **no es ninguna de las siete causas anteriores**:
es la **ODC Open Database License (ODbL) 1.0** completa. Su preámbulo lo dice
sin rodeos: *«Many databases are covered by copyright, and therefore this
document licenses these rights. Some jurisdictions, mainly in the European
Union, have specific rights that cover databases»*.

🥇 **Es un MECANISMO nuevo de concesión, no una notación nueva, y por eso cuenta
como causa** bajo el criterio que el sobre de este pase escribió **por
adelantado**: las siete causas previas describían *cómo se expresa* una
concesión sobre el **copyright de un programa** (texto completo, por referencia,
dentro del artefacto, ausente, por delegación, sin derivados, sin concesión).
Ésta cambia **el objeto mismo de la concesión**: el *sui generis* derecho de
base de datos.

**Y la consecuencia comercial es distinta de todo lo medido en 26 puertas.** El
*share-alike* de la ODbL no contamina el código: contamina **la base de datos
derivada**. Un entregable de Globant que ingiera `tarifas-aneel-odbl` y entregue
al cliente **una base derivada** puede quedar obligado a publicar esa base. 🔴
**La frontera no va por el binario ni por el proceso —las dos fronteras que esta
KB ya sabía dibujar— sino por el DATASET DE SALIDA, que es justo el entregable
de un plano de publicación.**

`nswnpg/OfgemDNOdataX` lleva **CC0-1.0** en el campo de la API: mismo mecanismo
(el objeto es el dato, no el programa), **instancia y no causa nº 9.** El
criterio escrito por adelantado hace exactamente el trabajo que se le pidió:
**impide inflar la cuenta.** `P6` **CONFIRMADA, cuenta = 1 exactamente.**

### 🔴 Notación nueva `FIELD_ONLY`: la API afirma un SPDX concreto y detrás no hay UN SOLO BYTE

Para `nswnpg/OfgemDNOdataX` la API dice **`CC0-1.0`**. Probadas **cinco** rutas
canónicas, todas **404** con el cuerpo constante de **14 B** `d5558cd419c8`:
`LICENSE`, `LICENSE.md`, `LICENCE`, `COPYING`, `LICENSE.txt`. Y el `README.md`
(**2.557 B**, `fb47b43458e6`) **no contiene concesión alguna**.

🥇 **Es el INVERSO de todo lo medido en los pases 50–52.** Allí los bytes
contradecían al campo; aquí **no hay bytes que puedan contradecirlo**. Se publica
como **notación**, no como causa: el veredicto sigue siendo `NO_GRANT`; lo nuevo
es de dónde sale la afirmación.

🔧 **Y una trampa específica del sector, que ningún pase anterior podía ver.** El
único acierto de `grep -i licen` en ese `README` es *«This data exchange is
currently **licensed** by the Long Term Development Statement (LTDS)»* — **la
licencia REGULATORIA, no la de copyright.** En energía *licence* significa, por
defecto, el título habilitante del operador. **Toda sonda de licencias que
busque la cadena `licen` en un repo energético recoge derecho administrativo y
lo confunde con una concesión.**

### 🥇 Reproducción CRUZADA DE INDUSTRIA del hallazgo del `pase 48` de `automotive`

`Janderson-eng/seb-normas`: campo de la API **`NOASSERTION`**; por bytes,
`LICENSE` de **1.258 B** (`1383f43990d6`) que es **MIT Expat canónico en sus
tres partes** y, tras un `---`, un apéndice de alcance:

> *«Os documentos normativos e conjuntos de dados referenciados por este
> software pertencem aos respectivos órgãos emissores e não estão cobertos por
> esta licença.»*

**Es el mismo fichero, en otra industria y en otro idioma, que
`farzadnadiri/DriverStateNet` en el `pase 48` de `automotive`: concesión
canónica + carve-out de alcance ⇒ la API lo llama «desconocido».** 🔧 **Y
valida la deuda 3 de `automotive` ejecutándola: partir el fichero por la primera
regla horizontal y leer la mitad del ALCANCE. 1.258 B queda por encima de la
banda MIT de esta casa (1.024–1.086 B) y aun así es canónico** — la banda
detecta un puntero de menos de 1 kB y **no debe rechazar un fichero por ser
largo.**

### Las siete bases, por bytes

| Repo | ★ | Rama | Campo API | **Licencia por bytes · RUTA · bytes · `sha256₁₂`** | Región | Qué aporta |
|---|---|---|---|---|---|---|
| [`victorfreiredeveloper/tarifas-aneel-odbl`](https://github.com/victorfreiredeveloper/tarifas-aneel-odbl) | 0 | `main` | ODbL-1.0 | 🟡 **ODbL-1.0** · `LICENSE` · **25.278 B** · `607680718977` | LATAM | Base **derivada** de los datos abertos de ANEEL (tarifas residenciales y bandeiras). **Share-alike sobre la base derivada** |
| [`nswnpg/OfgemDNOdataX`](https://github.com/nswnpg/OfgemDNOdataX) | 0 | `main` | 🔴 `CC0-1.0` | 🔴 **`FIELD_ONLY`** — 5 rutas **404**, `README` sin concesión | EMEA (UK) | Formato de intercambio de datos de planificación de los DNO británicos (LTDS) **en CIM**. ⚠️ El propio repo se declara **DRAFT** y avisa de que los modelos *«may contain false or misleading values»* |
| [`Quantilica/aneel-fetcher`](https://github.com/Quantilica/aneel-fetcher) | 0 | `main` | MIT | 🟢 **MIT** · `LICENSE` · **1.067 B** · `81dfe0b57f47` | LATAM | Colector y conversor Lake Hive del dato abierto de ANEEL |
| [`Janderson-eng/seb-normas`](https://github.com/Janderson-eng/seb-normas) | 1 | `main` | 🔴 `NOASSERTION` | 🟢 **MIT + apéndice de alcance** · `LICENSE` · **1.258 B** · `1383f43990d6` | LATAM | Acervo buscable de normas **y datos abiertos** del sector eléctrico brasileño |
| [`tiagooaoki/dados-abertos-aneel-interrupcoes-etl`](https://github.com/tiagooaoki/dados-abertos-aneel-interrupcoes-etl) | 0 | `main` | NONE | 🔴 **sin fichero** · `LICENSE` **404** · 14 B `d5558cd419c8` | LATAM | Modelado y **ETL de los datos abiertos de ANEEL de INTERRUPCIONES** — el pipeline más cercano al deber medido |
| [`RodrigoLuisRibeiro/dadosaneel`](https://github.com/RodrigoLuisRibeiro/dadosaneel) | 0 | `main` | NONE | 🔴 **sin concesión publicada** | LATAM | Pipeline de datos abiertos de ANEEL |
| [`jbrabo/dicionarioAneelGeracaoDistxEmpreendimentos`](https://github.com/jbrabo/dicionarioAneelGeracaoDistxEmpreendimentos) | 1 | `main` | NONE | 🔴 **sin concesión publicada** | LATAM | Raspado construido sobre el **Diccionario de Datos Abiertos** de ANEEL |

**Siete bases reales y se dicen siete.** 🔴 **Seis de siete son de LATAM y la
séptima es británica: no hay ni una sola base del lado lector en Norteamérica ni
en APAC** — aunque Norteamérica sí tiene el **auditor** (`blinkrate`,
`agents/top.md`) y APAC el **vigilante** (`leco-performance-standards`).

### Liveness y re-lectura

`git ls-remote` **por código de salida, sin pipe** (deuda 7): **10 de 10 vivas**,
control negativo falso `rc=128`. 🔴 **No se usó `curl -sI` para decidir
existencia en ningún caso**: GitHub sirve **200** desde páginas blandas.

🥇 **Primera confirmación POR DIGESTO de una dirección entre pases distintos.**
`bundestag/gesetze/master/e/enwg_2005/index.md`, que el `pase 52` publicó como
**713.626 B `sha256₁₂ 2309e4241494`**, se releyó en este pase y devolvió
**HTTP 200, 713.626 B, `sha256₁₂ 2309e4241494`** — **idéntico byte a byte**. La
nominación de `automotive` pedía exactamente esto y aquí tiene su primer dato.

**Y la muestra de re-lectura que esa nominación pedía, corrida:** de las
**1.330 direcciones distintas de repositorio catalogadas en este KB**, una
muestra aleatoria **sembrada y reproducible** (`shuf -n 20 --random-source=<(yes
53)`) da **20 de 20 re-leíbles, 0 muertas o privadas = 100 %**. ⚠️ **La
predicción de `automotive` era 85 %, que a n=20 habría implicado unas 3 caídas:
no se sostiene.** 📌 **Pero n=20 no distingue 100 % de 90 %: por la regla de
esta casa esto es una cuenta con su denominador, NO una tasa de la población.**

---

## La cadena de la reclamación: cinco bases reales, ninguna del sector, y la licencia depende de la RUTA (añadido en el pase 52, 2026-12-18)

**Plano:** la **puerta nº 25** — el deber de atender la reclamación y ofrecer
vía extrajudicial. Todas las licencias de abajo están **leídas por bytes** en
`raw.githubusercontent.com`, **en la rama por defecto pedida a
`search/repositories` ANTES de leer** (deuda 8), y **ninguna** se tomó del campo
de la API.

🔴 **El resultado que manda, dicho primero:** no hay base energética para este
deber. Lo que hay es el **sustrato de helpdesk genérico**, que era la clase que
el sobre nombró como *«la que no está en mi lista»* — y **esa clase es
copyleft de punta a punta**.

### Las cinco bases, por bytes

| Repo | ★ | Rama | Campo API | **Licencia por bytes** | Bytes · `sha256₁₂` | Apto para producto Globant |
|---|---|---|---|---|---|---|
| [chatwoot/chatwoot](https://github.com/chatwoot/chatwoot) | 41.627 | 🔴 `develop` | `NOASSERTION` | 🟡 **MIT Expat en la raíz · PROPIETARIA en `enterprise/`** | 1.581 · `602d38a80831` **+** 2.207 · `4c7b8e19559f` | 🟡 **Sí, si y sólo si no se toca `enterprise/`** |
| [zammad/zammad](https://github.com/zammad/zammad) | 6.215 | 🔴 `develop` | AGPL-3.0 | 🔴 **AGPL-3.0 íntegra** | 34.523 · `8486a10c4393` | 🔴 **No como producto; sí aislado por proceso** |
| [freescout-help-desk/freescout](https://github.com/freescout-help-desk/freescout) | 4.732 | 🔴 **`dist`** | AGPL-3.0 | 🔴 **AGPL-3.0 íntegra** | 34.520 · `ebc66492e4ee` | 🔴 **No como producto** |
| [osTicket/osTicket](https://github.com/osTicket/osTicket) | 4.031 | 🔴 `develop` | GPL-2.0 | *no leída en este pase* (`G52-6`) | — | 🔴 **No como producto** |
| [Peppermint-Lab/peppermint](https://github.com/Peppermint-Lab/peppermint) | 3.154 | `main` | `NOASSERTION` | 🔴 **AGPLv3 + recorte CIRCULAR** · fichero en **minúsculas** | 35.094 · `771aea0325e7` | 🔴 **No: el recorte, leído literalmente, cubre el repo entero** |

🥇 **`P2` del sobre CONFIRMADA Y CON MARGEN.** Sellé *«el sustrato que más se le
parece es un helpdesk genérico y su licencia es COPYLEFT, no permisiva»*.
Medido: **0 de 5 permisivas**, tres copyleft declaradas y dos `NOASSERTION` que
por bytes resultan MIT-con-recorte-propietario y AGPL-con-recorte-circular.
📌 **Y la inversión respecto del `pase 51`:** allí la capa permisiva era el
**parser** y la restringida el **juicio**. Aquí **no hay capa permisiva**: el
expediente entero es copyleft, y lo único permisivo del plano son trabajos de
curso sin mantenimiento.

### Las dos bases del deber que sí son permisivas, y por qué no sirven todavía

| Repo | ★ | Rama | **Licencia por bytes** | Por qué no cierra el hueco |
|---|---|---|---|---|
| [upperwal/OpenComplaintNetwork](https://github.com/upperwal/OpenComplaintNetwork) | 19 | 🔴 `master` | 🟢 MIT · 1.074 B · `59a578736b59` | **Sin empujar desde 2023-01-24.** Denuncia policial, no energía |
| [fuseai-fellowship/Sambodhan-AI-Powered-Grievance-Redressal-System-for-Local-Governance](https://github.com/fuseai-fellowship/Sambodhan-AI-Powered-Grievance-Redressal-System-for-Local-Governance) | 5 | `main` | 🟢 MIT · 1.083 B · `491fb631e19c` | Gobierno local nepalí. **Sin empujar desde 2025-11-28** |

**Son siete filas reales en total y se dice el número.** El mínimo de 5 repos
fundacionales de este fichero **se cumple**, y se cumple con una advertencia que
vale más que las filas: **ninguna de las siete es del sector energético.**

### 🔴 La banda de bytes del MIT, otra vez, y sigue sin techo

`automotive` p1091 corrigió la banda MIT de esta casa (1.024–1.086 B) a **sólo
suelo**, porque la línea de copyright es de longitud variable. Medido aquí:
**1.071 · 1.073 · 1.074 · 1.083 B**, cuatro ficheros, los cuatro canónicos, los
cuatro dentro. 🟢 **La corrección se sostiene y `1.073` reaparece como el valor
exacto del MIT canónico** (`Suyash2527/codeverse-grievance-desk`), que es el
mismo número que el `p51-metrology-gate` llevaba cableado en `CANONICAL_BYTES`.
📌 **Primera vez que una constante de esta casa se re-mide contra un repo ajeno
y coincide al byte.**

### El veredicto que esta casa tiene que empezar a publicar a nivel de RUTA

El `pase 51` fijó: *un veredicto de licencia es propiedad del PAR (repo, uso
pretendido)*. Este plano mide que **se quedó corta por un eje**:

> 🥇🥇🥇 **El veredicto es propiedad del PAR (RUTA, uso). La unidad de
> licenciamiento es el DIRECTORIO, no el repositorio.**

`chatwoot` lo demuestra con dos ficheros en un commit. ⇒ **Toda fila futura de
este fichero que cite un repo con preámbulo de recorte debe citar la RUTA, o la
fila no significa nada.** Ejecutable en
`compose/code/p52-complaint-clock/` (`Repo.verdict_for_path()`), `PASS=51 FAIL=0`.

## La cadena de prueba de la medida legal: diez bases, y la restringida es la que dictamina (añadido en el pase 51, 2026-12-17)

**Plano:** la **puerta nº 24** — el deber de probar que la medida es legalmente
válida. Todas las licencias de abajo están **leídas por bytes** en
`raw.githubusercontent.com`, no tomadas del campo de la API, y **la rama por
defecto se pidió a `search/repositories` ANTES de leer** (deuda 7).

| Nombre | Repo | Licencia (byte-read) | ★ | Rama | push | Región | Para qué sirve |
|---|---|---|---|---|---|---|---|
| Transparenzsoftware (S.A.F.E.) | [`SAFE-eV/transparenzsoftware`](https://github.com/SAFE-eV/transparenzsoftware) | **Apache-2.0 POR REFERENCIA** (673 B `f28621746ab3`) | 35 | `main` | 2025-10-28 | EMEA | **El verificador que el Eichrecht reconoce.** La API dice `NOASSERTION`; la concesión es real. |
| ocmf-kit | [`BSVKey/ocmf-kit`](https://github.com/BSVKey/ocmf-kit) | **Apache-2.0** (11.360 B `6fdf778e3f17`) | 1 | `main` | 2026-10-29 | Global | Genera **y** comprueba lecturas OCMF firmadas; contador de firma simulado y mapeos OCPP 1.6/2.x. **El único que SIMULA el aparato.** |
| ocmf-js | [`road-labs/ocmf-js`](https://github.com/road-labs/ocmf-js) | **MIT** (1.073 B `7fada97747bc`, Road B.V.) | 3 | `main` | 2026-11-13 | EMEA | Implementación TypeScript/JavaScript de OCMF. |
| ocmf-go | [`ChargePi/ocmf-go`](https://github.com/ChargePi/ocmf-go) | **MIT** (`LICENSE.md`, 1.056 B `75486ea0af93`) | 3 | `main` | 2026-07-20 | Global | SDK Go de OCMF. ⚠️ **La API dice `NONE` y el fichero dice MIT.** |
| OpenChargeMeteringFormat | [`Namoshek/OpenChargeMeteringFormat`](https://github.com/Namoshek/OpenChargeMeteringFormat) | **MIT** (1.090 B `ee5329fd01ea`) | 5 | `master` | 2025-01-20 | EMEA | Implementación .NET de OCMF. |
| emob | [`hupe1980/emob`](https://github.com/hupe1980/emob) | **MIT + Apache-2.0** (doble, `LICENSE-MIT` 1.069 B `4c4675e2e656`) | 2 | `main` | 2026-12-12 | EMEA | Stack e-movilidad en Rust con *crate* `emob_eichrecht`: separa verificar la firma de comprobar la **sesión completa**. |
| Chargy (6 repos) | [`OpenChargingCloud/ChargyDesktopApp`](https://github.com/OpenChargingCloud/ChargyDesktopApp) | **AGPL-3.0** (34.465 B `810ab14bcfa8`) | 11 | `master` | **2026-12-16** | EMEA | El verificador **desplegado** (escritorio/móvil/web). Adaptadores por fabricante, OCMF v1.1-v1.4. |
| SteVe | [`steve-community/steve`](https://github.com/steve-community/steve) | **GPL-3.0** | 1.160 | `master` | **2026-12-17** | EMEA | Backend OCPP. Desde el PR #2166 (**mergeado 2026-11-10**) verifica OCMF firmado y **genera el XML de S.A.F.E.** |
| Apache OFBiz | [`apache/ofbiz-framework`](https://github.com/apache/ofbiz-framework) | **Apache-2.0** (11.906 B `cbac9a0fde05`) | 1.186 | 🔴 **`trunk`** | **2026-12-17** | Global | El sustrato ERP/CRM sobre el que colgar facturación de energía. |
| OpenMeter | [`openmeterio/openmeter`](https://github.com/openmeterio/openmeter) | **Apache-2.0** (11.358 B `cfc7749b96f6`) | 2.499 | `main` | **2026-12-17** | Global | Medición de uso y facturación por consumo. No es del sector, **y es el que mejor modela «kWh facturable»**. |

> **Diez filas, ocho permisivas o permisivo-compatibles = 80 %.** Es el perfil
> **inverso** al de la capa AR de `automotive` (37,5 % permisiva): allí sembraban
> institutos y OEM europeos con defaults institucionales; **aquí siembran
> fabricantes y una asociación de industria, y el utillaje sale permisivo.**
> 📌 **El mecanismo sigue siendo el EDITOR, no la clase de artefacto** — y esta
> vez el editor empuja en la otra dirección.

### 🔴 La base que NO está en la tabla, y es la que manda

`SAFE-eV/OCMF-Open-Charge-Metering-Format` (33 ★, `master`, push 2026-10-15) —
**la especificación misma** — queda fuera de la tabla de bases porque **no es
construible como base**: su concesión es **CC BY-ND 4.0** y vive **dentro de
`OCMF-en.md`**, no en un fichero de licencia (10 rutas probadas, 10 × 404; el
`README` de 674 B no menciona licencia). Se puede **implementar**; no se puede
**publicar adaptada**. Ver `repos/trending.md` de este pase, causa nº 6.

### 🔴 Dos avisos de entregabilidad que no se pueden omitir

1. **`apache/ofbiz-framework` tiene la rama por defecto en `trunk`.** Un `main`
   fijo habría dado **404** y **parecido ausencia de licencia**. Es el **segundo
   pase consecutivo** en que la deuda 7 evita una ausencia falsa (en
   `automotive` fue `brifsttar/OpenDRIVE` con `5.7`). 📌 **Pedir
   `default_branch` no es higiene: es la diferencia entre un hallazgo y un cero
   inventado.**
2. **`UtilitechAS/amsreader-firmware` (475 ★, `main`, push 2026-12-16) NO es
   open source.** La API dice `NOASSERTION`; leído por bytes son **1.905 B** de
   **Fair Source License v0.9** con **«Use Limitation»**. Esta KB ya lo tenía
   registrado desde el `pase 28`; se re-verifica aquí y **se mantiene fuera de
   toda receta**.

## La capa de actuación del corte y el sustrato permisivo de inscripción (añadido en el pase 28, 2026-12-02)

> **El hallazgo de licencias más decisivo del pase, y sólo se ve leyendo bytes.** El protocolo
> que ejecuta físicamente la desconexión remota es DLMS/COSEM (objeto *Disconnect Control*).
> Su implementación **más estrellada en Python no es open source**, y la API de GitHub no lo dice.

| Repo | Licencia **leída por bytes** | Qué aporta al plano | ★ | Último push | Región |
|---|---|---|---|---|---|
| [u9n/dlms-cosem](https://github.com/u9n/dlms-cosem) | ⚠️ **BUSL-1.1** (5.274 B `5fdee3ba1e8a`) · la API dice `NOASSERTION` | Librería DLMS/COSEM en Python, **la más estrellada del protocolo** | 124 | 2026-05-19 | EMEA (SE) |
| [Gurux/gurux.dlms.java](https://github.com/Gurux/gurux.dlms.java) | **GPL-2.0** (18.046 B `db296f2f7f35`) | Familia DLMS completa en 5 lenguajes (C 139 ★, Python 125 ★, Java 99 ★, .NET 83 ★, C++ 62 ★) | 99 | 2026-10-13 | EMEA (FI) |
| [epri-dev/DLMS-COSEM](https://github.com/epri-dev/DLMS-COSEM) | **BSD-3-Clause** (1.506 B `e9d93bc6c671`) | **La única implementación DLMS permisiva completa.** Del EPRI | 41 | **2024-11-13** (estancada) | North America |
| [OSGP/open-smart-grid-platform](https://github.com/OSGP/open-smart-grid-platform) | **Apache-2.0** (10.173 B `a6cba85bc92e`) | Plataforma de smart metering y control de dispositivo: **la vía permisiva para actuar sobre el contador** | 120 | 2026-10-27 | EMEA (NL) |
| [codeforamerica/balance](https://github.com/codeforamerica/balance) | **MIT** (1.083 B `3f6bc4996d62`) | Consulta de saldo de prestación por SMS. **Sustrato de inscripción, nunca apuntado a energía** | 48 | 2020-10-16 | North America |
| [codeforamerica/shiba](https://github.com/codeforamerica/shiba) | **BSD-3-Clause** (1.502 B `5642d7bf96f5`) · **sin título** | *State Hosted Integrated Benefits Application*: motor de solicitud de prestaciones | 14 | 2024-04-17 | North America |
| [GSA-TTS/usagov-benefits-eligibility](https://github.com/GSA-TTS/usagov-benefits-eligibility) | **CC0 1.0 / dominio público** (`docs/LICENSE.md` 1.369 B `832ba2061e56`) · la API dice **nada** | Estimador de elegibilidad a prestaciones de USAGov | 19 | 2024-04-29 | North America |
| [newjersey/dol-eligibility-tool](https://github.com/newjersey/dol-eligibility-tool) | **Apache-2.0** (11.351 B `548366b99551`) | Herramienta de elegibilidad del Dept. de Trabajo de NJ | 7 | 2024-04-23 | North America |
| [NatLabRockies/buildstock-query](https://github.com/NatLabRockies/buildstock-query) | **BSD-3-Clause** (1.523 B `c02828f67504`) | Consulta de ResStock: **el sustrato para cuantificar carga energética del hogar** | 16 | 2026-11-04 | North America |
| [blackwellrd/fuel_poverty_refined](https://github.com/blackwellrd/fuel_poverty_refined) | **BSD-3-Clause** (1.504 B `7a51ceef94a2`) | Riesgo de *fuel poverty* a nivel *output area* cruzando censo 2021 (Inglaterra) | 1 | 2023-09-04 | EMEA (UK) |

### Por qué `NOASSERTION` no es «desconocido pero probablemente vale»

`u9n/dlms-cosem` es **Business Source License 1.1**, que **no es una licencia open source**.
Leído del fichero, no inferido:

- **Licensor**: Palmlund Wahlgren Innovative Technology AB.
- Concesión por defecto: copiar, modificar, redistribuir y **uso NO productivo**.
- *Additional Use Grant*: cualquier *Permitted Purpose* **excepto un «Competing Use»**.
- *Change Date*: **4 años desde la publicación**, y entonces pasa a **Apache-2.0**.

**Para Globant esto es una decisión, no un detalle.** Un estudio que construya producto de
metering para un cliente puede caer en «Competing Use» respecto del propio negocio DLMS del
licenciante. Requiere revisión legal **por engagement**. La etiqueta `NOASSERTION` de la API
no transmite nada de esto: un inventario construido sobre el campo `license.spdx_id` mete una
licencia **no open source** en la lista de «candidatas permisivas».

### Tres ausencias VERDADERAS, probadas en los tres canales

Método del pase anterior aplicado sin atajos (glob a cualquier profundidad + metadatos de
paquete + README con cada hit atribuido). Sólo se declara ausencia si **los tres** están vacíos:

| Repo | glob | metadatos | README | Veredicto | Qué se pierde |
|---|---|---|---|---|---|
| [enjlab/Utility_Disconnections](https://github.com/enjlab/Utility_Disconnections) | ∅ | ∅ | ∅ | **Sin licencia** | El *Utility Disconnection Dashboard* del **Energy Justice Lab**: la mejor serie de desconexiones de EE. UU. |
| [Energy-Equity-Project/eep-lead-updated-2024-est](https://github.com/Energy-Equity-Project/eep-lead-updated-2024-est) | ∅ | ∅ | ∅ | **Sin licencia** | Estimaciones LEAD 2024 de asequibilidad para hogar de renta baja (ACS PUMS 2020-2024) |
| [dutracaue/tarifa-social](https://github.com/dutracaue/tarifa-social) | ∅ | ∅ | ∅ | **Sin licencia** | Verificador de elegibilidad a Tarifa Social (BR) |

> **Consecuencia operativa:** los **dos** conjuntos que cuantifican el problema en
> Norteamérica —quién es desconectado y quién no puede pagar— son **inlicenciables**. Un
> engagement en EE. UU. no puede redistribuirlos; puede citarlos y debe **negociar permiso con
> el custodio académico**. Eso es una tarea de la fase 0, no de la fase 2.

### Y una ausencia FALSA, cazada antes de publicar: el campo legible por máquina ocupado por prosa

`GSA-TTS/usagov-benefits-eligibility` (19 ★, federal de EE. UU.) salió **`-NONE-`** en mi
escalera de 12 nombres en **raíz**. Era falso, y la reparación encontró una **forma de defecto
nueva**:

1. **Escalera en raíz** (código HTTP + tamaño): `-NONE-`. La API de GitHub: **sin licencia**.
2. **Glob a cualquier profundidad**: aparece `docs/LICENSE.md` — **fuera de raíz** (1.369 B
   `832ba2061e56`): dominio público de EE. UU. **+ renuncia mundial CC0 1.0**.
3. **Metadatos de paquete**: `package.json` línea 5 dice literalmente
   `"license": "See license in CONTRIBUTING.md"` — **una instrucción en prosa dentro del campo
   SPDX**, con una **ruta sin cualificar**.
4. El destino del puntero **sí existe y sí dice la verdad**, pero tampoco está en raíz:
   `docs/CONTRIBUTING.md` § *Public domain* confirma CC0 1.0.

**No es la referencia colgante del pase de educación** (allí el destino no existía). Aquí el
destino existe, es correcto y está **un directorio más abajo**; lo que falla es la **ubicación
y el tipo del campo**. Y el **sentido del coste es el inverso del habitual**: el defecto hace
que la concesión **más permisiva que existe** —dominio público— parezca **ninguna concesión**.
Un escáner que confíe en la API o en `package.json` descarta, por falso negativo, la clase de
activo más reutilizable que hay: **código federal estadounidense en dominio público.**

### Confirmación cruzada de una lección del pase de educación, ahora en otra industria

`navariltd/utility-billing` tiene toda su concesión en **`license.txt` EN MINÚSCULAS**
(34.523 B `8486a10c4393`, AGPL-3.0). El pase de educación registró esto en `frappe/education`
como caso aislado. **Se reproduce aquí, en otra industria, en otra app del mismo ecosistema
Frappe/ERPNext ⇒ no es anomalía, es CONVENCIÓN del ecosistema.** Mi escalera incluía el nombre
en minúsculas **precisamente por esa lección** y disparó. El sondeo por URL cruda es
*case-sensitive*: una escalera sólo en MAYÚSCULAS habría declarado «sin licencia» el repo de
facturación de utilities más estrellado de GitHub.

## Plataforma de aplicaciones de distribución: `GridAPPS-D` (añadido en el pase 26, 2026-12-01)

> **La capa que esta KB no sabía nombrar.** El inventario indexaba por **motor** (OpenDSS 96
> menciones, pandapower 64, GridLAB-D 35) y por **modelo de datos** (CIM 394, CGMES 101).
> GridAPPS-D es la **plataforma de aplicaciones** que va entre los dos, y llevaba 25 pases con
> **0 menciones** teniendo 69 repos públicos. Patrocinada por el **DOE Office of Electricity**,
> operada por **Battelle Memorial Institute** (PNNL).

**LEER ANTES DE PROPONER CUALQUIERA DE ESTAS FILAS:** el tronco de la plataforma **no tiene
concesión de licencia** y las aplicaciones sí. Las filas ✅ son permisivas *como algoritmo*;
desplegarlas requiere las filas ❌.

| Repo | Licencia (byte-read, rama real) | ★ | f | push | Rol | Entregable |
|---|---|---|---|---|---|---|
| [`GRIDAPPSD/Powergrid-Models`](https://github.com/GRIDAPPSD/Powergrid-Models) | ❌ **sin archivo** (9 nombres × 4 ramas; rama `develop`) | 61 | 31 | 2026-11-08 | **Interfaces CIM ↔ GridLAB-D y OpenDSS**; modelos de prueba IEEE | ❌ README afirma copyright Battelle 2017-2024 **sin conceder permiso** |
| [`GRIDAPPSD/CIMHub`](https://github.com/GRIDAPPSD/CIMHub) | ⚠️ **INDETERMINADA** (API `NOASSERTION`; no ubicada en 4 nombres × 3 ramas; ≥10 ramas; `/license` → 403) | 34 | 14 | 2026-03-26 | Traductor/almacén CIM | ⚠️ **no proponer sin lectura legal** |
| [`GRIDAPPSD/GOSS-GridAPPS-D`](https://github.com/GRIDAPPSD/GOSS-GridAPPS-D) | ❌ **sin archivo** | 20 | 30 | 2026-09-28 | **Núcleo de la plataforma** (bus GOSS) | ❌ |
| [`GRIDAPPSD/gridappsd-docker`](https://github.com/GRIDAPPSD/gridappsd-docker) | ❌ **sin archivo** | 13 | 17 | 2026-09-28 | Runtime de despliegue | ❌ |
| [`GRIDAPPSD/gridappsd-python`](https://github.com/GRIDAPPSD/gridappsd-python) | ❌ **sin archivo** | 6 | 6 | 2026-09-28 | Conector Python | ❌ |
| [`GRIDAPPSD/gridappsd-viz`](https://github.com/GRIDAPPSD/gridappsd-viz) | ❌ **sin archivo** | 8 | 7 | 2026-02-19 | Visor de topología | ❌ |
| [`GRIDAPPSD/distopf`](https://github.com/GRIDAPPSD/distopf) | ✅ **MIT** (1.084 B `589024ca22bb`, Battelle 2025) | 5 | 2 | 2026-11-24 | OPF de distribución | ✅ algoritmo |
| [`GRIDAPPSD/pyvvo`](https://github.com/GRIDAPPSD/pyvvo) | ✅ **BSD-2-Clause** (1.314 B `b7e1dda5a4f9`, *2018, GridAPPS-D*) | 4 | 8 | 2021-10-13 | Optimización volt-VAR data-driven | ✅ algoritmo |
| [`GRIDAPPSD/gridappsd-state-estimator`](https://github.com/GRIDAPPSD/gridappsd-state-estimator) | ✅ **BSD-2-Clause** (1.314 B `b7e1dda5a4f9` — **byte-idéntico a `pyvvo`**) | 2 | 7 | 2026-08-20 | Estimador de estado | ✅ algoritmo |
| [`GRIDAPPSD/topology-processor`](https://github.com/GRIDAPPSD/topology-processor) | ✅ **BSD-3-Clause** (1.493 B `7dc96fd485ab`, Battelle 2023) | 1 | 3 | 2026-07-18 | Procesador de topología (estado de conectividad) | ✅ |
| [`GRIDAPPSD/distributed-energy-coordinator`](https://github.com/GRIDAPPSD/distributed-energy-coordinator) | ✅ **BSD-2-Clause** (1.319 B `66133c280a75`, *2021, GridAPPS-D*) | 2 | 0 | 2024-05-21 | Coordinador de DER | ✅ |
| [`GRIDAPPSD/gridappsd-training`](https://github.com/GRIDAPPSD/gridappsd-training) | ✅ **BSD-2-Clause** (1.319 B `66133c280a75` — **byte-idéntico al anterior**) | 4 | 2 | 2026-07-18 | Material de formación | ✅ |
| [`GRIDAPPSD/gridappsd-2030_5`](https://github.com/GRIDAPPSD/gridappsd-2030_5) | ✅ **Apache-2.0** (11.356 B `43070e2d4e53`) | 2 | 3 | 2025-12-10 | Servidor IEEE 2030.5 (SEP2) | ✅ |
| [`GRIDAPPSD/ieee-2030_5-server-go`](https://github.com/GRIDAPPSD/ieee-2030_5-server-go) | ✅ **permisiva propia de Battelle** (3.049 B `8f3be61e0a8f`) — **sin SPDX ID** | 1 | 1 | **2026-12-01** | IEEE 2030.5 en Go: servidor + simulador de inversor | ✅ con reserva: ver nota |
| [`GRIDAPPSD/ieee-2030_5-core-go`](https://github.com/GRIDAPPSD/ieee-2030_5-core-go) | ✅ misma (3.049 B `8f3be61e0a8f`, byte-idéntica) | 1 | 2 | 2026-11-13 | Núcleo Go de 2030.5 | ✅ con reserva |

> **Nota sobre la licencia propia de Battelle (filas Go).** Abre con *«All rights reserved»* y
> **concede**: redistribución y uso en fuente y binario, con o sin modificación, más
> «use, copy, modify, merge, publish, distribute, sublicense, and/or sell». Equivale a BSD-2 más
> una **restricción de uso del nombre Battelle**. Es **permisiva y entregable**, pero
> **no tiene identificador SPDX**: un escáner de licencias en el CI de un cliente la marcará
> como *unknown* y el `NOASSERTION` de la API de GitHub lo confirma. **Presupuestar una
> excepción manual en la revisión legal del cliente, no una discusión técnica.**

### Dos textos BSD-2 distintos dentro de **una** organización

`b7e1dda5a4f9` (1.314 B, *Copyright (c) 2018, GridAPPS-D*) y `66133c280a75` (1.319 B,
*Copyright (c) 2021, GridAPPS-D*) son **ambos BSD-2-Clause**, ambos de la misma organización,
y difieren en **5 bytes** (el año). Cada uno cubre dos repos de forma byte-idéntica.
⇒ Refuerza el control de la flota: **ni la etiqueta ni el tamaño en bytes identifican una
concesión**; sólo el par (hash, titular).

## Restauración y fiabilidad de distribución (añadido en el pase 26, 2026-12-01)

> El campo **`FLISR` tiene 20 repos en todo GitHub** y es el único 100 % on-topic del plano.
> Mediana de estrellas: **0**. Es un campo **vivo pero inmaduro**: 4 de los 20 empujados en
> noviembre-diciembre de 2026, y **sólo visibles con `sort=updated`**.

| Repo | Licencia (byte-read) | ★ | push | Rol |
|---|---|---|---|---|
| [`PVKonovalov/flisr`](https://github.com/PVKonovalov/flisr) | **MIT** (1.071 B `94a65b72fd82`) | 4 | 2026-06-09 | Servicio FLISR; el más maduro del campo |
| [`adamslab-ub/Real-Time-Outage-Management-Active-DNR-GRL`](https://github.com/adamslab-ub/Real-Time-Outage-Management-Active-DNR-GRL) | **MIT** (1.065 B `a54b678f298f`, ADAMS Lab 2023) | 29 | 2024-05-14 | Reconfiguración dinámica en tiempo real con RL de grafos |
| [`sandialabs/snl-progress`](https://github.com/sandialabs/snl-progress) | **BSD-3 de NTESS** (1.644 B `0c29a2ba19e5`) | 24 | 2026-09-25 | Fiabilidad probabilística con almacenamiento (ProGRESS) |
| [`chenyi6758-source/flisr`](https://github.com/chenyi6758-source/flisr) | **BSD-3-Clause** (1.520 B `2537a1ebce8d`) | 0 | 2026-11-19 | FLISR sobre pandapower |
| [`chau1912550/self-healing-feeder`](https://github.com/chau1912550/self-healing-feeder) | **MIT** (1.067 B `563074e22bbd`) | 0 | **2026-12-01** | ML de localización de falla + restauración, IEEE 123-bus |
| [`kylejones200/outage-prediction-…`](https://github.com/kylejones200/outage-prediction-and-reliability-analytics-storm-driven-outage-risk-prediction-and-long-term) | **MIT** (1.066 B `d46385467896`) | 0 | 2026-11-28 | Riesgo de interrupción por tormenta |
| [`Top-Dog/SAIDI-SAIFI-Calculator`](https://github.com/Top-Dog/SAIDI-SAIFI-Calculator) | ❌ **sin archivo** | 3 | 2018-03-05 | **El único repo que nombra el indicador**; lee de un *Outage Recording System*. Sin licencia desde 2018. |

**Inlicenciables del plano (no proponer):** [`Connor090/flisr-sim`](https://github.com/Connor090/flisr-sim),
[`khalidwkhamis/trust-aware-distribution-restoration`](https://github.com/khalidwkhamis/trust-aware-distribution-restoration),
[`psahithireddy/storm-outage-dispatch`](https://github.com/psahithireddy/storm-outage-dispatch) (tormenta + despacho de cuadrillas),
[`Zecao/FLISRwithJADE`](https://github.com/Zecao/FLISRwithJADE) (multi-agente **pre-LLM**, 2018),
[`omparkash-unipf/Flisr_Communication_Assessment`](https://github.com/omparkash-unipf/Flisr_Communication_Assessment),
[`kaamilstudiesig/gridmind`](https://github.com/kaamilstudiesig/gridmind) — todos **sin archivo de licencia** en 9 nombres × 4 ramas.
Y **prohibido explícitamente**: [`guddijon/MSc-Thesis-Veitur-FLISR-supplement`](https://github.com/guddijon/MSc-Thesis-Veitur-FLISR-supplement)
(858 B `e46206f05b21`) — *«© 2027 … All rights reserved»*, datos de **Veitur Utilities**, código
*«strictly for academic peer-review … may not be … used for commercial purposes»*.

### El cero del vocabulario regulatorio

| Consulta | `total_count` |
|---|---|
| `IEEE 1366 major event day` | **0** |
| `CML customer minutes lost DNO` | **0** |
| `ANEEL DEC FEC continuidade` | **0** |
| `DISCOM outage SAIFI india` | **0** |
| `expurgo interrupcao` | **0** |
| `reliability evaluation distribution network Monte Carlo` | **0** |
| `vegetation management utility powerline` | **0** |

**Hueco declarado, no cobertura:** la ingeniería de la restauración tiene 20 repos permisivos;
**la aritmética regulatoria del indicador —la que se factura— tiene cero en las cuatro
regiones.**

## Planta de proceso: termofísica, cinética y flowsheet (añadido en el pase 24, 2026-11-30)

**El núcleo permisivo del downstream.** Licencia leída en bytes en las 15 filas; `NOASSERTION` de
la API resuelto leyendo el archivo, y en los tres casos resultó **permisiva**. La columna «Región
origen» sólo afirma lo que está **documentado en el artefacto** (bytes del LICENSE, dominio del
propio README o identidad de la organización dueña); donde no hay evidencia dice **no declarada**,
según T104 — no se infiere del nombre del autor.

| Repo | Licencia | Descripción | Stars | Forks | Último push | Región origen |
|------|----------|-------------|-------|-------|-------------|---------------|
| https://github.com/CoolProp/CoolProp | MIT (1.103 B) | Propiedades termofísicas de fluidos puros y mezclas, C++ con bindings a ~20 lenguajes. La referencia de facto cuando no se quiere pagar una tabla de vapor | 1134 | 401 | 2026-11-30 | No declarada en el artefacto |
| https://github.com/Cantera/cantera | BSD-3-Clause (**`License.txt`**, 1.796 B, copyright **California Institute of Technology**) | Cinética química, termodinámica y transporte. El motor de reacción del plano | 894 | 446 | 2026-11-25 | North America (Caltech, por bytes del LICENSE) |
| https://github.com/CalebBell/thermo | MIT (1.122 B) | Termodinámica y equilibrio de fases (ChEDL). Flash PT/PH/PS, VLE/LLE, >20.000 componentes | 804 | 149 | 2026-07-13 | No declarada |
| https://github.com/CalebBell/fluids | MIT (1.090 B) | Mecánica de fluidos: pérdida de carga, accesorios, bombas, medidores, dos fases (ChEDL) | 472 | 105 | 2026-11-17 | No declarada |
| https://github.com/CalebBell/chemicals | MIT (1.127 B) | Banco de datos de propiedades de componentes puros (ChEDL). **No lo devuelve el texto libre**: `CalebBell chemicals` da `total=0` | 320 | 64 | 2026-08-03 | No declarada |
| https://github.com/CalebBell/ht | MIT (1.085 B) | Transferencia de calor: intercambiadores, convección, ebullición, condensación (ChEDL) | 266 | 54 | 2025-12-07 | No declarada |
| https://github.com/IDAES/idaes-pse | **BSD-3-Clause** (`LICENSE.md`, 2.877 B; la API dice `NOASSERTION` por el preámbulo institucional) | Framework de ingeniería de sistemas de proceso del DOE: flowsheet, propiedades y **optimización** sobre Pyomo. La pieza que convierte librerías de física en un problema optimizable | 363 | 323 | 2026-11-12 | North America (UC/LBNL, Sandia, CMU, WVU, U.S. DOE — nombrados en el LICENSE) |
| https://github.com/equinor/neqsim | Apache-2.0 (11.336 B) | Comportamiento de fluidos, equilibrio de fases y procesos de **gas natural**, en Java. De la operadora noruega | 177 | 81 | 2026-11-30 | EMEA (Equinor, Noruega) |
| https://github.com/equinor/neqsim-python | Apache-2.0 (11.357 B) | Binding Python de NeqSim: el que se usa en un pipeline de datos | 117 | 29 | 2026-11-28 | EMEA (Equinor, Noruega) |
| https://github.com/equinor/neqsim-matlab | Apache-2.0 | Binding MATLAB de NeqSim | 10 | 2 | 2026-11-26 | EMEA (Equinor, Noruega) |
| https://github.com/EvenSol/NeqSim-Colab | Apache-2.0 | Cuadernos Colab de uso de NeqSim: la vía más rápida para evaluar el motor sin instalar nada | 34 | 9 | 2026-11-29 | No declarada |
| https://github.com/BioSTEAMDevelopmentGroup/biosteam | **NCSA** (University of Illinois/NCSA, 3.355 B; la API dice `NOASSERTION`) | Simulación de biorrefinerías **y análisis tecno-económico** en el mismo paquete. **Familia de licencia nueva para esta KB** | 282 | 71 | 2026-11-30 | North America (University of Illinois, por bytes del LICENSE) |
| https://github.com/ReactionMechanismGenerator/RMG-Py | MIT (`LICENSE.txt`, 1.164 B; la API dice `NOASSERTION` por la línea de copyright multi-autor) | Generación automática de mecanismos de reacción. ⚠️ Su LICENSE contiene `whgreen@mit.edu`: **ahí «MIT» es la universidad**, no la licencia — que además sí es MIT, por el cuerpo | 549 | 267 | 2026-11-22 | North America (correo institucional en el LICENSE) |
| https://github.com/oemof/tespy | MIT (1.088 B) | Sistemas térmicos de ingeniería en Python: ciclos, intercambiadores, turbomaquinaria. **`oemof` ya estaba inventariado (96 menciones) y `tespy` sólo parcialmente (14)** | 441 | 152 | 2026-11-30 | EMEA (consorcio oemof) |
| https://github.com/cselab/aphros | MIT (1.067 B, **copyright ETH Zurich**) | Solver de volúmenes finitos para flujo multifásico incompresible con tensión superficial | 466 | 52 | 2026-10-26 | EMEA (ETH Zúrich, por bytes del LICENSE) |

**Cómo se arma esto** (detalle en `compose/patterns.md`, Receta 80): `CoolProp` + `thermo` +
`chemicals` + `fluids` + `ht` dan las propiedades; `Cantera` la cinética; `IDAES` sobre `Pyomo`
convierte el conjunto en un flowsheet optimizable; `NeqSim` sustituye a la capa de propiedades
cuando el fluido es **gas natural**. **Las cinco licencias de esa ruta son MIT, BSD-3 o Apache-2.0:
la cadena entera se puede distribuir.**


## Núcleo de modelado y análisis de redes

| Repo | Licencia | Descripción | Stars | Forks | Último push | Región origen |
|------|----------|-------------|-------|-------|-------------|---------------|
| [PyPSA/PyPSA](https://github.com/PyPSA/PyPSA) | MIT | Python for Power System Analysis: el estándar de facto para modelado y optimización de sistemas eléctricos | 2248 | 743 | 2026-11-19 | EMEA |
| [pvlib/pvlib-python](https://github.com/pvlib/pvlib-python) | BSD-3-Clause | Modelado de performance de sistemas fotovoltaicos; base de casi todo forecasting solar serio | 1730 | 1276 | 2026-11-19 | North America |
| [NatLabRockies/EnergyPlus](https://github.com/NatLabRockies/EnergyPlus) | BSD-3 + cláusula de marca (ver nota) | Simulación energética de edificio completo; motor de referencia del DOE | 1623 | — | 2026-11-19 | North America |
| [e2nIEE/pandapower](https://github.com/e2nIEE/pandapower) | BSD-3-Clause | Modelado y análisis de redes (AC/DC OPF) sobre PYPOWER + pandas | 1331 | 639 | 2026-11-19 | EMEA |
| [SanPen/VeraGrid](https://github.com/SanPen/VeraGrid) | MPL-2.0 | Software multiplataforma de sistemas de potencia con interfaz gráfica | 644 | 150 | 2026-11-16 | EMEA |
| [Sienna-Platform/PowerSystems.jl](https://github.com/Sienna-Platform/PowerSystems.jl) | BSD-3-Clause | Estructuras de datos en Julia para análisis de sistemas de potencia | 373 | 107 | 2026-11-18 | North America |
| [PowerGridModel/power-grid-model](https://github.com/PowerGridModel/power-grid-model) | MPL-2.0 | Librería Python/C++ de análisis de redes de distribución (Alliander, LF Energy) | 262 | 86 | 2026-11-19 | EMEA |
| [powsybl/powsybl-core](https://github.com/powsybl/powsybl-core) | MPL-2.0 | Framework para construir software de sistemas de potencia (RTE Francia, LF Energy) | 196 | 85 | 2026-11-19 | EMEA |
| [sogno-platform/dpsim](https://github.com/sogno-platform/dpsim) | MPL-2.0 | Simulador de red en tiempo real: powerflow, phasors dinámicos y EMT (RWTH Aachen) | 145 | 96 | 2026-11-19 | EMEA |

## Forecasting y recurso renovable

| Repo | Licencia | Descripción | Stars | Forks | Último push | Región origen |
|------|----------|-------------|-------|-------|-------------|---------------|
| [Nixtla/statsforecast](https://github.com/Nixtla/statsforecast) | Apache-2.0 | Forecasting estadístico y econométrico de alta velocidad; baseline obligatorio antes de meter deep learning en load forecasting | 4980 | 437 | 2026-11-19 | Global |
| [Green-Software-Foundation/carbon-aware-sdk](https://github.com/Green-Software-Foundation/carbon-aware-sdk) | MIT | SDK para desplazar cómputo según intensidad de carbono de la red | 600 | 112 | 2026-11-04 | Global |
| [PyPSA/atlite](https://github.com/PyPSA/atlite) | MIT | Cálculo de potenciales renovables y series temporales a partir de datos meteorológicos | 412 | 134 | 2026-11-19 | EMEA |
| [OpenSTEF/openstef](https://github.com/OpenSTEF/openstef) | **MPL-2.0** | Pipeline de forecasting energético de corto plazo en producción (LF Energy; origen Alliander + RTE) | 183 | 67 | 2026-11-19 | EMEA |

## Planificación y expansión de capacidad

Categoría ausente en pases anteriores de esta KB. Es la base de cualquier estudio de transición
energética, mix de generación o plan de expansión de red que un cliente encargue:

| Repo | Licencia | Descripción | Stars | Forks | Último push | Región origen |
|------|----------|-------------|-------|-------|-------------|---------------|
| [oemof/oemof-solph](https://github.com/oemof/oemof-solph) | **MIT** (SPDX en `pyproject.toml`) | Generador de modelos LP/MILP de sistemas energéticos; núcleo del ecosistema oemof | 430 | 158 | 2026-11-19 | EMEA |
| [pypsa-meets-earth/pypsa-earth](https://github.com/pypsa-meets-earth/pypsa-earth) | ⚠️ **AGPL-3.0-or-later** (SPDX en `README`) | **PyPSA-Earth**: modelo de sistema energético para cualquier país del mundo. El único con cobertura LATAM/APAC de fábrica | 384 | 383 | 2026-11-16 | Global |
| [calliope-project/calliope](https://github.com/calliope-project/calliope) | Apache-2.0 | Framework multi-escala de modelado de sistemas energéticos | 380 | 117 | 2026-10-20 | EMEA |
| [PowerGenome/PowerGenome](https://github.com/PowerGenome/PowerGenome) | MIT | Construye los inputs de modelos de sistemas de potencia (foco EE. UU.): la parte tediosa y reutilizable | 235 | 78 | 2026-11-19 | North America |
| [etsap-TIMES/TIMES_model](https://github.com/etsap-TIMES/TIMES_model) | GPL-3.0 | TIMES (MARKAL-EFOM) del ETSAP/IEA: modelo bottom-up energía-ambiente usado por ministerios | 151 | 56 | 2026-11-05 | Global |
| [TemoaProject/temoa](https://github.com/TemoaProject/temoa) | MIT | Tools for Energy Model Optimization and Analysis | 116 | 77 | 2026-11-19 | North America |
| [rebase-energy/energydatamodel](https://github.com/rebase-energy/energydatamodel) | MIT | Sistemas energéticos como data classes de Python: modelo de dominio reutilizable entre proyectos | 99 | 10 | 2026-08-28 | EMEA |

**Decisión de licencia de esta categoría**: `PyPSA` (núcleo) es MIT, pero sus dos modelos derivados
más citados **no son usables tal cual** — `pypsa-eur` **sin licencia declarada** y `pypsa-earth`
**AGPL-3.0-or-later**. Para un estudio entregado como servicio, la ruta permisiva es `calliope`
(Apache-2.0), `oemof-solph` (MIT) o `temoa` (MIT), **con el coste de construir los datos del país**.
Ese coste de datos es el presupuesto real del proyecto, no la licencia.

## Operación y mantenimiento de activos renovables

| Repo | Licencia | Descripción | Stars | Forks | Último push | Región origen |
|------|----------|-------------|-------|-------|-------------|---------------|
| [NatLabRockies/OpenOA](https://github.com/NatLabRockies/OpenOA) | BSD-3-Clause | Framework de **operational assessment** de parques eólicos: AEP, pérdidas, disponibilidad, incertidumbre | 259 | 113 | 2026-11-19 | North America |
| [sltzgs/OpenWindSCADA](https://github.com/sltzgs/OpenWindSCADA) | GPL-3.0 | Lista curada de **datasets abiertos** de SCADA de aerogeneradores + código asociado | 259 | 48 | 2026-11-19 | EMEA |
| [NatLabRockies/rdtools](https://github.com/NatLabRockies/rdtools) | MIT | Degradación y suciedad en plantas PV: tasa de pérdida de performance sobre serie temporal real | 190 | 84 | 2026-10-20 | North America |
| [pvlib/pvanalytics](https://github.com/pvlib/pvanalytics) | MIT | Control de calidad y etiquetado de datos de plantas PV: el paso previo a cualquier modelo | 145 | 44 | 2026-07-08 | North America |

**Lección de vocabulario** (vale para el próximo pase): este dominio **no** se llama "mantenimiento
predictivo" —ése es término de vendor— sino **operational assessment**, **performance loss** y
**degradation**. Buscar por el término de vendor devuelve cero; buscar por el término del dominio, o
por organización (`NatLabRockies`, `pvlib`), devuelve cuatro repos mantenidos.

## Redes de distribución y multi-energía

| Repo | Licencia | Descripción | Stars | Forks | Último push | Región origen |
|------|----------|-------------|-------|-------|-------------|---------------|
| [e2nIEE/pandapipes](https://github.com/e2nIEE/pandapipes) | **BSD-3-Clause** (Fraunhofer IEE) | Flujo en tuberías para **gas, hidrógeno y calor**: el complemento de `pandapower` para acoplamiento sectorial | 247 | 91 | 2026-11-17 | EMEA |
| [gridlab-d/gridlab-d](https://github.com/gridlab-d/gridlab-d) | ⚠️ **licencia propia Battelle v5.3** (no OSI) | Simulador de distribución del DOE/PNNL: acopla red, edificios, mercados y DER en un solo motor | 221 | 136 | 2026-10-29 | North America |
| [dss-extensions/OpenDSSDirect.py](https://github.com/dss-extensions/OpenDSSDirect.py) | **BSD-3 + derechos del gobierno de EE. UU.** | Interfaz Python directa al motor de distribución OpenDSS (EPRI) | 119 | 25 | 2026-02-26 | Global |
| [dss-extensions/DSS-Python](https://github.com/dss-extensions/DSS-Python) | BSD-3-Clause | Bindings nativos de Python de una implementación alternativa de OpenDSS | 80 | 8 | 2026-02-26 | Global |
| [dss-extensions/dss_capi](https://github.com/dss-extensions/dss_capi) | BSD-3-Clause | Librería C-API multiplataforma de OpenDSS: el nivel al que se integra desde otro lenguaje | 42 | 20 | 2026-07-28 | Global |

## Mercados eléctricos

| Repo | Licencia | Descripción | Stars | Forks | Último push | Región origen |
|------|----------|-------------|-------|-------|-------------|---------------|
| [assume-framework/assume](https://github.com/assume-framework/assume) | MIT | **ASSUME**: simulación basada en agentes de la evolución de mercados eléctricos (Fraunhofer IEE / INATECH / TU Dresden) | 128 | 53 | 2026-11-19 | EMEA |

## Upstream de petróleo y gas (subsector nuevo en esta KB)

"Energy" no es sólo red eléctrica, y el upstream tiene ecosistema propio, activo y **enteramente
GPL-3.0**:

| Repo | Licencia | Descripción | Stars | Forks | Último push | Región origen |
|------|----------|-------------|-------|-------|-------------|---------------|
| [OPM/opm-simulators](https://github.com/OPM/opm-simulators) | **GPL-3.0** | **OPM Flow**: el simulador de yacimientos de referencia en open source (Open Porous Media) | 182 | 163 | 2026-11-18 | EMEA |
| [equinor/ert](https://github.com/equinor/ert) | **GPL-3.0** | **ERT**: ensembles de modelos dinámicos de yacimiento y asimilación de datos (Equinor, Noruega) | 167 | 154 | 2026-11-19 | EMEA |
| [equinor/webviz-subsurface](https://github.com/equinor/webviz-subsurface) | **GPL-3.0** | Visualización de datos de subsuelo sobre `webviz-config` | 62 | 62 | 2026-11-19 | EMEA |

**No se encontró ningún repo upstream permisivo con tracción.** Para un engagement de O&G el límite
de proceso (ejecutar el simulador aparte y hablarle por API/archivos) no es buena práctica: es la
condición para que el entregable del cliente pueda ser propietario.

## Datos de mercado de origen institucional (LATAM)

| Repo | Licencia | Descripción | Stars | Forks | Último push | Región origen |
|------|----------|-------------|-------|-------|-------------|---------------|
| [EquipoAnaliticaXM/API_XM](https://github.com/EquipoAnaliticaXM/API_XM) | **MIT** — `Copyright (c) 2020 XM S.A. E.S.P.` | Cliente de la API de datos del mercado eléctrico colombiano (generación, demanda, precios, emisiones), publicado por el **operador del sistema** | 75 | 38 | 2026-11-10 | **LATAM** |

Equivalente funcional de lo que `hass-entso-e` (Apache-2.0, 280 ★) es para Europa, pero publicado
por la institución misma. Es el **sustrato de datos** sobre el que se puede construir un agente de
mercado para Colombia sin negociar acceso.

**34 repos fundacionales reales** (13 del primer pase + 21 añadidos en el segundo);
**63 tras los pases tercero y cuarto** (ver secciones fechadas más abajo).

## Activos físicos: baterías, eólica, solar y nuclear (categoría añadida en el tercer pase del 2026-11-20)

Hasta este pase la KB modelaba **la red** y no **el activo**. Son dos preguntas distintas: una es
cómo fluye la potencia por el sistema, otra es qué ocurre dentro de la batería, la turbina o el
reactor. Todo lo de esta sección es permisivo salvo donde se indica.

### Baterías y almacenamiento

| Repo | Licencia | Para qué sirve | Stars | Forks | Último push | Región origen |
|------|----------|----------------|-------|-------|-------------|---------------|
| [pybamm-team/PyBaMM](https://github.com/pybamm-team/PyBaMM) | **BSD-3-Clause** | Modelos de batería basados en física (DFN, SPM, SPMe). Estándar de facto; respaldo de The Faraday Institution. **845 forks** — el repo con más derivación de toda esta KB | 1737 | 845 | 2026-11-19 | EMEA |
| [pybamm-team/liionpack](https://github.com/pybamm-team/liionpack) | MIT | Del modelo de celda al **pack** completo (serie/paralelo), sobre PyBaMM | 120 | 39 | 2026-11-16 | EMEA |

Punto de entrada obligado para degradación, garantía de capacidad, dimensionamiento de BESS y
second-life. Nada de eso se responde con un modelo de flujo de potencia.

### Eólica

| Repo | Licencia | Para qué sirve | Stars | Forks | Último push | Región origen |
|------|----------|----------------|-------|-------|-------------|---------------|
| [OpenFAST/openfast](https://github.com/OpenFAST/openfast) | **Apache-2.0** | Simulación aeroelástica de turbina completa y de parque (FAST.Farm). Laboratorio nacional de EE. UU. (NLR, ex-NREL) | 991 | 552 | 2026-11-20 | North America |
| [NatLabRockies/floris](https://github.com/NatLabRockies/floris) | BSD-3-Clause | Modelo de estela orientado a control: wake steering y optimización de layout | 302 | 190 | 2026-11-18 | North America |
| [wind-python/windpowerlib](https://github.com/wind-python/windpowerlib) | MIT | Curva de potencia y salida de turbinas/parques. ⚠️ sin mantenimiento desde **2024-02-20** | 397 | 113 | 2024-02-20 | EMEA |

⚠️ `DTUWindEnergy/PyWake` **no se recomienda desde aquí**: lo que hay en GitHub es un espejo del
GitLab de DTU, con licencia `null` y último push 2024-11-25. El proyecto vivo no está en GitHub.

### Solar, recurso renovable y tecno-economía

| Repo | Licencia | Para qué sirve | Stars | Forks | Último push | Región origen |
|------|----------|----------------|-------|-------|-------------|---------------|
| [NatLabRockies/SAM](https://github.com/NatLabRockies/SAM) | BSD-3-Clause | **System Advisor Model**: modelo tecno-económico de referencia (FV, CSP, eólica, geotermia, almacenamiento). Responde si un proyecto cierra financieramente | 498 | 221 | 2026-11-19 | North America |
| [NatLabRockies/ssc](https://github.com/NatLabRockies/ssc) | BSD-3-Clause | Motor de cálculo de SAM, embebible como librería sin GUI | 96 | 119 | 2026-11-19 | North America |
| [NatLabRockies/reV](https://github.com/NatLabRockies/reV) | BSD-3-Clause | Potencial técnico geoespacial a escala de país: dónde cabe y cuánto produce | 144 | 63 | 2026-10-01 | North America |
| [NatLabRockies/sup3r](https://github.com/NatLabRockies/sup3r) | BSD-3-Clause | **GAN de super-resolución** de datos de recurso: sube resolución espacio-temporal de reanálisis climático | 144 | 33 | 2026-11-18 | North America |

### Nuclear (subsector nuevo, traído por la demanda de datacenter)

| Repo | Licencia | Para qué sirve | Stars | Forks | Último push | Región origen |
|------|----------|----------------|-------|-------|-------------|---------------|
| [openmc-dev/openmc](https://github.com/openmc-dev/openmc) | **MIT** (resuelta en `LICENSE` crudo; la API dice `NOASSERTION`) | Transporte de neutrones Monte Carlo. Copyright MIT + UChicago Argonne. Base abierta para análisis de núcleo y SMR | 1147 | 704 | 2026-11-19 | North America |
| [idaholab/moose](https://github.com/idaholab/moose) | ⚠️ **LGPL-2.1** | Multifísica de elementos finitos (Idaho National Laboratory). Copyleft débil: enlazable, **no permisivo** | 2409 | 1282 | 2026-11-19 | North America |

## Respuesta de demanda: el protocolo que faltaba

| Repo | Licencia | Para qué sirve | Stars | Forks | Último push | Región origen |
|------|----------|----------------|-------|-------|-------------|---------------|
| [OpenLEADR/openleadr-python](https://github.com/OpenLEADR/openleadr-python) | **Apache-2.0** | Implementación de **OpenADR 2.0b**: la señalización estándar de respuesta de demanda entre la utility y el recurso flexible | 161 | 67 | 2026-11-16 | North America |

La KB ya tenía con qué **simular** DR (`CityLearn`), con qué **ejecutar** en el borde (`VOLTTRON`) y
con qué **controlar** carga de EV (`evcc`). Faltaba la pieza que **habla el protocolo con la
utility**. Sin ella, un piloto de flexibilidad no se integra con el programa del operador.

## Planificación: añadidos del tercer pase

| Repo | Licencia | Para qué sirve | Stars | Forks | Último push | Región origen |
|------|----------|----------------|-------|-------|-------------|---------------|
| [PyPSA/pypsa-usa](https://github.com/PyPSA/pypsa-usa) | MIT | Modelo del sistema eléctrico de EE. UU. sobre PyPSA, con datos abiertos | 153 | — | 2026-11-20 | North America |
| [OSeMOSYS/OSeMOSYS](https://github.com/OSeMOSYS/OSeMOSYS) | Apache-2.0 | Planificación de largo plazo usada por agencias y ministerios en planes nacionales | 196 | 123 | 2025-10-22 | EMEA |
| [switch-model/switch](https://github.com/switch-model/switch) | **Apache-2.0** (resuelta en `LICENSE` crudo) | Planificación de sistemas de alta penetración renovable | 158 | 95 | 2025-07-07 | North America |
| [GenXProject/GenX.jl](https://github.com/GenXProject/GenX.jl) | ⚠️ **GPL-2.0** | Expansión de capacidad (Princeton). Muy citado y **no permisivo** | 370 | — | 2026-10-15 | North America |

`OSeMOSYS` importa especialmente fuera de Europa: es el modelo con el que varios ministerios de
LATAM y África han construido planes nacionales, lo que lo vuelve una credencial de conversación
con reguladores, no sólo una herramienta.

## Sincrofasores y calidad de medida: la categoría MIT que faltaba (cuarto pase, 2026-11-20)

Esta KB tenía modelado de red (PyPSA, pandapower, power-grid-model) y protocolos de campo
(libiec61850), pero nada de la capa que en una utility real alimenta la detección de eventos:
**PMU / sincrofasores**. Es además, y esto es inusual en el sector eléctrico, **MIT**.

| Repo | Licencia | Descripción | Stars | Forks | Último push | Región origen |
|------|----------|-------------|-------|-------|-------------|---------------|
| [GridProtectionAlliance/gsf](https://github.com/GridProtectionAlliance/gsf) | **MIT** | *Grid Solutions Framework*: biblioteca base de la Grid Protection Alliance para aplicaciones de red (series temporales, adaptadores, transporte) | 179 | 76 | 2026-11-13 | North America |
| [GridProtectionAlliance/openPDC](https://github.com/GridProtectionAlliance/openPDC) | **MIT** | *Phasor Data Concentrator* open source: ingesta, concentra y encamina flujos de sincrofasores en tiempo real (IEEE C37.118) | 159 | 67 | 2026-11-15 | North America |

**Por qué cambia una propuesta**: el argumento habitual es que la observabilidad de red de alta
resolución obliga a producto propietario (OSI PI, e-terra). `openPDC` es un PDC de producción con
licencia MIT y 67 forks. Permite ofrecer analítica de eventos sobre datos de PMU **sin** licencia de
plataforma y sin contaminar el código del cliente. Es el complemento aguas arriba de todo lo demás
en esta página: los modelos predicen, el PDC mide.

## Medición y verificación de ahorros: el repo que hace facturable la eficiencia

| Repo | Licencia | Descripción | Stars | Forks | Último push | Región origen |
|------|----------|-------------|-------|-------|-------------|---------------|
| [opendsm/opendsm](https://github.com/opendsm/opendsm) | **Apache-2.0** | Métodos **estándar** de cálculo de consumo energético normalizado (NMEC) y ahorro medido. Linaje OpenEEmeter/CalTRACK; creado 2016 | 244 | 76 | 2026-11-14 | North America |
| [FlexMeasures/flexmeasures](https://github.com/FlexMeasures/flexmeasures) | **Apache-2.0** | Motor de optimización energética listo para empresa: *scheduling* y forecasting de flexibilidad (baterías, carga de EV, bombas de calor). Proyecto LF Energy; creado 2020, 248 issues abiertas = comunidad viva | 217 | 66 | 2026-11-19 | EMEA |

**`opendsm` es la pieza con más valor comercial directo de este pase.** Un proyecto de eficiencia o
de respuesta de demanda sólo se cobra si el ahorro se puede **demostrar** con un método que el
regulador o el cliente acepten. `opendsm` implementa precisamente esos métodos, con Apache-2.0 y
diez años de historia. Sin esa capa, un piloto de optimización con IA produce un número que nadie
firma. Con ella, produce una factura.

**`FlexMeasures`** es el par operativo: decide *cuándo* mover la carga; `opendsm` certifica *cuánto*
se ahorró. Ambas Apache-2.0, ambas empotrables en un entregable cerrado.

## Simulación de protocolo sin hardware: cómo arrancar un piloto sin subestación

El bloqueo más frecuente de un piloto energético no es el modelo: es que no hay acceso al equipo. La
KB tenía librerías *cliente* de protocolo; faltaban los **simuladores de la contraparte**.

| Repo | Licencia | Descripción | Stars | Forks | Último push | Región origen |
|------|----------|-------------|-------|-------|-------------|---------------|
| [suoten/ProtoForge](https://github.com/suoten/ProtoForge) | **MIT** | Simulador **sin hardware** de 28 protocolos industriales (Modbus TCP, S7, OPC UA, BACnet, MQTT…). Permite probar SCADA/HMI contra equipo virtual. Creado 2026-04-24 | 325 | 100 | 2026-11-19 | Global |
| [Fraunhofer-FIT-DIEN/iec104-python](https://github.com/Fraunhofer-FIT-DIEN/iec104-python) | ⚠️ GPL-3.0 | Simula comunicación **SCADA y RTU** sobre IEC 60870-5-104 para investigar comportamiento TIC en red. Fraunhofer FIT | 106 | 30 | 2026-11-10 | EMEA |
| [Gurux/Gurux.DLMS.Python](https://github.com/Gurux/Gurux.DLMS.Python) | ⚠️ GPL-2.0 | Pila **DLMS/COSEM**: el estándar de lectura de medidor inteligente en Europa y buena parte de LATAM | 125 | 94 | 2026-11-19 | EMEA |
| [bemasher/rtlamr](https://github.com/bemasher/rtlamr) | ⚠️ AGPL-3.0 | Receptor rtl-sdr para medidores Itron ERT en banda ISM 900 MHz: lectura de medidor **por radio**, sin integración con la utility. 2559 ★ | 2559 | 283 | 2026-11-18 | North America |
| [mitre/caldera-ot](https://github.com/mitre/caldera-ot) | **Apache-2.0** | Plugins OT para MITRE Caldera: emulación de adversario sobre protocolos industriales. La contraparte defensiva obligatoria de todo lo anterior | 265 | 34 | 2026-11-20 | North America |

⚠️ **Aviso de licencia que decide el uso**: sólo `ProtoForge` (MIT) y `caldera-ot` (Apache-2.0) son
empotrables. `Gurux` es **GPL-2.0** y `rtlamr` **AGPL-3.0** — útiles como herramienta de laboratorio
o proceso aislado, nunca enlazados en el producto del cliente. `Gurux` tiene 94 forks sobre 125 ★
(relación 0.75, la más alta de esta KB): señal de que se usa como base de integraciones, no de que
se lea.

**`caldera-ot` no está aquí por completismo.** Cualquier propuesta que ponga un agente a leer o
escribir en protocolo industrial recibirá la pregunta de seguridad en la primera revisión. Tener
nombrada la herramienta de emulación de adversario del MITRE, Apache-2.0, convierte esa pregunta en
una línea del plan de pruebas.

## Dinámica, EMT y co-simulación (añadidos del cuarto pase)

| Repo | Licencia | Descripción | Stars | Forks | Último push | Región origen |
|------|----------|-------------|-------|-------|-------------|---------------|
| [JuliaEnergy/PowerDynamics.jl](https://github.com/JuliaEnergy/PowerDynamics.jl) | **MIT** (leída del `LICENSE`) | Modelado **dinámico** de redes en Julia: estabilidad, transitorios electromecánicos | 141 | 40 | 2026-11-18 | EMEA |
| [Future-Power-Networks/Simplus-Grid-Tool](https://github.com/Future-Power-Networks/Simplus-Grid-Tool) | **BSD-3-Clause** | Análisis de estabilidad de redes con alta penetración de electrónica de potencia (impedancia, modos) | 148 | 64 | 2026-11-10 | EMEA |
| [lbl-srg/modelica-buildings](https://github.com/lbl-srg/modelica-buildings) | **BSD-3-Clause** (vía `Buildings/legal.html`) | Librería Modelica de edificios de LBNL: HVAC, envolvente, plantas térmicas, districts | 363 | 193 | 2026-11-20 | North America |
| [PowerGridModel/power-grid-model-ds](https://github.com/PowerGridModel/power-grid-model-ds) | MPL-2.0 | Toolkit de data science sobre `power-grid-model` (Alliander): el puente de la ingeniería a pandas | 34 | 20 | 2026-11-19 | EMEA |
| [rtc-tools/rtc-tools](https://github.com/rtc-tools/rtc-tools) | ⚠️ LGPL-3.0 | Framework de modelado, simulación y **optimización de sistemas dinámicos** (origen en gestión hídrica, aplicable a hidro y térmica) | 31 | 25 | 2026-11-19 | EMEA |
| [sandialabs/quest_planning](https://github.com/sandialabs/quest_planning) | **BSD** (Sandia) | Expansión de capacidad a largo plazo: mezcla de recursos coste-óptima. Sandia National Laboratories | 21 | 3 | 2026-11-19 | North America |
| [DrafProject/draf](https://github.com/DrafProject/draf) | **MIT** | *Demand Response Analysis Framework*: evalúa el valor de la flexibilidad industrial | 29 | 6 | 2026-06-10 | EMEA |

## Upstream de O&G: ampliación del cuarto pase

El tercer pase concluyó que el subsector es "100 % GPL-3.0". **Eso era un artefacto de la muestra.**
Hay piezas MIT y BSD de primer nivel:

| Repo | Licencia | Descripción | Stars | Forks | Último push | Región origen |
|------|----------|-------------|-------|-------|-------------|---------------|
| [sintefmath/JutulDarcy.jl](https://github.com/sintefmath/JutulDarcy.jl) | **MIT** | Simulación de yacimientos en Julia: flujo de Darcy multifásico y multicomponente. **La alternativa permisiva a OPM Flow** | 170 | 46 | 2026-11-19 | EMEA (Noruega) |
| [OPM/ResInsight](https://github.com/OPM/ResInsight) | ⚠️ GPL-3.0 | Visor 3D y post-proceso de modelos de yacimiento. 808 issues abiertas = producto real en uso | 222 | 106 | 2026-11-19 | EMEA |
| [SINTEF-AppliedCompSci/MRST](https://github.com/SINTEF-AppliedCompSci/MRST) | ⚠️ GPL-3.0 | *MATLAB Reservoir Simulation Toolbox*: la referencia académica del sector | 147 | 54 | 2026-11-03 | EMEA (Noruega) |
| [equinor/ecalc](https://github.com/equinor/ecalc) | ⚠️ GPL (leída del `LICENSE`) | Cálculo de **demanda energética y emisiones de GEI** de producción de petróleo y gas. Herramienta de Equinor | 54 | 10 | 2026-11-19 | EMEA (Noruega) |
| [equinor/xtgeo](https://github.com/equinor/xtgeo) | ⚠️ LGPL-3.0 | Librería Python de superficies, cubos, pozos y grids de subsuelo | 123 | 71 | 2026-11-19 | EMEA (Noruega) |
| [equinor/resdata](https://github.com/equinor/resdata) | ⚠️ GPL-3.0 | Lectura/escritura de resultados del simulador Eclipse | 129 | 104 | 2026-11-19 | EMEA (Noruega) |
| [GeoBrain-Project/GeoBrain](https://github.com/GeoBrain-Project/GeoBrain) | **Apache-2.0** | Plataforma **diferenciable de extremo a extremo** para modelado integrado de subsuelo: permite meter ML dentro del lazo físico | 88 | 10 | 2026-08-20 | APAC |
| [douyimin/CIG-bench](https://github.com/douyimin/CIG-bench) | **MIT** | Survey y benchmark de interpretación de imagen de subsuelo con IA | 66 | 11 | 2026-06-18 | APAC |

**Corrección de la tesis del tercer pase**: `JutulDarcy.jl` (MIT) y `GeoBrain` (Apache-2.0) rompen la
conclusión de que en O&G hay que aceptar GPL. Para un encargo nuevo de simulación de yacimiento con
capa de IA, `JutulDarcy.jl` es el punto de partida que **sí** se puede empotrar. `GeoBrain` además es
diferenciable, que es la propiedad que permite acoplar un modelo aprendido al simulador físico en vez
de ponerlo al lado.

## Recurso meteorológico: la dependencia que todo forecasting arrastra

| Repo | Licencia | Descripción | Stars | Forks | Último push | Región origen |
|------|----------|-------------|-------|-------|-------------|---------------|
| [open-meteo/open-meteo](https://github.com/open-meteo/open-meteo) | ⚠️ **AGPL-3.0** | API de pronóstico meteorológico abierta, auto-hospedable. 6704 ★: el repo con más tracción de este pase | 6704 | 485 | 2026-11-19 | EMEA |

⚠️ **Dos trampas en una fila.** (1) Es **AGPL-3.0**: auto-hospedarla dentro de un SaaS de cliente
activa la cláusula de red. (2) El servicio público es *"free for non-commercial use"* — un piloto que
pega a `api.open-meteo.com` y luego pasa a producción comercial cambia de régimen de licencia sin que
nadie lo note. Decidir desde el día uno: plan comercial de Open-Meteo, o proveedor meteorológico del
cliente, o aceptar AGPL. Es la clase de detalle que aparece en la auditoría, no en el piloto.

## Acceso a datos de mercado y de red: la capa que faltaba (quinto pase, 2026-11-20)

Cuatro pases construyeron capacidad de **simular** mercados y **ninguna** de leerlos. Estas son las
librerías canónicas del sector para bajar precio, carga, generación y flujos reales del operador.
Son el primer día de cualquier encargo.

| Repo | Licencia | Descripción | Stars | Forks | Último push | Región origen |
|------|----------|-------------|-------|-------|-------------|---------------|
| [fboerman/entsoe-py](https://github.com/fboerman/entsoe-py) | **MIT** | Cliente Python de la API de ENTSO-E: precios, generación, carga y flujos transfronterizos de toda Europa. Creado 2017, 11 issues abiertas | 745 | 270 | 2026-11-17 | EMEA |
| [gridstatus/gridstatus](https://github.com/gridstatus/gridstatus) | **BSD-3-Clause** | Extrae datos de los siete ISO/RTO estadounidenses (CAISO, ERCOT, PJM, MISO, SPP, NYISO, ISO-NE) con una sola interfaz | 456 | 89 | 2026-11-18 | North America |
| [PyPSA/powerplantmatching](https://github.com/PyPSA/powerplantmatching) | **MIT** (SPDX en README) | Reconcilia varias bases de datos de centrales eléctricas en un registro único y deduplicado | 235 | 77 | 2026-11-19 | EMEA |
| [singularity-energy/open-grid-emissions](https://github.com/singularity-energy/open-grid-emissions) | **MIT** | Generación y emisiones **horarias** de la red de EE. UU.; 97 issues abiertas sobre 96 ★ = proyecto trabajado | 96 | 7 | 2026-11-19 | North America |
| [gridstatus/gridstatusio](https://github.com/gridstatus/gridstatusio) | **BSD-3-Clause** | Cliente de la API alojada de GridStatus.io (misma familia, servicio gestionado) | 58 | 5 | 2026-11-16 | North America |
| [entsoe/application-profiles-library](https://github.com/entsoe/application-profiles-library) | **Apache-2.0** | Artefactos RDFS/SHACL **oficiales** de CGMES y perfiles CIM. Cuenta institucional `entsoe` | 29 | 9 | 2026-10-28 | EMEA |
| [entsoe/ReliCapGrid](https://github.com/entsoe/ReliCapGrid) | NOASSERTION | Modelos de prueba CGMES y perfiles CIM de códigos de red; útil para validar integraciones | 21 | 6 | 2026-11-18 | EMEA |
| [jo20ow/Obsyd](https://github.com/jo20ow/Obsyd) | **AGPL-3.0** | "GridStatus para Europa": 37 zonas de oferta, precios *day-ahead* a 15 minutos. Nuevo (creado 2026-03-04) | 12 | 1 | 2026-11-11 | EMEA |

**Cómo encaja con lo que ya había.** `gridstatus` → `open-grid-emissions` → `carbon-aware-sdk` (ya en
la KB) cierra la cadena *dato de red → emisión horaria → decisión de carga* enteramente en MIT/BSD
para North America. En EMEA el equivalente es `entsoe-py` → `openstef`, y la pieza de emisiones
horarias **no tiene equivalente abierto**: es un gap medido, no una omisión.

**Advertencia sobre `Obsyd`:** es lo más parecido a un "GridStatus europeo" y es **AGPL-3.0**. En un
SaaS de cliente obliga a liberar el servicio. Para EMEA, la ruta permisiva es `entsoe-py` (MIT).

## Plataformas de planificación y tecno-economía de laboratorio nacional (quinto pase)

La KB tenía los modelos académicos de expansión de capacidad; faltaban las plataformas que la
industria y los laboratorios usan de verdad.

| Repo | Licencia | Descripción | Stars | Forks | Último push | Región origen |
|------|----------|-------------|-------|-------|-------------|---------------|
| [NatLabRockies/ROSCO](https://github.com/NatLabRockies/ROSCO) | **Apache-2.0** | Controlador de referencia de aerogenerador; la capa de control que faltaba sobre `openfast` y `floris`. 125 forks sobre 182 ★ | 182 | 125 | 2026-09-29 | Global |
| [NatLabRockies/ReEDS-2.0](https://github.com/NatLabRockies/ReEDS-2.0) | **BSD-3-Clause** | Modelo de expansión de capacidad del sistema eléctrico de EE. UU. a escala nacional | 176 | 79 | 2026-04-22 | North America |
| [grid-parity-exchange/Egret](https://github.com/grid-parity-exchange/Egret) | **BSD-3-Clause** (leída en crudo; la API dice `NOASSERTION`) | Bloques de construcción para problemas de optimización de sistemas de potencia (unit commitment, OPF) | 173 | 72 | 2026-11-08 | North America |
| [NatLabRockies/pysam](https://github.com/NatLabRockies/pysam) | **BSD-3-Clause** | Envoltorio Python del System Advisor Model: modelo técnico **y** financiero de proyecto | 157 | 87 | 2026-09-27 | Global |
| [sylvan-energy/gridpath](https://github.com/sylvan-energy/gridpath) | **Apache-2.0** | Plataforma que resuelve planificación **y** operación en un mismo modelo; 58 issues abiertas | 138 | 71 | 2026-11-19 | Global |
| [NatLabRockies/REopt_API](https://github.com/NatLabRockies/REopt_API) | BSD-3 + **cláusula de marca REopt®** | Dimensionado óptimo de DER en un emplazamiento (solar + BESS + genset + tarifa). Motor de reopt.nrel.gov | 128 | 70 | 2026-11-17 | North America |
| [NatLabRockies/BuildingsBench](https://github.com/NatLabRockies/BuildingsBench) | **BSD-3-Clause** | Preentrenamiento a gran escala y *benchmark* de previsión de carga a corto plazo | 123 | 24 | 2026-02-25 | North America |
| [NatLabRockies/ParaEMT_public](https://github.com/NatLabRockies/ParaEMT_public) | **BSD-3-Clause** | Simulación de transitorios electromagnéticos paralelizada; complementa `dpsim` | 113 | 54 | 2026-01-15 | North America |
| [NatLabRockies/bifacial_radiance](https://github.com/NatLabRockies/bifacial_radiance) | **BSD-3-Clause** | Trazado de rayos para fotovoltaica bifacial; 85 issues abiertas | 111 | 56 | 2026-09-25 | Global |
| [OpenSynth-energy/OpenSynth](https://github.com/OpenSynth-energy/OpenSynth) | **Apache-2.0** | Modelos generadores de **datos sintéticos** de consumo de contador (cohorte LF Energy) | 77 | 12 | 2026-10-12 | EMEA |
| [NatLabRockies/GEOPHIRES-X](https://github.com/NatLabRockies/GEOPHIRES-X) | **MIT** | Simulador técnico-económico **geotérmico**: reservorio, pozo y planta de superficie | 67 | 49 | 2026-11-19 | Global |
| [NatLabRockies/HOPP](https://github.com/NatLabRockies/HOPP) | **BSD-3-Clause** | Plantas híbridas: renovable + almacenamiento + hidrógeno. **66 forks sobre 41 ★** | 41 | 66 | 2026-04-10 | North America |

**`OpenSynth` merece atención aparte.** La inteligencia de mercado de este pase registra que el
informe de la Comisión Europea sobre IA en redes inteligentes señala **GDPR y preprocesado** como
barreras para entrenar modelos. `OpenSynth` publica generadores de perfiles de consumo sintéticos:
datos de contador que no pertenecen a ningún consumidor. Va **antes** de `openstef` o
`BuildingsBench` en el pipeline de un cliente europeo que no puede exportar datos de medición.

## Edificios: el SDK que faltaba bajo EnergyPlus (quinto pase)

| Repo | Licencia | Descripción | Stars | Forks | Último push | Región origen |
|------|----------|-------------|-------|-------|-------------|---------------|
| [NatLabRockies/OpenStudio](https://github.com/NatLabRockies/OpenStudio) | BSD-3 + **marca OpenStudio®** | SDK y colección de herramientas para modelado energético de edificio completo sobre EnergyPlus; 281 issues | 660 | 241 | 2026-11-17 | Global |
| [NatLabRockies/resstock](https://github.com/NatLabRockies/resstock) | **Licencia propia: BSD-3 + copyleft condicionado al tipo de redistribuidor + marca ResStock™** | Modelado granular del **parque residencial** a escala nacional, regional y local, sobre OpenStudio | 147 | 85 | 2026-11-19 | North America |

⚠️ **`resstock` tiene la cláusula más peligrosa catalogada en esta KB.** Ver `compose/patterns.md`.

## Hidrógeno y pila de combustible: delgado, pero permisivo (quinto pase)

Categoría buscada explícitamente y medida. El término `hydrogen` **no sirve en GitHub** (lo copan
`Shopify/hydrogen`, `nteract/hydrogen` y una caja de ritmos). Buscando por `electrolyzer` y por
organización, lo utilizable es:

| Repo | Licencia | Descripción | Stars | Forks | Último push | Región origen |
|------|----------|-------------|-------|-------|-------------|---------------|
| [gassraphael/AlphaPEM](https://github.com/gassraphael/AlphaPEM) | **BSD-3-Clause** | Simulación de sistemas de pila de combustible PEMFC | 49 | 15 | 2026-11-18 | EMEA |
| [NatLabRockies/electrolyzer](https://github.com/NatLabRockies/electrolyzer) | **Apache-2.0** (rescatada del crudo; la API dice `NOASSERTION`) | Modelo de electrolizador; 31 issues abiertas | 35 | 28 | 2026-08-12 | North America |

Más `NatLabRockies/HOPP` (BSD-3, arriba) para el dimensionado del conjunto y `e2nIEE/pandapipes` (ya
en la KB) para la red de gas/H₂. **Todo lo demás encontrado son modelos académicos de 2 a 25 ★ sin
archivo de licencia.** Hay base para un estudio; no hay ecosistema.

## Geotermia: un solo repo usable (quinto pase)

`GEOPHIRES-X` (**MIT**, 67 ★, tabla de arriba) es el único activo y permisivo. Registrado para que no
se vuelva a buscar:

- `NatLabRockies/GEOPHIRES-v2` — **GPL-3.0**, 48 ★, sin push desde 2023-10-31. *Mismo simulador,
  licencia distinta según la versión*: usar siempre la X.
- `ICWallis/geothermal-cookbook` — Apache-2.0, 27 ★, sin push desde 2022-10-25.
- `SmartTensors/GeoThermalCloud.jl` — **GPL-3.0**, 36 ★.

## Modelos de sistema eléctrico de origen LATAM: el gap que el quinto pase mandó cerrar, cerrado (sexto pase, 2026-11-20)

El quinto pase terminó `intel/market.md` con una instrucción concreta: *"buscar `PyPSA-CL`, `PyPSA-MX`
y `PyPSA-BR` por nombre"*. **Se hizo, y existen.** Hay cuatro modelos nacionales de sistema eléctrico
latinoamericano construidos sobre PyPSA, y **tres son MIT**.

Esto cambia el enunciado que cinco pases arrastraron. La afirmación correcta a partir de hoy no es
"LATAM no produce repos energéticos", ni la versión matizada "sólo Brasil, y de un solo
desarrollador". Es: **existen modelos de despacho y planificación de Chile y México, con licencia
permisiva, construidos sobre datos públicos de los operadores nacionales.**

| Repo | Licencia | Descripción | ★ | Forks | Último push | Región |
|------|----------|-------------|---|-------|-------------|--------|
| [paredes-vergara/PyPSA-CL](https://github.com/paredes-vergara/PyPSA-CL) | **MIT** | Planificación de inversión a largo plazo, *unit commitment* y despacho económico del **Sistema Eléctrico Nacional de Chile**. Datos públicos del Coordinador Eléctrico Nacional, la CNE y el Ministerio de Energía | 15 | 2 | 2026-07-27 | LATAM |
| [sanjaygrr/pypsa-chile](https://github.com/sanjaygrr/pypsa-chile) | **MIT** | Modelo abierto de despacho del **SEN chileno** con datos públicos. Recién activo: push 2026-11-16 | 0 | 1 | 2026-11-16 | LATAM |
| [BrandolRuizOlmeda/pypsa-mexico_base](https://github.com/BrandolRuizOlmeda/pypsa-mexico_base) | **MIT** | PyPSA aplicado al **Mercado Eléctrico Mayorista** de México. ⚠️ la licencia está en la rama `master`, no en `main` | 0 | 0 | 2026-04-07 | LATAM |
| [leonardovbonatto/pypsa-meets-brazil](https://github.com/leonardovbonatto/pypsa-meets-brazil) | ❌ **sin licencia** | Modelo nodal abierto del **SIN brasileño** con física de hidráulica y valores de agua estocásticos. Técnicamente el más interesante de los cuatro, y **no se puede usar** | 0 | 0 | 2026-11-06 | LATAM |

**Cómo hay que presentarlo, sin inflarlo.** Entre 0 y 15 ★. No son productos ni comunidades: son
**modelos de red nacional ya parametrizados con datos del operador**, que es exactamente el trabajo
caro de las primeras semanas de un encargo de planificación. El valor no es el código: es que la
topología, las centrales y las series del Coordinador chileno o del MEM mexicano ya están mapeadas a
un formato que `linopy` resuelve y que esta KB ya sabe conectar a una capa agéntica.

**El caso brasileño repite el patrón más caro de esta KB.** `pypsa-meets-brazil` modela el SIN con
física de hidráulica —el problema difícil y específico de Brasil, donde el agua embalsada es la
batería del sistema— y **no tiene archivo de licencia en `main` ni en `master`**. Sin concesión
expresa es copyright exclusivo del autor: no empotrable en un entregable. Es el mismo final que
`douyimin/GEM` en el cuarto pase. Acción barata y concreta: abrir issue pidiendo licencia explícita.

**Consecuencia de método, y es la lección general del pase.** Los cinco pases anteriores buscaron
LATAM por **dominio** (`eléctrico`, `CENACE`, `coordinador electrico`, `XM`, `energia`) y por
**institución**, y midieron cero. La consulta que funcionó fue el **nombre del framework** —`pypsa` —
con el sufijo de país. El gap no era de oferta: era del vocabulario de búsqueda, otra vez. Para el
próximo pase, la generalización vale la pena probarla en el resto: `calliope-`, `temoa-`, `osemosys-`
y `pypsa-` + país, en las cuatro regiones.

## Interoperabilidad CIM / CGMES: la tubería que la red europea ya habla (séptimo pase, 2026-11-20)

Esta KB tenía el motor (`powsybl-core`) y los perfiles (`entsoe/application-profiles-library`), y no
tenía las piezas que convierten el modelo de red europeo en algo programable. Importa **ahora** porque
la hoja de ruta de la Comisión Europea (COM/2026/501, 3 de junio de 2026) financia foundation models
de gestión y planificación de red con **30 M€ en 2026 y 20 M€ en 2027**, y el formato de entrada de
esos modelos es CGMES. Quien controla la tubería de datos entra en el proyecto.

| Repo | Licencia | ★ / forks | Último push | Rol |
|------|----------|-----------|-------------|-----|
| [powsybl/powsybl-diagram](https://github.com/powsybl/powsybl-diagram) | MPL-2.0 | 136 / 32 | 2026-11-19 | Unifilares de subestación y grafos de red en SVG |
| [powsybl/pypowsybl](https://github.com/powsybl/pypowsybl) | MPL-2.0 | 106 / 35 | 2026-11-19 | Enlace Python↔PowSyBl vía imagen nativa GraalVM |
| [eliagroup/ToOp](https://github.com/eliagroup/ToOp) | MPL-2.0 | 76 / 24 | 2026-11-19 | Motor de optimización de **topología** del Elia Group: DC load flow en GPU, optimización DC, validación AC |
| [eigenergy/powerio](https://github.com/eigenergy/powerio) | Apache-2.0 | 39 / 8 | 2026-11-20 | *"Power system compiler infrastructure"*: capa de E/S entre formatos |
| [PNNL-CIM-Tools/CIM-Graph](https://github.com/PNNL-CIM-Tools/CIM-Graph) | BSD-3-Clause | 31 / 17 | 2026-11-17 | CIM como grafo de propiedades etiquetado en memoria (PNNL) |
| [SOPTIM/RDFArchitect](https://github.com/SOPTIM/RDFArchitect) | Apache-2.0 | 30 / 6 | 2026-11-20 | Editor web de esquemas RDFS con extensiones CIM |
| [sogno-platform/libcimpp](https://github.com/sogno-platform/libcimpp) | Apache-2.0 | 27 / 19 | 2026-10-30 | Import/export CGMES / CIM IEC-61970 en XML/RDF, C++ |
| [sogno-platform/cimgen](https://github.com/sogno-platform/cimgen) | Apache-2.0 | 25 / 11 | 2026-11-16 | Generación de código desde el modelo CIM a varios lenguajes |
| [alliander-opensource/pycgmes](https://github.com/alliander-opensource/pycgmes) | Apache-2.0 | 19 / 4 | 2026-11-19 | Dataclasses CGMES 3 + descripción RDFS + ficheros SHACL (DSO Alliander) |
| [Welthulk/Sparlectra.jl](https://github.com/Welthulk/Sparlectra.jl) | Apache-2.0 | 17 / 5 | 2026-11-12 | Flujo AC, cortocircuito IEC 60909, contingencia N-1 y N-2, estimación de estado WLS |
| [SOPTIM/OpenCGMES](https://github.com/SOPTIM/OpenCGMES) | Apache-2.0 | 9 / 6 | 2026-11-20 | Suite de herramientas CGMES / CIM: RDFS, SHACL, CIMXML |

**Lectura de licencia de este bloque: es el más limpio de toda la KB.** Nueve de once son Apache-2.0,
BSD-3 o MPL-2.0 — ninguno copyleft fuerte. Es la capa donde Globant puede construir producto sin
condiciones. Nótese el patrón de autoría: **Elia Group (TSO belga), Alliander (DSO neerlandés),
Statnett (TSO noruego), PNNL y SOPTIM** — el trend T2 de esta KB ("los operadores de red se volvieron
proveedores de open source") se confirma por séptimo pase con cinco autores institucionales nuevos.

## Carga de vehículo eléctrico: el stack completo, y la categoría más grande que la KB tenía a medias (séptimo pase)

El trend T7 afirma desde el pase 2 que la movilidad eléctrica concentra la masa crítica real de la
comunidad. La KB sostenía esa afirmación con cuatro repos. Buscando por **protocolo** (`OCPP`, `OCPI`)
aparecen once más, y juntos forman un stack probable de punta a punta: CSMS, firmware de estación,
emulador, simulador de carga y roaming entre operadores.

| Repo | Licencia | ★ / forks | Último push | Capa |
|------|----------|-----------|-------------|------|
| [ocpi/ocpi](https://github.com/ocpi/ocpi) | ⚠️ NOASSERTION | 602 / 230 | 2026-09-07 | Especificación de **roaming** entre operadores de carga (OCPI) |
| [lbbrhzn/ocpp](https://github.com/lbbrhzn/ocpp) | MIT | 415 / 177 | 2026-11-18 | Integración Home Assistant para cargadores OCPP |
| [citrineos/citrineos-core](https://github.com/citrineos/citrineos-core) | Apache-2.0 | 309 / 175 | 2026-11-18 | **CSMS OCPP 2.0.1** permisivo |
| [dallmann-consulting/OCPP.Core](https://github.com/dallmann-consulting/OCPP.Core) | ⚠️ GPL-3.0 | 304 / 126 | 2026-11-15 | Servidor OCPP + UI de gestión en .NET Core |
| [EVerest/EVerest](https://github.com/EVerest/EVerest) | Apache-2.0 | 298 / 215 | 2026-11-20 | Stack de software de carga completo — proyecto **LF Energy** |
| [SAP/e-mobility-charging-stations-simulator](https://github.com/SAP/e-mobility-charging-stations-simulator) | Apache-2.0 | 231 / 102 | 2026-11-19 | Simulador de estaciones OCPP-J a escala (autoría SAP) |
| [monta-app/ocpp-emulator](https://github.com/monta-app/ocpp-emulator) | Apache-2.0 | 182 / 29 | 2026-11-20 | Emulador de punto de carga, Kotlin Multiplatform + Compose |
| [juherr/awesome-ev-charging](https://github.com/juherr/awesome-ev-charging) | CC0-1.0 | 185 / 29 | 2026-11-19 | Índice curado de la categoría |
| [tommymalmqvist/rust-ocpp](https://github.com/tommymalmqvist/rust-ocpp) | Apache-2.0 | 106 / 35 | 2026-11-03 | Librerías OCPP 1.6 / 2.0.1 / **2.1** — la única con 2.1 |
| [ChargeLab/OpenOCPP](https://github.com/ChargeLab/OpenOCPP) | Apache-2.0 | 92 / 47 | 2026-11-06 | Firmware embarcado OCPP 1.6/2.0.1 para estaciones |
| [shiv3/ocpp-cp-simulator](https://github.com/shiv3/ocpp-cp-simulator) | Apache-2.0 | 48 / 22 | 2026-11-18 | Simulador de punto de carga **declarado para pruebas de agentes AI** |

⚠️ **Dos trampas en esta tabla.** `ocpi/ocpi` tiene 602 ★ y licencia **no resuelta** por la API: es la
especificación de roaming de referencia, pero no se puede asumir permisiva — leer el repositorio antes
de incorporarla. `OCPP.Core` es **GPL-3.0**: útil como referencia y como herramienta interna, no
integrable en un producto cerrado. El camino permisivo completo existe sin ninguno de los dos:
`citrineos-core` (CSMS) + `EVerest` (stack) + `rust-ocpp` (protocolo) + `SAP/...simulator` (carga).

## Forecasting con foundation models de series temporales (séptimo pase)

| Repo | Licencia | ★ / forks | Último push | Rol |
|------|----------|-----------|-------------|-----|
| [amazon-science/chronos-forecasting](https://github.com/amazon-science/chronos-forecasting) | Apache-2.0 | 6328 / 774 | 2026-10-05 | Modelos fundacionales pre-entrenados de series temporales; sustrato zero-shot |
| [openclimatefix/open-source-quartz-solar-forecast](https://github.com/openclimatefix/open-source-quartz-solar-forecast) | MIT | 162 / 117 | 2026-09-06 | Pronóstico solar a nivel de **sitio** (Open Climate Fix) |
| [williamhobbs/hefty](https://github.com/williamhobbs/hefty) | BSD-3-Clause | 85 / 13 | 2026-11-13 | Forecasting de corto plazo solar, viento y carga: la línea base |
| [arnaud-vs/open-predico](https://github.com/arnaud-vs/open-predico) | Apache-2.0 | 54 / 4 | 2026-11-15 | Forecasting energético sobre TSFM |
| [carbonfirst/CarbonCast](https://github.com/carbonfirst/CarbonCast) | Apache-2.0 | 49 / 22 | 2026-10-09 | Predicción de **intensidad de carbono horaria** por red, con ML |
| [bluehands/Carbon-Aware-Computing](https://github.com/bluehands/Carbon-Aware-Computing) | MIT | 47 / 7 | 2026-11-02 | Ejecuta tareas en el momento de mínima intensidad de carbono |

`CarbonCast` cierra un hueco concreto: la KB tenía `carbon-aware-sdk` (consumo de señal) y
`open-grid-emissions` (histórico), y no tenía **predicción** de intensidad horaria — la pieza que
vuelve verificable un compromiso de PPA 24/7.

## Modelos de sistema energético multi-sector y electroquímica (séptimo pase)

| Repo | Licencia | ★ / forks | Último push | Nota |
|------|----------|-----------|-------------|------|
| [PyPSA/pypsa-eur](https://github.com/PyPSA/pypsa-eur) | ⚠️ sin licencia única (ver nota del pase 6) | 640 / 494 | 2026-11-20 | Modelo sectorialmente acoplado del sistema energético europeo. **494 forks**: el más reutilizado del bloque |
| [FZJ-IEK3-VSA/FINE](https://github.com/FZJ-IEK3-VSA/FINE) | ⚠️ NOASSERTION | 102 / 46 | 2026-11-19 | ETHOS.FINE: modelado, optimización y evaluación de sistemas energéticos (Jülich) |
| [openFuelCell2/openFuelCell2](https://github.com/openFuelCell2/openFuelCell2) | ⚠️ GPL-3.0 | 64 / 30 | 2026-10-20 | CFD de pilas de combustible y dispositivos electroquímicos |
| [BattMoTeam/BattMo](https://github.com/BattMoTeam/BattMo) | ⚠️ GPL-3.0 | 62 / 22 | 2026-11-19 | Modelado continuo de dispositivos electroquímicos |
| [macroenergy/MacroEnergy.jl](https://github.com/macroenergy/MacroEnergy.jl) | **MIT** | 57 / 46 | 2026-11-10 | Optimización de diseño y operación de sistemas energéticos **multi-sector** |
| [IIT-EnergySystemModels/openTEPES](https://github.com/IIT-EnergySystemModels/openTEPES) | ⚠️ AGPL-3.0 | 57 / 29 | 2026-11-19 | Planificación de operación y expansión de generación, almacenamiento y transmisión |
| [FZJ-IEK3-VSA/HiSim](https://github.com/FZJ-IEK3-VSA/HiSim) | MIT | 46 / — | 2026-11-19 | Simulador de infraestructura de vivienda |

**`MacroEnergy.jl` es el hallazgo accionable de este bloque:** multi-sector **y MIT**. Frente a
`GenX.jl` (GPL-2.0) y `openTEPES` (AGPL-3.0), es el único de su clase sobre el que se puede construir
producto. 46 forks sobre 57 ★ es una proporción alta: se está usando, no sólo mirando.

## Campo, gemelo digital y protocolo de subestación: añadidos del séptimo pase

| Repo | Licencia | ★ / forks | Último push | Rol |
|------|----------|-----------|-------------|-----|
| [thingsboard/thingsboard-gateway](https://github.com/thingsboard/thingsboard-gateway) | Apache-2.0 | 2204 / 1008 | 2026-11-19 | Gateway IoT multiprotocolo. **El repo con más tracción de todo este pase** |
| [eclipse-ditto/ditto](https://github.com/eclipse-ditto/ditto) | EPL-2.0 | 953 / 297 | 2026-11-19 | Framework de **gemelo digital** de Eclipse IoT |
| [Orange-Cyberdefense/awesome-industrial-protocols](https://github.com/Orange-Cyberdefense/awesome-industrial-protocols) | CC0-1.0 | 783 / 122 | 2026-10-20 | Índice de protocolos industriales orientado a seguridad |
| [wendy512/iec61850](https://github.com/wendy512/iec61850) | ⚠️ GPL-3.0 | 182 / 54 | 2026-09-25 | Librería **IEC 61850** en Go |
| [syzygyhack/open-foundry](https://github.com/syzygyhack/open-foundry) | Apache-2.0 | 137 / 40 | 2026-11-15 | Plataforma de **ontología** para gemelos digitales operativos |
| [VILLASframework/node](https://github.com/VILLASframework/node) | Apache-2.0 | 22 / 23 | 2026-11-02 | Gateway multiprotocolo en tiempo real para co-simulación |
| [mzaniolo/iec61850](https://github.com/mzaniolo/iec61850) | **MIT** | 15 / 2 | 2026-09-01 | IEC 61850 en Rust. Diminuto, pero la **única MIT** de la familia 61850 en siete pases |
| [open-energy-transition/Awesome-Electrical-Grid-Mapping](https://github.com/open-energy-transition/Awesome-Electrical-Grid-Mapping) | CC0-1.0 | 171 / 22 | 2026-11-17 | Mapas y datasets de redes eléctricas del mundo |

## Repos de origen APAC: el bloque que faltaba (séptimo pase)

El término que abre APAC no es "APAC": es el nombre de su norma de conexión (**CSIP-AUS**,
**IEEE 2030.5**) y de su mercado (**NEM**).

| Repo | Licencia | ★ / forks | Último push | Rol |
|------|----------|-----------|-------------|-----|
| [longzheng/open-dynamic-export](https://github.com/longzheng/open-dynamic-export) | **MIT** | 57 / 16 | 2026-11-17 | Control dinámico de exportación y curtailment de inversores bajo **CSIP-AUS / SEP2 / IEEE 2030.5** |
| [bje-/NEMO](https://github.com/bje-/NEMO) | ⚠️ GPL-3.0 | 55 / 19 | 2026-10-02 | Optimizador del National Electricity Market australiano |
| [UNSW-CEEM/NEMSEER](https://github.com/UNSW-CEEM/NEMSEER) | ⚠️ GPL-3.0 | 39 / 9 | 2026-11-16 | Descarga y manejo de pronósticos del **AEMO** para el NEM (UNSW) |
| [ethanndickson/sep2_client](https://github.com/ethanndickson/sep2_client) | Apache-2.0 | 24 / 12 | 2026-09-21 | Cliente **IEEE 2030.5** en Rust (con `sep2_common`, Apache-2.0, 14 ★) |

`open-dynamic-export` es el accionable: **MIT** y atado al régimen de conexión obligatorio en
Australia. Los dos GPL-3.0 sirven como referencia de mercado y validación, no como base de producto.

## Marco de justificación de open source ante una utility regulada (séptimo pase)

| Repo | Licencia | Creado | Rol |
|------|----------|--------|-----|
| [lf-energy/lfe-oss-benefit-cost-framework](https://github.com/lf-energy/lfe-oss-benefit-cost-framework) | Apache-2.0 | 2026-09-08 | **Marco de coste-beneficio de open source para operadores de red**, de LF Energy |
| [lf-energy/lfenergy-landscape](https://github.com/lf-energy/lfenergy-landscape) | Apache-2.0 | — (45 ★) | Mapa vivo del ecosistema LF Energy |

Es nuevo y pequeño, y resuelve lo que ninguna de las 24 recetas anteriores resolvía: **cómo justificar
ante una utility regulada, con su regulador mirando, la adopción de open source en lugar de un
producto licenciado.** En una propuesta vale como anexo, no como dependencia técnica.

## Notas de licencia que cambian decisiones

- **`NatLabRockies/EnergyPlus` no es BSD-3 plano.** El `LICENSE.txt` crudo añade una **cláusula (4)
  de marca**: si se distribuye el software sin cambios hay que llamarlo *"EnergyPlus version X"*, y
  está prohibido usar "EnergyPlus", "E+", "e+" o designaciones confundibles en nombre de empresa,
  de producto, publicidad o promoción **sin consentimiento escrito previo del U.S. DOE**. Pases
  anteriores lo registraron como "BSD3" sin más: para un entregable de marca blanca eso es
  justamente la cláusula que importa.
- **`NREL` se renombró a `NatLabRockies` en GitHub.** Afecta al menos a `EnergyPlus` y
  `PowerGridworld`. Toda URL `github.com/NREL/...` guardada en pases previos está rota.
- **`openSTEF` es MPL-2.0, no Apache-2.0**, y vive en la org `OpenSTEF` (no en `alliander`, que ya
  no resuelve).
- **`pandapower` es BSD-3-Clause** confirmado en el `LICENSE` crudo, aunque la API responde
  `NOASSERTION`. Es seguro usarlo.
- **`PyPSA/pypsa-eur` (640 ★) NO tiene licencia declarada** (`NONE` en la API). Es el modelo
  sectorial europeo más citado, pero sin licencia no hay permiso de uso: **no construir sobre él**
  para un cliente sin resolverlo antes. Igual caso: `GridMod/RTS-GMLC` (267 ★, `NONE`).
- **Evitar en entregables comerciales sin análisis legal**: `u9n/dlms-cosem` (124 ★) es
  **Business Source License 1.1** — source-available, no permisiva; la API solo dice `NOASSERTION`,
  así que es una trampa de licenciamiento fácil de pisar. `CURENT/andes` (389 ★) es **GPL-3.0**
  (también `NOASSERTION` en la API).

### Añadidos del tercer pase (2026-11-20)

| Repo | Trampa | Consecuencia |
|------|--------|--------------|
| `GenXProject/GenX.jl` | Viene de universidad y es muy citado → se asume MIT. Es **GPL-2.0** | Copyleft fuerte en un entregable de planificación: contamina el producto derivado |
| `openmc-dev/openmc` | La API dice `NOASSERTION` → parece sin licencia | Es **MIT** (texto verificado en `LICENSE` crudo). Descartarlo sería perder la única base nuclear abierta |
| `idaholab/moose` | Laboratorio nacional, 2.409 ★ → se asume permisivo | **LGPL-2.1**: enlazable, pero modificaciones al propio MOOSE deben liberarse |
| `open-meteo/open-meteo` (6.703 ★) | API de clima "gratis", muy usada en forecasting renovable | **AGPL-3.0** y su API pública es *non-commercial use*. Dos restricciones distintas y ambas muerden en un SaaS de cliente |
| `wind-python/windpowerlib` | MIT, 397 ★ | Sin mantenimiento desde **2024-02-20**: la licencia está bien, el riesgo es de soporte |

## Open Energy Transition: la organización que sostiene la capa de datos de red abierta (octavo pase, 2026-11-20)

Esta KB tenía catalogado un repo de esta organización (`pypsa-mcp`) y la organización tiene alrededor
de treinta. Es la mayor adición de oferta de cualquier pase. Importa para una fundación —y no sólo
como *trending*— porque cubre la capa que estaba más vacía: **de dónde salen los datos de red**.
Todas las filas verificadas con `search/repositories` el 2026-11-20.

| Repo | Licencia | Descripción | ★ | Push | Región origen |
|------|----------|-------------|---|------|---------------|
| [open-energy-transition/grid2poster](https://github.com/open-energy-transition/grid2poster) | MIT | Renderiza la topología de la red eléctrica de un país a partir de datos abiertos | 272 | 2026-10-23 | EMEA |
| [open-energy-transition/Awesome-Electrical-Grid-Mapping](https://github.com/open-energy-transition/Awesome-Electrical-Grid-Mapping) | CC0-1.0 | Dataset curado de mapas y datasets de red eléctrica globales; dominio público | 171 | 2026-11-17 | EMEA |
| [open-energy-transition/MapYourGrid](https://github.com/open-energy-transition/MapYourGrid) | CC-BY-4.0 | Iniciativa y tooling para mapear la red eléctrica por país sobre OpenStreetMap | 103 | 2026-10-01 | EMEA |
| [open-energy-transition/earthpv](https://github.com/open-energy-transition/earthpv) | MIT | Mapeo de solar en tejado desde imagen satelital gratuita | 22 | 2026-11-20 | EMEA |
| [open-energy-transition/PyPSA-Explorer](https://github.com/open-energy-transition/PyPSA-Explorer) | MIT | Explorador interactivo de redes PyPSA | 18 | 2026-09-03 | EMEA |
| [open-energy-transition/osm-powerplants](https://github.com/open-energy-transition/osm-powerplants) | MIT | Extrae y procesa datos de centrales eléctricas desde OpenStreetMap | 11 | 2026-07-01 | EMEA |
| [open-energy-transition/pypsa-ppa](https://github.com/open-energy-transition/pypsa-ppa) | MIT | Toolkit PyPSA para simular y optimizar **PPAs** bajo distintos escenarios | 8 | 2026-11-09 | EMEA |
| [open-energy-transition/rooftopsenti](https://github.com/open-energy-transition/rooftopsenti) | MIT, ⚠️ **archivado** | Detecta solar en tejado con Sentinel-2 a escala país/estado/provincia | 7 | 2026-07-05 | EMEA |
| [open-energy-transition/openmod-features](https://github.com/open-energy-transition/openmod-features) | MIT | Inventario comparado de capacidades de las herramientas de modelado energético abierto | 6 | 2026-11-01 | EMEA |

⚠️ **Dentro de esta misma organización hay cuatro repos AGPL-3.0 y al menos tres sin licencia.** Son
`solver-benchmark` (78 ★), `demandcast` (47 ★), `geothermal-modelling` (6 ★) y
`efuels-supply-potentials` (4 ★) en AGPL-3.0; `Awesome-Grid-Model-Data` (80 ★), `pypsa-moon` (8 ★) y
`pypsa-training-sessions` (7 ★) sin archivo de licencia. **Una organización confiable no es una
licencia.** El caso que más muerde es `demandcast`: es exactamente la pieza que uno querría para un
producto de forecasting de demanda, y su AGPL-3.0 obliga a liberar el servicio derivado.

### Datos de utilities de EE. UU.: la capa que precede a toda la analítica

| Repo | Licencia | Descripción | ★ | Push | Región origen |
|------|----------|-------------|---|------|---------------|
| [catalyst-cooperative/pudl](https://github.com/catalyst-cooperative/pudl) | MIT | **Public Utility Data Liberation**: formularios de FERC, EIA y EPA limpiados y entregados como datos listos para análisis | 621 | 2026-11-20 | North America |
| [TextureHQ/commongrid](https://github.com/TextureHQ/commongrid) | ⚠️ **ODbL-1.0** | Registro abierto de la red eléctrica de EE. UU. (iniciativa de Texture) | 14 | 2026-11-19 | North America |

`pudl` (MIT, 621 ★, push del mismo día) es el repo de mayor tracción que esta KB no tenía. Es el
atajo que convierte los formularios regulatorios de EE. UU. en tablas analizables: **el trabajo sucio
que precede a cualquier analítica de cola de interconexión**.

⚠️ `commongrid` corrige una afirmación de pases anteriores —que no tenía repo de código localizable—
y confirma la advertencia de licencia desde el `LICENSE` crudo: *Open Data Commons Open Database
License (ODbL) v1.0, Copyright (c) 2025-2026 Texture, Inc.* Es licencia de **base de datos** con
obligación de compartir derivados de la base: **fuente sí, dataset empotrado en un entregable
cerrado no.**

## Ecosistema de los frameworks de planificación: OSeMOSYS, Temoa y Calliope (octavo pase, 2026-11-20)

La KB ya tenía los motores (`OSeMOSYS` Apache-2.0, `temoa` MIT, `calliope` Apache-2.0). Faltaba lo
que los hace usables: conversión de datos, interfaces y las instancias nacionales.

| Repo | Licencia | Descripción | ★ | Push | Región origen |
|------|----------|-------------|---|------|---------------|
| [OSeMOSYS/otoole](https://github.com/OSeMOSYS/otoole) | MIT | Conversión de datos de entrada/salida de OSeMOSYS. ⚠️ Sin push desde 2024-11-18 | 33 | 2024-11-18 | EMEA |
| [EAPD-DRB/MUIOGO](https://github.com/EAPD-DRB/MUIOGO) | Apache-2.0 | Interfaz de modelado para OG-Core y OSeMOSYS | 26 | 2026-10-31 | North America |
| [OSeMOSYS/MUIO](https://github.com/OSeMOSYS/MUIO) | Apache-2.0 | Interfaz de usuario de modelado de OSeMOSYS | 22 | 2026-10-01 | EMEA |
| [MAHTEP/TEMOA-Italy](https://github.com/MAHTEP/TEMOA-Italy) | **MIT** (código) + **CC-BY-4.0** (datos) | Modelo del sistema energético italiano 2006-2050. Politecnico di Torino, grupo MAHTEP | 13 | 2026-11-16 | EMEA |
| [MAHTEP/TEMOA-Europe](https://github.com/MAHTEP/TEMOA-Europe) | **MIT** (código) + **CC-BY-4.0** (datos) | Modelo europeo de región única con base de datos abierta hasta 2050 | 4 | 2026-10-25 | EMEA |
| [CANOE-main/canoe-electricity](https://github.com/CANOE-main/canoe-electricity) | MIT | Sector eléctrico canadiense para el modelo CANOE (datasets compatibles Temoa) | 3 | 2026-09-10 | North America |
| [CANOE-main/canoe-transportation](https://github.com/CANOE-main/canoe-transportation) | MIT | Sector transporte canadiense del modelo CANOE | 3 | 2026-11-18 | North America |
| [CANOE-main/canoe-industry](https://github.com/CANOE-main/canoe-industry) | MIT | Sector industrial canadiense del modelo CANOE | 2 | 2026-09-04 | North America |
| [calliope-project/ec_modules](https://github.com/calliope-project/ec_modules) | MIT, ⚠️ **archivado** | Módulos reutilizables de workflow para modelos Calliope | 4 | 2026-04-02 | EMEA |

⚠️ **Variantes del mismo ecosistema que NO son permisivas**, y conviene saberlo antes de elegir:
`transition-zero/tz-osemosys` (46 ★) y `OSeMOSYS/osemosys_global` (46 ★) son **AGPL-3.0**;
`NetZeroAtlantic/ACES-Temoa` es **GPL-2.0**. La ruta permisiva al modelado de expansión sigue siendo
`temoa` (MIT) / `calliope` (Apache-2.0) / `oemof-solph` (MIT), **con el coste de construir los datos
del país** — salvo en Italia, Europa y Canadá, donde MAHTEP y CANOE ya los publicaron bajo MIT.

### El quinto sitio donde buscar una licencia: un `LICENSE` que se parte por tipo de contenido

La regla de esta KB tenía cuatro lugares (`LICENSE*`, `COPYING`, el SPDX de `pyproject.toml`, un
`legal.html` dentro del árbol del paquete). `MAHTEP/TEMOA-Italy` añade el quinto: la API de GitHub
reporta `NOASSERTION` y el texto crudo dice *"TEMOA-Italy is released under two licenses, according
to the type of content"* — **CC-BY-4.0** para bases de datos (`*.sql`, `*.zip`), documentación y
figuras, y **MIT** para todo el código (`*.py`). Un gate automático de licencias lo habría
descartado, y es un modelo nacional europeo completo de una universidad politécnica.

**Regla operativa:** `NOASSERTION` en un **modelo energético nacional** casi siempre significa
licencia dual (datos vs. código), no ausencia de licencia. Leer el `LICENSE` crudo entero, no sus
primeras líneas: en TEMOA-Italy la parte MIT aparece **después** de la parte CC.

### Alemania: el único rescate institucional del barrido de normas de conexión

| Repo | Licencia | Descripción | ★ | Push | Región origen |
|------|----------|-------------|---|------|---------------|
| [KIT-IAI/PIDE](https://github.com/KIT-IAI/PIDE) | **MIT** (verificada en `LICENSE` crudo) | Simulación de integración de generación distribuida y control autónomo de potencia reactiva en redes de distribución (VDE-AR-N) | 5 | 2026-08-05 | EMEA |

Del Institute for Automation and Applied Informatics del Karlsruhe Institute of Technology. 5 ★ no es
tracción: vale como **referencia de método citable** en una propuesta alemana, no como dependencia.

## Fuentes de descubrimiento (para el próximo pase)

Catálogos curados que rinden más que cualquier búsqueda por buzzword:

| Repo | Licencia | Qué aporta | Stars |
|------|----------|-----------|-------|
| [protontypes/open-sustainable-technology](https://github.com/protontypes/open-sustainable-technology) | CC-BY-4.0 | Directorio y análisis del ecosistema open source en clima/energía/sostenibilidad | 2586 |
| [ps-wiki/best-of-ps](https://github.com/ps-wiki/best-of-ps) | CC-BY-SA-4.0 | Ranking semanal de librerías de análisis de sistemas de potencia | 297 |
| [open-energy-transition/Awesome-Electricity-Demand](https://github.com/open-energy-transition/Awesome-Electricity-Demand) | MIT | Recursos de demanda eléctrica horaria y sub-horaria | 74 |
| [zhgqcn/awesome-NILM-with-code](https://github.com/zhgqcn/awesome-NILM-with-code) | CC-BY-4.0 | Non-Intrusive Load Monitoring con código | 149 |
| [martymcenroe/best-of-pes-ai](https://github.com/martymcenroe/best-of-pes-ai) | CC-BY-SA-4.0 | Ranking de proyectos open source de IA/ML para los dominios de la IEEE Power & Energy Society; complementa `best-of-ps` con el eje de IA (añadido en el octavo pase) | 3 |
| [open-energy-transition/Awesome-Grid-Model-Data](https://github.com/open-energy-transition/Awesome-Grid-Model-Data) | ⚠️ **sin licencia** | Catálogo de datasets de red para probar interoperabilidad y reproducibilidad. Útil para orientarse; sin licencia no se redistribuye (octavo pase) | 80 |
| [DatariusAI/AI-in-Energy](https://github.com/DatariusAI/AI-in-Energy) | ⚠️ **sin licencia** | Hub de investigación y código de IA para energía refrescado a diario. Vale como *feed*, no como dependencia (octavo pase) | 0 |


## Añadidos del noveno pase (2026-11-20)

Todas las filas verificadas contra `search/repositories` el 2026-11-20; licencias `NOASSERTION`
resueltas leyendo `LICENSE` crudo en `raw.githubusercontent.com` probando `main`, `master` y
`develop` en ese orden.

### Protocolo vehículo↔cargador (ISO 15118): la mitad de la categoría está permisiva y viva, la otra mitad parada

| Repo | Licencia | Descripción | ★ | Forks | Push | Región origen |
|------|----------|-------------|---|-------|------|---------------|
| [ecog-io/iso15118](https://github.com/ecog-io/iso15118) | **Apache-2.0** | ISO 15118 **-2, -20, -8**: Plug & Charge y comunicación V2G | 250 | 142 | 2026-11-17 | EMEA |
| [ecog-io/josev](https://github.com/ecog-io/josev) | **Apache-2.0** | "Sistema operativo" comunitario para estaciones de carga V2G | 164 | 23 | 2026-11-16 | EMEA |
| [SwitchEV/RISE-V2G](https://github.com/SwitchEV/RISE-V2G) | **MIT** | Implementación de referencia histórica de la interfaz V2G | 261 | 95 | ⚠️ 2025-12-19 | EMEA |
| [matth-x/MicroOcpp](https://github.com/matth-x/MicroOcpp) | **MIT** | Cliente OCPP 1.6 / 2.0.1 **para microcontroladores** | 547 | 220 | ⚠️ 2025-12-04 | EMEA |

### Flexibilidad doméstica EMEA (EEBus / SPINE / S2)

| Repo | Licencia | Descripción | ★ | Forks | Push | Región origen |
|------|----------|-------------|---|-------|------|---------------|
| [enbility/eebus-go](https://github.com/enbility/eebus-go) | **MIT** | Stack EEBUS en Go | 123 | 53 | 2026-11-06 | EMEA |
| [NIBEGroup/openeebus](https://github.com/NIBEGroup/openeebus) | **Apache-2.0** | EEBUS (SHIP + SPINE) en C, de un fabricante de bombas de calor | 68 | 18 | 2026-11-12 | EMEA (Suecia) |
| [volschin/eebus-ha-bridge](https://github.com/volschin/eebus-ha-bridge) | **MIT** | Puente EEBUS → Home Assistant con API gRPC | 41 | 9 | 2026-11-19 | EMEA |
| [FlexMeasures/flexmeasures-s2](https://github.com/FlexMeasures/flexmeasures-s2) | **Apache-2.0** | Tooling de mensajes **S2 (EN 50491-12-2)** dentro de FlexMeasures | 2 | 0 | 2026-09-21 | EMEA |

### Ingeniería de subestación IEC 61850 (la configuración, no el runtime)

| Repo | Licencia | Descripción | ★ | Forks | Push | Región origen |
|------|----------|-------------|---|-------|------|---------------|
| [openscd/open-scd](https://github.com/openscd/open-scd) | **Apache-2.0** | Editor de **SCL (IEC 61850-6 Ed2)**: descripción de configuración de subestación | 145 | 53 | ⚠️ 2026-01-12 (229 issues) | EMEA |

**La licencia del stack 61850 se parte por capa:** runtime `libiec61850` **GPL-3.0**, ingeniería
`open-scd` **Apache-2.0**. Para un producto, la pieza enlazable es la de ingeniería.

### Forecasting de precio y foundation models de forecasting

| Repo | Licencia | Descripción | ★ | Forks | Push | Región origen |
|------|----------|-------------|---|-------|------|---------------|
| [jeslago/epftoolbox](https://github.com/jeslago/epftoolbox) | **Apache-2.0** | Benchmark abierto de **electricity price forecasting**: baseline obligatorio antes de prometer un modelo propio | 417 | 115 | 2026-05-18 | EMEA (España) |
| [alliander-opensource/s4casting](https://github.com/alliander-opensource/s4casting) | **MPL-2.0** | Time series foundation models para forecasting energético (**Alliander**) | 12 | 2 | **2026-11-20** | EMEA |
| [runyao-yu/PriceFM](https://github.com/runyao-yu/PriceFM) | ⚠️ **sin licencia** | Foundation model probabilístico de precio: 158 ★ y legalmente inusable | 158 | 13 | 2026-10-25 | — |

### Eólica: recurso, activo de referencia y análisis

| Repo | Licencia | Descripción | ★ | Forks | Push | Región origen |
|------|----------|-------------|---|-------|------|---------------|
| [IEAWindSystems/IEA-15-240-RWT](https://github.com/IEAWindSystems/IEA-15-240-RWT) | **Apache-2.0** | Turbina de referencia de **15 MW** de IEA Wind: activo canónico para dimensionar | 314 | 161 | 2026-10-21 | Global |
| [ebranlard/welib](https://github.com/ebranlard/welib) | **MIT** | Librería de análisis de turbinas y energía eólica (Python/Matlab) | 120 | 43 | 2026-11-10 | North America |

### Geotermia: corrección de inventario sobre T26 (eran tres repos usables, no uno)

| Repo | Licencia | Descripción | ★ | Forks | Push | Región origen |
|------|----------|-------------|---|-------|------|---------------|
| [MassimoCimmino/pygfunction](https://github.com/MassimoCimmino/pygfunction) | **BSD-3-Clause** | Factores de respuesta térmica (g-functions) de intercambiadores geotérmicos de pozo | 75 | 26 | 2026-09-12 | North America (Canadá) |
| [waiwera/waiwera](https://github.com/waiwera/waiwera) | LGPL-3.0 | Simulador paralelo de flujo geotérmico | 62 | 16 | **2026-11-20** | APAC (Nueva Zelanda) |

`pygfunction` es **más permisivo y más estrellado que `GEOPHIRES-X`** y T26 no lo tenía. La tesis de
T26 no cambia (base para estudio técnico-económico, no ecosistema de plataforma); cambia el
inventario.

### Carbono, semántica y seguridad de medición

| Repo | Licencia | Descripción | ★ | Forks | Push | Región origen |
|------|----------|-------------|---|-------|------|---------------|
| [thegreenwebfoundation/grid-intensity-go](https://github.com/thegreenwebfoundation/grid-intensity-go) | **Apache-2.0** | Intensidad de carbono como factor de decisión de dónde/cuándo correr cómputo (Go) | 84 | 10 | 2026-05-11 | EMEA |
| [JamesTwallin/GridSeis](https://github.com/JamesTwallin/GridSeis) | **MIT** | Predice intensidad de carbono desde **frecuencia de red** (FFT + gradient boosting) | 31 | 1 | 2026-11-04 | EMEA (UK) |
| [DataTreehouse/maplib](https://github.com/DataTreehouse/maplib) | **Apache-2.0** | Mapeo a grafos RDF: la pieza entre CIM/CGMES y una capa semántica consultable | 192 | 14 | **2026-11-20** | EMEA (Noruega) |
| [rsmusllp/termineter](https://github.com/rsmusllp/termineter) | **BSD-3-Clause** | Framework de pruebas de **seguridad de medidores inteligentes** | 281 | 106 | 2026-03-17 | North America |
| [WillCodeForCats/solaredge-modbus-multi](https://github.com/WillCodeForCats/solaredge-modbus-multi) | **Apache-2.0** | Integración Modbus/TCP completa de inversores SolarEdge | 343 | 29 | 2026-11-19 | North America |
| [argonne-citadel/grid-stix](https://github.com/argonne-citadel/grid-stix) | GPL-3.0 | Inteligencia de amenazas en formato **STIX** para dominio de red (**Argonne National Laboratory**). 2 ★: señal de dirección | 2 | 1 | 2026-08-19 | North America |

### Petrofísica / O&G: la capa de datos que faltaba

| Repo | Licencia | Descripción | ★ | Forks | Push | Región origen |
|------|----------|-------------|---|-------|------|---------------|
| [kinverarity1/lasio](https://github.com/kinverarity1/lasio) | **MIT** | Lectura/escritura de registros de pozo en formato **LAS** (Log ASCII Standard) | 411 | 175 | 2026-11-18 | APAC (Australia) |
| [agilescientific/welly](https://github.com/agilescientific/welly) | **Apache-2.0** | Carga de pozos, registros wireline, calidad de log y ciencia de datos de subsuelo | 381 | 141 | ⚠️ 2025-07-16 | North America |

Complementa T21 (el subsector O&G no es "todo GPL"): la **capa de datos** de subsuelo es MIT y
Apache, y es lo que un agente necesita leer antes de razonar.

### Anomalías ★/fork registradas (no citar como validados por comunidad)

- [`Ali-Marandi/grid-resilience`](https://github.com/Ali-Marandi/grid-resilience) — MIT, análisis de resiliencia N-1 basado en grafos, **108 ★ y 0 forks**.
- `KEV0143/Comparative-analysis-of-hourly-load-forecasting-using-PatchTST-TFT-NHiTS-and-CatBoost` — Apache-2.0, **1.764 ★ y 0 forks**.

Consistente con T19. Un repo con 1.764 estrellas y cero forks no lo usó nadie.

## La capa institucional norteamericana: EPRI, Grid Protection Alliance y Sandia (décimo pase, 2026-11-20)

> **Por qué estaba ausente.** Nueve pases buscaron por categoría y por norma. Estas tres
> organizaciones nombran sus herramientas por el **acrónimo interno del método** (`StorageVET`,
> `QuESt`, `openXDA`, `openMIC`, `ProGRESS`), así que ninguna consulta de categoría las devuelve.
> La consulta que funciona es `org:<nombre>`. Ver **T47**.
> Totales: `epri-dev` **59 repos**, `GridProtectionAlliance` **66**, portafolio energético de
> `sandialabs` **30**. Esta KB tenía **tres** (`gsf`, `openPDC`, `quest_planning`).

### EPRI — Electric Power Research Institute (`epri-dev`)

Perfil de licencia dominante: **BSD-3-Clause**. El archivo se llama `LICENSE.txt`, no `LICENSE`.

| Repo | Licencia | Para qué | ★ | Forks | Push | Región |
|------|----------|----------|---|-------|------|--------|
| [IEEE-2030.5-Client](https://github.com/epri-dev/IEEE-2030.5-Client) | **BSD-3-Clause** | Cliente **IEEE 2030.5**: el estándar de comunicación con DER de Norteamérica | 96 | 56 | ⚠️ 2023-02-27 | North America |
| [OpenDER](https://github.com/epri-dev/OpenDER) | **BSD-3-Clause** *(rescatada del `NOASSERTION`)* | Modelo de DER conforme a **IEEE 1547-2018** | 76 | 32 | 2025-06-23 | North America |
| [StorageVET-deprecated](https://github.com/epri-dev/StorageVET-deprecated) | **BSD-3-Clause** | Valoración de almacenamiento (StorageVET 2.0) | 64 | 24 | 2026-10-24 | North America |
| [OpenADR-Virtual-End-Node](https://github.com/epri-dev/OpenADR-Virtual-End-Node) | **BSD-3-Clause** | **VEN** OpenADR de referencia (lado del nodo) | 43 | 20 | ⚠️ 2023-04-20 | North America |
| [DLMS-COSEM](https://github.com/epri-dev/DLMS-COSEM) | **BSD-3-Clause** | Protocolo de datos de medidor **DLMS/COSEM**, permisivo | 40 | 18 | ⚠️ 2024-11-13 | Global |
| [US-REGEN](https://github.com/epri-dev/US-REGEN) | **BSD-3-Clause** | Modelo regional de economía, GEI y energía de EE. UU. | 24 | 4 | 2025-05-27 | North America |
| [Risk-Screening-Tool](https://github.com/epri-dev/Risk-Screening-Tool) | **BSD-3-Clause** | Cribado de riesgo | 14 | 3 | 2026-10-31 | North America |
| [dlms-cim](https://github.com/epri-dev/dlms-cim) | **BSD-3-Clause** | Traducción **DLMS/COSEM → CIM**: el puente de un MDM | 8 | 3 | ⚠️ 2021-01-24 | Global |
| [ES-CIM](https://github.com/epri-dev/ES-CIM) | **Apache-2.0** | Energy Supply Common Information Model | 7 | 4 | ⚠️ 2022-12-19 | Global |
| [DER-VET](https://github.com/epri-dev/DER-VET) | **BSD-3-Clause** | Valoración de DER | 6 | 4 | 2026-10-21 | North America |
| [dlms-access-point](https://github.com/epri-dev/dlms-access-point) | **BSD-3-Clause** | *Access point* DLMS/COSEM de referencia. Fork:★ = **2,0** | 5 | 10 | 2025-05-27 | Global |
| [plexos2duckdb](https://github.com/epri-dev/plexos2duckdb) | **BSD-3-Clause** | Soluciones **PLEXOS** → DuckDB: salida de la herramienta propietaria de planificación | 5 | 2 | 2026-11-04 | North America |
| [SPI-Tool](https://github.com/epri-dev/SPI-Tool) | **BSD-3-Clause** | Stochastic Planning Inputs Tool | 1 | 0 | 2026-11-14 | North America |
| [Universal-Semantic-Standard-Test-Harness](https://github.com/epri-dev/Universal-Semantic-Standard-Test-Harness) | **BSD-3-Clause** | Banco de pruebas de interoperabilidad semántica | 0 | 1 | 2026-08-18 | Global |

⚠️ **Bloqueados por licencia en la misma organización** (no usar): `DER-VET-GUI` (5 ★, sin
licencia), `c12test` (12 ★, `NOASSERTION`, conformidad **ANSI C12**), `PV-BESS-Hybrid` (23 ★, sin
licencia), `OpenDSS-C` (7 ★, sin licencia).

### Grid Protection Alliance (`GridProtectionAlliance`) — el stack de datos operativos, MIT y vivo

Los diez repos de abajo tuvieron push entre junio y **noviembre de 2026**.

| Repo | Licencia | Para qué | ★ | Forks | Push | Región |
|------|----------|----------|---|-------|------|--------|
| [openHistorian](https://github.com/GridProtectionAlliance/openHistorian) | **MIT** | **Historiador de series temporales** de red: el sustituto abierto de un PI System | 207 | 60 | 2026-11-15 | North America |
| [gsf](https://github.com/GridProtectionAlliance/gsf) *(ya catalogado)* | **MIT** | Grid Solutions Framework | 179 | 76 | 2026-11-13 | North America |
| [openPDC](https://github.com/GridProtectionAlliance/openPDC) *(ya catalogado)* | **MIT** | Concentrador de datos fasoriales | 159 | 67 | 2026-11-15 | North America |
| [PTPSync](https://github.com/GridProtectionAlliance/PTPSync) | **MIT** | Sincronización **PTP**: base de toda medida fasorial | 97 | 26 | 2026-11-15 | North America |
| [osisoftpi-grafana](https://github.com/GridProtectionAlliance/osisoftpi-grafana) | **Apache-2.0** | Plugin Grafana para **OSIsoft PI**: puente desde el histórico propietario instalado | 65 | 36 | 2026-11-16 | North America |
| [PMUConnectionTester](https://github.com/GridProtectionAlliance/PMUConnectionTester) | **MIT** | Verificación de flujos de sincrofasores | 29 | 14 | 2026-06-04 | North America |
| [PQDashboard](https://github.com/GridProtectionAlliance/PQDashboard) | **BSD-3-Clause** | Calidad de onda a escala de sistema. ⚠️ 21 issues | 23 | 12 | 2026-08-10 | North America |
| [openXDA](https://github.com/GridProtectionAlliance/openXDA) | **MIT** | **Analítica de perturbaciones** extensible | 20 | 17 | 2026-11-19 | North America |
| [openMIC](https://github.com/GridProtectionAlliance/openMIC) | **MIT** | **Meter Information Collection**: recolección de datos de medidor | 18 | 15 | 2026-11-15 | North America |
| [openECA](https://github.com/GridProtectionAlliance/openECA) | **MIT** | Control y analítica extensible. ⚠️ **20 issues** | 16 | 8 | 2026-11-15 | North America |
| [SIEGate](https://github.com/GridProtectionAlliance/SIEGate) | **MIT** | Gateway seguro de intercambio entre control rooms | 9 | 6 | 2026-11-15 | North America |

### Sandia National Laboratories (`sandialabs`) — cuatro licencias rescatadas, una bloqueada

La API reporta `NOASSERTION` en todo el portafolio porque el `LICENSE` abre con el preámbulo de
contrato **DE-NA0003525 (NTESS)** antes del otorgamiento. El otorgamiento es estándar. Ver **T46**.

| Repo | Licencia real (leída en crudo) | Para qué | ★ | Forks | Push | Región |
|------|-------------------------------|----------|---|-------|------|--------|
| [snl-quest](https://github.com/sandialabs/snl-quest) | **BSD-3-Clause** | **QuESt**: plataforma de análisis de almacenamiento. ⚠️ **44 issues** | 162 | 53 | 2026-11-09 | North America |
| [snl-pstess](https://github.com/sandialabs/snl-pstess) | **MIT** | Power and Energy Storage Systems Toolbox | 40 | 7 | 2026-01-20 | North America |
| [snl-progress](https://github.com/sandialabs/snl-progress) | **BSD-3-Clause** | **ProGRESS**: fiabilidad probabilística de red con almacenamiento | 24 | 10 | 2026-09-25 | North America |
| [pvOps](https://github.com/sandialabs/pvOps) | **BSD-3-Clause** | O&M de fotovoltaica: investigación de operaciones sobre datos de planta | 22 | 12 | ⚠️ 2025-09-12 | North America |
| [quest_planning](https://github.com/sandialabs/quest_planning) *(ya catalogado)* | **NOASSERTION** | Expansión de capacidad a largo plazo | 21 | 3 | 2026-11-19 | North America |

⚠️ [`sandialabs/OpenCSP`](https://github.com/sandialabs/OpenCSP) (13 ★, **20 forks**, 91 issues,
push 2026-09-17) — solar de concentración, **sin archivo de licencia en `main`**. Es la única base
abierta de CSP que ha encontrado esta KB y está bloqueada por permiso, no por calidad.

## La familia `oemof`: 18 repos, 15 MIT (décimo pase, 2026-11-20)

Mismo patrón que `open-energy-transition` en el pase 8, ahora en EMEA. La KB tenía `oemof-solph`.

| Repo | Licencia | Para qué | ★ | Forks | Push | Región |
|------|----------|----------|---|-------|------|--------|
| [tespy](https://github.com/oemof/tespy) | **MIT** | **Thermal Engineering Systems in Python**: ciclos térmicos, bombas de calor, plantas. Más estrellado que `oemof-solph` | 440 | 150 | 2026-11-19 | EMEA |
| [oemof-demand](https://github.com/oemof/oemof-demand) | **MIT** | Perfiles horarios de demanda de calor y electricidad desde valores anuales | 76 | 46 | 2026-10-22 | EMEA |
| [DHNx](https://github.com/oemof/DHNx) | **MIT** | Optimización y simulación de **redes de calor de distrito**. ⚠️ 35 issues | 47 | 16 | 2026-11-14 | EMEA |
| [cydets](https://github.com/oemof/cydets) | **MIT** | Detección de ciclos en series temporales (ciclado de batería) | 41 | 6 | ⚠️ 2022-12-01 | EMEA |
| [oemof-thermal](https://github.com/oemof/oemof-thermal) | **MIT** | Componentes térmicos para oemof | 36 | 15 | ⚠️ 2025-05-26 | EMEA |
| [exerpy](https://github.com/oemof/exerpy) | **MIT** | Análisis **exergético** desde entrada tabular | 22 | 9 | 2026-11-19 | EMEA |

⚠️ **Archivados, y ninguna consulta lo advierte**: [`feedinlib`](https://github.com/oemof/feedinlib)
(MIT, **117 ★, 43 forks**, modelos PV) y [`marketlib`](https://github.com/oemof/marketlib) (MIT,
16 ★). Para generación PV la pieza viva sigue siendo `pvlib-python`.

## Calor de distrito: la categoría ausente que domina el norte de EMEA (décimo pase, 2026-11-20)

| Repo | Licencia | Para qué | ★ | Forks | Push | Región |
|------|----------|----------|---|-------|------|--------|
| [oemof/DHNx](https://github.com/oemof/DHNx) | **MIT** | Optimización y simulación de red de calor | 47 | 16 | 2026-11-14 | EMEA |
| [jylambert/topotherm](https://github.com/jylambert/topotherm) | **MIT** | Optimización de **topología** de red de calor (TU München) | 37 | 11 | 2026-10-06 | EMEA |
| [raomin/ESPAltherma](https://github.com/raomin/ESPAltherma) | **MIT** | Lectura de bomba de calor **Daikin Altherma** por ESP32. Fork:★ = 0,35 | 540 | 188 | 2026-11-18 | EMEA |

⚠️ [`idiap/pydhn`](https://github.com/idiap/pydhn) (23 ★, Idiap Research Institute) — **sin
licencia**. Bloqueado por permiso.

**Veredicto honesto:** dos repos MIT de optimización de red de calor (47 ★ y 37 ★) son base para un
**estudio**, no para una plataforma. Pero la KB no tenía ninguno, y el calor de distrito es el vector
de descarbonización dominante en Escandinavia, Alemania, Polonia y los bálticos.

## Transporte de datos ENTSO-E: EDX y OPDM, MIT, una sola persona (décimo pase, 2026-11-20)

El pase 7 catalogó la **tubería** CGMES. Esto es el **transporte**: cómo se mueven de verdad los
modelos entre TSOs europeos.

| Repo | Licencia | Para qué | ★ | Forks | Push | Región |
|------|----------|----------|---|-------|------|--------|
| [Haigutus/USVDM](https://github.com/Haigutus/USVDM) | **MIT** | Uso e intercambio de CIM. Fork:★ = **0,9** | 10 | 9 | 2026-08-08 | EMEA |
| [Haigutus/cim-bench](https://github.com/Haigutus/cim-bench) | **MIT** | **Benchmarking de herramientas CIM** | 10 | 5 | 2026-07-16 | EMEA |
| [Haigutus/EDX](https://github.com/Haigutus/EDX) | **MIT** | API SOAP de **EDX (ENTSO-E Data Exchange)** | 7 | 2 | 2025-12-07 | EMEA |
| [Digital4Grids/Bridge_energy_schemas](https://github.com/Digital4Grids/Bridge_energy_schemas) | **MIT** | Esquemas CIM de referencia del Bridge Data Working Group | 5 | 2 | 2026-11-19 | EMEA |
| [Haigutus/triplets](https://github.com/Haigutus/triplets) | **MIT** | XML/RDF → pandas/polars/**DuckDB**. ⚠️ 32 issues | 3 | 1 | 2026-11-18 | EMEA |
| [Haigutus/OPDM](https://github.com/Haigutus/OPDM) | **MIT** | API del **Operational Planning Data Management** de ENTSO-E | 2 | 2 | 2025-05-21 | EMEA |

⚠️ **Riesgo de bus único, declarado:** cinco de los seis son de **una cuenta individual** y tienen
2-10 estrellas. Es la pieza que hace operable el CGMES europeo y el punto de fallo más concentrado de
esta KB. Usar como **acelerador internalizado**, no como dependencia de producción sin plan propio.

## Sistema eléctrico de Ecuador: primera aparición de LATAM-Andina (décimo pase, 2026-11-20)

| Repo | Licencia | Para qué | ★ | Forks | Push | Región |
|------|----------|----------|---|-------|------|--------|
| [wilianguamancuenca/EC-PowerSystems](https://github.com/wilianguamancuenca/EC-PowerSystems) | **MIT** | Información y material del sistema eléctrico ecuatoriano. Fork:★ = **1,86**, el ratio más alto medido en este pase | 21 | 39 | ⚠️ 2024-05-02 | LATAM |

Añade **Ecuador** a la credencial LATAM verificable (Brasil, Colombia, Chile, México). **Argentina
sigue en cero por sexta medición consecutiva.**


---
*Ver también `verticals/solutions.md` para plataformas verticales completas.*

## Co-simulación, nuclear, eólica y DLR: el barrido por institución, ronda 2 (undécimo pase, 2026-11-20)

El pase 10 barrió las instituciones norteamericanas de red (`epri-dev`, `GridProtectionAlliance`,
`sandialabs`). Este pase barrió la capa que quedaba: **laboratorio nacional de propósito general** y
**TSO europeo que publica código**. Son seis organizaciones (`GMLC-TDC`, `idaholab`, `statnett`,
`DTUWindEnergy`, `pnnl`, `openenergymonitor`), y la pieza más importante llevaba once pases ausente.

### El bus de co-simulación que faltaba bajo toda esta KB

| Repo | Licencia | ★ / Forks | Push | Qué aporta | Región |
|------|----------|-----------|------|------------|--------|
| [GMLC-TDC/HELICS](https://github.com/GMLC-TDC/HELICS) | **BSD-3-Clause** | 178 / 54 | 2026-11-20 | *Hierarchical Engine for Large-scale Infrastructure Co-Simulation*: acopla transmisión, distribución, comunicaciones y mercado en un mismo experimento. Motor del **Grid Modernization Lab Consortium** del DOE. ⚠️ 96 issues | North America |

Esta KB tenía `gridlab-d`, `pandapower`, `powsybl` y una sección de co-simulación — **y no tenía el
bus que los conecta**. Se escapó porque su nombre no contiene ninguna palabra del dominio y su
organización se llama por el acrónimo del consorcio. Es la dependencia natural de cualquier receta que
combine un simulador de distribución con uno de transmisión.

### Nuclear: la fila que el pase 10 cerró en falso

| Repo | Licencia | ★ / Forks | Push | Qué aporta | Región |
|------|----------|-----------|------|------------|--------|
| [idaholab/raven](https://github.com/idaholab/raven) | **Apache-2.0** | 274 / 151 | 2026-11-19 | **RAVEN**: riesgo probabilístico y cuantificación de incertidumbre; envoltorio estadístico sobre MOOSE. ⚠️ 197 issues | North America |
| [idaholab/DeepLynx](https://github.com/idaholab/DeepLynx) | **MIT** *(rescatada en crudo)* | 102 / 36 | 2026-10-30 | Almacén de datos de **gemelo digital** orientado a grafo para integración de datos de ingeniería | North America |
| [idaholab/MontePy](https://github.com/idaholab/MontePy) | **MIT** | 68 / 32 | 2026-11-19 | Lectura/escritura de *inputs* MCNP en Python | North America |
| [idaholab/STIG](https://github.com/idaholab/STIG) | **BSD-3-Clause** | 102 / 32 | 2026-09-30 | *Structured Threat Intelligence Graph* (STIX): inteligencia de amenazas en grafo | North America |
| [idaholab/moose](https://github.com/idaholab/moose) | LGPL-2.1 | 2409 / 1282 | 2026-11-20 | Entorno multifísica. **Enlazable, no incrustable** sin análisis de copyleft | North America |
| [idaholab/virtual_test_bed](https://github.com/idaholab/virtual_test_bed) | ⚠️ **CC-BY-4.0** | 81 / **103** | 2026-11-19 | Modelos de reactores avanzados (microrreactor, SFR, HTGR, MSR) para MOOSE. Licencia de **datos/documentación**, no de software | North America |

**Cómo proponer esta fila sin exagerarla:** `raven` + `MontePy` + `DeepLynx` son permisivos y
proponibles. `moose` y `mastodon` son LGPL-2.1. `virtual_test_bed` es CC-BY-4.0: son *modelos*, y de
una licencia CC **no se hereda permiso de software**. El gap nuclear deja de ser de oferta y pasa a
ser de licencia.

### Dynamic line rating: la norma implementada, por un TSO, en MIT

| Repo | Licencia | ★ / Forks | Push | Qué aporta | Región |
|------|----------|-----------|------|------------|--------|
| [statnett/linerate](https://github.com/statnett/linerate) | **MIT** | 8 / 3 | **2026-11-20** | Ampacidad de líneas aéreas: una función pura por cada ecuación de **CIGRE TB 601**, más CIGRE TB 207 e **IEEE 738**; solver de bisección vectorizado; tipos de conductor, vano y meteorología. Reproduce el *Example B* (pp. 79-81) de CIGRE TB 601. ⚠️ 7 issues | EMEA |
| [statnett/cimsparql](https://github.com/statnett/cimsparql) | **MIT** | 10 / 7 | 2026-11-16 | Consulta de modelos **CIM** por SPARQL desde Python. Mitad ejecutable del patrón NL→CIM. ⚠️ 9 issues | EMEA |

⚠️ [`statnett/Nordic44`](https://github.com/statnett/Nordic44) (modelo sintético de la red nórdica,
6 ★, 29 issues) es **CC-BY-NC-SA-4.0** — la API dice `NOASSERTION`. **NonCommercial: no usable en
encargo de cliente.**

### Eólica: diseño de parque y control de planta

| Repo | Licencia | ★ / Forks | Push | Qué aporta | Región |
|------|----------|-----------|------|------------|--------|
| [DTUWindEnergy/WindGym](https://github.com/DTUWindEnergy/WindGym) | **MIT** | 59 / 5 | 2026-11-19 | Entorno de **RL para control de parque eólico**. El único del clúster con tracción y actividad | EMEA |
| [DTUWindEnergy/TopFarm2](https://github.com/DTUWindEnergy/TopFarm2) | **MIT** | 18 / 14 | 2026-07-16 | Optimización de **layout** de parque | EMEA |
| [DTUWindEnergy/OptiWindNet](https://github.com/DTUWindEnergy/OptiWindNet) | **MIT** | 14 / 2 | 2026-10-19 | Optimización de la **red de colección** interna | EMEA |
| [DTUWindEnergy/PyWake](https://github.com/DTUWindEnergy/PyWake) | ⚠️ **sin archivo de licencia** en `main`, `master` ni `develop` | 85 / 28 | 2024-11-25 | Modelo de **estela**. El más citado del clúster y **no proponible** | EMEA |

⚠️ **Advertencia estructural, no anecdótica:** `TopFarm2`, `OptiWindNet`, `WindEnergyToolbox` y
`WindGym` **declaran en su propia descripción de API ser "Mirror of
https://gitlab.windenergy.dtu.dk/..."**. El repositorio canónico de la ingeniería eólica europea está
en un GitLab autoalojado; GitHub indexa espejos, **y a veces el espejo pierde la licencia** — que es
precisamente lo que le ocurre a `PyWake`. Antes de descartar una pieza europea por "sin licencia",
hay que ir al GitLab de origen.

### PNNL: aprendizaje con restricciones físicas y ACOPF en GPU

| Repo | Licencia | ★ / Forks | Push | Qué aporta | Región |
|------|----------|-----------|------|------------|--------|
| [pnnl/neuromancer](https://github.com/pnnl/neuromancer) | **Battelle — permisiva tipo BSD-3, no SPDX** | 1399 / 190 | 2026-10-22 | Programación diferenciable: control predictivo y aprendizaje **con restricciones físicas**. El de más estrellas del pase | North America |
| [pnnl/ExaGO](https://github.com/pnnl/ExaGO) | **Battelle — misma licencia** | 93 / 16 | 2026-03-23 | **ACOPF en GPU/HPC**, multiperiodo y estocástico | North America |

⚠️ **Acotación que matiza T46 y que importa en un SoW:** la API dice `NOASSERTION`; el texto en crudo
es la licencia propia de **Battelle Memorial Institute**, que concede uso, copia, modificación,
sublicencia y venta con retención de aviso y cláusula de no-uso-del-nombre. Es **permisiva en
sustancia, equivalente a BSD-3 — pero no es un identificador SPDX**, no pasará un escáner automático
de licencias y requiere visto bueno legal explícito. "Rescatada como permisiva no estándar" no es lo
mismo que "rescatada como BSD-3".

## El stack del mercado eléctrico australiano: la región que esta KB tenía con dos repos y tiene treinta (duodécimo pase, 2026-11-20)

Hasta este pase, APAC en esta KB eran esencialmente `unsw-ceem/nemseer`, `bje-/nemo` y
`pypsa/pypsa-china`. El barrido por institución —el método de los pases 10 y 11, aplicado esta vez al
**operador de mercado australiano (AEMO) y a su entorno académico**— abre dos organizaciones enteras
que ninguna consulta genérica había devuelto.

Y abre con una condición de licencia que **decide la arquitectura de cualquier proyecto APAC**: ver
la frontera al final de la sección y **T32**.

### `Open-ISP`: el Integrated System Plan de AEMO, reimplementado en abierto

AEMO **no publica** su modelo. `Open-ISP` reimplementa su metodología y sus datasets. Los tres repos
con contenido están **todos bajo GPL-3.0**:

| Repo | Licencia | ★ / forks | Push | Qué es |
|---|---|---|---|---|
| [Open-ISP/ISPyPSA](https://github.com/Open-ISP/ISPyPSA) | **GPL-3.0** | 31 / 8 | **2026-11-20** | Modelo de expansión de capacidad sobre **PyPSA** siguiendo la metodología y las asunciones del **Integrated System Plan** de AEMO |
| [Open-ISP/isp-trace-parser](https://github.com/Open-ISP/isp-trace-parser) | **GPL-3.0** | 19 / 4 | 2026-11-16 | Reformatea y sirve las series temporales de demanda, solar y viento que usa AEMO |
| [Open-ISP/isp-workbook-parser](https://github.com/Open-ISP/isp-workbook-parser) | **GPL-3.0** | 12 / 6 | 2026-11-16 | Lee los datos del **IASR** (Inputs, Assumptions and Scenarios Report) desde los Excel de AEMO |

Los otros cinco repos de la organización son infraestructura de proyecto (`project-planning`,
`dev-practices`, `template-repository`, `open-isp-docs`, `.github`) y no aportan código reutilizable.

**Por qué importa que exista `isp-workbook-parser`:** es el repo menos vistoso de los tres y el que
más tiempo ahorra. El IASR de AEMO se publica como libro de Excel; convertir eso en datos utilizables
es exactamente el trabajo sucio que un engagement paga dos veces si no sabe que ya está hecho. Mismo
patrón que `pudl` en North America.

**Nota de actividad:** `ISPyPSA` tenía push **el mismo día de este pase**. La organización está viva,
no es un archivo.

### `UNSW-CEEM`: la capa de datos y de despacho del NEM (29 repos, barridos)

El Collaboration on Energy and Environmental Markets de la UNSW es, de hecho, el proveedor de datos
abiertos del NEM. Lo relevante, con licencia **resuelta fichero a fichero** (ver agents/top.md §2 del
duodécimo pase):

| Repo | Licencia | ★ / forks | Push | Qué es |
|---|---|---|---|---|
| [UNSW-CEEM/NEMOSIS](https://github.com/UNSW-CEEM/NEMOSIS) | **GPL-3.0-or-later** ⚠️ la API dice `NOASSERTION` | **113** / 39 | 2026-10-05 | **La capa estándar de acceso** a datos históricos publicados por AEMO. El repo más estrellado del stack |
| [UNSW-CEEM/nempy](https://github.com/UNSW-CEEM/nempy) | **BSD-3-Clause** | 71 / 36 | 2025-10-22 | Modela el **procedimiento de despacho** del NEM. Permisivo |
| [UNSW-CEEM/NEMSEER](https://github.com/UNSW-CEEM/NEMSEER) | **GPL-3.0** | 39 / 9 | 2026-11-16 | Descarga y maneja los **pronósticos** de AEMO (pre-dispatch, PASA) |
| [UNSW-CEEM/NEMED](https://github.com/UNSW-CEEM/NEMED) | **BSD-3-Clause** | 15 / 7 | 2024-05-20 | Datos de **emisiones** del NEM. Permisivo |
| [UNSW-CEEM/nem-bidding-dashboard](https://github.com/UNSW-CEEM/nem-bidding-dashboard) | **BSD-3-Clause** | 11 / 5 | 2023-08-01 | Visualización de datos de **puja**. Permisivo, pero parado desde 2023 |
| [UNSW-CEEM/DER_disturbance_analysis](https://github.com/UNSW-CEEM/DER_disturbance_analysis) | **MIT** | 6 / 1 | 2024-04-29 | Respuesta de PV y DER ante **perturbaciones del sistema**. Permisivo |
| [UNSW-CEEM/TDA_Python](https://github.com/UNSW-CEEM/TDA_Python) | sin licencia ⚠️ | 8 / 2 | 2023-03-03 | Diseño y análisis de **tarifas**. **Bloqueado** (T20) |
| [UNSW-CEEM/market-control-room](https://github.com/UNSW-CEEM/market-control-room) | **MIT** | 2 / 2 | 2022-12-08 | Explorador web de resultados de simulación de mercado. Permisivo, inactivo |

`UNSW-CEEM/tm_solarshift` (simulación térmica de calentadores eléctricos domésticos) y
`Pacific_Islands_Energy_Balance` (datos energéticos de países insulares del Pacífico — único repo de
esta KB que cubre esa subregión) existen **sin licencia declarada**: interesantes, bloqueados.

### ⚠️ La frontera de licencia del NEM, que es una decisión de arquitectura y no una nota al pie

**Lo que un proyecto australiano puede embeber en un entregable propietario:** `nempy` (despacho),
`NEMED` (emisiones), `nem-bidding-dashboard`, `DER_disturbance_analysis`, `market-control-room` —
BSD-3 y MIT.

**Lo que no puede embeber:** `NEMOSIS` (acceso a datos), `NEMSEER` (pronósticos), y los tres de
`Open-ISP` (expansión de capacidad) — **GPL-3.0**.

El reparto es cruel, porque **el GPL cae justo sobre la capa de entrada de datos**: no se puede
construir un producto cerrado del NEM sin tocar `NEMOSIS`. La salida arquitectónica —y es la única
limpia— es **aislar GPL detrás de un proceso o servicio separado** (contenedor propio, interfaz de
datos, sin enlazado), y mantener la lógica propietaria del cliente al otro lado de esa frontera. Es
exactamente la "regla de arquitectura que atraviesa todas las recetas" de compose/patterns.md,
aplicada a una región entera. Ver **Receta 31** y **T32**.

## Herramientas de simulación publicadas por TSOs nórdicos (duodécimo pase)

El barrido de TSOs europeos del pase 11 cubrió Statnett (Noruega). Este pase cubre **Energinet
(Dinamarca)**, y la organización `Energinet-SimTools` tiene exactamente dos repos con contenido — con
**licencias opuestas**, que es el hallazgo:

| Repo | Licencia | ★ / forks | Push | Qué es |
|---|---|---|---|---|
| [Energinet-SimTools/IMTB](https://github.com/Energinet-SimTools/IMTB) | **MPL-2.0** ✅ (la API dice `NOASSERTION`; la MPL está escrita en Markdown) | 41 / 10 | 2026-08-18 | **Immittance Measurement ToolBox**: medida de inmitancia para estudios de estabilidad |
| [Energinet-SimTools/MTB](https://github.com/Energinet-SimTools/MTB) | ⛔ **NO es OSI — permiso revocable** | **83** / 24 | 2026-11-19 | **Model Test Bench**: automatiza estudios de cumplimiento de red en **PSCAD** y **PowerFactory** |

**`IMTB` es usable** (MPL-2.0, copyleft por archivo, enlazable desde código propietario).

**`MTB` no lo es, y es el más estrellado de los dos.** Su `LICENSE.md` no nombra licencia alguna:
concede *"a worldwide, non-exclusive, non-payable right to use, modify and distribute"* y acto
seguido declara que **"Energinet may withdraw or modify the right to use, modify and distribute"**,
reteniendo toda la propiedad intelectual. Un permiso revocable no es open source y no sostiene un
entregable de cliente. **Úsese como especificación de los requisitos de prequalificación de
Energinet** —que es su función real— sin incorporar el código. Ver agents/top.md §3 y **T33**.

Advertencia adicional sobre los dos: ambos orquestan **PSCAD** y **PowerFactory**, que son
**comerciales**. El repo es abierto; el simulador que necesita, no. Mismo patrón que
`PowerAgentBench-Dyn` sobre PowerFactory.

## Acceso unificado a datos de mercado europeos: la pieza permisiva que faltaba (duodécimo pase)

| Repo | Licencia | ★ / forks | Push | Qué es |
|---|---|---|---|---|
| [AlexanderHoogsteyn/ClariGrid](https://github.com/AlexanderHoogsteyn/ClariGrid) | **Apache-2.0** ✅ (la API dice `NOASSERTION`) | 3 / 0 | 2026-11-19 | Interfaz Python **única y estable** sobre datos de mercado de varias fuentes europeas; devuelve siempre `pandas.DataFrame` con husos horarios, nombres de columna y unidades normalizados |

Complementa, no sustituye, a `entsoe-py` y a la capa CGMES del séptimo pase: lo que aporta es
**normalización entre fuentes heterogéneas** (incluye conector de Fingrid, que requiere clave de API
gratuita). Es de autor individual y 3 ★ — **patrón a copiar antes que dependencia a asumir**, con el
mismo criterio que la cola larga de MCP.

## ⚠️ Corrección de inventario: `Open-Power-System-Data` está congelado desde 2020

Aparece en toda bibliografía europea de datos abiertos y conviene fijar su estado real, porque un
engagement que lo tome como fuente viva se lleva un dato de hace seis años:

| Repo | Licencia | ★ | Último push |
|---|---|---|---|
| [Open-Power-System-Data/time_series](https://github.com/Open-Power-System-Data/time_series) | MIT | 152 | **2020-10-06** |
| [Open-Power-System-Data/conventional_power_plants](https://github.com/Open-Power-System-Data/conventional_power_plants) | MIT | 54 | **2020-10-01** |
| [Open-Power-System-Data/national_generation_capacity](https://github.com/Open-Power-System-Data/national_generation_capacity) | MIT | 18 | **2020-10-01** |
| [Open-Power-System-Data/renewable_power_plants](https://github.com/Open-Power-System-Data/renewable_power_plants) | MIT | 70 | **2020-08-26** |
| [Open-Power-System-Data/weather_data](https://github.com/Open-Power-System-Data/weather_data) | MIT | 66 | **2019-04-09** |

Licencia impecable (MIT, los cinco), **datos muertos**. Ninguno está marcado como archivado, así que
no hay señal automática: el único indicador es la fecha. Para series vivas, usar `entsoe-py`,
`ClariGrid`, `gridstatus` o `rebase-energy/energydatamodel`. Para **datos históricos reproducibles
hasta 2020 con licencia limpia**, siguen siendo la mejor fuente que existe — ese es su uso legítimo.

## Capa de medición y modelo de datos de DER (añadida en el decimotercer pase, 2026-11-20)

Esta KB tenía el **motor** de red, los **entornos RL**, los **protocolos de carga** y la **capa
agéntica**. Faltaba el cimiento de abajo: **cómo se lee el medidor y el inversor, y con qué modelo de
datos**. Sin esta capa, un piloto de agente se queda en simulación; con ella, toca hardware real del
cliente. Se abrió con tres términos de **protocolo** (`SunSpec`, `IEC 62056`, `SAREF`), aplicando la
regla del pase 8 — *buscar el protocolo máquina-a-máquina, no la norma documental de cumplimiento*.

Todas las filas verificadas por consulta `repo:` exacta contra `search/repositories` el 2026-11-20.
Ninguna archivada.

### Modelo de datos normativo de DER e inversores

| Repo | Licencia | ★ | Forks | Último push | Por qué es cimiento |
|---|---|---|---|---|---|
| [sunspec/models](https://github.com/sunspec/models) | **Apache-2.0** | 135 | 67 | 2026-08-20 | **Definiciones de modelos de la propia alianza SunSpec.** Es el diccionario de datos normativo de inversores y DER: convierte "registro Modbus 40072" en un campo con semántica. Pieza de referencia, no implementación de un tercero |
| [sunspec/pysunspec2](https://github.com/sunspec/pysunspec2) | **Apache-2.0** | 76 | 32 | 2026-10-21 | Librería Python **oficial** de la alianza para hablar con dispositivos SunSpec por Modbus TCP/RTU |
| [volkszaehler/mbmd](https://github.com/volkszaehler/mbmd) | **BSD-3-Clause** | 281 | 95 | 2026-11-09 | *ModBus Measurement Daemon* en Go: un demonio, no una librería — se despliega como servicio y publica lecturas. El camino más corto a telemetría continua |
| [WillCodeForCats/solaredge-modbus-multi](https://github.com/WillCodeForCats/solaredge-modbus-multi) | **Apache-2.0** | 343 | 29 | 2026-11-19 | Integración SolarEdge multi-inversor por Modbus/TCP. **Sustituto limpio** de `binsentsu/home-assistant-solaredge-modbus` (420 ★, **sin licencia**) |
| [CJNE/ha-sunspec](https://github.com/CJNE/ha-sunspec) | **MIT** | 90 | 27 | 2026-11-19 | SunSpec sobre Home Assistant: banco de pruebas con inversor real en horas, no semanas |

### Lectura de medidor (IEC 62056 / DLMS-COSEM / OBIS / P1)

| Repo | Licencia | ★ | Forks | Último push | Por qué es cimiento |
|---|---|---|---|---|---|
| [marq24/ha-tibber-pulse-local](https://github.com/marq24/ha-tibber-pulse-local) | **Apache-2.0** | 297 | 20 | 2026-11-08 | Lectura **local, sin nube**, por LAN. **0 issues abiertas** — el repo más limpio de esta capa. Demuestra el patrón "el dato del medidor no sale de casa", que es el argumento de privacidad en EMEA |
| [pwitab/iec62056-21](https://github.com/pwitab/iec62056-21) | **BSD-3-Clause** | 89 | 25 | 2026-04-13 | Implementación Python de **IEC 62056-21** (antes IEC 1107). Implementa **el estándar**, no un fabricante: es lo que la hace cimiento y no integración |
| [lvzon/dsmr-p1-parser](https://github.com/lvzon/dsmr-p1-parser) | **Apache-2.0** | 60 | 14 | 2026-02-27 | Parser en C generado con Ragel del puerto **P1** DSMR y telegramas IEC 62056-21. Para firmware y *edge*, donde Python no entra. **Sustituto limpio** de `arduino-dsmr` (145 ★, sin licencia, parado en 2023) |
| [Apollon77/smartmeter-obis](https://github.com/Apollon77/smartmeter-obis) | **MIT** | 57 | 20 | 2026-06-04 | Normaliza varios protocolos de medidor que siguen la lógica de números **OBIS**. Es la capa de traducción que evita escribir un adaptador por fabricante |

### Ontología y grafo semántico de energía

| Repo | Licencia | ★ | Forks | Último push | Por qué es cimiento |
|---|---|---|---|---|---|
| [JBjoernskov/Twin4Build](https://github.com/JBjoernskov/Twin4Build) | **MIT** | 31 | 13 | 2026-11-18 | Gemelo digital de edificio con modelos **diferenciables** e integración con **modelos semánticos**. La **única pieza encontrada que une ontología y simulación dinámica**: permite que un agente razone sobre el modelo y además lo simule |
| [NeverBlink-OSS/saref-linkml](https://github.com/NeverBlink-OSS/saref-linkml) | **BSD-3-Clause** | 11 | 1 | 2026-11-09 | **SAREF** —el estándar semántico europeo de energía— expresado en **LinkML**, de donde se generan esquemas y código. Es el puente entre una ontología OWL y un *pipeline* de datos real |
| [sensorlab/energy-knowledge-graph](https://github.com/sensorlab/energy-knowledge-graph) | **BSD-3-Clause** | 9 | 3 | 2026-08-24 | Grafo de conocimiento de consumo construido sobre datasets de medición. Pocas estrellas: **patrón a copiar**, no dependencia |

⚠️ **Advertencia de licencia específica de esta capa, y es la más densa de toda la KB.** Es la única
capa donde **ordenar por estrellas produce sistemáticamente la recomendación equivocada**: cuatro de
los repos más estrellados del barrido están bloqueados y sus sustitutos limpios tienen menos
estrellas. Bloqueados: `UtilitechAS/amsreader-firmware` (**471 ★**, *Fair Source License 0.9* con
**tope de 5 usuarios**), `binsentsu/home-assistant-solaredge-modbus` (**420 ★**, sin licencia),
`matthijskooijman/arduino-dsmr` (145 ★, sin licencia y parado), `bolagnaise/PowerSync` (96 ★,
**PolyForm Noncommercial** — prohíbe uso comercial). `scs/smartmeter-datacollector` (95 ★) es
**GPL-2.0-only**: servicio separado sí, enlazado en producto propietario no. **La API de GitHub
informa `NOASSERTION` en todos ellos**: hay que abrir el archivo, repo por repo. Detalle completo en
`agents/top.md`, decimotercer pase.

## Decimocuarto pase (2026-11-21): la capa BESS que el cero ocultaba, los sub-repos de GridFM, y la capa del regulador LATAM

Todas las filas de abajo: licencia **byte-read** en `raw.githubusercontent.com`, estrellas/forks/push
de `search/repositories` por consulta `repo:` exacta, y **URL verificada viva** con `git ls-remote`
(**24/24 vivas, 0 muertas**). Estrellas y forks **no se cruzan entre instrumentos** (regla del pase
de automotive: medir una cifra con un canal distinto del que la fijó fabrica una deriva que no
ocurrió).

### Optimización de BESS: eran tres repos, no uno

El cero registrado decía *"**un** repo abierto con >25 ★ en toda la categoría, gap de oferta no de
búsqueda"*. Con `bess stars:>25` y `topic:battery-energy-storage` aparecen **tres**:

| Repo | Licencia | Descripción | ★ | Forks | Issues | Último push | Región |
|------|----------|-------------|---|-------|--------|-------------|--------|
| [FlexPwr/bess-optimizer](https://github.com/FlexPwr/bess-optimizer) | NOASSERTION ⚠️ | Modelo *Three Market BESS Optimization* de FlexPower en Python con **pyomo** (ya en la KB) | 118 | — | — | 2025-10-02 | EMEA (Alemania) |
| [kim-mskw/BessBidder](https://github.com/kim-mskw/BessBidder) | ⚠️ **AGPL-3.0** | Framework abierto de **puja multi-mercado** para almacenamiento, incluye *day-ahead* europeo | 29 | 9 | 1 | 2025-12-28 | EMEA |
| [johanzander/bess-manager](https://github.com/johanzander/bess-manager) | **Apache-2.0** (byte-read 11.357 B) | Add-on de Home Assistant para gestionar inversor solar + batería. **64 issues abiertos / 14 forks: hay usuarios reales detrás** | 27 | 14 | 64 | 2026-11-17 | EMEA (Suecia) |

**Lectura corregida:** el gap era **mitad de búsqueda, mitad de oferta**. Sigue sin haber un
optimizador BESS permisivo *de grado industrial* —`bess-manager` es doméstico y `BessBidder` es AGPL
y académico— pero **la categoría no estaba vacía**, y `bess-manager` es el repo con **más señal de
uso real** (64 issues sobre 27 ★) de todo lo encontrado este pase.

⚠️ `FlexPwr/bess-optimizer` sigue en **NOASSERTION**: queda como **open item**, pendiente de leer su
manifiesto de paquete (T46) antes de proponerlo.

### Los repos que el "cero de NERC CIP" ocultaba

| Repo | Licencia | Descripción | ★ | Último push | Región |
|------|----------|-------------|---|-------------|--------|
| [ynotbhatc/rego_policy_libraries](https://github.com/ynotbhatc/rego_policy_libraries) | **Apache-2.0** (byte-read 11.357 B) | **Política de cumplimiento ejecutable en OPA Rego v1**: CIS Benchmarks, DISA STIGs, NIST — **incluye NERC**. 17 issues abiertos | 23 | 2026-11-20 | Global |
| [SiteQ8/OpenICS-Atlas](https://github.com/SiteQ8/OpenICS-Atlas) | **Apache-2.0** | Inteligencia de exposición ICS/OT: 8 protocolos, modelo Purdue, inventario de activos | 2 | 2026-11-11 | EMEA |
| [msaleme/utility-ai-mulesoft-api](https://github.com/msaleme/utility-ai-mulesoft-api) | **MIT** | Arquitectura de referencia API-led para operación de red: integra SCADA, meteorología | 2 | 2026-07-12 | North America |
| [spinfosecurity/Energy-Grid-Protector](https://github.com/spinfosecurity/Energy-Grid-Protector) | **MIT** | Escáner de ciberseguridad para red, transmisión y subestación OT/SCADA | 1 | 2026-08-23 | Global |
| [mizcausevic-dev/nerc-cip-readiness-evidence-bundle](https://github.com/mizcausevic-dev/nerc-cip-readiness-evidence-bundle) | **MIT** | Perfil de *evidence bundle*: NERC CIP-002 a CIP-014 + TSA SD-2021-02C | 1 | 2026-05-31 | North America |
| [gridsafetechnology-tech/nerc-cip-checklists](https://github.com/gridsafetechnology-tech/nerc-cip-checklists) | **MIT** | Checklists NERC CIP en **YAML** (CIP-002, CIP-003-9 *low impact*, CIP-010) | 0 | 2026-11-07 | North America |
| [Johnbjoseph-cybersec/india-ot-regulation-crosswalk](https://github.com/Johnbjoseph-cybersec/india-ot-regulation-crosswalk) | **MIT** | **CEA *Cyber Security in Power Sector Regulations, 2026* de India** mapeada contra NIST CSF 2.0 | 0 | 2026-11-12 | **APAC (India)** |

⚠️ **Ninguno pasa de 23 ★ y los específicos de NERC CIP son plantillas, no herramientas.** Se
registran por **utilidad de arranque documental**, no como producto. El último es además la vía por
la que entró **texto regulatorio de APAC** en esta KB — ver `intel/market.md`.

### GridFM: la organización es mucho mayor de lo que la KB registraba, y hay TRES "GridFM" distintos

| Repo | Licencia | Descripción | ★ | Último push |
|------|----------|-------------|---|-------------|
| [gridfm/gridfm-datakit](https://github.com/gridfm/gridfm-datakit) | **Apache-2.0** | Generación de datos de flujo de potencia para entrenar *foundation models* (ya en la KB) | 170 | 2026-11-14 |
| [gridfm/gridfm-graphkit](https://github.com/gridfm/gridfm-graphkit) | **Apache-2.0** | Entrenar/*finetunear* el *foundation model* de red (ya en la KB) | 113 | 2026-11-19 |
| [gridfm/gridfm-datakit-distr](https://github.com/gridfm/gridfm-datakit-distr) | **Apache-2.0** (byte-read 11.358 B) | **Datasets de flujo en redes de DISTRIBUCIÓN trifásicas desequilibradas** | 6 | 2026-11-20 |
| [gridfm/gridfm-app-distribution](https://github.com/gridfm/gridfm-app-distribution) | **Apache-2.0** | Aplicaciones de GridFM en distribución | 6 | 2026-11-17 |
| [gridfm/gridfm-trustlayer](https://github.com/gridfm/gridfm-trustlayer) | **Apache-2.0** (byte-read 11.357 B) | **Cuantifica incertidumbre y fiabilidad de las predicciones de GridFM** | 5 | 2026-11-18 |
| [IBM/GridFM-Data](https://github.com/IBM/GridFM-Data) | **Apache-2.0** | Librería de generación de datos de flujo. **Organización `IBM`.** ⚠️ sin push desde 2025-09-18 | 4 | 2025-09-18 |

**Dos hallazgos de este bloque:**

1. **`gridfm-trustlayer` y `gridfm-datakit-distr` son los dos añadidos que más importan.** El primero
   es **la capa de incertidumbre** que esta KB venía señalando como ausente en todo el stack de
   *foundation models* de red: sin cuantificación de confianza, un modelo de red no entra en una sala
   de control. El segundo lleva GridFM a **distribución trifásica desequilibrada**, que es donde
   están los proyectos de utility de LATAM y del sur de Europa, no en transmisión.
2. ⚠️ **Existen al menos TRES espacios de nombres "GridFM" sin relación verificada**: `gridfm/*`
   (Apache-2.0, citado vía arXiv:2608.09921 y arXiv:2512.14658), **`IBM/GridFM-Data`** y
   **`argonne-gridfm/*`**. El open item *"relación DOE «GridFM 2.0» ↔ org `gridfm/*`"* **sigue sin
   verificar**: el `README` de `gridfm-graphkit` **no nombra a IBM, ni a Argonne, ni al DOE** — sólo
   da citas de arXiv. **No afirmar la afiliación en material de cliente.**

#### Open item re-confirmado: `gridfm-graphkit` sigue sin publicar checkpoint

Verificado por segunda vez y ahora con la evidencia exacta: todos los `--model_path` del `README`
apuntan a un **artefacto local de MLflow** del propio entrenamiento
(`mlruns/<experiment_id>/<run_id>/artifacts/model/best_model_state_dict.pt`), y el subcomando
`finetune` exige que **tú** aportes el `.pt`. No hay URL de descarga, ni *release*, ni referencia a
Hugging Face. **Hay framework de entrenamiento; no hay modelo listo para usar.** (T48: positivo
previo confirmado, no sobrescrito.)

### La capa de acceso al dato del regulador en LATAM

Rompe el *"cero repos de origen LATAM"* registrado cuatro veces. Detalle y lectura comercial en
`intel/market.md`; aquí las filas verificadas:

| Repo | Licencia | País | Descripción | ★ / forks |
|------|----------|------|-------------|-----------|
| [Mcp-Brasil/mcp-brasil](https://github.com/Mcp-Brasil/mcp-brasil) | **MIT** | Brasil | Servidor MCP de **70 APIs públicas / 533 tools**; feature `aneel` con **4 tools** (SIGA, generación distribuida, tarifas, banderas). ⚠️ MIT cubre **el código, no el dato** | **1.868** ★ |
| [eniocc/bdgd-tools](https://github.com/eniocc/bdgd-tools) | **MIT** (byte-read 1.074 B) | Brasil | **Convierte la BDGD de ANEEL a elementos OpenDSS**: el puente entre el dato regulatorio de distribución y el simulador estándar | 10 ★ / **9 forks** / 16 issues |
| [GuilhermeBarros12/rag_aneel](https://github.com/GuilhermeBarros12/rag_aneel) | **MIT** (byte-read 1.100 B) | Brasil | RAG sobre normativa de ANEEL | 3 ★ |
| [nightcrowsgui5-netizen/radar-curtailment-sin](https://github.com/nightcrowsgui5-netizen/radar-curtailment-sin) | **MIT** (byte-read 1.080 B) | Brasil | **Curtailment renovable por *constrained-off*** sobre datos abiertos del ONS | 0 ★ |
| [brenoloureiro/ons-energy-viz](https://github.com/brenoloureiro/ons-energy-viz) | **MIT** | Brasil | Visualizador de generación del ONS | 0 ★ |

**`bdgd-tools` es el hallazgo de ingeniería del bloque**, y no por sus 10 ★: con **9 forks y 16
issues** sobre 10 estrellas tiene la **mejor proporción de uso real por estrella** de todo el pase.
Convierte la base de datos geográfica de distribución del regulador brasileño (**BDGD**) en un modelo
**OpenDSS** ejecutable — es decir, **conecta una obligación regulatoria con el simulador que esta KB
ya cataloga**. ⚠️ Sin push desde **2024-08-16**: usable como referencia y como punto de partida de un
*fork*, no como dependencia viva.

### Otros repos verificados este pase

| Repo | Licencia | Descripción | ★ | Último push | Región |
|------|----------|-------------|---|-------------|--------|
| [mesmo-dev/mesmo](https://github.com/mesmo-dev/mesmo) | **MIT** (byte-read 1.099 B) | *Multi-Energy System Modeling and Optimization*. Copyright **TUMCREATE (Singapur)**. ⚠️ sin push desde 2024-09 | 67 | 2024-09-03 | **APAC (Singapur)** |
| [172629438/loomgrid](https://github.com/172629438/loomgrid) | **MIT** (byte-read 1.078 B) | Dimensionamiento de almacenamiento C&I; curva de carga, *sizing*, despacho. Descripción bilingüe zh/en | 2 | 2026-11-10 | **APAC (China)** |

### Dos repos que NO se recomiendan, y por qué: la trampa de estrellas sin comunidad vuelve a aparecer

La trampa que esta KB documentó (*"estrellas infladas y cero forks"*) se activa otra vez. Un único
autor publica un grupo de repos con descripciones de la misma plantilla (*"Explore … through
reproducible …"*):

| Repo | ★ | Forks | Issues | Creado | Ratio ★/fork |
|------|---|-------|--------|--------|--------------|
| `mohammadrezwankhan/datacenter-twin-lab` | 101 | **3** | **0** | 2026-09-08 | **34:1** |
| `mohammadrezwankhan/helioforge-energy-lab` | 13 | **0** | **0** | 2026-09-29 | — |
| `mohammadrezwankhan/bess-qaqc-toolkit` | 12 | **0** | **0** | 2026-07-12 | — |

**Contraste con los repos sanos medidos el mismo día:** `bess-manager` 27 ★/14 forks (**1,9:1**),
`bdgd-tools` 10 ★/9 forks (**1,1:1**), `mesmo` 67 ★/17 forks (3,9:1), `BessBidder` 29 ★/9 forks
(3,2:1). **101 estrellas con 3 forks y CERO issues en dos meses es un valor atípico**, y las
licencias (Apache-2.0 / MIT) son correctas pero irrelevantes si la señal de uso no existe.

> **Umbral operativo que deja este pase:** un ratio **★/forks > 10 junto con 0 issues** es motivo
> suficiente para **no recomendar** un repo, por limpia que sea su licencia. La licencia dice si
> *puedes* usarlo; los forks y los issues dicen si *alguien más* lo usa.

---

## Pase 15 (2026-11-21) — 76 repos nuevos contra 465 ya inventariados: el techo de descubrimiento era del instrumento

Se ejecutaron **18 consultas cortas** (una o dos palabras, o un `topic:`) sobre **nombres propios de
artefactos técnicos** del dominio. Contra un inventario de **465 direcciones ya registradas**
aparecieron **76 repos genuinamente nuevos** (120 candidatos únicos, 44 ya en la KB).

> **T58 — un inventario no es una cobertura.** El tamaño del inventario mide el **esfuerzo
> acumulado**, no la **fracción del dominio cubierta**. La proporción de nuevos **subió con el
> lote** (17 → 25 → 34) porque los lotes posteriores usaron nombres de **protocolo y de ontología**
> en vez de términos descriptivos: **el vocabulario de la consulta importa más que su número.**

Todas las licencias de abajo están **leídas byte a byte** (tamaño entre paréntesis), no tomadas del
campo SPDX. Estrellas y forks fijados con un único instrumento —el índice de búsqueda de `gh`— en la
misma hora; **no refrescar con otro canal** (fabrica deriva inexistente).

### Intercambio de modelos de red — CIM / CGMES (IEC 61970), origen EMEA, permisivo

| Repo | Licencia | Descripción | Stars | Forks | Último push | Región origen |
|------|----------|-------------|-------|-------|-------------|---------------|
| [sogno-platform/cimpy](https://github.com/sogno-platform/cimpy) | Apache-2.0 (11.347 B) | Importa y exporta CGMES / CIM IEC-61970 en XML/RDF; Python. RWTH Aachen | 79 | 25 | 2025-03-09 | EMEA |
| [RWTH-IAEW/cimpyorm](https://github.com/RWTH-IAEW/cimpyorm) | BSD-3-Clause (1.720 B) | ORM de Python para datasets IEC CIM y CGMES | 12 | 4 | 2024-05-15 | EMEA |
| [sogno-platform/cim4j](https://github.com/sogno-platform/cim4j) | Apache-2.0 (11.356 B) | Clases Java para CIM / CGMES; activo | 4 | 4 | 2026-11-19 | EMEA |
| [HVDC-WISE/HVDC-Wise_lib](https://github.com/HVDC-WISE/HVDC-Wise_lib) | **EUPL-1.2** (13.792 B) | Modelos de equipo HVDC para intercambio basado en CIM; proyecto financiado por la UE. ⚠️ Copyleft débil, **no permisiva** | 23 | 5 | 2025-02-18 | EMEA |

### Subestación — IEC 61850, con ancla permisiva real

| Repo | Licencia | Descripción | Stars | Forks | Último push | Región origen |
|------|----------|-------------|-------|-------|-------------|---------------|
| [beanit/iec61850bean](https://github.com/beanit/iec61850bean) | Apache-2.0 (11.357 B) | Pila **MMS** IEC 61850 en Java, cliente y servidor. ⚠️ Sin push desde jul-2023 | 187 | 95 | 2023-07-06 | EMEA |
| [robidev/iec61850_open_server](https://github.com/robidev/iec61850_open_server) | Apache-2.0 (9.188 B) | Implementación abierta de un **IED** IEC 61850 sobre lib61850; activo | 139 | 32 | 2026-03-17 | EMEA |

**Contraste con la KB hermana de automotive, que es un input de cotización:** allí la capa V2X/C-ITS
**no tiene ninguna ancla permisiva** (vanetza CC-BY-NC, artery GPL-2.0, veins GPL-2.0, OpenCDA
licencia académica). Aquí la capa de subestación **sí la tiene, dos veces y en Apache-2.0**. El
trabajo de subestación se cotiza como *build-on-open-source*; el de V2X exige revisión legal en el
SOW.

### OCPP / recarga de VE

| Repo | Licencia | Descripción | Stars | Forks | Último push | Región origen |
|------|----------|-------------|-------|-------|-------------|---------------|
| [ChargeTimeEU/Java-OCA-OCPP](https://github.com/ChargeTimeEU/Java-OCA-OCPP) | MIT (1.074 B) | Cliente y servidor OCPP en Java | 380 | 202 | 2026-06-19 | EMEA |
| [lorenzodonini/ocpp-go](https://github.com/lorenzodonini/ocpp-go) | MIT (1.056 B) | OCPP 1.6 y 2.0.1 en Go | 376 | 174 | 2025-08-24 | EMEA |

> **El patrón de licencia de esta capa es nítido y conviene tenerlo presente:** el **protocolo** es
> permisivo y abundante, el **producto de gestión completo** es copyleft fuerte
> (`steve-community/steve` GPL-3.0, `dallmann-consulting/OCPP.Core` GPL-3.0). Se puede **empotrar el
> protocolo**; no se puede empotrar el producto.

### Medición y prosumer — ampliación de la capa abierta en el pase 13

| Repo | Licencia | Descripción | Stars | Forks | Último push | Región origen |
|------|----------|-------------|-------|-------|-------------|---------------|
| [OpenInverterGateway/OpenInverterGateway](https://github.com/OpenInverterGateway/OpenInverterGateway) | MIT (1.060 B) | Firmware de reemplazo para Growatt ShineWiFi-S: libera el dato del inversor | 454 | 132 | 2026-05-16 | Global |
| [HandyHat/ha-hildebrandglow-dcc](https://github.com/HandyHat/ha-hildebrandglow-dcc) | MIT (1.056 B) | Contadores **SMETS** del Reino Unido vía el **DCC** | 268 | 62 | 2025-05-22 | EMEA |
| [toreamun/amshan-homeassistant](https://github.com/toreamun/amshan-homeassistant) | MIT (1.090 B) | Contadores AMS/HAN/P1 nórdicos | 179 | 15 | 2025-01-05 | EMEA |
| [DomiStyle/esphome-dlms-meter](https://github.com/DomiStyle/esphome-dlms-meter) | MIT (1.063 B) | Contadores DLMS por M-Bus desde ESPHome | 126 | 40 | 2024-04-26 | EMEA |
| [jannickfahlbusch/ha-ppc-smgw](https://github.com/jannickfahlbusch/ha-ppc-smgw) | Apache-2.0 (11.354 B) | **SMGW** de PPC, Theben y EMH (gateway alemán de contador inteligente) | 104 | 14 | 2026-11-20 | EMEA |
| [aviborg/esp-smart-meter](https://github.com/aviborg/esp-smart-meter) | Apache-2.0 (11.356 B) | Contadores COSEM/DLMS suecos sobre ESP8266 | 46 | 8 | 2026-06-29 | EMEA |
| [latonita/esphome-dlms-cosem](https://github.com/latonita/esphome-dlms-cosem) | MIT (1.070 B) | DLMS/COSEM IEC 62056-21 modo E (HDLC) y PUSH pasivo | 44 | 11 | 2026-09-04 | EMEA |

⚠️ **El candidato DLMS con más tracción no entra:** [`u9n/dlms-cosem`](https://github.com/u9n/dlms-cosem)
(124 ★) es **Business Source License 1.1** — quinta clase no-OSI de esta capa y la más peligrosa,
porque **se confunde con open source**. Los siete de arriba son los sustitutos limpios, y —como
predice T47— **todos tienen menos estrellas**.

### Modelado, mercado y análisis

| Repo | Licencia | Descripción | Stars | Forks | Último push | Región origen |
|------|----------|-------------|-------|-------|-------------|---------------|
| [buds-lab/the-building-data-genome-project](https://github.com/buds-lab/the-building-data-genome-project) | MIT (1.081 B) | Dataset de edificios no residenciales para análisis de performance | 200 | 64 | 2021-03-30 | Global |
| [renewables-ninja/gsee](https://github.com/renewables-ninja/gsee) | BSD-3-Clause (1.521 B) | *Global Solar Energy Estimator* | 148 | 51 | 2026-09-01 | EMEA |
| [ruikelyu/Real-time-operation-strategy-of-virtual-power-plants](https://github.com/ruikelyu/Real-time-operation-strategy-of-virtual-power-plants) | MIT (1.077 B) | Operación en tiempo real de **VPP**; datos y código del paper | 65 | 17 | 2026-11-08 | APAC |
| [vittpi/ol-ems](https://github.com/vittpi/ol-ems) | MIT (1.062 B) | Aprendizaje online para gestión de microrred basada en **MPC** | 60 | 14 | 2024-03-01 | EMEA |
| [mzy2240/ESA](https://github.com/mzy2240/ESA) | Apache-2.0 (11.369 B) | *Easy SimAuto*: automatiza PowerWorld desde Python | 57 | 18 | 2025-12-31 | North America |
| [dss-extensions/OpenDSSDirect.jl](https://github.com/dss-extensions/OpenDSSDirect.jl) | MIT "Expat" (4.021 B; la API decía `NOASSERTION`) | Interfaz directa a OpenDSS desde Julia | 30 | 7 | 2026-10-30 | Global |
| [ronaldowzy/price_forecast](https://github.com/ronaldowzy/price_forecast) | MIT (1.066 B) | Pronóstico de precio spot para mercados eléctricos **de China** | 25 | 0 | 2026-06-03 | APAC |
| [phasenexa/nexa-bidkit](https://github.com/phasenexa/nexa-bidkit) | MIT (1.066 B) | Ofertas **day-ahead** e intradiario para mercados europeos | 16 | 2 | 2026-03-27 | EMEA |
| [idaholab/CIEMAT](https://github.com/idaholab/CIEMAT) | MIT (1.085 B) | *Cyber-Informed Engineering Microgrid Analysis Tool* — **Idaho National Laboratory** | 14 | 1 | 2026-06-18 | North America |
| [idaholab/CIEBAT](https://github.com/idaholab/CIEBAT) | MIT (1.085 B) | *Cyber-Informed Engineering Battery Analysis Tool* — **INL** | 10 | 1 | 2026-06-18 | North America |
| [bess-solutions/open-bess-edge](https://github.com/bess-solutions/open-bess-edge) | Apache-2.0 (`pyproject.toml`, 2.460 B) | Gateway de borde para **BESS** industrial: Modbus TCP por perfiles | 10 | 0 | 2026-11-17 | Global |

### Cadena LATAM completa — del dataset del regulador al modelo simulable

| Repo | Licencia | Descripción | Stars | Forks | Último push | Región origen |
|------|----------|-------------|-------|-------|-------------|---------------|
| [PauloRadatz/bdgd2opendss](https://github.com/PauloRadatz/bdgd2opendss) | MIT (1.069 B) | Convierte la **BDGD** de ANEEL (base geográfica de distribución de Brasil) en elementos **OpenDSS** | 20 | 9 | 2026-08-02 | LATAM |
| [mpfarias/tarifas-energia-api](https://github.com/mpfarias/tarifas-energia-api) | **ISC** (`package.json`, 463 B) | API pública de tarifas eléctricas sobre datos de ANEEL | 6 | 4 | 2025-05-05 | LATAM |

Con [`eniocc/bdgd-tools`](https://github.com/eniocc/bdgd-tools) (MIT, ya en la KB) son **tres piezas
permisivas de origen brasileño encadenables sobre el mismo dato regulatorio**. Primera vez que LATAM
aporta una **cadena** y no piezas sueltas. **ISC** es permisiva aprobada por OSI y es su **primera
aparición** en esta KB.

### Dos defectos de detección de licencia que este pase deja documentados

> **T59 — el EUPL contiene los nombres de las licencias con las que es compatible.**
> `HVDC-Wise_lib` fue clasificado **LGPL** por `grep`, porque la cláusula de compatibilidad del EUPL
> nombra GPL, LGPL, AGPL y MPL. Su primera línea es `EUROPEAN UNION PUBLIC LICENCE v. 1.2`. Misma
> familia que "el texto de LGPL contiene *GNU GENERAL PUBLIC LICENSE*", pero peor: el EUPL nombra
> **cinco o más** licencias ajenas. **Empezar siempre por la primera línea no vacía.**
>
> **Instrumento — `gh api repos/<owner>/<repo>` está denegado por el alcance de la sesión**, mientras
> `search/repositories` y `raw.githubusercontent.com` funcionan. La **rama por defecto no se puede
> consultar**: hay que iterar `main`/`master`/`develop` a ciegas. Un `NO ARTEFACT` obtenido por esa
> vía es **un fallo de permiso disfrazado de hallazgo** — así se perdió un barrido entero este pase.

**Verificación de este pase:** 32/32 repos nuevos **vivos** por `git ls-remote`, 0 muertos; 30/32
licencias **leídas byte a byte** y 2 por manifiesto (`pyproject.toml`, `package.json`).

## Pase 16 (2026-11-24) — los modelos del operador brasileño, el motor de cálculo de RTE y la capa de contratos de datos

Todo verificado el **2026-11-24**: liveness con `git ls-remote`, licencias leídas byte a byte en
`raw.githubusercontent.com`, y las de convención R resueltas en `DESCRIPTION`.

### Modelos del Operador Nacional do Sistema Elétrico (Brasil) — capa nueva y de origen LATAM

Trece repos de [`ONSBR`](https://github.com/ONSBR) estaban ausentes de un inventario de 500
direcciones. Los foundational son los **modelos de previsión del propio operador**:

| Repo | Licencia (byte-read) | ★ | Último push | Qué es |
|------|----------------------|---|-------------|--------|
| [ONSBR/smapOnsR](https://github.com/ONSBR/smapOnsR) | **MIT** (vía `DESCRIPTION`) | 13 | 2026-07-22 | Implementación en **R** del modelo **SMAP/ONS** de afluencias. El modelo hidrológico con el que el operador del sistema brasileño pronostica la entrada de agua |
| [ONSBR/PrevCargaDESSEM](https://github.com/ONSBR/PrevCargaDESSEM) | **MIT** (vía `DESCRIPTION`) | 7 | 2025-03-27 | Modelo de **previsión de carga** para DESSEM (despacho de corto plazo). Copyright **CEPEL + ONS-DPL-PE-PEC** |
| [ONSBR/prevcarga](https://github.com/ONSBR/prevcarga) | **Apache-2.0** (11.374 B) | 3 | **2026-11-23** | PrevCarga-DESSEM en reescritura activa — push de anteayer |
| [ONSBR/HidrViewer](https://github.com/ONSBR/HidrViewer) | **MIT** (1.069 B) | 7 | 2026-07-16 | Visualización y detección de formas en series hidrológicas |
| [ONSBR/deck-api](https://github.com/ONSBR/deck-api) | **MIT** (1.069 B) | 1 | 2023-10-05 | API REST sobre los *decks* de los modelos de planificación |
| [ONSBR/ONS.Hidrologia.Dadosabertos.API](https://github.com/ONSBR/ONS.Hidrologia.Dadosabertos.API) | MIT | 3 | 2024-08-20 | API de hidrología sobre el portal de datos abiertos |

⚠️ [`ONSBR/DadosAbertos`](https://github.com/ONSBR/DadosAbertos) es el repo **más estrellado de la
organización (43 ★)** y **el único sin licencia**: inutilizable. Patrón ya conocido en esta KB —la
tracción y la licencia utilizable no coinciden.

**Lectura estratégica.** Brasil queda como **la única región de esta KB en la que el operador del
sistema publica, permisivamente y a la vez, sus modelos de previsión (carga e hidrología) y su capa
de acceso agéntica** (el servidor MCP, ver `agents/top.md`). Hasta el pase 15 la oferta LATAM de esta
KB era de distribución y de terceros (receta 48); ahora hay capa de operador.

### El motor de cálculo del stack `powsybl` (RTE, Francia) — la KB lo tenía a tercios

| Repo | Licencia | ★ | Último push | Qué añade |
|------|----------|---|-------------|-----------|
| [powsybl/powsybl-open-loadflow](https://github.com/powsybl/powsybl-open-loadflow) | **MPL-2.0** | 84 | 2026-11-23 | **Motor de flujo de carga** AC/DC. Sin él, `powsybl-core` es sólo modelo de datos |
| [powsybl/powsybl-open-rao](https://github.com/powsybl/powsybl-open-rao) | **MPL-2.0** | 34 | 2026-11-23 | **Remedial Action Optimisation**: optimización de acciones correctivas y gestión de congestión |
| [powsybl/powsybl-entsoe](https://github.com/powsybl/powsybl-entsoe) | **MPL-2.0** | 10 | 2026-11-12 | Adaptadores a procesos y formatos **ENTSO-E** |

⚠️ **MPL-2.0 es copyleft por archivo**: se enlaza desde código propietario sin contaminarlo, pero
**modificar un archivo MPL devuelve ese archivo a MPL**. Proponible como **dependencia**, no como
base a forkear. Misma frontera que `OpenSTEF`.

### Capa de contratos de datos — nueva y transversal

| Repo | Licencia | Qué es |
|------|----------|--------|
| [bitol-io/open-data-contract-standard](https://github.com/bitol-io/open-data-contract-standard) | **Apache-2.0** (11.356 B) | **ODCS**: estándar de contrato de datos. Declara schema, unidades, aditividad de cada columna y agregaciones válidas. Es el formato en el que TIAGO (ONS) escribe su compuerta de validación, en **v3.1.0** |

Capa nueva en esta KB. Importa porque es **el lenguaje en el que se escribe la restricción de
arquitectura**: la aditividad declarada por columna es lo que impide que un agente sume una columna
que ya es un promedio. Base de la **receta 53**.

### DER e inversores: una corrección de inventario

[`sunspec/pysunspec`](https://github.com/sunspec/pysunspec) (**MIT**, 90 ★) aparece en los barridos
con tracción, pero su **último push es 2022-08-18**: está archivado de hecho. El mantenido es
[`sunspec/pysunspec2`](https://github.com/sunspec/pysunspec2) (**Apache-2.0**, 76 ★, push
2026-10-21), ya inventariado. **No proponer `pysunspec` por sus estrellas.**

Reconfirmados vivos como base de la receta 54:
[`epri-dev/IEEE-2030.5-Client`](https://github.com/epri-dev/IEEE-2030.5-Client) (**BSD-3-Clause**,
96 ★, **EPRI** — cliente de IEEE 2030.5/CSIP) y
[`sunspec/models`](https://github.com/sunspec/models) (**Apache-2.0**, 135 ★).

### Corrección de licencia por fork de fundación

[`eclipse-volttron/volttron-core`](https://github.com/eclipse-volttron/volttron-core) es
**Apache-2.0** (20 ★) mientras el canónico
[`VOLTTRON/volttron`](https://github.com/VOLTTRON/volttron) es `NOASSERTION` (504 ★). VOLTTRON (PNNL)
es el framework de automatización de edificios y DER más citado del sector: **la versión utilizable
es la de Eclipse, y un barrido por estrellas encuentra la inutilizable primero** (T64).

## Pase 17 (2026-11-24) — el núcleo de optimización en Julia: el ecosistema fundacional que el inventario en Python no veía

Esta sección añade una **capa fundacional**, no una novedad coyuntural: son los paquetes sobre los
que se construye la optimización de red del sector. Estaban ausentes al **100 %** (`lanl-ansi`: 0 de
93; `NLR-Sienna`: 0 de 32; `csiro`+`csiro-energy-systems`: 0 de 75) porque el inventario de esta KB
se construyó con vocabulario **Python y de protocolo**: de 524 direcciones, sólo 7 eran `.jl`.
Detalle del barrido, de la medición y de la taxonomía de licencias en `repos/trending.md` (pase 17).

### Núcleo de optimización — Julia / JuMP

| Repo | Licencia (byte-read) | ★ | Push | Papel fundacional |
|------|----------------------|---|------|-------------------|
| [lanl-ansi/PowerModels.jl](https://github.com/lanl-ansi/PowerModels.jl) | ⚠️ BSD-3 + reserva federal + deber de marcado | 488 | 2026-10-28 | Optimización de red AC/DC sobre JuMP; familia completa de formulaciones de OPF. **La referencia del campo** |
| [lanl-ansi/PowerModelsDistribution.jl](https://github.com/lanl-ansi/PowerModelsDistribution.jl) | 🚨 BSD-3 + **indemnidad** | 162 | 2026-11-23 | OPF **desbalanceado trifásico** de distribución |
| [lanl-ansi/InfrastructureModels.jl](https://github.com/lanl-ansi/InfrastructureModels.jl) | 🚨 BSD-3 + **indemnidad** | 43 | 2026-05-06 | **Dependencia común** de la familia PowerModels / Gas / Water |
| [lanl-ansi/MathOptAI.jl](https://github.com/lanl-ansi/MathOptAI.jl) | ⚠️ BSD-3 + reserva federal (sin indemnidad) | 90 | 2026-08-27 | Empotra predictores de ML entrenados **dentro** del problema de optimización |
| [lanl-ansi/GasModels.jl](https://github.com/lanl-ansi/GasModels.jl) | ⚠️ BSD-3 + reserva + marcado | 82 | 2026-11-16 | Red de **gas**; acoplamiento gas–electricidad con `GasPowerModels.jl` |
| [lanl-ansi/Juniper.jl](https://github.com/lanl-ansi/Juniper.jl) | **MIT limpio** (byte-read, 1.067 B; sin *riders*) | 189 | 2026-10-02 | Solver MINLP sobre JuMP |
| [Sienna-Platform/PowerSystems.jl](https://github.com/Sienna-Platform/PowerSystems.jl) | **BSD-3-Clause** | 373 | 2026-11-20 | **El modelo de datos** del ecosistema Sienna (ya inventariado; se reconfirma como base) |
| [Sienna-Platform/PowerSimulations.jl](https://github.com/Sienna-Platform/PowerSimulations.jl) | **BSD-3-Clause** (1.588 B) | 319 | 2026-11-20 | *Unit commitment* y despacho económico secuencial |
| [Sienna-Platform/PowerSimulationsDynamics.jl](https://github.com/Sienna-Platform/PowerSimulationsDynamics.jl) | **BSD-3-Clause** (1.588 B) | 225 | 2026-11-07 | **Dinámica** y estabilidad, no sólo régimen permanente |
| [Sienna-Platform/PowerSystemsInvestments.jl](https://github.com/Sienna-Platform/PowerSystemsInvestments.jl) | BSD-3-Clause | 22 | 2026-11-23 | Expansión e inversión sobre el mismo modelo de datos |
| [NatLabRockies/PRAS](https://github.com/NatLabRockies/PRAS) | **MIT «modificado»** (descargo extendido; concesión MIT verbatim) | 79 | 2026-11-16 | Adecuación de recursos probabilística: **LOLE / EUE / NEUE** |

⚠️ **Frontera de licencia, en el diagrama.** El bloque **Sienna** (`Sienna-Platform/*`) es
**BSD-3-Clause limpio** y el bloque **LANL** (`lanl-ansi/*`) **no lo es**. Donde el diseño admita
las dos, **preferir Sienna como base y LANL como dependencia revisada**. `InfrastructureModels.jl`
arrastra indemnidad **por transitividad** a toda la familia PowerModels (T74): la revisión legal
debe correr sobre el **árbol de dependencias**, no sobre el repo de entrada.

### Modelos del mercado eléctrico australiano publicados por la agencia científica nacional

El duodécimo pase cubrió Australia por **universidad** (`UNSW-CEEM`) y por **proyecto ISP**
(`Open-ISP`), ambas capas mayoritariamente **GPL-3.0**. Faltaba la agencia nacional, que es
**permisiva**:

| Repo | Licencia (byte-read) | ★ | Push | Papel |
|------|----------------------|---|------|-------|
| [csiro/ensys-NEMX.jl](https://github.com/csiro/ensys-NEMX.jl) | **BSD-3-Clause** (1.647 B) | 12 | 2026-11-21 | Reconstruye el despacho de **5 min de AEMO** y lo re-resuelve como OPF de red. DOI `10.25919/v33w-8011` |
| [csiro/ensys-iPASA.jl](https://github.com/csiro/ensys-iPASA.jl) | **BSD-3-Clause** (1.647 B) | 9 | 2026-08-25 | Adecuación del sistema sobre datos del **ISP 2024**. DOI `10.25919/7j2y-c896` |
| [csiro-energy-systems/Synthetic-NEM-2000bus-Data](https://github.com/csiro-energy-systems/Synthetic-NEM-2000bus-Data) | **CC-BY-4.0** (dato) | 36 | 2025-02-25 | Red sintética del NEM de 2.000 nodos, formato Matpower |
| [csiro-energy-systems/PowerModelsACDCsecurityconstrained.jl](https://github.com/csiro-energy-systems/PowerModelsACDCsecurityconstrained.jl) | CSIRO OSS Licence Agreement (permisivo) | 24 | 2025-05-27 | OPF con restricciones de seguridad **AC/DC** |
| [csiro-energy-systems/RepresentativeLVNetworks](https://github.com/csiro-energy-systems/RepresentativeLVNetworks) | `NOASSERTION` — **sin leer**, no proponer aún | 7 | 2024-03-07 | Redes de **baja tensión** representativas de CSIRO |
| [csiro-energy-systems/Dieter.jl](https://github.com/csiro-energy-systems/Dieter.jl) | `NOASSERTION` — **sin leer** | 4 | 2025-01-19 | *Dispatch and Investment Evaluation Tool* en Julia |

### Acceso a datos del mercado australiano (NEM), capa permisiva

| Repo | Licencia (byte-read) | ★ | Push | Papel |
|------|----------------------|---|------|-------|
| [opennem/opennem](https://github.com/opennem/opennem) | **MIT** (1.088 B) | 137 | 2026-11-05 | Plataforma de datos del NEM |
| [opennem/nemweb](https://github.com/opennem/nemweb) | **MIT** (1.063 B) | 37 | 2023-04-04 | Descarga directa de los ficheros **NEMWEB de AEMO** |
| [opennem/openelectricity-python](https://github.com/opennem/openelectricity-python) | **MIT** (1.077 B) | 12 | 2026-10-07 | Cliente **oficial** Python de la API de OpenElectricity |
| [opennem/IspParser](https://github.com/opennem/IspParser) | **MIT** (1.088 B) | 1 | 2026-06-24 | *Workbooks* del ISP de AEMO → JSON |
| [ampere-ventures/NEM_constraints](https://github.com/ampere-ventures/NEM_constraints) | **MIT** (1.070 B) | 16 | 2026-05-22 | Ecuaciones de restricción de **NEMDE** |
| [akxen/nemde](https://github.com/akxen/nemde) | **MIT** (1.072 B) | 7 | 2026-09-27 | Ingeniería inversa del motor de despacho **NEMDE** |

⛔ **Excluidos por licencia, con tracción:** `opennem/opennempy` (41 ★) y `ercot/api-specs` (43 ★,
especificaciones **oficiales** de la API de ERCOT) **no tienen artefacto de licencia** en `main` ni
en `master`. Séptima y octava confirmación de T47: en esta KB **el filtro de licencia corre antes
que el de popularidad**, y un repo oficial de operador no es excepción.

#### Open items de esta sección

- **17-R1** — *slugs* reales de las organizaciones de operadores de sistema (CAISO, PJM, MISO,
  Energinet, EirGrid, National Grid, Elia, TenneT, Terna, REE, Fingrid, KEPCO, AEMO): **sin medir**,
  no en cero. Recuperarlos por **nombre de repo**, nunca adivinando el *slug*.
- **17-R2** — `csiro-energy-systems/RepresentativeLVNetworks` y `Dieter.jl`: leer licencia byte a
  byte antes de proponerlos. CSIRO usa **al menos dos** licencias distintas, así que no se puede
  inferir del hermano.
- Heredado y **sin cerrar**: `FlexPwr/bess-optimizer` sigue en `NOASSERTION` sin leer.

## Pase 18 (2026-11-24): la capa meteorológica que hay **debajo** de todo pronóstico renovable

Esta KB declaró el problema en su propia sección «Recurso meteorológico: la dependencia que todo
forecasting arrastra»: el único proveedor inventariado era
[open-meteo/open-meteo](https://github.com/open-meteo/open-meteo) (6.704 ★), **AGPL-3.0 y con API
pública *non-commercial***. Dieciocho pases después, la KB tenía el pronóstico de potencia
(`openSTEF`, `PVNet` parcial, `atlite`) y **no tenía el modelo de atmósfera que lo alimenta**.

Control de virginidad ejecutado antes de buscar, sobre los 9 ficheros: `anemoi` 0 · `earthkit` 0 ·
`graphcast` 0 · `aurora` 0 · `ecmwf` **0 repos de 555 inventariados** · `nwp` 0 · `era5` 2
(menciones de paso) · `zarr` 0 · `xarray` 0 · `herbie` 0 · `weatherbench` 0 · `physicsnemo` 0 ·
`nowcast` 0 · `copernicus` 0. **Capa virgen confirmada**, no «capa mal nombrada».

### 1. El marco europeo de modelos de IA meteorológica: `anemoi` (ECMWF, Apache-2.0)

| Repo | Licencia | ★ | Forks | Push | Madurez declarada | Papel |
|------|----------|---|-------|------|-------------------|-------|
| [ecmwf/anemoi-core](https://github.com/ecmwf/anemoi-core) | **Apache-2.0** (`LICENSE` 11.353 B, primera línea `Apache License`) | 177 | **133** | 2026-11-23 | `incubating` | **Monorepo** con `anemoi-training`, `anemoi-models` y `anemoi-graphs`. Es la base a forkear |
| [ecmwf/anemoi-inference](https://github.com/ecmwf/anemoi-inference) | **Apache-2.0** | 44 | 50 | 2026-11-23 | `incubating` | Inferencia de modelos ML de pronóstico: el componente que se despliega |
| [ecmwf/anemoi-datasets](https://github.com/ecmwf/anemoi-datasets) | **Apache-2.0** | 88 | 84 | 2026-11-23 | `incubating` | Construcción de datasets de entrenamiento desde GRIB/NetCDF/Zarr |
| [ecmwf/anemoi-transform](https://github.com/ecmwf/anemoi-transform) | **Apache-2.0** | 9 | 27 | 2026-11-23 | `incubating` | Transformaciones de variables entre convenios |
| [ecmwf/anemoi-utils](https://github.com/ecmwf/anemoi-utils) | **Apache-2.0** | 15 | 21 | 2026-11-23 | `incubating` | Utilidades compartidas |
| [ecmwf/anemoi-registry](https://github.com/ecmwf/anemoi-registry) | **Apache-2.0** | 13 | 4 | 2026-11-20 | — | Registro de *checkpoints* y datasets |
| [ecmwf/anemoi-configs](https://github.com/ecmwf/anemoi-configs) | **Apache-2.0** | 6 | 3 | 2026-11-20 | — | Configuraciones de referencia |
| [ecmwf/anemoi-plugins](https://github.com/ecmwf/anemoi-plugins) | **Apache-2.0** | 2 | 2 | 2026-11-23 | — | Puntos de extensión |
| [ecmwf/anemoi](https://github.com/ecmwf/anemoi) | **Apache-2.0** | 160 | 25 | 2026-11-20 | — | Repo paraguas / documentación |

⚠️ **Trampa de archivado, octavo caso de esta KB, y es la más fácil de pisar.** Los tres paquetes
que un ingeniero busca por nombre — `anemoi-models`, `anemoi-training`, `anemoi-graphs` — existen
como repos **ARCHIVADOS** con *push* congelado el **2024-12-19** (50 ★ / 24 ★ / 19 ★). Fueron
consolidados en `anemoi-core`, y el propio README de `anemoi-core` lo dice en su primera línea de
cuerpo: *«A mono-repo containing core training and modelling functionality for Anemoi, providing
the packages `anemoi-training`, `anemoi-models`, and `anemoi-graphs`»*. **El nombre del paquete de
PyPI sobrevive al nombre del repo**: quien clone `ecmwf/anemoi-models` clona código de hace dos
años sin que nada se lo advierta. Clonar siempre `anemoi-core`.

**Señal de colaboración institucional, no de popularidad.** `anemoi-core` tiene **133 forks para
177 ★** (ratio 0,75) y `anemoi-datasets` **84 forks para 88 ★** (0,95). En esta KB el ratio normal
de un repo de laboratorio es de 0,1–0,3. Un ratio cercano a 1 no significa tracción de comunidad:
significa que **los servicios meteorológicos nacionales están trabajando dentro del repo**. Para un
*engagement* eso importa más que las estrellas: el marco no depende de un mantenedor.

### 2. Acceso a datos: la respuesta directa al problema AGPL que esta KB llevaba cinco pases señalando

| Repo | Licencia (byte-read) | ★ | Forks | Push | Madurez | Qué resuelve |
|------|----------------------|---|-------|------|---------|--------------|
| [ecmwf/ecmwf-opendata](https://github.com/ecmwf/ecmwf-opendata) | **Apache-2.0** (11.356 B) | 342 | 55 | 2026-11-20 | sin *badge* | Cliente de los **datos abiertos del IFS/AIFS de ECMWF**. Es el sustituto permisivo de `open-meteo` para pronóstico determinista y de conjunto |
| [blaylockbk/Herbie](https://github.com/blaylockbk/Herbie) | **MIT** (1.078 B) | **801** | 148 | 2026-11-17 | — | Descarga **HRRR, RAP, GFS, GEFS, IFS** desde NOMADS y desde los *NODD partners* (AWS, Google, Azure). El equivalente norteamericano, y el repo con más tracción de esta capa |
| [ecmwf/cfgrib](https://github.com/ecmwf/cfgrib) | **Apache-2.0** (11.356 B) | 465 | 89 | 2026-11-20 | sin *badge* | GRIB → modelo de datos NetCDF/CF, el puente a `xarray` |
| [ecmwf/eccodes](https://github.com/ecmwf/eccodes) | **Apache-2.0** | 275 | 113 | 2026-11-23 | `graduated` | Biblioteca C de codificación/decodificación GRIB y BUFR. Es el suelo de todo lo anterior |
| [ecmwf/eccodes-python](https://github.com/ecmwf/eccodes-python) | **Apache-2.0** | 138 | 37 | 2026-11-20 | — | Enlace Python de `eccodes` |
| [earthobservations/wetterdienst](https://github.com/earthobservations/wetterdienst) | **MIT** (`LICENSE.md` 1.082 B; manifiesto `license-expression = "MIT"`) | 457 | 67 | 2026-11-23 | — | Cliente unificado de datos **observados** de servicios nacionales (DWD y otros). Observación, no pronóstico: es la verdad-terreno para validar |
| [ecmwf/earthkit-data](https://github.com/ecmwf/earthkit-data) | **Apache-2.0** | 124 | 34 | 2026-11-23 | **`graduated`** | Interfaz agnóstica de formato (GRIB, NetCDF, Zarr, CSV, BUFR) |
| [ecmwf/earthkit-meteo](https://github.com/ecmwf/earthkit-meteo) | **Apache-2.0** | 17 | 14 | 2026-11-20 | **`graduated`** | Cálculos meteorológicos estándar (estabilidad, humedad, viento) |
| [ecmwf/earthkit-plots](https://github.com/ecmwf/earthkit-plots) | **Apache-2.0** | 27 | 17 | 2026-11-20 | **`graduated`** | Visualización con plantillas de ciencia de la tierra |
| [ecmwf/earthkit-hydro](https://github.com/ecmwf/earthkit-hydro) | **Apache-2.0** | 36 | 4 | 2026-11-20 | **`graduated`** | Funciones hidrológicas: la pieza para **hidroeléctrica**, que esta KB tenía con 0 menciones |
| [ecmwf/earthkit-regrid](https://github.com/ecmwf/earthkit-regrid) | ⚠️ **Apache-2.0 sólo en el manifiesto** (`pyproject.toml`: `license = { text = "Apache License Version 2.0" }`); **no hay fichero `LICENSE`** y la rama por defecto es `develop` | 11 | 4 | 2026-11-20 | `emerging` | Re-mallado entre rejillas. Coherente: es la pieza menos madura de la familia |
| [ecmwf/earthkit-workflows](https://github.com/ecmwf/earthkit-workflows) | **Apache-2.0** | 13 | 0 | 2026-11-20 | `emerging` | Encadenado de pasos de procesamiento |
| [ecmwf/climetlab](https://github.com/ecmwf/climetlab) | **Apache-2.0** | 392 | 55 | 2026-11-20 | sin *badge* | ⚠️ **Predecesor de `earthkit`**. 392 ★ heredadas; para proyecto nuevo usar `earthkit-data` |

### 3. Los modelos: `ecmwf/codex` da una señal de aptitud para producción que las estrellas no dan

| Repo | Licencia **del código** (byte-read) | ★ | Push | Origen | Nota |
|------|-------------------------------------|---|------|--------|------|
| [ecmwf-lab/ai-models](https://github.com/ecmwf-lab/ai-models) | **Apache-2.0** | 606 | 2026-08-06 | EMEA | *Runner* con plugins para correr modelos de IA con datos de ECMWF. Vía histórica; la vía viva es `anemoi-inference` |
| [NVIDIA/physicsnemo](https://github.com/NVIDIA/physicsnemo) | **Apache-2.0** (manifiesto `license = "Apache-2.0"`, `LICENSE.txt` 11.438 B) | **3.475** | 2026-11-23 | North America | Marco de *deep learning* para física. El repo con más tracción de toda esta capa |
| [NVIDIA/earth2studio](https://github.com/NVIDIA/earth2studio) | **Apache-2.0** (manifiesto + `LICENSE` 11.319 B) | 1.255 | 2026-11-23 | North America | Marco de *workflows* de IA de clima/tiempo: inferencia, perturbación de conjunto, diagnósticos |
| [NVIDIA/earth2mip](https://github.com/NVIDIA/earth2mip) | **Apache-2.0** | 257 | 2026-01-28 | North America | Intercomparación de modelos. *Push* de enero de 2026: en desaceleración frente a `earth2studio` |
| [google-research/weatherbench2](https://github.com/google-research/weatherbench2) | **Apache-2.0** (`LICENSE` 11.357 B) | 650 | 2026-11-17 | North America | **El banco de pruebas de referencia** del sector |
| [google-research/weatherbenchX](https://github.com/google-research/weatherbenchX) | **Apache-2.0** | 277 | 2026-11-23 | North America | Marco modular de evaluación: el sucesor, más activo que el original |
| [HFAiLab/OpenCastKit](https://github.com/HFAiLab/OpenCastKit) | **MIT** (1.063 B, rama `master`) | 385 | 2023-04-18 | APAC | Implementación abierta de FourCastNet y GraphCast. ⚠️ *Push* de abril de 2023: **inventariado por procedencia y licencia, no como base de producto** |
| [shiyu-coder/WindFM](https://github.com/shiyu-coder/WindFM) | **MIT** (1.081 B, rama `master`) | 126 | 2025-09-17 | APAC | *Foundation model* de **pronóstico de potencia eólica *zero-shot***. Único FM específico de potencia eólica inventariado. ⚠️ *push* de septiembre de 2025 |

### 4. El sustrato de datos: lo que hace que un cubo de 10 TB sea operable

Esta capa no es «infra genérica de PyData»: es **la superficie de integración real**, porque ERA5,
AIFS y los *reanalysis* se distribuyen hoy como **Zarr**, y el coste de un producto de forecasting
está en mover y versionar ese cubo, no en el modelo.

| Repo | Licencia (byte-read) | ★ | Forks | Push | Qué aporta a un producto energético |
|------|----------------------|---|-------|------|--------------------------------------|
| [pydata/xarray](https://github.com/pydata/xarray) | **Apache-2.0** | 4.240 | 1.536 | 2026-11-22 | Arrays N-dimensionales etiquetados: el tipo de dato de toda esta capa |
| [zarr-developers/zarr-python](https://github.com/zarr-developers/zarr-python) | **MIT** (manifiesto `license = "MIT"`, `LICENSE.txt` 1.123 B) | 2.092 | 485 | 2026-11-19 | Formato de array troceado y comprimido, nativo de objeto |
| [earth-mover/icechunk](https://github.com/earth-mover/icechunk) | **Apache-2.0** (`LICENSE` 11.343 B) | 708 | 95 | 2026-11-23 | **Motor de almacenamiento transaccional** de tensores: *commits* y *snapshots* sobre Zarr. Es lo que hace **reproducible** un pronóstico ante un regulador |
| [zarr-developers/VirtualiZarr](https://github.com/zarr-developers/VirtualiZarr) | **Apache-2.0** | 312 | 76 | 2026-11-18 | Convierte archivos GRIB/NetCDF existentes en Zarr **virtual**, sin copiarlos |
| [fsspec/kerchunk](https://github.com/fsspec/kerchunk) | **MIT** (1.062 B) | 370 | 99 | 2026-09-15 | Acceso «cloud-friendly» a archivo histórico. Antecesor de VirtualiZarr |
| [pangeo-forge/pangeo-forge-recipes](https://github.com/pangeo-forge/pangeo-forge-recipes) | **Apache-2.0** | 134 | 51 | 2026-11-02 | ETL declarativo de datasets científicos sobre Apache Beam |
| [zarr-developers/zarr-specs](https://github.com/zarr-developers/zarr-specs) | **CC-BY-4.0** | 116 | 40 | 2026-11-17 | La **especificación**. CC-BY en un repo de especificación es la convención correcta, no un riesgo (regla de la casa, como en `eclipse-tractusx`) |
| [earth-mover/aifs-demo](https://github.com/earth-mover/aifs-demo) | **Apache-2.0** | 44 | 7 | 2026-10-21 | Demo de **AIFS corriendo en nube**: la referencia más corta de extremo a extremo que existe |

### 5. Del pronóstico meteorológico a la potencia: la capa que esta KB tenía a un tercio

| Repo | Licencia (byte-read) | ★ | Forks | Push | Origen | Papel |
|------|----------------------|---|-------|------|--------|-------|
| [openclimatefix/graph_weather](https://github.com/openclimatefix/graph_weather) | **MIT** | 305 | 95 | 2026-11-23 | EMEA | Modelos de pronóstico basados en grafos (implementación del trabajo de Keisler) |
| [openclimatefix/metnet](https://github.com/openclimatefix/metnet) | **MIT** | 305 | 64 | 2026-11-23 | EMEA | MetNet y MetNet-2 en PyTorch: *nowcasting* de precipitación |
| [openclimatefix/skillful_nowcasting](https://github.com/openclimatefix/skillful_nowcasting) | **MIT** | 301 | 70 | 2026-11-23 | EMEA | DGMR de DeepMind reimplementado: *nowcasting* generativo de radar |
| [openclimatefix/pvnet](https://github.com/openclimatefix/pvnet) | **MIT** (1.076 B) | 63 | 51 | 2026-10-30 | EMEA | **Pronóstico fotovoltaico a escala nacional**. 51 forks sobre 63 ★: ratio 0,8, el patrón institucional otra vez |
| [openclimatefix/open-data-pvnet](https://github.com/openclimatefix/open-data-pvnet) | **MIT** | 56 | 49 | 2026-02-16 | EMEA | PVNet entrenado **sólo con datos abiertos**: la variante reproducible sin contratos de datos |
| [openclimatefix/quartz-frontend](https://github.com/openclimatefix/quartz-frontend) | **MIT** | 112 | 42 | 2026-11-20 | EMEA | *Front-end* del producto de *nowcasting* |
| [openclimatefix/open-source-quartz-solar-forecast](https://github.com/openclimatefix/open-source-quartz-solar-forecast) | **MIT** | 163 | 117 | 2026-09-06 | EMEA | *(ya inventariado)* Pronóstico solar a nivel de sitio |
| [metno/gridpp](https://github.com/metno/gridpp) | ⚠️ **LGPL-3.0** (`LICENSE` 7.651 B, primera línea `GNU LESSER GENERAL PUBLIC LICENSE`; además un `COPYING` de 709 B con el *copyright* del Instituto Meteorológico Noruego) | 65 | 19 | 2026-09-30 | EMEA | **Post-procesado** de pronóstico en rejilla: corrección de sesgo contra observación. La pieza que convierte un modelo global en un pronóstico local utilizable. **Dependencia, nunca base a forkear** |
| [DVPombo/SOLETE](https://github.com/DVPombo/SOLETE) | **MIT** (1.063 B) | 29 | 11 | 2026-11-14 | EMEA | *Toolkit* del dataset **SOLETE** (DTU): exploración, control de calidad y forecasting con datos reales de planta híbrida solar+eólica |
| [SolarArbiter/solarforecastarbiter-core](https://github.com/SolarArbiter/solarforecastarbiter-core) | **MIT** | 47 | 22 | **2023-05-22** | North America | ⚠️ **Dormido.** Era el marco de evaluación de pronóstico solar financiado por el DOE. Ver §7 |

### 6. `ecmwf/codex`: 12 ★ que gobiernan una organización de ~40 repos

El hallazgo de método de este pase no es un repo grande, es un repo diminuto:
[ecmwf/codex](https://github.com/ecmwf/codex) (**Apache-2.0**, 12 ★, 6 forks, *push* 2026-11-20),
«Guidelines for development of software and services at ECMWF». Contiene una **taxonomía formal de
madurez de cinco niveles** que **todo repo de la organización debe mostrar como *badge* al principio
de su README**:

| Nivel | Qué declara el productor, literal |
|-------|-----------------------------------|
| `graduated` | *«ready for operations, and typically used by ECMWF and/or its Member and Co-operating States in operations»* |
| `incubating` | *«mostly feature-complete… If this software is to be used in operational systems you are **strongly advised to use a released tag in your system configuration**»* |
| `emerging` | *«early stages of development… not yet feature-complete and not stable»* |
| `sandbox` | *«experimental, proof-of-concept»* |
| `archived` | *«should not be used for any active development or operational purposes»* |

**Esto es una señal de aptitud para producción, declarada por quien escribe el código, legible por
máquina** (`grep -oE 'Project%20Maturity/[a-z]+_badge\.svg' README.md`) y **ortogonal a las
estrellas**. Esta KB lleva dos pases peleando con que la tracción engaña (T19: las estrellas se
compran en este sector; T47: la tracción está decorrelacionada de la usabilidad). Un *badge* de
madurez es el antídoto: no mide cuánta gente mira el repo, mide **si el autor lo pondría en
operación**.

**Matriz medida sobre los 17 repos de ECMWF que este pase propone** (`graduated` 5 · `incubating` 5
· `emerging` 2 · sin *badge* 5):

- **`graduated`** → `earthkit-data`, `earthkit-meteo`, `earthkit-plots`, `earthkit-hydro`, `eccodes`
- **`incubating`** → **toda** la familia `anemoi` (`-core`, `-inference`, `-datasets`, `-transform`, `-utils`)
- **`emerging`** → `earthkit-regrid`, `earthkit-workflows`
- **sin *badge*** (anteriores al convenio) → `ecmwf-opendata`, `cfgrib`, `climetlab`, `multio`, `skinnywms`

**La conclusión de arquitectura sale de la matriz, no de una opinión: en 2026 el plano de datos de
ECMWF se puede poner en producción y el plano de modelo hay que fijarlo a un *tag*.** Es, además,
exactamente lo que la propia ECMWF pide por escrito para `incubating`.

### 7. Ceros y delgadeces **medidas** en este pase (no silencios)

| Qué se buscó | Instrumento | Resultado medido | Lectura |
|--------------|-------------|------------------|---------|
| Riesgo de incendio / vegetación para utilities | `fire danger index license:mit` (8) · `org:NCAR fire` (9) | Techo de **17 ★**: [NCAR/fire-indices](https://github.com/NCAR/fire-indices) (MIT, *push* 2024-09-19), [NCAR/fire_behavior](https://github.com/NCAR/fire_behavior) (Apache-2.0, 11 ★, 2026-11-06), [NCAR/finn](https://github.com/NCAR/finn) (MIT, 12 ★) | **Capa delgada, no ausente.** Los motores reales están acoplados dentro de WRF-Fire / código de investigación. Para un PSPS o un plan de vegetación hay índices permisivos pero **no hay plataforma**: es desarrollo, no integración |
| Evaluación de pronóstico solar con respaldo institucional (NA) | `solarforecastarbiter` (5 repos) | `-core` 47 ★ MIT **2023-05-22**, `-dashboard` 2023-05-01, `-api` 2024-05-21 | **Norteamérica tiene los modelos y los datos y dejó caducar su marco de evaluación.** El hueco lo ocupa `weatherbench2`/`weatherbenchX` (Apache-2.0, activos), que evalúan **atmósfera**, no **potencia**. Hueco real y nombrable |
| Repos institucionales LATAM en esta capa | 4 consultas CORTAS (T27): `pronostico solar` (14) · `energia solar brasil` (27) · `ONS carga` (34) · `irradiancia` (82) | Techo **5 ★**; mejor hallazgo [MateusFPavan/ons-carga-eda](https://github.com/MateusFPavan/ons-carga-eda) (MIT, **1 ★**, 2026-08-25, pronóstico day-ahead SE/CO de Brasil con *foundation model*) | **Cero institucional, medido con el instrumento que esta KB ya validó.** Contrasta con el hallazgo propio del pase 16 (la organización `onsbr`, 13 repos): **LATAM tiene la capa de datos de red y no tiene la capa de modelo meteorológico**. Ver `intel/market.md` |

### 8. Notas de verificación de este pase

- **75/75 direcciones vivas** por `git ls-remote --exit-code -h` (instrumento independiente de la
  API de búsqueda). Dos *slugs* de control inventados (`ecmwf/anemoi-nonexistent-control-xyz`,
  `openclimatefix/pvnet-control-404`) devolvieron **muertos**: el detector funciona.
- **6 de 75 repos no tienen `main` como rama por defecto**: `cfgrib` y `eccodes` (`master`),
  `earthkit-regrid` (`develop`), `WindFM`, `OpenCastKit` y `gridpp` (`master`). Un *probe* que sólo
  consulta `main` reporta «sin licencia» en los seis. La regla de leer `--symref HEAD` **antes** de
  pedir ficheros no es opcional.
- **`ecmwf/cfgrib` no tiene `README.md`: tiene `README.rst` en `master`.** La lección del pase 11
  («el README `.adoc` que escondía una arquitectura») **generaliza a `.rst`**, y le pasa al repo con
  465 ★ de esta capa.
- ⚠️ **`NVIDIA/physicsnemo` dispara un falso positivo de T56 y conviene saberlo.** Su `LICENSE.txt`
  (11.438 B) **no empieza** con `Apache License`: empieza con `Copyright (c) 2023 - 2026 NVIDIA
  CORPORATION & AFFILIATES. All rights reserved.`. Por la regla de la primera línea no blanca
  (T56), un detector lo marcaría como sospechoso. Lo resuelven **el manifiesto** (`pyproject.toml`:
  `license = "Apache-2.0"`, `license-files = ["LICENSE.txt", "THIRD_PARTY_NOTICES.md"]`) y **el
  tamaño** (11.438 B está dentro del rango canónico Apache 10.141–11.559 B). **T56 detecta
  impostores pero produce falsas alarmas sobre preámbulos corporativos; T46 manifiesto-primero es
  el desempate.** Ver T79.
- **`openclimatefix/pvnet` apunta en su manifiesto a un fichero que no existe**:
  `license={file="LICENCE"}` (ortografía británica) mientras el repo sirve `LICENSE` (americana,
  1.076 B, MIT). `LICENCE` devuelve **404**. Un escáner que siga la ruta del manifiesto no encuentra
  licencia en un repo que sí la tiene.

## El plano de forja: 9 repos permisivos o LGPL que no estaban porque no están en GitHub (pase 19, 2026-11-24)

**Qué midió este pase y por qué es distinto de los dieciocho anteriores.** Las 618 direcciones que
esta KB tenía inventariadas estaban **todas** en `github.com`: `grep -o "gitlab.com/..."` sobre los
15.932 renglones del repo devolvía **0 resultados**. El instrumento de inventario no estaba sesgado
por vocabulario —el sesgo que el pase 16 encontró y corrigió— sino por **forja**. La diferencia
importa porque un sesgo de forja **se mide sobre URLs, no sobre palabras**, y por lo tanto es
inmune al artefacto de idioma que invalidó cuatro de los huecos que este mismo pase creyó encontrar
al principio (ver **T88**).

Lo que había del otro lado es la familia institucional alemana de modelado energético: **DLR**
(Centro Aeroespacial Alemán), **DIW Berlin** y **OFFIS**. Siete de las nueve piezas son
permisivas; cuatro tuvieron *push* en los nueve días previos a este pase.

| Nombre | Licencia | Descripción | ★ | Forks | Último push | Rama por defecto | Región origen |
|--------|----------|-------------|---|-------|-------------|------------------|---------------|
| [AMIRIS](https://gitlab.com/dlr-ve/esy/amiris/amiris) | **Apache-2.0** | Modelo **basado en agentes** de mercados eléctricos: simula cómo pujan los actores bajo distintas condiciones regulatorias. DLR, en desarrollo desde 2008, abierto desde 2021, publicado en JOSS | 21 | 12 | **2026-11-20** | `dev` | EMEA |
| [REMix](https://gitlab.com/dlr-ve/esy/remix/framework) | **BSD-3-Clause** | Marco de **optimización** de sistemas energéticos para evaluación tecno-económica de diseños futuros. El complemento de AMIRIS: AMIRIS pregunta «cómo se comportan los actores», REMix pregunta «cuál es el óptimo de coste» | 13 | 1 | **2026-11-18** | `dev` | EMEA |
| [FAME-Core](https://gitlab.com/fame-framework/fame-core) | **Apache-2.0** | Núcleo Java del marco agéntico **FAME** sobre el que corre AMIRIS. Es la pieza reutilizable: un marco ABM energético genérico, no un modelo de mercado concreto | 5 | 1 | **2026-11-20** | `dev` | EMEA |
| [FAME-Io](https://gitlab.com/fame-framework/fame-io) | **Apache-2.0** | Configuración y lectura/escritura de escenarios para FAME (paquete `fameio` en PyPI). Es el envoltorio Python de la pila Java | 5 | 7 | **2026-11-17** | `dev` | EMEA |
| [AMIRIS-Py](https://gitlab.com/dlr-ve/esy/amiris/amiris-py) | **Apache-2.0** ⚠️ ver nota | Interfaz Python para ejecutar AMIRIS (`amirispy` en PyPI). **La API de GitLab la reporta como `other`**: es un falso negativo de disposición REUSE, no una restricción | 4 | 2 | 2026-11-05 | `dev` | EMEA |
| [FAME-Gui](https://gitlab.com/fame-framework/fame-gui) | **Apache-2.0** | Interfaz gráfica para FAME. ⚠️ *Push* 2025-11-29: un año sin movimiento mientras el núcleo se mueve cada semana. Usar el núcleo, no la GUI | 2 | 0 | 2025-11-29 | `main` | EMEA |
| [DIETERpy](https://gitlab.com/diw-evu/dieter_public/dieterpy) | **MIT** | Envoltorio Python de **DIETER** (*Dispatch and Investment Evaluation Tool with Endogenous Renewables*), modelo de sector eléctrico del **DIW Berlin**. ⚠️ *Push* 2024-08-23 | 4 | 0 | 2024-08-23 | `main` | EMEA |
| [mosaik](https://gitlab.com/mosaik/mosaik) | **LGPL-2.1** | Marco de **co-simulación** de smart grids de **OFFIS**: acopla simuladores heterogéneos por una API común. Es el par europeo de `HELICS`, que esta KB ya tenía — y llevaba dieciocho pases ausente | 19 | 12 | **2026-11-11** | `develop` | EMEA |
| [MIDAS](https://gitlab.com/midas-mosaik/midas) | **LGPL-3.0-only** ⚠️ ver nota | Conjunto de escenarios y simuladores listos para `mosaik`: baja la barrera de entrada a la co-simulación. **La API lo reporta como `other`**; resuelto por lectura de fichero: es copyleft, no permisivo | 6 | 3 | 2026-10-23 | `development` | EMEA |

**Cómo se verificó cada fila (cuatro oráculos, ninguno suficiente por sí solo).** La API de GitLab
(`/api/v4/projects/<path>?license=true`) da `license.key`, estrellas, forks, `last_activity_at` y
—a diferencia de la API de GitHub bajo el alcance de esta sesión— **`default_branch` en la misma
llamada**. Encima de eso se leyó el fichero de licencia crudo
(`gitlab.com/<path>/-/raw/<rama>/LICENSE[.txt]`): AMIRIS 10.217 B con *«Apache License / Version
2.0, January 2004»* en los renglones 3-4, FAME-Core 10.212 B, REMix 1.542 B con *«BSD 3-Clause
License»* en el primer renglón no vacío, DIETERpy 1.151 B con *«MIT License»*, `mosaik` 24.436 B y
MIDAS 7.648 B, ambos encabezados *«GNU LESSER GENERAL PUBLIC LICENSE»*. Para los dos casos `other`
se usó un tercer oráculo, el identificador SPDX dentro del manifiesto, y un cuarto, los
clasificadores de PyPI. Ver **T84**.

⚠️ **Trampa analítica de esta tabla, y es la más importante: «agente» aquí no significa lo mismo.**
AMIRIS y FAME son **modelos basados en agentes** (ABM): agentes económicos que pujan en un mercado
simulado. **No son agentes LLM**, no llaman herramientas y no hay un modelo de lenguaje en el lazo.
Son el motor de simulación *sobre el que* un agente LLM podría razonar — exactamente el papel que
`assume-framework/assume` (MIT, Fraunhofer IEE) ya ocupa en esta KB. Proponer AMIRIS como «agente
de IA» en material comercial sería una tergiversación verificable por el cliente en treinta
segundos de lectura del README.

⚠️ **Lo que NO se afirma.** Las estrellas de esta tabla (21, 19, 13, 5, 5, 4, 4, 2) **no son
comparables con las de GitHub** y no significan abandono: la población de usuarios de `gitlab.com`
es otra. AMIRIS con 21 ★ es el modelo insignia de mercados eléctricos del DLR, con DOI en JOSS y
diecisiete años de desarrollo. El criterio de vitalidad en esta tabla es `last_activity_at` +
autoría institucional + DOI, nunca la estrella. Ver **T85**.

⚠️ **Exclusión medida en esta misma barrida.** **GENESYS** (RWTH Aachen, modelo del sistema
eléctrico europeo, LGPLv2.1) aparece listado como abierto en el wiki de la openmod-initiative, pero
su acceso es *«on application»*: no hay repositorio descargable. Un modelo con licencia libre y
acceso bajo solicitud **no es una base sobre la que presupuestar**. ⚠️ Dato de `WebSearch`, sin
verificar contra fuente primaria (el wiki de openmod no es alcanzable desde esta sesión).

## Pase 20 (2026-11-28) — la capa de programación hidrotérmica estocástica: el motor es MPL, los modelos son MIT y las instituciones son brasileñas

> Plano virgen por grep de control sobre **13 términos independientes** (`SDDP`, `hydrothermal`,
> `NEWAVE`, `DECOMP`, `embalse`, `predespacho`, `caudal`, `streamflow`, `inflow`, `msppy`, `pywr`,
> `InfrastructureSystems`, `stochastic dual dynamic` = 0) aunque `Sienna` ya aparecía 24 veces.
> **Todas las licencias de esta sección se leyeron en bytes** desde `raw.githubusercontent.com`
> sobre la rama por defecto resuelta con `git ls-remote --symref`, nunca desde el campo de la API.

### Por qué este plano importa comercialmente

Un sistema hidrotérmico decide **cuánta agua guardar**. Guardar de más desperdicia energía barata;
guardar de menos obliga a encender térmico caro o a racionar. La decisión se toma hoy con
información incompleta sobre la lluvia de los próximos meses, así que **no es un problema de
pronóstico sino de valoración de incertidumbre**: el resultado útil no es «va a llover X» sino
«el agua almacenada vale Y». Ese valor del agua es lo que entra en el despacho, en la oferta al
mercado y en el expediente ante el regulador. Es el único entregable del plano que un gerente de
operaciones puede defender ante su regulador y ante su CFO con el mismo documento.

### Capa 1 — Motor de optimización multietapa

| Repo | Licencia (bytes / sha256_12) | ★ | Push | Rama | Descripción |
|---|---|---|---|---|---|
| [odow/SDDP.jl](https://github.com/odow/SDDP.jl) | **MPL-2.0** (15.682 B / `41a786ff701a`) | 362 | 2026-11-21 | `master` | Extensión de JuMP para *Stochastic Dual Dynamic Programming*. **La referencia del plano.** La API decía `NOASSERTION` |
| [JuliaStochOpt/StructDualDynProg.jl](https://github.com/JuliaStochOpt/StructDualDynProg.jl) | **MIT** (1.176 B / `077575d87260`) | 23 | 2026-11-23 | `master` | SDDP sobre StructJuMP. Segunda implementación viva = la interfaz se está estabilizando |
| [leoschleier/sddip](https://github.com/leoschleier/sddip) | **MIT** (1.068 B / `944e9d1a1c47`) | 25 | 2026-05-11 | `main` | SDDiP: la variante **entera**, que es la que admite arranque/parada de unidades |
| [LearningToOptimize/DecisionRules.jl](https://github.com/LearningToOptimize/DecisionRules.jl) | **MIT** (1.072 B / `f75b13ca7e1d`) | 6 | 2026-11-27 | `main` | Reglas de decisión para programación estocástica multietapa |
| [psrenergy/LightBenders.jl](https://github.com/psrenergy/LightBenders.jl) | **MPL-2.0** (16.724 B / `4b89d4518bd1`) | 5 | 2026-09-08 | `master` | Descomposición de Benders de PSR — el ladrillo de abajo del método |

### Capa 2 — Modelos hidrotérmicos y de red

| Repo | Licencia (bytes / sha256_12) | ★ | Push | Rama | Descripción |
|---|---|---|---|---|---|
| [PREP-NexT/PREP-SHOT](https://github.com/PREP-NexT/PREP-SHOT) | GPL-3.0 (35.148 B / `8b1ba204bb69`) | 586 | 2026-10-14 | `main` | **NUS Singapur.** Expansión de capacidad y transmisión acoplada a operación hidro de corto plazo. **GPL: referencia y validador, no cimiento** |
| [LAMPSPUC/HydroPowerModels.jl](https://github.com/LAMPSPUC/HydroPowerModels.jl) | **MIT** (1.085 B / `fae8f80743ac`) | 13 | **2026-11-28** | `main` | **PUC-Rio.** Optimización hidrotérmica multietapa sobre red de potencia. El repo mantenido |
| [Sienna-Platform/HydroPowerSimulations.jl](https://github.com/Sienna-Platform/HydroPowerSimulations.jl) | **BSD-3-Clause** (1.535 B / `501cc6710f68`) | 14 | 2026-11-07 | `main` | Extensión de `PowerSimulations.jl` para dispositivos hidráulicos. **El eslabón que faltaba en el inventario de Sienna** |
| [Sienna-Platform/PowerSimulations.jl](https://github.com/Sienna-Platform/PowerSimulations.jl) | **BSD-3-Clause** (1.588 B / `605ca9ab8b34`) | 319 | 2026-11-20 | `main` | *Unit commitment* y despacho secuencial. **Ya inventariado**; acá se le añade el `sha256_12` de su `LICENSE` |
| [Sienna-Platform/PowerSystems.jl](https://github.com/Sienna-Platform/PowerSystems.jl) | **BSD-3-Clause** (1.588 B / `605ca9ab8b34`) | 373 | 2026-11-18 | `main` | Modelo de datos del ecosistema. **Ya inventariado.** Su `LICENSE` es **byte-idéntico** al anterior |
| [psrenergy/IARA.jl](https://github.com/psrenergy/IARA.jl) | **MPL-2.0** (16.874 B / `fa0df820fdbb`) | 11 | 2026-11-18 | `main` | **PSR + CCEE.** Análisis de opciones de **diseño de mercado** eléctrico |
| [Bittencourt/openDESSEM](https://github.com/Bittencourt/openDESSEM) | **MIT** (1.083 B / `0f3604aacd56`) | 2 | 2026-07-14 | `master` | Implementación abierta de **DESSEM**, el modelo oficial de corto plazo del despacho brasileño |
| [rjmalves/sddp-lab](https://github.com/rjmalves/sddp-lab) | **MIT** (1.069 B / `b7dff904de93`) | 1 | 2026-11-19 | `main` | Laboratorio de metodologías SDDP a pequeña escala |
| [OpenSimHub/OpenHPL](https://github.com/OpenSimHub/OpenHPL) | **MPL-2.0** (16.724 B / `4b89d4518bd1`) | 39 | 2026-11-10 | `master` | Librería Modelica de central hidroeléctrica: dinámica de tubería y golpe de ariete |
| [SOLARIS-JHU/DFL-UPHES](https://github.com/SOLARIS-JHU/DFL-UPHES) | **MIT** (1.067 B / `5b0fa6e178a7`) | 8 | 2026-09-16 | `main` | *Decision-focused learning* para bombeo hidráulico subterráneo day-ahead |
| [Fraktal-Norge-AS/HydroRL](https://github.com/Fraktal-Norge-AS/HydroRL) | **MIT** (1.072 B / `6d3caa1df41f`) | 2 | 2023-06-05 | `main` | RL para programación hidroeléctrica (Noruega). **~41 meses sin push** |
| [josiasritter/nechi-reservoir-network](https://github.com/josiasritter/nechi-reservoir-network) | **MIT** (1.068 B / `a00aee3f56fc`) | 7 | 2023-08-18 | `master` | Modelo operativo de la red de embalses del **Nechí, Colombia** |

### Capa 3 — Afluencias: hidrología física y aprendida

| Repo | Licencia (bytes / sha256_12) | ★ | Push | Rama | Descripción |
|---|---|---|---|---|---|
| [neuralhydrology/neuralhydrology](https://github.com/neuralhydrology/neuralhydrology) | **BSD-3-Clause** (1.522 B / `24f55e857ae6`) | 598 | 2026-11-26 | `master` | LSTM lluvia-escurrimiento. **El artefacto permisivo más estrellado del plano** |
| [Deltares/Wflow.jl](https://github.com/Deltares/Wflow.jl) | **MIT** (1.081 B / `c86f059ee60a`) | 168 | 2026-11-26 | `master` | Modelo hidrológico distribuido: la afluencia **física**, no aprendida |
| [Deltares/Ribasim](https://github.com/Deltares/Ribasim) | **MIT** (1.069 B / `9e716300e281`) | 64 | 2026-11-27 | `main` | Asignación de recursos hídricos: el agua como restricción **multiuso** (riego, consumo, ecología) |
| [Deltares/Ribasim-NL](https://github.com/Deltares/Ribasim-NL) | **MIT** (API) | 8 | 2026-11-28 | `main` | La instancia nacional neerlandesa: el ejemplo de cómo se parametriza un país |
| [energy-modelling-toolkit/hydro-power-database](https://github.com/energy-modelling-toolkit/hydro-power-database) | CC-BY-4.0 (18.649 B / `95df2e956486`) | 70 | 2026-01-19 | `master` | Base JRC de centrales hidroeléctricas. **Es dato: CC-BY sobre datos es la convención correcta, no un riesgo** |

### Capa 4 — Escenarios y series de tiempo (lo que alimenta la incertidumbre)

| Repo | Licencia (bytes / sha256_12) | ★ | Push | Rama | Descripción |
|---|---|---|---|---|---|
| [LAMPSPUC/StateSpaceModels.jl](https://github.com/LAMPSPUC/StateSpaceModels.jl) | **MIT** (1.129 B / `07c60bcbfd72`) | 295 | 2026-08-24 | `master` | Modelos de espacio de estados. **El repo más estrellado de LAMPS/PUC-Rio** |
| [kirui93/ScenTrees.jl](https://github.com/kirui93/ScenTrees.jl) | **MIT** (1.087 B / `3785d08dbd51`) | 27 | 2024-02-19 | `master` | Generación de **árboles y retículas de escenarios** — la estructura que consume SDDP |
| [LAMPSPUC/StateSpaceLearning.jl](https://github.com/LAMPSPUC/StateSpaceLearning.jl) | **MIT** (API) | 21 | 2026-09-22 | `main` | Espacio de estados por regularización |
| [LAMPSPUC/Sarimax.jl](https://github.com/LAMPSPUC/Sarimax.jl) | **MIT** (API) | 19 | 2026-11-01 | `main` | SARIMA formulado como problema de optimización en JuMP |
| [LAMPSPUC/NonParametricNORTA.jl](https://github.com/LAMPSPUC/NonParametricNORTA.jl) | **MIT** (1.108 B / `4ee25ecc19d5`) | 5 | 2024-08-28 | `main` | NORTA: correlaciona escenarios preservando marginales no paramétricas |
| [LAMPSPUC/ApplicationDrivenLearning.jl](https://github.com/LAMPSPUC/ApplicationDrivenLearning.jl) | **MIT** (API) | 5 | 2026-09-13 | `main` | Entrena el predictor contra el costo de la **decisión**, no contra el error |
| [LAMPSPUC/PWF.jl](https://github.com/LAMPSPUC/PWF.jl) | **MIT** (1.117 B / `3e3422ac2f8d`) | 20 | 2023-08-17 | `master` | Lee el formato `.pwf` del sistema eléctrico brasileño. **Activo de localización, ~39 meses sin push** |
| [psrenergy/PSRClassesInterface.jl](https://github.com/psrenergy/PSRClassesInterface.jl) | **MPL-2.0** (16.724 B / `4b89d4518bd1`) | 9 | 2025-10-17 | `master` | Interfaz a las estructuras de datos de PSR |
| [psrenergy/Quiver.jl](https://github.com/psrenergy/Quiver.jl) | **MIT** (1.059 B / `fc54599a2d1a`) | 6 | 2026-11-11 | `master` | Formato de series temporales de PSR |

### La frase que hay que llevarse de este inventario

**El motor es MPL-2.0, los modelos son MIT y las instituciones son brasileñas.** `SDDP.jl`
—la pieza sobre la que se apoya todo— es **copyleft débil por archivo**: se puede combinar con
código propietario en archivos separados, pero **las modificaciones al propio `SDDP.jl` deben
publicarse**. Eso no lo descalifica; obliga a una decisión de arquitectura explícita y temprana:
**extender por composición, nunca por *fork* editado.** Dicho al revés, y es la buena noticia:
toda la capa que el cliente va a querer propia —modelos, escenarios, reglas de negocio, agente—
es MIT o BSD. La frontera de licencia coincide con la frontera de diferenciación.

---

## Pase 21 (2026-11-29) — la capa geoespacial de acceso a la energía: el plano más institucional de esta KB, y el que la búsqueda por defecto **no puede ver**

### Por qué este plano importa comercialmente

Veintiún pases inventariaron planificación de capacidad (`PyPSA` 337 menciones, `oemof` 95,
`TEMOA` 49, `OSeMOSYS` 41) y **cero** de la capa que decide *a quién se conecta y con qué
tecnología*: `OnSSET` 0, `electrification` 0, `minigrid` 0, `off-grid` 0, `least-cost` 0,
`nightlight` 0, `teledetección` 0, `Banco Mundial` 0. Las 33 sondas de control corrieron **en
español**, el idioma de esta KB, por T88.

El hueco importa porque esta capa es donde hay **compromisos nacionales firmados con fecha**
(Mission 300, los *National Energy Compacts*), y el entregable que esos compromisos piden —
un plan de mínimo costo defendible — es exactamente lo que estos repos producen. No es
investigación: es el documento que desbloquea desembolso.

### La verificación, antes de la tabla

Las 29 direcciones de este pase se verificaron con **GET por rango** (`HEAD` sigue bloqueado por
el proxy, T-pase-19) contra `raw.githubusercontent.com`, y **toda** licencia se leyó en bytes.
`api.github.com/repos` sigue denegado por el *scope* de la sesión, así que los metadatos vienen de
`gh api search/repositories` — **con `fork:true`, sin el cual cuatro de estos repos no existen**
(ver **T94**). Tres veredictos `NOASSERTION` de la API resultaron **MIT** al leer el archivo
(**T95**). Rango MIT medido acá: **1.067–1.164 B** sobre 14 repos, consistente con el
rango 1.059–1.176 B del pase 20 (confirma T90).

### Capa 1 — Dónde está la red hoy (percepción remota + ML)

| Repo | Licencia | ★ | Push | Rama | Qué hace |
|---|---|---|---|---|---|
| [carderne/gridfinder](https://github.com/carderne/gridfinder) | MIT (1.070 B) | 76 | 2025-01-14 | `main` | Infiere el trazado de red de **media tensión** desde luces nocturnas VIIRS + árbol de expansión mínima con las rutas como función de costo. Base del primer mapa compuesto global de red (*Scientific Data*, 2019) |
| [giacfalk/blackmaRble](https://github.com/giacfalk/blackmaRble) | CC0-1.0 (7.048 B) | 18 | 2023-12-21 | `main` | Paquete R para descargar, limpiar y graficar luces nocturnas VIIRS **Black Marble** — el insumo de `gridfinder`. CC0, no MIT: es dato/herramienta, no librería |

### Capa 2 — A quién hay que conectar (agrupamiento de demanda)

| Repo | Licencia | ★ | Push | Rama | Qué hace |
|---|---|---|---|---|---|
| [KTH-dESA/PopCluster](https://github.com/KTH-dESA/PopCluster) | MIT (1.070 B) | 1 | 2020-04-01 | `master` | Plugin **QGIS** que agrupa asentamientos con ráster de población + luces nocturnas. Es el paso que convierte píxeles en *clusters* planificables |
| [akorkovelos/HDBSCAN-Building-Clustering](https://github.com/akorkovelos/HDBSCAN-Building-Clustering) | MIT (1.068 B) | 0 | 2024-03-28 | `main` | Agrupa **huellas de edificios** con (H)DBSCAN — la versión moderna del paso anterior, cuando hay *building footprints* en vez de ráster |
| [KTH-dESA/Cluster-based_extraction_OnSSET](https://github.com/KTH-dESA/Cluster-based_extraction_OnSSET) | MIT (1.067 B) | 1 | 2019-06-19 | `master` | Extracción GIS para OnSSET cuando la unidad de análisis es el *cluster* y no la celda |

### Capa 3 — El motor de mínimo costo (grid / mini-grid / autónomo)

| Repo | Licencia | ★ | Push | Rama | Qué hace |
|---|---|---|---|---|---|
| [OnSSET/onsset](https://github.com/OnSSET/onsset) | **MIT (1.164 B, leída en bytes; la API dice `NOASSERTION`)** | 32 | **2026-11-25** | `master` | **El motor del plano.** Open Source Spatial Electrification Tool: compara red, mini-red y autónomo celda por celda y devuelve la tecnología de mínimo costo. KTH-dESA. Empujado hace 4 días |
| [global-electrification-platform/gep-onsset](https://github.com/global-electrification-platform/gep-onsset) | **MIT (1.164 B, leída en bytes; la API dice `NOASSERTION`)** | 15 | 2025-06-22 | `master` | La versión de OnSSET que corre la **Global Electrification Platform** del Banco Mundial / ESMAP. **Es un fork** — y por eso la búsqueda por defecto no lo encuentra (T94) |
| [KTH-dESA/OnSSET-2017](https://github.com/KTH-dESA/OnSSET-2017) | Apache-2.0 (11.380 B) | 0 | 2019-04-03 | `master` | La versión 2017, **Apache-2.0**: el mismo proyecto cambió de licencia entre versiones |
| [KTH-dESA/OnSSET-GEP](https://github.com/KTH-dESA/OnSSET-GEP) | Apache-2.0 (11.357 B) | 2 | 2019-05-28 | `master` | El código de OnSSET tal como se usó en la GEP original |
| [KTH-dESA/OnSSET-2016](https://github.com/KTH-dESA/OnSSET-2016) | **MIT (1.150 B, leída en bytes; la API dice `NOASSERTION`)** | 24 | 2022-06-21 | `master` | La implementación histórica. Mismo cuerpo MIT canónico, misma causa del falso veredicto |

### Capa 4 — Demanda latente y productiva (lo que hace bancable al plan)

| Repo | Licencia | ★ | Push | Rama | Qué hace |
|---|---|---|---|---|---|
| [giacfalk/M-LED](https://github.com/giacfalk/M-LED) | MIT (1.074 B) | 7 | 2025-01-27 | `master` | **Multisectoral Latent Electricity Demand**: estima la demanda que *aparecería* si hubiera suministro — riego, molienda, salud, hogar. Es el eslabón que convierte «gente sin luz» en una curva de carga |
| [akorkovelos/agrodem](https://github.com/akorkovelos/agrodem) | MIT (1.090 B) | 5 | 2023-07-06 | `master` | Demanda de agua y electricidad para **riego agrícola** con base GIS. La demanda productiva es la que paga la tarifa |
| [akorkovelos/gep_health_facilities](https://github.com/akorkovelos/gep_health_facilities) | MIT (1.068 B) | 0 | 2020-10-13 | `master` | Requerimiento eléctrico de **centros de salud** por aproximación geoespacial |
| [global-electrification-platform/CREDIT_layer](https://github.com/global-electrification-platform/CREDIT_layer) | MIT (1.088 B) | 0 | 2023-06-18 | `master` | *Custom Residential Electricity Demand Indicative Target*: la capa de objetivo de demanda residencial de la GEP |

### Capa 5 — Publicación y consulta del plan

| Repo | Licencia | ★ | Push | Rama | Qué hace |
|---|---|---|---|---|---|
| [global-electrification-platform/explorer](https://github.com/global-electrification-platform/explorer) | MIT (1.073 B) | 12 | 2024-08-29 | `develop` | El **frontend** de la Global Electrification Platform: cómo se publica un plan nacional para que un ministerio lo consulte. Rama por defecto `develop`, **no** `main` (T86) |
| [global-electrification-platform/data-service](https://github.com/global-electrification-platform/data-service) | MIT (1.073 B) | 1 | 2020-11-27 | `develop` | El servicio de datos detrás del explorador |
| [global-electrification-platform/User_Guide](https://github.com/global-electrification-platform/User_Guide) | Apache-2.0 (11.357 B) | 3 | 2024-07-18 | `master` | La guía de usuario de la GEP, como código |
| [KTH-dESA/OnSSET-Jupyter-UI](https://github.com/KTH-dESA/OnSSET-Jupyter-UI) | MIT (1.070 B) | 3 | 2019-02-25 | `master` | OnSSET simplificado en notebook — el camino más corto a una demo |

### Lo que se midió y **se excluye**, con el motivo

No es padding invertido: cada exclusión acá es una conversación comercial distinta, no un «no».

| Repo | Licencia leída | ★ | Push | Por qué no es base proponible |
|---|---|---|---|---|
| [microgridspy/microgridspy](https://github.com/microgridspy/microgridspy) | **EUPL-1.2 (13.827 B)** | 52 | 2026-10-22 | El dimensionamiento de mini-redes más activo del plano (Politecnico di Milano, SESAM) y **recíproco**. Su propia documentación dice «Apache 2.0» y **está equivocada** — ver **T96** |
| [SESAM-Polimi/MicroGridsPy-SESAM](https://github.com/SESAM-Polimi/MicroGridsPy-SESAM) | EUPL-1.2 | 31 | 2024-11-20 | El repo anterior del mismo proyecto. Rama por defecto `MicroGridsPy-2.1`, **ni `main` ni `master`** (T86). Es un fork → invisible por defecto (T94) |
| [rl-institut/offgridders](https://github.com/rl-institut/offgridders) | **GPL-3.0 (35.149 B)** | 26 | 2024-07-18 | Capacidad y despacho de suministro aislado o con red débil (Reiner Lemoine Institut). Copyleft fuerte. Rama `dev` |
| [giacfalk/Electrification_SSA_data](https://github.com/giacfalk/Electrification_SSA_data) | GPL-3.0 | 28 | 2019-08-05 | Dataset reticulado de electrificación en África subsahariana. Es **dato con código GPL** |
| [giacfalk/locationallocation](https://github.com/giacfalk/locationallocation) | GPL-3.0 | 7 | **2026-11-13** | Paquete R de *Maximal Coverage Location-Allocation* — activo este mes y directamente aplicable a ubicar mini-redes. GPL |
| [open-energy-transition/MapYourGrid](https://github.com/open-energy-transition/MapYourGrid) | **CC-BY-4.0** | 103 | 2026-10-01 | El repo más estrellado del plano y **no es software**: es una iniciativa de mapeo colaborativo de red bajo licencia **de contenido**. Proponerlo como librería es un error de categoría |
| [okrasolar/building-identification](https://github.com/okrasolar/building-identification) | **ninguna** | 2 | 2020-06-24 | ML satelital para identificar edificios, marcado `[WIP]` por sus autores y **sin archivo de licencia**. Sin licencia no hay base presupuestable |
| [carderne/PyOnSSET](https://github.com/carderne/PyOnSSET) | **GPL-3.0** | 0 | 2018-04-10 | **La trampa de fork del pase:** es un fork de [akorkovelos/PyOnSSET](https://github.com/akorkovelos/PyOnSSET), que es **MIT**. El fork es *más* restrictivo que el upstream — ver **T98** |

### La frase que hay que llevarse de este inventario

**El motor es MIT, el frontend es MIT, las instituciones son KTH y el Banco Mundial, y el
entregable nacional es un *fork*.** Las tres cosas importan juntas: se puede construir sobre todo
esto sin fricción de licencia, la autoría da defensibilidad ante un ministerio, y la unidad de
trabajo real —el caso-país— vive en forks que ninguna búsqueda por defecto devuelve.

## Comunidades energéticas y mercados locales (plano del pase 22, 2026-11-29)

Plano confirmado virgen con **43 sondas de control en español antes de buscar** (T88): `P2P` 0,
`peer-to-peer` 0, `energy community` 0, `comunidad energética` 0, `autoconsumo compartido` 0,
`clave de reparto` 0, `prosumidor` 0, `REScoop` 0, `blockchain` 0, `transactive` 0,
`aggregator` 0, `flexibility market` 0, `mercado local` 0, `citizen energy` 0, `RED II` 0,
`944/2019` 0. Dos contadores altos resultaron **artefactos de subcadena** y se midieron:
`LEM` 341 → **0** con límite de palabra (era `problema`, `implementación`, `Alemania`), y
`DSM` 67 → **0** (era `opendsm`, `dsmr`).

| Repo | Licencia | Bytes | Descripción | Verificación | Región origen |
|---|---|---|---|---|---|
| [tum-ens/HAMLET](https://github.com/tum-ens/HAMLET) | MIT | 1.139 | Toolbox agent-based de mercados locales de energía (clearing, pujas, control intercambiables); SoftwareX declara v1.2.0 | 28★, `br=master`, push 2026-10-11 | **EMEA (Alemania, TUM)** |
| [Str4vinci/breos](https://github.com/Str4vinci/breos) | BSD-3-Clause | 1.526 | *Building Renewable Energy Optimization Software*: dimensiona PV + batería por edificio (clima PVGIS, producción, envejecimiento de batería, economía, emisiones, sizing multiobjetivo) sobre **pvlib**; CLI y API Python | 22★, **`br=develop`**, push **2026-11-29 (hoy)**; PyPI 0.8.1 `Development Status :: 4 - Beta` | **EMEA (Portugal)** |
| [kiedanski/pymarket](https://github.com/kiedanski/pymarket) | MIT | 1.073 | Mecanismos de mercado comparables (subasta doble iterativa, P2P clearing) | 30★, push 2022-12-26; PyPI 0.7.6 **Pre-Alpha** | EMEA |
| [tum-ewk/lemlab](https://github.com/tum-ewk/lemlab) | **GPL-3.0** | 35.149 | Mercado local multi-agente; **descontinuado por su propio README**, sucedido por HAMLET | 35★, push 2024-06-26 | EMEA (Alemania, TUM) |
| [nrgise-open/nrgise-open](https://github.com/nrgise-open/nrgise-open) | **CC BY-NC-SA 4.0** | 20.848 | Simulación secuencial de sistemas energéticos locales con controladores explícitos y horizonte rodante (no optimización); el repo **más estrellado y más nuevo del plano** | 59★, push 2026-11-27 | EMEA |

### Dos bloqueos de licencia, y el segundo es de una clase que esta KB no tenía

- **lemlab es GPL-3.0 y pesa 35.149 B**, **byte-idéntico** al GPL-3.0 de `symmetricds` y
  `offgridders` del pase 21. Tercera aparición de la misma huella: el GPL-3.0 canónico es un
  identificador fiable por tamaño.
- **NRGISE Open es CC BY-NC-SA 4.0 y eso es peor que copyleft para Globant.** La API lo reporta
  `NOASSERTION`; el archivo crudo (20.848 B) dice *Attribution-NonCommercial-ShareAlike*. El `NC`
  **excluye el uso comercial de raíz**, y la regla de arquitectura de esta KB —aislar el copyleft
  en un contenedor y hablarle por proceso— **no sirve de nada aquí**: no es una obligación de
  distribución, es una prohibición de finalidad. Además Creative Commons **desaconseja
  explícitamente** usar sus licencias para software. Es el repo más visible del plano (59★,
  trending) y es exactamente el que no se puede proponer (T106).

Rango MIT medido en este plano: **1.073–1.139 B**, dentro del 1.059–1.176 B de los pases 20 y 21.
**Confirma T90 en un tercer plano.** Huellas nuevas registradas: **1.526 B = BSD-3-Clause**
(copyright 2026, autor individual), **11.337 B = Apache-2.0** en la variante de OptimCE —distinta
de los 11.357–11.380 B medidos antes, así que el rango Apache-2.0 de esta KB pasa a
**11.337–11.380 B**— y **20.848 B = CC BY-NC-SA 4.0**.

## Pase 23 (2026-11-30) — el stack de eólica marina y energía del mar: 23 repos permisivos que faltaban porque el laboratorio se renombró **en dos niveles** y esta KB sólo corrigió uno

**Plano elegido por grep de control ANTES de buscar** (límite de palabra sobre los 8 archivos vivos):
`offshore wind` 0 · `floating` 0 · `tidal` 0 · `WISDEM` 0 · `WEIS` 0 · `MoorPy` 0 · `MoorDyn` 0 ·
`ORBIT` 0 · `WOMBAT` 0 · `MHKiT` 0 · `metocean` 0 · `monopile` 0 · `jacket` 0 · `Crown Estate` 0.
**La distinción de eje que define el plano:** el modelado de estelas ya estaba cubierto
(`FLORIS` 23, `OpenFAST` 19, `PyWake` 13, `TopFarm` 13) y el de redes de calor también
(`DHNx` 18, `pandapipes` 14, `TESPy` 13). Una presencia previa en el eje **terrestre/aerodinámico**
no es cobertura del eje **marino/hidrodinámico**: fondeo, plataforma flotante, cable dinámico,
instalación por buque, ventana meteorológica y O&M marítimo son otra disciplina y otro proveedor
de software.

### 🔴 El hallazgo de instrumento, que vale más que la tabla

**La organización `WISDEM` de GitHub se mudó a `NLRWindSystems`, y el laboratorio publica ahora como
`NatLabRockies`.** Esta KB **ya había corregido el renombre del laboratorio** —tiene 70 direcciones
`github.com/NatLabRockies` y sólo 3 residuales de `github.com/NREL`— **pero tenía CERO de
`NLRWindSystems`**, que es donde vive todo el stack de ingeniería eólica marina. O sea: el renombre
se detectó en el nivel de la institución y se perdió en el nivel de la **sub-organización**.

**Corroboración por un canal independiente, y está en los bytes de la licencia:** el `LICENSE` de
`MHKiT-MATLAB` dice `Copyright (c) 2019, Alliance for Sustainable Energy, LLC` y el de
`MHKiT-Python` dice `Copyright (c) 2026, Alliance for Energy Innovation, LLC`. La entidad gestora
cambió de nombre y **el cambio es legible en la licencia**, no sólo en la URL.

**Regla que queda:** la verificación de renombre se corre en **cada nivel del espacio de nombres**
(laboratorio → sub-organización → repo), no una vez por institución. Ver T107.

### 🔴 El segundo hallazgo de instrumento: el *topic* no sirve en este plano

`topic:offshore-wind` devuelve **código de paper en MATLAB y visores**, no el stack. **Ninguno** de
los 10 repos del núcleo lleva ese topic. Los 10 aparecieron por **enumeración de organización**
(`org:NLRWindSystems`, `total_count` 39), no por búsqueda temática. Ver T108.

### El núcleo: diseño, hidrodinámica y fondeo

| Repo | Licencia | Descripción | Stars | Forks | Último push | Región origen |
|---|---|---|---|---|---|---|
| [NLRWindSystems/WISDEM](https://github.com/NLRWindSystems/WISDEM) | **Apache-2.0** | Modelo integrado de diseño e ingeniería de planta eólica (sistemas, coste, estructura). El paraguas del stack | 188 | 107 | 2026-11-29 | North America |
| [FloatingArrayDesign/MoorDyn](https://github.com/FloatingArrayDesign/MoorDyn) | **BSD-3-Clause** | Modelo de fondeo de masas concentradas, pensado para acoplarse a códigos de estructura flotante | 108 | 55 | 2026-11-02 | North America |
| [NLRWindSystems/WEIS](https://github.com/NLRWindSystems/WEIS) | **Apache-2.0** | *Workflow for Energy with Integrated Servo-controls*: optimiza turbina flotante **y su control a la vez** | 76 | 59 | 2026-11-24 | North America |
| [NLRWindSystems/RAFT](https://github.com/NLRWindSystems/RAFT) | **Apache-2.0** | Dinámica en **dominio de frecuencia** de turbinas flotantes. Depende de MoorPy | 70 | 33 | 2026-06-04 | North America |
| [NLRWindSystems/CCBlade](https://github.com/NLRWindSystems/CCBlade) | **Apache-2.0** ⚠️ ver nota | Método BEM de pala, con convergencia garantizada y gradientes analíticos | 67 | 45 | 2025-08-07 | North America |
| [NatLabRockies/MoorPy](https://github.com/NatLabRockies/MoorPy) | **BSD-3-Clause** | Modelo cuasi-estático de sistemas de fondeo. Es la dependencia de RAFT y de FAD-Toolset | 57 | 40 | 2026-10-26 | North America |
| [NLRWindSystems/pyHAMS](https://github.com/NLRWindSystems/pyHAMS) | **Apache-2.0** | Enlace Python a HAMS, solver de difracción-radiación para el casco flotante | 18 | 8 | 2025-09-19 | North America |
| [NLRWindSystems/Ard](https://github.com/NLRWindSystems/Ard) | **Apache-2.0** | Suite de optimización de parque eólico, modular y con gradientes. ⚠️ 33 issues abiertos | 11 | 12 | 2026-10-23 | North America |
| [NLRWindSystems/FAD-Toolset](https://github.com/NLRWindSystems/FAD-Toolset) | **BSD-3-Clause** | *Floating Array Design*: modelo de **arreglo** flotante completo, no de una unidad | 3 | 1 | 2026-10-14 | North America |
| [capytaine/capytaine](https://github.com/capytaine/capytaine) | **Apache-2.0** | Solver BEM de flujo potencial lineal en Python. **Reescritura completa de Nemoh** (ECN, Francia) | 240 | 91 | 2026-11-27 | EMEA |

> ⚠️ **Nota de licencia sobre CCBlade, y va en la dirección contraria a la habitual:** la API de
> GitHub reporta `NOASSERTION`, pero el `LICENSE` leído en bytes en `raw.githubusercontent.com` es
> Apache-2.0 íntegro. En los pases anteriores la lectura de bytes sirvió para **descartar** repos;
> aquí **rescata** uno perfectamente usable que el clasificador había descartado. Ver T109.

### Ciclo de vida: instalación, coste de sistema y O&M marítimo

Esta es la capa que no tiene equivalente terrestre, porque el coste marino lo domina el **buque**,
no la máquina.

| Repo | Licencia | Descripción | Stars | Forks | Último push | Región origen |
|---|---|---|---|---|---|---|
| [NLRWindSystems/WOMBAT](https://github.com/NLRWindSystems/WOMBAT) | **Apache-2.0** | *Windfarm O&M cost-Benefit Analysis Tool*: simula mantenimiento marítimo con flota, ventanas y colas. ⚠️ 23 issues | 35 | 27 | 2026-11-18 | North America |
| [NLRWindSystems/ORBIT](https://github.com/NLRWindSystems/ORBIT) | **Apache-2.0** | *Offshore Renewables Balance-of-system Installation Tool*: coste y proceso de instalación. ⚠️ 20 issues | 23 | 23 | 2026-11-07 | North America |
| [NatLabRockies/WAVES](https://github.com/NatLabRockies/WAVES) | **Apache-2.0** | Estimación de **ciclo de vida completo** de parque marino; encadena ORBIT + WOMBAT + FLORIS | 16 | 12 | 2026-08-17 | North America |
| [NLRWindSystems/pCrunch](https://github.com/NLRWindSystems/pCrunch) | **Apache-2.0** | Post-proceso y estadística de cargas de series temporales aeroelásticas | 10 | 21 | 2026-01-14 | North America |

### Energía del mar (olas, mareas, corrientes): el tramo con norma IEC propia

| Repo | Licencia | Descripción | Stars | Forks | Último push | Región origen |
|---|---|---|---|---|---|---|
| [WEC-Sim/WEC-Sim](https://github.com/WEC-Sim/WEC-Sim) | **Apache-2.0** | Simulador de convertidores de energía undimotriz. Ratio forks/stars de 1:1 — se **usa**, no se mira | 198 | 198 | 2026-11-18 | North America |
| [MHKiT-Software/MHKiT-Python](https://github.com/MHKiT-Software/MHKiT-Python) | **BSD-3-Clause** | Toolkit de energía marina **construido sobre las especificaciones técnicas IEC**: recurso, rendimiento, QC de datos | 66 | 53 | 2026-11-13 | North America |
| [MHKiT-Software/MHKiT-MATLAB](https://github.com/MHKiT-Software/MHKiT-MATLAB) | **BSD-3-Clause** | El mismo toolkit en MATLAB, para el lado del ingeniero de ensayo | 18 | 27 | 2026-10-01 | North America |
| [Project-SEA-Stack/HydroChrono](https://github.com/Project-SEA-Stack/HydroChrono) | **MIT** | Hidrodinámica para Project Chrono: WECs y otros sistemas oceánicos en **dominio de tiempo** | 32 | 23 | 2026-03-02 | North America |
| [symbiotic-engineering/MDOcean](https://github.com/symbiotic-engineering/MDOcean) | **MIT** | Optimización multidisciplinar de un WEC. ⚠️ 49 issues abiertos | 11 | 6 | 2026-11-19 | North America |

### Componentes de borde: perfil, cable dinámico, catenaria y dato de marea

| Repo | Licencia | Descripción | Stars | Forks | Último push | Región origen |
|---|---|---|---|---|---|---|
| [GClunies/noaa_coops](https://github.com/GClunies/noaa_coops) | **Apache-2.0** | Cliente Python de la API de mareas y corrientes de NOAA CO-OPS. El dato de marea **gratuito** | 104 | 44 | 2026-11-09 | North America |
| [tridelat/pycatenary](https://github.com/tridelat/pycatenary) | **MIT** | Resolución de ecuaciones de catenaria. La pieza mínima de fondeo | 19 | 7 | 2026-01-24 | n/d |
| [sandialabs/oso-airfoils](https://github.com/sandialabs/oso-airfoils) | **MIT** | Diseño abierto de perfiles **específicamente marinos**, a Reynolds alto | 11 | 4 | 2026-07-01 | North America |
| [SMI-Lab-Inha/pyBModes](https://github.com/SMI-Lab-Inha/pyBModes) | **Apache-2.0** | Análisis modal por elementos finitos de pala y torre | 8 | 1 | 2026-10-21 | APAC |
| [SMI-Lab-Inha/CableDyn](https://github.com/SMI-Lab-Inha/CableDyn) | **Apache-2.0** | Estática y dinámica por EF de líneas de fondeo **y cables dinámicos de potencia** | 5 | 2 | 2026-11-25 | APAC |

> **Nota de región, aplicando T104 (la región no se infiere del nombre):** `SMI-Lab-Inha` se asigna
> a APAC porque es el laboratorio SMI de la **Universidad de Inha (Corea del Sur)**; `capytaine` a
> EMEA porque su propio README declara ser la reescritura de **Nemoh**, de la École Centrale de
> Nantes. `pycatenary` queda como **n/d**: no se pudo determinar la institución y **no se inventa**.

### Lo que se encontró y se **excluye**, con el motivo

| Repo | Lo que reporta GitHub | Lo que dicen los bytes | Decisión |
|---|---|---|---|
| [WavEC-Offshore-Renewables/oriom](https://github.com/WavEC-Offshore-Renewables/oriom) | `NOASSERTION` | Su **propia descripción** dice *source-available*; `LICENSE` en `main` devuelve 404 | ❌ No es open source. Es el patrón del p943: **nombra** una apertura que **no concede** |
| [DTOcean/dtocean](https://github.com/DTOcean/dtocean) | `NONE` | **No hay archivo de licencia** en ninguna rama probada | ❌ Sin licencia no hay permiso: no se propone |
| [BEMRosetta/BEMRosetta](https://github.com/BEMRosetta/BEMRosetta) | `GPL-3.0` | GPL confirmado en bytes | ⚠️ Copyleft: sirve de herramienta de escritorio, **no** se enlaza en entregable |
| [NLRWindSystems/SONATA](https://github.com/NLRWindSystems/SONATA) | `LGPL-3.0` | — | ⚠️ LGPL: enlazable dinámicamente, con la cautela de siempre |
| [MarineScotlandScience/stochLAB](https://github.com/MarineScotlandScience/stochLAB) | `NOASSERTION` | No resuelto | ⚠️ Pendiente de lectura de bytes antes de proponerse |
| `NLRWindSystems/{FloatingSE, JacketSE, TowerSE, RotorSE, DriveSE, …}` | varias | — | ❌ **El propio repo se declara `DEPRECATED`** (11 repos). Están vivos y son trampa: WISDEM los absorbió |

> **Las 11 direcciones `DEPRECATED` importan**: `git ls-remote` las da **LIVE**, y una verificación
> que sólo comprueba que la URL responde las habría tabulado como hallazgos. Vivo ≠ vigente. Ver T110.

---

## Pase 25 (2026-11-30) — la capa de ACV y huella de producto: **tres regímenes de licencia graduados por tipo de artefacto**, y el copyleft vuelve a estar en la GUI

Plano virgen verificado por grep de control sobre el corpus clonado (41 de 44 términos en cero, ver
`agents/top.md`). **Todas las licencias de esta sección se leyeron en bytes del archivo**, no de la
API; las 80 direcciones nuevas se re-resolvieron con `git ls-remote` **después** de escribirlas,
0 muertas, y el verificador se validó con un slug de control inexistente que salió DEAD.

### Núcleo de cálculo — Brightway (el motor de referencia, permisivo)

| Repo | Licencia (bytes leídos) | ★ | Push | Qué aporta |
|---|---|---|---|---|
| [brightway-lca/brightway25](https://github.com/brightway-lca/brightway25) | **BSD-3**, 1.496 B | 27 | 2026-11-30 | Metapaquete de instalación de Brightway 2.5. **Punto de entrada** |
| [brightway-lca/brightway2-calc](https://github.com/brightway-lca/brightway2-calc) | **BSD-3**, 1.499 B | 28 | 2026-11-30 | Motor de cálculo (`bw2calc` 2.5.0, 2026-05-16). Resolución matricial LCI/LCIA |
| [brightway-lca/brightway2-data](https://github.com/brightway-lca/brightway2-data) | **BSD-3**, 1.496 B | 22 | 2026-11-30 | Gestión de bases de inventario y métodos de impacto |
| [brightway-lca/brightway2-io](https://github.com/brightway-lca/brightway2-io) | **BSD-3** | 44 | 2026-11-18 | Importación/exportación (ecospold, SimaPro, ILCD) |
| [brightway-lca/bw_temporalis](https://github.com/brightway-lca/bw_temporalis) | **BSD-3**, 1.496 B | 34 | 2026-11-30 | ACV **con tiempo explícito**: distribuye emisiones en el eje temporal |
| [TimoDiepers/bw_timex](https://github.com/TimoDiepers/bw_timex) | **BSD-3**, 1.674 B | — | 2026-11-30 | ACV *time-explicit* acoplando bases de distintos años |
| [brightway-lca/bw_processing](https://github.com/brightway-lca/bw_processing) | **BSD-3** | 8 | 2026-11-30 | Formato de *datapackages* que consume el motor |
| [brightway-lca/stats_arrays](https://github.com/brightway-lca/stats_arrays) | **BSD-3** | 4 | 2026-11-30 | Interfaz NumPy de parámetros **inciertos** (Monte Carlo) |
| [brightway-lca/multifunctional](https://github.com/brightway-lca/multifunctional) | **BSD-3** | 7 | 2026-11-30 | Actividades multifuncionales (asignación), el punto metodológicamente más disputado del ACV |
| [brightway-lca/bw_simapro_csv](https://github.com/brightway-lca/bw_simapro_csv) | **MIT** | 3 | 2026-11-30 | Lee CSV de **SimaPro** (la herramienta propietaria dominante): ruta de salida de un cliente cautivo |
| [brightway-lca/randonneur](https://github.com/brightway-lca/randonneur) | **MIT** | 8 | 2026-11-30 | ETL declarativo de transformación entre versiones de base |

⚠️ **Dato de gobernanza, no de licencia:** los `LICENSE` de Brightway empiezan por
`Copyright (c) 2026, Brightway Labs GmbH`. **El framework de referencia tiene desde 2026 una
entidad comercial titular del copyright.** La licencia sigue siendo BSD-3 (sin restricción nueva),
pero la *stewardship* cambió y eso es lo que se vigila en una decisión de compra a 5 años.

### Capa prospectiva — acoplar escenarios energéticos al ACV (es *la* capa que le importa a energy)

| Repo | Licencia | ★ | Push | Qué aporta |
|---|---|---|---|---|
| [polca/premise](https://github.com/polca/premise) | **BSD-3**, 1.569 B | 193 | 2026-11-30 | **Acopla la salida de modelos IAM (IMAGE, REMIND) a la base de inventario**: ACV de un sistema energético *futuro*, no del actual |
| [polca/pathways](https://github.com/polca/pathways) | **BSD-3**, 1.521 B | 24 | — | ACV de escenario completo (*scenario-wide*) |
| [Laboratory-for-Energy-Systems-Analysis/premise-hub](https://github.com/Laboratory-for-Energy-Systems-Analysis/premise-hub) | **BSD-3** | 1 | 2026-11-24 | Portal de escenarios IAM y material docente de `premise` |
| [flechtenberg/pulpo](https://github.com/flechtenberg/pulpo) | **BSD-3**, 1.530 B | 37 | — | **Optimización** de ciclo de vida (no sólo evaluación) |
| [RWTH-LTT/optimex](https://github.com/RWTH-LTT/optimex) | **BSD-3**, 1.578 B | 16 | — | Optimización de ciclo de vida *time-explicit* para rutas de transición |
| [oie-mines-paristech/lca_algebraic](https://github.com/oie-mines-paristech/lca_algebraic) | **BSD-2**, 1.331 B | 59 | 2026-11-10 | Modelos **paramétricos** algebraicos sobre Brightway: cálculo muy rápido para barridos |
| [Laboratory-for-Energy-Systems-Analysis/trails](https://github.com/Laboratory-for-Energy-Systems-Analysis/trails) | **MIT**, 1.083 B | 11 | 2026-11-28 | ACV profundamente temporalizado |
| [Laboratory-for-Energy-Systems-Analysis/edges](https://github.com/Laboratory-for-Energy-Systems-Analysis/edges) | **MIT**, 1.083 B | 20 | 2026-11-16 | Evaluación de impacto **basada en aristas** (regionalización fina) |

### La suite del Paul Scherrer Institute, encontrada por **enumeración de dueño** (Receta 82)

`user:Laboratory-for-Energy-Systems-Analysis` → **22 repos**, y la KB tenía **cero**. Es el
laboratorio suizo (PSI) y publica una familia completa de ACV prospectivo de **activos
energéticos y de movilidad**, toda permisiva:

| Repo | Licencia | ★ | Qué aporta |
|---|---|---|---|
| [.../carculator](https://github.com/Laboratory-for-Energy-Systems-Analysis/carculator) | **BSD-3**, 1.501 B | 54 | ACV prospectivo **ambiental y económico** de vehículos |
| [.../carculator_truck](https://github.com/Laboratory-for-Energy-Systems-Analysis/carculator_truck) | **BSD-3** | 18 | Camión medio y pesado |
| [.../carculator_bus](https://github.com/Laboratory-for-Energy-Systems-Analysis/carculator_bus) | **BSD-3** | 6 | Autobuses y autocares |
| [.../carculator_utils](https://github.com/Laboratory-for-Energy-Systems-Analysis/carculator_utils) | **BSD-3** | 3 | Clases base de la suite |
| [.../windisch](https://github.com/Laboratory-for-Energy-Systems-Analysis/windisch) | **BSD-3** | 2 | ACV de **aerogeneradores** |
| [.../relics](https://github.com/Laboratory-for-Energy-Systems-Analysis/relics) | **BSD-3** | 1 | Indicadores de ciclo de vida de **extracción de recursos** (cuello de botella de minerales críticos) |

> **Enlace entre KBs, y no es decorativo:** `carculator` + `carculator_truck` + `carculator_bus`
> cubren exactamente el objeto de la KB de **automotive**, que en su pase 18 midió
> `life cycle` 0. Un ACV prospectivo de flota es el mismo artefacto para las dos industrias.

### 🔴 openLCA: **familia de licencia nueva para esta KB (MPL-2.0)** y tres regímenes graduados

`GreenDelta` publica el openLCA (la herramienta de ACV de escritorio más adoptada) en **15+ repos
MPL-2.0**, y la licencia se leyó en bytes: **banda MPL-2.0 = 16.725-16.726 B** (nueva huella, a
sumar a MIT 1.059-1.176 B, Apache-2.0 11.336-11.380 B y NCSA 3.355 B).

| Artefacto | Repo | Licencia (bytes) | ★ | Régimen |
|---|---|---|---|---|
| **La aplicación** | [GreenDelta/olca-app](https://github.com/GreenDelta/olca-app) | **MPL-2.0**, 16.726 B | 273 | Copyleft **por archivo** |
| Los módulos | [GreenDelta/olca-modules](https://github.com/GreenDelta/olca-modules) | **MPL-2.0**, 16.726 B | 58 | Copyleft por archivo |
| API Python | [GreenDelta/olca-ipc.py](https://github.com/GreenDelta/olca-ipc.py) | **MPL-2.0**, 16.726 B | 45 | Copyleft por archivo |
| API TypeScript | [GreenDelta/olca-ipc.ts](https://github.com/GreenDelta/olca-ipc.ts) | **MPL-2.0** | 8 | Copyleft por archivo |
| Editor de EPD/ILCD | [GreenDelta/epd-editor](https://github.com/GreenDelta/epd-editor) | **MPL-2.0**, 15.581 B (`.md`) | 7 | Copyleft por archivo |
| **El esquema** | [GreenDelta/olca-schema](https://github.com/GreenDelta/olca-schema) | ✅ **CC0-1.0**, 1.300 B | 24 | **Dominio público** |
| **Los métodos LCIA (datos)** | [GreenDelta/data](https://github.com/GreenDelta/data) | ⚠️ **CC-BY-SA-4.0**, 20.139 B (`License.txt`) | 4 | **Share-alike** |
| El marco de licenciamiento **de datos** | [GreenDelta/olca-license](https://github.com/GreenDelta/olca-license) | **MPL-2.0**, 16.725 B | 3 | Copyleft por archivo |

**Es el gradiente más deliberado que esta KB ha medido, y está graduado por *tipo de artefacto*:
especificación en dominio público, código en copyleft débil, datos en *share-alike*.** Las tres
decisiones son coherentes entre sí y ninguna es accidental.

🔴 **Y la última fila es el patrón «herramienta permisiva, registro restringido» hecho software:**
`olca-license` es *«a data library licensing framework for openLCA»* — **un componente cuyo
propósito es hacer cumplir el licenciamiento de las bibliotecas de datos de pago** (openLCA Nexus,
ecoinvent). Es la **quinta** aparición del patrón en esta KB y **la primera en que la restricción
no es una condición del proveedor de datos sino un módulo que el proveedor de la herramienta
escribe, mantiene y distribuye bajo licencia abierta.** El mecanismo de cobro es open source.

### ⚠️ Dos defectos de verificación que este plano disparó **a la vez** en un repo de 273★

`GreenDelta/olca-app` tiene su licencia en **`master/LICENSE.txt`**: rama `master` (no `main`)
**y** grafía con extensión `.txt`. Una sonda a `main/LICENSE` —la que haría cualquier verificador
razonable— devuelve 404 y habría registrado **«sin licencia» para el openLCA**. Es la
**concurrencia simultánea** del defecto del pase 18 de automotive (404 en `main` ≠ ausencia) y de
T119a (`raw.githubusercontent` distingue mayúsculas y hay varias grafías). Las dos reglas ya
estaban escritas por separado; **este plano demuestra que hay que aplicarlas juntas, porque el
producto cartesiano es lo que falla, no cada eje.**

### El copyleft está en la GUI — **segunda confirmación independiente, en un plano distinto**

| Repo | Licencia | ★ | Qué es |
|---|---|---|---|
| [LCA-ActivityBrowser/activity-browser](https://github.com/LCA-ActivityBrowser/activity-browser) | ⚠️ **LGPL-3.0**, 7.651 B | 211 | **GUI de Brightway** |
| [merce-fra/PELCA](https://github.com/merce-fra/PELCA) | ⚠️ **LGPL-3.0**, 42.802 B | 16 | ACV de **electrónica de potencia** (Mitsubishi Electric R&D Europe) |
| [IfcLCA/IfcLCA](https://github.com/IfcLCA/IfcLCA) | ⚠️ **AGPL-3.0**, 34.523 B | 39 | ACV de entorno construido sobre IFC |
| [hubblo-org/cabestan](https://github.com/hubblo-org/cabestan) | ✅ **Apache-2.0**, 11.336 B | 16 | Normaliza inventario TIC para huella de carbono digital |
| [lxzxl/carbonink](https://github.com/lxzxl/carbonink) | ✅ **MIT**, 1.066 B | 4 | App de escritorio *local-first* de contabilidad GEI |

El pase 24 midió, en el plano de refino: *«lo único copyleft es la interfaz gráfica»* (DWSIM
GPL-3.0 sobre física permisiva). **Aquí ocurre lo mismo con otros actores y otra licencia:**
`activity-browser` LGPL-3.0 sobre `brightway2-*` BSD-3. Dos planos independientes, dos
comunidades distintas, mismo reparto. **Es una regla de la computación científica abierta, no una
casualidad del plano del refino (T129):** el motor es permisivo y el copyleft se concentra en la
capa que un producto no necesita redistribuir.

⚠️ **Y la banda de bytes NO sirve para LGPL-3.0:** `activity-browser` 7.651 B y `PELCA` 42.802 B
tienen **el mismo SPDX ID** con un factor **5,6×** de diferencia, porque LGPL-3.0 se distribuye o
como el fichero corto de *«additional permissions»* (que incorpora la GPL-3 por referencia) o como
el texto concatenado completo. **Contraejemplo concreto a la huella por tamaño (T130).**

## Pase 27 (2026-12-01) — la capa del desvío: **un protocolo con tres implementaciones y dos licencias distintas**, y la tasa de licenciamiento sigue al tipo de interfaz del regulador

Plano del desvío y la liquidación del balance. **43 repos con estado de licencia establecido por
byte-read**: **37 con fichero leído y sha256** —**40 ficheros** contando los tres *segundos*
ficheros que este pase tuvo que abrir (los 2 `LICENSE.md` de los paquetes R y el `LICENSE-APACHE`
del dual de Rust)— más **6 ausencias probadas** sobre 2 ramas × 9 nombres.
*(Corrección de honestidad hecha tras el primer push: aquí decía «24 repos (18 ficheros + 6
ausencias)», que **subestimaba** el trabajo realmente hecho. Se cuenta «repos con estado
establecido» y no «licencias leídas», porque **un fichero ausente no se puede leer** — criterio
que dejó el pase 19 de automotive.)
**40/40 URLs verificadas con `git ls-remote`, 0 muertas.** El forense completo de licencias
—incluido el hallazgo del verificador que cortocircuita— está en `repos/trending.md`.

### El protocolo del plano: UFTP / Shapeshifter (LF Energy) — **virgen en el censo** (`Shapeshifter` 0, `USEF` 0)

| Repo | Licencia (byte-read) | ★ | Forks | Push | Rol |
|---|---|---|---|---|---|
| [shapeshifter/shapeshifter-library-java](https://github.com/shapeshifter/shapeshifter-library-java) | **Apache-2.0** (11.358 B `c95bae1d1ce0`) | 13 | 12 | 2026-11-30 | **Implementación de referencia** del USEF Flex Trading Protocol |
| [hupe1980/uftp](https://github.com/hupe1980/uftp) | **MIT OR Apache-2.0** (dual; `LICENSE-MIT` 1.069 B `4c4675e2e656` + `LICENSE-APACHE` 11.343 B `17639e28e922`) | 1 | 0 | 2026-11-29 | **UFTP 3 en Rust**: mensajes, **firma** y flujos DSO↔agregador |
| [stan-janssen/shapeshifter-uftp](https://github.com/stan-janssen/shapeshifter-uftp) | ❌ **sin licencia** (ausencia probada) | 2 | 0 | 2023-08-23 | UFTP en Python — **la única de las tres que no se puede entregar** |

**Por qué este protocolo importa más que su número de estrellas:** UFTP es un **esquema de
intercambio que el DSO y el agregador deben interpretar idénticamente y firmar**. Es exactamente
la condición que T136 identificó, y produce lo que T136 predice: **tres implementaciones
independientes, dos de ellas permisivas, la más nueva empujada hace tres días.**

### La capa de datos de desvío y reserva

| Repo | Licencia (byte-read) | ★ | Push | Qué resuelve | Región |
|---|---|---|---|---|---|
| [Razikale365/nordic-balancing](https://github.com/Razikale365/nordic-balancing) | **MIT** (1.068 B `44d895efe65f`) | 2 | 2026-11-30 | Cinco fuentes nórdicas (Energinet, Fingrid, Svenska kraftnät, eSett, ENTSO-E) **normalizadas a intervalos de 15 min UTC** — la normalización ES el trabajo | EMEA |
| [Razikale365/nordic-balancing-watch](https://github.com/Razikale365/nordic-balancing-watch) | **MIT** (1.068 B, byte-idéntico) | 0 | **2026-12-01** | **Cuándo se publicó cada precio por primera vez y cada revisión posterior.** Procedencia, no precio | EMEA |
| [hoofir/esett-py](https://github.com/hoofir/esett-py) | **MIT** (1.087 B `782eabe2303e`) | 0 | 2026-09-20 | API abierta de **eSett**, la liquidación de desvíos nórdica | EMEA |
| [whipeeer-creator/entsoe-quickstart](https://github.com/whipeeer-creator/entsoe-quickstart) | **MIT** (1.085 B `871ce829d6c2`) | 1 | 2026-10-23 | Cliente ENTSO-E de un fichero, sin dependencias; **maneja errores XML que llegan con HTTP 200** | EMEA |
| [rabinage/entsoe-api-node](https://github.com/rabinage/entsoe-api-node) | **MIT** (1.070 B `17caf2efe41a`) | 17 | **2026-12-01** | Cliente Node de ENTSO-E TP | EMEA |
| [krose/entsoeapi](https://github.com/krose/entsoeapi) | **MIT** en `LICENSE.md` (1.076 B `013698f45e79`) — su `LICENSE` de **47 B no tiene concesión**; ver T137 | 26 | 2026-10-20 | Envoltorio **R** de ENTSO-E TP. **El más estrellado de la capa de datos** | EMEA |
| [whipeeer-creator/ceps-ote](https://github.com/whipeeer-creator/ceps-ote) | **MIT** (1.085 B `871ce829d6c2`) | 1 | 2026-10-23 | Desvío del sistema checo, energía de balance activada, precios aFRR/mFRR. Un fichero, sin key | EMEA |
| [whipeeer-creator/awesome-european-energy-data](https://github.com/whipeeer-creator/awesome-european-energy-data) | **CC0-1.0** (7.048 B `a2010f343487`) — **licencia de datos** | 1 | 2026-10-23 | **El mapa de interfaces: 13 países, TSO por TSO, el acceso y qué se rompe.** Punto de partida de alcance para cualquier engagement europeo | EMEA |

### La aritmética: lo que separa un precio de una liquidación

| Repo | Licencia (byte-read) | ★ | Push | Por qué está aquí | Región |
|---|---|---|---|---|---|
| [energy2market/afrr-remuneration](https://github.com/energy2market/afrr-remuneration) | **MIT** (`LICENSE.md` 1.075 B `d5373d7797cd`) | 5 | 2022-05-03 | **Remuneración de aFRR en resolución de SEGUNDOS.** Es la pieza que casi nadie implementa: el resto del plano trabaja en cuartos de hora | EMEA |
| [phasenexa/nexa-mfrr-nordic-eam](https://github.com/phasenexa/nexa-mfrr-nordic-eam) | **MIT** (1.067 B `6755a43dbf45`) | 1 | 2026-03-25 | Construye, **valida** y serializa ofertas mFRR nórdicas; **emite el documento CIM XML** para BSP propios | EMEA |
| [whipeeer-creator/imbalance-price-anatomy](https://github.com/whipeeer-creator/imbalance-price-anatomy) | **MIT** (1.085 B `871ce829d6c2`) | 1 | 2026-10-23 | Qué hace **de verdad** el precio de desvío checo sobre **92.000 cuartos de hora**. Se declara *«reproducible analysis, no strategy»*, que es la postura correcta | EMEA |
| [anselm-eicke/electricity_balancing](https://github.com/anselm-eicke/electricity_balancing) | **MIT** (1.069 B `e4f1768b750d`, `br=master`) | 4 | 2021-04-29 | Código de *«Electricity balancing as a market equilibrium»*: el **modelo teórico** del plano | EMEA |
| [AncillaryServicesAcquisitionModel/ASAM](https://github.com/AncillaryServicesAcquisitionModel/ASAM) | ⚠️ **GPL-3.0** (35.149 B `3972dc9744f6`) | 19 | 2023-07-30 | ABM de adquisición de servicios auxiliares. **El más estrellado del plano y el copyleft más duro: oráculo FUERA DE PROCESO, nunca vendorizado** | EMEA |
| [ThibaudCambronne/mpc-bess-ercot](https://github.com/ThibaudCambronne/mpc-bess-ercot) | **MIT** (1.074 B `6c5c4cd2fd27`) | 2 | 2026-10-08 | MPC de 2 etapas para energía **y servicios auxiliares** de ERCOT (DA + RT). **Único permisivo de los 8 repos de `ERCOT ancillary`** | North America |
| [saifahmadphd/StochasticDAbids](https://github.com/saifahmadphd/StochasticDAbids) | **MIT** (1.069 B `58efbc24f09e`) | 1 | 2025-11-29 | MILP estocástico para DA **y FCR** con PV estocástica y carga flexible de VE | EMEA |
| [TaherSahnoun/romania-bess-revenue](https://github.com/TaherSahnoun/romania-bess-revenue) | **MIT con cesión por subárbol** (1.166 B `dfce03b02460`; `bess/` es de otro titular) | 0 | 2026-11-11 | Ingresos de BESS rumana: DA, **FCR/aFRR/mFRR**, saturación y finanzas | EMEA |
| [Seyed-Amir-Mansouri/BESS-Multi-Market-Optimizer](https://github.com/Seyed-Amir-Mansouri/BESS-Multi-Market-Optimizer) | **MIT** (1.076 B `b7c7df11a20c`) | 0 | **2026-12-01** | España: MPC rodante + LightGBM sobre DA, intradiarios, **capacidad aFRR y trading de desvíos**; OMIE + eSIOS + ENTSO-E | EMEA |
| [harshilchordia/german-bess-revenue-optimizer](https://github.com/harshilchordia/german-bess-revenue-optimizer) | **MIT** (1.072 B `91d7eac7a433`) | 0 | 2026-08-22 | Optimización secuencial y estocástica en energía y auxiliares alemanes | EMEA |

### La vertical de configuración que faltaba: **CoMPAS** (LF Energy) — `CoMPAS` era **0** en el censo

`com-pas` tiene **23 repos**, Apache-2.0, **empujados hoy mismo** (`compas-cim-mapping` 8 ★ y
`compas-scl-data-service` 4 ★, los dos con el mismo Apache 11.357 B `c71d239df917`).
**Se declara lo que es: herramientas de SCL / IEC 61850-6 (configuración de subestación).**
Es **adyacente al plano, no del plano** — `IEC 61850` ya tenía 32 menciones en esta KB — y se
registra aquí porque **la organización entera llevaba 26 pases sin aparecer**, igual que el
hallazgo del pase 26 con la organización del DOE.

### Lo que existe y **no se puede entregar** — es el dato regional, no un hueco de búsqueda

`bdsoares/ccee-pld-api-gateway`, `Joneimar/dashboard-pld` (LATAM), `elinaparajuli/DSM-calculation-2024`,
`tejanshsachdeva/WRPC` (APAC/India), `serikov-power-markets/de-battery-multimarket`,
`JacobsCodeCom/ancillary-markets` (EMEA): **seis ausencias de licencia probadas**. Las cuatro
primeras son **toda** la oferta que existe para Brasil e India en este plano. Tabla y
caracterización en `repos/trending.md`.

## Pase 29 (2026-12-03) — la capa fundacional del almacenamiento geológico de CO2: **un stack permisivo completo y vivo, y es de un solo laboratorio**

Lo fundacional de este plano no es una colección de repos sueltos: es **una sola
cadena coherente, toda MIT, toda de SINTEF Digital (Noruega), toda con push en
las últimas cinco semanas**. Es la base sobre la que Globant puede construir sin
contaminación de copyleft. Las cinco líneas re-resueltas con `ls-remote` al
publicar.

| Repo | ★ | Licencia (bytes) | Push | Qué aporta a la base |
| --- | ---: | --- | --- | --- |
| [sintefmath/JutulDarcy.jl](https://github.com/sintefmath/JutulDarcy.jl) | 171 | MIT, 1.102 B `8bde561e7505` | 2026-12-03 | Simulador de medios porosos con pozos; **modelo CO2-brine especializado para almacenamiento de CO2** (cita literal del README), composicional con Peng-Robinson / Søreide-Whitson / SRK, y diferenciable respecto a fuerzas y parámetros de discretización |
| [sintefmath/Jutul.jl](https://github.com/sintefmath/Jutul.jl) | 80 | MIT | 2026-12-03 | El marco de diferenciación automática subyacente: es lo que hace invertible el modelo, y por tanto calibrable contra datos de monitoreo |
| [sintefmath/PyJutulDarcy](https://github.com/sintefmath/PyJutulDarcy) | 35 | MIT, 1.101 B `6d335d45e236` | 2026-11-01 | Enlace Python. **Es la pieza que decide la adopción**: ningún equipo de datos de utility va a escribir Julia |
| [sintefmath/GeoEnergyIO.jl](https://github.com/sintefmath/GeoEnergyIO.jl) | 15 | MIT | 2026-11-20 | Lectura de mallas y *decks* de yacimiento estándar de la industria |
| [ImperialCollegeLondon/CO2BLOCK](https://github.com/ImperialCollegeLondon/CO2BLOCK) | 2 | Unlicense (dominio público), 1.211 B `6b0382b16279` | 2026-12-01 | Cribado analítico de capacidad regional, con extensión por sismicidad inducida. Dominio público: **la concesión más amplia del plano** |

### Por qué esto importa más que las estrellas

El `Unlicense` de CO2BLOCK merece una nota: 1.211 B, primera línea «This is free
and unencumbered software released into the public domain.» Es **dominio
público**, no una permisiva con atribución. En un plano donde el repo de 327★
(PorePy) es GPL-3.0 y el de 301★ (GEOS) es LGPL-2.1, un cribado de 2★ en dominio
público puede ser más útil comercialmente que cualquiera de los dos, porque no
impone nada al producto que lo incorpore. **Ordenar este plano por estrellas
ordena por lo que NO se puede usar.**

### Lo que esta base NO cubre, dicho explícitamente

La cadena Jutul resuelve **la física**: flujo, pluma, presión, calibración. No
toca nada del expediente regulatorio — ni el plan MRV de la *Subpart RR*, ni la
solicitud Class VI, ni el Área de Revisión, ni el informe anual de monitoreo, ni
la transferencia de responsabilidad post-cierre. Ese hueco es el objeto del pase
(ver `intel/trends.md` T147–T152 y `compose/patterns.md` recetas 93–96).

### Pieza puente, y es la única del plano

[asw84/Permit2Plume](https://github.com/asw84/Permit2Plume) — MIT, 1.082 B
`9d7c9b1c8ae9`, **0★**, push 2026-08-02 — es **el único repositorio medido que
conecta el expediente regulatorio con la física**: toma documentos públicos de
proyectos Class VI y produce modelos JutulDarcy, métricas de pluma y huella de
presión, casos de sensibilidad e informes. Y hace lo que casi ningún proyecto
científico hace: **etiqueta cada entrada como `published`, `derived`, `assumed` o
`calibrated`**, «so that a close match cannot be mistaken for independent
validation» (cita de su README). Su caso de referencia reconstruye la solicitud
EPA *One Earth*:

| Métrica a 20 años | Resultado público | Candidato Permit2Plume |
| --- | ---: | ---: |
| Pluma de CO2 en fase libre (`Sg >= 1%`) | 83 km2 | 76,9 km2 |
| Huella de presión (`delta-p >= 86 psi`) | 461 km2 | 436,4 km2 |
| Inventario de CO2 inyectado | ~90 Mt | 90,1 Mt |

Su propio README advierte que el ajuste usa espesor efectivo, nivel de
permeabilidad y curvas de permeabilidad relativa **inferidos**, porque el cubo de
propiedades original no es público, y que por tanto demuestra «physical
reproducibility, not model uniqueness or site safety». **Esa honestidad es la
plantilla de entregable, no un detalle:** en un plano donde el regulador publica
el resultado y retiene el modelo, el valor está en declarar qué se reprodujo y
qué se supuso.

## Pase 30 (2026-12-04) — la capa fundacional del certificado de atributo energético: **un registro vivo, cuatro congelados y un argumento arquitectónico con número**

> Todas las filas verificadas hoy **2026-12-04**: metadatos vía `search/repositories`, URL
> resuelta con `git ls-remote`, licencia por **bytes y sha256** del fichero crudo, y fecha real
> del último commit por `git clone --bare --depth 1` de la **rama por defecto** (no `pushed_at`:
> ver el hallazgo de `repos/trending.md` de este pase).

| Repo | Licencia (verificada) | ★ / forks | `archived` | Último commit **real** | Qué es |
|---|---|---|---|---|---|
| [`Future-Energy-Associates/granular_certificate_registry`](https://github.com/Future-Energy-Associates/granular_certificate_registry) | **Apache-2.0** (11.357 B, `c71d239df917`) | 13 / 2 | false | **2026-10-23** | **El único registro de certificados granulares conforme a EnergyTag v2, permisivo y VIVO.** Única fila del plano con `pushed_at` == commit real |
| [`project-origin/registry`](https://github.com/project-origin/registry) | **Apache-2.0** (11.357 B, `c71d239df917`) | 11 / 5 | false | **2025-09-22** ⚠️ | Registro **federado** de certificados granulares, de Energinet (TSO danés). `main` parado 14 meses bajo 10 ramas `renovate/*` |
| [`project-origin/wallet`](https://github.com/project-origin/wallet) | Apache-2.0 | 5 / 7 | false | — | Monederos que contienen los certificados de los registros |
| [`project-origin/stamp`](https://github.com/project-origin/stamp) | Apache-2.0 | 0 / 5 | false | — | Servicio de **emisión** para un emisor |
| [`project-origin/chronicler`](https://github.com/project-origin/chronicler) | Apache-2.0 | 0 / 4 | false | — | Registra *claims* de un área para fines estadísticos |
| [`energywebfoundation/origin`](https://github.com/energywebfoundation/origin) | **MIT** (1.078 B, `718f472c239c`) | **109 / 60** | false ⚠️ | **2026-08-10** | Toolkit de emisión y gestión de EACs. **FORMALMENTE SUSTITUIDO por Green Proofs**; el aviso sólo está en `docs/index.md` |
| [`singularity-energy/open-grid-emissions`](https://github.com/singularity-energy/open-grid-emissions) | **MIT** (1.080 B, `a1b822e7a076`, en `LICENSE.md`) | 96 / 8 | false | **2026-12-03** | **El repo más vivo del plano** (31 ramas, **0 de bot**): datos horarios de generación y emisiones de las redes de EE. UU. |
| [`PyPSA/247-cfe`](https://github.com/PyPSA/247-cfe) | **MIT** | 38 / 11 | false | 2026-04-21 | Impacto de los PPA **24/7 Carbon-Free Energy**. 10 ramas, 0 de bot |
| [`transition-zero/tza-google-cfe`](https://github.com/transition-zero/tza-google-cfe) | **MIT** | 12 / 3 | false | **2025-11-06** ⚠️ | Proyecto 24/7 CFE de TransitionZero apoyado por Google.org. Divergencia de ~12 meses **sin** ramas de bot |
| [`ranajahanzaib/hourly-renewable-energy-matcher`](https://github.com/ranajahanzaib/hourly-renewable-energy-matcher) | **MIT** (1.066 B, `db3dd31a4316`) | 3 / 0 | false | **2026-11-30** | Motor de **matching horario 24/7** + simulación de despacho de baterías. Rust (`Cargo.toml`) + FastAPI + alembic + CI + Docker |
| [`Irieo/247-procurement-paper`](https://github.com/Irieo/247-procurement-paper) | MIT | 11 / 0 | false | 2024-12-13 | Código del paper de aprovisionamiento 24/7 CFE |
| [`lisazeyen/hourly_vs_annually`](https://github.com/lisazeyen/hourly_vs_annually) | MIT | 6 / 2 | false | 2024-01-17 | Workflow comparando hidrógeno electrolítico con matching **horario vs anual** |
| [`JoshuaElliott11/hourly-matching-studio`](https://github.com/JoshuaElliott11/hourly-matching-studio) | MIT | 0 / 0 | false | 2026-05-21 | Estudio de matching horario con *report card* |
| [`wattcarbon/open-eac-alliance`](https://github.com/wattcarbon/open-eac-alliance) | **Apache-2.0** (`c71d239df917`) | 7 / 6 | **true** ⚠️ | 2026-11-11 | **Metodologías** de M&V de la OpenEAC Alliance (no código). **ARCHIVADO** |
| [`hyperledger-labs/blockchain-carbon-accounting`](https://github.com/hyperledger-labs/blockchain-carbon-accounting) | Apache-2.0 | **220 / 110** | **true** ⚠️ | — | El más estrellado del plano. **ARCHIVADO** |
| [`energywebfoundation/worker-contract`](https://github.com/energywebfoundation/worker-contract) | MIT | 4 / — | false | — (`pushed_at` **2023-10-04**) | El SDK de **Green Proofs**, el sucesor de Origin. Parado hace tres años |

**Son 16 filas porque hay 16 repos reales verificados.** Las celdas con «—» son datos que no pude
medir con el instrumento disponible (el endpoint `repos/{owner}/{repo}` está restringido en esta
sesión y `search/commits` rechaza consultas de sólo cualificadores): **se dejan vacías en vez de
rellenarlas**.

### ★★★ El argumento arquitectónico del plano, y lo publica un TSO con las cifras puestas

`project-origin/registry` no es un prototipo blockchain más: su README **razona por qué NO usa
blockchain, con aritmética**, y es la pieza de inteligencia técnica más vendible del pase:

> *«Ir a intervalos horarios o de 15 minutos para los **300 millones de contadores eléctricos**
> de Europa daría como resultado **hasta 1.200 millones de transacciones por hora, u 11 billones
> (10¹²) de transacciones al año**. Usar blockchains para esto sería **inviable**, ya que ninguna
> blockchain puede gestionar esa cantidad de transacciones.»*

Su diseño es, en consecuencia, **un sistema federado con registro inmutable y evidencia de
manipulación (*tamper-evident*), sin consenso por transacción**, e identificadores de flujo
federados (`federated stream id`), con **coreografía** para las transacciones entre registros
(acepta latencia para no comprometer integridad ni rendimiento).

**Y aquí está la ironía medida: la arquitectura correcta está congelada y la equivocada tiene las
estrellas.** Todo el largo tail del plano es blockchain —`Tyrx95/GoO-blockchain`,
`JonaAlbrecht/CrossGO-Hyperledger-Fabric-Guarantees-of-Origin`, `AdriianFdz/H2GO` (Hyperledger
Fabric, **NOASSERTION**), `AniiketKumar/GoTrade_Colosseum2025` (Solana),
`beesufahad/Decentralized-Energy-Attribute-Certificates`, varios `Tokenized-Energy-Attribute-
Certificate-Trading` idénticos y sin licencia, `Consensys/UniversalToken` (354★, 2024)— y **el más
estrellado de todos, `hyperledger-labs/blockchain-carbon-accounting` (220★), está ARCHIVADO.**
**Los dos registros de grado productivo del plano (FEA y project-origin) son explícitamente NO
blockchain, ambos Apache-2.0, y están respaldados uno por el comprador (Google + Quinbrook) y otro
por un TSO (Energinet).**

### Qué trae de verdad el registro vivo (leído en el README, no inferido)

`Future-Energy-Associates/granular_certificate_registry` es **operable hoy**: `docker compose` con
cuatro contenedores — la app **FastAPI** (`gc_registry`), un **EventStore** que registra los
eventos del registro de forma secuencial e inmutable, y **dos Postgres separados para lectura y
escritura** (se escribe en ambos simultáneamente para no degradar las lecturas concurrentes).
Esquema gestionado con **alembic** (`make db.update`), documentación Swagger y Redoc en
`/docs` y `/redoc`, y —el detalle que lo hace demostrable ante un cliente— **`make db.seed` siembra
usuarios, cuentas, dispositivos y *GC Bundles* de ejemplo cortesía de Elexon**, el agregador de
datos del sistema eléctrico británico. Las entidades del modelo son **User, Account, Device y
GC Bundle**, con CRUD por entidad. **Es el punto de partida del plano y la única fila del cuadro
sin divergencia entre `pushed_at` y commit real.**

### La definición que hay que robarle al organismo archivado

El glosario de `wattcarbon/open-eac-alliance` define el EAC de forma **más amplia que el
certificado de generación**, y esto abre superficie comercial: un EAC se asigna a **un vatio-hora
de energía o un gramo de CO2e** y especifica *todos* los atributos del recurso subyacente —**tipo
de activo, tiempo de producción, ubicación precisa, intensidad de carbono local de la red, fecha
de inicio de operación y requisitos de reporte**. Y sus metodologías cubren **intervenciones de
demanda**: baterías, electrificación, respuesta de demanda y eficiencia energética. **Es decir: el
certificado no es sólo del generador; el lado de la demanda también emite.** Que el repositorio que
lo normaliza esté **archivado** es exactamente el síntoma que T155 explica.

## Pase 31 (2026-12-04) — la capa fundacional de la **prueba** del punto de recarga: **la especificación normativa del plano es el repo más estrellado y NO TIENE LICENCIA**

> Todo lo de abajo leído por bytes sobre `raw.githubusercontent.com`, con rama resuelta por
> `git ls-remote --symref` repo a repo. **4 de 11 repos de este plano viven en `master`, no en
> `main`** (SAFE-eV, los tres Chargy, Namoshek, SteVe, evcc): una sonda fijada a `main` habría
> dado **siete 404 falsos**.

### El hallazgo de licencias del pase: la norma que crea el deber es inlicenciable

| Repo | Licencia **leída por bytes** | Qué aporta al plano | ★ | Último push | Región |
|---|---|---|---|---|---|
| [SAFE-eV/OCMF-Open-Charge-Metering-Format](https://github.com/SAFE-eV/OCMF-Open-Charge-Metering-Format) | 🔴 **SIN LICENCIA — ausencia confirmada por bytes** | **La especificación OCMF**: el formato de valor de contador firmado que la metrología legal alemana exige. **Es el repo más estrellado del plano** | **33** (19 forks, 12 issues) | 2026-10-15 | EMEA (DE) |
| [OpenChargingCloud/ChargyDesktopApp](https://github.com/OpenChargingCloud/ChargyDesktopApp) | **AGPL-3.0** (34.465 B → norm. 33.498 B `f542f5ceda38`) | *Chargy*, la software de transparencia: **la única implementación completa del deber probatorio** | 11 | **2026-12-04** | EMEA (DE) |
| [OpenChargingCloud/ChargyWebApp](https://github.com/OpenChargingCloud/ChargyWebApp) | **AGPL-3.0** | Chargy como WebApp | 2 | **2026-12-04** | EMEA (DE) |
| [OpenChargingCloud/ChargyCore.TS](https://github.com/OpenChargingCloud/ChargyCore.TS) | **AGPL-3.0** | Núcleo TS compartido | 2 | **2026-12-04** | EMEA (DE) |
| [tandemdrive/ocpi-tariffs](https://github.com/tandemdrive/ocpi-tariffs) | 🔴 **SIN LICENCIA — ausencia confirmada por bytes** (5 rutas probadas) | **Cálculo de tarifas OCPI**: la pieza que computa el precio que AFIR obliga a mostrar | **40** | 2025-03-19 | EMEA (NL) |
| [road-labs/ocmf-js](https://github.com/road-labs/ocmf-js) | **MIT** (1.073 B → **1.020 B `fe2a9817987f`**) | OCMF en TypeScript/JavaScript | 3 | 2026-11-13 | EMEA (NL) |
| [paul-ww/pyocmf](https://github.com/paul-ww/pyocmf) | **MIT** (1.073 B → 1.020 B `fe2a9817987f`) | OCMF en Python: parseo, validación y verificación de firma | 0 | 2026-10-26 | EMEA (DE) |
| [Namoshek/OpenChargeMeteringFormat](https://github.com/Namoshek/OpenChargeMeteringFormat) | **MIT** (1.090 B → 1.020 B `fe2a9817987f`) | OCMF en .NET. Rama `master`, **estancada desde 2025-01-20** | 5 | 2025-01-20 | EMEA (DE) |
| [hupe1980/ocmf](https://github.com/hupe1980/ocmf) | **MIT OR Apache-2.0** (dual, los dos ficheros HTTP 200) · la API dice **sólo Apache-2.0** | OCMF en Rust sin perturbar los bytes que cubre la firma | 0 | 2026-11-20 | EMEA (DE) |
| [hupe1980/emob](https://github.com/hupe1980/emob) | **MIT OR Apache-2.0** (dual, byte-verificado) | Stack de e-movilidad en Rust; `emob-eichrecht` cierra firma → factura | 0 | **2026-12-04** | EMEA (DE) |
| [BSVKey/ocmf-kit](https://github.com/BSVKey/ocmf-kit) | **Apache-2.0** (11.360 B; cuerpo **canónico**, ver control abajo) | Genera y comprueba OCMF firmado, con **13 formas de registro defectuoso** para probar el rechazo | 1 | 2026-10-29 | EMEA |
| [ChargePi/ocmf-go](https://github.com/ChargePi/ocmf-go) | ⚠️ **sin licencia** | SDK OCMF en Go | 3 | 2026-07-20 | EMEA (SI) |
| [alexander-vollmer/ladepreis-api](https://github.com/alexander-vollmer/ladepreis-api) | **MIT** (1.074 B → 1.020 B `fe2a9817987f`) | API REST libre de estaciones, **precios ad-hoc** y disponibilidad en Alemania: el dato que AFIR obliga a publicar, ya agregado | 0 | 2026-11-21 | EMEA (DE) |
| [zipel/ChargingPrices](https://github.com/zipel/ChargingPrices) | **MIT** (1.068 B → 1.020 B `fe2a9817987f`) | Mapa de estaciones de Dinamarca con el precio/kWh vigente por operador | 0 | 2026-11-22 | EMEA (DK) |

**El gradiente de licencia de este plano, y decide la arquitectura:** la **norma** es inlicenciable
(sin licencia), la **verificación completa** es AGPL-3.0, y lo **permisivo son parsers** — MIT o
Apache, útiles y pequeños. Es decir: **se puede leer y firmar el dato en permisivo, pero el
artefacto que el regulador acepta como prueba está en AGPL**, y el formato mismo no se puede
redistribuir con garantías. Toda receta de este pase separa esas tres capas por proceso.

### ⚠️ La capa de protocolo de este plano YA ESTABA en esta KB — no se re-inventaria

`evcc` (MIT, 7.692★, push 2026-12-04, rama `master`), `SteVe` (**GPL-3.0**, 35.147 B,
1.155★, 502 forks), `mobilityhouse/ocpp` (MIT, 1.053★), `MicroOcpp` (MIT, 549★),
`lbbrhzn/ocpp` (MIT, 417★), `ChargeTimeEU/Java-OCA-OCPP` (MIT, 381★), `lorenzodonini/ocpp-go`
(MIT, 376★), `OCPP.Core` (GPL-3.0, 304★), `SAP/e-mobility-charging-stations-simulator`
(Apache-2.0, 232★), `juherr/awesome-ev-charging` (CC0-1.0, 185★), `IZIVIA/ocpi-toolkit`
(MIT, 1.050 B → 1.020 B, 38★). **`topic:ocpp` = 322 repos; `topic:ocpi` = 83.** Está citado para
que las recetas puedan apoyarse en él, **no como hallazgo**: el pase 7 ya lo cerró.

### Control de licencias del pase: dos constantes, una recuperada y otra NO — y eso es el hallazgo

**(1) LA CONSTANTE MIT REPLICA ENTRE INDUSTRIAS, Y ADEMÁS SE RECUPERÓ SU RECETA.** El pase 24 de
automotive publicó un cuerpo MIT normalizado de **1.020 B / `fe2a9817987f`**. Aquí, en energy,
**7 ficheros MIT de 7 dan ese MISMO valor y ese MISMO hash**, con **cinco tamaños crudos
distintos** (1.050, 1.068, 1.073, 1.074, 1.090 B):

| Fichero | Crudo | Normalizado | Hash |
|---|---|---|---|
| `road-labs/ocmf-js` | 1.073 B | 1.020 B | `fe2a9817987f` |
| `paul-ww/pyocmf` | 1.073 B | 1.020 B | `fe2a9817987f` |
| `Namoshek/OpenChargeMeteringFormat` | 1.090 B | 1.020 B | `fe2a9817987f` |
| `alexander-vollmer/ladepreis-api` | 1.074 B | 1.020 B | `fe2a9817987f` |
| `zipel/ChargingPrices` | 1.068 B | 1.020 B | `fe2a9817987f` |
| `evcc-io/evcc` | 1.090 B | 1.020 B | `fe2a9817987f` |
| `IZIVIA/ocpi-toolkit` | 1.050 B | 1.020 B | `fe2a9817987f` |

**LA RECETA, que el pase 24 no publicó y sin la cual la constante no es comparable:** (a) quitar
la línea `Copyright ...`; (b) **quitar también la línea de título `MIT License`**; (c) colapsar
todo el espacio en blanco a un solo carácter y recortar extremos. **El paso (b) es el que faltaba
y vale 12 bytes.** Medido en el mismo fichero: con (a)+(c) sólo → **1.032 B / `7c9b48b52dec``**;
con (a)+(b)+(c) → **1.020 B / `fe2a9817987f`**; borrando *todo* el espacio en blanco →
**859 B / `eaf9b7a559ea`**. **Tres recetas razonables, tres constantes distintas, un solo texto.**

**(2) LA CONSTANTE APACHE DEL PASE 24 NO SE PUDO REPRODUCIR, Y EL TEXTO ESTÁ PROBADO CANÓNICO.**
Aquella constante era 9.129 B / `59d8f0ba87ad`. Con tres recetas razonables aquí salen
**9.007 B / `f87b9863f290`** (cortar en `APPENDIX` + quitar copyright), 8.934 B / `26b29b5ad31c`
(además sin bloque de título) y 10.056 B / `bc84cb6435e7` (texto íntegro sin copyright).
**Ninguna da 9.129.** Y no es que el texto esté modificado: con **control positivo externo** de
dos proyectos cuyo Apache nadie discute, el cuerpo normalizado es **idéntico en 5 de 5**:

| Fichero Apache-2.0 | Crudo | Normalizado | Hash |
|---|---|---|---|
| `BSVKey/ocmf-kit` | 11.360 B | 9.007 B | `f87b9863f290` |
| `hupe1980/ocmf` (`LICENSE-APACHE`) | 11.343 B | 9.007 B | `f87b9863f290` |
| `OpenChargingCommunity/OpenChargingCommunityAPI` | 11.368 B | 9.007 B | `f87b9863f290` |
| **`kubernetes/kubernetes` (control externo)** | 11.358 B | 9.007 B | `f87b9863f290` |
| **`apache/kafka` (control externo, rama `trunk`)** | 11.358 B | 9.007 B | `f87b9863f290` |

**Conclusión que la flota debe heredar: la invariancia del cuerpo normalizado es REAL y replica
en siete industrias; el VALOR de la constante es una propiedad de la RECETA, no del texto. Una
constante publicada sin su receta no es comparable entre pases y producirá falsos «cuerpo
reescrito».** A partir de este pase, toda constante de licencia de esta KB se publica **con los
tres pasos de normalización escritos al lado**. Los 25 B de dispersión cruda del Apache
(11.343-11.368) y los 40 B del MIT (1.050-1.090) son la longitud del titular del copyright, nada más.

### Hueco de canal, decimocuarto pase consecutivo — pero esta vez con el canal ciego IDENTIFICADO

`curl -sI https://github.com/<repo>` devuelve **403 del proxy para TODO**, y eso **no es un 404**.
Control: `kubernetes/kubernetes` (existe con certeza) → **403**; `gmilano/definitely-not-a-real-repo-xyz9`
(no existe) → **403**. **Códigos idénticos: el canal no discrimina y su resultado no vale como
verificación de existencia.** Los canales que **sí** discriminan y con los que está verificada cada
fila de arriba: (a) `git ls-remote` — resuelve para los repos reales y **falla** para el inventado;
(b) `raw.githubusercontent.com` — HTTP 200 sobre los ficheros de licencia; (c) `search/repositories`
con `repo:<full_name>`. **Las lecturas por `gh api repos/<owner>/<repo>/...` están fuera del scope
de esta sesión** («GitHub access to this repository is not enabled»), así que el árbol de ficheros
no se pudo listar por API: todo lo de este pase sale de `raw`, `ls-remote` y `search`.

> **Y una autocorrección del propio pase, registrada como precedente:** un primer `ls-remote --symref`
> sobre `laporte-0/EV_Charging_RAG_Assistant` salió vacío y se anotó como «repo muerto». **Era
> falso**: `git ls-remote` plano resuelve 3 de 3 reintentos. Lo correcto es lo que se publica:
> el repo **existe y está VACÍO** (cero refs, `size=0 KB`), y `--symref ... HEAD` no emite línea
> `ref:` porque **no hay HEAD que resolver**. **Un `--symref` vacío diagnostica repo sin commits;
> NO diagnostica repo inexistente, y un solo fallo de `ls-remote` no prueba ausencia: hay que
> reintentar.**

## Pase 32 (2026-12-05) — la capa fundacional del certificado de eficiencia energética: **el esquema produjo todo el software del plano, y el esquema NO TIENE LICENCIA**

> **Resultado de inventario del pase, en una frase:** en este plano el software no está donde
> está el deber legal, ni donde está el canal de datos abierto — **está donde hay un ESQUEMA
> PUBLICADO.** Las tres capas se midieron por separado y la asimetría es de orden de magnitud.

### 🅰️ La capa del ESQUEMA — donde está todo el software, y es norteamericana

| Repo | Licencia (**bytes leídos**) | ★ | Último push | Región | Papel |
|---|---|---|---|---|---|
| [hpxmlwg/hpxml](https://github.com/hpxmlwg/hpxml) | 🔴 ***SIN LICENCIA*** — **0 de 17 nombres probados** | **44** | 2026-11-20 | North America | **`Home Performance XML`: EL ESQUEMA NORMATIVO DEL PLANO.** Es el formato de intercambio del que cuelgan todos los demás |
| [NatLabRockies/OpenStudio-HPXML](https://github.com/NatLabRockies/OpenStudio-HPXML) | ⚠️ **bespoke** `LICENSE.md` **2.000 B** `3647cecee891` — abre `OpenStudio® HPXML, Copyright (c) 2008-2026, Alliance for Energy Innovation, LLC`. API: `NOASSERTION` | **70** | **2026-12-05** (hoy) | North America | Modela edificios residenciales en EnergyPlus vía HPXML. **El repo más estrellado del plano** |
| [canmet-energy/h2k-hpxml](https://github.com/canmet-energy/h2k-hpxml) | **GPL-3.0** (**35.149 B `3972dc9744f6`**) | 13 | 2026-12-02 | North America (CA) | Puente HOT2000 → HPXML. **Recursos Naturales Canadá.** Vivo |
| [NatLabRockies/OpenStudio-HPXML-Calibration](https://github.com/NatLabRockies/OpenStudio-HPXML-Calibration) | ⚠️ **bespoke** `LICENSE.md` **1.986 B** `722cc3f31a60` — `Alliance for **Sustainable** Energy, LLC` | 9 | 2026-12-04 | North America | **Calibra un modelo HPXML contra facturas reales.** Es la pieza que convierte una simulación en evidencia |
| [NatLabRockies/hpxml_version_translator](https://github.com/NatLabRockies/hpxml_version_translator) | **BSD-3-Clause** (1.485 B `a130ef483006`, `Copyright 2022-2026 Alliance for Energy Innovation, LLC`) | 4 | 2026-09-10 | North America | Migra un fichero HPXML a una versión más nueva. **La única pieza permisiva limpia de la capa** |
| [canmet-energy/community-energy-orchestrator](https://github.com/canmet-energy/community-energy-orchestrator) | **AGPL-3.0** (**34.523 B `8486a10c4393`**) | 1 | 2026-04-14 | North America (CA) | Orquesta modelado a escala comunitaria sobre HOT2000 + EnergyPlus |
| [rubythonode/hescore-hpxml](https://github.com/rubythonode/hescore-hpxml) | **BSD-2-Clause** (1.317 B `00bd7bc448ce`) | 0 | 2017-01-25 | North America | Traductor HPXML → *Home Energy Score* del DOE. **Congelado desde 2017** |

### 🅱️ La capa del MOTOR — ya inventariada por esta KB, listada sólo para fijar la frontera

[NatLabRockies/EnergyPlus](https://github.com/NatLabRockies/EnergyPlus) (**1.639 ★**,
`LICENSE.txt` **3.169 B `6056c6243093`**) y
[NatLabRockies/OpenStudio](https://github.com/NatLabRockies/OpenStudio) (**667 ★**,
`LICENSE.md` **2.624 B `25ae267f7da9`**). **No son hallazgo de este pase** (`EnergyPlus` ya
tenía 74 menciones en esta KB). Se listan porque **son el sustrato del que cuelga la capa
agéntica de 134 ★**, y porque sus bytes de licencia son la prueba del hallazgo que sigue.

### ***!!! 🔴 EL HALLAZGO DE LICENCIAS DEL PASE: EL RENOMBRADO DEL LABORATORIO LLEGÓ AL TEXTO DE LA CONCESIÓN, Y LLEGÓ DESIGUAL !!!***

Esta KB ya tenía registrado (pase 23) que el laboratorio se renombró a `NatLabRockies`, y la
migración de URLs está **hecha**: sólo quedan **2** apariciones de `github.com/NREL/` en 26.722
líneas, y las dos resuelven por redirección (`git ls-remote` LIVE en `NREL/EnergyPlus` **y** en
`NatLabRockies/EnergyPlus`). **Eso no era el problema.** Leyendo los **bytes** de cinco ficheros
de licencia de **la misma organización**:

| Repo (misma org) | Bytes | sha256 | Titular declarado en la primera línea |
|---|---|---|---|
| `NatLabRockies/EnergyPlus` | 3.169 | `6056c6243093` | **The Board of Trustees of the University of Illinois** |
| `NatLabRockies/OpenStudio` | 2.624 | `25ae267f7da9` | **Alliance for Energy Innovation, LLC** (nombre NUEVO) |
| `NatLabRockies/OpenStudio-HPXML` | 2.000 | `3647cecee891` | **Alliance for Energy Innovation, LLC** (NUEVO) |
| `NatLabRockies/OpenStudio-HPXML-Calibration` | 1.986 | `722cc3f31a60` | **Alliance for Sustainable Energy, LLC** (nombre VIEJO) |
| `NatLabRockies/hpxml_version_translator` | 1.485 | `a130ef483006` | **Alliance for Energy Innovation, LLC** (NUEVO) |

> ***CINCO REPOS DE UNA SOLA ORGANIZACIÓN, CINCO TEXTOS DE LICENCIA DISTINTOS, Y DOS TITULARES
> CORPORATIVOS DIFERENTES. `OpenStudio-HPXML` y `OpenStudio-HPXML-Calibration` son del mismo
> stack, se componen en el mismo build, y NO LOS CONCEDE LA MISMA PERSONA JURÍDICA.*** El
> renombrado alcanzó el *slug* de GitHub y alcanzó **unos** ficheros de licencia, no todos.
> Y la cola es más larga: el fork de 2017 `rubythonode/hescore-hpxml` dice
> `Allliance for Sustainable Energy` — **con tres `l`**, una errata en el titular del copyright
> que lleva nueve años publicada.
>
> ==> **DECIMOSÉPTIMA FORMA DE DEFECTO DE LICENCIA DE ESTA KB, Y ES NUEVA DE VERDAD:
> `NOASSERTION` + CONCESIÓN BESPOKE + TITULAR INCONSISTENTE ENTRE HERMANOS. No es copyleft
> oculto (pases 28-30), no es ELv2 tras un nombre open-source (automotive 25), no es disyunción
> aplanada (pase 31): es QUE NO SE SABE A QUIÉN SE LE PIDE PERMISO. Para un encargo que componga
> dos repos de esta org hay que leer LOS DOS ficheros, no la org.**
>
> ⚠️ **Lo que NO se afirma:** no se ha investigado si `Alliance for Energy Innovation, LLC` y
> `Alliance for Sustainable Energy, LLC` son la misma entidad renombrada o dos entidades. **Los
> bytes sólo prueban que los textos difieren.** Es el ítem abierto más barato del pase: una
> consulta al registro corporativo lo cierra.

### 🅲 La capa del REGISTRO — el deber vive aquí, y aquí no hay nada

Todo lo que existe sobre registros de certificados, en el mundo entero, medido con nueve
consultas. **Ninguno pasa de 7 ★.**

| Repo | Licencia (**bytes leídos**) | ★ | Último push | Región | Qué hace |
|---|---|---|---|---|---|
| [EURAC-EEBgroup/pyBuildingEnergy](https://github.com/EURAC-EEBgroup/pyBuildingEnergy) | **BSD-3-Clause** (`LICENSE.md` 1.520 B `78f5fa2ecdbe`) | **65** | **2026-12-02** | EMEA (IT) | Implementa **ISO 52000 (EPBD)** en Python. **La pieza más fuerte del lado europeo — y es el CÁLCULO, no el registro** |
| [centrefornetzero/epc-ppd-address-matching](https://github.com/centrefornetzero/epc-ppd-address-matching) | **MIT** (1.076 B `62400e704230` → 1.020 B `fe2a9817987f`) | 7 | 2022-03-24 | EMEA (UK) | Cruza certificados EPC con el *Price Paid Data* del registro de la propiedad |
| [CarlosBeltranVelamazan/NBEM](https://github.com/CarlosBeltranVelamazan/NBEM) | **MIT** (1.083 B `e8d55636a3b3`) | 6 | 2024-07-11 | EMEA (ES) | Modelos de energía de edificios **a escala nacional construidos a partir de certificados** |
| [PlaceBasedCarbonCalculator/EPC](https://github.com/PlaceBasedCarbonCalculator/EPC) | **AGPL-3.0** (**34.523 B `8486a10c4393`**) | 1 | **2026-09-06** | EMEA (UK) | Parsea certificados EPC **y DEC** (*Display Energy Certificates*, el certificado de edificio público) del Reino Unido |
| [centrefornetzero/epc-england-wales-parquet](https://github.com/centrefornetzero/epc-england-wales-parquet) | **MIT** (1.076 B `62400e704230`) — fichero `LICENCE` | 2 | 2021-12-15 | EMEA (UK) | Convierte el volcado CSV de certificados a Parquet |
| [gemmadlou/epc-rating](https://github.com/gemmadlou/epc-rating) | **MIT** (1.068 B `b594a3773ffc`) | 2 | 2024-09-03 | EMEA (UK) | Componente Vue que dibuja la etiqueta EPC escalable |
| [eco-watch/ecolookuptool](https://github.com/eco-watch/ecolookuptool) | **MIT** (1.066 B `5cc509f220b2`) | 2 | 2023-03-01 | EMEA (UK) | Front-end contra el canal abierto `opendatacommunities` |
| [creds2/EPC](https://github.com/creds2/EPC) | **GPL-3.0** (**35.149 B `3972dc9744f6`**) | 2 | 2022-12-11 | EMEA (UK) | Análisis de certificados en R |
| [Mele0/EPC](https://github.com/Mele0/EPC) | **MIT** (1.101 B `051f69c35a31`) | 0 | **2026-09-05** | EMEA (UK) | *«EPC Mirage»*: **cómo la descarbonización de la red SOBREESTIMA el progreso de rehabilitación**. Hallazgo real, 0 ★ |
| [frozensheep/EPCGenerator](https://github.com/frozensheep/EPCGenerator) | **MIT** (1.078 B `2a8c47286075`) | 1 | 2016-04-06 | EMEA (UK) | Librería PHP que **genera** certificados. Congelada 10 años |
| [pachi/epbdjs](https://github.com/pachi/epbdjs) | **MIT** (1.087 B `4057cf874e87`) | 1 | 2018-08-21 | EMEA (ES) | 🔴 **ARCHIVADO**, autodeclarado `OBSOLETE`. EN ISO 52000-1 en JS |
| [energiacte/epbdcalc](https://github.com/energiacte/epbdcalc) | ⚠️ `NOASSERTION` | 1 | 2016-09-16 | EMEA (ES) | 🔴 **ARCHIVADO**, autodeclarado `OBSOLETO`. ISO/DIS 52000-1 para el CTE DB-HE español |
| [rajeshprasadgupta/EpcOpenDataViewer](https://github.com/rajeshprasadgupta/EpcOpenDataViewer) | ⚠️ **sin licencia** (0 de 17) | 1 | 2023-03-04 | EMEA (UK) | Buscador ASP.NET de certificados |
| [UKGovernmentBEIS/beis-business-energy-efficiency-sme-alpha](https://github.com/UKGovernmentBEIS/beis-business-energy-efficiency-sme-alpha) | ⚠️ **sin licencia** | 1 | 2018-07-25 | EMEA (UK) | 🔴 **ARCHIVADO.** Calculadora de recomendaciones EPC **del propio ministerio británico** |
| [MODERATE-Project/geoclustering_sensitivity_analysis](https://github.com/MODERATE-Project/geoclustering_sensitivity_analysis) | ⚠️ **sin licencia** | 1 | 2025-05-18 | EMEA | Agrupa datos de certificados (proyecto UE `MODERATE`) |
| [hes-pnnl/hes-common](https://github.com/hes-pnnl/hes-common) | ⚠️ **sin licencia** (0 de 17) | 1 | 2026-10-22 | North America | Ficheros compartidos del *Home Energy Score*. **Es de PNNL y está VIVO (push de hace 6 semanas) y es inlicenciable** |

> ***!!! EL DETECTOR DE CLONES DISPARÓ EN BRUTO Y HAY QUE DESCONTARLO DEL CONTEO:
> `centrefornetzero/epc-ppd-address-matching` y `centrefornetzero/epc-england-wales-parquet`
> tienen el MISMO fichero de licencia byte a byte — 1.076 B `62400e704230` — y uno lo llama
> `LICENSE` y el otro `LICENCE`. Misma org, dos repos, UNA concesión. !!!***
> **Y la grafía británica `LICENCE` volvió a pagar**: es la ampliación de lista que hizo el pase
> 25 de *education*, que ya se cobró sola en *automotive* 25, y **se cobra aquí por tercera vez
> en una tercera industria.** Con una lista de 7 nombres, `epc-england-wales-parquet` se habría
> publicado como **sin licencia**.
>
> **Conteo honesto de la capa del registro: 16 filas, 15 artefactos distintos** (menos el clon),
> de los cuales **4 archivados o autodeclarados obsoletos**, **5 sin licencia**, **1 el máximo a
> 7 ★** si se excluye `pyBuildingEnergy` (que es cálculo, no registro). **Cero por encima de
> 10 ★ en la capa del registro, contra 134 ★ / 70 ★ / 44 ★ / 17 ★ / 14 ★ / 13 ★ en la capa del
> esquema y del motor.**

### Lista de nombres de licencia — **SIN CAMBIOS, 17, y sigue siendo suficiente**

`LICENSE`, `LICENSE.md`, `LICENSE.txt`, `license.txt`, `license`, `licence`, `LICENCE`,
`LICENCE.md`, `COPYING`, `COPYING.txt`, `COPYING.LESSER`, `license.md`, `License.txt`,
`LICENSE-MIT`, `LICENSE_SOURCE`, `LICENSE_RELEASE`, `APACHE_LICENSETEXT.md`.
**Dos de los 17 se cobraron en este pase y no son los habituales:** `LICENCE` (el clon de
Centre for Net Zero) y **`License.txt` con `L` y `t` mayúsculas** — que es donde
`LBNL-ETA/EnergyPlus-MCP`, el repo de **134 ★**, esconde su concesión bespoke. Con una lista
corta, el artefacto agéntico más importante del plano se publica como *sin licencia*.

### Constantes de copyleft medidas en este pase

- **`GPL-3.0` = 35.149 B `3972dc9744f6`** — **sexto y séptimo avistamiento** (`creds2/EPC`,
  `canmet-energy/h2k-hpxml`), ya en **siete industrias**. Constante sólida.
- **`AGPL-3.0` = 34.523 B `8486a10c4393`** — dos avistamientos nuevos
  (`PlaceBasedCarbonCalculator/EPC`, `canmet-energy/community-energy-orchestrator`).
  ***!!! Y ES UN TERCER TAMAÑO DE AGPL, A UN SOLO BYTE DEL SEGUNDO: `education` 25 midió
  34.522 B `20b067f86de3`, `fleetbase` 34.353 B `cf968c541adc`, y esto es 34.523 B
  `8486a10c4393`. UN BYTE DE DIFERENCIA Y sha DISTINTO — exactamente el patrón de la hermana de
  un byte de Apache-2.0, ahora replicado en AGPL-3.0. EL TAMAÑO NO IDENTIFICA LA LICENCIA NI EN
  COPYLEFT. COMPARAR EL sha. !!!***

## Pase 33 (2026-12-05) — la capa fundacional del ahorro certificado: **el método normativo del plano está licenciado como PROSA y su implementación como SOFTWARE, en la misma organización**

> Este plano **sí** tiene capa fundacional, y toda está en una sola región. Se publican **doce
> repositorios reales**, de los cuales **once son nuevos en esta KB**; el duodécimo (`opendsm`)
> ya estaba desde el cuarto pase y aquí sólo se **re-mide** y se le **leen los bytes de la
> licencia por primera vez**.

### El núcleo: dos motores de ahorro medido, en dos lenguajes, y el documento que los norma

| Repo | Licencia (**bytes** / `sha256_12`) | ★ / forks | Creado | Último push | Qué es |
|---|---|---|---|---|---|
| [opendsm/opendsm](https://github.com/opendsm/opendsm) | **Apache-2.0** (11.355 B `756b71ae407c`) | **245** / 76 | 2016 | 2026-12-01 | El motor de referencia de consumo normalizado (NMEC) y ahorro medido. **Ya estaba en la KB a 244 ★; re-medido hoy a 245 ★** |
| [opendsm/caltrack](https://github.com/opendsm/caltrack) | 🔴 **CC-BY-4.0** (18.659 B `5eebefd3682e`) | **59** / — | 2018-01-24 | 2026-11-12 | **El método normativo del plano**: documentación y pruebas de los métodos CalTRACK. **Licenciado como contenido, no como software** — ver el defecto abajo |
| [opendsm/eeweather](https://github.com/opendsm/eeweather) | **Apache-2.0** (11.359 B `260125a5973d`) | **52** / — | — | 2026-12-01 | La normalización climática que el método exige: ISD/TMY3/CZ2010 por código postal. **Sin esta pieza el ahorro medido no es defendible** |
| [kW-Labs/nmecr](https://github.com/kW-Labs/nmecr) | **MIT** (1.071 B `5905c3fab24a`) | **26** / 7 | 2019-09-11 | 2026-06-04 | 🟢 **El segundo motor NMEC del mundo, y está en R.** Algoritmos revisados por pares para ahorro específico de sitio. **Nuevo en esta KB** |
| [impactlab/caltrack](https://github.com/impactlab/caltrack) | — | 6 / — | — | — | El repo **predecesor** del método, en la organización anterior (Impact Lab → Open Energy Efficiency → OpenDSM). Vive, y es la traza del linaje |

### 🔴 DEFECTO DE LICENCIA, DECIMOCTAVA FORMA: el método es prosa y la implementación es software, y sólo una de las dos concede patentes

`opendsm/caltrack` es **CC-BY-4.0** (18.659 B `5eebefd3682e`, primera línea
`Attribution 4.0 International`). `opendsm/opendsm`, **de la misma organización y del mismo
*stack***, es **Apache-2.0** (11.355 B `756b71ae407c`). CC-BY-4.0 **no concede licencia de
patente** y Creative Commons recomienda expresamente no usarlo para software.

**Y la distinción que hay que conservar, porque esta KB ya tenía una regla sobre CC-BY y la regla
sigue siendo buena:** el pase que registró
[`energy-modelling-toolkit/hydro-power-database`](https://github.com/energy-modelling-toolkit/hydro-power-database)
(CC-BY-4.0, **18.649 B / `95df2e956486`**) escribió *«es dato: CC-BY sobre datos es la convención
correcta, no un riesgo»*. **Eso sigue en pie.** Lo que este pase añade es el caso que **no** es
dato: **un MÉTODO DE CÁLCULO que el software tiene que implementar, y que un regulador podría
mandatar por referencia, licenciado como si fuera un artículo.** ==> **CC-BY sobre DATO:
correcto. CC-BY sobre MÉTODO IMPLEMENTABLE: la parte que importa se queda sin paz de patentes.**
⚠️ Nótese además: **dos cuerpos CC-BY-4.0 en esta KB, a DIEZ BYTES uno del otro**
(18.649 `95df2e956486` vs 18.659 `5eebefd3682e`).

### La organización `kW-Labs` completa (6 repos), y dos hallazgos de licencia dentro de ella

| Repo | Licencia (**bytes** / `sha256_12`) | ★ | Último push | Nota medida |
|---|---|---|---|---|
| [kW-Labs/nmecr](https://github.com/kW-Labs/nmecr) | **MIT** (1.071 B `5905c3fab24a`) | 26 | 2026-06-04 | Concedente: **«kW Engineering»**. Es el repo serio de la casa |
| [kW-Labs/xeto-cx](https://github.com/kW-Labs/xeto-cx) | ⚠️ **AFL-3.0** (10.314 B `4a17bc141877`) | 2 | 2026-11-10 | **Academic Free License 3.0 — familia de licencia que esta KB NO tenía (`AFL-3.0` censado en 0).** Ontología abierta de puesta en marcha para Project Haystack: OPR y requisitos legibles por máquina |
| [kW-Labs/LBT](https://github.com/kW-Labs/LBT) | **BSD-2-Clause** (1.319 B `7dfc7e1f9cc1`) | 0 | 2019-12-02 | *Laboratory Benchmarking Tool*. Dormido desde 2019 |
| [kW-Labs/koritsu](https://github.com/kW-Labs/koritsu) | 🔴 **MIT** (1.077 B `36102ac018ba`) | 1 | 2022-05-18 | **Concedente = `<Mahmoud Zalt>`, con los ángulos del *boilerplate* INTACTOS** — ver abajo |
| [kW-Labs/query_ghcnh](https://github.com/kW-Labs/query_ghcnh) | ⚠️ **sin licencia** | 1 | 2025-10-14 | Consulta los parquet de GHCNh en S3. Utilidad climática, sin concesión |
| [kW-Labs/dirtyRepo](https://github.com/kW-Labs/dirtyRepo) | ⚠️ **sin licencia** | 0 | 2026-09-07 | Sin descripción. Se registra para que no se cite por error |

🔴 **DECIMONOVENA FORMA, Y ES LA MÁS PURA QUE HA VISTO LA FLOTA DE «NO SABER A QUIÉN SE LE PIDE
PERMISO»:** `koritsu` dice literalmente `Copyright 2021 <Mahmoud Zalt>` — **con los ángulos del
*template***, y ese nombre **no es el de la organización que publica `nmecr`** (`kW Engineering`).
No es copyleft oculto, ni ELv2 bajo nombre de archivo abierto, ni una disyunción aplanada, ni una
limitación de alcance en otro idioma (automotive 25), ni dos *Alliances* distintas (pase 32):
**es un concedente que es un marcador de posición heredado de un *boilerplate* ajeno, publicado
durante cuatro años.** ==> **Leer el nombre del concedente, no sólo el SPDX. Un `<` en la línea
de copyright invalida la trazabilidad de la concesión.**

### 🔴 La especificación normativa sin concesión, TERCERA PASADA CONSECUTIVA (confirma `T169`)

| Repo | Licencia | ★ | Qué es |
|---|---|---|---|
| [NatLabRockies/IPMVP](https://github.com/NatLabRockies/IPMVP) | ⚠️ **SIN LICENCIA — 404 en los 17 nombres probados** | 6 | El repositorio del laboratorio nacional estadounidense llamado como **el protocolo global de medición y verificación**. **Sin licencia Y SIN DESCRIPCIÓN** |

El pase 31 lo encontró en la norma de recarga; el pase 32 en `hpxmlwg/hpxml` (44 ★); este pase en
`NatLabRockies/IPMVP` (6 ★). **Tres planos consecutivos, tres artefactos normativos estrellados,
tres sin concesión. `T169` deja de ser patrón y pasa a ser expectativa por defecto: en un plano
regulado, LA LICENCIA DEL ESQUEMA SE COMPRUEBA ANTES QUE LA DE LAS IMPLEMENTACIONES.**

### El resto del nivel IPMVP, medido entero: 20 repos, ninguno por encima de 10 ★

`IPMVP` → `total_count` **20** / `stars:>=10` **0**. El nivel completo, con los que tienen algo:

| Repo | Licencia | ★ | Último push | Nota |
|---|---|---|---|---|
| [yroussev/camber](https://github.com/yroussev/camber) | **Apache-2.0** (11.358 B `cfc7749b96f6`) | 1 | — | Caja de herramientas Python neutral de analítica BAS: detección de fallos e IPMVP. **El único permisivo con ambición de producto** |
| [adChong/ipmvp-calibration-example](https://github.com/adChong/ipmvp-calibration-example) | ⚠️ sin licencia | 2 | — | Ejemplo de **Opción D** con calibración bajo incertidumbre |
| [ahmedjoubest/IPMVP-Modelisation](https://github.com/ahmedjoubest/IPMVP-Modelisation) | ⚠️ sin licencia | 2 | — | Modelización IPMVP. Sin descripción |
| [Ottomagique/ipmvp-app](https://github.com/Ottomagique/ipmvp-app) | ⚠️ sin licencia | 1 | — | Aplicación IPMVP. Sin descripción |
| [Rimas-Codes/IPMVP_Baseline](https://github.com/Rimas-Codes/IPMVP_Baseline) | ⚠️ sin licencia | 0 | 2026-05-31 | Línea base por aprendizaje automático para verificación de ahorro |
| [cindynhm/OUTIL-IPMVP](https://github.com/cindynhm/OUTIL-IPMVP) | ⚠️ sin licencia | 0 | — | 🇫🇷 **El único artefacto francófono del plano, y es un proyecto de fin de estudios** |
| [MODERATE-Project/Measurement-and-verification](https://github.com/MODERATE-Project/Measurement-and-verification) | ⚠️ **sin licencia** (404 en los 17 nombres) | 0 / 1 | 2025-05-13 | Modelos de línea base IPMVP de un proyecto **Horizon Europa** |

**Lectura:** siete de los ocho repositorios IPMVP del mundo **no se pueden usar**. El protocolo
global de medición y verificación tiene **un** repositorio permisivo con producto detrás, con
**1 ★**.

### 🔴 `MODERATE-Project` medido ENTERO: 59 % del código de un proyecto Horizon no tiene concesión usable

Porque el pase 32 ya había tropezado con un repo sin licencia de esta misma organización
(`geoclustering_sensitivity_analysis`), este pase midió **los 22 repositorios**:

| Licencia | Repos |
|---|---|
| **sin licencia** | **12** |
| `NOASSERTION` | 1 |
| EUPL-1.2 | 6 |
| Apache-2.0 | 1 |
| MIT | 1 |
| CC-BY-4.0 | 1 |

**13 de 22 (59 %) sin concesión usable, y de los 9 restantes, 6 son EUPL-1.2 — copyleft europeo,
fuera del conjunto permisivo sobre el que Globant construye.** Dos repos de esta organización se
han medido ahora en **dos pases distintos y dos planos distintos**: deja de ser anécdota.
==> **Un proyecto financiado con fondos públicos europeos no es, por defecto, una fuente de
sustrato componible. Medir la organización entera cuesta UNA llamada y cambia la respuesta.**

### 🟢 Y el precio medido del homónimo del pase anterior: la trampa `EPC` costó un repositorio

`MODERATE-Project/EPC_MODERATE` (1 ★, **sin licencia**, vive) lleva **el acrónimo del plano del
pase 32 en su propio NOMBRE** y el pase 32 no lo encontró — porque el mismo pase 32 demostró que
`EPC` es incensable (49 coincidencias con `-i`, **1** con `-w`, y esa una es
*Engineering-Procurement-Construction*). ==> **La trampa homónima no sólo produce ruido: tiene un
coste medible en hallazgos perdidos, y aquí el coste es un repositorio con el nombre exacto del
plano.** La contramedida ya estaba escrita por automotive 26 y aquí se confirma: **cuando el
acrónimo falla, consultar los NOMBRES DE LOS REGISTROS Y DE LAS ORGANIZACIONES, no el acrónimo.**

## Pase 34 (2026-12-06) — la capa fundacional de la certificación de sostenibilidad del combustible: **el cómputo normativo se publica como HOJA DE CÁLCULO o como BINARIO NO COMERCIAL, y por eso no hay implementación abierta**

El pase 33 dejó una ley: *un esquema publicado crea software sólo si especifica un **cómputo**; el que
especifica una **búsqueda en tabla** produce una hoja de cálculo, no un repositorio*. 🔴 **Este plano
es el primer CONTRAEJEMPLO de esa ley, y la refina: aquí el esquema SÍ especifica un cómputo —
intensidad de carbono por vía de producción, con factores, asignación y conversión de unidades— y
AUN ASÍ no hay implementación abierta. La razón no es la forma del esquema: es que el cómputo
normativo está licenciado CONTRA su reutilización.** Las dos pruebas, medidas:

### 🔴 Prueba 1 — `GREET`, el modelo que el Tesoro de EEUU adoptó, no es open source y no se puede modificar

El modelo **GREET** de Argonne National Laboratory es el cómputo de referencia del ciclo de vida de
combustibles en Norteamérica. Medido en su propia página de copyright: el **R&D GREET** se distribuye
bajo una licencia **basada en Creative Commons Attribution-NonCommercial 4.0 International con la
definición modificada**, el copyright es de **UChicago Argonne, LLC**, y **no se permite la
modificación ni la descompilación inversa del código fuente**; el uso comercial exige acuerdo
separado con el laboratorio. Se distribuye en **dos plataformas: Excel y .NET**. 🔴 **Y la versión que
la norma usa NO es la que se descarga: `40BSAF-GREET` es la versión adoptada por el Departamento del
Tesoro para el crédito fiscal de SAF, y Argonne advierte explícitamente que el R&D GREET puede no ser
la versión adoptada por un programa regulatorio.** ⇒ **Tres barreras acumuladas sobre el mismo
cómputo: no comercial, no modificable, y la versión vinculante es otra.** Para Globant esto no es un
detalle de licencia: es que **el motor de cálculo del plano no se puede meter en un producto**.

⚠️ **Y el nombre lo hace además inencontrable:** `GREET model` devuelve **GH:89** y **ninguno de los
doce primeros es el modelo de Argonne** — el techo son 287 ★ de un repo de scrape de documentación, y
el resto son *saludos*: reconocimiento facial que saluda, generadores de felicitaciones, `greet-cli`,
`Egg-Quality-Greeting`. **El acrónimo colisiona con un verbo inglés corriente** (`T188`).

### 🔴 Prueba 2 — el repositorio del Estado existe, es público, no tiene licencia y murió en 34 días

[`coteaibict/renovacalc`](https://github.com/coteaibict/renovacalc) — **el RenovaCalc institucional**,
declarado en su propio README como *«Projeto em parceria com Embrapa, CTBE, MME e ANP»*. Java +
Angular, **39.817 KB**, artefactos `anp-renovacalc-service-1.0.0.war` y `anp-renovacalc-client`.
**Creado 2018-04-18, último push 2018-05-22: treinta y cuatro días de vida, y ocho años parado.**
🔴 **Sin fichero de licencia: ausencia comprobada 10/10 variantes sobre la rama `master` que
`ls-remote` devuelve.** Mientras tanto, la herramienta que la ANP publica y que el mercado usa de
verdad para calcular la **Nota de Eficiência Energético-Ambiental (NEEA)** es una **planilla de
cálculo**, sometida a consulta pública como planilla (`PS/RenovaCalc/01/RENOVABIO/2026`, abierta el
17-08-2026, plazo prorrogado del 16-09 al **16-10-2026**). ⇒ **El cómputo de carbono de todo el
mercado brasileño de combustibles se opera en una hoja de cálculo, y su implementación en código
está pública, sin licencia y abandonada desde 2018.**

### 🥇 El núcleo real del plano: UNA implementación de balance de masas, de una persona, sin licencia

[`namqi14/ISCC-Mass-Balancer`](https://github.com/namqi14/ISCC-Mass-Balancer) — **la única
implementación de balance de masas que existe en el mundo abierto.** TypeScript (Node, Express,
Prisma, MySQL + React/Vite), **10.509 KB**, creada **2026-09-30**, último push **2026-11-30** (seis
días antes de esta pasada), **0 ★, 0 forks**. 🔴 **Sin licencia: ausencia comprobada 10/10 variantes
sobre `main`.** Es, por su propio README, un **encargo de cliente** («project proposal & quotation»,
«client-supplied interactive mockup») que *«reemplaza la contabilidad manual de balance de masas ISCC
EU / ISCC PLUS en Excel para biometano y BioLNG, y hace cumplir en el punto de entrada las reglas que
una auditoría ISCC comprueba»*.

🟢 **Y su README es la ESPECIFICACIÓN del plano — es el artefacto más valioso que esta pasada
encontró.** Las ocho reglas que declara hacer cumplir **en el servidor, no en la interfaz**, leídas de
primera mano, son exactamente lo que distingue un libro mayor de balance de masas de un registro de
certificados:

| Regla del esquema | Dónde la hace cumplir |
|---|---|
| No se pueden mancomunar créditos entre sitios sin autorización | `Site.multiSiteBalancingEnabled`, comprobado en `mergeBatches` |
| Períodos de balance: sin huecos, máximo 3 meses | `openNewPeriod` |
| El volumen de entrada exige ticket de báscula o albarán | `recordTransaction` |
| La salida nunca puede exceder lo disponible | comprobación en vivo en `recordTransaction` + el chequeo formal `B ≥ C` en `closePeriod` |
| Arrastre de crédito ISCC EU **limitado por el stock físico**; ISCC PLUS **sin límite** | `calculateCreditCarryForward` |
| Los lotes fusionados toman el valor GEI **MÁXIMO, no el promedio** | `mergeBatches` / `assignMergedGhgValue` |
| Stock contable frente a stock físico: tolerancia **0,5 %** | `checkStockTolerance` |
| Transferencia **sólo ISCC EU → ISCC PLUS, nunca al revés** | `createSchemeTransfer` |

⇒ 🔵 **Estas ocho reglas son la razón por la que un registro de certificados no sirve en este plano:
el período acotado, el límite por stock físico, el MÁXIMO en la fusión y la asimetría entre esquemas
son propiedades de un balance sobre moléculas, no de un saldo transferible.** **Lo vendible es la
especificación; el repositorio no se puede tomar.**

### 🔴 DEFECTO DE LICENCIA, DECIMONOVENA FORMA: la especificación pública sin concesión, por CUARTA pasada consecutiva

Tres de los cuatro artefactos centrales del plano —el motor de balance de masas, el calculador del
Estado brasileño y el framework `alvarocoutinho/PPGI-EA-FAPESP` («Framework RenovaBio»,
NOASSERTION)— **son públicos y no conceden nada**, con ausencia comprobada variante por variante. Y
el cuarto (`GREET`) concede explícitamente **menos** que el silencio: prohíbe la modificación. ⇒
**Confirma `T169` por cuarta pasada seguida y añade la forma nueva: no es sólo la especificación sin
concesión, es el cómputo con concesión NEGATIVA.**

### 🟢 Lo que sí es tomable: cuatro paquetes de replicación MIT sobre el esquema brasileño

Un solo investigador (`alvarocoutinho`, **12 repos, 6 MIT**) publicó la única familia permisiva del
plano. Son paquetes de replicación de una tesis multimétodo sobre RenovaBio — **evaluación de
política de certificación, no operación de la certificación** — y por eso son útiles exactamente para
lo que una consultora necesita primero: medir si el esquema funciona.

| Repo | Licencia (medida) | ★ | Push | Qué contiene |
|---|---|---|---|---|
| [`alvarocoutinho/renovabio-dissertacao`](https://github.com/alvarocoutinho/renovabio-dissertacao) | MIT, **1.082 B**, sha256 `3f321969bf16` | 0 | 2026-07-27 | Repo de integración: modelo multimétodo de evaluación de sostenibilidad de políticas |
| [`alvarocoutinho/renovabio-art1-spatial`](https://github.com/alvarocoutinho/renovabio-art1-spatial) | MIT, **1.082 B**, sha256 `3f321969bf16` | 0 | 2026-07-28 | *Territorial Signatures of a Bimetric Certification Policy*: diagnóstico espacial |
| [`alvarocoutinho/renovabio-art2-causal`](https://github.com/alvarocoutinho/renovabio-art2-causal) | MIT, **1.082 B**, sha256 `3f321969bf16` | 0 | 2026-07-29 | *Intensity Gains, Scale Effects*: inferencia causal del impacto en emisiones |
| [`alvarocoutinho/renovabio-art3-governanca`](https://github.com/alvarocoutinho/renovabio-art3-governanca) | MIT, **1.082 B**, sha256 `3f321969bf16` | 0 | 2026-07-30 | Governanza histórica y selección: de la frontera mecanizada al carbono certificado |

### 🔵 `N188` EXTENDIDO: un mismo concedente natural produce TRES recuentos de bytes distintos

Los cuatro MIT de arriba comparten **recuento y sha256** (1.082 B / `3f321969bf16`): texto idéntico,
concedente *«Alvaro Luz Alves Coutinho»*, 2026. Pero en la misma cuenta, `terrdiag` mide **1.079 B**
(sha256 `de3c33b18148`) porque el nombre está escrito *«Álvaro L. A. Coutinho»* —con tilde y
abreviado— y `IEEE-Access-Framework` mide **1.071 B** (sha256 `fd134019a5a8`) porque el concedente es
el **handle de GitHub**, `alvarocoutinho`, y el año es 2025. ⇒ 🔴 **automotive (`N188`) encontró un
recuento con tres textos dentro de una organización. Esto es el caso inverso y más incómodo: UN
CONCEDENTE, UNA PERSONA, TRES RECUENTOS — porque la grafía del nombre es parte del texto. La cadena
del concedente tampoco es un identificador estable.**

🟢 **Controles positivos en el MISMO bucle, exactos:** `rust-lang/rust` LICENSE-MIT **1.068 B**
sha256 `b71bd43a069c` y `apache/.github` LICENSE **11.357 B** sha256 `c71d239df917` reprodujeron las
constantes de la flota ⇒ **sin desvío de normalizador; todas las cifras de esta pasada son
directamente comparables con las de los 13 pases anteriores.** Banda MIT de esta pasada: **1.062 –
1.084 B**, dentro de la banda histórica 1.048–1.184.

### 🧪 La excursión POR DEBAJO de la banda, leída y no inferida — y es el control positivo de `T175`

`hashgraph/guardian` mide **11.351 B** de Apache-2.0: **6 bytes MENOS** que la constante
`apache/.github` de la flota. Toda la serie de la flota ha leído excursiones **por encima** de la
banda (`N189`); esta es la primera **por debajo**, y se diffeó en lugar de suponerla. El delta se
descompone **exactamente** en dos ediciones de signo opuesto: **+1 B** por una línea en blanco
añadida al principio del fichero, y **−7 B** porque el apéndice tiene el concedente **relleno**:
`Copyright [yyyy] [name of copyright owner]` (44 B) sustituido por `Copyright 2020 Hedera Hashgraph
LLC` (37 B). ⇒ 🔵 **Un delta NETO es una SUMA de ediciones, no una edición: −6 podía ser un borrado y
eran dos cambios que casi se cancelan. El recuento clasifica, el sha256 identifica (`N188`), y el
delta no acota ni siquiera el NÚMERO de ediciones.** 🟢 **Y es el control positivo de `T175` del pase
33** (el concedente como marcador de posición invalida la trazabilidad): aquí el marcador **sí** está
relleno, con entidad y año, y el test de `T175` lo distingue correctamente.

## Pase 35 (2026-12-07) — la capa fundacional de la etiqueta energética de producto: **47 repositorios brutos, 35 reales, techo de 5 ★ — y por primera vez en esta KB un plano regulatorio con oferta AMPLIA Y PLANA en vez de nula o concentrada**

> Todas las filas verificadas por **dos canales independientes**, nunca por `curl -sI` (que en este
> entorno devuelve 403 tanto para un repositorio real como para uno inventado, `T111`/`1073-R7`):
> **(1) existencia y metadatos** con `gh api -X GET search/repositories -f q='repo:owner/name'`;
> **(2) licencia leída BYTE A BYTE** desde `raw.githubusercontent.com` sobre la rama por defecto
> real, con **recuento de bytes Y `sha256`** porque el recuento solo es una clase, no una identidad
> (`T174`, `1075-R3`). 19 repositorios verificados así, **19/19 existentes**.

### El censo bruto y su depuración, declarada entera

`EPREL` → **47 repositorios**. No son 47: **12 son ruido, y las cuatro especies de ruido se declaran
porque tres de ellas son nuevas para esta KB.**

| Especie de ruido | N | Caso | Por qué contamina |
|---|---|---|---|
| **Namespace de una sola persona** | **8** | `silverstory/eprel-uppy`, `eprel-tus`, `eprel-ngx-infinite-scroll(er)`, `kubernetes-prometheus-eprel`, `kubernetes-monitor-eprel`, `eprel-kubernetes-dashboard`, `docker-angular-cli` | Un usuario (51 repos) usa `eprel-` como **prefijo de proyecto propio**, todo de 2018. **8 de 47 = 17 % del censo es el namespace de una persona** |
| **Subcadena** | 1 | `loctra/EPReleases` (628.657 KB) | `EPRel`easus — la cadena está dentro de otra palabra |
| **Homónimo corporativo** | 1 | `Miracleemmanuel762/EPREL` | *«EPREL Fashion Company LTD»* |
| **Mención como fuente entre muchas** | 2 | `kosmylo/milvus-setup`, `kosmylo/images-retrieval` | EPREL citado como una de varias fuentes de imágenes en un *pipeline* multimodal |

⇒ **35 repositorios reales.** Y lo que importa es su **forma**: **techo de 5 ★**, un solo repo por
encima de 1 ★, el resto a 0. Ningún repositorio del plano tiene tracción.

### Capa 1 — acceso a la API: la única capa del plano que está LICENCIADA DE VERDAD

| Repo | Licencia **leída por bytes** | Qué aporta | ★ | Creado | Push | Región |
|---|---|---|---|---|---|---|
| [marcmarine/energy-label](https://github.com/marcmarine/energy-label) | **MIT** (1.069 B `a3d3f8233615`) | **El techo del plano.** Genera la etiqueta UE **como SVG** a partir de datos EPREL, en Node y en navegador | **5** | 2025-03-21 | 2026-11-26 | EMEA (ES) |
| [marcmarine/eprel-api-proxy](https://github.com/marcmarine/eprel-api-proxy) | **MIT** (1.069 B `a3d3f8233615`) | Proxy con CORS para consumir la API EPREL desde el navegador | 0 | 2025-07-06 | 2026-10-26 | EMEA (ES) |
| [maschmann/eprel-public-api-client](https://github.com/maschmann/eprel-public-api-client) | **MIT** (1.059 B `79ee6c51f3cd`) | Implementación **PHP de la especificación de la API pública** | 0 | 2026-02-23 | 2026-03-03 | EMEA (DE) |
| [maschmann/eprel-public-api-bundle](https://github.com/maschmann/eprel-public-api-bundle) | ⚠️ **MIT con concedente SIN RELLENAR** (1.066 B `bf6b29b1decd`, *«Copyright (c) 2026 Your Name»*) | Bundle Symfony del cliente anterior | 0 | 2026-02-23 | 2026-02-24 | EMEA (DE) |
| [topten-dev/eprel-client](https://github.com/topten-dev/eprel-client) | **MIT** (1.067 B `d96f214c5764`) | Cliente JS/TS de la API EPREL | 0 | 2026-04-20 | 2026-04-20 | EMEA |
| [oisaev/eprel_collector](https://github.com/oisaev/eprel_collector) | **MIT** (1.072 B `3e9d8ce3989d`) | Recolector en Python, el más antiguo del plano | 1 | 2023-11-23 | 2023-12-13 | — |
| [Raveilen/EPREL_API_Handler-_dotnet](https://github.com/Raveilen/EPREL_API_Handler-_dotnet) | ⚠️ **ausente** | Manejador de la API en C# | 0 | — | 2025-12-16 | — |

🔴 **El hallazgo de licencias de esta capa, y es de trazabilidad, no de permisividad.**
`eprel-public-api-bundle` sirve un MIT **con el concedente sin rellenar: literalmente `Your Name`**.
La concesión es válida en forma y **no identifica a nadie**: no se puede saber quién concede, ni
pedir una excepción, ni demandar el incumplimiento. Es la **segunda forma** del defecto que `T175`
registró como *«el concedente como marcador de posición»* — allí era un `<` sin cerrar, aquí es la
cadena de ejemplo de la plantilla de GitHub. ⇒ **Se puede usar; no se puede atribuir.** Y cae justo
en el repositorio que dice implementar la especificación oficial.
⚠️ Dato menor pero recordable: `eprel-public-api-client` declara *«Copyright (c) 2024 asm»* en un
repositorio **creado en 2026-02-23**. El cuerpo de licencia se copió con su año; **el año de una
licencia no fecha el repositorio.**

### Capa 2 — generación de etiqueta y ficha, y la capa de comercio (la que NO está licenciada)

| Repo | Licencia **leída por bytes** | Qué aporta | ★ | Push | Región |
|---|---|---|---|---|---|
| [Facilo-es/labelfill](https://github.com/Facilo-es/labelfill) | ⚠️ **ausente** (7 variantes sondeadas) | **La única integración de comercio del plano**: plugin WooCommerce que rellena etiqueta y ficha desde EPREL con el número de registro | 0 | 2026-11-30 | EMEA (ES) |
| [Sschaefter/EPREL_Dataconverter](https://github.com/Sschaefter/EPREL_Dataconverter) | ⚠️ **ausente** (rama `master`) | **Lado del proveedor**: genera los **XML de alta** para la base de datos de la Comisión. 79.501 KB | 1 | 2025-03-18 | EMEA (DE) |
| [Darkshivers/EPREL-Conversion-tool](https://github.com/Darkshivers/EPREL-Conversion-tool) | ⚠️ **ausente** | Conversión para neumáticos | 0 | 2025-04-10 | — |
| [EEXNTISO/eprel-smartphone-explorer](https://github.com/EEXNTISO/eprel-smartphone-explorer) | **MIT** (1.065 B `79aa7dc10196`) | Explorador interactivo de la base de smartphones, bilingüe EN/FR | 0 | 2025-07-05 | EMEA (FR) |
| [danielgrosssavoy/eprel_smart_buy](https://github.com/danielgrosssavoy/eprel_smart_buy) | **MIT** (1.069 B, cuerpo propio) | Comparador de compra sobre datos EPREL | 0 | 2026-04-07 | — |
| [guilhermenunesfhp/teste_eprel](https://github.com/guilhermenunesfhp/teste_eprel) | **Apache-2.0** (**11.357 B** `c71d239df917`) | Prueba de acceso en Python | 0 | 2026-02-06 | LATAM (BR, autor) |

### Capa 3 — datos abiertos derivados: y aquí la licencia correcta **no** es una licencia de software

| Repo | Licencia **leída por bytes** | Qué publica | Push | Región |
|---|---|---|---|---|
| [Flozilla97/repairinfo-open-data](https://github.com/Flozilla97/repairinfo-open-data) | **CC-BY-4.0** (**18.657 B** `9ba9550ad484`) | Datos abiertos de reparabilidad y durabilidad desde EPREL + `data.gouv.fr` | 2026-11-30 | EMEA (FR) |
| [marwanlam1997-bit/eu-electricity-prices-efficient-appliances](https://github.com/marwanlam1997-bit/eu-electricity-prices-efficient-appliances) | **CC-BY-4.0** (**18.657 B** `9ba9550ad484`) | Precios domésticos de electricidad de los 27 (Eurostat) cruzados con los aparatos más eficientes, **actualizado mensualmente** | 2026-12-01 | EMEA |
| [farestt/consommation-lave-vaisselle-eprel](https://github.com/farestt/consommation-lave-vaisselle-eprel) | ⚠️ **ausente** (el README dice *«données ouvertes CC-BY»*) | Medianas de consumo de lavavajillas por clase energética, **7.988 modelos** | 2026-11-29 | EMEA (FR) |

🟢 **Constante de licencia nueva para esta KB, y es una identidad, no una clase: CC-BY-4.0 =
18.657 B / `9ba9550ad484`.** Los dos repositorios la sirven **byte-idéntica y hash-idéntica**, y son
de autores sin relación. Es el cuerpo canónico de Creative Commons.
★★ **Y obliga a completar una regla de la flota en vez de aplicarla mal.** El pase 31 de
`automotive-kb` estableció que **una licencia Creative Commons sobre un repositorio de CÓDIGO es un
defecto**, porque no concede patentes ni define «no comercial». **Aquí CC-BY-4.0 es la licencia
CORRECTA**, porque lo que estos dos repositorios distribuyen **son datos, no programas** (`.csv`
derivado de un registro público). ⇒ **El discriminador no es la licencia: es la CARGA del
repositorio.** CC sobre código = defecto; CC sobre datos = acierto. Una auditoría que sólo mire el
campo `license` se equivoca en las dos direcciones.

### Nota de método: **1.069 B resuelve a dos cuerpos distintos otra vez, y el hash idéntico es un dato útil**

Nueve cuerpos MIT leídos en esta pasada: **1.059 · 1.065 · 1.066 · 1.067 · 1.069 ×3 · 1.072 · 1.088 ×2 · 1.090 B**.
**`1.069 B` resuelve a DOS `sha256` distintos** (`a3d3f8233615` = Marc Mariné, `f66bda986c98` = Rene
Turcios) — **cuarta confirmación independiente de `T174`/`1075-R3`: el recuento de bytes es una
clase y sólo el hash es una identidad.** 🟢 **Pero la recíproca también informa y esta KB no lo había
dicho: `a3d3f8233615` aparece en DOS repositorios y los dos son del MISMO autor. Un hash de licencia
idéntico entre repositorios es evidencia de autoría o plantilla común, y eso es gratis.**
⚠️ Y los tres `*-watch` conceden en nombre de **«<nombre-del-repo> contributors»**: el concedente es
el proyecto, no una persona — tercera variante de identidad del concedente vista en una sola pasada.

## Pase 36 (2026-12-07) — la capa fundacional del acceso al dato de consumo: **el canal sancionado está correctamente licenciado y ARCHIVADO; el bypass está vivo y su tope es inusable — la capa tomable es el PARSER**

> Las dos mitades de este plano se miden por separado porque **se comportan al revés**:
> el **canal sancionado** (la API que la ley obliga) y el **bypass** (leer el puerto local del propio
> contador). Censo por `gh api search/repositories`, licencias leídas en bytes.

### El censo, y es la forma del hallazgo

| Censo (`in:name,description`) | Repos | Techo ★ | Licencia del techo |
|---|---|---|---|
| **Canal sancionado** | | | |
| `greenbutton` | 97 | 40 ★ | GPL-3.0 (y es un **scraper**, no un cliente) |
| `OpenESPI` | 27 | 38 ★ | Apache-2.0 (y es **documentación**) |
| `ESPI energy` | 14 | — | — |
| `consumer data right energy` | **5** | 5 ★ | MIT **archivado** |
| `cdr energy australia` | **1** | — | — |
| **Bypass (puerto local)** | | | |
| `dsmr` | **446** | **499 ★** | 🔴 **CC BY-NC 4.0** |
| `P1 smart meter` | **207** | 83 ★ | GPL-3.0 |
| `smart meter reader` | **138** | — | — |

🔴 **El bypass es 4,6× el canal sancionado en volumen (446 vs 97) y 12,5× en techo de estrellas
(499 ★ vs 40 ★).** Y `ndokter/dsmr_parser` **solo** (133 ★) supera a **toda la organización del
estándar sumada** (Green Button Alliance, 16 repos, **113 ★ en total**).

### Capa 1 — el canal sancionado: la organización del estándar, y está desmantelándose

`Green Button` es el nombre comercial de **NAESB REQ.21 ESPI**. Su implementación de referencia la
publica la propia Green Button Alliance. **Tres de sus cuatro repos Java núcleo están `archived:true`,
los tres con `pushed_at` el MISMO DÍA, 2025-07-01:**

| Repo | ★ | Forks | Licencia | Estado | `created_at` |
|---|---|---|---|---|---|
| [GreenButtonAlliance/OpenESPI-Common-java](https://github.com/GreenButtonAlliance/OpenESPI-Common-java) | 30 | **59** | Apache-2.0 | 🔴 **archivado** 2025-07-01 | 2013-11-11 |
| [GreenButtonAlliance/OpenESPI-DataCustodian-java](https://github.com/GreenButtonAlliance/OpenESPI-DataCustodian-java) | 18 | 37 | Apache-2.0 | 🔴 **archivado** 2025-07-01 | 2013-08-28 |
| [GreenButtonAlliance/OpenESPI-ThirdParty-java](https://github.com/GreenButtonAlliance/OpenESPI-ThirdParty-java) | 11 | 28 | Apache-2.0 | 🔴 **archivado** 2025-07-01 | 2013-08-20 |
| [GreenButtonAlliance/OpenESPI-GreenButton-Java](https://github.com/GreenButtonAlliance/OpenESPI-GreenButton-Java) | **4** | 2 | **Apache-2.0** — 11.357 B / `sha256 c71d239df917` | 🟢 **vivo, `pushed_at` 2026-12-07 (hoy)** | **2025-06-30** |
| [GreenButtonAlliance/OpenESPI-GreenButton-API-Documentation](https://github.com/GreenButtonAlliance/OpenESPI-GreenButton-API-Documentation) | 38 | 15 | Apache-2.0 | 🟢 vivo 2026-03-27 | 2013-08-22 |

★★★ **La secuencia de fechas es el hallazgo y es inequívoca: el sucesor se creó el 2025-06-30 y los
tres predecesores se archivaron el 2025-07-01 — UN DÍA DESPUÉS.** Es una consolidación deliberada,
no un abandono. **Pero 17 meses más tarde el sucesor tiene 4 ★ y 2 forks contra los 59 forks del
`Common` archivado.** ⇒ **La comunidad quedó en los repos muertos.** Quien tome `OpenESPI` hoy debe
tomar `OpenESPI-GreenButton-Java` (vivo, movido HOY) y **no** los tutoriales y forks, que apuntan
todos al árbol archivado.
🟢 **Lo tomable igualmente: Apache-2.0 en los cinco, con concesión de patentes. Es la capa mejor
licenciada del plano** — y es la que nadie usa.

### Capa 2 — el bypass: vivo, grande y con el tope cerrado por DOS razones nuevas

| Repo | ★ | Licencia **leída en bytes** | `pushed_at` | Usable por Globant |
|---|---|---|---|---|
| [dsmrreader/dsmr-reader](https://github.com/dsmrreader/dsmr-reader) | **499** | 🔴 **CC BY-NC 4.0** — 13.754 B / `sha256 603a3d10a306` | 2026-12-06 | ❌ **no comercial** |
| [UtilitechAS/amsreader-firmware](https://github.com/UtilitechAS/amsreader-firmware) | **473** | 🔴 **Fair Source License 0.9**, «Use Limitation: **5 users**» — 1.905 B / `sha256 3d1aa1d0fe46` | **2026-12-07** (hoy) | ❌ **tope de 5 usuarios** |
| [zuidwijk/dsmr](https://github.com/zuidwijk/dsmr) | 227 | **sin licencia** (10 sondas: 5 nombres × 2 ramas) | 2026-03-23 | ❌ |
| [matthijskooijman/arduino-dsmr](https://github.com/matthijskooijman/arduino-dsmr) | 145 | **sin licencia** (10 sondas) — y tiene **125 forks** | 2023-11-08 | ❌ 125 partes que no miraron |
| [ndokter/dsmr_parser](https://github.com/ndokter/dsmr_parser) | **133** | 🟢 **MIT** — 1.089 B / `sha256 30d74a38563c` | **2026-12-06** | ✅ **sí** |
| [mmakaay/dsmr-reader-for-esphome](https://github.com/mmakaay/dsmr-reader-for-esphome) | 83 | 🟢 MIT | 2024-09-24 | ✅ sí |
| [lvzon/dsmr-p1-parser](https://github.com/lvzon/dsmr-p1-parser) | 60 | 🟢 **Apache-2.0** — 11.357 B / `sha256 b40930bbcf80` | 2026-02-27 | ✅ **sí** — parser C/Ragel de **IEC 62056-21** |
| [nrocco/smeterd](https://github.com/nrocco/smeterd) | 32 | 🟢 MIT — 1.059 B / `sha256 701db7bea86e` | 2026-10-05 | ✅ sí |
| [svrooij/smartmeter2mqtt](https://github.com/svrooij/smartmeter2mqtt) | 31 | 🟢 MIT — 1.074 B / `sha256 7a87a4d246d6` | 2025-03-11 | ✅ sí |
| [mp3llll/iec-p1-esphome-3phase](https://github.com/mp3llll/iec-p1-esphome-3phase) | 31 | 🟢 MIT — 1.096 B / `sha256 65903ca40507` | 2026-10-31 | ✅ sí — contadores **IEC Kaifa trifásicos de Israel** |
| [ruudverheijden/node-p1-reader](https://github.com/ruudverheijden/node-p1-reader) | 29 | 🟢 MIT — 1.082 B / `sha256 bea13f4c8fa0` | 2024-03-22 | ✅ sí |

★★★ **LA REGLA DE COMPRA DE ESTE PLANO, Y ES NUEVA EN ESTA KB: en el bypass, tomar del MEDIO de la
distribución, nunca del tope.** Los dos primeros (972 ★ sumados, ambos movidos en las últimas 48 h)
son **productos de consumo** y por eso están licenciados **contra el comercio**. Del 133 ★ hacia abajo
son **parsers y bibliotecas** —artefactos sin producto alrededor, sin nada que monetizar— y **siete de
nueve son MIT o Apache-2.0**. La capa abierta no está donde están las estrellas.

### Capa 3 — clientes regionales del canal, permisivos y pequeños

| Repo | ★ | Licencia | Región | Qué es |
|---|---|---|---|---|
| [AeroXuk/GlowmarktApi](https://github.com/AeroXuk/GlowmarktApi) | 4 | **MIT** — 1.064 B / `sha256 8fa05551f870` | EMEA / UK | Cliente .NET de la API Glowmarkt: datos de contadores **SMETS/2** británicos |
| [NEXXTLAB/go-smarty-reader](https://github.com/NEXXTLAB/go-smarty-reader) | 11 | GPL-3.0 | EMEA / Luxemburgo | Acceso a datos del contador inteligente luxemburgués |
| [asciipip/greenbutton-python](https://github.com/asciipip/greenbutton-python) | 15 | `NOASSERTION` → **Apache-2.0 forma corta** — 642 B / `sha256 6eef22294446` + `NOTICE` | North America | Parser Python de ficheros ESPI. **30 forks sobre 15 ★** |
| [cew821/greenbutton](https://github.com/cew821/greenbutton) | 22 | MIT | North America | Parser Ruby de Green Button. Muerto desde 2017-10-19 |
| [ConsumerDataRight/mock-data-holder-energy](https://github.com/ConsumerDataRight/mock-data-holder-energy) | 5 | **MIT** — 1.081 B / `sha256 d234bcb10749`, **«Copyright (c) 2022 Commonwealth of Australia»** | APAC / Australia | 🔴 **archivado 2023-11-29.** Ver `T214`: el Estado australiano mantiene los de BANCA y abandonó el de ENERGÍA |

⚠️ `asciipip/greenbutton-python` sirve una **forma corta de Apache-2.0 de 642 B** —la cabecera por
referencia, no el texto completo de 11.357 B— más un fichero `NOTICE`. Es la forma **POINTS** de la
taxonomía: concede señalando. Hay que leer el `NOTICE` antes de redistribuir.

## 🧮 Pase 37 (2026-12-08) — la capa fundacional del deber declarativo: **el deber es un COCIENTE y sólo está abierta la mitad de abajo; 4.728 ★ permisivos miden la energía de TI y la de la INSTALACIÓN no la mide nadie**

> **La medición que decide el pase, y sólo se ve separando el cociente.**
> `PUE = energía total de la instalación / energía del equipamiento de TI`. **Son dos mediciones
> independientes, con dueños distintos, instrumentos distintos y licencias distintas.** Censadas
> juntas, el plano parece cubierto; censadas por separado, está abierto **sólo por abajo**.

### El censo, y es la forma del hallazgo

| Mitad | Qué mide | Quién la tiene hoy | Censo | Techo ★ | Licencia del techo |
|---|---|---|---|---|---|
| **Denominador** | energía del equipamiento de TI | el equipo de plataforma / SRE | 5 artefactos de referencia | **2.021 ★** | 🟢 Apache-2.0 |
| **Numerador** | energía total de la instalación (UPS, enfriadoras, pérdidas) | *facilities* / BMS, fuera de TI | **42** reales de 779 nominales | **372 ★** | 🔴 **sin fichero de licencia** |

⇒ **4.728 ★ permisivos abajo contra un líder de 372 ★ que no concede nada arriba.** **Un cociente no
se calcula con una mitad**: por eso la capa fundacional de este plano **no es software, es
instrumentación de obra** — y es la razón económica por la que los 11 repos del indicador son
notebooks de 0 ★ (ver `agents/top.md` de este pase).

### Capa 1 — el denominador: permisivo 5 de 5, vivo 5 de 5

| Repo | Licencia **leída por bytes** | Qué aporta al plano | ★ | Último push | Región |
|---|---|---|---|---|---|
| [hubblo-org/scaphandre](https://github.com/hubblo-org/scaphandre) | **Apache-2.0** (11.357 B `c71d239df917`) | Agente de metrología energética con exportador Prometheus: **la vía permisiva para series temporales de energía de TI** | 2.021 | 2026-07-19 | EMEA (FR) |
| [mlco2/codecarbon](https://github.com/mlco2/codecarbon) | **MIT** (1.135 B `6a2e9da66edc`, cinco titulares en dos líneas) | Energía y emisiones de cómputo, **con salida SCI** que ya distingue desconocido de 1 | 1.961 | **2026-12-07** | Global (Mila/BCG/Haverford) |
| [ml-energy/zeus](https://github.com/ml-energy/zeus) | **Apache-2.0** (11.357 B `c71d239df917`) | Medición y optimización de energía de cargas de IA en GPU | 393 | 2026-11-17 | North America (U. Michigan) |
| [powerapi-ng/powerapi](https://github.com/powerapi-ng/powerapi) | **BSD-3-Clause** (1.544 B `82d1c9e972c5`, INRIA + Univ. de Lille) | Marco para medidores de potencia definidos por software | 256 | 2026-12-04 | EMEA (FR) |
| [Helmholtz-AI-Energy/perun](https://github.com/Helmholtz-AI-Energy/perun) | **BSD-3-Clause** (1.527 B `323cb934a9e1`) | Medición de energía de aplicaciones Python/HPC | 97 | **2026-12-03** | EMEA (DE) |

🟢 **Es la capa mejor licenciada que esta KB ha medido en 37 pases: 5 de 5 permisivas, 0 copyleft,
0 ausencias, 0 `NOASSERTION`.** ⚠️ **Y ninguna de las cinco mide el numerador.** La `Receta 134` dice
qué poner al lado.

### Capa 2 — el numerador: el líder no concede nada, y el acrónimo es un señuelo del 95 %

| Repo | Licencia **leída por bytes** | Qué aporta | ★ | Último push | Región |
|---|---|---|---|---|---|
| [opendcim/openDCIM](https://github.com/opendcim/openDCIM) | 🔴 **NINGÚN FICHERO** sobre 27 rutas · la API dice `null` · **la descripción dice «GPL v3»** | Inventario de centro de datos: salas, racks, cabinas, alimentación | 372 | 2026-11-21 | North America |
| [danbyte-net/danbyte](https://github.com/danbyte-net/danbyte) | **Apache-2.0** (11.358 B `cfc7749b96f6`, **cuerpo canónico**) | IPAM/DCIM permisivo y pequeño: espacio IP + inventario físico + conexiones | 36 | **2026-12-07** | EMEA |

🔴 **`openDCIM`, probado por ausencia:** 17 nombres × 2 ramas (con variantes de caja en la extensión)
más `LICENSE.html`, `gpl.txt`, `gpl-3.0.txt`, `COPYING.GPL`, `docs/LICENSE`, `doc/LICENSE`,
`LICENSE-GPL`, `GPL`, `LICENSE.GPL3`, `license.html` = **27 rutas, todas 404**, con **control
`master/README.md` → 200** probando que el lector funciona. **La única concesión está en un campo de
descripción de GitHub.** ⇒ **forma nueva para la taxonomía: *licencia declarada en metadato, cero
bytes de texto*.** Es el inverso de la *licencia puntero* de `valhalla` (automotive-32): allí había
fichero y apuntaba a otro; aquí no hay fichero y apunta la prosa.

🔴 **El señuelo, medido:** `DCIM in:name,description` = **779**, pero
`"data center infrastructure management"` = **40** y `"data centre …"` = **2** ⇒ **42 reales = 5,4 %
de señal.** Los ocupantes: **`DCIM camera` 34** (`/DCIM/` es la carpeta obligatoria de toda cámara
digital por el estándar DCF) y **`DCIM imgui` 5** (`floooh/dcimgui`, 107 ★, MIT, Dear ImGui). ⚠️ **La
ortografía británica aporta 2 de los 42: omitir `centre` es un sesgo sistemático contra la región que
escribió la norma.**

### Capa 3 — el vertical que sí está vivo, y su límite es DIMENSIONAL, no de integración

| Repo | Licencia | Qué modela | ★ | Último push | Región |
|---|---|---|---|---|---|
| [netbox-community/netbox](https://github.com/netbox-community/netbox) | **Apache-2.0** | *Source of truth* de infraestructura: paneles y tomas de alimentación, racks, dispositivos, cableado | **22.050** | **2026-12-08** | Global |
| [nautobot/nautobot](https://github.com/nautobot/nautobot) | **Apache-2.0** | Fork de NetBox orientado a automatización, con plataforma de *jobs* | 1.659 | **2026-12-08** | Global |

🥇 **Medido en el modelo de datos, no inferido de la descripción.** `netbox/dcim/models/power.py`
(6.261 B) define `PowerPanel` y `PowerFeed` con los campos **`phase`, `voltage`, `amperage`,
`max_utilization` y `available_power`**. `max_utilization` lleva el `help_text` literal
*«Maximum permissible draw (percentage)»* y `available_power` es **`editable=False`** (derivado).
Y contando sobre `power.py`, `racks.py` y `device_components.py`:
**`kwh` = 0 · `energy` = 0 · `consumption` = 0 · metrología = 0** — los 4 aciertos de `meter` en
`device_components.py` son **las subcadenas de `diameter`**, atribuidos uno por uno (diámetro de
tubería del modelo de refrigeración).

⇒ ***!!! **EL VERTICAL PERMISIVO DE 22.050 ★ MODELA LA POTENCIA PERMISIBLE —VATIOS DE PLACA— Y EL
DEBER PIDE ENERGÍA MEDIDA —KILOVATIOS-HORA DE UN AÑO. EL HUECO NO ES UNA INTEGRACIÓN QUE FALTA: ES
UNA DIMENSIÓN QUE FALTA, W CONTRA Wh. Un `PUE` no se puede derivar del modelo de NetBox ni con todos
sus datos correctos, porque la magnitud no está.*** !!!*** 🟢 **Es la mejor noticia comercial del
pase**: el *source of truth* del activo ya está puesto, es Apache-2.0 y se mueve hoy; lo que falta
es la capa de series temporales **al lado**, no en lugar de él (`Receta 134`).

⚠️ **Límite declarado:** se leyeron tres ficheros del modelo de datos de NetBox, no el esquema
completo ni sus *plugins*. Existe un ecosistema de *plugins* de NetBox sin censar, y es posible que
alguno aporte la dimensión que falta: **no se midió.**

## ⏱ Pase 38 (2026-12-08) — la capa fundacional del *ride-through*: **el deber vive en una matriz 2×2 (lado del contador × dominio temporal) y la oferta abierta llena TRES celdas; el deber nuevo cae en la cuarta, que vale 1**

**Plano:** el comportamiento eléctrico de la gran carga computacional ante una perturbación
(*ride-through*). El pase 37 midió que un KPI con forma de **cociente** hay que censarlo término a
término. Este pase extiende el método a los deberes de **conducta**: hay que censarlos en **dos
ejes**.

### El sustrato, censado en dos ejes — añadido `pase 38`

| | **Milisegundos** (tensión / física) | **Minutos–horas** (precio / mercado) |
|---|---|---|
| **Lado de la CARGA** | 🔴 **1** (`"large load" ride-through`) | 🟢 **741** (`"demand response"` 589 + `"OpenADR"` 152) |
| **Lado del GENERADOR** | 🟢 **448** (`"grid forming"` 314 + `"transient stability"` 114 + `"IEEE 1547"` 20) | 🟢 poblado (fuera de plano) |

Censos exactos del eje vacío: `"large load" ride-through` **1**,
`"large load interconnection"` **2**, `"flexible connection agreement"` **1**, `"IEEE 2800"` **0**,
`"NOGRR 282"` **0**, `"RM26-4"` **0**, `"Project 2026-03" NERC` **0**, `"GB 38755"` **0**,
`"grid code" compliance` **6**, `"data center" curtailment` **7**, `"computational load"` **75**.
Del eje poblado: `"grid forming"` **314**, `"transient stability"` **114**,
`"phasor measurement"` **89**, `LVRT` **40**, `"electromagnetic transient"` **39**,
`"fault ride through"` **12**, `"low voltage ride through"` **4**.

⇒ ***!!! **LA FÍSICA DEL DEBER ESTÁ RESUELTA EN ABIERTO, PERO PARA EL GENERADOR; Y EL LADO DE LA
CARGA ESTÁ RESUELTO EN ABIERTO, PERO PARA EL PRECIO. Las 741 piezas de respuesta de la demanda no
son el 50 % del trabajo de este deber: son **0 %**, porque operan en otra constante de tiempo.
La palabra «flexibilidad» es la que hace creer lo contrario, y es la palabra que usan los dos
mundos.*** !!!*** 📌 **Método transferible a las doce industrias: ante un deber de CONDUCTA,
pregunta (a) a qué LADO de la frontera regulada obliga y (b) en qué CONSTANTE DE TIEMPO se verifica.
Son independientes, dan cuatro celdas, y la oferta abierta suele llenar tres — por lo que un censo
de un solo eje da «cubierto» en tres de cada cuatro planos en que está vacío.**

### Las piezas fundacionales reales: **9 filas**, todas verificadas

| Pieza | Repo | Licencia (medida) | ★ | Capa | Sirve al deber? |
|---|---|---|---|---|---|
| **PowerSimulationsDynamics.jl** | [Sienna-Platform/PowerSimulationsDynamics.jl](https://github.com/Sienna-Platform/PowerSimulationsDynamics.jl) | **BSD-3-Clause** (1.589 B `c379eea612a3`) | 225 | Transitorios | 🥇 **SÍ, y es permisiva** — el mejor punto de partida del plano |
| **Dynawo** | [dynawo/dynawo](https://github.com/dynawo/dynawo) | **MPL-2.0** (`LICENSE.txt`) | 114 | Transitorios | 🥇 **SÍ**, permisiva débil; push **durante este pase** |
| **ANDES** | [CURENT/andes](https://github.com/CURENT/andes) | 🔴 **GPL-3.0-or-later** (35.915 B `1c5876998026`), etiquetada `NOASSERTION` | 398 | Transitorios | ⚠️ **SÍ técnicamente, NO comercialmente** |
| **HELICS** | [GMLC-TDC/HELICS](https://github.com/GMLC-TDC/HELICS) | **BSD-3-Clause** (1.605 B `ec449d4ce635`) | 182 | Co-simulación | 🟢 **Sí como pegamento**: une el modelo de red con el del centro de datos |
| **PowerSimulations.jl** | [Sienna-Platform/PowerSimulations.jl](https://github.com/Sienna-Platform/PowerSimulations.jl) | **BSD-3-Clause** | 320 | Operación | 🟢 Sí, para el estudio previo (no para el transitorio) |
| **pandapower** | [e2nIEE/pandapower](https://github.com/e2nIEE/pandapower) | **BSD-3-Clause** (1.702 B `115ae3808a95`), etiquetada `NOASSERTION` | 1.342 | Régimen permanente | ❌ **No**: no tiene dominio del tiempo |
| **PyPSA** | [PyPSA/PyPSA](https://github.com/PyPSA/PyPSA) | **MIT** (1.080 B `25c9ed965716`) | **2.276** | Expansión de capacidad | ❌ **No**: otra pregunta, otro horizonte |
| **OpenDSSDirect.py** | [dss-extensions/OpenDSSDirect.py](https://github.com/dss-extensions/OpenDSSDirect.py) | BSD de laboratorio (2.442 B `1c188c344bb3`), etiquetada `NOASSERTION` | 119 | Distribución | ❌ **No** para este deber; y **push de 2026-02-26**, el más rancio |
| **OpenSTEF** | [OpenSTEF/openstef](https://github.com/OpenSTEF/openstef) | **MPL-2.0** | 187 | Previsión corto plazo | ❌ **No**: previsión, no transitorio |

🔴 **Tres de las nueve reportan `NOASSERTION` y las tres son distintas por dentro** (BSD-3
completa, GPL-3 vírica y una variante BSD de laboratorio). **La metrología completa, con bytes y
hashes, está en `repos/trending.md`.** 📌 **Regla barata que sale de aquí: `NOASSERTION` con
fichero de licencia de más de 5 kB es casi siempre copyleft embebido; las permisivas caben en 1-2 kB.
El TAMAÑO del fichero clasifica, y cuesta una sola petición.**

### 🔵 El sustrato de este plano es viejo, y eso es la buena noticia comercial

A diferencia de los pases 33-37, donde la capa fundacional **no existía**, aquí existe, es **anterior
al deber** y está **bien licenciada en 6 de 9**. **El hueco no es un motor que falte: es el
ACOPLAMIENTO que falta** — nadie ha conectado el modelo del centro de datos (sus ajustes de
protección, su electrónica de potencia, su UPS) con el modelo de la red que lo contiene. **HELICS
existe exactamente para ese acoplamiento y es BSD-3.** ⇒ **El entregable es una integración, no una
investigación** (`Receta 139`, `Receta 140`).

⚠️ **Límite declarado:** de las nueve piezas leí el **fichero de licencia** y el metadato de
repositorio; **no leí el código de ninguna** salvo el `pyproject.toml` y el `README.md` de PowerMCP.
**No afirmo nada sobre la calidad numérica de ningún motor de transitorios**, y en particular **no
verifiqué que PowerSimulationsDynamics.jl o Dynawo modelen la electrónica de un centro de datos**:
afirmo que están en el dominio del tiempo correcto y en una licencia usable.

## ⚖️ Pase 39 (2026-12-08) — la capa fundacional de la metrología legal del contador: **el tier abierto existe en UNA jurisdicción y UN caso de uso; el deber universal del contador son CINCO CEROS, y el modelo de datos NORTEAMERICANO tiene DOS repos en todo GitHub**

**El censo que define la capa.** `search/repositories`, cada término por separado:

| Término | Repos | Qué mide |
|---|---|---|
| `"OIML R46"` | **0** | la recomendación internacional del contador de energía activa |
| `"OIML R 46"` | **0** | (misma, con el espacio canónico — **también cero**) |
| `WELMEC` | **0** | 🥇🥇 **la guía de software de cumplimiento europea** |
| `"C12.46"` | **0** | la norma norteamericana de ensayo de tipo en redacción |
| `"MID 2014/32"` | **0** | la directiva europea de instrumentos de medida |
| `"smart meter" "type approval"` | **0** | aprobación de modelo de contador inteligente |
| `Eichrecht` | **14** | 🟢 la ley de metrología **alemana** aplicada a recarga de VE |
| `OCMF` | **33** | 🟢 el formato de medida **firmada** que la satisface |
| `"Open Charge Metering Format"` | **9** | (el mismo, escrito largo) |
| `DLMS` | **1.248** | el protocolo de contador europeo-indio |
| `COSEM` | **244** | su modelo de objetos |
| `IEC 62056` | **76** | su número de norma |
| `C12.19` | **2** | 🔴 **el modelo de datos del contador NORTEAMERICANO** |
| `IS 15959` | **2** | el perfil DLMS **indio** |

⇒ ***!!! **§179 — EL TIER ABIERTO NO SIGUE AL FORMATO NI AL PERMISO: SIGUE A QUIÉN TIENE EL DERECHO
DE VERIFICAR. El *Eichrecht* alemán le da al CLIENTE FINAL el derecho de comprobar por su cuenta la
medida que le facturan; para ejercerlo el verificador tiene que ser DISTRIBUIBLE, y de ahí salen 33
repos y cuatro reimplementaciones permisivas. La MID y la OIML R 46 reservan la evaluación de
conformidad a un ORGANISMO NOTIFICADO; no hay nada que distribuir, y de ahí salen CINCO CEROS. Mismo
continente, misma década, mismo tipo de artefacto —un fichero—, oferta opuesta.*** !!!
🔵 **Esto CORRIGE el §174 de automotive-p1078**, que decía «pregunta primero si el artefacto de
cumplimiento es un fichero». **Aquí los dos son ficheros** y la oferta es 33 contra 0. La variable
que manda es **el derecho de verificación**, no el formato ni el permiso. 📌 **Pregunta de compra de
una línea: ¿el deber le da a un TERCERO el derecho de comprobar el número? Si sí, habrá tier abierto
y el trabajo es INTEGRACIÓN. Si la comprobación está reservada a un organismo, no lo habrá y el
trabajo es CONSTRUCCIÓN.**

### 🥇 La capa, por escalones, y el gradiente de licencia tiene CUATRO

Todas las licencias **leídas en bytes** por `curl -s -o FICHERO -w '%{http_code}'` contra
`raw.githubusercontent.com`, o tomadas del campo SPDX de `search/repositories` cuando se indica.
**Las 22 URLs de esta sección se re-resolvieron por EXIT CODE de `git ls-remote`: 22 vivas.**

| Escalón | Repo | Licencia | ★ | Push | Papel |
|---|---|---|---|---|---|
| **Especificación normativa** | [SAFE-eV/OCMF-Open-Charge-Metering-Format](https://github.com/SAFE-eV/OCMF-Open-Charge-Metering-Format) | 🔴 **SIN LICENCIA** | **33** | 2026-10-15 | 🥇 El formato de medida firmada, publicado por la **S.A.F.E. e.V.** — **el repo más estrellado del plano y no tiene licencia** |
| **Implementación CERTIFICADA (DE)** | [OpenChargingCloud/ChargyDesktopApp](https://github.com/OpenChargingCloud/ChargyDesktopApp) | **AGPL-3.0** | 11 | 2026-12-05 | *Chargy*, la software de transparencia **certificada en Alemania** (ya anclada en el pase 31) |
| | [OpenChargingCloud/ChargyCore.TS](https://github.com/OpenChargingCloud/ChargyCore.TS) | **AGPL-3.0** | 2 | 2026-12-05 | Núcleo compartido entre escritorio, web y móvil |
| **Reimplementación limpia** | [road-labs/ocmf-js](https://github.com/road-labs/ocmf-js) | 🟢 **MIT** | 3 | 2026-11-13 | OCMF en TypeScript/JavaScript |
| | [BSVKey/ocmf-kit](https://github.com/BSVKey/ocmf-kit) | 🟢 **Apache-2.0** | 1 | 2026-10-29 | **Genera y comprueba** lecturas firmadas OCMF, con simulador |
| | [hupe1980/ocmf](https://github.com/hupe1980/ocmf) | 🟢 **Apache-2.0** | 0 | 2026-11-20 | 🥇 *«read without disturbing the bytes its signature covers»* — **la frase que define el problema entero de este plano** |
| | [Namoshek/OpenChargeMeteringFormat](https://github.com/Namoshek/OpenChargeMeteringFormat) | 🟢 **MIT** | 5 | 2025-01-20 | OCMF en .NET |
| | [ChargePi/ocmf-go](https://github.com/ChargePi/ocmf-go) | 🔴 **SIN LICENCIA** | 3 | 2026-07-20 | OCMF en Go |
| **Ensayo de conformidad (NA)** | [epri-dev/c12test](https://github.com/epri-dev/c12test) | 🥇 **BSD-3-Clause + MIT** (el SPDX dice `NOASSERTION` — **ver abajo**) | **12** | ⚠️ **2021-08-25** | 🥇🥇🥇 **El único artefacto de ENSAYO DEL DEBER con licencia usable: prueba la conformidad de contadores con ANSI C12.18/C12.19/C12.21/C12.22.** De **EPRI** |
| **Motor de protocolo (de facto)** | [Gurux/GuruxDLMS.c](https://github.com/Gurux/GuruxDLMS.c) | 🟡 **GPL-2.0** | **139** | 2026-12-04 | DLMS en C |
| | [Gurux/Gurux.DLMS.Python](https://github.com/Gurux/Gurux.DLMS.Python) | 🟡 **GPL-2.0** | **125** | 2026-11-19 | DLMS en Python |
| | [Gurux/gurux.dlms.java](https://github.com/Gurux/gurux.dlms.java) | 🟡 **GPL-2.0** | 99 | 2026-10-13 | DLMS en Java |
| | [Gurux/Gurux.DLMS.Net](https://github.com/Gurux/Gurux.DLMS.Net) | 🟡 **GPL-2.0** | 83 | 2026-12-07 | DLMS en C# |
| **Protocolo permisivo** | [cB-Sigma/dlms](https://github.com/cB-Sigma/dlms) | 🟢 **Apache-2.0** | 0 | 2026-10-11 | 🥇 DLMS/COSEM en Go puro: HDLC, *gateway*, **suites de seguridad 0-2**, firma general, OBIS y **IS 15959 de la India** |
| | [cB-Sigma/dlms-sim](https://github.com/cB-Sigma/dlms-sim) | 🟢 **Apache-2.0** | 0 | 2026-10-11 | 🥇 **Contadores DLMS SIMULADOS con perfiles IS 15959** + concentrador — el banco de pruebas que el plano necesita |
| | [hupe1980/dlms-cosem-kit](https://github.com/hupe1980/dlms-cosem-kit) | 🟢 **MIT o Apache-2.0** | 0 | 2026-11-30 | DLMS/COSEM en **un crate de Rust**, *sans-I/O*, `no_std`, cliente **y servidor** |
| | [desitn/opendlms](https://github.com/desitn/opendlms) | 🟢 **MIT** | 1 | 2025-02-13 | Cliente/servidor DLMS en C |
| | [f0rw4rd/pydlms](https://github.com/f0rw4rd/pydlms) | 🟡 **GPL-3.0 o comercial** (SPDX: `NOASSERTION`) | 0 | 2026-12-07 | Cliente DLMS en Python, **doble licencia** |
| **Lectura / adquisición** | [volkszaehler/volkszaehler.org](https://github.com/volkszaehler/volkszaehler.org) | 🟡 **GPL-3.0** | **234** | 2026-11-22 | Registro de contador con foco en **privacidad** |
| | [latonita/esphome-dlms-cosem](https://github.com/latonita/esphome-dlms-cosem) | (no medida en este pase) | — | — | Componente ESPHome para leer por RS-485 / puerto óptico |

**Son 20 filas reales de 19 repos distintos vivos.** El mínimo del encargo son 5; están cubiertos
con holgura **en la capa de protocolo**, y deliberadamente **no** inflé la capa del deber, que es
donde están los ceros.

### 🥇🥇🥇 El `NOASSERTION` de `epri-dev/c12test` no es información que falte: son DOS LICENCIAS PERMISIVAS EN EL MISMO FICHERO

El `LICENSE` de `epri-dev/c12test` son **2.618 B / `8c810e16a8fc`** (leído, `http=200`) y contiene
**dos licencias concatenadas**, descompuestas al byte:

| Tramo | Contenido | Bytes | sha256(12) |
|---|---|---|---|
| 1 | **BSD 3-Clause License** — `Copyright (c) 2021, EPRI` | **1.506** | `8ef164c956ba` |
| 2 | marcador literal `*** MeteringSDK license\n` | **24** | — |
| 3 | **The MIT License (MIT)** — `Copyright (c) 2016-2017 Elster Solutions` | **1.088** | `2216e8ad884d` |
| | **suma comprobada** 1.506 + 24 + 1.088 | **2.618** ✓ | `8c810e16a8fc` |

⇒ ***!!! **QUINTO MODO DE `NOASSERTION`, y su error va en DIRECCIÓN CONTRARIA a los cuatro del pase
38: aquí la etiqueta no oculta un riesgo, OCULTA EL MEJOR RESULTADO POSIBLE —doble permisiva—, y una
de las dos licencias es la de un FABRICANTE DE CONTADORES (Elster Solutions, hoy parte de Honeywell)
que publicó su SDK de *metering* bajo MIT y dejó que EPRI lo vendorizara. §181 — UN `LICENSE` QUE ES
UN MANIFIESTO (una licencia por componente vendorizado) ES INEMPAREJABLE POR DISEÑO. ANTES DE TRATAR
UN `NOASSERTION` COMO RIESGO, CUENTA CUÁNTAS LICENCIAS HAY DENTRO DEL FICHERO.*** !!!

⚠️ **Y el aviso que va con el hallazgo: `push` = 2021-08-25.** La única herramienta de ensayo del
deber con licencia usable está **congelada desde hace cinco años**, y la norma que prueba
(**C12.1**) es justo la que **C12.46** viene a sustituir a finales de 2027. **Permisivo no es
mantenido, y mantenido no es vigente.**

### 🔴 La asimetría regional de la capa, y va EN CONTRA de North America

`DLMS` **1.248** + `COSEM` **244** + `IEC 62056` **76** frente a `C12.19` **2**. Los **dos** repos de
`C12.19` en todo GitHub son `epri-dev/c12test` (12★, congelado en 2021) y un generador de datos
sintéticos de 1★. ⇒ ***!!! **EL MODELO DE DATOS DEL CONTADOR NORTEAMERICANO TIENE TRES ÓRDENES DE
MAGNITUD MENOS DE OFERTA ABIERTA QUE EL EUROPEO-INDIO. Para un encargo de North America esto
invierte el supuesto habitual: la región de mayor presupuesto es la DESATENDIDA en software abierto,
y el arranque de un proyecto allí no puede partir de un fork porque no hay de qué forkear.*** !!!
🟢 **Y el contraste es aún más neto por el lado indio:** los **2** repos de `IS 15959` son **los dos
de `cB-Sigma`, los dos Apache-2.0** — la India tiene perfil nacional con implementación permisiva y
banco de simulación; North America no tiene equivalente de ninguna de las dos cosas.

### 🔴 `arabine/opendlms` NO ESTÁ EN GITHUB, y un resultado de búsqueda lo ofrecía como hallazgo MIT

`git ls-remote` **exit=128** —idéntico a mis **dos controles inventados**— **y** `repo:` devuelve
**422**. Por la regla heredada de identidad (automotive-p1078, cuarta vía): **los dos canales
CONCUERDAN en la ausencia** ⇒ no está en GitHub, que no es lo mismo que «no existe».
⚠️⚠️ **Un resultado de búsqueda web lo describía con licencia y lenguaje («MIT, cliente C++ y
servidor C, núcleo en C puro»): era la descripción de un repo que ya no se resuelve. NO está en
ninguna tabla de este pase.** 🟢 Su homónimo **`desitn/opendlms` sí vive** (MIT, 1★) y es el que
escribí. 📌 **Un 404 no es un hallazgo, y una descripción detallada no prueba existencia.**

## 🔋 Pase 40 (2026-12-08) — la capa fundacional del pasaporte digital de la batería: **el plano tiene un GRADIENTE DE LICENCIA DE TRES PISOS —especificación CC-BY, carril Apache-2.0/MIT, modelo de datos NADA— y es el único plano de esta KB donde los repos que hay que EJECUTAR tienen más forks que estrellas**

Todas las filas medidas por mí contra la GitHub REST API (`search/repositories`, campos
`license.spdx_id`, `stargazers_count`, `forks_count`, `pushed_at`, `archived`) el **2026-12-08**, y
toda URL re-resuelta por **exit code de `git ls-remote`** (39 vivas, 0 muertas, 2 controles
inventados a exit=128).

### Piso 1 — La ESPECIFICACIÓN: toda CC-BY, y la pieza fundacional es CC BY-**ND**

| Repo | Lic. | ★ | forks | push | Qué especifica |
|---|---|---|---|---|---|
| [`admin-shell-io/aas-specs-metamodel`](https://github.com/admin-shell-io/aas-specs-metamodel) | CC-BY-4.0 | 78 | 37 | 2026-12-01 | El metamodelo del *Asset Administration Shell* — el portador sobre el que se define el DPP |
| [`admin-shell-io/aas-specs-api`](https://github.com/admin-shell-io/aas-specs-api) | CC-BY-4.0 | 27 | 16 | 2026-12-02 | La API del AAS |
| [`admin-shell-io/aas-specs-security`](https://github.com/admin-shell-io/aas-specs-security) | CC-BY-4.0 | 4 | 6 | 2026-12-01 | El modelo de seguridad — **el piso que el acto delegado ausente necesitaría** |
| [`admin-shell-io/aas-specs-iec61360`](https://github.com/admin-shell-io/aas-specs-iec61360) | CC-BY-4.0 | 2 | 2 | 2026-12-01 | Tipos de datos IEC 61360 |
| [`admin-shell-io/aas-specs-aasx`](https://github.com/admin-shell-io/aas-specs-aasx) | CC-BY-4.0 | 4 | 1 | 2026-07-21 | El formato de paquete `.aasx` |
| [`admin-shell-io/aas-specs-measurement-units`](https://github.com/admin-shell-io/aas-specs-measurement-units) | CC-BY-4.0 | 1 | 2 | 2026-07-21 | Unidades de medida |
| [`admin-shell-io/aas-specs-antora-ui`](https://github.com/admin-shell-io/aas-specs-antora-ui) | **MPL-2.0** | 0 | 2 | 2026-06-26 | Sólo la UI de publicación de las especificaciones |

🔴🔴 **Y el documento NORMATIVO del que todo esto desciende es CC BY-ND 3.0 DE —NO DERIVATIVES.** Lo
dice el propio fichero de licencia de `aasx-package-explorer`, leído en bytes por mí: *«The
implementation uses the concepts of the document "Details of the Asset Administration Shell"
published on www.plattform-i40.de which is licensed under Creative Commons CC BY-ND 3.0 DE.»*
⇒ ***!!! **§185 — EN ESTE PLANO LA ESPECIFICACIÓN Y EL CÓDIGO ESTÁN EN FAMILIAS DE LICENCIA
INCOMPATIBLES POR DISEÑO. El código es Apache-2.0/MIT (derivable, con patente); la especificación es
CC-BY-4.0 (derivable, SIN patente); y el documento raíz es CC BY-**ND** (NO derivable). Antes de
presupuestar una implementación de pasaporte hay que preguntar DE QUÉ PISO se va a derivar, porque el
de abajo prohíbe derivar.*** !!!
🔵 **Misma familia que el `GREET` CC BY-NC de automotive-p34 y que el CC BY-NC de 499 ★ del pase 36 de
esta KB: el cómputo o el texto normativo licenciado CONTRA su reutilización. Tercera vez en la flota,
y la primera con `ND` en vez de `NC`.** ⚠️ **El `ND` es ATRIBUIDO: lo leí citado dentro del
`LICENSE.txt` de un tercero, no en `plattform-i40.de` (HTTP 000).**

### Piso 2 — El CARRIL: Apache-2.0 y MIT, vivo, y **el único sitio del plano donde forks > estrellas**

| Repo | Lic. | ★ | forks | **forks/★** | push | archivado | Papel |
|---|---|---|---|---|---|---|---|
| [`eclipse-tractusx/sldt-digital-twin-registry`](https://github.com/eclipse-tractusx/sldt-digital-twin-registry) | Apache-2.0 | 19 | 42 | **2,21** | 2026-09-01 | no | El registro de gemelos: **dónde se busca el pasaporte de un número de serie** |
| [`eclipse-tractusx/sldt-semantic-hub`](https://github.com/eclipse-tractusx/sldt-semantic-hub) | Apache-2.0 | 8 | 18 | **2,25** | 2026-11-08 | 🔴 **sí** | El hub de modelos semánticos |
| [`eclipse-tractusx/industry-core-hub`](https://github.com/eclipse-tractusx/industry-core-hub) | Apache-2.0 | 26 | 37 | **1,42** | **2026-12-07** | no | 🥇 **El sucesor OFICIAL** de la app de referencia del pasaporte |
| [`eclipse-tractusx/tractusx-edc`](https://github.com/eclipse-tractusx/tractusx-edc) | Apache-2.0 | 96 | 113 | **1,18** | **2026-12-07** | no | El conector del *dataspace* con los perfiles de Catena-X |
| [`eclipse-basyx/basyx-java-server-sdk`](https://github.com/eclipse-basyx/basyx-java-server-sdk) | MIT | 85 | 77 | 0,91 | 2026-12-07 | no | Servidor AAS en Java |
| [`eclipse-edc/Connector`](https://github.com/eclipse-edc/Connector) | Apache-2.0 | 434 | 302 | 0,70 | 2026-12-07 | no | El conector EDC genérico (plano de datos y de control) |
| [`eclipse-basyx/basyx-python-sdk`](https://github.com/eclipse-basyx/basyx-python-sdk) | MIT | 108 | 67 | 0,62 | 2026-12-03 | no | SDK AAS en Python |
| [`eclipse-tractusx/digital-product-pass`](https://github.com/eclipse-tractusx/digital-product-pass) | Apache-2.0 | 50 | 32 | 0,64 | 2025-09-18 | 🔴 **sí** | 🔴 **La implementación de REFERENCIA del pasaporte de batería — ARCHIVADA** |
| [`admin-shell-io/aasx-package-explorer`](https://github.com/admin-shell-io/aasx-package-explorer) | `NOASSERTION` → **Apache-2.0** | 139 | 66 | 0,47 | 2024-04-16 | 🔴 **sí** | Visor/editor AAS; licencia resuelta leyendo bytes (ver abajo) |

🔴🔴 **LA IMPLEMENTACIÓN DE REFERENCIA DEL PASAPORTE DE BATERÍA ESTÁ ARCHIVADA, Y LLEVA ARCHIVADA
DESDE ANTES DE QUE EL DEBER TUVIERA UN AÑO POR DELANTE.** `eclipse-tractusx/digital-product-pass`
—*«the reference implementation of the EcoPass KIT»*, Apache-2.0, 50 ★— tiene `archived=true` y su
último push es del **2025-09-18**. El sucesor que su propio README señala,
`eclipse-tractusx/industry-core-hub`, tiene **26 ★** y se empujó **ayer**.
📌 **Segunda vez en esta KB que el canal correctamente licenciado del deber está ARCHIVADO mientras
el deber sigue vivo** (el pase 36 lo midió para el acceso al dato de consumo). **Es un patrón, no una
casualidad: el consorcio archiva la app de demostración y mueve el esfuerzo al sustrato, y el
catálogo de GitHub hace que eso se lea como abandono.**

🥇🥇🥇 **EL INSTRUMENTO NUEVO DE ESTE PASE, Y ES EL QUE ESTA KB LLEVABA 39 PASES NECESITANDO.** Cada
pase de esta KB ha repetido que «las estrellas engañan en planos regulados». **El fork no engaña, y
aquí separa limpio:**

- **Repos que una empresa tiene que EJECUTAR EN CASA para servir un pasaporte** (registro de
  gemelos, hub semántico, *industry core hub*, conector Tractus-X, más
  `eclipse-tractusx/eclipse-tractusx.github.io` con **48 ★ / 133 forks = 2,77**): **cinco de cinco
  con forks/★ > 1,0.**
- **TODO LO DEMÁS del plano está por debajo de 1,0.** El siguiente más alto es
  `basyx-java-server-sdk` (0,91), luego el conector EDC genérico (0,70).
- **La capa agéntica entera: 16 artefactos, DOS forks en total.**
- **La capa científica tiene forks absolutos sanos y ratio baja** (PyBaMM 0,49; `beep` 0,43;
  `cellpy` 0,39; `BatteryML` 0,26): se **depende** de ella por gestor de paquetes, no se forkea.

⇒ ***!!! **§186 — EN UN PLANO REGULADO, `forks > estrellas` IDENTIFICA EL SOFTWARE QUE ALGUIEN ESTÁ
OBLIGADO A OPERAR DENTRO DE SU PROPIA CASA; LAS ESTRELLAS SÓLO IDENTIFICAN LO QUE SE MIRA. Mide el
cociente antes de elegir el sustrato.*** !!! ⚠️⚠️ **ESTO ES UNA HIPÓTESIS CON n=21 EN UN SOLO PLANO,
NO UNA LEY.** La publico con los números exactos para que sea **falsable en una tarde** en cualquier
otra KB de la flota, y la nomino para eso en `intel/market.md`. **El contraejemplo que ya tengo
dentro: `eclipse-edc/Connector` está a 0,70 y es, sin discusión, software que se ejecuta en casa —
porque también lo mira mucha gente que no lo despliega. El cociente detecta el despliegue
OBLIGATORIO sólo cuando la audiencia curiosa es pequeña.**

### Piso 3 — El MODELO DE DATOS: el artefacto más estrellado del plano, y no tiene licencia ninguna

| Repo | Lic. API | ★ | forks | push | Estado real |
|---|---|---|---|---|---|
| [`batterypass/BatteryPassDataModel`](https://github.com/batterypass/BatteryPassDataModel) | **`null`** | **71** | 20 | 2026-09-14 | 🔴 **Proyecto CONCLUIDO en abril de 2025. Sin fichero de licencia. CC-BY-4.0 declarada SÓLO en prosa del README. El modelo vivo se mudó FUERA de GitHub.** |
| [`energywebfoundation/battery-passport-vc-schema`](https://github.com/energywebfoundation/battery-passport-vc-schema) | **GPL-3.0** | 1 | 1 | 2026-07-21 | Esquema de credencial verificable del pasaporte, **bajo copyleft vírico — para un ESQUEMA** |

Es el **modelo de datos de referencia del pasaporte**, basado en **DIN DKE SPEC 99100:2025-02
«Requirements for data attributes of the battery passport»** y alineado con 2023/1542 y la ESPR.
**71 ★ lo hacen el artefacto más estrellado del plano** y **no concede absolutamente nada**: probé
`LICENSE`, `LICENSE.md`, `LICENSE.txt`, `License`, `LICENCE`, `license.txt`, `COPYING`, `NOTICE`,
`COPYRIGHT`, `LICENSE_non-code`, `legal/LICENSE` y `docs/LICENSE` en `main` — **los doce dieron 404**.
El README dice *«made available under Creative Commons Attribution 4.0»* y enlaza, como si fuera «el
fichero LICENSE», **al legalcode de creativecommons.org**. Ver `repos/trending.md` de este pase: es
una **causa de licencia ausente distinta de las siete causas de `NOASSERTION`** que catalogó el
pase 39.

### Piso 4 — El CÓMPUTO del Anexo VII: permisivo, sano… y no implementa el deber

| Repo | Lic. | ★ | forks | push | archivado | Qué hace |
|---|---|---|---|---|---|---|
| [`pybamm-team/PyBaMM`](https://github.com/pybamm-team/PyBaMM) | BSD-3-Clause | **1.756** | 857 | **2026-12-08** | no | Modelos físicos de batería. **El repo más grande y más vivo de todo el plano** |
| [`microsoft/BatteryML`](https://github.com/microsoft/BatteryML) | MIT | 790 | 202 | 2024-12-18 | 🔴 **sí** | ML de degradación de batería — **archivado hace dos años** |
| [`TRI-AMDD/beep`](https://github.com/TRI-AMDD/beep) | Apache-2.0 | 164 | 70 | 2026-02-09 | no | Evaluación y predicción temprana de vida de celda (Toyota Research) |
| [`jepegit/cellpy`](https://github.com/jepegit/cellpy) | MIT | 113 | 44 | **2026-12-08** | no | Extracción y tratamiento de datos de ensayo electroquímico |
| [`GhonAI/besslib`](https://github.com/GhonAI/besslib) | BSD-3-Clause | **1** | **0** | 2026-12-02 | no | 🥇 **El ÚNICO repo del mundo que dice implementar los campos del Anexo VII** |

🔴🔴 **NINGUNO de los cuatro grandes implementa el deber.** PyBaMM, `BatteryML`, `beep` y `cellpy`
suman **2.123 ★ permisivas** de física, ML y datos de celda, y **ni uno expone los parámetros del
Anexo VII como salida nombrada**. El censo lo confirma: **`"Annex VII" battery` → UN SOLO
REPOSITORIO en todo GitHub**, y es `besslib`, con **1 ★ y cero forks**.

🥇 **`GhonAI/besslib` merece leerse, y merece leerse CON SUS FRACASOS DELANTE.** BSD-3-Clause, DOI de
Zenodo `10.5281/zenodo.24564967`, v0.5.0 del **2026-12-02**. Calcula el SoH desde datos de operación
«en los campos del Reglamento (UE) 2023/1542, Anexo VII», con bandas de confianza, y trae
`besslib.sim`: un simulador de pack que **sirve el BMS por SunSpec Modbus TCP (modelos 1, 802, 803 y
804)**, comprobado contra el cliente de la propia SunSpec Alliance (`pysunspec2`). ⚠️⚠️ **Y su propio
README declara que VARIOS de sus objetivos FALLAN** —la banda del 90 % sostiene el valor medido en el
**32 % de 28 ensayos de campo contra un objetivo del 80 %**; en LFP **5 de 10 ensayos no dan
estimación** y los otros 5 leen 4,62 puntos alto; el error medio en packs simulados cae **fuera** de
su propio límite— y lo publica como *«failed, published as measured»*. **El autor dice explícitamente
«computa los parámetros del Anexo VII; no los certifica».** ⇒ **MÉTODO Y BANCO DE PRUEBAS, NUNCA
MEDICIÓN DE CONFORMIDAD.** 🔵 **Es el valor de rareza más alto del pase: el artefacto que mejor
define el hueco tiene UNA estrella, CERO forks y publica sus propios fracasos — exactamente el
patrón que automotive-p35 midió a 0 ★.**

### 🔴 Lo que esta capa fundacional NO tiene (y es el entregable)

**Nadie, en ningún piso, conecta el piso 4 con el piso 2.** El cómputo del SoH existe (permisivo,
1.756 ★) y el carril del pasaporte existe (permisivo, forkeado, vivo), y **no hay un solo repositorio
que meta un valor de SoH del Anexo VII en un submodelo AAS servido por un registro de gemelos
Tractus-X.** Eso es `Receta 148`.

## 🛡️ Pase 41 (2026-12-08) — la capa fundacional del deber sobre la capa agéntica: **el sustrato de este plano NO es eléctrico y NO es del plano: hay que traerlo de la gobernanza genérica y ENSEÑARLE electricidad, y eso cambia qué se factura**

Todas las filas medidas por mí contra la GitHub REST API (`search/repositories`, campos
`license.spdx_id`, `stargazers_count`, `forks_count`, `pushed_at`, `archived`, `fork`) el
**2026-12-08**. Toda URL re-resuelta por **exit code de `git ls-remote`**: **20 vivas, 0 muertas, 1
control inventado a exit=128**. Los **bytes y hashes de licencia** son leídos por mí desde
`raw.githubusercontent.com`.

### Por qué este plano no tiene capa fundacional propia

🥇🥇 **El sustrato de los 40 planos anteriores siempre fue del DOMINIO** (un motor de red, un modelo de
datos, un simulador). **Aquí no existe sustrato de dominio:** la intersección del deber con el sector
son **diez repositorios de 0–1 ★, cero forks y mitad sin licencia** (tabla completa en `agents/top.md`).
⇒ **La capa fundacional de este plano hay que importarla de DOS sitios que no se hablan:** la capa
agéntica eléctrica (que existe, es MIT y es buena) y la capa de gobernanza de IA (que existe, es
genérica y no sabe nada de electricidad). ***!!! Lo facturable de este plano es precisamente la
SOLDADURA entre las dos, porque ninguna de las dos la trae. !!!***

### Piso 1 — La capa agéntica eléctrica: existe, es MIT, y es lo único del plano con forks de verdad

| Repo | Lic. | ★ | forks | push | Qué aporta al deber |
|---|---|---|---|---|---|
| [`Power-Agent/PowerMCP`](https://github.com/Power-Agent/PowerMCP) | **MIT** | 250 | 72 | 2026-12-04 | La capa de herramientas MCP sobre motores eléctricos: **el punto donde se intercepta y se registra lo que el agente pide** |
| [`Power-Agent/PowerSkills`](https://github.com/Power-Agent/PowerSkills) | **MIT** | 93 | 25 | 2026-10-24 | Habilidades de dominio: la unidad natural a la que asignar un **nivel de autonomía** |
| [`Power-Agent/PowerFM`](https://github.com/Power-Agent/PowerFM) | **MIT** | 59 | 7 | 2026-10-24 | Modelo fundacional del dominio |
| [`Power-Agent/PowerAgentBench`](https://github.com/Power-Agent/PowerAgentBench) | **MIT** | 53 | 10 | 2026-11-02 | **El banco con el que se SOSTIENE una afirmación de capacidad** — es la pieza que el Anexo III pide y que casi nadie tiene |
| [`Power-Agent/PowerWF`](https://github.com/Power-Agent/PowerWF) | **MIT** | 45 | 6 | 2026-11-12 | Flujos de trabajo: donde vive el límite humano-máquina |

🔵 **500 ★ y 120 forks sumados, los cinco MIT, los cinco con push de los últimos 50 días.** No es
hallazgo de este pase —lo trajo el **pase 38**— pero **sí es el único piso sólido del plano**, y lo
re-mido para que la serie quede limpia.

### Piso 2 — Medición de energía y de consumo: el sustrato que SÍ está maduro

| Repo | Lic. | ★ | forks | push | Qué aporta |
|---|---|---|---|---|---|
| [`ml-energy/zeus`](https://github.com/ml-energy/zeus) | **Apache-2.0** | 393 | 51 | 2026-11-17 | Mide y optimiza el consumo eléctrico de cargas de IA. **Es la única pieza que mide el lado «Energy for AI» del pilar de la Comisión** |
| [`TemoaProject/temoa`](https://github.com/TemoaProject/temoa) | **MIT** | 116 | 78 | 2026-12-07 | Optimización y análisis de sistemas energéticos. **El `forks/★` más alto del plano (0,67): es un modelo que se CORRE** |
| [`rebase-energy/energydatamodel`](https://github.com/rebase-energy/energydatamodel) | **MIT** | 100 | 10 | 2026-08-28 | Sistemas energéticos como clases de datos Python. ⚠️ **Su licencia es `LICENCE.md`, ortografía BRITÁNICA — rompe toda sonda canónica (§188)** |
| [`OpenSynth-energy/OpenSynth`](https://github.com/OpenSynth-energy/OpenSynth) | **Apache-2.0** | 78 | 12 | 2026-10-12 | Datos sintéticos de demanda. **Vale doble en este plano: el Anexo III empuja hacia evidencia sin datos personales** |
| [`opentaps/opentaps_seas`](https://github.com/opentaps/opentaps_seas) | **LGPL-3.0** | 87 | 47 | **2024-02-07** | SEAS: el ERP que pivotó a energía inteligente. ⚠️⚠️ **Sin push desde febrero de 2024 — casi tres años. Trátalo como ARQUEOLOGÍA, no como sustrato** |

### Piso 3 — La capa de gobernanza, y es genérica: no sabe nada de electricidad

| Repo | Lic. | ★ | push | Qué aporta | Trampa |
|---|---|---|---|---|---|
| [`saberfazliahmadi/eu-trustworthy-llm-stack`](https://github.com/saberfazliahmadi/eu-trustworthy-llm-stack) | **MIT** | 6 | 2026-11-22 | El andamiaje permisivo menos malo | 6 ★: es un punto de partida, no un producto |
| [`nhomyk/eu-ai-act-check-action`](https://github.com/nhomyk/eu-ai-act-check-action) | **MIT** | 4 | 2026-09-14 | Puerta de CI del cumplimiento | Comprueba forma, no fondo |
| [`oliverschmidtprietz/EU-AI-Act-High-Risk-Classifier`](https://github.com/oliverschmidtprietz/EU-AI-Act-High-Risk-Classifier) | **AGPL-3.0** | 1 | 2026-06-03 | La rúbrica de clasificación | 🔴 **AGPL: límite de proceso obligatorio, nunca enlazar** |
| [`el1ght/aulite`](https://github.com/el1ght/aulite) | **NOASSERTION** | 219 | 2026-06-14 | El más estrellado del tier Anexo III | 🔴 **Inlicenciable: mídelo, no lo tomes** |

### El `eclipse-volttron/volttron` que no es VOLTTRON

🔴 **Trampa de identidad medida.** `eclipse-volttron/volttron` existe (`ls-remote` exit=0), es
**Apache-2.0**, pero tiene **0 ★ y 1 fork**, con push de **2026-07-21**. **Un repositorio de 0 ★ con el
nombre de una plataforma del Pacific Northwest National Laboratory que lleva más de una década en
producción no es esa plataforma: es un contenedor de organización.** 📌 **La historia, las estrellas y
la comunidad de VOLTTRON están en OTRO `slug`, y esta KB no debe citar el de Eclipse como si fuera el
proyecto.** ⚠️ **No resolví cuál es el `slug` canónico vivo: queda declarado, no reportado.**

### Constantes de licencia ancladas en este pase

- **MIT, cláusula de concesión, con BLANCOS COLAPSADOS: `1.020 B / fe2a9817987f`, 9 de 9 dueños sin
  relación.** Es **exactamente** la constante heredada de education-p1076 y automotive-p1078. **El §187
  y la refutación de las dos lecturas previas de la flota están en `repos/trending.md`.**
- **Apache-2.0 canónica: `11.357 B / c71d239df917`**, reproducida desde un **cuarto** dueño
  (`ml-energy/zeus`).

🔴 **Gap de este piso, declarado:** de los diez repos de la intersección sectorial, **cinco no tienen
fichero de licencia**, así que **no hay constante que anclar para ellos** — y sin licencia no entran en
ninguna receta. **Es la causa de que la capa fundacional de este plano haya que importarla.**

## 🏭 Pase 42 (2026-12-08) — la capa fundacional del deber de gestión energética: **el sustrato existe, es grande y lleva 42 pases invisible — y el mejor candidato del plano no se puede MARCAR BLANCO por 96 bytes**

> **Todas las filas leídas por bytes desde `raw.githubusercontent.com`** (el único canal de ficheros
> vivo: ver la tabla de canales en `repos/trending.md`) y verificadas por `exit` de `git ls-remote`.

### 🥇🥇🥇 La fila que decide el plano, y el defecto no está en la licencia sino en lo que se le AÑADIÓ

| Repo | Licencia **leída por bytes** | ★ / forks | Último push | Qué aporta | Región |
|---|---|---|---|---|---|
| [MyEMS/myems](https://github.com/MyEMS/myems) | 🔴 **MIT canónica + 96 B de CLÁUSULA AÑADIDA** (1.158 B crudos; el núcleo normaliza a **1.020 B `fe2a9817987f`**) · la API dice `NOASSERTION`, **y acierta** | **776 / 282** | **2026-12-08** | **La única plataforma EnMS real del plano**: medición, línea base, cuadros, informes | APAC (CN) |
| [OpenEMS/openems](https://github.com/OpenEMS/openems) | **AGPL-3.0** | **1.657 / 723** | **2026-12-08** | EMS de **dispositivo/DER** (baterías, control local) — ⚠️ **NO es un EnMS de empresa**: no sirve al deber | EMEA (DE) |
| [UKGovernmentBEIS/esos](https://github.com/UKGovernmentBEIS/esos) | **Apache-2.0** (11.357 B `c71d239df917`) | 3 / 1 | **2026-12-07** | La **aplicación del regulador** para notificar cumplimiento de ESOS | EMEA (UK) |
| [ORNL-AMO/AMO-Tools-Desktop](https://github.com/ORNL-AMO/AMO-Tools-Desktop) | ⚠️ **licencia propia de UT-Battelle** (2.217 B `37cbc1768cff`) | 53 / 24 | **2026-12-08** | Calculadoras de evaluación industrial del **DOE/ORNL** (MEASUR) | North America |
| [ThomasMoreAI/legal-skills-open](https://github.com/ThomasMoreAI/legal-skills-open) | 🔴 **Apache-2.0 MUTILADA: 43 B menos en la cláusula 6** (11.314 B `a0a36f656691`) · la API dice `Apache-2.0` **y se equivoca** | **156 / 21** | 2026-10-12 | `SKILL.md` legales, con rama de energía industrial alemana | EMEA (DE) |
| [kmein/gesetze](https://github.com/kmein/gesetze) | 🔴 **`NULL`** ⇒ inusable tal cual | 50 / 3 | **2026-12-07** | **Todo el derecho federal alemán en Markdown**, actualizado a diario (incluye el **EnEfG**) | EMEA (DE) |
| [lexifina/chile-law](https://github.com/lexifina/chile-law) | ⚠️ **aviso propio** (1.167 B `58ea065df13a`), textos de la **Biblioteca del Congreso Nacional** · API `NOASSERTION` | 4 / 1 | **2026-12-04** | **Derecho chileno con UN COMMIT POR LEY AL ENTRAR EN VIGOR** — la vigencia como historia de git | LATAM (CL) |
| [michaelbmuller/50001-ready-guidance-2018](https://github.com/michaelbmuller/50001-ready-guidance-2018) | **MPL-2.0** (16.725 B → **15.565 B `a7fae6cb34ec`** colapsada) | 1 / 1 | 2020-11-17 | La guía **50001 Ready** del DOE en datos estructurados | North America |

🔴🔴 **LA TRAMPA COMERCIAL DEL PLANO, Y ES DE 96 BYTES.** El `LICENSE` de `MyEMS/myems` es **MIT
palabra por palabra** —su núcleo normaliza **exactamente** a la constante heredada de la flota,
`1.020 B / fe2a9817987f`— y luego **añade esto al final**:

```
ADDITIONAL CONDITIONS:
YOU MAY NOT REMOVE OR MODIFY THE "MyEMS" LOGO OR COPYRIGHT INFORMATION.
```

**96 bytes que MIT no contiene y que contradicen su permiso de modificar sin restricción.** ⇒
***!!! **LA ÚNICA PLATAFORMA VIVA DEL PLANO NO SE PUEDE MARCAR BLANCA.** Para un engagement de
Globant eso es exactamente lo que se suele necesitar: entregar al cliente una plataforma con su
marca. **Aquí no se puede sin negociar con el titular.** La API dice `NOASSERTION` y **tiene razón**;
el riesgo es el pase anterior que lea `NOASSERTION`, abra el fichero, vea «MIT License» en la
primera línea y cierre.*** !!!***
📌 **Es la primera licencia *badgeware* de esta KB**: permisiva en el uso, restrictiva en la MARCA.
🟢 **Y es la pregunta correcta que hay que hacerle al cliente antes de proponer MyEMS:** ¿acepta la
marca MyEMS visible en producción, o el proyecto necesita marca propia? **Si es lo segundo, el
sustrato del plano NO es MyEMS**, y la alternativa permisiva hay que construirla.

### 🥇🥇 El sustrato que el canal nuevo revela, y la asimetría de licencia que lo arruina a medias

**Los dos corpus de derecho alemán son entradas PERFECTAS para un agente de cumplimiento y los dos
son `NULL`:** `kmein/gesetze` (50 ★, al día el 2026-12-07) y `Gesetze-fuer-KI/bundesrecht` (0 ★,
al día el **2026-12-08**, literalmente *«todo el derecho federal como Markdown, cada noche»*).
⇒ **Están mantenidos a diario, son justo lo que hace falta, y NINGUNO se puede redistribuir.**
🟢 **El contraste chileno es el hallazgo de sustrato de LATAM:** `lexifina/chile-law` modela la
**vigencia** como **un commit por ley al entrar en vigor**. Para un deber cuyo sujeto se recalcula
cada año (CCGE en Chile, UPAC en México), **un repositorio donde `git log` ES el calendario
normativo vale más que un PDF**. ⚠️ Aviso propio, no familia SPDX: **requiere lectura legal.**

### 🟢 La constante Apache-2.0, reproducida desde un QUINTO y un SEXTO dueño — y uno de ellos es un GOBIERNO

`UKGovernmentBEIS/esos` y `meramzerrouki-lang/ISO50001` dan los dos **11.357 B / `c71d239df917`**,
idéntico a `ml-energy/zeus` (pase 41), `autowarefoundation/autoware` (automotive-p1078) y
`ethyca/fides` + `walt-id/waltid-identity` (education-p1076). **Seis dueños, cuatro industrias, una
constante** — y por primera vez uno de los dueños es un **ministerio**.
🥇 **Y la constante COLAPSADA de Apache-2.0, que la flota no tenía: 10.221 B / `0ffddef9e48f`.**
Los dos ficheros coinciden en **crudo Y colapsado**, lo que dice algo estructural:

***!!! **APACHE-2.0 ES ESTABLE AL BYTE ENTRE DUEÑOS Y MIT NO LO ES, Y LA RAZÓN NO ES CULTURAL: ES
QUE EL TEXTO DE APACHE-2.0 NO LLEVA CAMPO DE TITULAR DENTRO DEL CUERPO** (el *copyright* va al
`NOTICE` y a las cabeceras), **mientras MIT EMPOTRA la línea de titular en el propio texto.** Por
eso MIT dio en este plano cuatro longitudes crudas (1.063 / 1.068 / 1.100 / 1.158) y Apache dio una
sola. **Antes de anclar una constante de una familia nueva, pregunta si su texto tiene campos
variables dentro.*** !!!***

## 🏛️ Pase 43 (2026-12-09) — la capa fundacional del deber de reporte mayorista: **el sustrato NO está del lado del que reporta, está del lado del que RE-PUBLICA — y por eso el proyecto ancla del plano tiene 627★ y vive en Norteamérica, no en Europa**

> **El hallazgo fundacional del pase, y sólo se ve comparando regiones del MISMO deber.** No hay
> una librería para «cumplir REMIT»: hay un ecosistema entero para **leer el expediente ya
> presentado**, y existe exactamente donde el regulador lo republica. Licencias leídas por bytes.

| Repo | Licencia **leída por bytes** | Qué aporta al plano | ★ | Forks | Último push | Región |
|---|---|---|---|---|---|---|
| [catalyst-cooperative/pudl](https://github.com/catalyst-cooperative/pudl) | **MIT** (1.065 B · `5b210309799a`) | **El ancla del plano.** Republica **todos los FERC EQR de 2013 a hoy en Apache Parquet**, actualizados por trimestre, en un bucket S3 gratuito del **AWS Open Data Registry** | **627** | **156** | **2026-12-09** | North America |
| [OpenSourceRisk/Engine](https://github.com/OpenSourceRisk/Engine) | **BSD-style** (1.628 B · `cae7892665c0`, en `license.txt` **minúscula**) · la API dice `NOASSERTION` | Motor de valoración y riesgo (Monte Carlo, XVA, derivados de *commodity*): la pata cuantitativa que un ETRM necesita y no trae | **844** | **325** | 2026-12-02 | Global |
| [aguinane/nem-reader](https://github.com/aguinane/nem-reader) | **MIT** (1.074 B · `483d97b8fcf9`) | Parser de **NEM12/NEM13**, los formatos de dato de intervalo del mercado australiano — el formato regulado del plano en APAC | 56 | **29** | 2026 | APAC |
| [cabberley/HA_AemoNemData](https://github.com/cabberley/HA_AemoNemData) | ⚠️ **GPL-3.0** | Integración de datos del NEM de AEMO en Home Assistant: el canal abierto llegando al borde | 39 | 5 | 2026 | APAC |
| [djouallah/aemo_fabric](https://github.com/djouallah/aemo_fabric) | **MIT** (1.064 B · `c8bf7bb9e82a`) | Ingesta del dato de AEMO sobre Microsoft Fabric: el patrón «expediente público → lakehouse» ya resuelto | 33 | 13 | 2026 | APAC |
| [ONSBR/TIAGO-Dados-Abertos](https://github.com/ONSBR/TIAGO-Dados-Abertos) | **Apache-2.0** (11.358 B · `cfc7749b96f6`) | **MCP oficial del ONS brasileño**, con **Open Data Contract Standard v3.1.0** y DuckDB: el sustrato de LATAM lo publica el propio operador | 29 | 4 | 2026-12 | LATAM |
| [jufemaiz/aemo](https://github.com/jufemaiz/aemo) | **MIT** (1.107 B · `5fcb16ec2545`) | Gema Ruby para los **formatos de dato del mercado australiano** | 24 | 5 | 2026 | APAC |
| [cre-dev/pub-data-visualization](https://github.com/cre-dev/pub-data-visualization) | **MIT** (1.096 B · `9d47a0d1e815`) | **Del regulador francés (CRE)**: visualización de datos públicos de energía. Prueba que la puerta (c) no la cierra una cultura anti-open-source | 21 | 3 | 2026 | EMEA |
| [catalyst-cooperative/ferc-xbrl-extractor](https://github.com/catalyst-cooperative/ferc-xbrl-extractor) | **MIT** (1.082 B · `90d08de9909a`) | Convierte los *filings* **XBRL** de FERC en SQLite: el puente entre el formato regulado y una base consultable | 17 | 3 | 2026-12-08 | North America |
| [ADGEfficiency/nem-data](https://github.com/ADGEfficiency/nem-data) | 🔴 **sin fichero de licencia** (14 rutas; control `README`→200) | Descarga del dato de red australiano desde AEMO | 18 | 6 | 2026 | APAC |
| [fcingolani/cammesa-api](https://github.com/fcingolani/cammesa-api) | **MIT** (1.085 B · `88d5dfb6887a`) | API REST, CLI y librería sobre las series de **CAMMESA** (Argentina) | 9 | 0 | 2026 | LATAM |
| [Erio-Harrison/nemweb-rs](https://github.com/Erio-Harrison/nemweb-rs) | **MIT** | Cliente Rust de **NEMWeb**, el canal de publicación de AEMO | 0 | 0 | 2026 | APAC |

**Doce repos reales.** 🟢 **Y la forma de la tabla ES el hallazgo:** ordénala por estrellas y las
**nueve primeras** sirven a **leer o republicar** el expediente; **ninguna** ayuda a **presentarlo**.
El único artefacto del lado del obligado europeo —`Monjur1311/energy-trading-regulatory-compliance`—
**no tiene fichero de licencia** y tiene 0★.

> ⇒ ***El sustrato de un deber de reporte no crece junto al obligado: crece junto a quien
> RE-PUBLICA lo reportado.*** En NA (FERC publica) hay 644★; en APAC (AEMO publica) 170★; en LATAM
> (ONS/CAMMESA publican) ~89★; en EMEA, donde el dato REMIT es confidencial y el canal está
> acreditado, **1★**. 📌 **Corolario de compra: si el cliente está en EMEA, el sustrato que
> necesita NO EXISTE y hay que traerlo de otra región y enseñarle el formato europeo — y eso es un
> proyecto, no una integración.**

### ⚠️ Dos defectos de instrumento que esta tabla estuvo a punto de llevar dentro

1. **La caja de la ruta.** `OpenSourceRisk/Engine` da **404** en `LICENSE`, `LICENSE.md`,
   `LICENSE.txt` y `COPYING`, y **200** en `license.txt`. Con una lista de 5 rutas habría entrado
   como «sin licencia» un repo de **844★ perfectamente usable**. **Esta KB ya traía el aviso**
   (`navariltd/utility-billing`, `license.txt` minúscula) **y lo repetí igual.**
2. **La rama por omisión no es `main`.** `fcingolani/cammesa-api`,
   `luscaarmstrong1/mercado-livre-energia-simulador`, `AngelCarballoCremades/CENACE-Scraper-Dashboard`,
   `diatoner/nemcp`, `OpenSourceRisk/Engine` y `tasharafna/friendly_ferc` son **`master`**.
   `gh api repos/{owner}/{repo}` da **403** aquí para repos no adjuntos, así que la rama se resuelve
   con **`git ls-remote --symref`** y no se asume.

## 🔌 Pase 44 (2026-12-10) — la capa fundacional del deber de conectar: **el sustrato existe, es Apache-2.0 y lo publica el gremio de los obligados — pero el motor que disuelve la puerta real es BSD-3 de un laboratorio federal, etiquetado `NOASSERTION`, con 0 ★**

> **El hallazgo de sustrato del pase, y sólo se ve buscando en el idioma de la región.**
> `hosting capacity Netherlands` devuelve **0** repos. `capaciteitskaart` devuelve **8**, y **cinco
> son del gremio de distribuidoras neerlandés**, todos **Apache-2.0**. Ver §213.

| Repo | Licencia **leída por bytes** | Qué aporta al plano | ★ | Tamaño | Último push | Región |
|---|---|---|---|---|---|---|
| [netbeheernederland/im-capaciteitskaart](https://github.com/netbeheernederland/im-capaciteitskaart) | **Apache-2.0** (11.358 B `094bedda295c`) | **El modelo de información del mapa de capacidad de acogida.** Es el esquema del deber, no una muestra de dato | 0 | 3.608 KB | 2025-01-27 | EMEA (NL) |
| [netbeheernederland/dp-capaciteitskaart-ls](https://github.com/netbeheernederland/dp-capaciteitskaart-ls) | **Apache-2.0** (11.358 B `094bedda295c`) | **Baja tensión.** La Comunicación C/2025/6703 pide que los mapas lleguen a BT y actualicen idealmente **cada mes**; esto es el modelo de ese nivel | 0 | 764 KB | 2025-11-19 | EMEA (NL) |
| [netbeheernederland/dp-capaciteitskaart](https://github.com/netbeheernederland/dp-capaciteitskaart) | **Apache-2.0** (11.358 B `094bedda295c`) | Producto de dato publicable | 0 | 309 KB | 2025-11-05 | EMEA (NL) |
| [netbeheernederland/capaciteitskaart](https://github.com/netbeheernederland/capaciteitskaart) | **Apache-2.0** (11.358 B `094bedda295c`) | Raíz del producto de dato | 0 | 27 KB | 2026-02-28 | EMEA (NL) |
| [netbeheernederland/dp-capaciteitskaart-groengas](https://github.com/netbeheernederland/dp-capaciteitskaart-groengas) | **Apache-2.0** (11.358 B `094bedda295c`) | **Gas verde.** El deber de publicar capacidad **no es sólo eléctrico**, y el gremio ya modeló el vector gas | 0 | 121 KB | 2025-04-07 | EMEA (NL) |
| [sandialabs/MoHCA](https://github.com/sandialabs/MoHCA) | ⚠️ **BSD-3-Clause** (1.670 B `8b0d321c841d`) · API: `NOASSERTION` | **El motor que disuelve la puerta de la confidencialidad del modelo de red:** capacidad de acogida **desde dato AMI, sin modelo de circuito**. `pip install git+…` | 0 | 27.267 KB | 2025-10-13 | North America |
| [nreca-bts/omf](https://github.com/nreca-bts/omf) | 🔴 API: **GPL-2.0** · **no leída por bytes** (6 rutas → 404) | La plataforma que **envuelve** MoHCA: `omf/models/hostingCapacity.py`, 26.918 B, `from omf.solvers import mohca_cl` | **128** | **2.038.553 KB** | **2026-12-10** | North America |
| [sandialabs/DREAMS](https://github.com/sandialabs/DREAMS) | **MIT** (1.085 B `97227912d763`) | Mismo laboratorio, texto MIT **estándar**. Entra como **control de instrumento** de §215 | 2 | 8.582 KB | 2026-11-04 | North America |

**Siete repos de sustrato nuevos y un control** (`DREAMS`). 🟢 **Los cinco Apache-2.0 son
byte-idénticos entre sí** (mismo `sha256[:12]`), lo que es coherente con un único gremio aplicando
una plantilla, y **no** con cinco autores independientes.

### El gradiente de licencia de este plano tiene una inversión que no había aparecido antes

En los planos anteriores el gradiente iba de **especificación permisiva → implementación copyleft**.
Aquí va al revés en la pieza que importa:

```
Modelo de información del mapa   → Apache-2.0  (netbeheernederland, 5 repos)   ← el ESQUEMA es permisivo
Motor de cálculo sin modelo      → BSD-3       (sandialabs/MoHCA, 0 ★)         ← el MOTOR es permisivo
Plataforma que lo ejecuta        → GPL-2.0     (nreca-bts/omf, 128 ★, ~2 GB)   ← el ENVOLTORIO es copyleft
Dato del expediente real (ES)    → SIN LICENCIA (ree-grid-tracker)             ← el DATO no se puede usar
```

📌 **Consecuencia de encargo: las dos piezas que un cliente querría REUTILIZAR (esquema y motor) son
permisivas, y la pieza que querría EJECUTAR es GPL-2.0.** Por eso la receta 174 llama a MoHCA
**directamente por su CLI** (`mohca_cl algo_name in.csv out.csv`) en vez de a través de OMF: el
motor es BSD-3 y se deja fuera del contenedor GPL. 🟢 **Y esto se puede hacer porque MoHCA declara
su propia CLI en su README, medido, no inferido.**

⚠️ **`G44-3`: la licencia de `nreca-bts/omf` NO está leída por bytes.** Se probaron `LICENSE`,
`LICENSE.md`, `LICENSE.txt`, `COPYING`, `COPYING.txt` y `license` en `master`: **404 las seis.** La
API dice `GPL-2.0` y **así se etiqueta, como dato de API y no como lectura** — que es exactamente la
clase de dato que §183 y §215 demuestran que falla.

⚠️ **`G44-2`: `ElectriGrid/hosting-capacity-calculation` (2 ★, 17.735 KB, push 2026-06-05) no tiene
fichero de licencia** y es, por descripción, el cálculo más ambicioso del plano (todo edificio
residencial de un territorio). **No se puede construir sobre él sin preguntar.**

## 🧪 Pase 45 (2026-12-11) — la capa fundacional del deber de ENSAYAR: **el banco de ensayo del certificador es la base, y el procedimiento regulado viene empaquetado como YAML versionado**

> Verificado el **2026-12-11**: metadatos por `search/repositories?q=repo:…`, licencias **leídas por
> bytes** en `raw.githubusercontent.com`, vida por `git ls-remote --exit-code` (**18/18 rc=0**, dos
> controles negativos inventados **rc=128**).

**El sustrato de esta puerta es, por primera vez en 45 pases, el instrumento del propio
certificador.** La certificación CSIP-AUS v1.2 (`SA TS 5573:2025`) **se tramita a través de la
ANU**, y la ANU publica el banco bajo **MIT**. Lo que sigue es la base construible, ordenada por lo
que aporta y no por estrellas.

| Repo | Licencia (leída por bytes) | ★ / forks | Tamaño | Push | Qué aporta como cimiento |
|---|---|---|---|---|---|
| [bsgip/cactus-test-definitions](https://github.com/bsgip/cactus-test-definitions) | **MIT** (1.074 B raw / 1.059 B norm `aa671735a391`) | 11 / **12** | 1.052 KB | 2026-12-07 | 🥇🥇🥇 **El procedimiento de ensayo regulado, en YAML, versionado y en PyPI.** Es lo más parecido a «la norma como dato» que esta KB ha encontrado en 45 pases. Se puede diffear entre versiones de la norma |
| [bsgip/cactus-runner](https://github.com/bsgip/cactus-runner) | **MIT** (1.074 / 1.059 `aa671735a391`) | 7 / 5 | 2.614 KB | 2026-12-08 | 🥇🥇🥇 **El ejecutor.** Corre los ensayos de cliente CSIP-AUS. Es la pieza que permite pre-certificar **antes** de entrar en la cola de 4–6 semanas |
| [bsgip/envoy](https://github.com/bsgip/envoy) | **MIT** (1.074 / 1.059 `aa671735a391`) | 29 / 26 | 3.959 KB | 2026-11-26 | 🥇🥇 **Servidor de utility 2030.5 / CSIP-AUS completo.** El único artefacto del plano que es una **plataforma** desplegable por el obligado |
| [bsgip/cactus-client](https://github.com/bsgip/cactus-client) | **MIT** (1.062 / **1.057** `0ed5d91d38d5`) | 2 / **7** | 962 KB | 2026-11-26 | 🥇🥇 **El lado espejo:** evalúa *servidores* desde un cliente virtual. Es el banco que necesita una **distribuidora**, no un fabricante |
| [bsgip/cactus-orchestrator](https://github.com/bsgip/cactus-orchestrator) | **MIT** (1.074 / 1.059 `aa671735a391`) | 3 / 2 | 2.079 KB | 2026-12-08 | 🥇 API de orquestación: convierte el banco en servicio multi-inquilino. La pieza que hace viable ofrecerlo **como producto** |
| [bsgip/cactus-ui](https://github.com/bsgip/cactus-ui) | **MIT** (1.062 / **1.057** `0ed5d91d38d5`) | 4 / 2 | 1.407 KB | 2026-12-07 | 🥇 La interfaz. Baja el coste de que el cliente **vea** el resultado del ensayo |
| [longzheng/open-dynamic-export](https://github.com/longzheng/open-dynamic-export) | **MIT** (1.067 / 1.062 `666639bc0be1`) | **56** / 16 | 3.045 KB | 2026-12-10 | 🥇🥇 **El lado producto, y el más estrellado del plano.** Control dinámico de exportación / recorte solar sobre CSIP-AUS / SEP2 / IEEE 2030.5. Demuestra que la pila certificada **ya tiene implementación de campo** |
| [epri-dev/IEEE-2030.5-Client](https://github.com/epri-dev/IEEE-2030.5-Client) | **BSD-3-Clause** (API) | **95** / 56 | — | 2023-02-27 | 🔵 Cliente 2030.5 del EPRI. **El más estrellado de la capa de comunicación y el más parado**: push 2023-02-27. Útil como referencia de protocolo, **no** como base viva |
| [sunspec/pysunspec2](https://github.com/sunspec/pysunspec2) | **Apache-2.0** (API) | 77 / 33 | — | 2026-10-21 | 🔵 La librería SunSpec Modbus viva. **Es uno de los tres protocolos con los que `UL 1741 SB` valida la interoperabilidad** (los otros: IEEE 2030.5 e IEEE 1815/DNP3) |
| [sunspec/models](https://github.com/sunspec/models) | **Apache-2.0** (API) | 137 / 67 | — | 2026-08-20 | 🔵 Los modelos de información SunSpec. El contrato de datos sobre el que se ensaya |

🔴🔴 **`G45-2`: los dos bancos de ensayo de North America NO son cimiento.**
`sandialabs/svp_1547.1` (**único** repo del mundo que casa `"IEEE 1547.1"`, 11 ★ / **12 forks**,
10.970 KB) declara **Apache-2.0 por referencia** —761 B raw, **714 B normalizados**, el preámbulo
de contrato federal `DE-NA0003525`/NTESS más el puntero a la URL de la licencia, **sin el texto
legal**— y está parado desde **2025-09-18**. **Es usable: la concesión es explícita.** Pero
`sunspec/svp_UL1741SA` (5 ★ / **7 forks**, 283 KB) **no tiene fichero de licencia en ninguna de las
siete rutas candidatas** y está parado desde **2022-09-20**, y además ensaya **`UL 1741 SA`**, el
suplemento **superado**: California Rule 21 exige **`SB`**. **No se puede incorporar.**

🥇🥇 **§230 — AUTO-AUDITORÍA DEL PASE, Y LA CLAIM MÁS REPETIDA DE ESTA KB PIERDE: LA LONGITUD
NORMALIZADA NO ES UNA IDENTIDAD DE LICENCIA.** Esta KB cita longitudes como si identificaran el
fichero («MIT (1.069 B)», 25 veces; «MIT (1.068 B)», 16; «1.020 B», 57). Leídos **19 ficheros por
bytes** en este pase, hay **tres colisiones sobre once longitudes normalizadas distintas**:

| Longitud normalizada | sha distintos | Repos que colisionan |
|---|---|---|
| **1.059 B** | 2 | `bsgip/cactus-test-definitions`, `cactus-runner`, `cactus-orchestrator`, `envoy` (`aa671735a391`) **contra** `mahrukhzulfiqar/gridwise` (`ffb96fa1e91f`) |
| **1.062 B** | 2 | `longzheng/open-dynamic-export` (`666639bc0be1`) **contra** `apifyforge/energy-transition-intelligence-mcp` (`ffd2c7a2af2b`) |
| **1.068 B** | 2 | `omari91/rt-grid-screening-agent` (`66c8f4b5966b`) **contra** `JoshilFernandes/grid-intake-agent` (`f54cff8c84d0`) |

📌 **La longitud es un COMPONENTE DE HUELLA, nunca una identidad.** Dos MIT con el mismo número de
bytes normalizados y contenido distinto es lo normal, no la excepción: basta una línea de copyright
de igual longitud. **Cite siempre longitud + sha, o no cite la longitud.** El cálculo está
ejecutado y es re-ejecutable en `compose/code/p45-licence-class/`.

🔵 **Y un segundo resultado del mismo instrumento: `bsgip` publica DOS textos MIT distintos dentro
de la MISMA organización y el MISMO programa** — `LICENSE.txt` que empieza «The MIT License (MIT)»
(1.059 B norm) en cuatro repos, y `LICENSE` que empieza «MIT License» (1.057 B norm) en dos. **La
«constante MIT de la flota» no es constante ni dentro de un solo dueño.**

## 🔄 Pase 46 (2026-12-11) — la capa fundacional del deber de MANTENER la conformidad: **las primitivas de actualización son Apache-2.0 y enormes; los dos que gestionan la CAMPAÑA sobre una flota son copyleft — y ninguno de los siete sabe nada de conformidad**

> **Plano**: la puerta nº 19 — re-certificación tras actualización de firmware.
> La pregunta fundacional de este plano no es «¿se puede actualizar un equipo?» (se puede, y muy
> bien), sino **«¿queda constancia de qué quedó instalado, de forma que un certificado pueda
> referirse a ello?»**.

🥇 **§241 — LA ASIMETRÍA DE ESTE PLANO NO ES EMITIR : CONFORMAR, ES **ENTREGAR : CONSTAR****

| Capa | Madurez | Licenciamiento | Veredicto |
|---|---|---|---|
| **Entrega** (firmar, arrancar, verificar, desplegar un binario) | **Altísima**: 41.459 ★ en cinco proyectos | **Permisivo**: Apache-2.0 ×5 | Existe, se puede tomar **tal cual** |
| **Campaña** (gestionar la actualización sobre una flota, con rollback y estado por equipo) | Alta | **Copyleft**: LGPL-2.1 y EPL-2.0 | Existe y **hay que envolverlo, no enlazarlo** |
| **Constancia de conformidad** (atar la versión instalada a un certificado) | **Nula** | — | **No existe: 0 repos** |

La capa que falta **no es la difícil**. Es un campo, un registro y una firma. Lo notable es que la
capa de entrega la resolvió la industria embarcada hace una década y **nadie tendió el puente de
cinco metros hasta el régimen de conformidad que la norma ya exige**.

🔴 **§242 — Y EL PUENTE QUE FALTA ES PRECISAMENTE DONDE EL LICENCIAMIENTO SE PONE HOSTIL**

Los dos proyectos que **sí** modelan «qué versión corre cada equipo de una flota» —el estado que un
régimen de re-certificación necesita— son **los dos no permisivos**. `fwupd` (LGPL-2.1, 4.259★)
mantiene el inventario de versiones por dispositivo; `hawkbit` (EPL-2.0, 620★) es un gestor de
campañas de actualización con estado por equipo. **Para Globant eso significa que el componente más
cercano al entregable es el que no se puede enlazar**, y la ruta limpia es tomar las primitivas
Apache-2.0 y escribir la capa de constancia, que es poca.

### La base medida

| Repo | Licencia (bytes / `sha256₁₂`) | ★ | Rama por defecto | Último push | Por qué está en la base |
|---|---|---|---|---|---|
| [`espressif/esp-idf`](https://github.com/espressif/esp-idf) | **Apache-2.0**, 11.358 B / `cfc7749b96f6` | 19.731 | `master` | 2026-12-09 | SDK del SoC que llevan dentro muchos inversores y *dataloggers*; OTA de serie |
| [`zephyrproject-rtos/zephyr`](https://github.com/zephyrproject-rtos/zephyr) | **Apache-2.0** | 17.318 | `main` | 2026-12-11 | RTOS con gestor de arranque y actualización integrados |
| [`mcu-tools/mcuboot`](https://github.com/mcu-tools/mcuboot) | **Apache-2.0**, 11.527 B / `864381641199` | 2.231 | `main` | 2026-12-11 | **El gestor de arranque seguro de referencia**: firma, verifica y revierte la imagen |
| [`theupdateframework/python-tuf`](https://github.com/theupdateframework/python-tuf) | **Apache-2.0**, 9.694 B / `d3174ad63e72` | 1.733 | `develop` | 2026-12-07 | TUF: metadatos firmados sobre **qué versión es la buena**; la pieza más cercana a «constancia» |
| [`balena-os/balena-engine`](https://github.com/balena-os/balena-engine) | **Apache-2.0**, 10.765 B / `7c87873291f2` | 746 | `release/v25.0` | 2026-12-11 | Motor de contenedores para equipo embarcado con actualización atómica |
| [`fwupd/fwupd`](https://github.com/fwupd/fwupd) | ⚠️ **LGPL-2.1**, 90.719 KB | 4.259 | `main` | 2026-12-11 | **Inventario de versión por dispositivo** — la pieza que el plano necesita, con la licencia que estorba |
| [`eclipse-hawkbit/hawkbit`](https://github.com/eclipse-hawkbit/hawkbit) | ⚠️ **EPL-2.0**, 14.198 B / `0becf16567be` | 620 | `master` | 2026-12-11 | Campañas de actualización con estado por equipo |
| [`RIOT-OS/RIOT`](https://github.com/RIOT-OS/RIOT) | ⚠️ **LGPL-2.1**, 26.526 B / `20c17d8b8c48` | 5.854 | `master` | 2026-12-11 | **La implementación de referencia de SUIT (RFC 9019/9124)** — y es copyleft |

**8 filas, 8 repos reales, 8 slugs verificados vivos con `git ls-remote` (`rc=0`), 7 licencias
leídas POR BYTES** (de `zephyr` se publica etiqueta y no byte-read: no se leyó, y se dice).
Ramas por defecto resueltas con `--symref`: **4 de 8 no son `main`**.

🔵 **§243 — SUIT: EL ESTÁNDAR QUE RESOLVERÍA ESTE PLANO LLEVA **OCHO AÑOS** EN BORRADOR**

El grupo IETF SUIT especifica exactamente el objeto que falta: un **manifiesto firmado** que declara
qué imagen debe correr un equipo. `RFC 9019` (arquitectura) y `RFC 9124` (modelo de información)
**sí** son RFC publicadas, pero **el formato del manifiesto sigue siendo `draft-ietf-suit-manifest`**
— el borrador **37** aparece fechado en junio de 2026, y el hilo de borradores va de 2022 a 2026.
La única implementación abierta que los resultados nombran es la de **RIOT**, cuyo *wiki* describe
una versión temprana (`suit-cbor-manifest-01`) y **está LGPL-2.1**.
⇒ **No hay implementación permisiva de SUIT que tomar.** Para un entregable, la ruta es
`python-tuf` (Apache-2.0, metadatos firmados, maduro) **en vez de** esperar a SUIT.
*(Fuente secundaria: resultados de búsqueda sobre `datatracker.ietf.org`; `ietf.org` **no** fue
alcanzable desde esta sesión — ver `§247`.)*

## 🗂️ Pase 47 (2026-12-12) — la capa fundacional del deber de REGISTRAR: **el tamaño del tier abierto de un registro no lo decide el deber ni el tamaño de la comunidad: lo decide si el REGISTRO SE PUBLICA COMO DATO ABIERTO — y hay un par controlado que lo prueba, 50 contra 1**

> **Plano**: la puerta nº 20 — inscribir el equipo conectado y consultar el registro.
> La pregunta fundacional no es «¿existe el deber?» (existe en tres regiones), sino
> **«¿se puede leer el registro a máquina y bajo qué licencia de DATO?»**.

🥇🥇🥇 **§251 — EL PAR CONTROLADO DEL PASE: ALEMANIA Y AUSTRALIA TIENEN EL MISMO DEBER Y COMUNIDADES ABIERTAS COMPARABLES; EL TIER ABIERTO ES 50 CONTRA 1**

Esto es lo más cerca que esta KB ha estado de un experimento con una sola variable.

| | 🇩🇪 **Alemania (EMEA)** | 🇦🇺 **Australia (APAC)** |
|---|---|---|
| Registro | **Marktstammdatenregister (MaStR)**, Bundesnetzagentur | **DER Register**, AEMO |
| ¿Deber operativo? | **Sí**: alta en **1 mes** desde puesta en servicio | **Sí**: alta en **20 días** desde puesta en servicio (Ausgrid) |
| Sujeto obligado | operador / instalador | instalador o el NSP según red |
| Sanción | pérdida de retribución **EEG/KWKG** + multa; BNetzA escribe a **~1.000/mes** | régimen de las NER |
| ¿Contenido del registro publicado? | 🟢 **SÍ — `Gesamtdatenexport` gratuito, `.xml`/`.csv`, bajo `DL-DE-BY-2.0`** | 🔴 **NO — AEMO publica informes y cuadro de mando AGREGADOS**; el registro por instalación se rige por los derechos de acceso de la NER 7.15.5 |
| **Repos abiertos del registro** | **50** (precisión 50/50), techo **151 ★** | **1** (`alec-shirazi/aemo-derr-data-etl`, **0 ★, SIN LICENCIA**, último push **2025-06-18**) |
| ¿Comunidad abierta de energía? | sí | **sí, y DEMOSTRABLEMENTE GRANDE**: `opennem` **138★ MIT**, `NEMOSIS` **113★**, `nem-reader` **56★ MIT** |

⇒ **La comunidad australiana no es pequeña ni pasiva: es más estrellada que la alemana del MaStR en
las tres piezas de cabecera.** Construye lectores del **mercado** (NEM) con gusto. Lo que no
construye es nada sobre **este** registro. **La variable que queda en pie es una sola: el registro
alemán se publica como dataset abierto y el australiano no.**

📌 **Esto ACOTA la ley del pase 39** («el tier abierto sigue a QUIÉN TIENE EL DERECHO DE
VERIFICAR»). Aquí nadie verifica nada: **el tier abierto sigue a QUIÉN PUEDE LEER EL CORPUS
COMPLETO**, y eso se decide en una licencia de **dato**, no de software. Para una KB que lleva 47
pases midiendo licencias de software, **la licencia que gobernaba este plano no era ninguna de las
que mira `license.spdx_id`**.

🥇 **§252 — BRASIL AÑADE EL TERCER ESTADO: EL DATO ABIERTO ES NECESARIO PERO NO SUFICIENTE**

Brasil **sí** publica datos abiertos de micro y minigeração distribuída (ANEEL, portal de dados
abertos). Y la población existe: `ANEEL geracao distribuida` = **9 repos**, con cuadros de mando,
colectores y análisis reales. Pero **el techo es 1 ★ y la cobertura de licencia es casi nula**
(`Quantilica/aneel-fetcher` MIT 0★ y `RodrigoLuisRibeiro/dadosaneel` sin licencia son el estado del
arte). ⇒ **Dato abierto ⇒ nace población; no ⇒ nace calidad.** Alemania 50 repos / 151★ y Brasil
9 repos / 1★ con la misma condición de apertura dicen que **hay un segundo factor y este pase no lo
aísla** (`G47-3`).

🔵 **§253 — NORTH AMERICA NO TIENE EL REGISTRO, Y SU COMUNIDAD SE DESPLAZA A LA COLA DE CONEXIÓN**

No hay registro federal por equipo. La **FERC Order 2222** obliga a RTO/ISO y distribuidoras a
tener **procesos** de registro de DER; Maryland sigue **redactando** un *DER Registry Roadmap*;
Indiana propone registro de **agregadores**. ⇒ El deber existe como procedimiento y **no como
corpus**. Y la oferta abierta aparece **al lado de antes de conectar**, no después:
`interconnection queue` = **85 repos**, con dos tocados **ayer mismo (2026-12-11)**.
**La comunidad norteamericana construye la COLA; la alemana construye el REGISTRO. Cada una
construye el artefacto que su jurisdicción publica.**

### La base medida

| Repo | Licencia (bytes / `sha256₁₂`) | ★ | Rama | Último push | Por qué está en la base |
|---|---|---|---|---|---|
| [`OpenEnergyPlatform/open-MaStR`](https://github.com/OpenEnergyPlatform/open-MaStR) | 🔴 **AGPL-3.0-or-later**, 34.520 B / `76a97c878c9c` | **151** | `develop` | 2026-11-18 | **El ancla del plano**: baja y normaliza el `Gesamtdatenexport` y envuelve la API SOAP. **Y es la licencia más hostil del plano** (`§254`) |
| [`bundesAPI/marktstammdaten-api`](https://github.com/bundesAPI/marktstammdaten-api) | 🔴 **SIN LICENCIA** (sonda 11 nombres + `search/code` = 0) | **37** | `main` | 2022-07-17 | **La mejor documentación de la API del registro, inadoptable.** 2º del plano por ★ |
| [`marktstammdatenregister-dev/mastr`](https://github.com/marktstammdatenregister-dev/mastr) | **MIT**, 1.073 B / `6b02a522a63c` | 9 | `main` | 2023-11-25 | Herramientas en Go para el **Gesamtexport**; la ruta permisiva al volcado completo |
| [`curiousleo/mastr-export`](https://github.com/curiousleo/mastr-export) | **MIT**, 1.073 B / `f2cac76ea2e9` | 0 | `main` | 2026-07-19 | Extracción del volcado en Python, **mismo autor** que el anterior (Leonhard Markert) |
| [`stevemeier/mastr2sql`](https://github.com/stevemeier/mastr2sql) | **MIT**, 1.068 B / `adc9268e361e` | 0 | `main` | 2026-05-30 | Volcado → SQLite en Go: **la pieza más barata para tener el registro en local** |
| [`hupe1980/mastr`](https://github.com/hupe1980/mastr) | 🟢 **MIT OR Apache-2.0** (DOBLE — la API decía sólo `Apache-2.0`) | 0 | `main` | **2026-12-06** | Biblioteca Rust del registro. **La licencia DOBLE la ocultaba el campo de la API** (`§255`) |
| [`FlorianK13/mastr-cim`](https://github.com/FlorianK13/mastr-cim) | **MIT**, 1.073 B / `7928fc1b2fc2` | 2 | `main` | 2026-06-15 | Expresa el registro en **CIM**: el puente al modelo de datos de red |
| [`energychain/Markstammdaten-Validator`](https://github.com/energychain/Markstammdaten-Validator) | **Apache-2.0**, 11.357 B / `c71d239df917` | 2 | `main` | 2024-01-09 | **Valida** datos contra el registro. ⚠️ El repo está **mal escrito en su propio nombre** (`Markstammdaten`, sin la `t`) y por eso **no sale en el censo del término correcto** |
| [`opennem/opennem`](https://github.com/opennem/opennem) | **MIT**, 1.089 B / `0cf4a8fa135f` | **138** | `main` | **2026-12-10** | 🇦🇺 Plataforma de datos del mercado australiano: **prueba de que la comunidad APAC existe** y de que no toca este registro |
| [`UNSW-CEEM/NEMOSIS`](https://github.com/UNSW-CEEM/NEMOSIS) | ⚠️ **GPL-3.0-or-later**, 35.957 B / `f262cbf565a5` *(la API decía `NOASSERTION`)* | **113** | `master` | 2026-10-05 | 🇦🇺 Acceso a datos del NEM desde la universidad; **copyleft fuerte oculto tras una etiqueta vacía** |
| [`aguinane/nem-reader`](https://github.com/aguinane/nem-reader) | **MIT**, 1.074 B / `483d97b8fcf9` | 56 | `main` | 2026-10-21 | 🇦🇺 Parser NEM12/NEM13 de datos de contador |
| [`alec-shirazi/aemo-derr-data-etl`](https://github.com/alec-shirazi/aemo-derr-data-etl) | 🔴 **SIN LICENCIA** | **0** | `main` | 2025-06-18 | 🇦🇺 **El ÚNICO repo del DER Register australiano en todo GitHub.** Cero estrellas, sin licencia, 18 meses sin tocar |
| [`Quantilica/aneel-fetcher`](https://github.com/Quantilica/aneel-fetcher) | **MIT**, 1.067 B / `81dfe0b57f47` | 0 | `main` | **2026-12-10** | 🇧🇷 Colector de datos abiertos de ANEEL; **el mejor licenciado del lado LATAM** |

**13 filas, 13 repos reales, 13 slugs `LIVE` con `git ls-remote`.** **11 licencias leídas POR
BYTES**; las dos 🔴 sin fichero se confirmaron por sonda de 11 nombres **y** `search/code`.
Ramas resueltas con `--symref`: **2 de 13 no son `main`** (`develop`, `master`).

🔴 **§254 — EL TECHO DEL PLANO ES AGPL-3.0, Y ESO CAMBIA LA PROPUESTA ENTERA**

`open-MaStR` (**151 ★**) es la única pieza madura que hace el trabajo completo, y es
**AGPL-3.0-or-later**. En un encargo donde el entregable sea un **servicio** sobre el registro, la
AGPL alcanza a los usuarios por red: **no es «envolver y ya»**. La ruta limpia existe y está
medida: **`mastr2sql` (MIT, 1.068 B) + `marktstammdatenregister-dev/mastr` (MIT, 1.073 B) +
`mastr-cim` (MIT)** cubren volcado → base local → modelo CIM **sin tocar AGPL**, a cambio de
escribir la normalización que `open-MaStR` ya trae.

📌 **Segundo pase consecutivo en que la pieza más cercana al entregable es la que no se puede
enlazar** (pase 46: `fwupd` LGPL-2.1 y `hawkbit` EPL-2.0). **Dicho como patrón de dos, no como ley.**

## Fundacionales del plano de ACTUALIZAR el registro (pase 48, 2026-12-12)

> **Criterio de entrada, y es nuevo:** no «habla del registro», sino **toca por nombre al menos uno
> de los 11 campos de baja / cambio de operador / estado** (`T344`). Es un criterio de **nombre de
> campo**, que rinde **100 %** de precisión donde la palabra del dominio rinde ~0 (`T349`).

### Los que leen el estado registral, con licencia verificada POR BYTES

| Repo | Licencia (campo) | Bytes / `sha256₁₂` | ★ | `br` | Push | Papel |
|---|---|---|---|---|---|---|
| [`OpenEnergyPlatform/open-MaStR`](https://github.com/OpenEnergyPlatform/open-MaStR) | **AGPL-3.0** | **34.520 B** / `76a97c878c9c` (`LICENSE.md`, texto *GNU AFFERO*) | 151 | `develop` | 2026-11-18 | **el ancla.** De su código salen los **390 campos** mapeados y los **11** del plano |
| [`PyPSA/powerplantmatching`](https://github.com/PyPSA/powerplantmatching) | 🔴 **`null`** → **MIT real** | **1.078 B** / `b05785f9f18e` en **`LICENSES/MIT.txt`** | **238** | `master` | 2026-12-11 | **el caso REUSE de `T350`**: el más estrellado del pase y el campo lo da sin licencia |
| [`assume-framework/assume`](https://github.com/assume-framework/assume) | **MIT** | **1.078 B** / `b85dcd3e453d` en `LICENSES/MIT.txt` (+ `LICENSE.txt` en raíz) | 133 | `main` | 2026-12-11 | simulación de mercados; **el contrafactual que prueba el mecanismo REUSE** |
| [`open-energy-transition/earthpv`](https://github.com/open-energy-transition/earthpv) | **MIT** | 1.079 B / `042800f3c5d3` | 23 | `main` | **2026-12-12** | lee `DatumEndgueltigeStilllegung` y `EinheitBetriebsstatus`; **tocado hoy** |
| [`openego/eGon-data`](https://github.com/openego/eGon-data) | ⚠️ **AGPL-3.0** | campo (no leído por bytes — `G48-5` colindante) | 16 | `dev` | 2026-12-11 | **el mayor consumidor de los campos del plano**: 8 hits de estado, 5 de baja |
| [`oklabflensburg/open-data-api`](https://github.com/oklabflensburg/open-data-api) | **CC0-1.0** | **7.048 B** / `a2010f343487` | 6 | `main` | 2026-04-12 | API de dato abierto municipal; **la licencia más permisiva del plano** |
| [`meetunix/mastr-tool`](https://github.com/meetunix/mastr-tool) | **MIT** | **1.066 B** / `ffd19ca525c2` | 0 | `main` | 2026-11-16 | herramienta mínima: la base más limpia para construir encima |
| [`FlorianK13/verify-marktstammdaten`](https://github.com/FlorianK13/verify-marktstammdaten) | ⚠️ **LGPL-2.1** | **26.526 B** / `20c17d8b8c48` (texto *GNU LESSER*) | 1 | `main` | 2025-08-12 | **verificación** de datos del registro: el vecino más cercano a `Receta 197` |
| [`marktstammdatenregister-dev/mastr`](https://github.com/marktstammdatenregister-dev/mastr) | **MIT** | **1.073 B** / `6b02a522a63c` | 9 | `main` | 2023-11-25 | segundo en hits de campos de baja (9); **sin tocar desde 2023** |

**9 filas, 9 repos reales.** **7 licencias leídas POR BYTES** desde `raw.githubusercontent.com`
(HTTP **200** comparado con el texto, nunca inferido de `wc -c`), contra **2 rutas inventadas a
HTTP 404** en el mismo host. ⚠️ **`curl` queda confirmado como ACOTADO AL HOST** (`§247` del
`pase 47`): discrimina 200/404 en `raw.githubusercontent.com`. 🔴 **Pero los hosts primarios NO
se probaron en este pase** y no por rechazo suyo: la llamada **fue denegada por el clasificador de
la sesión** (`T353`, `G48-1`).

### 🔴 La advertencia de licencia que decide el diseño

**El ancla del plano es AGPL-3.0-or-later.** Se puede **usar** `open-MaStR` como herramienta y
**leer** su esquema; **embarcarla dentro de un entregable de cliente contagia**. Por eso el arnés
de este pase **no vendoriza un solo byte suyo** y guarda **nombres de campo** (hechos del
registro) — `vendorable()` en `compose/code/p48-registry-lateness/` lo dice en código y el
directorio acata su propia función.

**Reparto de licencias de las 9 filas: MIT 4 · AGPL-3.0 2 · CC0-1.0 1 · LGPL-2.1 1 · `null`→MIT 1.**
⇒ **El tier permisivo existe pero el ancla no está en él**, que es el patrón inverso al de la capa
agéntica (toda MIT, 6 ★).

## El sustrato de la rectificación y la conservación registral (añadido en el pase 49, 2026-12-13)

La **puerta nº 22** se compone de dos capas que **no se solapan en ningún
repo**: la del *dominio* (quien sabe qué es el Marktstammdatenregister) y la del
*mecanismo* (quien sabe mantener un histórico bitemporal). **Las dos están
abiertas y permisivas; el puente no existe.** Todas las líneas verificadas por
bytes (`raw.githubusercontent.com`) y vivas (`git ls-remote`) el 2026-12-13.

### Capa de dominio — el registro alemán

| Repo | ★ | Campo | Bytes de licencia | Veredicto | Qué aporta al plano |
|---|---|---|---|---|---|
| `github.com/OpenEnergyPlatform/open-MaStR` | 151 | `AGPL-3.0` | `LICENSE.md` **34.519 B** | 🔴 **AGPL-3.0-or-later: herramienta interna, NO entregable** | el mapa de 390 campos; **el único que lee `DatumLetzteAktualisierung`** |
| `github.com/wattbewerb/wattbewerb-mastr-db` | 2 | `NULL` | 🔴 **ninguno en 10 nombres** | 🔴 **sin licencia de verdad** (no es ceguera REUSE: se comprobó) | `04_upsert_mastr_delta.py` — **la única capa de DELTA del plano, y es inlicenciable** |
| `github.com/rl-institut/apipe` | 1 | `AGPL-3.0` | `LICENSE` **34.522 B** | 🔴 AGPL | 🥇 **`bnetza_mastr_correction_region/` — un dataset de CORRECCIÓN con nombre propio** |
| `github.com/rl-institut/digipipe` | 1 | `AGPL-3.0` | `LICENSE` **34.522 B** | 🔴 AGPL | el mismo dataset de corrección, segunda aparición |
| `github.com/marktstammdatenregister-dev/mastr` | 9 | `MIT` | `LICENSE` **1.072 B** | 🟢 **MIT** | esquema y volcado; **permisivo y sin histórico** |
| `github.com/PyPSA/powerplantmatching` | 238 | `NULL` | `LICENSES/MIT.txt` **1.077 B** | 🟢 **MIT** (ceguera REUSE del `pase 48`, reconfirmada) | conciliación de identidades entre registros |

🥇🥇 **El hallazgo de la capa de dominio es un nombre de directorio.**
`rl-institut` mantiene, en dos pipelines distintos,
`bnetza_mastr_correction_region/dataset.md`. ⇒ 📌 **La corrección del registro
alemán existe, está publicada, y vive FUERA del registro: es un dataset de
parche en un pipeline de investigación.** Nadie corrige el asiento; todos
corrigen su copia. **Y los dos pipelines son AGPL**, así que la práctica
establecida del sector **no es vendorizable**.

### Capa de mecanismo — histórico bitemporal, todo permisivo y nada energético

| Repo | ★ | Campo | Bytes | Veredicto |
|---|---|---|---|---|
| `github.com/xtdb/xtdb` | 3.114 | `MPL-2.0` | `LICENSE` **16.724 B** | ⚠️ **MPL-2.0**: copyleft débil por FICHERO. Usable sin contaminar el entregable, **pero no es MIT/Apache/BSD** |
| `github.com/pyeventsourcing/eventsourcing` | 1.693 | `BSD-3-Clause` | `LICENSE` **1.511 B** | 🟢 **BSD-3-Clause** |
| `github.com/jazzband/django-auditlog` | — | `MIT` | `LICENSE` **1.087 B** | 🟢 **MIT** |
| `github.com/imsweb/django-history-triggers` | 5 | `BSD-2-Clause` | `LICENSE` **1.315 B** | 🟢 **BSD-2-Clause**: histórico por TRIGGER de base de datos, no por ORM |
| `github.com/waymondo/hoardable` | 59 | `MIT` | `LICENSE.txt` **1.080 B** | 🟢 **MIT** |

⇒ 📌 **El único repo del censo que hace bitemporalidad de verdad —`xtdb`, 3.114
★— es también el único cuya licencia NO es de la familia que esta KB
recomienda.** No es un impedimento (MPL-2.0 aísla por fichero), **pero hay que
decirlo en la ficha y no descubrirlo en la due diligence del cliente.**

### La banda MIT de la flota, reconfirmada con nueve lecturas

`1.068` · `1.071` · `1.072` · `1.072` · `1.074` · `1.077` · `1.080` · `1.087` ·
`1.087` **B**. **Nueve ficheros MIT, nueve tamaños en la banda 1.068-1.087 B.**
⚠️ **Y una advertencia de medición propia: el MISMO fichero midió 11.342 B y
11.343 B** según si se pasaba por `printf '%s' | wc -c` (que **se come el salto
de línea final**) o se escribía a disco. **Decide por hash, nunca por longitud**
(`T351`) — y si publicas una longitud, **declara el método**, porque `automotive`
ya publicó su ancla Apache con un error uniforme de +3 B por esta misma causa.

## El corpus normativo como repositorio: la base que esta KB tenía delante y no había mirado (añadido en el pase 50, 2026-12-15)

> **El hallazgo de licencias de este pase, y sólo se ve preguntando quién es el
> AUTOR.** Durante 22 pases esta KB ha escrito que no tiene fuente normativa
> primaria porque los hosts oficiales no resuelven. **El texto íntegro del
> derecho federal alemán está en GitHub, en cinco espejos independientes, y se
> lee por `raw.githubusercontent.com` — el mismo canal con el que esta casa lee
> bytes de licencia desde el pase 28.**

| Repo | Licencia **leída por bytes** | Qué aporta | Rama | `MaStRV` | Región |
|---|---|---|---|---|---|
| [Gesetze-fuer-KI/bundesrecht](https://github.com/Gesetze-fuer-KI/bundesrecht) | 🆕 **no licenciable** — `amtliches Werk`, § 5 UrhG (`NOT_FOUND` en los 14 nombres; `UrhG` ×8 en el repo) | **El único espejo con las TRES marcas de procedencia**: `quelle`, `doknr: BJNR084210017`, `stand: Art. 1 V v. 8.10.2026`, más `builddate` | `main` | ✅ | EMEA (DE) |
| [FlorianKirmaier/deutsche-gesetze](https://github.com/FlorianKirmaier/deutsche-gesetze) | (no leída por bytes · `G50-1`) | `quelle` + `doknr` + `Stand` 8.10.2026. **Vigente y citable** | `main` | ✅ | EMEA (DE) |
| [legalize-dev/legalize-de](https://github.com/legalize-dev/legalize-de) | **LICENSE 677 B** `a35b6493b7e5` (contenido no leído · `G50-1`) | `doknr` + `stand` 8.10.2026, sin `quelle`. **Vigente y citable** | `main` | ✅ | EMEA (DE) |
| [bundestag/gesetze](https://github.com/bundestag/gesetze) | **LICENSE 1.211 B** `6b0382b16279` (contenido no leído · `G50-1`) | ⚠️ **Caducado — `Art. 9a G v. 16.7.2021`, cinco años.** Pero **lo declara**, así que es descartable | `master` | ✅ | EMEA (DE) |
| [kmein/gesetze](https://github.com/kmein/gesetze) | 🆕 **no licenciable** (`NOT_FOUND` en los 14 nombres) | 🔴 **Sin `quelle`, sin `doknr`, sin `stand`: CADUCIDAD INDETECTABLE.** El más peligroso de los cinco | `master` | ✅ | EMEA (DE) |

### Por qué `NOT_FOUND` aquí no significa «no se puede usar»

La sonda de 14 nombres de esta casa tiene **dos** estados y necesita **tres**.
`amtliche Werke` (§ 5 UrhG) están **fuera del derecho de autor**: no hay nada
que licenciar, así que la ausencia de `LICENSE` es **la respuesta correcta**.
🥇 **El error va en dirección pesimista y es el caro: la sonda hace descartar el
corpus normativo de un país entero por "sin licencia", cuando es el material más
libre del repositorio.** ⇒ 🔧 **Pregunta si el contenido es COPYRIGHTABLE antes
de puntuar un `NOT_FOUND`.**

### Y la trampa que hace a estos cinco repos peligrosos como base

| | § 9 normalizado | versión de la norma |
|---|---|---|
| `bundestag/gesetze` | 1.744 B · `9ded8835b96f` | 🔴 16.7.2021 |
| `Gesetze-fuer-KI/bundesrecht` | 1.744 B · `9ded8835b96f` | 🟢 8.10.2026 |
| `legalize-dev/legalize-de` | 1.744 B · `9ded8835b96f` | 🟢 8.10.2026 |
| `FlorianKirmaier/deutsche-gesetze` | 1.744 B · `9ded8835b96f` | 🟢 8.10.2026 |

🔴 **Convergencia perfecta entre versiones separadas por cinco años**, porque
ninguna reforma tocó el § 9. ⇒ 📌 **LA CONVERGENCIA MIDE ACUERDO, NO VIGENCIA.
Un espejo es citable porque lleva PROCEDENCIA, no porque coincida con otros.**
Gate ejecutable en `compose/code/p50-provenance-gate/` (48 aserciones, exit 0),
con el § 9 real de los cuatro espejos como `fixtures/`.

⚠️ **Lo que este pase NO puede hacer: comprobar que `quelle` apunta a donde
dice.** `gesetze-im-internet.de` está **rechazado por la política de red de la
sesión** (`HTTP 403 connect_rejected`). **La procedencia se trata aquí como una
ASEVERACIÓN COMPROBABLE POR OTRO, no como verificada** (`G50-3`, que es `G49-1`
con la causa por fin nombrada).

### Sustrato fundacional del plano, verificado este pase

Metadatos obtenidos por `search/repositories q=repo:owner/name`, **porque el
endpoint `repos/{owner}/{repo}` devuelve HTTP 403 en esta sesión** (ámbito
limitado a `gmilano/*`; sexto modo de fallo del canal).

| Repo | Licencia | ★ | Último push | Qué aporta al plano | Región |
|---|---|---|---|---|---|
| [securitybunker/databunker](https://github.com/securitybunker/databunker) | **MIT** (1.078 B `e0a47de1312e`, por bytes) | 1.501 | — | **El sustrato de supresión más maduro y permisivo que existe**: almacén de datos personales con caducidad, consentimiento y trazas. **0 hits de `"smart meter"`** | Global |
| [OpenEMS/openems](https://github.com/OpenEMS/openems) | **AGPL-3.0** | 1.671 | 2026-12-10 | Gestor de energía de referencia; en 2026 Fraunhofer ISE y FENECON publicaron sobre él la implementación abierta de comunicación con contador (jEEBus) | EMEA (DE) |
| [Grid2op/Grid2Op](https://github.com/Grid2op/Grid2Op) | **MPL-2.0** | 499 | 2026-12-14 | Entorno de control de red de RTE, acogido por LF Energy. Copyleft **por fichero**: enlazable sin contaminar | EMEA (FR) |
| [PowerGridModel/power-grid-model](https://github.com/PowerGridModel/power-grid-model) | **MPL-2.0** | 265 | 2026-12-15 | Motor de cálculo de red de Alliander | EMEA (NL) |
| [Power-Agent/PowerMCP](https://github.com/Power-Agent/PowerMCP) | **MIT** | 253 | 2026-12-14 | Servidores MCP sobre PowerWorld, PSSE y OpenDSS: la vía permisiva para que un agente toque herramienta real | North America |
| [powsybl/powsybl-core](https://github.com/powsybl/powsybl-core) | **MPL-2.0** | 199 | 2026-12-15 | Núcleo de análisis de red de RTE | EMEA (FR) |
| [OpenSTEF/openstef](https://github.com/OpenSTEF/openstef) | **MPL-2.0** | 190 | 2026-12-11 | Previsión de carga a corto plazo (LF Energy) | EMEA (NL) |
| [sylvan-energy/gridpath](https://github.com/sylvan-energy/gridpath) | **Apache-2.0** | 138 | 2026-12-15 | Planificación y operación de sistemas eléctricos | North America |
| [Power-Agent/PowerFM](https://github.com/Power-Agent/PowerFM) | **MIT** | 59 | 2026-10-24 | Modelos fundacionales de dominio eléctrico (previsión, detección de fallo, control) | North America |

⚠️ **`eclipse-volttron/volttron` da `0 ★` y push `2026-07-21`:** es el repo de la
incubación en Eclipse, **no** el histórico de PNNL. 🔧 **Un renombre
organizativo resetea las estrellas y simula abandono; busca el predecesor antes
de descartar.**
