---
industry: energy
region: Global
updated: 2026-12-24
---

# 🏭 Verticales de partida — Energy

> Plataformas verticales reales y funcionales, customizables con una capa agéntica arriba.
> Equivalentes energéticos de lo que Odoo es a ERP u OpenMRS a salud.
> Verificadas contra la GitHub REST API el **2026-11-20**.

## Pase 69 (2026-12-24) — puerta nº 42: **la plataforma de este deber es el CRM DE LA COMERCIALIZADORA, y es el primero de los cuarenta y dos planos cuya plataforma YA ESTÁ DESPLEGADA en todos los obligados — lo que falta no es instalarla, es un campo y un reloj**

### 🥇🥇🥇 El hallazgo vertical: por primera vez la plataforma no hay que elegirla

En las cuarenta y una puertas anteriores la pregunta fue *«¿sobre qué sistema se construye
esto?»*. Aquí no hay que preguntarlo: **toda comercializadora y toda distribuidora del mundo ya
tiene un sistema que guarda el teléfono y el correo del cliente.** El deber de verificar no pide
una plataforma nueva; pide **dos cosas que esos sistemas no tienen**:

1. un campo **`verified_at` con su prueba** (qué canal, qué resultado, qué fecha), y
2. un **reloj** que lo caduque y dispare la re-verificación **antes** de que haga falta.

📌 **`69-L7`: cuando la plataforma ya está desplegada, el proyecto deja de ser una implantación y
pasa a ser una MIGRACIÓN DE ESQUEMA.** Es el encargo más barato y el más difícil de vender de los
cuarenta y dos, porque no produce una pantalla nueva.

### Las plataformas reales, verificadas hoy

| Plataforma | Licencia (índice) | ★ | Push | Papel en este deber | ¿Tiene `verified_at`? |
|---|---|---|---|---|---|
| [frappe/erpnext](https://github.com/frappe/erpnext) | **GPL-3.0** | 42.448 | 2026-12-24 | El «Odoo abierto de verdad»: cliente, contacto, contrato. Base de `utility-billing` | 🔴 no |
| [odoo/odoo](https://github.com/odoo/odoo) | NOASSERTION ⚠️ | 56.660 | 2026-12-24 | CRM/ERP de referencia del prompt; `res.partner` es el padrón de contactos | 🔴 no |
| [navariltd/utility-billing](https://github.com/navariltd/utility-billing) | **AGPL-3.0** | 75 | 2026-12-16 | **El único vertical de facturación de utilities abierto** de esta KB; sobre ERPNext | 🔴 no |
| [chatwoot/chatwoot](https://github.com/chatwoot/chatwoot) | NOASSERTION ⚠️ | 41.892 | 2026-12-24 | Canal omnicanal: **es quien se entera del rebote** y hoy no se lo cuenta a nadie | 🟡 señal de entrega, sin deber |
| [openremote/core](https://github.com/openremote/core) | NOASSERTION ⚠️ | 2.243 | 2026-12-24 | Reglas de notificación por activo: el **despachador** del aviso | 🔴 no |
| [securitybunker/databunker](https://github.com/securitybunker/databunker) | **MIT** | 1.503 | 2026-12-17 | Bóveda con caducidad y traza: **el único que ya sabe caducar un dato** | 🟢 **sí, y auditable** |
| [OpenEMS/openems](https://github.com/OpenEMS/openems) | **AGPL-3.0** | 1.684 | 2026-12-23 | Lado del activo; no toca el padrón de clientes | 🔴 no |

**Siete filas reales. Ninguna fila de cabecera, ninguna de ejemplo.**

⚠️ **Tres `NOASSERTION` y no se resuelven a ojo:** `odoo/odoo` separa comunidad y *enterprise*;
`chatwoot/chatwoot` lleva un `LICENSE` **MIT con exclusión** y un `enterprise/LICENSE`
**propietario** (fixtures ya en `compose/code/p52-complaint-clock/`); `openremote/core` concatena
**172.958 B** de licencias de terceros (`69-L3`). 🔑 **Los tres son el mismo patrón: el proyecto
no tiene UNA licencia, tiene un REPARTO — y el campo `spdx_id` sólo admite un valor.**

### 🥇🥇 La combinación que no existe y que es el entregable

Las dos piezas están a un cable de distancia y **nadie las ha unido**:

> `databunker` (MIT) **ya sabe caducar un dato personal y dejar traza auditable**.
> `check-if-email-exists` (MIT, 10.679 ★) **ya sabe decir si una dirección sigue viva sin enviar
> nada**. `chatwoot` **ya se entera del rebote**.
> **Ninguno de los tres sabe qué es un cliente regulado, y ninguno habla con los otros dos.**

🔴 **Y el defecto que hereda de `68-L4` sin resolver:** la CCEE brasileña notifica *«pelos e-mails
informados pelo agente varejista»*. **Un verificador puesto sobre ese padrón comprobaría que la
dirección existe, no que pertenece al cliente.** Verificar **entregabilidad** no es verificar
**titularidad**, y el deber que importa es el segundo. Ninguna de las siete filas lo cubre.

## Pase 68 (2026-12-24) — puerta nº 41: **la plataforma de este deber es la CÁMARA DE MERCADO, y es el único de los cuarenta y un planos en que el notificador no es ni regulador, ni red, ni empresa**

### 🥇🥇🥇 El hallazgo vertical: la cámara, que no es el regulador

En el `pase 67`, cuando caía el **comercializador**, el notificador medido fue la
**distribuidora** (`67-L7`: el único actor que conoce la cartera y sobrevive). En este plano,
cuando cae el **corredor/representante**, la distribuidora **no sirve**: conoce el punto de
suministro y el comercializador, **no quién lo vendió**.

**Y aparece un cuarto actor que esta KB no había puesto nunca en el triángulo: la CÁMARA DE
COMERCIALIZACIÓN.** En Brasil, la **CCEE** notifica a los representados del agente que se
desliga (REN ANEEL 1.011/2022, con la redacción de la REN 1.081/2023). No es el regulador
(ANEEL), no es la red, no es una empresa: **es la cámara de liquidación del mercado.**

| Capa | Quién es | Por qué es la plataforma del deber |
|---|---|---|
| **Cámara de mercado** | **CCEE** (Brasil) | 🥇 Tiene el **padrón de representación** — la única tabla del mundo que dice qué consumidor cuelga de qué agente |
| Regulador | ANEEL | Revoca la outorga y **notifica a la cámara**, no al cliente |
| Red | Distribuidora | **Fallback de suministro**, no notificadora |
| Agente | Comercializador varejista | **El que se cae** |

### ⚠️ Y el defecto de la única plataforma que existe

El manual de varejista de la CCEE dice que la cámara notifica a las unidades consumidoras
**«pelos e-mails informados pelo agente varejista»**. 🔴 **El canal del aviso se alimenta de
datos que aporta el propio agente que está siendo desligado.** 📌 **`68-L4`: el deber está bien
escrito y su ejecución cuelga del actor con menos incentivo a mantener la lista correcta. Quien
produzca esto necesita verificación independiente del contacto ANTES de que haga falta usarlo,
no después.**

### Las plataformas customizables, verificadas en este pase

| Plataforma | Licencia (leída cruda) | Bytes · `sha256₁₂` | Papel |
|---|---|---|---|
| [`apache/ofbiz-framework`](https://github.com/apache/ofbiz-framework) | **Apache-2.0** | — | ERP con jerarquía de partes y contratos: **modela representante ≠ suministrador** |
| [`SuiteCRM/SuiteCRM`](https://github.com/SuiteCRM/SuiteCRM) | 🔴 **AGPL-3.0** | **34.539** · `479c172a4f4e` (`master/LICENSE.txt`) | **Se comercializa PARA utilities** y es copyleft fuerte. ⚠️ **Segunda pieza que `67-L5` rescata: sólo existe como `.txt`.** Decirlo en la propuesta, no en la auditoría. |
| [`eclipse-volttron/volttron-core`](https://github.com/eclipse-volttron/volttron-core) | **Apache-2.0** | — | Carril del DOE donde corre el agente |
| [`diegonerii/Dados-Abertos-Setor-Eletrico-Brasileiro`](https://github.com/diegonerii/Dados-Abertos-Setor-Eletrico-Brasileiro) | **MIT** | 1.053 · `9a859e28bd7f` | **El acceso al padrón** de la única región con el deber |

🔑 **Ninguna de las cuatro tiene el campo `notice_sent_at`**, igual que en el `pase 67`. **Dos
planos consecutivos y siete plataformas: el campo que convierte el deber en auditable no existe
en ninguna.**

### 🔴 Lo que NO es la plataforma de este deber

- **El CRM del corredor.** El corredor es quien se cae; su CRM se cae con él.
- **La distribuidora.** No sabe quién vendió el contrato. Es la diferencia exacta con el
  `pase 67`, y es la razón de que `67-L7` **no se transfiera** a este plano.
- **Un marketplace de corredores.** En las cuatro regiones el cliente **no se reasigna a otro
  corredor**: se queda con su comercializador o cae al suministro regulado.

## Pase 67 (2026-12-24) — puerta nº 40: **la plataforma de este deber es la DISTRIBUIDORA, y es el único actor del triángulo que sobrevive a la muerte del agente**

### 🥇🥇🥇 El hallazgo vertical: el notificador no es ni el regulador ni el principal

En Nueva York, el deber de avisar al cliente de que su comercializador ha dejado de serlo
**no recae en el comercializador ni en la Comisión**: recae en la **distribuidora**. Las
*Uniform Business Practices* obligan a que **la distribuidora notifique a los clientes del ESCO
cualquier revocación de elegibilidad** decretada por el Departamento.

📌 **`67-L7`: el notificador es el único actor que (a) sabe qué clientes estaban en la cartera
del agente y (b) sigue existiendo cuando el agente desaparece.** El principal puede estar en
concurso; el regulador no tiene la lista de clientes; la red tiene las dos cosas, porque el
punto de suministro es suyo. 🔑 **Por eso la plataforma de este deber no es un CRM del
comercializador: es el sistema de la distribuidora, y eso cambia quién es el cliente de la
intervención.**

### Y el «sucesor» no es un agente: es el monopolio

Las cuatro figuras medidas —*default service* (EE. UU.), *Supplier of Last Resort* (Reino
Unido), *Retailer of Last Resort* (Australia), *leveransskyldig sistahandsleverantör*
(Suecia)— **no traspasan la cartera a otro agente: la devuelven al suministro regulado.**
⚠️ **La cartera no se mueve de lado, cae hacia abajo.** Quien diseñe producto para este plano
no está construyendo un mercado secundario de carteras: está construyendo **una vía de caída**.

### Las plataformas reales, y sus licencias leídas

| Plataforma | Licencia (fuente) | ★ | Qué aporta a este plano | Advertencia |
|---|---|---|---|---|
| [apache/ofbiz-framework](https://github.com/apache/ofbiz-framework) | **Apache-2.0** (API) | 1.190 | ERP+CRM completo: cartera, contratos, partes y el libro al que reasignar | — |
| [odoo/odoo](https://github.com/odoo/odoo) | 🔴 **AGPL-3.0** (`LICENSE`, **43.529 B**, `abc09dad5f84`) | 56.658 | El CRM de referencia del enunciado de esta KB | ⚠️ **Ver abajo: la API decía `NOASSERTION`** |
| [frappe/erpnext](https://github.com/frappe/erpnext) | **GPL-3.0** (API) | 42.438 | ERP alternativo, gran comunidad | ⚠️ Copyleft fuerte |
| [openremote/openremote](https://github.com/openremote/openremote) | **AGPL-3.0** (`LICENSE.txt`, **172.958 B**, `c6b373c3f20f`) | — (`422`) | Plataforma IoT de activos y usuarios | ⚠️ AGPL **y** repo que la API niega |
| [OpenEMS/openems](https://github.com/OpenEMS/openems) | **AGPL-3.0** (API) | 1.684 | Sistema de gestión energética de referencia en EMEA | ⚠️ AGPL-3.0 |
| [opentaps/opentaps_seas](https://github.com/opentaps/opentaps_seas) | **LGPL-3.0** (API) | 87 | El puente histórico ERP → energía (*Smart Energy Applications Suite*) | ⚠️ **Sin push desde 2024-02-07** |
| [eclipse-volttron/volttron-core](https://github.com/eclipse-volttron/volttron-core) | **Apache-2.0** (API) | 20 | Bus de agentes del DOE, MODBUS/BACnet | Comunidad pequeña |

### 🥇🥇 **ODOO ES AGPL-3.0, Y ESO IMPUGNA EL ENUNCIADO DE ESTA KB**

El encargo de esta KB pide «plataformas como **Odoo** (ERP)» **y** «foco en MIT / Apache 2.0 /
BSD». **Las dos cosas no se pueden cumplir a la vez.** Leído byte a byte: `odoo/odoo` es
**AGPL-3.0**, 43.529 B. Y la API de GitHub lo devuelve como **`NOASSERTION`**, de modo que
quien se fíe del campo no ve ni la licencia ni el problema.

🔑 **Es el mismo defecto que `automotive` midió en su `§665` con `VSS` (MPL-2.0, excluido por
el filtro MIT/Apache/BSD pese a ser el artefacto más útil del plano), y esta vez cae sobre el
ejemplo CANÓNICO del propio enunciado.** 📌 **`67-L8`: el filtro de licencias de esta KB no
selecciona las plataformas que Globant puede usar; selecciona las que puede usar SIN ABOGADO.
Son dos conjuntos distintos y confundirlos ha costado ya dos industrias.** La recomendación
honesta es publicar la obligación al lado de la fila, no esconder la fila.

### 🔴 Y una ausencia que importa más que cualquier fila

**Ninguna de las siete plataformas tiene una noción de «mi comercializador ya no lo es».**
Tienen partes, contratos, estados de contrato y bajas — pero la baja es siempre **del cliente o
del contrato**, nunca **del intermediario que seguía existiendo en la factura**. Es la misma
asimetría que el `pase 61` midió para la devolución de dinero: **saben cerrar la relación con
el cliente y no tienen vocabulario para que la relación se cierre POR DETRÁS del cliente.**

## Pase 66 (2026-12-23) — puerta nº 39: **la plataforma de este deber es un FORMULARIO, y la región que mejor lo especifica entrega el padrón a un CONTRATISTA PRIVADO**

La pregunta del encargo —¿hay una plataforma vertical, tipo Odoo, customizable con IA
encima?— aquí tiene una respuesta que el `pase 65` no podía dar: **sí hay objeto, y no es un
producto ni un registro abierto: es un EXPEDIENTE DE ACREDITACIÓN y, donde está mejor
construido, lo opera una empresa bajo contrato.**

| Candidato a «plataforma» | Qué es realmente | Licencia | ¿Customizable con IA encima? |
|---|---|---|---|
| *BC registry Portal* (India, IBA/RBI) | **El mejor objeto del plano**: registro central con fecha de alta, **inactivación a los 60 días sin login ni transacción**, reactivación previa diligencia debida, y baja; actualización **«near real-time»**. Directrices de **2026-12-15**, vigor **2027-04-01** | n/a (acto administrativo) | 🟡 **El esquema es conocido y es el más rico de las cuatro regiones — pero sigue sin constar si el público puede consultarlo (`G65-1`, SIGUE ABIERTA)** |
| **Form Tech08 de ZERA** (Zimbabue) | 🆕 **Registro de agentes de contadores de prepago**, bajo el *Statutory Instrument 85 of 2018*. Expediente con certificado de incorporación, prueba de financiación, prueba de local y declaración anticorrupción; se presenta **por correo electrónico** | n/a (acto administrativo) | 🔴 **No hay objeto digital: la «plataforma» es un PDF y un buzón de correo** |
| `relação dos agentes de comercialização` de ANEEL (Brasil) | Deber de divulgación con contenido mínimo tasado (REN nº 1174 de 27/10/2026, inciso VI) | n/a (acto administrativo) | 🟢 Sí — pero **la periodicidad de actualización NO consta** (`G66-1`) |
| Registro de la *Electricity Authority* (Nueva Zelanda) | Part 11 del *Electricity Industry Participation Code 2010*: el **registry manager** mantiene el registro «*updated in accordance with this Code*» | n/a | 🔴 **Lo opera Jade Software Corporation Ltd bajo contrato: propietario.** Y registra **ICP** (puntos de conexión), no agentes |
| Padrón del CBN (Nigeria) | «*Principals **shall** publish an updated list*» — **sin plazo**. Lo único con cadencia es el registro de UBICACIONES, actualizado «*whenever relocation is approved*», con aviso previo de **30 días** | n/a | 🔴 **No: la única cadencia escrita es por EVENTO y sobre la dirección, no sobre el estado del agente** |
| [apache/fineract](https://github.com/apache/fineract) | Plataforma bancaria de la ASF — `staff` 378, `isActive` 307, `suspend` 23 | **Apache-2.0** | 🟢 **Sí, y es el único candidato de SOFTWARE del plano** — falta exponer la plantilla y añadir fecha de baja |
| [openMF/web-app](https://github.com/openMF/web-app) + [mifos-x-field-officer-app](https://github.com/openMF/mifos-x-field-officer-app) | UI de Mifos X y app del oficial de campo | **MPL-2.0** | 🟢 Sí — **copyleft débil: conviene decirlo antes de que lo descubra el cliente** |

### 🥇🥇🥇 La inversión que define el pase: **el deber de VERIFICAR se le pasa al cliente, y la superficie para verificar no se construye**

- **ZESA (Zimbabue) instruye al consumidor**: compre contadores **sólo a proveedores
  aprobados por ZERA** del esquema CSPMS.
- **La PUC de Pensilvania instruye al consumidor**: pida identificación y denuncie al
  1-800-692-7380.
- **En ninguno de los dos casos se halló un padrón consultable** con el que el consumidor
  pueda cumplir la instrucción que se le da.

🔑 **`66-L7`: dos reguladores de energía, en dos continentes, trasladan al cliente el deber de
comprobar contra una lista que no publican.** No es un hueco de datos abiertos: es un deber
**imposible de cumplir tal y como está escrito**. **Y es el argumento comercial más limpio
que este plano produce**, porque el producto que lo cierra —publicar el padrón que el
regulador ya tiene en su expediente— es pequeño, barato y lo pide el propio texto del
regulador.

### 🔴 Lo que NO se pudo establecer, y hay que decirlo antes que un cliente lo descubra

- **El texto primario de ANEEL no se pudo leer.** `legisweb.com.br` y `ccee.org.br` no
  resuelven desde esta sesión (`ENOTFOUND`, dos hosts). **La periodicidad brasileña y el
  `descredenciamento` quedan SIN ESTABLECER, no negados** (`G66-1`).
- **ZERA: no consta procedimiento de suspensión ni de revocación**, ni si publica registro
  consultable de agentes acreditados (`G66-2`).
- **`G65-1` sigue abierta** tras el gasto de las dos consultas que el sobre le asignó.

## Pase 65 (2026-12-23) — puerta nº 38: **la plataforma de este deber NO es software: es el PADRÓN DEL REGULADOR, y la única región que lo tiene abierto lo abrió para otra cosa**

La pregunta del encargo —¿hay una plataforma vertical, tipo Odoo, que se pueda customizar
con IA encima?— tiene aquí una respuesta **negativa y con mecanismo**: el objeto que habría
que customizar no es un producto, es un **registro público**, y su dueño es un regulador.

| Candidato a «plataforma» | Qué es realmente | Licencia | ¿Customizable con IA encima? |
|---|---|---|---|
| Padrón de super-agentes del CBN (Nigeria) | Obligación del PRINCIPAL de publicar en SU web (§ 10.2). **No hay registro central descargable**: una revisión de oct. 2026 no halló lista descargable de super-agentes en la web del CBN | n/a (acto administrativo) | 🔴 **No: no existe el objeto**. Hay tantos padrones como principales. |
| `relação dos agentes de comercialização` de ANEEL (Brasil) | Deber de divulgación con **contenido mínimo tasado** (contacto; clasificación; nº de consumidores), REN nº 1174 de 27/10/2026 | n/a (acto administrativo) | 🟢 **Sí, y es el mejor objetivo del plano**: el contenido está especificado, así que el esquema es conocido antes de escribir una línea. |
| *BC registry Portal* (India) | Registro central con fechas de alta, inactivación, reactivación y baja de cada BC | n/a | 🟡 **Desconocido**: no consta si el público puede consultarlo. **Laguna declarada `G65-1`.** |
| *BC Agent finder* de Bank of Baroda | **Un localizador de agentes REAL y en producción**, con `BC Agent ID`, sucursal de enlace y distrito | propietario | 🟡 Es el artefacto que el plano buscaba — **y es VOLUNTARIO**, en la región donde la norma sólo dice «*may*». |
| [bjorn2404/jQuery-Store-Locator-Plugin](https://github.com/bjorn2404/jQuery-Store-Locator-Plugin) | Localizador genérico sobre Google Maps | **MIT** (concesión `1`) | 🟢 Sí, pero **no trae una sola línea que sepa qué es un agente regulado**. |
| [diegonerii/Dados-Abertos-Setor-Eletrico-Brasileiro](https://github.com/diegonerii/Dados-Abertos-Setor-Eletrico-Brasileiro) | Librería de datos abiertos ANEEL/ONS/CCEE | **MIT** (concesión `1`) | 🟢 Sí — **es el cliente natural del padrón de REN 1174, y todavía no lo lee.** |

### 🥇🥇 La inversión que define el pase: la región que lo MANDA no lo ha construido, y la que lo PERMITE sí

- **Nigeria (EMEA) lo MANDA** — «*Principals **shall** publish an updated list of all their
  Agents on their websites*» — y el regulador **no publica padrón descargable propio**.
- **India (APAC) sólo lo PERMITE** — la información sobre BC y sub-agentes «***may** be placed
  on the bank's website*» — y un banco, **Bank of Baroda, construyó el buscador igualmente**.

📌 **El deber vinculante no produjo el artefacto y el deber potestativo sí.** Es el
contrapunto exacto de `64-L10` (*la mecanizabilidad del deber no predice la oferta; la
predice si el obligado escribe software*): aquí **ambos obligados escriben software**, y lo
que decidió fue otra cosa. 🔑 **`65-L6`: lo que predice el artefacto no es la fuerza del
deber sino si el obligado ya tiene un CANAL DE CARA AL CLIENTE donde encaje.** Un banco con
app y buscador de sucursales añade una pestaña; un principal de agentes sin canal propio
cumple subiendo un PDF.

🔴 **Y hay un tercer diseño que no es ni uno ni otro: Portugal.** El deber lo cumple **el
regulador**, cuya herramienta gratuita de comparación muestra «*an updated list of all
registered aggregators*». **Tres arquitecturas para un mismo deber —principal publica,
distribuidora publica, regulador publica— y la elección cambia por completo quién es el
cliente de una intervención de Globant.**

## Pase 64 (2026-12-22) — puerta nº 37: **la plataforma del sector YA TIENE un subsistema de documento de identidad, y está enchufado al CLIENTE mientras el deber cuelga del AGENTE**

### 🥇🥇🥇 Titular: no hay que construir el subsistema, hay que RE-APUNTARLO

Censo de tokens sobre `EnAccess/micropowermanager` (**MIT**, 1.075 B · `faa4d3a57182`,
`refs=35`), con `search/code`:

| Token | `total_count` | Resuelto a FICHEROS | Lectura |
|---|---|---|---|
| `agent` | **358** | — | El agente existe y es de primera clase |
| `id card` | **192** | 🔴 **1 fichero** | `src/backend/app/Plugins/BulkRegistration/Test/Feature/test-files/test.csv` |
| `national id` | **47** | 🔴 **0 ficheros** | El canal da recuento y **lista vacía** |
| `inactive` | 30 | — | Hay noción de inactividad… del **medidor**, no del agente |
| `onboarding` | 28 | — | Alta… de **cliente** |
| `verification` | 20 | — | — |
| `dormant` | 5 | — | — |
| `kyc` | **1** | — | — |
| `attestation` · `biometric` · `exclusivity` | **0** | — | Vocabulario del deber: **ausente** |
| **`agent kyc` (co-ocurrencia)** | 🔴 **0** | — | 🥇 **La medida que decide: las dos mitades NUNCA se tocan** |

📌 **El subsistema de documento de identidad EXISTE** (`BulkRegistration`, alta masiva con
columna de documento) **y está construido para el CLIENTE que se conecta a la mini-red.**
El deber de la puerta nº 37 cuelga del **AGENTE que vende**. ⇒ **La receta no es
«construir verificación de identidad en micropowermanager»: es RE-APUNTAR el plugin
`BulkRegistration` al padrón de agentes.** Es integración, no reescritura — y es el
cuarto pase consecutivo en que esta plataforma permite integrar en vez de reescribir.

### 🔴 Dos defectos del canal medidos aquí, y apuntan en direcciones OPUESTAS

- **`id card` = 192 «resultados» que viven en UN SOLO FICHERO, y es un FIXTURE DE TEST.**
  `search/code` cuenta **COINCIDENCIAS, no ficheros**. ⇒ **`64-L9`: un censo de tokens
  sobre `search/code` que no resuelve a RUTAS fabrica una PRESENCIA.** Es el espejo exacto
  del defecto que el `pase 63` publicó («una sonda única a la raíz de un monorepo fabrica
  una AUSENCIA»): **la misma herramienta fabrica las dos cosas, según se lea el recuento
  o la lista.**
- **`national id` = 47 de recuento y `.items[]` VACÍO** para la misma consulta en el mismo
  minuto. ⇒ **El recuento y la lista del mismo endpoint se contradicen**, y la lista es la
  que se puede verificar. **Se publica la contradicción, no se elige el número cómodo.**

### Las plataformas verticales de esta puerta

| Plataforma | Licencia (bytes) | ★ | Qué aporta a la puerta nº 37 |
|---|---|---|---|
| [apache/fineract](https://github.com/apache/fineract) | **Apache-2.0** en `APACHE_LICENSETEXT.md` (749 B · `1420334db7dc`) | 2.748 | 🥇 Núcleo bancario con jerarquía de oficinas y *teller*: **el padrón de agentes ya está modelado** |
| [openMF/mifos-x-field-officer-app](https://github.com/openMF/mifos-x-field-officer-app) | **MPL-2.0** en `LICENCE` (4.886 B · `b9aa300122f3`) | 248 | La app del oficial de campo = **el sub-agente, con su sesión y su login** |
| [opencrvs/opencrvs-core](https://github.com/opencrvs/opencrvs-core) | **MPL-2.0 por fichero** (18.493 B · `3a95b3dd8960`) | 125 | Registro civil: la fuente contra la que se contrasta el nombre |
| [mosip/mosip](https://github.com/mosip/mosip) + [mosip/esignet](https://github.com/mosip/esignet) | **MPL-2.0** (16.724 B · `4b89d4518bd1`, byte-idénticas) | 90 / 44 | Identidad nacional + OIDC: **la forma de la que BVN, NIN y Aadhaar son instancias** |
| [EnAccess/micropowermanager](https://github.com/EnAccess/micropowermanager) | **MIT** (1.075 B · `faa4d3a57182`) | — | La plataforma del sector; aporta el agente y el plugin de alta |
| [openMF/mifosX-PGS_v2](https://github.com/openMF/mifosX-PGS_v2) | **MPL-2.0**, talón de 192 B (`d186aa11e4c5`) | 1 | 🥇🥇 **PAYGo Solar sobre Mifos: la ÚNICA junta explícita energía↔banca de agentes del corpus** |

### 🔵 Nota sobre el ERP generalista, y una corrección heredada que NO se repite

El barrido genérico del prompt («`open source platform energy ERP CRM MIT Apache`»)
devolvió de nuevo Odoo, ERPNext, Huly y Krayin. ⚠️ **Esta KB ya midió en bytes que la
prosa de esos listículos se equivoca con dos de ellos** (Huly se publica como
**EPL-2.0** y no Apache-2.0; Odoo como **LGPL-3.0** y no «GPL v3»), y `automotive` volvió
a re-publicar el error en su pase 51. **Aquí no se re-publica: no se añade ninguna fila de
ERP generalista a este plano, porque ninguno de los cuatro toca el padrón de agentes.**
`opentaps`, el único ERP del resultado que es ENERGÉTICO, **no declara licencia en los
resultados y no se le midió el fichero: queda como `G64-7`, hueco declarado.**


## Pase 63 (2026-12-18) — puerta nº 36: **la plataforma vertical del sector y la oferta de cascada comparten RUNTIME, y es la única razón por la que esta puerta tiene integración y no reescritura**

**El hallazgo de alcance:** `EnAccess/micropowermanager`, la plataforma vertical del
sector energético de acceso, corre **`php ^8.5` con `laravel/framework ^12.0`**
(`src/backend/composer.json`, **200**). Y la cuenca de oferta de la comisión en cascada
—afiliación y MLM— es, mayoritariamente, **PHP y Laravel**.

🥇 **Es la primera vez en 36 puertas que la plataforma del sector y la cuenca de oferta
del deber comparten gestor de paquetes.** No es una coincidencia estética: significa
`composer require` en vez de un servicio nuevo con su propia base de datos.

| Plataforma | Papel vertical | `code_licence` (bytes, `sha256₁₂`) | Runtime declarado | ¿Convive con `micropowermanager`? |
|---|---|---|---|---|
| [`EnAccess/micropowermanager`](https://github.com/EnAccess/micropowermanager) | 🥇 **La vertical del sector**: clientes, tarifas, medidores, recibos, cuenta y comisión del agente | **MIT**, 1.076 B, `220c78efbfee`, **sin reserva leída** | `php ^8.5`, `laravel/framework ^12.0` | — (es el anfitrión) |
| [`jobmetric/laravel-affiliate`](https://github.com/jobmetric/laravel-affiliate) | Paquete de afiliación y comisión para Laravel | **MIT**, 1.098 B, `a51405f870c5`, **sin reserva leída** | `php >=8.0.1`, `laravel/framework >=9.19` | 🟢 **SÍ** |
| [`nepster-web/php-mlm-matrix`](https://github.com/nepster-web/php-mlm-matrix) | Librería de plan matricial con **profundidad y anchura parametrizadas**, agnóstica de framework | **MIT**, 1.098 B, `68c5bf1ff7aa`, **sin reserva leída** | `php >=7.2` | 🟢 **SÍ, y con cualquier runtime PHP** |
| [`keithbrink/affiliates-spark`](https://github.com/keithbrink/affiliates-spark) | Afiliados para Laravel Spark | **MIT**, 1.077 B, `78495cb11bd7`, **sin reserva leída** | `illuminate/database >=5` | ⚠️ **Restricción abierta sin tope: no se afirma compatibilidad** |
| [`voidnerd/MLM-Solution`](https://github.com/voidnerd/MLM-Solution) | Plataforma MLM completa en Laravel, **88★** | **MIT**, 1.072 B, `4da01f031054`, **sin reserva leída** | `laravel/framework 5.7.*`, `php ^7.1.3` | 🔴 **NO: siete versiones mayores por detrás** |

🥇🥇 **La fila más estrellada es la única que NO entra.** 📌 **En una decisión de
plataforma vertical, la restricción de versión del `composer.json` es un dato DURO y las
estrellas son un dato BLANDO; cuando se contradicen, gana el manifiesto.**

🔴 **Y lo que NINGUNA de estas verticales trae:** el plan de compensación. Las seis
piezas que implementan `binary`, `unilevel`, `upline` y `downline` **no tienen fichero de
licencia** (siete grafías → 404 en las seis), de modo que **la aritmética del reparto es
la única parte de esta puerta que hay que escribir dentro de casa**.

## Pase 62 (2026-12-18) — puerta nº 35: **la plataforma vertical del sector ya trae la cuenta del comercio, y la trae como mecanismo de EJECUCIÓN, no de reporte**

[`EnAccess/micropowermanager`](https://github.com/EnAccess/micropowermanager) — **MIT**,
`LICENSE`, 1.076 B, `220c78efbfee`, **sin reserva leída**, `data_terms` n/a, `main`,
refs=1.060 — es la plataforma vertical de este plano, y su documentación
(`docs/usage-guide/agents/commission-and-balance.md`, leída por `raw`) publica el modelo
entero.

### 🥇🥇🥇 DOS cuentas, no una, y apuntan en sentidos opuestos

- **`Balance`** — *«the amount of company money the agent currently holds»*. Cada venta
  **SUMA** (el agente ha recaudado efectivo de la empresa); el recibo de liquidación
  **RESTA**. **Es lo que el agente DEBE a la empresa.**
- **`Commission`** — *«the commission the agent has earned but not yet been credited»*.
  **Es lo que la empresa DEBE al agente**, y *«is kept strictly separate from the balance
  until a receipt is created»*.

📌 **Modelar al comercio como contraparte no es abrirle UNA cuenta: es abrirle DOS
pasivos enfrentados y prohibir que se toquen hasta el acto de liquidación.** Una sola
cifra neta destruye la información que el deber necesita.

### 🥇🥇🥇 El `risk balance` RECHAZA LA VENTA — y es el mismo mecanismo que el tope del banco central

*«The **risk balance** is the ceiling the balance may not rise above — the maximum amount
of company money an agent is allowed to hold before they must transfer it back.»* Cuando
una venta en efectivo lo superaría, **la aplicación la RECHAZA** con *«Risk balance
exceeded»* y el agente **no puede seguir cobrando**.

🥇🥇 **Compárese con el deber vinculante de EMEA:** el **CBN de Nigeria** fija un **tope
diario acumulado de cobro de ₦1,2 M por agente**, en vigor desde el **1 de abril de 2026**.
📌 **Un regulador y una plataforma de código abierto inventaron POR SEPARADO el mismo
mecanismo: un techo sobre el dinero ajeno que el comercio puede retener, que BLOQUEA la
operación al superarse. La cuenta del comercio no es un constructo de REPORTE: es un
constructo de EJECUCIÓN.** Es la primera vez en 35 puertas que esta casa encuentra una
norma y un repositorio convergiendo en la misma primitiva sin conocerse.

### El neteo vuelve a ser el remedio, igual que en la puerta nº 34

Al liquidar, *«their earned commission is credited to them as an explicit **Payout** entry
… and the cash they actually hand over is the amount collected minus that commission»*.
📌 **Efectivo entregado = recaudado − comisión. El `pase 61` midió que el remedio del
doble cobro era NETEO y no cobro; aquí el neteo es además el acto NORMAL de liquidación.**

### 🔴 Dos trampas de integración que la documentación publica y que cuestan dinero

1. **La comisión es una FRACCIÓN entre 0 y 1, no un porcentaje.** *«`0.1` means 10%»*, y
   el aviso es explícito: *«Entering `10` to mean "10%" is interpreted as 1000%, and `50`
   becomes 5000%»*. 📌 **El `pase 56` concluyó que la variable decisiva era la UNIDAD en
   que está escrita la cantidad. Aquí la misma lección aparece en un artefacto, con
   aviso del propio autor y un factor de error de 100×.**
2. **El SIGNO del saldo cambió de significado en la versión 0.1.34.** *«Prior to version
   0.1.34, an agent holding company cash was displayed as a negative balance. It is now
   shown as a positive "money held" figure»*. 📌 **Quien integre contra datos anteriores
   a 0.1.34 los leerá invertidos. Una migración semántica de un campo de libro mayor,
   publicada — y la clase de detalle que no aparece en ninguna consultoría.**

### 🥇🥇🥇 Y la frase que explica el plano entero

*«A payment the customer makes from their own phone through a payment provider (for
example mobile money) goes straight to the company. **The agent never holds that money,
so it does not add to their balance.**»*

📌 **La cuenta del comercio es función del RAÍL DE PAGO, no del sector ni de la región.
Raíl en efectivo → contraparte con saldo, techo de riesgo y neteo de comisión. Raíl
digital → la contraparte DESAPARECE, y con ella el deber entero.**

## Pase 61 (2026-12-18) — puerta nº 34: **las dos plataformas de referencia saben DEVOLVER a un cliente y REVERTIR su propio asiento; ninguna tiene un solo token para RECUPERAR dinero de una contraparte ya pagada**

**Plataformas reales, re-interrogadas hoy con la pregunta de esta puerta: ¿saben impedir
que DOS comercios redentores cobren el mismo instrumento, y recuperar lo ya pagado al
equivocado?** Recuentos del índice de `search/code` (deuda 6: *«no indexado» ≠ «no
presente»*; las tres plataformas están indexadas y por eso los recuentos son comparables
entre sí). `default_branch` medido con `--symref` **antes del primer byte**.

| Plataforma | Licencia leída por bytes | Rama | `refund` | `refunded` | `reversal` | `reversed` | `settle` | `settled` | `settlement` | **`chargeback`** | **`clawback`** | **`recoup`** | ¿Sabe RECOBRAR de una contraparte? |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| [`odoo/odoo`](https://github.com/odoo/odoo) | **MIT**, `LICENSE`, 43.529 B, `abc09dad5f84` | 🔴 **`20.0`** | 🟢 **2.404** | 🟢 **381** | 🟢 368 | 🟢 490 | 🟢 589 | 🟢 186 | 245 | 🔴 **0** | 🔴 **0** | 🔴 **0** | 🔴🔴 **No. Sabe devolver y revertir; no sabe recobrar** |
| [`EnAccess/micropowermanager`](https://github.com/EnAccess/micropowermanager) | **MIT**, `LICENSE`, 1.076 B, `220c78efbfee` | `main` | ⚠️ **2** | 🔴 **0** | 🔴 **0** | — | 45 | 26 | 9 | 🔴 **0** | 🔴 **0** | 🔴 **0** | 🔴🔴 **No, y además casi no sabe devolver: `refund` 2** |
| [`gridsingularity/gsy-e`](https://github.com/gridsingularity/gsy-e) | **AGPL-3.0**, `LICENSE`, 34.523 B, `0d96a4ff68ad` | 🔴 **`master`** | — | — | — | — | — | — | 72 | 🔴 **0** | 🔴 **0** | — | 🔴 **Fuera de foco (AGPL) y fuera de plano**: sus 72 son el DESVÍO |

### 🥇🥇🥇 El resultado que decide el producto: la asimetría no es anular/reemitir, es ADENTRO/AFUERA

El `pase 60` midió en Odoo `voided` **210** contra `reissue` **3** y concluyó que la
mitad a construir era el sustituto. Hoy la misma plataforma mide **`refund` 2.404** y
**`chargeback` 0 · `clawback` 0 · `recoup` 0**.

📌 **Las dos mediciones son el mismo hallazgo visto dos veces: la ERP industrializa
todo acto cuyo sujeto es ELLA MISMA o su CLIENTE —anular su asiento, devolver al
cliente, revertir su apunte— y no tiene vocabulario para ningún acto cuyo objeto sea
una CONTRAPARTE a la que ya pagó.** 🥇 **Con n=2 en dos puertas distintas y dos pares de
tokens distintos, esto deja de ser una laguna del plano y pasa a ser una propiedad
estructural de la pila abierta: el software de gestión abierto está escrito desde el
punto de vista del titular del libro, nunca desde el de la relación con el canal.**

### 🥇 Y la plataforma del sector es la más débil de las tres, por tercer pase consecutivo

`EnAccess/micropowermanager` mide **`refund` 2** y **`refunded` 0** — y el `0` se
**re-consultó** porque la primera sonda devolvió **cadena vacía, no cero**. 📌 **Una
sonda vacía no es un cero medido; se repite o se declara no establecida. Aquí se
repitió y dio 0.** La plataforma del sector *offgrid* no sabe devolver dinero, no
digamos recobrarlo: lo que sabe es cobrar y entregar kWh.

### ⚠️ Lo que NO se pudo medir, dicho y no rellenado

No hay plataforma vertical abierta de **gestión del canal de canje** (el equivalente a
Odoo para un PayPoint). La búsqueda `energy voucher merchant settlement` devolvió **0**
en todo GitHub (`#406`). **No se inventa una fila: la casilla queda vacía y medida.**

## Pase 60 (2026-12-18) — puerta nº 33: **la plataforma del sector repite la trampa del pase anterior con otra palabra, y la forma CONJUGADA la desarma: `void` 1.048 son tipos de retorno de PHP y `voided` es CERO**

**Plataformas reales, re-interrogadas hoy con la pregunta de esta puerta: ¿saben
ANULAR un vale ya emitido y EMITIR UN SUSTITUTO enlazado al original?** Recuentos del
índice de `search/code` (deuda 6: *«no indexado» ≠ «no presente»*; aquí ambas están
indexadas y por eso los recuentos son comparables entre sí).

| Plataforma | Licencia leída por bytes | Rama | `void` | **`voided`** | `reissue` | `reissued` | `replacement` | `stolen` | ¿Sabe REEMITIR? |
|---|---|---|---|---|---|---|---|---|---|
| [`EnAccess/micropowermanager`](https://github.com/EnAccess/micropowermanager) | **MIT**, `LICENSE`, 1.076 B, `220c78efbfee` | `main` | 🔴 **1.048** | **0** | 1 | 1 | 6 | **0** | 🔴🔴 **No, y vuelve a engañar igual que el pase anterior** |
| [`odoo/odoo`](https://github.com/odoo/odoo) | **MIT**, `LICENSE`, 43.529 B, `abc09dad5f84` | 🔴 **`20.0`** | 3.036 | 🟢 **210** | ⚠️ **3** | ⚠️ 1 | 🟢 **164** | 🟢 69 | ⚠️ **Sabe ANULAR, casi no sabe REEMITIR** |

### 🥇🥇🥇 La trampa, por segunda vez en el mismo repositorio y con otra palabra

El `pase 59` midió aquí **`bearer` 43** y resultaron ser cabeceras HTTP. Hoy mide
**`void` 1.048** y resultan ser **tipos de retorno de PHP**. 📌 **Dos pases, dos tokens
del plano, el mismo artefacto, el mismo modo de fallo. Con n=2 esto se asciende de
anécdota a regla de la casa: en una plataforma escrita en un lenguaje tipado, todo token
del plano que sea PALABRA RESERVADA devolverá el lenguaje y nunca el dominio.**

🥇 **Y la regla trae su propio remedio, que es barato: medir la forma CONJUGADA.**
`voided` no es palabra reservada de ningún lenguaje. **`voided` = 0** en la plataforma
del sector y **210** en Odoo. Una consulta más, y la ambigüedad desaparece entera.

### 🥇🥇 El resultado que de verdad decide el producto: la asimetría anular/reemitir

Odoo —que el `pase 59` coronó por conocer el ciclo de canje completo (`voucher` 124,
`redeem` 78, `expiry` 663, `reconcil` 544)— dice **`voided` 210** y **`reissue` 3**.

🔴 **La ERP generalista de referencia tiene la anulación industrializada y la reemisión
prácticamente vacía.** Y la plataforma del sector no tiene ninguna de las dos
(`voided` 0, `reissue` 1). 📌 **Luego la costura de esta puerta no está donde la
intuición la pone.** La intuición dice *«hay que construir la anulación, que es lo
difícil»*; la medida dice que **la anulación se adopta de Odoo y lo que falta es el
ENLACE ORIGINAL→SUSTITUTO**, es decir: la trazabilidad de que este vale nuevo existe
*porque* aquel viejo se anuló, y de que exactamente uno de los dos puede canjearse.

### ⚠️ Lo que estas dos filas NO pueden contestar, y se declara

Ninguna de las dos plataformas modela un **instrumento AL PORTADOR** (`pase 59`,
`T424`). Odoo sabe anular *su* vale, que está ligado a un partner de su propia base.
🔴 **La anulación sin titular —el caso real de la puerta nº 33— no está en ninguna
plataforma vertical medida en 33 puertas; está en `jaykrishna316/PAAP` (MIT, 1.057 B,
`75054b6a08e1`), que es un protocolo de encuestas anónimas.**

## Pase 59 (2026-12-18) — puerta nº 32: **la plataforma del sector dice `bearer` 43 veces y `voucher` NINGUNA — y sus 43 son la cabecera HTTP, exactamente la colisión que el censo de control había medido antes de buscar**

**Plataformas reales, re-verificadas hoy por rama y por bytes** (no son agentes: son
sistemas que se personalizan y sobre los que se pone IA encima). La pregunta de esta
puerta a cada una: **¿sabe si un VALE AL PORTADOR fue canjeado?**

| Plataforma | Qué es | Licencia leída por bytes | Rama | ¿Sabe del CANJE de un vale? |
|---|---|---|---|---|
| [`EnAccess/micropowermanager`](https://github.com/EnAccess/micropowermanager) | La ERP/CRM del sector offgrid | **MIT**, `LICENSE`, 1.076 B, `220c78efbfee` | `main` | 🔴🔴 **No, y de un modo que engaña.** Índice de `search/code`: **`voucher` 0 · `redemption` 0 · `redeem` 1** · `reconcil` 6 · `settlement` 9 — pero **`bearer` 43** y `token` 491 |
| [`odoo/odoo`](https://github.com/odoo/odoo) | ERP generalista; el patrón de referencia de esta serie | **MIT**, `LICENSE`, 43.529 B, `abc09dad5f84` | 🔴 **`20.0`** | 🥇 **Sí, el ciclo entero:** `voucher` **124** · `redeem` **78** · `redemption` **18** · `expiry` **663** · `reconcil` **544** · `settlement` 245 |

### 🥇🥇🥇 La trampa, y es la razón por la que el censo de control se corre ANTES de buscar

Un vistazo a `bearer` **43** en la plataforma del sector diría *«sí conoce el
instrumento al portador»*. **Es falso: son cabeceras de autenticación HTTP**, el
mismo homógrafo que el censo de control de este pase había encontrado como **única
aparición histórica de `bearer` en toda esta KB** (`#382`).

📌 **El censo se hizo para saber si el plano estaba virgen y acabó prediciendo el
falso positivo que iba a encontrar dentro del producto.** 🥇 **Lección trasladable:
el vocabulario que colisiona en tu corpus colisiona también en el código que vas a
auditar — el censo no es sólo una comprobación de virginidad, es una LISTA DE
FALSOS POSITIVOS ESPERADOS.**

### 🥇🥇 La inversión del `pase 58` se reproduce, en la misma dirección y con otra palabra

| Pase | Pregunta | Plataforma del sector | ERP generalista |
|---|---|---|---|
| `pase 58` | ¿de quién era el dinero? | `tariff` 257 · **`subsidy` 0 · `voucher` 0** | `agency` 245 · `voucher` 124 · `subsidy` 12 |
| **`pase 59`** | **¿se canjeó el vale?** | **`voucher` 0 · `redemption` 0** · `bearer` 43 (falso) | **`voucher` 124 · `redeem` 78 · `redemption` 18** |

🥇 **Dos puertas consecutivas, el mismo veredicto: la plataforma energética conoce
LA ENERGÍA y el ERP generalista conoce EL DINERO.** Y la consecuencia de entrega ya
no es una hipótesis: **la capa de conciliación de este plano no va dentro de la
plataforma del sector.** Va en el ERP, o en un libro mayor aparte, con la
plataforma energética aportando únicamente la identidad del punto de suministro.

⚠️ **Lo que sigue sin resolverse, y se nombra:** `odoo/odoo` tiene el ciclo de
canje **y no conoce ni el kWh ni el token STS**; `micropowermanager` conoce el kWh
**y no conoce el canje**. **Ninguna de las dos resuelve la puerta sola, y la costura
entre ambas es exactamente la Receta 238.**

### 🔧 Y una advertencia sobre el método de esta misma tabla

Los recuentos de arriba son del **índice de `search/code`**, no del árbol. El
`pase 58` dejó probado que *«0 ficheros indexados» ≠ «0 ficheros»*. **Para
`voucher` 0 en `micropowermanager` eso significa: está establecido que el índice no
lo tiene, NO que el árbol no lo tenga.** 📌 Para un entregable de cliente la
diferencia importa y se resuelve clonando, no consultando — **y este pase no clonó
la plataforma, así que el veredicto queda en ese grado** (`G59-6`).

## Pase 58 (2026-12-18) — puerta nº 31: **la plataforma del sector modela el PRECIO 257 veces y al PAGADOR ninguna; el ERP generalista, al revés**

**Plataformas reales, re-verificadas hoy por rama y por bytes** (no son agentes:
son sistemas que se personalizan y sobre los que se pone IA encima). La pregunta
de esta puerta a cada una: **¿sabe de QUIÉN era el dinero que entró?**

| Plataforma | Qué es | Licencia leída por bytes | Rama | ¿Modela la PROCEDENCIA del fondo? |
|---|---|---|---|---|
| [`EnAccess/micropowermanager`](https://github.com/EnAccess/micropowermanager) | La ERP/CRM del sector offgrid | **MIT**, `LICENSE`, 1.076 B, `220c78efbfee` | `main` | 🔴 **Casi no.** Índice de `search/code`: `tariff` **257** ficheros · `third_party` 10 · `funding` 5 · `agency` 1 · `donor` 1 · **`subsidy` 0 · `voucher` 0** |
| [`odoo/odoo`](https://github.com/odoo/odoo) | ERP generalista; el patrón de referencia de esta serie | **MIT**, `LICENSE`, 43.529 B, `abc09dad5f84` | 🔴 **`20.0`** | 🥇 **Más que la anterior:** `agency` **245** · `voucher` **124** · `subsidy` **12**. Pero **no conoce ni kWh ni token STS** |
| [`NYCOpportunity/ACCESS-NYC-Rules`](https://github.com/NYCOpportunity/ACCESS-NYC-Rules) | **Las reglas de elegibilidad de una ciudad como código** (Drools), programa a programa | 🔴 **NO_GRANT** (25 rutas, `main`) | `main` | **Modela el DERECHO, no el dinero.** Y **sin concesión de licencia** |
| [`EL-BID/analise-cadunico`](https://github.com/EL-BID/analise-cadunico) | Análisis del **CadÚnico**, el registro del que Brasil deriva la Tarifa Social | 🔴 **NO_GRANT** (15 rutas, `main`) | `main` | **Modela el PADRÓN**, que es el eslabón anterior |
| [`thingsboard/thingsboard`](https://github.com/thingsboard/thingsboard) | Plataforma IoT para telemetría de contadores | **MIT**, `LICENSE`, 6.844 B, `9baf8f3e02ba` | `master` | No aplica: transporta la medida, no el dinero |
| [`idempiere/idempiere`](https://github.com/idempiere/idempiere) | ERP/CRM Java con módulo de facturación | **GPL**, `LICENSE.md`, 15.057 B, `ff71df08df5d` | `master` | Contablemente sí. **Copyleft** |
| [`u9n/dlms-cosem`](https://github.com/u9n/dlms-cosem) | Cliente DLMS/COSEM del contador | **MIT**, `LICENSE`, 5.274 B, `5fdee3ba1e8a` | `master` | No: lee registros |

⚠️ **Advertencia de canal, obligatoria (ley del `pase 56`):** los números de
`search/code` son recuentos de **ÍNDICE**, no pruebas de presencia ni de ausencia.
*«0 ficheros indexados»* no es *«0 ficheros»*. Se publican como lo que son: una
señal de proporción entre vocabularios dentro del MISMO repositorio, que es la
comparación para la que el índice sí sirve.

### 🥇 La forma de la oportunidad, en una frase

**La plataforma vertical abierta del sector sabe cuánto cuesta la energía con un
detalle obsesivo —257 ficheros tocan la tarifa— y no sabe quién la pagó.** El ERP
generalista, que no distingue un kWh de una caja de tornillos, **sí sabe que un
tercero puede pagar por un cliente**: `voucher` 124, `agency` 245.

📌 **Para un estudio, el reparto es inusualmente nítido y es lo contrario del
`pase 57`.** En la puerta nº 30 faltaba el **camino de vuelta** del dinero; aquí
existen las dos mitades y **están en plataformas distintas**: el modelo de
pagador vive en el ERP generalista y el modelo de energía vive en la plataforma
del sector. **El producto es la COSTURA, no ninguna de las dos piezas** — y la
costura es exactamente lo que el regulador brasileño exige por partida doble:
reclamar a la CDE lo concedido y devolverle a la CDE lo cancelado, **por
beneficiario y por kWh**.


## Pase 57 (2026-12-18) — puerta nº 30: **las plataformas verticales reales del sector saben COBRAR por adelantado y ninguna sabe DEVOLVER**

**Plataformas reales, verificadas hoy por bytes y por rama** (no son agentes: son
sistemas que se personalizan y sobre los que se pone IA encima):

| Plataforma | Qué es | Licencia leída por bytes | Rama | ¿Devuelve saldo? |
|---|---|---|---|---|
| [`EnAccess/micropowermanager`](https://github.com/EnAccess/micropowermanager) | Gestión de clientes, ingresos y activos de minirred — **la ERP/CRM del sector offgrid** | **MIT**, `LICENSE`, 1.076 B, `sha256₁₂ 220c78efbfee` | `main` | 🔴 **No.** Tiene `TransactionPolicy::refund()` (permiso) y delega el acto en la pasarela |
| [`odoo/odoo`](https://github.com/odoo/odoo) | ERP generalista; el patrón de referencia de esta serie | **MIT**, `LICENSE`, **43.529 B**, `sha256₁₂ abc09dad5f84` | 🔴 **`20.0`** | Sí, como **nota de crédito contable** — pero no conoce ni kWh ni token STS |
| [`thingsboard/thingsboard`](https://github.com/thingsboard/thingsboard) | Plataforma IoT para telemetría de contadores | **MIT**, `LICENSE`, 6.844 B, `sha256₁₂ 9baf8f3e02ba` | `master` | No aplica: transporta la medida, no el dinero |
| [`idempiere/idempiere`](https://github.com/idempiere/idempiere) | ERP/CRM Java con módulo de facturación | **GPL**, `LICENSE.md`, 15.057 B, `sha256₁₂ ff71df08df5d` | `master` | Sí, contablemente. **Copyleft** |
| [`u9n/dlms-cosem`](https://github.com/u9n/dlms-cosem) | Cliente DLMS/COSEM — el protocolo con el que se habla al contador | **MIT**, `LICENSE`, 5.274 B, `sha256₁₂ 5fdee3ba1e8a` | `master` | No: lee registros, no mueve dinero |
| [`nxtgrid/nxt-sts`](https://github.com/nxtgrid/nxt-sts) | Microservicio Spring Boot de tokens STS | **AGPL-3.0**, `LICENSE`, 35.533 B, `sha256₁₂ 606b624f93b8` | `main` | 🔴 **No** (`refund`: 0 en `search/code`) |

### 🥇 La forma de la oportunidad, en una frase

**Toda la pila vertical abierta del prepago está construida para que el dinero
entre: vender crédito, cifrar un token de 20 dígitos, abonarlo en el contador,
llevar la cuenta del saldo.** La puerta nº 30 pregunta por el camino de vuelta —
**y en las seis plataformas de arriba el camino de vuelta o no existe o es una
nota contable que no sabe qué es un kWh.**

📌 **Para un estudio: esto NO es un hueco de producto, es un hueco de
CONTABILIDAD REGULADA.** El saldo residual de un cliente de prepago es un pasivo
del obligado denominado en **energía** (Brasil lo fija en kWh) y pagadero en
**dinero** (Texas y Gran Bretaña), con **destinatario que puede no ser el cliente**
(Texas: la agencia de ayuda). **Ninguna de las seis plataformas modela esas tres
cosas a la vez, y las tres juntas son el producto.**

## El vertical de la puerta nº 29: **por primera vez en 29 puertas el vertical EXISTE, está vivo y es MIT — `micropowermanager` — y lo que le falta no es software sino la CIFRA, porque la cantidad que satisface el deber la escribe cada jurisdicción en una unidad distinta** (añadido en el pase 56, 2026-12-18)

**Plano:** la **puerta nº 29**, el deber hacia el cliente de prepago sin saldo.
Buscado el vertical completo —un sistema que una distribuidora o un operador de
minirred pueda desplegar para **vender crédito, detectar el saldo cero, conceder el
crédito de emergencia, recuperarlo en la recarga siguiente y rendir cuentas**— la
respuesta es, por primera vez, **que casi todo eso existe**.

### 🥇🥇🥇 El vertical: `EnAccess/micropowermanager`, MIT, 32★, **empujado el 2026-12-17**

| Dato | Medición |
|---|---|
| Licencia | ✅ **MIT** · `LICENSE` · **1.076 B** · `220c78efbfee` |
| Rama por defecto | `main` (medida con `--symref` antes del primer byte) |
| Qué es | *«Open Source Management Tool for Decentralized Utilities»* — clientes, activos, tarifas, cobro y **prepago** para minirredes |
| Ecosistema | `micropowermanager-field-app` (**MIT**), y los paquetes de integración de contador de `inensus`: **Calin** (MIT · `LICENSE` · **1.064 B** · `f6369e55e522`, rama 🔴 **`master`**), **Spark** (GPL-3.0 · `LICENSE.md` · **35.149 B** · `3972dc9744f6`, 🔴 **`master`**), **Steama** (MIT) |
| Origen declarado | desarrollado por **INENSUS**, primera versión **2020** (fuente secundaria: wiki IEEE Smart Village) |

🔴 **Y esta KB conocía la organización y no conocía el producto.** Censo antes de
escribir: `EnAccess` **15** ocurrencias en el corpus (por `OpenSmartMeter`, `pase 55`),
**`OpenPAYGO` 0**, `Cicada` 0, `inensus` 0. 📌 **Un catálogo puede llevar 15 citas de
una fundación y no haber visto nunca su pieza central. Conocer al editor no es
conocer la biblioteca.**

### Las dos mitades del deber, y cuál falta de verdad

| Mitad del deber | Dónde vive hoy | Madurez del tier abierto |
|---|---|---|
| **Vender crédito y reponerlo** (recarga, token, saldo) | STS/IEC 62055-41, PAYGO, CIS de minirred | ✅ **maduro y abierto**: Java (AGPL), Python/Go/Node (MIT/Apache), `micropowermanager` (MIT) |
| **Saber que el saldo llegó a cero y DEBER algo por ello** | ninguna parte | 🔴 **cero**, salvo una excepción sin licencia |

🥇 **La excepción es `king-auf/kaduna-electric-v2-upgraded` y merece leerse
entera**, porque es lo más cerca que el mercado abierto ha estado del deber de esta
puerta: tope de crédito vivo **₦20.000** y emisión única máxima **₦5.000** —cifras
del **obligado**, no de un regulador—, **bloqueo
de compra de tokens mientras quede crédito pendiente**, administrador de crédito y
libro mayor separados. 🔴 **Está `NO_GRANT` en las ocho rutas canónicas, y sus cifras
son POLÍTICA DE EMPRESA, no normativa nigeriana** (no se estableció deber de crédito
de emergencia en Nigeria: ver `intel/market.md`).

### 🔴 Por qué el vertical, estando vivo, no cierra la puerta: le falta la CIFRA, y la cifra no es un número

El deber existe en las cuatro regiones y **la cantidad que lo satisface viene en
cuatro unidades distintas** (`T410`). Un vertical que quiera representarlo necesita
un campo que no es `decimal`:

| Jurisdicción | Unidad | Autor de la cifra |
|---|---|---|
| Texas | **moneda con tope** ($10 de saldo de desconexión, $75 de conexión) | **el regulador** (16 TAC § 25.498) |
| Australia | 🥇 **una FÓRMULA** (≈ 3 días de consumo medio, redondeada a 1,00 AUD) | **el regulador**, y el minorista **debe entregar al AER su METODOLOGÍA** si se la piden |
| Brasil | **energía** (crédito emergencial de **20 kWh** a petición) | **el regulador** (REN 610/2014) |
| Gran Bretaña | 🔴 **ninguna** | **el propio obligado** (Ofgem declinó fijar importes y horas) |

📌 **Por eso `micropowermanager` no puede traerlo de fábrica y no es culpa suya: la
cantidad no es un dato del producto, es un dato de la jurisdicción, y en una de las
cuatro es un documento de política comercial del cliente del producto.**

### Deslinde obligatorio: **PAYGO no es prepago de red**

`OpenPAYGO` aparece arriba y hay que acotarlo. **PAYGO** financia un APARATO (panel,
batería, bomba): el token desbloquea el equipo que el cliente está pagando a plazos.
**El prepago de red** habilita el SUMINISTRO de un tercero regulado. 🥇 **La
diferencia muerde justo en esta puerta: cuando se agota un token PAYGO el cliente se
queda sin un bien que aún no ha terminado de comprar; cuando se agota el crédito de
red, un suministro regulado cesa sin acto administrativo.** La pila técnica se
parece; el deber no existe en el primer caso.


## El vertical de la puerta nº 28: **no hay vertical de reconexión, y por primera vez en 28 puertas la razón no es que falte software — es que el deber se ejecuta en DOS SISTEMAS QUE NADIE HA UNIDO: la pasarela de cobro y el interruptor** (añadido en el pase 55, 2026-12-18)

**Plano:** la **puerta nº 28**, el deber de reconectar en plazo tras un corte
lícito. Buscado el vertical completo —un sistema que una distribuidora o
comercializadora pueda desplegar para **detectar el pago, arrancar el reloj
regulatorio, ejecutar la reconexión, probar que llegó a tiempo y rendir cuentas**—
la respuesta es que **ese sistema no existe**, y la causa es nueva.

### 🥇🥇🥇 La causa: el deber atraviesa una frontera de sistemas, no una laguna de software

| Mitad del deber | Dónde vive hoy | Madurez del tier abierto |
|---|---|---|
| **Saber que el cliente pagó** (arranca el reloj) | CIS / *billing* / pasarela de pago | 🔴 **cero** — es el rincón del sector con menos open source, igual que el *apunte en factura* del `pase 54` |
| **Volver a dar corriente** (cierra el reloj) | medidor: DLMS/COSEM, objeto *Disconnect Control* | ✅ **maduro y abierto**: Go (Apache-2.0), Rust, WASM/TS, ESPHome |

📌 **Las dos mitades están resueltas por separado y ninguna sabe de la otra.** El
que cobra no sabe que ha arrancado un plazo legal; el que conmuta no sabe por qué
se le pide. 🥇 **El vertical que falta no es una aplicación: es una CONCILIACIÓN.**

**Y esto repite, por un mecanismo distinto, el resultado del `pase 54`.** Allí el
entregable era *un apunte en el ciclo de facturación* y por eso la oferta era cero
**por arquitectura**. Aquí el entregable es *un evento de pago reconocido en
horario hábil* y la oferta vuelve a ser cero **por arquitectura**.
🔴 **Dos puertas consecutivas cuyo entregable crítico cae FUERA del software de
energía. Deja de ser anécdota: el perímetro «sector energético» está cortando por
un sitio donde el trabajo no pasa.**

### Lo más parecido a un vertical: el del obligado, otra vez sin conceder

| Plataforma | ★ | Rama | Campo API | **`code_licence` · RUTA · bytes · `sha256₁₂`** | Qué es |
|---|---|---|---|---|---|
| [`madhuragamage/leco-performance-standards`](https://github.com/madhuragamage/leco-performance-standards) | 0 | `main` | `NONE` | 🔴 **`NO_GRANT`** · ausente en `LICENSE`, `LICENSE.md`, `LICENSE.txt`, `COPYING` · cuerpo **14 B** `d5558cd419c8` | **El único sistema del mundo que modela el deber.** `RECONNECTION` entre 8 `serviceType`; *«submittedAt is the payment time, because that is when the clock starts»*; intake que sólo acepta `PAYMENT` y `CONFORMITY_RECEIVED`; días hábiles `Asia/Colombo` con tabla de festivos; **exclusiones que PAUSAN el reloj**; `ClockResult` como instantánea para que un cambio de objetivos **no reescriba la historia**; salida **LISS R1–R7** al PUCSL. Node 22 + Postgres en Docker |

**Segundo pase consecutivo con el mismo diagnóstico y conviene decirlo sin adorno:
adoptar es imposible y construir es redundante.** El `pase 54` lo encontró para la
compensación; aquí reaparece para la reconexión, **en el mismo repositorio**.
🥇 **Un solo autor en Sri Lanka ha implementado las puertas 27 y 28, y las dos
están `NO_GRANT`. La acción correcta no es escribir código: es escribir un correo.**

### La capa de ejecución, que sí es un vertical adoptable

Lo que una distribuidora puede desplegar hoy, con licencia leída por bytes:

| Pieza | ★ | `code_licence` · RUTA · bytes · `sha256₁₂` | Rol en el plano |
|---|---|---|---|
| [`cB-Sigma/dlms`](https://github.com/cB-Sigma/dlms) | 0 | ✅ **Apache-2.0** · `LICENSE` · **11.357 B** · `c71d239df917` | Cliente DLMS/COSEM en Go: HDLC, *gateway*, **security suites 0-2**. **La ruta abierta y permisiva al `Disconnect Control`** |
| [`EnAccess/OpenSmartMeter`](https://github.com/EnAccess/OpenSmartMeter) | **28** | ✅ **MIT** · `LICENSE` · **1.119 B** · `43493a1612c6` | Medidor de prepago GSM **con API personalizable**: el banco de pruebas físico del plano |
| [`gvtret/spodes-rs`](https://github.com/gvtret/spodes-rs) | 2 | ⚠️ **GPL-3.0 `FIELD_ONLY`** · sin fichero en 5 rutas | Pila DLMS/COSEM en Rust (IEC 62056) |
| [`Bubblyworld/gurux-dlms-ts`](https://github.com/Bubblyworld/gurux-dlms-ts) | 0 | ⚠️ **GPL-2.0** · `LICENSE` · **17.984 B** · `edaef632cbb6` | Gurux DLMS compilado a **WASM** con interfaz TypeScript |

🔴 **El abismo de licencias del plano, en una frase: la única pieza permisiva de la
capa de ejecución es `cB-Sigma/dlms` (Apache-2.0, 0★). Todo lo demás con tracción
es GPL, o es el campo de la API sin fichero que lo respalde.**
`"disconnect control" DLMS` devuelve **10** repositorios en total.

### 🔴 La clase que el sobre nombró antes de medir, y que la medición confirma a medias

El sobre selló cuatro clases *«que no están en mi lista»*. Resultado:

| Clase predicha | Veredicto |
|---|---|
| **Pasarela de pago** (el entregable es *saber que cobraste*) | ✅ **CONFIRMADA** — es la mitad que falta, y la que no tiene tier abierto |
| **Medidor inteligente como abogado** (el plazo se vuelve latencia) | ⚠️ **PARCIAL** — la capa existe y es abierta, pero **ningún repo la ata al plazo regulatorio** |
| **Auto-desconexión** (el prepago que se queda sin saldo *no fue desconectado*) | ⚠️ **NO ESTABLECIDA** — no se encontró texto normativo que la excluya o la incluya; queda como hueco, no como hallazgo |
| **Expediente** (sólo existe deber de documentar) | ❌ **REFUTADA** — hay plazo duro en tres regiones, no sólo deber de archivo |

### Qué desplegaría Globant mañana, y en qué orden

1. **`cB-Sigma/dlms` (Apache-2.0)** como actuador: es la única pieza permisiva que
   habla con el medidor.
2. **`EnAccess/OpenSmartMeter` (MIT)** como banco de pruebas de extremo a extremo
   sin tocar red real.
3. **`veris-ai/rory-agent` (MIT)** como capa de conversación con el cliente
   —cobros, planes de pago, `shutoff protection`— **sabiendo que sus datos son
   sintéticos** y que cubre el momento **anterior** al corte.
4. **Construir lo único que no existe: el conciliador que convierte un evento de
   pago en un instante regulatorio de arranque**, con la matriz por jurisdicción
   como **dato con fecha de vigencia**, no como código.
5. **Negociar** `leco-performance-standards` antes de reimplementar su motor de
   relojes, que ya resuelve días hábiles, festivos, exclusiones e instantáneas.

📌 **El orden no es arbitrario: los pasos 1-3 son adopción pura bajo licencia
permisiva y se pueden tener esta semana; el 4 es el único trabajo de ingeniería
real del plano; el 5 es jurídico y no técnico.**


## El vertical de la puerta nº 27: **el vertical EXISTE, está terminado, lo escribió el propio obligado — y no tiene licencia. Por primera vez en 27 puertas el problema no es construir, es NEGOCIAR** (añadido en el pase 54, 2026-12-18)

**Plano:** la **puerta nº 27**, el deber de compensar automáticamente. Buscado el
vertical completo —un sistema que una distribuidora o comercializadora pueda
desplegar para **detectar el incumplimiento, calcular el importe debido, abonarlo
en factura y rendir cuentas al regulador**— la respuesta de este pase es distinta
de las 26 anteriores y conviene decirla sin adorno.

### El vertical existe. Se llama `leco-performance-standards` y está sin conceder

| Plataforma | ★ | Rama | Campo API | **`code_licence` · RUTA · bytes · `sha256₁₂`** | Qué es |
|---|---|---|---|---|---|
| [`madhuragamage/leco-performance-standards`](https://github.com/madhuragamage/leco-performance-standards) | 0 | `main` | `NONE` | 🔴 **`NO_GRANT`** · ausente en `LICENSE`, `LICENSE.md`, `LICENSE.txt`, `COPYING`, `docs/LICENSE` · cuerpo de ausencia **14 B** `d5558cd419c8` | Vertical completo del obligado: 9 servicios, 13 relojes SLA, doble umbral interno/regulatorio, compensación automática con tope y regla por cliente afectado, exclusiones por no-conformidad y *wayleave*, portal de solicitud con API REST de intake, control de roles, pantalla de pendientes, KPIs, y **salida mensual en formatos LISS R1–R7 para el PUCSL**. Node 22 + Postgres en Docker. |

🥇🥇🥇 **Esto no había pasado en 26 puertas.** El patrón de la serie era: *no hay
sustrato → constrúyase* (puertas 1-24), o *el sustrato existe maduro y es de otro
sector → adóptese* (puerta 25), o *el continente existe y falta el criterio*
(puerta 26). **Aquí el sustrato existe, es del sector exacto, lo escribió un
obligado real contra un regulador real, está terminado hasta el informe mensual —
y carece de concesión.** 📌 **La cuarta forma de las 27: ADOPTAR ES IMPOSIBLE,
CONSTRUIR ES REDUNDANTE. Queda NEGOCIAR o REIMPLEMENTAR.**

**Qué significa en la práctica para un estudio:**

1. **Como especificación, es gratis y es legítima.** El README (**19.092 B**
   `03e142b78751`) y `server/src/domain/catalog.ts` (**40.913 B** `9385d5223e6c`)
   **describen** el esquema LISS R1–R7 y el doble umbral. Leer una descripción y
   reimplementar el **esquema regulatorio** —que es del PUCSL, no del autor— es
   otra cosa que copiar su código.
2. **Como dependencia, es inutilizable.** Sin concesión no entra en un entregable.
3. **Como conversación, es la mejor oportunidad del plano.** Hay un titular
   identificable y un proyecto con fase 2 declarada pendiente por él mismo.
4. 🔴 **Y como advertencia:** el `setup:demo` levanta **Postgres en Docker** y
   **no se ejecutó en este pase**. Leer bytes no es correr código.

### Las plataformas horizontales donde este deber se cumple de verdad: el CIS/billing

🔴 **La clase nº 1 del sobre —«el apunte en factura»— queda CONFIRMADA como la
arquitectura real del deber.** Victoria lo dice con todas las letras: la
distribuidora **envía el pago a la comercializadora y ésta lo acredita en la
factura**; United Energy lo hace **trimestralmente**. Michigan: *«aparece
automáticamente en la factura del cliente elegible»*. Brasil: *«lançada como
crédito na fatura»*.

🥇 **Luego el entregable natural de esta puerta vive dentro del CIS/billing, que es
el rincón del sector eléctrico con MENOS open source de todos, y por eso el plano
tiene oferta casi cero: es cero por ARQUITECTURA, no por desinterés.** Esa era la
predicción de la clase nº 1 y se sostiene en las cuatro regiones.

**Lo que esto implica sobre el mapa de verticales de esta KB:** no hay un «Odoo del
CIS eléctrico» que proponer. Lo que hay son dos puntos de enganche reales:

| Punto de enganche | Qué es | Estado |
|---|---|---|
| **El lado lectura de la factura** | `grupo-8-residencia/Fatura-Aberta` (MIT, **1.082 B** `a12b7abf2308`): OCR + RAG + reglas sobre la factura residencial brasileña | ✅ vivo, empujado 2026-12-16 |
| **El motor de cifrado estatutario** | `GoldRay19/Civic-Help-Setu` (MIT, **1.065 B** `6ae2d2a788c8`): `SOP_COMPENSATION_BENCHMARKS` + `calculateSopCompensation` | ✅ vivo, empujado 2026-12-18 |

🔴 **Y el que no existe:** el **registro versionado de importes con fecha de
vigencia** (`T403`). Ni un repo del mundo lo publica, y es la pieza sin la cual los
otros dos pagan de menos a los doce meses.

### ⚠️ Qué NO se pudo verificar en este pase

- **CKAN y los catálogos de datos abiertos** (el vertical de la puerta nº 26)
  **no se re-midieron**: siguen valiendo las lecturas del `pase 53`, con la
  advertencia M9 de `AGENTS.md` sobre antigüedad.
- **Ningún CIS/billing abierto se buscó por nombre** en este pase — se infirió su
  relevancia del texto regulatorio de cuatro jurisdicciones, no de una consulta de
  repositorios. **Se declara como inferencia, no como censo** (`G54-8`).


## El vertical de la puerta nº 26: **el que publica el dato es un CATÁLOGO DE DATOS, existe, tiene 5.174 ★ y es AGPL — pero el vertical que falta no es el catálogo, es el LIBRO DE REGLAS DE RECUENTO** (añadido en el pase 53, 2026-12-18)

**Plano:** la **puerta nº 26**, el deber de publicar la estadística del propio
incumplimiento. Buscado el vertical completo —un sistema que una
comercializadora, distribuidora o regulador pueda desplegar para **recoger,
consolidar, versionar, publicar y hacer comparable** la estadística de
reclamaciones y de calidad— la respuesta se parte en dos mitades, y es la
primera vez en 26 puertas que se parte así.

### Mitad 1: el continente existe y es maduro. Es el catálogo de datos abiertos

🥇 **El equivalente a lo que Odoo es a ERP, aquí, es CKAN** — y no es una
analogía: **el portal de datos abiertos de ANEEL (`dadosabertos.aneel.gov.br`),
que es donde se publica realmente el DEC/FEC brasileño, es un despliegue de esta
clase de software.**

| Plataforma | ★ | Rama | Campo API | **Licencia por bytes · RUTA · bytes · `sha256₁₂`** | Qué es |
|---|---|---|---|---|---|
| [`ckan/ckan`](https://github.com/ckan/ckan) | **5.174** | `master` | 🔴 `NOASSERTION` | 🟡 **AGPL-3.0 por referencia + BSD-3 sobre `ckan/lib/pagination.py`** · `LICENSE.txt` · **2.504 B** · `843897bdf5db` | El DMS de datos abiertos de referencia mundial. Empujado **2026-12-18** |
| [`opendatateam/udata`](https://github.com/opendatateam/udata) | 276 | `main` | AGPL-3.0 | 🟡 **AGPL-3.0 texto completo** · `LICENSE` · **34.520 B** · `57c8ff33c9c0` | Portal de datos abiertos *social*, el de `data.gouv.fr`. Empujado **2026-12-17** |
| [`frictionlessdata/frictionless-py`](https://github.com/frictionlessdata/frictionless-py) | 865 | `main` | **MIT** | 🟢 **MIT** (campo; bytes no leídos en este pase) | Validación y descripción de datos tabulares: **la pieza que convierte «publiqué un XLSX» en «publiqué un dataset con esquema»** |

🔴 **La frontera de licencia del vertical, dicha antes de que la descubra una
auditoría:** las dos plataformas de portal son **AGPL**, que en un servicio web
es la copyleft que más alcance tiene. **La pieza MIT del stack es la de
validación, no la de publicación.** Un despliegue de CKAN para un cliente es
servicio gestionado sobre AGPL, no producto propietario; `frictionless-py` sí
puede ir dentro de un entregable cerrado.

### Mitad 2: el contenido NO existe, y es lo que decide la propuesta

Lo que ninguna de las tres plataformas modela, y ningún repo abierto del mundo
tampoco (3 consultas del lado publicador, **0/0/0**):

| Pieza que falta | Por qué el catálogo no la cubre |
|---|---|
| **El libro de reglas de recuento** | CKAN publica *un dataset*. No publica **qué cuenta como una reclamación**, ni cuándo arranca el reloj, ni qué se excluye |
| **La exclusión declarada** | IEEE 1366 permite retirar *major event days* con un umbral ajustado a la propia historia del obligado. **El dataset publicado no lleva el umbral que lo produjo** |
| **La reconciliación entre series** | El AER declara que **todavía** está viendo cómo comparar su serie de reclamaciones a comercializadora con la del defensor del pueblo |
| **La frontera de pertenencia** | Ofgem publica **sólo** comercializadoras de **más de 1 millón de cuentas** y **con al menos un año completo de datos**: el agregado publicado excluye por regla a los pequeños y a los nuevos |
| **El versionado del criterio** | Cuando un obligado corrige cómo cuenta —el caso Origin— **la serie histórica cambia de significado y nada lo registra** |

🥇🥇🥇 **De ahí sale la recomendación de la puerta nº 26, y es distinta de las 25
anteriores. En las puertas 1–24 la propuesta era CONSTRUIR porque no había
sustrato. En la puerta 25 era ADOPTAR Y ENERGIZAR porque el sustrato existía y
era de otro sector. Aquí es la tercera: ADOPTAR EL CONTINENTE Y CONSTRUIR EL
CRITERIO.** Se compra CKAN; se construye **el libro de reglas versionado que
convierte un número publicado en un número comparable**, que es exactamente la
pieza que cuatro reguladores no exigen y que uno de ellos admite echar en falta.

### Lo que sí se puede desplegar mañana

- **Portal**: CKAN (AGPL-3.0, por referencia) o udata (AGPL-3.0) — como
  **servicio gestionado**, con la cláusula AGPL en el contrato desde el día uno.
- **Esquema y validación**: `frictionless-py` (MIT) — Table Schema + Data
  Package sobre cada serie publicada, con el criterio de recuento **como campo
  del paquete, no como nota al pie**.
- **Acceso agéntico**: `pipeworx-io/mcp-ofgem` (MIT, `LICENSE` 1.070 B
  `42501667035e`) — ya sirve el catálogo de ~190 datasets de Ofgem por MCP,
  **sin credenciales**, incluidos los de *customer service*.
- **Auditoría del criterio**: `ASM-21/blinkrate` (Apache-2.0, 11.945 B
  `9ec816f5d8f6`) — el único código del mundo que cuantifica cuánto del número
  publicado es la regla y no la red.
- ⚠️ **Lo que NO se puede dar por desplegable**: `nswnpg/OfgemDNOdataX`, que el
  propio repo declara **DRAFT** y cuyos modelos *«may contain false or misleading
  values»*, y cuya licencia es **`FIELD_ONLY`** (CC0 en la API, cero bytes
  detrás, cinco rutas probadas).

---

## El vertical de la reclamación: **existe, es maduro, tiene 41.627 ★ — y no es del sector; el energético es cero** (añadido en el pase 52, 2026-12-18)

**Plano:** la **puerta nº 25**. Buscado el vertical completo —un sistema que una
comercializadora o distribuidora pueda desplegar para **recibir, clasificar,
responder dentro de plazo, motivar la negativa, derivar al órgano extrajudicial
y archivar** una reclamación de consumidor— **no existe como producto abierto
del sector energético**. Pero esta vez **sí existe el genérico, y está mucho más
maduro que en cualquier puerta anterior de la serie.**

🥇 **Es el primer plano de 25 en que la respuesta no es «no hay nada», sino «hay
de sobra y es de otro sector».** Y eso cambia la recomendación de raíz: en las
24 puertas anteriores la propuesta era *construir*; aquí es *adoptar y
energizar*.

### Lo que sí se puede desplegar mañana (equivalente a lo que Odoo es a ERP)

| Plataforma | ★ | Licencia **por bytes** | Rama | Qué cubre del deber | Qué le falta para energía |
|---|---|---|---|---|---|
| [chatwoot/chatwoot](https://github.com/chatwoot/chatwoot) | 41.627 | 🟡 **MIT en la raíz, PROPIETARIA en `enterprise/`** | 🔴 `develop` | Recepción multicanal, expediente, asignación, SLA, API | Sin nociones de punto de suministro, lectura, ni plazo legal. **El SLA es comercial, no estatutario** |
| [zammad/zammad](https://github.com/zammad/zammad) | 6.215 | 🔴 AGPL-3.0 (34.523 B) | 🔴 `develop` | Expediente, escalado por tiempo, plantillas, auditoría | Igual, **y AGPL contamina el producto** |
| [freescout-help-desk/freescout](https://github.com/freescout-help-desk/freescout) | 4.732 | 🔴 AGPL-3.0 (34.520 B) | 🔴 **`dist`** | Buzón compartido, hilos, notas internas | Sin motor de plazos estatutarios |
| [osTicket/osTicket](https://github.com/osTicket/osTicket) | 4.031 | 🔴 GPL-2.0 | 🔴 `develop` | Colas, SLA, formularios configurables | El más veterano y el más rígido |
| [SFDO-Community/OmbudsmanCloudCare](https://github.com/SFDO-Community/OmbudsmanCloudCare) | 11 | BSD-3-Clause (campo API) | — | 🥇 **El único que modela el rol OMBUDSMAN como tal** | Es para la Marina estadounidense y **vive sobre Salesforce**, no es autónomo |
| [interlegis/interlegis.portalmodelo.ombudsman](https://github.com/interlegis/interlegis.portalmodelo.ombudsman) | 6 | 🔴 sin fichero | — | **Ouvidoria pública brasileña** publicada por el programa del Senado | Plone; sin licencia declarada ⇒ **no embarcable** |

### 🔴 Las tres piezas que NINGUNA de las seis trae, y que son justo el deber

1. **El reloj estatutario con su DESTINATARIO.** Todos traen «SLA». Ninguno
   distingue *responder al cliente en 4 semanas* (§ 111a EnWG) de *informar a la
   comisión en 15 días* (Texas). **Son dos productos distintos** y el genérico
   modela sólo el primero, por accidente.
2. **La negativa MOTIVADA con derivación obligatoria.** El § 111a exige que, si
   no se estima la reclamación, la empresa **exponga los motivos en Textform** y
   **cite nombre, dirección y web** del órgano de conciliación, y **declare que
   está obligada a participar**. Ningún helpdesk abierto modela *«una respuesta
   negativa es inválida si no contiene estos cuatro elementos»*.
3. **El vencimiento como LLAVE.** En DE, UK, IN y BR el plazo que vence **abre la
   instancia siguiente**. En los seis productos, un SLA vencido **pinta el ticket
   de rojo**. 🥇 **La diferencia entre un indicador y una consecuencia jurídica es
   el vertical entero que falta.**

### 🔴 El único vertical del plano que el REGULADOR exige por nombre, y aún no existe

El borrador indio de enmienda a las *Electricity (Rights of Consumers) Rules*
—revisado el **2026-11-23**, comentarios hasta el **2026-12-23**— exige a las
distribuidoras **portales web y aplicaciones móviles** para presentación en
línea, **vistas virtuales** y **seguimiento** de los expedientes del CGRF.

⇒ 🥇🥇 **Es la única jurisdicción de las cuatro regiones cuyo regulador NOMBRA EL
ARTEFACTO DE SOFTWARE en el texto del deber** — y es también la única con oferta
abierta sobre el deber: **25 repos, todos trabajos de curso, techo de 1 ★, 22 sin
licencia.** 📌 **El regulador que pide software por su nombre es el que tiene el
mercado más claro y la oferta menos utilizable de todo el plano.**

### La recomendación, que cambia respecto de 24 puertas

**No construir el expediente. Comprar el expediente y construir el RELOJ.**

```
[chatwoot — MIT en la raíz, contenedor aislado, `enterprise/` SIN TOCAR]
        ↑ webhook de alta y de cambio de estado
[capa de plazo estatutario — MIT, propia: 200–400 líneas]
   · destinatario (consumidor | regulador)
   · unidad (días naturales | hábiles) y festivos de la jurisdicción
   · validador de negativa motivada (4 elementos del § 111a)
   · disparador de instancia siguiente al vencer
```

🔴 **La frontera de licencia va por RUTA, no por repo** (ver
`repos/foundations.md` de este pase): desplegar `chatwoot` sin tocar
`enterprise/` es MIT; tocar `enterprise/` es un contrato por asientos. **Esa
frontera hay que escribirla en el contrato de la propuesta, no descubrirla en la
auditoría.**

## El vertical de la prueba de medida: **no existe, y lo que más se le parece no es del sector** (añadido en el pase 51, 2026-12-17)

**Plano:** la **puerta nº 24**. Buscado el vertical completo —un sistema que un
operador de punto de recarga o una comercializadora pueda desplegar para
producir, firmar, verificar y archivar lecturas legalmente válidas— **no existe
como producto abierto**. Lo que hay son **dos mitades que no se tocan**.

### Lo que SÍ existe, verificado por bytes

| Plataforma | Repo | Licencia (byte-read) | ★ | Rama | Qué cubre del deber | Qué NO cubre |
|---|---|---|---|---|---|---|
| **SteVe** | [`steve-community/steve`](https://github.com/steve-community/steve) | **GPL-3.0** | 1.160 | `master` | Backend OCPP 1.6/2.x; desde el PR #2166 (mergeado **2026-11-10**) **verifica firmas OCMF y emite el XML de S.A.F.E.** | **La validación completa**: lo dice él mismo — *«we do only partial checks»* |
| **Chargy** | [`OpenChargingCloud/ChargyDesktopApp`](https://github.com/OpenChargingCloud/ChargyDesktopApp) | **AGPL-3.0** | 11 | `master` | Verificación de extremo para el **consumidor**: escritorio, móvil y web; OCMF v1.1-v1.4 | Es cliente, no plataforma: no gestiona el parque ni factura |
| **evcc** | [`evcc-io/evcc`](https://github.com/evcc-io/evcc) | **MIT** (1.090 B `c2c931924d5e`) | 7.743 | `master` | Gestión y carga inteligente; **el repo más estrellado del plano** | No es un sistema de medida legal ni pretende serlo |
| **Apache OFBiz** | [`apache/ofbiz-framework`](https://github.com/apache/ofbiz-framework) | **Apache-2.0** (11.906 B) | 1.186 | 🔴 `trunk` | ERP/CRM: contabilidad, catálogo, CRM, facturación | **Nada específico de utility**: no conoce kWh, tarifa ni contador |
| **OpenMeter** | [`openmeterio/openmeter`](https://github.com/openmeterio/openmeter) | **Apache-2.0** (11.358 B) | 2.499 | `main` | Medición de uso → facturación por consumo | Está pensado para SaaS/API, **no para metrología legal** |

### 🔴 El hueco, dicho con precisión

Buscado el equivalente energético de lo que **Odoo** es a ERP u **OpenMRS** a
salud —una plataforma de **utility billing** abierta y permisiva—, el resultado
es: **no hay ningún sistema MIT/Apache que cubra ERP + CRM + facturación de
utility a la vez.** Lo más cercano son piezas sueltas, y las verticales de ERP
que sí existen son **copyleft**: Dolibarr (GPLv3), Axelor (AGPLv3), Odoo
Community (LGPL). **BillRun** se presenta como BSS abierto de telecom, con
licencia no declarada en las fuentes consultadas.

📌 **La zona de aterrizaje honesta**, y es la misma forma que el `pase 26`
encontró para el OMS: **OFBiz (Apache-2.0) como sustrato de cliente/contrato +
OpenMeter (Apache-2.0) como motor de consumo + una capa propia de medida legal
encima.** Las dos bases son permisivas, las dos se empujaron **hoy**, y **ninguna
de las dos sabe nada del deber** — que es precisamente lo facturable.

### 🥇 Y la mitad que ningún vertical del sector cubre

**Ninguna** de las cinco plataformas gestiona el **ciclo de vida de la
Eichfrist**: qué aparato vence cuándo, qué lote se somete a muestreo estadístico
del **§ 35 MessEV**, qué registros de intervención hay que conservar y durante
cuánto (**§ 31(2) Nr. 4 MessEG**). ⇒ **Es un vertical ausente con deber
exigible, calendario legal y aritmética propia** — exactamente el perfil que esta
KB viene llamando «encargo pequeño, honesto y defendible». `Receta 214`.

## El vertical del hogar protegido: **la facturación modela el dinero y el ticket, nunca a la persona protegida** (añadido en el pase 28, 2026-12-02)

> Medido por bytes sobre el clon, no inferido de la descripción.

**Candidato incumbente:** [`navariltd/utility-billing`](https://github.com/navariltd/utility-billing)
— **AGPL-3.0** (`license.txt` minúsculas, 34.523 B `8486a10c4393`), **75 ★**, push 2026-12-01.
App de facturación de utilities y gestión de propiedades **sobre ERPNext/Frappe** (cuyo tronco
es GPL-3.0). Es la pieza más estrellada y viva de su categoría.

**Qué conceptos del deber contiene, contados en ficheros:**

| Concepto | Ficheros que lo mencionan | Qué es realmente |
|---|---|---|
| `vulnerab*` | **0** | — |
| `hardship` | **0** | — |
| `moratorium` | **0** | — |
| `welfare` | **0** | — |
| `prepaid` | **0** | — |
| `payment plan` | **0** | — |
| `disconnect*` | 2 | Un **valor de desplegable**: `Utility Request Type` («new connection, disconnection, upgrade…») y un `issue_type.json` de demo llamado `"Disconnection"` |
| `reconnect*` | 3 | Ídem, tipo de solicitud |
| `arrears` | 2 | Una **columna contable** del informe `property_billing_overview` (`opening_arrears`, `current_outstanding_arrears`) |
| `protect*` | 6 | **Ninguno del dominio**: 3 son el texto de la AGPL, 3 son `ProtectedRoute` de React |

> **Conclusión del vertical, en una frase:** en la app de facturación de utilities open source
> más estrellada, **la morosidad es un número en un informe, la desconexión es una opción en un
> tipo de ticket, y «protegido» sólo aparece en el texto de la licencia y en el router del
> frontend.** No hay atributo de cliente vulnerable, y mucho menos el **evento** de la
> obligación.

### El vertical que sí existe para actuar, y el que falta para proteger

| Pieza | Licencia | Rol | Veredicto |
|---|---|---|---|
| [`OSGP/open-smart-grid-platform`](https://github.com/OSGP/open-smart-grid-platform) | **Apache-2.0** (10.173 B `a6cba85bc92e`) | Plataforma de smart metering / control de dispositivo | **Tomable.** Es el vertical permisivo sobre el que montar la capa de gobernanza |
| `navariltd/utility-billing` + ERPNext | **AGPL-3.0 / GPL-3.0** | Facturación, tarifa, morosidad | Copyleft: se **integra por API**, no se enlaza |
| [`codeforamerica/shiba`](https://github.com/codeforamerica/shiba) | **BSD-3-Clause** (1.502 B `5642d7bf96f5`) | Motor de **solicitud de prestaciones** multi-estado | **Tomable, y nunca apuntado a energía** |
| [`GSA-TTS/usagov-benefits-eligibility`](https://github.com/GSA-TTS/usagov-benefits-eligibility) | **CC0 1.0** (1.369 B `832ba2061e56`) | Estimador de elegibilidad | **Dominio público**: el activo más reutilizable del plano |
| **Registro de gobernanza de la desconexión** | — | Checklist previo + autorización humana + prueba | ❌ **NO EXISTE EN NINGUNA REGIÓN** |

**La oportunidad de vertical, nombrada con precisión:** el sustrato **permisivo** de
*inscripción en prestaciones* (Code for America BSD-3/MIT, GSA CC0, NJ DOL Apache-2.0) ya está
construido y probado en producción pública estadounidense, y **nadie lo ha apuntado a la
titularidad energética**. El hueco LATAM —**10,4 M de familias brasileñas con derecho a Tarifa
Social que no la reciben**— es exactamente un problema de inscripción, no de modelado.

## OMS / plataforma de continuidad: el vertical **que no existe** (añadido en el pase 26, 2026-12-01)

> Cuarta vez que esta KB mira el núcleo operativo (`SCADA/EMS/ADMS`, línea de abajo) y
> **primera para la gestión de interrupciones y el indicador de continuidad**.

### La búsqueda del vertical, y su resultado

| Consulta | `total_count` | Qué devuelve de verdad |
|---|---|---|
| `outage management system` (stars) | 283 | términos de servicio de NICEHASH, un gestor de PKI, una estación meteorológica ESP32 |
| `outage management system` (updated) | 135 | **trabajos de curso**: `mca2-java-outage-management-and-restoration`, dos repos homónimos de un mismo usuario, un frontend de *load shedding* |
| `open source platform energy utility ERP CRM billing MIT Apache` (web) | — | **ningún** OMS/CIS abierto con licencia permisiva declarada |

**No hay plataforma OMS open source.** El resultado más cercano a un producto es
[`adamslab-ub/Real-Time-Outage-Management-Active-DNR-GRL`](https://github.com/adamslab-ub/Real-Time-Outage-Management-Active-DNR-GRL)
(**MIT**, 29 ★), que es un **algoritmo de reconfiguración**, no una plataforma: no tiene
modelo de cliente, ni registro de eventos, ni cálculo de indicador, ni despacho.

**Confirma y extiende el pase 9:** aquel dejó dicho que *no hay plataforma MDM abierta*. Eso
sigue en pie, y ahora se mide lo mismo un escalón más arriba: **tampoco hay OMS ni CIS abierto.**
La capa comercial-operativa de una distribuidora —medición, facturación, interrupciones,
indicador— **no tiene ningún equivalente a Odoo**. Es el hueco de vertical más grande medido en
esta KB.

### La zona de aterrizaje creíble, y lo que no cubre

Lo más cercano a una plataforma es **GridAPPS-D** (DOE/Battelle, 69 repos — ver
`repos/foundations.md`, pase 26), **pero su tronco no tiene concesión de licencia**, así que
no es una zona de aterrizaje: es un **entorno de referencia** para desarrollar y validar la
aplicación que después se re-aloja. Comparación honesta con los verticales que esta flota sí
aceptó: `openeducat` corre sobre Odoo **LGPL-3** (límite conocido, salvable por RPC);
`OCA/fleet` es **AGPL-3.0** (más duro, salvable por servicio separado). El tronco de GridAPPS-D
**no es copyleft: es sin licencia**, que es peor — no hay límite que respetar porque no hay
permiso que invocar.

### Lo que **ningún** vertical del sector cubre, y es la mitad facturable

Los verticales catalogados en este archivo gestionan **la operación**: topología, medidas,
conmutación, activos, DER. **Ninguno determina el deber:**

1. **Si el evento cuenta.** La clasificación de una interrupción (sostenida vs. momentánea,
   programada vs. forzada, y sobre todo **excluible o no**) es la variable que decide el número.
2. **Qué edición de la norma aplica.** `IEEE 1366` no es *una* norma en producción: Alaska
   adopta por referencia **IEEE 1366-2012** y Nuevo México incorpora **IEEE 1366-2022**
   (ambos secundarios). **Una sola implementación de SAIDI es no conforme en uno de los dos.**
3. **El expediente de la exclusión.** En Brasil el litigio del indicador es sobre **expurgos**
   (ver `intel/market.md`, LATAM): el hecho que se discute años después es *«este evento se
   excluyó, y por esto»*.
4. **La aritmética de la penalización/compensación**, que es la que tiene el dinero.

**Mercado propietario a desplazar (nombrado, no tabulado — sin dirección git verificable):**
los OMS/ADMS de Schneider Electric, GE Vernova, Oracle (NMS), Survalent y Siemens.
No se tabula ninguno porque esta KB sólo tabula repos con URL verificada.

## Simuladores de planta de proceso — el vertical del downstream (añadido en el pase 24, 2026-11-30)

**Lo que DWSIM es a este plano es lo que Odoo es a ERP: la plataforma completa, con GUI, que se
adopta y se extiende.** Y como Odoo, **es copyleft**, lo que decide la arquitectura: se usa como
banco de validación interactivo en **proceso separado**, nunca enlazado al entregable (ver Receta
80).

| Plataforma | Licencia | URL | Stack | Caso de uso | Stars | Región origen |
|------------|----------|-----|-------|-------------|-------|---------------|
| DWSIM | GPL-3.0 (35.149 B) | https://github.com/DanWBR/dwsim | VB.NET / .NET Framework + .NET 8, Windows/Linux/macOS | Simulador de procesos químicos estacionario **y dinámico** con GUI, modular secuencial. El simulador abierto más adoptado del plano | 548 | **LATAM (Brasil)** — evidencia del propio README: el badge de sitio apunta a `dwsim.inforside.com.br`, **no** inferido del nombre del autor (T104) |
| DWSIM 10 | GPL-3.0 (35.149 B) | https://github.com/DanWBR/dwsim10 | .NET 10, UI Avalonia, x64/arm64 | La reescritura viva de DWSIM: push el día de la medición. Es donde mirar si se evalúa adoptar | 65 | LATAM (Brasil), mismo autor y proyecto |
| IDAES PSE | BSD-3-Clause (2.877 B) | https://github.com/IDAES/idaes-pse | Python sobre Pyomo + IPOPT/CBC | **El contrapunto permisivo de DWSIM**: no tiene GUI, pero es el único del plano que plantea el flowsheet como problema de **optimización** y se puede distribuir | 363 | North America (consorcio DOE: UC/LBNL, Sandia, CMU, WVU) |
| BioSTEAM | NCSA (3.355 B) | https://github.com/BioSTEAMDevelopmentGroup/biosteam | Python | Biorrefinerías con **análisis tecno-económico y de incertidumbre integrados**. El único del plano que entrega el número financiero junto al balance de materia | 282 | North America (University of Illinois) |
| Metroscope Modeling Library | 🔴 **Modelica License 2** (12.104 B) — **no permisiva, no OSI** | https://github.com/Metroscope-dev/metroscope-modeling-library | Modelica | Modelos físicos de plantas **nucleares y de ciclo combinado**, orientados a diagnóstico de desempeño. Técnicamente valioso; **la licencia obliga a redistribuir derivados bajo ML2**, así que entra como referencia, no como base | 38 | EMEA (⚠️ por identidad de la organización; **no documentado en el repo**) |
| Choupo | GPL-3.0 | https://github.com/choupo-admin/choupo | TypeScript | Simulador estacionario «caja de vidrio» nuevo (4★, push 2026-11-30). Se registra como señal, **no se recomienda**: sin tracción | 4 | No declarada |

**La asimetría de este vertical, dicha en una línea:** el simulador **completo y usable** es GPL-3.0
y brasileño; la pieza **distribuible** es BSD-3 y del DOE, y no tiene interfaz. Un engagement que
necesite ambas cosas paga por el pegamento, y el pegamento es el entregable.

⚠️ **Lo que NO existe en este vertical, medido:** no hay ERP/CRM ni sistema de gestión de refinería
abierto. `digital twin refinery plant` → 0 repos, `refinery optimization linear programming` → 4
repos **todos sin licencia y con techo de 1★**, `pipeline integrity pigging corrosion` → 0,
`gas processing LNG simulation open source` → 0. **Décima confirmación consecutiva de que no hay
sistema de registro abierto en energía**, ahora también del lado de los hidrocarburos.


## SCADA / EMS / ADMS — el núcleo operativo

| Plataforma | Licencia | URL | Stack | Caso de uso | Stars | Región origen |
|------------|----------|-----|-------|-------------|-------|---------------|
| **{json:scada}** | GPL-3.0 | [riclolsen/json-scada](https://github.com/riclolsen/json-scada) | Node.js 24, Go 1.26, .NET 8, MongoDB 8, PostgreSQL 18, TimescaleDB, Grafana 13 | SCADA/EMS/IIoT completo con IEC 61850, ICCP, IEC 60870-5-101/104, DNP3, OPC-UA, OPC-DA, Modbus, MQTT/Sparkplug B | 513 | **LATAM (Brasil)** |
| **OSHMI** | GPL-3.0 | [riclolsen/OSHMI](https://github.com/riclolsen/OSHMI) | HMI de subestación | HMI SCADA para subestaciones y automatización | 467 | **LATAM (Brasil)** |
| **OpenEMS** | ⚠️ **DOBLE, por componente**: **EPL-2.0** (Edge + Backend) / **AGPL-3.0** (UI) — ver nota abajo | [OpenEMS/openems](https://github.com/OpenEMS/openems) | Java/OSGi + Angular | Energy Management System modular; desplegado en utilities europeas | 1634 | EMEA (Alemania) |
| **OpenRemote** | AGPL-3.0 | [openremote/core](https://github.com/openremote/core) | Java + Angular, MQTT | Plataforma IoT/EMS: assets, reglas, dashboards, gestión de EV | 2162 | EMEA (Países Bajos) |
| **MyEMS** | MIT | [MyEMS/myems](https://github.com/MyEMS/myems) | Python + React | EMS para edificios, fábricas, malls, hospitales y campus: electricidad, agua, gas, frío, calor | 763 | APAC (China) |

## Optimización y operación de activos

| Plataforma | Licencia | URL | Stack | Caso de uso | Stars | Región origen |
|------------|----------|-----|-------|-------------|-------|---------------|
| **EOS (Akkudoktor)** | Apache-2.0 | [Akkudoktor-EOS/EOS](https://github.com/Akkudoktor-EOS/EOS) | Python, FastAPI | Energy Optimization System: optimiza distribución y despacho con PV, batería y tarifa dinámica | 1731 | EMEA (Alemania) |
| **Scaphandre** | Apache-2.0 | [hubblo-org/scaphandre](https://github.com/hubblo-org/scaphandre) | Rust | Agente de metrología de consumo energético de cómputo; exporta a Prometheus | 2019 | EMEA (Francia) |
| **vessim** | MIT | [dos-group/vessim](https://github.com/dos-group/vessim) | Python | Simulación de sistemas energéticos de **datacenter** (carbono, batería, PV on-site) | 103 | EMEA (Alemania) |

## Movilidad eléctrica y carga (el vertical con más tracción open source)

| Plataforma | Licencia | URL | Stack | Caso de uso | Stars | Región origen |
|------------|----------|-----|-------|-------------|-------|---------------|
| **evcc** | MIT | [evcc-io/evcc](https://github.com/evcc-io/evcc) | Go + Vue | Carga inteligente de EV con excedente solar y tarifa dinámica; **el repo energético open source con más tracción de esta KB** (7638 ★ / 1649 forks) | 7638 | EMEA (Alemania) |
| **SteVe** | GPL-3.0 | [steve-community/steve](https://github.com/steve-community/steve) | Java | Servidor OCPP y gestión de estaciones de carga en producción | 1151 | EMEA (Alemania) |
| **ocpp (Python)** | MIT | [mobilityhouse/ocpp](https://github.com/mobilityhouse/ocpp) | Python | Implementación del Open Charge Point Protocol | 1052 | EMEA |

## Conectividad de campo / protocolos (la capa que nadie quiere escribir dos veces)

| Plataforma | Licencia | URL | Stack | Caso de uso | Stars | Región origen |
|------------|----------|-----|-------|-------------|-------|---------------|
| **node-opcua** | MIT | [node-opcua/node-opcua](https://github.com/node-opcua/node-opcua) | TypeScript/Node | Stack OPC UA completo: puente a histórico industrial y PLC | 1671 | Global |
| **libiec61850** | GPL-3.0 | [mz-automation/libiec61850](https://github.com/mz-automation/libiec61850) | C | Librería de referencia de los protocolos IEC 61850 (MMS, GOOSE, SV) | 1253 | EMEA (Alemania) |
| **mbmd** | BSD-3-Clause | [volkszaehler/mbmd](https://github.com/volkszaehler/mbmd) | Go | Daemon de lectura de medidores e inversores Modbus | 281 | EMEA (Alemania) |

## Control distribuido y simulación operativa (añadido en el segundo pase del 2026-11-20)

| Plataforma | Licencia | URL | Stack | Caso de uso | Stars | Región origen |
|------------|----------|-----|-------|-------------|-------|---------------|
| **VOLTTRON** | **Apache-2.0** | [VOLTTRON/volttron](https://github.com/VOLTTRON/volttron) | Python, bus de mensajes, drivers BACnet/Modbus | Plataforma de **agentes en el borde**: corre lógica de control junto al equipo, con aislamiento entre agentes. PNNL/Battelle; desplegada en edificios y equipos de red | 504 | North America |
| **GridLAB-D** | ⚠️ **licencia propia Battelle v5.3** (no OSI) | [gridlab-d/gridlab-d](https://github.com/gridlab-d/gridlab-d) | C++ | Simulación de distribución que acopla red, edificios, mercados y DER en un solo motor; del DOE/PNNL | 221 | North America |
| **OpenDSS (vía dss-extensions)** | BSD-3 + derechos gov. EE. UU. | [dss-extensions/OpenDSSDirect.py](https://github.com/dss-extensions/OpenDSSDirect.py) | Python / C-API | Motor de análisis de distribución de EPRI, accesible desde Python: el estándar de facto para estudios de alimentadores | 119 | Global |

**Por qué `VOLTTRON` importa para la arquitectura de un engagement**: resuelve el problema que las
otras plataformas de esta página dejan abierto. `openremote` es **AGPL** y `json-scada` es **GPL**;
poner lógica propietaria dentro de ellas contamina. (`OpenEMS` **ya no pertenece a ese grupo**: su
Edge y su Backend son **EPL-2.0** y sólo la UI es AGPL — ver la nota de licencia por componente.) `VOLTTRON` es
**Apache-2.0** y está diseñado precisamente para alojar agentes de terceros. Es el lugar donde la
capa agéntica MIT puede *ejecutarse* sin cruzar un límite de licencia.

**Nota de gobernanza**: el proyecto está migrando a la Eclipse Foundation
([eclipse-volttron/volttron](https://github.com/eclipse-volttron/volttron), Apache-2.0). Hoy esa org
tiene **0 ★ y último push 2026-07-21**: la fuente de verdad sigue siendo `VOLTTRON/volttron`. Vigilar
el cambio antes de fijar una dependencia en un contrato plurianual.

## Upstream de petróleo y gas

El subsector existe en open source, es activo y es **100 % GPL-3.0** en lo que se encontró:

| Plataforma | Licencia | URL | Stack | Caso de uso | Stars | Región origen |
|------------|----------|-----|-------|-------------|-------|---------------|
| **OPM Flow** | **GPL-3.0** | [OPM/opm-simulators](https://github.com/OPM/opm-simulators) | C++ | Simulación de yacimientos (black-oil, composicional, CO₂): referencia open source del sector | 182 | EMEA (Noruega/Alemania) |
| **ERT** | **GPL-3.0** | [equinor/ert](https://github.com/equinor/ert) | Python | Ensembles de modelos dinámicos y asimilación de datos; herramienta de producción de **Equinor** | 167 | EMEA (Noruega) |
| **webviz-subsurface** | **GPL-3.0** | [equinor/webviz-subsurface](https://github.com/equinor/webviz-subsurface) | Python / Dash | Dashboards de datos de subsuelo | 62 | EMEA (Noruega) |

**Consecuencia directa**: el patrón de "empotrar la librería en el producto del cliente" —válido con
`PyPSA`, `pvlib` o `pandapower`— **no aplica** aquí. En O&G hay que tratar el simulador como el
sistema de registro: contenedor aparte, intercambio por archivos o API, y la capa de IA del lado de
afuera. Presupuestar la integración, no la licencia.

## Plataformas de datos de mercado

| Plataforma | Licencia | URL | Stack | Caso de uso | Stars | Región origen |
|------------|----------|-----|-------|-------------|-------|---------------|
| **API_XM** | **MIT** (`XM S.A. E.S.P.`) | [EquipoAnaliticaXM/API_XM](https://github.com/EquipoAnaliticaXM/API_XM) | Python | Acceso a datos del mercado eléctrico colombiano —generación, demanda, precio de bolsa, emisiones— publicado por el **operador del Sistema Interconectado Nacional** | 75 | **LATAM (Colombia)** |
| **hass-entso-e** | Apache-2.0 | [JaccoR/hass-entso-e](https://github.com/JaccoR/hass-entso-e) | Python | Precios day-ahead de ENTSO-E: la vía más corta a precio horario europeo en un piloto | 280 | EMEA |

**23 plataformas reales** (16 del primer pase + 7 del segundo); **34 tras los pases tercero y
cuarto** (ver secciones fechadas). Ninguna fila es plantilla.

## Comercial de utility: facturación, medición y gestión de cliente (añadido en el tercer pase del 2026-11-20)

Esta KB tenía cubierto el lado **operativo** (SCADA, EMS, ADMS, protocolos) y nada del lado
**comercial**. En un encargo de utility el CIS/billing suele ser la mitad del alcance. No existe un
"Odoo de la energía" —un único sistema que cubra ERP + CRM + facturación + MDM—; lo que hay es un
conjunto de piezas que se componen, y conviene decirlo así en una propuesta.

| Plataforma | Licencia | Qué cubre | Stars | Forks | Último push | Región origen |
|------------|----------|-----------|-------|-------|-------------|---------------|
| [killbill/killbill](https://github.com/killbill/killbill) | **Apache-2.0** | Facturación y pagos por suscripción y por uso: catálogo de tarifas, medición de consumo, facturación, cobros. Maduro y desacoplado del sector | 5858 | 988 | 2026-11-19 | North America |
| [openmeterio/openmeter](https://github.com/openmeterio/openmeter) | **Apache-2.0** | Medición y agregación de eventos de uso a gran escala para facturar por consumo (hoy parte de Kong) | 2457 | 245 | 2026-11-19 | EMEA |
| [EnAccess/micropowermanager](https://github.com/EnAccess/micropowermanager) | **MIT** | Gestión completa de **utilities descentralizadas**: clientes, medidores, tarifas, prepago y cobro para mini-redes. Pensado para electrificación distribuida | 30 | 30 | 2026-11-19 | EMEA |
| [frappe/erpnext](https://github.com/frappe/erpnext) | ⚠️ **GPL-3.0** | ERP generalista de gran tracción, base sobre la que existen apps de utility billing | 41460 | 13572 | 2026-11-20 | APAC |
| [navariltd/utility-billing](https://github.com/navariltd/utility-billing) | ⚠️ **AGPL-3.0** | App de facturación de servicios y gestión de propiedades sobre ERPNext: lecturas de medidor, tarifas, inquilinos | 70 | 84 | 2026-11-18 | EMEA |

### Cómo elegir entre ellas (la decisión real)

- **Utility regulada de tamaño medio, entregable propietario** → `killbill` (Apache-2.0) como motor
  de facturación + `openmeter` (Apache-2.0) para la agregación de consumo. Ambos permisivos: el
  producto resultante se puede cerrar. Ninguno sabe de energía, así que la lógica tarifaria
  regulatoria es desarrollo propio — presupuestarla, no asumirla.
- **Mini-red, electrificación rural, prepago** → `micropowermanager` (MIT). Es el único que entiende
  el dominio de fábrica. 30 ★: funciona, pero no hay comunidad que sostenga un incidente; evaluar
  soporte propio.
- **ERPNext sólo si el cliente ya lo usa.** `erpnext` es GPL-3.0 y la app de utility billing es
  **AGPL-3.0**. Un SaaS construido sobre esa app activa la cláusula de red: hay que ofrecer el
  código del servicio. Para un entregable de marca blanca es, casi siempre, un no.

### Sala de control: la capa human-in-the-loop

| Plataforma | Licencia | Qué cubre | Stars | Forks | Último push | Región origen |
|------------|----------|-----------|-------|-------|-------------|---------------|
| [opfab/operatorfabric-core](https://github.com/opfab/operatorfabric-core) | **MPL-2.0** | Plataforma LF Energy de sala de control: agrega y encamina tarjetas de acción al operador, con trazabilidad y aceptación explícita | 42 | 29 | 2026-11-19 | EMEA |

Es el destino natural de cualquier recomendación agéntica en operación de red. Ningún TSO permite
ejecución automática de maniobras; sin una capa de aceptación humana trazable, un piloto agéntico
de red no pasa de demo.

## ERP/CRM generalista: la respuesta honesta a "¿cuál es el Odoo de la energía?" (cuarto pase, 2026-11-20)

El tercer pase estableció que no existe un sistema único que cubra ERP + CRM + facturación + MDM para
utilities. Este pase lo confirmó buscándolo explícitamente y conviene cerrar la pregunta con datos:

**No existe ningún ERP/CRM open source específico de energía con licencia MIT o Apache 2.0.** Lo que
hay son dos caminos:

| Plataforma | Licencia | Qué cubre | Stars | Forks | Último push | Región origen |
|------------|----------|-----------|-------|-------|-------------|---------------|
| [apache/ofbiz-framework](https://github.com/apache/ofbiz-framework) | **Apache-2.0** | Suite Java de ERP + CRM + e-commerce + SCM + MRP. Proyecto top-level de Apache desde 2006. **La opción permisiva más madura** para la capa empresarial | 1151 | 766 | 2026-11-19 | Global |
| [ishandutta2007/Awesome-Energy-Utilities-CRM](https://github.com/ishandutta2007/Awesome-Energy-Utilities-CRM) | **MIT** | Catálogo curado de CRM, facturación y medición para utilities. Creado 2026-10-12; **0 ★, sin tracción** — útil como punto de partida de búsqueda, no como referencia | 0 | 0 | 2026-10-12 | Global |

**La decisión, dicha sin rodeos**: `OFBiz` es Apache-2.0, maduro (766 forks) y **no sabe nada de
energía**. `ERPNext` tiene 41k ★ pero es GPL-3.0 y su app de utility billing es AGPL-3.0. Por tanto:

- **Entregable propietario / marca blanca** → `OFBiz` (Apache-2.0) para ERP/CRM + `killbill`
  (Apache-2.0) para facturación + `openmeter` (Apache-2.0) para agregación de consumo. Las tres
  permisivas. La lógica tarifaria regulada es **desarrollo propio**: presupuestarla explícitamente.
- **El cliente ya usa ERPNext** → extenderlo, aceptando el régimen GPL/AGPL y sus consecuencias
  para un SaaS multi-tenant.
- **Lo que no hay que hacer**: prometer un "vertical energético open source listo" en la capa
  comercial. No existe. Lo que existe es un conjunto de piezas permisivas y un trabajo de
  integración real y facturable.

## Flexibilidad y verificación de ahorro como plataforma (añadido en el cuarto pase)

| Plataforma | Licencia | Qué cubre | Stars | Forks | Último push | Región origen |
|------------|----------|-----------|-------|-------|-------------|---------------|
| [FlexMeasures/flexmeasures](https://github.com/FlexMeasures/flexmeasures) | **Apache-2.0** | Plataforma LF Energy de *scheduling* de flexibilidad: baterías, carga de EV, bombas de calor, con forecasting integrado. 248 issues abiertas = comunidad activa | 217 | 66 | 2026-11-19 | EMEA |
| [opendsm/opendsm](https://github.com/opendsm/opendsm) | **Apache-2.0** | Métodos estándar de consumo normalizado (NMEC) y ahorro medido. Linaje OpenEEmeter/CalTRACK, diez años de historia | 244 | 76 | 2026-11-14 | North America |
| [GridProtectionAlliance/openPDC](https://github.com/GridProtectionAlliance/openPDC) | **MIT** | Concentrador de datos de sincrofasores (IEEE C37.118) de producción: observabilidad de red de alta resolución sin plataforma propietaria | 159 | 67 | 2026-11-15 | North America |

**Esta fila cambia la forma de vender un proyecto de eficiencia.** El patrón habitual —"ponemos IA a
optimizar y el cliente ahorra"— se cae en la primera auditoría porque el ahorro no es demostrable con
un método aceptado. `FlexMeasures` (decide cuándo) + `opendsm` (certifica cuánto), ambas Apache-2.0 y
empotrables en un entregable cerrado, convierten el ahorro en una cifra firmable. Es, de todo lo
encontrado en los cuatro pases, la combinación con el camino más corto a facturación.

## Plataformas de datos de mercado: ampliación del quinto pase (2026-11-20)

La sección de arriba listaba las fuentes institucionales por país. Lo que faltaba son las **dos
librerías canónicas** que leen un mercado entero con una sola interfaz. No son plataformas verticales
en el sentido de "sistema a customizar", pero son la **dependencia de arranque** de todas las
recetas: sin esta capa, un piloto empieza escribiendo *scrapers*.

| Plataforma | Licencia | Cobertura | ★ | Rol en un encargo |
|------------|----------|-----------|---|-------------------|
| [fboerman/entsoe-py](https://github.com/fboerman/entsoe-py) | **MIT** | Toda Europa vía API de ENTSO-E: precios, generación, carga, flujos | 745 | Primer día de cualquier proyecto EMEA |
| [gridstatus/gridstatus](https://github.com/gridstatus/gridstatus) | **BSD-3-Clause** | CAISO, ERCOT, PJM, MISO, SPP, NYISO, ISO-NE | 456 | Primer día de cualquier proyecto North America |
| [singularity-energy/open-grid-emissions](https://github.com/singularity-energy/open-grid-emissions) | **MIT** | Generación y **emisiones horarias** de EE. UU. | 96 | Capa de carbono verificable (sólo EE. UU.) |
| [entsoe/application-profiles-library](https://github.com/entsoe/application-profiles-library) | **Apache-2.0** | Artefactos RDFS/SHACL oficiales de CGMES | 29 | Validación de intercambio de modelos de red en EMEA |
| [jo20ow/Obsyd](https://github.com/jo20ow/Obsyd) | ⚠️ **AGPL-3.0** | 37 zonas de oferta europeas, 15 min | 12 | Útil para análisis interno; **no en SaaS de cliente** |

**Decisión práctica:** en EMEA, `entsoe-py` (MIT) y no `Obsyd` (AGPL). En North America, `gridstatus`
más `open-grid-emissions`, ambos permisivos, encadenables con `carbon-aware-sdk` (MIT, ya en la KB).
**En LATAM y APAC no existe equivalente de cobertura regional**: hay que ir país por país (`API_XM`
en Colombia, `OMIEData` en España) y presupuestar la ingesta.

## Dimensionado de activo como servicio: la plataforma que faltaba antes de cualquier EMS

Antes de instalar un EMS hay que decidir **qué activo instalar**. Esa pregunta tenía su plataforma
abierta y esta KB no la tenía:

| Plataforma | Licencia | Qué resuelve | ★ |
|------------|----------|--------------|---|
| [NatLabRockies/REopt_API](https://github.com/NatLabRockies/REopt_API) | ⚠️ BSD-3 + **marca REopt®** | Mezcla óptima de solar + BESS + genset contra la tarifa real del emplazamiento. Es el motor de reopt.nrel.gov | 128 |
| [sylvan-energy/gridpath](https://github.com/sylvan-energy/gridpath) | **Apache-2.0** | Planificación **y** operación en un mismo modelo | 138 |
| [NatLabRockies/HOPP](https://github.com/NatLabRockies/HOPP) | **BSD-3-Clause** | Plantas híbridas: renovable + almacenamiento + H₂ | 41 |
| [NatLabRockies/GEOPHIRES-X](https://github.com/NatLabRockies/GEOPHIRES-X) | **MIT** | Tecno-economía geotérmica completa | 67 |
| [NatLabRockies/OpenStudio](https://github.com/NatLabRockies/OpenStudio) | ⚠️ BSD-3 + **marca OpenStudio®** | SDK de modelado energético de edificio sobre EnergyPlus | 660 |

**Secuencia correcta en un encargo de energía distribuida:** `REopt_API` decide el activo →
`OpenEMS`/`FlexMeasures` lo opera → `opendsm` certifica el ahorro. Las tres piezas existen, son
abiertas y **no estaban conectadas en esta KB** hasta este pase.

⚠️ **Las dos marcadas no son BSD limpias.** `REopt®` y `OpenStudio®` llevan cláusula de marca: el
nombre no puede aparecer en el producto ni en material promocional, y una versión modificada debe
citar el original. Es la misma restricción ya registrada para `EnergyPlus`. **No bloquea el uso;
bloquea el naming.**

## Datos sintéticos de consumo: la plataforma que desbloquea el entrenamiento en EMEA

| Plataforma | Licencia | Qué resuelve | ★ |
|------------|----------|--------------|---|
| [OpenSynth-energy/OpenSynth](https://github.com/OpenSynth-energy/OpenSynth) | **Apache-2.0** | Modelos generadores de perfiles **sintéticos** de consumo de contador (cohorte LF Energy) | 77 |
| [Enapter/marketplace](https://github.com/Enapter/marketplace) | **MIT** | *Blueprints* para integrar cualquier dispositivo en un EMS | 61 |

**Por qué `OpenSynth` es estratégico y no accesorio.** La inteligencia de mercado de este pase
registra que la Comisión Europea señala **GDPR, recolección y preprocesado** como barreras para
entrenar modelos de red. Un cliente europeo que no puede exportar datos de medición no puede entrenar
`openstef` ni `BuildingsBench` — pero **sí** puede entrenar sobre perfiles sintéticos y luego
afinar en sitio. `OpenSynth` convierte un bloqueo legal en una fase de proyecto.

**`Enapter/marketplace`** resuelve el problema aburrido y caro de todo EMS: cada inversor, contador y
cargador habla distinto. Es un catálogo MIT de integraciones de dispositivo, no una plataforma.

## Decimocuarto pase (2026-11-21): `OpenEMS` no es AGPL, y eso cambia la arquitectura de un EMS de cliente

**Es la corrección más valiosa de este pase y nace de una contradicción interna de esta propia KB.**
El catálogo decía `OpenEMS` = **AGPL-3.0** en seis lugares; la Receta 35 de `compose/patterns.md`
decía `OpenEMS` = **EPL-2.0**. No podían ser las dos. Resuelto por byte-read: **las dos estaban mal
tal y como estaban escritas, porque el repo tiene dos licencias a la vez.**

Lo que dice el `README` de `OpenEMS/openems`, en su sección *License*:

| Componente | Licencia | Archivo (rama `develop`) | Byte-read |
|------------|----------|--------------------------|-----------|
| **OpenEMS Edge** (el controlador) | **Eclipse Public License 2.0** | `LICENSE-EPL-2.0` | **14.474 B**, verbatim EPL-2.0 (`eclipse`×2, `affero`×0, `lesser`×0) |
| **OpenEMS Backend** (el servidor) | **Eclipse Public License 2.0** | `LICENSE-EPL-2.0` | ídem |
| **OpenEMS UI** (Angular) | **GNU AGPL v3** | `LICENSE-AGPL-3.0` | **35.184 B**, verbatim AGPL-3.0 (`affero`×15, `eclipse`×0) |

Copyright 2016-2026 OpenEMS Association e.V.; incluye software desarrollado en FENECON GmbH.

### La consecuencia comercial, que es el punto

**La cláusula de red del AGPL afecta sólo a la interfaz de usuario.** El controlador y el servidor
—que son **exactamente las piezas que un integrador empotra y extiende**— son **EPL-2.0, que no
tiene cláusula de red.** Por tanto:

> Se puede construir un **EMS comercial sobre `OpenEMS` Edge + Backend y mantener el código propio
> cerrado**, siempre que la UI Angular se sustituya por una propia o se trate por separado.

Eso **invierte** el consejo que esta KB venía dando para `OpenEMS` ("AGPL → aislar detrás de una
API" / "o se acepta liberar o se compra licencia"). Para `openremote` el consejo **sigue siendo
correcto** y se ha re-verificado (ver abajo); para `OpenEMS` era una restricción que no existía, y
que descartaba de facto la plataforma EMS **más desplegada de EMEA** (1.634 ★, utilities europeas).

### `openremote`: el positivo previo de la KB se confirma, y su archivo de licencia enseña otra cosa

`openremote` **sí es AGPL-3.0-or-later** — confirmado en el propio archivo: *"you can redistribute
it and/or modify it under the terms of the GNU Affero General Public License ... either version 3 ...
or any later version"*. **El registro previo de la KB era correcto y se mantiene** (T48).

Pero su `LICENSE.txt` mide **172.958 B / 2.697 líneas**, porque tras la concesión declara: *"This
software is a collective work, it combines the following independent works"*, y enumera **el
inventario de licencias de sus dependencias** (ANTLR BSD, aopalliance dominio público, logback
Eclipse Distribution License, cglib Apache-2.0, …).

⚠️ **Trampa de detección:** un `grep` de `LESSER` sobre ese archivo devuelve **35** coincidencias y
uno de `GNU GENERAL PUBLIC` devuelve **30** — un verificador automático etiquetaría `openremote`
como LGPL o GPL. **No lo es: es AGPL-3.0 y *envía* código de terceros bajo ~7 familias de licencia.**
Para un entregable de cliente, esa lista de materiales es justo lo que pide una revisión legal, y
está publicada: es un activo, no un problema, **si se lee como lo que es.**

- Los dos slugs están vivos y sirven el **mismo** `LICENSE.txt` (172.958 B):
  [`openremote/core`](https://github.com/openremote/core) (el que usa esta KB) y
  [`openremote/openremote`](https://github.com/openremote/openremote). Se mantiene `core`.

## ERP/CRM energético: por fin tiene nombre propio, es LGPL-3.0 y está parada

**Esto NO contradice la conclusión del cuarto y sexto pase: la confirma, y explica por qué.** Esos
pases cerraron la pregunta así: *"no existe ningún ERP/CRM open source específico de energía con
licencia **MIT o Apache 2.0**"*. Ese enunciado **sigue siendo cierto palabra por palabra**. Lo que
este pase añade es **el artefacto que ningún pase anterior había nombrado** —`opentaps` no aparecía
ni una sola vez en los ocho archivos— y la razón exacta de su ausencia: **es LGPL-3.0**, así que
**nunca podía aparecer en un barrido filtrado por MIT/Apache**. El filtro estaba bien y el hueco era
real; lo que faltaba era saber **qué** había justo al otro lado del filtro.

> **Lección de método, aplicable a todo hueco ya "cerrado" de cualquier KB:** un hueco medido con un
> filtro de licencia se cierra para *esa* licencia, no para el sector. Vale la pena re-ejecutar la
> consulta **sin** el filtro una vez, no para cambiar la conclusión sino para **poder nombrar lo que
> queda fuera**. Un cliente que pregunta *"¿y no hay nada?"* merece "sí hay uno, es LGPL-3.0 y está
> parado desde 2024" en lugar de "no hay nada permisivo".

Conviene registrarlo **con sus dos defectos**, porque es lo que va a aparecer en cualquier búsqueda
de cliente:

| Plataforma | Licencia | Repo | Estado | ★ |
|------------|----------|------|--------|---|
| **opentaps SEAS** | ⚠️ **LGPL-3.0** | [opentaps/opentaps_seas](https://github.com/opentaps/opentaps_seas) | *Smart Energy Applications Suite*. ⚠️ **sin push desde 2024-02-07** (~2,8 años) | 88 |
| **opentaps 1** (ERP+CRM Java original) | NOASSERTION | [opentaps/opentaps-1](https://github.com/opentaps/opentaps-1) | Histórico; sin push desde 2019 | 23 |

`opentaps` hizo en 2019 la transición *"de ERP a Smart Energy"* y su trabajo energético se apoya en
protocolos industriales estándar (**MODBUS**, **BACnet**). Es el único candidato real de "Odoo del
sector energético" encontrado — y **no es permisivo ni está vivo**. La lectura honesta para un
cliente: **no existe hoy un ERP/CRM energético open source permisivo y mantenido**; lo que hay es
`Apache OFBiz` (Apache-2.0) como **framework ERP genérico** sobre el que habría que construir el
vertical, que es un proyecto, no una adopción.

> ⚠️ **COLISIÓN DE NOMBRES, y cuesta un pase entero si se cae en ella:**
> [`opentap/opentap`](https://github.com/opentap/opentap) (**262 ★**, Keysight, automatización de
> **test de instrumentación**) **no tiene nada que ver** con `opentaps/*` (ERP → smart energy). Una
> sola letra de diferencia.
> Igual de peligroso: [`thliebig/openEMS`](https://github.com/thliebig/openEMS) (**798 ★**) es un
> **solver de campos electromagnéticos FDTD**, no un EMS; `OpenEMS/openems` (1.634 ★) es el Energy
> Management System. **Se diferencian sólo por la caja de las letras.** Al buscar `openems` en
> GitHub, los dos primeros resultados son proyectos de dominios distintos.

## El riesgo de licencia es el criterio de selección, no una nota al pie

Este vertical está dominado por **copyleft**, a diferencia de la capa de agentes (casi toda MIT):

- **AGPL-3.0** (`openremote/core`, y **sólo la UI** de `OpenEMS`): la cláusula de red obliga a ofrecer el código fuente
  a los usuarios del servicio. Para un SaaS multi-tenant de cliente esto **es** la decisión
  arquitectónica: o se acepta liberar, o se compra licencia comercial, o se aísla por API.
  OpenRemote ofrece licenciamiento comercial alternativo.
- **GPL-3.0** (`json-scada`, `OSHMI`, `SteVe`, `libiec61850`): copyleft fuerte. Ejecutar como
  proceso separado y hablarle por protocolo/API **no** deriva obra; enlazarlo en el binario del
  cliente **sí**. MZ Automation vende licencia comercial de `libiec61850` precisamente para eso.
- ⚠️ **Licencia propia no OSI** (`GridLAB-D`): el permiso es amplio (usar, modificar, distribuir,
  sublicenciar, vender) pero (1) prohíbe usar el nombre *Battelle* **en cualquier forma** sin
  consentimiento escrito, (2) arrastra derechos del gobierno de EE. UU. cuyo término exacto "se
  identifica consultando a Battelle o al DOE" —o sea, **no está en el archivo**— y (3) **no figura
  en la lista OSI ni en SPDX**, así que un gate automático de compliance la marcará como
  desconocida. Resolver con legal **antes** de la auditoría, no durante.
- ⚠️ **GPL-3.0 sin alternativa permisiva** (`OPM Flow`, `equinor/ert`): en upstream de O&G no se
  encontró ningún equivalente permisivo con tracción. No es una opción entre varias: es la
  restricción del subsector.
- **Permisivas y seguras para empotrar**: `MyEMS` (MIT), `evcc` (MIT), `ocpp` (MIT), `node-opcua`
  (MIT), `EOS` (Apache-2.0), `scaphandre` (Apache-2.0), `vessim` (MIT), `mbmd` (BSD-3).

**Implicación de arquitectura**: para un engagement comercial, poner la plataforma copyleft
(json-scada, OpenEMS) como **sistema de registro aislado detrás de su propia API**, y construir la
capa agéntica —que es MIT— como servicio separado. Ese límite de proceso es lo que mantiene limpio
el código propietario del cliente.

## Sexto pase (2026-11-20): se volvió a buscar el "Odoo de la energía" y la respuesta del cuarto pase se confirma

Este pase repitió la búsqueda a propósito, con la consulta más amplia posible —plataforma de utility
que cubra ERP + CRM + **gestión de datos de medición (MDM)**, con licencia MIT o Apache— para
comprobar si la conclusión del cuarto pase seguía en pie. **Sigue en pie, y conviene dejar constancia
de qué se encontró en su lugar, para que nadie vuelva a gastar el tiempo.**

**Lo que devuelve la búsqueda son productos comerciales, no open source.** Ninguno de estos declara
licencia abierta y todos aparecen en lo alto de los resultados de "plataforma energía utility ERP CRM
MDM":

| Candidato | Qué es en realidad | Veredicto |
|-----------|--------------------|-----------|
| **Neta Open Suite** (Eng) | Suite de utility con CRM, ERP, gestión de pagos y un módulo de MDM. El "Open" del nombre **no indica licencia abierta** | ❌ comercial |
| **energy.platform** (Cloudflight) | Conecta CRM/ERP/sistemas operativos existentes y ofrece **API REST abierta** a datos de medición | ❌ comercial, API abierta ≠ código abierto |
| **MECOMS** | Meter Data Management comercial | ❌ comercial |
| **Jmix** | Plataforma de **desarrollo** con casos de uso de monitorización energética, mantenimiento de activos y flujos de datos de medición | ⚠️ es un framework de desarrollo, no un vertical energético |

**El falso positivo que más confunde, y hay que nombrarlo**: un nombre con la palabra *"Open"* no es
una licencia. **Neta Open Suite** es el caso exacto. Mismo fenómeno que esta KB ya catalogó con los
términos de búsqueda inutilizables: la palabra está, el significado no.

**Lo que sí es open source y ya estaba catalogado** (sin cambios en el veredicto): `opentaps/opentaps_seas`
(**LGPL-3.0**, 88 ★, 47 forks, ⚠️ **sin push desde 2024-02-07** — el proyecto pasó de ERP a *smart
energy* en 2019 y su suite ERP/CRM original está archivada como `opentaps-1`, `NOASSERTION`, último
push 2019); `EnAccess/micropowermanager` (**MIT**, 30 ★, 30 forks, **136 issues abiertas**, push
2026-11-19 — vivo y la única opción permisiva real para utility descentralizada o mini-red, con CRM y
*ticketing* incluidos); y la vía compuesta del cuarto pase: `apache/ofbiz-framework` (Apache-2.0) +
`killbill` (Apache-2.0) + `openmeter` (Apache-2.0).

**La conclusión operativa no cambia y se refuerza con dos pases de evidencia**: **no existe un ERP/CRM
open source específico de energía con licencia permisiva.** Lo que existe es un conjunto de piezas
permisivas más integración, y la lógica tarifaria regulada es **siempre desarrollo propio**. Para
mini-red y acceso a la energía, `micropowermanager` es la excepción que sí cubre el vertical completo
con MIT — y su relación de 136 issues sobre 30 ★ con push de esta semana es, por la regla del quinto
pase, señal de equipo activo.

## Séptimo pase (2026-11-20): el vertical de carga de EV sí tiene su "Odoo", y se llama EVerest + CitrineOS

Los pases 4 y 6 concluyeron que **no existe un "Odoo de la energía"** — una plataforma vertical única,
customizable, que cubra el negocio entero de una utility. Esa conclusión se mantiene para la utility.
**Para el subsector de carga de vehículo eléctrico, en cambio, la respuesta es que sí existe**, y este
pase la nombra: dos plataformas permisivas, complementarias, con gobernanza de fundación una y
comunidad amplia la otra.

| Plataforma | Licencia | ★ / forks | Qué es | Papel en una propuesta |
|-----------|----------|-----------|--------|------------------------|
| [EVerest/EVerest](https://github.com/EVerest/EVerest) | Apache-2.0 | 298 / 215 | Stack de software de carga completo, **proyecto LF Energy** | La base cuando el cliente **fabrica o opera** la estación |
| [citrineos/citrineos-core](https://github.com/citrineos/citrineos-core) | Apache-2.0 | 309 / 175 | **CSMS** (Charging Station Management System) OCPP 2.0.1 | La base cuando el cliente **gestiona una red** de estaciones de terceros |

**Por qué esto es una plataforma vertical y no una librería.** Un CSMS es el equivalente funcional de
un ERP para un operador de carga: gestiona activos (estaciones), transacciones (sesiones de carga),
tarifas, autorización de usuarios, y se integra con roaming y facturación. `citrineos-core` es
Apache-2.0 y habla **OCPP 2.0.1**, la versión que las licitaciones europeas ya exigen. La alternativa
histórica que esta KB tenía catalogada, [`steve-community/steve`](https://github.com/steve-community/steve)
(1151 ★), es **GPL-3.0** y OCPP 1.6: excelente como referencia, bloqueante como base de producto
cerrado. Ese es exactamente el tipo de decisión que este archivo existe para informar.

### El stack de prueba, que es lo que hace el proyecto vendible

La razón por la que este vertical es proponible con bajo riesgo es que **se puede probar entero sin
una sola estación física** — el mismo argumento que el pase 4 estableció para protocolos de
subestación, ahora disponible para carga:

| Capa | Repo | Licencia | Para qué |
|------|------|----------|----------|
| Carga sintética a escala | [SAP/e-mobility-charging-stations-simulator](https://github.com/SAP/e-mobility-charging-stations-simulator) | Apache-2.0 | Miles de estaciones OCPP-J simuladas contra el CSMS |
| Emulador de escritorio | [monta-app/ocpp-emulator](https://github.com/monta-app/ocpp-emulator) | Apache-2.0 | Demo ejecutable en una laptop, para la reunión |
| Simulador para agentes | [shiv3/ocpp-cp-simulator](https://github.com/shiv3/ocpp-cp-simulator) | Apache-2.0 | Se declara explícitamente *for AI agent testing* |
| Protocolo, incl. **OCPP 2.1** | [tommymalmqvist/rust-ocpp](https://github.com/tommymalmqvist/rust-ocpp) | Apache-2.0 | La única librería del conjunto que ya cubre 2.1 |
| Firmware de estación | [ChargeLab/OpenOCPP](https://github.com/ChargeLab/OpenOCPP) | Apache-2.0 | Lado embarcado, si el cliente fabrica hardware |
| Piloto residencial | [lbbrhzn/ocpp](https://github.com/lbbrhzn/ocpp) | MIT | Prueba en casa vía Home Assistant, coste cero |
| Roaming entre operadores | [ocpi/ocpi](https://github.com/ocpi/ocpi) | ⚠️ **NOASSERTION** | Especificación OCPI — **leer licencia antes de incorporar** |

⚠️ La única pieza con riesgo de licencia del stack es `ocpi/ocpi` (602 ★, licencia no resuelta por la
API de GitHub). Hay alternativa permisiva para el roaming:
[`IZIVIA/ocpi-toolkit`](https://github.com/IZIVIA/ocpi-toolkit) (MIT, 39 ★), más pequeño pero con
licencia clara.

## Gemelo digital y conectividad de campo como plataforma (séptimo pase)

Ninguna de estas es energética por diseño; las tres se usan en el sector y las tres son customizables
con IA encima, que es el criterio de este archivo.

| Plataforma | Licencia | ★ / forks | Qué es | Dónde encaja en energía |
|-----------|----------|-----------|--------|--------------------------|
| [thingsboard/thingsboard-gateway](https://github.com/thingsboard/thingsboard-gateway) | Apache-2.0 | 2204 / 1008 | Gateway IoT multiprotocolo hacia la plataforma ThingsBoard | Ingesta de medidores, inversores y PLC sin escribir drivers |
| [eclipse-ditto/ditto](https://github.com/eclipse-ditto/ditto) | EPL-2.0 | 953 / 297 | Framework de gemelo digital de Eclipse IoT | Estado de activo consultable: la capa que un agente necesita para "saber" |
| [syzygyhack/open-foundry](https://github.com/syzygyhack/open-foundry) | Apache-2.0 | 137 / 40 | Plataforma de ontología para gemelos operativos | Modelo semántico de planta/subestación sobre el que razona el LLM |

**La decisión real entre ellas.** `thingsboard-gateway` resuelve *adquisición* (hablar 30+
protocolos); `ditto` resuelve *representación* (un gemelo consultable por API); `open-foundry` resuelve
*semántica* (qué significa cada señal). En un proyecto de agentes energéticos se necesitan las tres
capas, y el error frecuente es comprar una creyendo que cubre las otras dos. ⚠️ `ditto` es **EPL-2.0**:
copyleft débil, compatible con producto comercial pero con obligación de publicar modificaciones del
propio Ditto.

## Cómo customizar con AI

1. Desplegar la plataforma base sin tocar su código (contenedor, su propia licencia, su propia API).
2. Añadir la capa agéntica como **servicio aparte**: `PowerMCP` / `EnergyPlus-MCP` / `pypsa-mcp`
   exponen las herramientas de ingeniería por MCP.
3. Envolver los flujos existentes con agentes que lean del histórico y escriban **solo** vía la API
   de la plataforma — nunca al actuador directamente.
4. UI conversacional sobre el sistema base, con los límites de seguridad en el servicio, no en el prompt.

## Octavo pase (2026-11-20): el PPA como plataforma, y la confirmación externa de que no hay CIS de utility abierto

### Lo nuevo: contratación de energía (PPA) deja de ser una hoja de cálculo

Esta KB registraba el **dato de mercado** del PPA —LATAM firmando por debajo de 0,06 USD/kWh,
Equinix contratando eólica y solar con Auren en Brasil, Microsoft comprometiendo 2.700 M USD en São
Paulo— y **no tenía ninguna herramienta abierta para estructurarlo**. Es el artefacto que un cliente
corporativo pide primero: *¿a qué precio y con qué riesgo firmo?*

| Plataforma | Licencia | Qué cubre | Stars | Último push | Región origen |
|------------|----------|-----------|-------|-------------|---------------|
| [open-energy-transition/pypsa-ppa](https://github.com/open-energy-transition/pypsa-ppa) | **MIT** | Simulación y optimización de **Power Purchase Agreements** bajo distintos escenarios, sobre PyPSA | 8 | 2026-11-09 | EMEA |
| [open-energy-transition/earthpv](https://github.com/open-energy-transition/earthpv) | **MIT** | Mapeo de solar en tejado desde imagen satelital gratuita: inventario de DER que la distribuidora no tiene | 22 | 2026-11-20 | EMEA |
| [open-energy-transition/rooftopsenti](https://github.com/open-energy-transition/rooftopsenti) | **MIT**, ⚠️ **archivado** | Detección de solar en tejado con Sentinel-2 a escala país/estado/provincia | 7 | 2026-07-05 | EMEA |
| [catalyst-cooperative/pudl](https://github.com/catalyst-cooperative/pudl) | **MIT** | Formularios de FERC, EIA y EPA convertidos en datos listos para análisis (EE. UU.) | 621 | 2026-11-20 | North America |

⚠️ **`pypsa-ppa` tiene 8 ★.** Es MIT y resuelve el problema correcto, pero no hay comunidad detrás:
tratarlo como **punto de partida de un acelerador propio**, no como plataforma con soporte. La
dependencia sólida de esa pila es PyPSA (MIT, ya catalogado); `pypsa-ppa` es la capa de escenarios
sobre ella.

### Confirmación independiente: no existe CIS/MDM de utility open source permisivo

El tercer pase concluyó esto buscando en GitHub. El octavo lo volvió a medir **por un canal
distinto** (búsqueda web de plataformas de *utility billing / CIS / MDM* permisivas) y el resultado
es el mismo, lo que sube la confianza de la afirmación de "no encontrado" a "medido dos veces por
canales independientes":

- Lo que aparece como CIS/MDM de utility es **producto comercial** (Fluentgrid, SMART360): ninguno
  open source.
- Lo permisivo que existe es **facturación genérica, no energética**: `killbill` (Apache-2.0) y
  `openmeter` (Apache-2.0), ya catalogados arriba. Las alternativas de moda —Lago, Flexprice— son
  **AGPLv3**, lo que las descarta para un entregable cerrado.
- **La lógica tarifaria regulada sigue siendo desarrollo propio en los cuatro regiones.** Esa frase
  es un argumento de venta, no una disculpa: es alcance facturable y defendible.

⚠️ **Trampa de término, para no volver a gastar un pase en ella:** en GitHub y en la web de producto,
**`MDM` significa casi siempre *mobile device management***, no *meter data management*. Headwind MDM
(Apache-2.0), Fleet (MIT), MicroMDM y NanoMDM (MIT) son gestión de dispositivos Android y Apple y no
tienen nada que ver con medición eléctrica. Los términos que sí funcionan para medición siguen siendo
`"smart meter"`, `DLMS`, `COSEM`, `rtlamr` y `"meter reading"`.


## Añadidos del noveno pase (2026-11-20)

### Operación de carga de EV: la plataforma vertical que esta KB tenía a medias

El octavo pase catalogó el lado del **CSMS** (`steve` GPL-3.0, `EVerest` Apache-2.0, `evcc` MIT,
`mobilityhouse/ocpp` MIT). Falta registrar como vertical la capa de **protocolo con el vehículo**,
que es la que decide si el producto puede hacer Plug & Charge:

| Plataforma | Licencia | URL | Stack | Caso de uso | ★ | Región origen |
|------------|----------|-----|-------|-------------|---|---------------|
| **Josev (comunidad)** | **Apache-2.0** | [ecog-io/josev](https://github.com/ecog-io/josev) | Python | "Sistema operativo" de estación de carga V2G: orquesta ISO 15118 + OCPP en el poste | 164 | EMEA |
| **iso15118** | **Apache-2.0** | [ecog-io/iso15118](https://github.com/ecog-io/iso15118) | Python | Pila ISO 15118 **-2, -20, -8**: Plug & Charge, autenticación por certificado, V2G | 250 | EMEA |

**Decisión de arquitectura que esto habilita:** con `josev` + `iso15118` (ambos Apache-2.0) el
operador de carga puede ofrecer Plug & Charge **sin licenciar una pila propietaria y sin tocar
GPL**. Si además necesita back-office, `EVerest` (Apache-2.0) encaja permisivo y `steve` (GPL-3.0)
exige el límite de proceso de la regla de arquitectura.

### Flexibilidad doméstica como vertical en EMEA (EEBus + S2)

| Plataforma | Licencia | URL | Stack | Caso de uso | ★ | Región origen |
|------------|----------|-----|-------|-------------|---|---------------|
| **eebus-go** | **MIT** | [enbility/eebus-go](https://github.com/enbility/eebus-go) | Go | Stack EEBUS para hablar con bombas de calor, wallboxes y baterías domésticas | 123 | EMEA |
| **openeebus** | **Apache-2.0** | [NIBEGroup/openeebus](https://github.com/NIBEGroup/openeebus) | C (SHIP + SPINE) | Igual, publicado por el **fabricante** NIBE: referencia de conformidad del lado del equipo | 68 | EMEA (Suecia) |
| **FlexMeasures + S2** | **Apache-2.0** | [FlexMeasures/flexmeasures-s2](https://github.com/FlexMeasures/flexmeasures-s2) | Python | Mensajería **S2 (EN 50491-12-2)** sobre el motor FlexMeasures ya catalogado | 2 | EMEA |

Que un **fabricante de bombas de calor** publique el stack de protocolo extiende T2 más allá de los
operadores de red: en EMEA el integrador ya no necesita una pila EEBus propietaria para controlar un
activo térmico doméstico. El contrapunto honesto: **el tooling del estándar S2 tiene 2 estrellas** —
la norma está, la comunidad no.

### Ingeniería de subestación como producto customizable

| Plataforma | Licencia | URL | Stack | Caso de uso | ★ | Región origen |
|------------|----------|-----|-------|-------------|---|---------------|
| **Open-SCD** | **Apache-2.0** | [openscd/open-scd](https://github.com/openscd/open-scd) | Web components / TypeScript | Editor de **SCL (IEC 61850-6 Ed2)**: configuración de subestación digital | 145 | EMEA |

⚠️ **Estado real antes de proponerlo:** push **2026-01-12 (10 meses)** y **229 issues abiertas**. Es
el único editor SCL abierto y es Apache-2.0, lo que lo hace la base correcta para una herramienta de
ingeniería con capa agéntica encima; pero el mantenimiento hay que asumirlo en el presupuesto, no
darlo por hecho.

### Atlas del sistema eléctrico nacional (LATAM, México)

| Plataforma | Licencia | URL | Stack | Caso de uso | ★ | Región origen |
|------------|----------|-----|-------|-------------|---|---------------|
| **atlas-sen** | **MIT** (API dice `NOASSERTION`; rescatada en `LICENSE` crudo: *"Copyright (c) 2026 Batu Energy"*) | [batuenergy/atlas-sen](https://github.com/batuenergy/atlas-sen) | Web interactiva | Atlas abierto del **Sistema Eléctrico Nacional de México**: generación y transmisión | 10 | **LATAM (México)** |

Creado 2026-06-21, **push 2026-11-20 (hoy)**, respaldado por una empresa (Batu Energy). Es el
**segundo repo institucional de origen LATAM** que esta KB registra en energía, después de
`json-scada` / `OSHMI` (Brasil) — y el primero de México. Dato de contraste en la misma consulta:
`AngelCarballoCremades/CENACE-Scraper-Dashboard` (scraper de CENACE, **sin licencia**, 7 ★) está
**muerto desde 2021**. La vía viva para México es `atlas-sen`, no el scraper.

## Décimo pase (2026-11-20): la plataforma de datos operativos que faltaba, y es MIT

**La pregunta que un cliente de utility hace siempre y esta KB no sabía responder: "¿con qué
reemplazo o complemento mi historiador?"** Nueve pases catalogaron SCADA/EMS (`OpenEMS`,
`openremote`, `json-scada`), modelado (`pandapower`, `PyPSA`) y datos de mercado (`gridstatus`,
`entsoe-py`). El **histórico operativo** —la pieza donde vive la serie temporal de la red, hoy
ocupada por el PI System de AVEVA/OSIsoft— estaba ausente.

Es [`GridProtectionAlliance`](https://github.com/GridProtectionAlliance), y es una plataforma, no
piezas:

| Capa | Repo | Licencia | ★ | Push |
|------|------|----------|---|------|
| **Histórico de series temporales** | [openHistorian](https://github.com/GridProtectionAlliance/openHistorian) | **MIT** | 207 | 2026-11-15 |
| **Ingesta fasorial** | [openPDC](https://github.com/GridProtectionAlliance/openPDC) + [gsf](https://github.com/GridProtectionAlliance/gsf) | **MIT** | 159 / 179 | 2026-11-15 |
| **Sincronización de tiempo** | [PTPSync](https://github.com/GridProtectionAlliance/PTPSync) | **MIT** | 97 | 2026-11-15 |
| **Analítica de perturbaciones** | [openXDA](https://github.com/GridProtectionAlliance/openXDA) | **MIT** | 20 | 2026-11-19 |
| **Calidad de onda (front)** | [PQDashboard](https://github.com/GridProtectionAlliance/PQDashboard) | **BSD-3-Clause** | 23 | 2026-08-10 |
| **Recolección de medidores** | [openMIC](https://github.com/GridProtectionAlliance/openMIC) | **MIT** | 18 | 2026-11-15 |
| **Analítica en el lazo** | [openECA](https://github.com/GridProtectionAlliance/openECA) | **MIT** | 16 | 2026-11-15 |
| **Intercambio entre control rooms** | [SIEGate](https://github.com/GridProtectionAlliance/SIEGate) | **MIT** | 9 | 2026-11-15 |
| **Visualización** | [openHistorian-grafana](https://github.com/GridProtectionAlliance/openHistorian-grafana) | **MIT** | 9 | 2026-02-22 |

**La pieza comercialmente más astuta del conjunto no es el historiador: es
[`osisoftpi-grafana`](https://github.com/GridProtectionAlliance/osisoftpi-grafana) (Apache-2.0,
65 ★, 36 forks, push 2026-11-16).** Un plugin de Grafana para el PI System permite entrar en un
cliente **sin pedirle que migre su histórico** — se lee lo que ya tiene y se construye la capa de
analítica e IA encima. Es el patrón de adopción de menor fricción que ha encontrado esta KB para una
utility con instalación propietaria, y aplica igual en las cuatro regiones.

**Riesgos que hay que decir en la propuesta:**

- Es un stack **.NET/Windows** en su origen (GPA nace del mundo NERC/DOE norteamericano). Verificar
  el plan de despliegue antes de prometer contenedores Linux.
- `openECA` tiene **20 issues abiertas**, `PQDashboard` **21** y `openHistorian` **14**. Es software
  de verdad, con deuda de verdad.
- Las estrellas son bajas (9-207) para lo que son. Es software de **nicho operativo**, no de
  comunidad de desarrolladores: el indicador útil aquí es el push de noviembre de 2026 en diez
  repos, no el ranking.

### Medición: la frontera se movió un escalón, y conviene reescribir el presupuesto

El octavo pase concluyó —y el noveno cuantificó— que **no hay plataforma MDM abierta**. **Eso sigue
siendo verdad.** Lo que este pase cambia es la capa de abajo. La KB tenía registrado que
`u9n/dlms-cosem` es **Business Source License**, de donde se seguía que hablar el protocolo de
medidor obligaba a licencia comercial. Es falso:

| Capa de un meter-to-cash | Estado tras este pase | Pieza |
|--------------------------|----------------------|-------|
| **Protocolo de medidor (EMEA)** | ✅ **Permisivo** | [epri-dev/DLMS-COSEM](https://github.com/epri-dev/DLMS-COSEM) **BSD-3**, [dlms-access-point](https://github.com/epri-dev/dlms-access-point) **BSD-3** |
| **Protocolo de medidor (NA)** | 🟡 Existe, bloqueado | [epri-dev/c12test](https://github.com/epri-dev/c12test) (**ANSI C12**, `NOASSERTION`, 12 ★) |
| **Traducción a modelo de red** | ✅ **Permisivo** | [epri-dev/dlms-cim](https://github.com/epri-dev/dlms-cim) **BSD-3** (DLMS → CIM) |
| **Recolección** | ✅ **Permisivo y vivo** | [openMIC](https://github.com/GridProtectionAlliance/openMIC) **MIT**, push 2026-11-15 |
| **Gestión de datos de medición (MDM)** | ❌ **Sigue ausente** | Lo mejor del mercado abierto: 7 ★ y dos años sin push (medido en el pase 9) |
| **Tarifa regulada y facturación** | ❌ **Desarrollo propio** | Sustrato: `killbill` Apache-2.0, `openmeter` Apache-2.0 — **no conocen una tarifa eléctrica** |

**Consecuencia de presupuesto:** un SoW de metering ya **no** tiene que incluir escribir el
protocolo ni la recolección. Sigue teniendo que incluir el MDM y toda la lógica tarifaria. La
conclusión del cuarto pase ("no existe un Odoo de la energía") se mantiene intacta; lo que se reduce
es el tamaño del desarrollo a medida.

### Valoración de almacenamiento como plataforma de laboratorio

El noveno pase midió la oferta de optimización de BESS en **un** repo. Buscando por institución son
cinco, todos permisivos — y dos de ellos son plataformas con interfaz, no librerías:

| Plataforma | Licencia | Qué hace | ★ | Push |
|-----------|----------|----------|---|------|
| [sandialabs/snl-quest](https://github.com/sandialabs/snl-quest) | **BSD-3** *(rescatada)* | **QuESt**: aplicación de análisis de almacenamiento de Sandia, modular. ⚠️ 44 issues | 162 | 2026-11-09 |
| [epri-dev/StorageVET-deprecated](https://github.com/epri-dev/StorageVET-deprecated) | **BSD-3** | Valoración de almacenamiento de EPRI. ⚠️ El nombre dice `deprecated` | 64 | 2026-10-24 |
| [epri-dev/DER-VET](https://github.com/epri-dev/DER-VET) | **BSD-3** | Valoración de DER, con [GUI](https://github.com/epri-dev/DER-VET-GUI) ⚠️ **sin licencia** | 6 | 2026-10-21 |

⚠️ **Antes de comprometer `StorageVET-deprecated` en un alcance hay que resolver qué lo reemplaza**:
el repo se llama *deprecated* y tiene push de hace cuatro semanas, que es una combinación que no se
interpreta sola.

## Calor de distrito como vertical (décimo pase, 2026-11-20)

Vertical ausente en nueve pases, y es el **dominante en el norte y este de EMEA**: Escandinavia,
Alemania, Polonia y los bálticos calefaccionan por red, no por caldera individual.

| Repo | Licencia | Qué cubre | ★ | Push |
|------|----------|-----------|---|------|
| [oemof/DHNx](https://github.com/oemof/DHNx) | **MIT** | Optimización y simulación de la red de calor. ⚠️ 35 issues | 47 | 2026-11-14 |
| [jylambert/topotherm](https://github.com/jylambert/topotherm) | **MIT** | Optimización de **topología** (TU München) | 37 | 2026-10-06 |
| [oemof/tespy](https://github.com/oemof/tespy) | **MIT** | Ciclo térmico del lado de generación: bomba de calor, CHP, planta | 440 | 2026-11-19 |
| [oemof/oemof-demand](https://github.com/oemof/oemof-demand) | **MIT** | Perfiles de demanda de calor desde valores anuales | 76 | 2026-10-22 |

**Veredicto honesto, en los términos de esta KB:** `DHNx` + `topotherm` + `tespy` + `oemof-demand`
es un **estudio de red de calor** completo y todo MIT — dimensionado, topología, generación y
demanda. **No es una plataforma de operación**: no hay SCADA de calor, ni facturación de calor, ni
gestión de subestación térmica en open source. Vender estudio y diseño; no vender operación.


---
*Ver `compose/patterns.md` para recetas concretas que combinan estas plataformas con los agentes.*

## Undécimo pase (2026-11-20): la plataforma nuclear, la monitorización de consumo, y la cuarta confirmación externa de que no hay ERP de utility

### El patrón "plataforma + modelos" en nuclear: MOOSE como sistema customizable

La categoría que esta KB trata como vertical —un sistema real que se customiza, tipo Odoo u
OpenMRS— tiene un equivalente nuclear que el pase 10 declaró inexistente por error de consulta:

| Plataforma | Licencia | ★ | Qué es | Cómo se customiza |
|-----------|----------|---|--------|-------------------|
| [idaholab/moose](https://github.com/idaholab/moose) | LGPL-2.1 | 2409 | Entorno multifísica de elementos finitos del INL. **Es la plataforma**: los físicos escriben *kernels*, no resuelven ecuaciones | Módulos y *apps* derivadas. ⚠️ **LGPL-2.1: enlazable, no incrustable** sin análisis |
| [idaholab/raven](https://github.com/idaholab/raven) | **Apache-2.0** | 274 | **RAVEN**: la capa de riesgo probabilístico e incertidumbre **sobre** MOOSE | Plugins y modelos externos. Es la pieza permisiva del par |
| [idaholab/virtual_test_bed](https://github.com/idaholab/virtual_test_bed) | ⚠️ **CC-BY-4.0** | 81 (**103 forks**) | Modelos listos de reactores avanzados (microrreactor, SFR, HTGR, MSR) | Se bifurca y se adapta: 103 forks frente a 81 ★ dicen que es **material de partida**, no producto |
| [idaholab/DeepLynx](https://github.com/idaholab/DeepLynx) | **MIT** *(rescatada en crudo)* | 102 | Almacén de datos de **gemelo digital** orientado a grafo para integración de datos de ingeniería | La capa de integración del vertical |

**La lectura de vertical:** `MOOSE` + `RAVEN` + `virtual_test_bed` es exactamente el patrón "el
sistema existe y se customiza" —plataforma, capa analítica y modelos de referencia— para nuclear
avanzado. Y `DeepLynx` es la pieza de integración de datos de ingeniería, **MIT**, que sirve fuera de
nuclear. ⚠️ Pero el perfil de licencia obliga a una arquitectura concreta: lo propio del cliente se
construye **sobre** `RAVEN` (Apache-2.0) y `DeepLynx` (MIT), con `MOOSE` enlazado y respetando
LGPL-2.1, y los modelos de `virtual_test_bed` tratados como **datos CC-BY** (atribución obligatoria,
sin herencia de permiso de software).

### Monitorización de consumo en hardware abierto: útil como referencia, no como dependencia

`org:openenergymonitor` (92 repos) es la referencia del sector en medición de consumo con hardware
abierto, y es un caso de libro de por qué hay que leer licencias antes de prometer:

| Repo | Licencia | ★ | Push | Nota |
|------|----------|---|------|------|
| [EmonLib](https://github.com/openenergymonitor/EmonLib) | **AGPL-3.0** | 628 | 2023-05-08 | Librería de medida eléctrica. **AGPL: incompatible con producto cerrado** |
| [emonpi](https://github.com/openenergymonitor/emonpi) | ⚠️ sin licencia | 280 | 2026-10-11 | Monitor energético sobre Raspberry Pi: hardware + firmware. **Vivo** |
| [emonhub](https://github.com/openenergymonitor/emonhub) | ⚠️ sin licencia | 107 | 2026-11-11 | Servicio Python que entrega a MQTT/Emoncms. **Vivo** |
| [EmonESP](https://github.com/openenergymonitor/EmonESP) | ⚠️ sin licencia | 169 | 2023-09-22 | Puente serie-WiFi ESP8266 |

**Veredicto:** sirve como **arquitectura de referencia y banco de pruebas** para un piloto de
submedición (el patrón "arrancar sin subestación" que esta KB ya documenta). **No como dependencia de
producto**: la pieza con licencia es AGPL y el resto no tiene archivo de licencia. Para producto, la
ruta sigue siendo la capa de protocolo permisiva del pase 10 (`epri-dev/DLMS-COSEM` BSD-3,
`GridProtectionAlliance/openMIC` MIT).

### ERP/CRM/facturación de utility: cuarta medición, mismo resultado

La consulta mandada —`open source platform energy utility ERP CRM billing MIT Apache 2026`— devuelve
**cero plataformas específicas de utility**. Lo que hay es genérico, y conviene tenerlo nombrado con
su licencia porque es la respuesta honesta cuando el cliente pregunta:

| Pieza | Licencia | Qué cubre | Lo que **no** cubre |
|-------|----------|-----------|---------------------|
| [Apache OFBiz](https://ofbiz.apache.org/) | **Apache-2.0** | ERP/CRM sobre framework Java; proyecto *top-level* de Apache desde 2006 | Nada de dominio eléctrico |
| [Kill Bill](https://killbill.io/) | **Apache-2.0** (la edición enterprise *Aviate* es aparte) | Motor de facturación y suscripción | Lógica tarifaria eléctrica |
| [OpenMeter](https://openmeter.io/) | **Apache-2.0** (de Kong) | Medición de uso y facturación por consumo | Ciclo meter-to-cash regulado |
| ERPNext / iDempiere / Dolibarr / Axelor | GPLv3 / GPLv2 / GPLv3+ / AGPLv3 | ERP generalista | Copyleft, y sin dominio eléctrico |

**Lo que sigue sin existir, por cuarta medición consecutiva y ahora también vía buscador web:**
plataforma abierta con **gestión de datos de medida (MDM), motor tarifario y reporting regulatorio**.
La frontera que el pase 10 movió un escalón hacia abajo —el protocolo ya no se escribe— se mantiene
donde estaba: **la lógica tarifaria y el ciclo meter-to-cash son desarrollo propio**. Es la
conclusión más repetidamente verificada de esta KB, y por eso es la más segura de poner en una
propuesta.

⚠️ Licencias de `BillRun` y `OpenBRM` **no verificadas** en este pase; aparecieron en resultados sin
licencia declarada. No proponerlas sin comprobarlas.

## Duodécimo pase (2026-11-20): el vertical de analítica de mercado del NEM, y el "banco de ensayo de cumplimiento" como categoría de producto

### Analítica de mercado eléctrico australiano: hay stack vertical completo, con una costura de licencia en medio

Esta KB ya tenía un vertical de "plataformas de datos de mercado" construido sobre `gridstatus`
(North America), `entsoe-py` (EMEA) y `api_xm` (LATAM). **APAC estaba vacío y ya no lo está.** Lo que
hay en Australia no es un repo: es una pila que cubre de la ingesta al despacho.

| Capa del vertical | Pieza | Licencia | Se puede embeber en entregable propietario |
|---|---|---|---|
| Ingesta de datos históricos | [`NEMOSIS`](https://github.com/UNSW-CEEM/NEMOSIS) (113 ★) | GPL-3.0-or-later | ⛔ **no** — aislar tras servicio |
| Ingesta de pronósticos (pre-dispatch, PASA) | [`NEMSEER`](https://github.com/UNSW-CEEM/NEMSEER) | GPL-3.0 | ⛔ **no** — aislar tras servicio |
| Normalización de supuestos regulatorios (IASR en Excel) | [`isp-workbook-parser`](https://github.com/Open-ISP/isp-workbook-parser) | GPL-3.0 | ⛔ **no** |
| Series temporales de demanda/solar/viento | [`isp-trace-parser`](https://github.com/Open-ISP/isp-trace-parser) | GPL-3.0 | ⛔ **no** |
| Expansión de capacidad (metodología AEMO ISP) | [`ISPyPSA`](https://github.com/Open-ISP/ISPyPSA) | GPL-3.0 | ⛔ **no** |
| **Simulación del despacho real del mercado** | [`nempy`](https://github.com/UNSW-CEEM/nempy) (71 ★) | **BSD-3** | ✅ **sí** |
| **Emisiones del NEM** | [`NEMED`](https://github.com/UNSW-CEEM/NEMED) | **BSD-3** | ✅ **sí** |
| **Respuesta de DER a perturbaciones** | [`DER_disturbance_analysis`](https://github.com/UNSW-CEEM/DER_disturbance_analysis) | **MIT** | ✅ **sí** |
| Visualización de pujas / resultados | [`nem-bidding-dashboard`](https://github.com/UNSW-CEEM/nem-bidding-dashboard), [`market-control-room`](https://github.com/UNSW-CEEM/market-control-room) | BSD-3 / MIT | ✅ sí, pero inactivos (2023, 2022) |
| Diseño y análisis de tarifas | [`TDA_Python`](https://github.com/UNSW-CEEM/TDA_Python) | ⛔ sin licencia | ⛔ **bloqueado** (T20) |

**La decisión de producto que sale de esta tabla**, y es la razón de ponerla así: lo *embebible* es
la **capa de modelo** (despacho, emisiones, DER) y lo *copyleft* es la **capa de datos**. Eso define
el producto vendible en Australia sin ambigüedad: **servicio de datos del NEM aislado (GPL,
contenedor propio, interfaz estable) + motor analítico propietario encima que usa `nempy` y `NEMED`
embebidos.** No es una restricción incómoda: es la arquitectura que de todas formas conviene, porque
la capa de ingesta es la que cambia cuando AEMO cambia sus formatos. Ver Receta 31.

### El banco de ensayo de cumplimiento de red: una categoría de producto que esta KB no tenía

Antes de conectar un parque o una batería a la red, el promotor debe **prequalificar su modelo de
simulación** contra los requisitos del operador. Es trabajo de ingeniería caro, repetitivo y con un
entregable formal — es decir, un producto.

| Pieza | Licencia | ★ | Simulador que necesita | Usable |
|---|---|---|---|---|
| [`Energinet-SimTools/MTB`](https://github.com/Energinet-SimTools/MTB) | ⛔ **no-OSI, revocable** | 83 | **PSCAD / PowerFactory** (comerciales) | Sólo como **especificación** de requisitos |
| [`Energinet-SimTools/IMTB`](https://github.com/Energinet-SimTools/IMTB) | **MPL-2.0** ✅ | 41 | PSCAD / PowerFactory | ✅ Sí (copyleft por archivo) |

Dos advertencias que cambian la propuesta, y las dos hay que decirlas antes de prometer nada:

1. **El `MTB` es el repo más estrellado del TSO danés y no es open source.** Su licencia concede
   derecho de uso, modificación y distribución **y permite a Energinet retirarlo**
   (*"Energinet may withdraw or modify the right to use, modify and distribute"*), reteniendo toda la
   propiedad intelectual. No sostiene un entregable de cliente. Ver agents/top.md §3 y T33.
2. **El simulador subyacente es comercial.** El banco es abierto; PSCAD y PowerFactory no lo son. El
   proyecto cliente **ya tiene** esas licencias (son el estándar de facto del estudio de red) — pero
   eso sale del alcance de la oferta y hay que decirlo explícitamente, no descubrirlo en ejecución.

**Dónde está el negocio de todas formas:** la automatización del **expediente** —ejecutar la batería
de casos, recoger resultados, redactar el informe de cumplimiento contra el requisito del operador y
mantener la trazabilidad— es trabajo de orquestación y de documento, exactamente lo que la capa
agéntica hace bien, y es independiente de quién posea el banco. El `MTB` dice *qué* hay que
comprobar; el proyecto construye el *cómo* se demuestra. Combina con la Receta 30 (`pypowsybl-mcp`
para la parte de red) y con la Receta 2 (expediente de cumplimiento).

### Acceso unificado a datos de mercado europeos como capa de plataforma

[`ClariGrid`](https://github.com/AlexanderHoogsteyn/ClariGrid) (**Apache-2.0**, 3 ★, push 2026-11-19)
da una **interfaz Python única** sobre varias fuentes de mercado europeas, devolviendo siempre
`DataFrame` con husos horarios, nombres de columna y unidades normalizados (incluye conector Fingrid
con clave gratuita). Resuelve el trabajo aburrido que todo proyecto EMEA repite: cada TSO publica en
su formato, su huso y sus unidades.

Es de **autor individual y 3 ★**: **patrón a copiar, no dependencia a asumir.** La licencia
(Apache-2.0) permite justamente eso — tomar el diseño de normalización y mantenerlo en el proyecto.

## Lectura local de medidor como plataforma de arranque (decimotercer pase, 2026-11-20)

El patrón de esta sección —tomar un sistema real y personalizable y poner IA encima— tiene en la capa
de medición una variante barata que esta KB no había registrado: **no hay que construir el
*head-end*, hay que leer el medidor localmente**.

[`marq24/ha-tibber-pulse-local`](https://github.com/marq24/ha-tibber-pulse-local) (**Apache-2.0**,
297 ★, 20 forks, **0 issues abiertas**, push 2026-11-08) lee el Tibber Pulse **por LAN, sin pasar por
la nube del fabricante**. Combinado con
[`volkszaehler/mbmd`](https://github.com/volkszaehler/mbmd) (**BSD-3-Clause**, 281 ★) como demonio de
adquisición Modbus y
[`Apollon77/smartmeter-obis`](https://github.com/Apollon77/smartmeter-obis) (**MIT**) como
normalizador OBIS multi-fabricante, se obtiene una **plataforma de telemetría doméstica/edificio
completa y permisiva** sin licencia de producto y sin dependencia de nube.

**Por qué es una solución vertical y no sólo una librería:**

1. **Es el argumento de privacidad convertido en arquitectura.** "El dato del medidor no sale de la
   instalación" es una propiedad verificable del despliegue, no una promesa contractual. En EMEA, con
   el acceso local a datos del hogar como política, es el punto de partida correcto.
2. **Convierte un mandato regulatorio en base instalada direccionable.** Donde hay mandato de medidor
   inteligente —EMEA, y Brasil si la consulta del MME se convierte en norma— hay parque de medidores
   que alguien tiene que leer.
3. **El modelo de datos ya existe y es normativo**:
   [`sunspec/models`](https://github.com/sunspec/models) (Apache-2.0) para inversores y DER,
   [`NeverBlink-OSS/saref-linkml`](https://github.com/NeverBlink-OSS/saref-linkml) (BSD-3-Clause) para
   la semántica SAREF. No hay que inventar el esquema, que es donde estos proyectos se atascan.

**Y la trampa de esta vertical, que hay que conocer antes de dibujar el diagrama:** es la capa de la
KB con **más densidad de licencias no-OSI**, y las piezas bloqueadas tienen **más estrellas** que las
limpias. `UtilitechAS/amsreader-firmware` (471 ★) parece la elección obvia para el lado firmware y es
**Fair Source License 0.9 con tope de 5 usuarios**; `binsentsu/home-assistant-solaredge-modbus`
(420 ★) no tiene licencia. **Elegir por estrellas aquí rompe el entregable.** Sustitutos limpios:
`lvzon/dsmr-p1-parser` (Apache-2.0) para firmware/edge y
`WillCodeForCats/solaredge-modbus-multi` (Apache-2.0) para SolarEdge.

---

## Pase 15 (2026-11-21) — tres verticales abiertas nuevas: intercambio de modelo de red, subestación y recarga de VE

### 1. Intercambio de modelos de red — CIM / CGMES (IEC 61970)

Es la vertical **estructuralmente más importante** que se añade: el formato en el que los TSO y DSO
europeos **se intercambian el modelo del sistema**. Quien sabe leer y escribir CGMES puede entrar en
el flujo de trabajo del operador sin pedirle que cambie de herramienta.

| Plataforma | Licencia | Qué es | Personalizable con IA encima |
|------------|----------|--------|------------------------------|
| [`sogno-platform/cimpy`](https://github.com/sogno-platform/cimpy) | Apache-2.0 | Importa/exporta CGMES / CIM IEC-61970 en XML/RDF (Python, RWTH Aachen) | Sí — es la puerta de entrada del modelo al agente |
| [`sogno-platform/cim4j`](https://github.com/sogno-platform/cim4j) | Apache-2.0 | Clases Java para CIM / CGMES; activo | Sí |
| [`RWTH-IAEW/cimpyorm`](https://github.com/RWTH-IAEW/cimpyorm) | BSD-3-Clause | ORM de Python sobre datasets CIM/CGMES | Sí — da esquema consultable |
| [`SOPTIM/OpenCGMES`](https://github.com/SOPTIM/OpenCGMES) | Apache-2.0 | Suite CGMES/CIM con RDFS, SHACL y CIMXML (ya en la KB) | Sí — **SHACL es validación declarativa**: el agente propone, SHACL decide si el modelo es válido |

> **El patrón que habilita esta vertical:** con CGMES + SHACL la salida de un agente **se valida
> contra el esquema del propio sector antes de tocar nada**. Es la forma más limpia de cumplir la
> restricción de arquitectura (apoyo a la decisión, no control) sin renunciar a automatizar: el
> agente escribe un modelo candidato, **SHACL lo rechaza o lo acepta**, y el humano firma.

### 2. Subestación — IEC 61850

| Plataforma | Licencia | Qué es | Nota |
|------------|----------|--------|------|
| [`robidev/iec61850_open_server`](https://github.com/robidev/iec61850_open_server) | Apache-2.0 | **IED** IEC 61850 abierto sobre lib61850 | Activo (2026-03) |
| [`beanit/iec61850bean`](https://github.com/beanit/iec61850bean) | Apache-2.0 | Pila **MMS** IEC 61850 en Java, cliente y servidor | ⚠️ Sin push desde jul-2023: referencia, no base de producto |

A diferencia de la capa prosumer —densa en licencias no-OSI— **la de subestación tiene ancla
permisiva real y en Apache-2.0**. Permite construir laboratorio y simulación de IED sin comprometer
la propiedad del entregable.

### 3. Recarga de vehículo eléctrico — OCPP

| Plataforma | Licencia | Qué es | Consecuencia |
|------------|----------|--------|--------------|
| [`ChargeTimeEU/Java-OCA-OCPP`](https://github.com/ChargeTimeEU/Java-OCA-OCPP) | MIT | Cliente y servidor OCPP en Java | **Empotrable** |
| [`lorenzodonini/ocpp-go`](https://github.com/lorenzodonini/ocpp-go) | MIT | OCPP 1.6 y 2.0.1 en Go | **Empotrable** |
| `steve-community/steve` | **GPL-3.0** | SteVe: servidor OCPP de gestión de puntos de carga, el más usado | ⚠️ Copyleft fuerte: **no empotrable** en producto propietario |
| `dallmann-consulting/OCPP.Core` | **GPL-3.0** | Servidor OCPP + UI de gestión en .NET | ⚠️ Mismo límite |

> **La regla de esta vertical, y es un input directo de cotización:** en OCPP **el protocolo es
> permisivo y el producto de gestión es copyleft fuerte**. Un encargo de "plataforma de recarga"
> tiene por tanto dos presupuestos muy distintos según si el cliente quiere **producto propietario**
> (hay que construir la gestión sobre las librerías MIT) o acepta **GPL-3.0** (se parte de SteVe y se
> ahorra el núcleo, a cambio de liberar las modificaciones).

### Nota de licencia para las tres verticales nuevas

Aparece **EUPL-1.2** en la capa europea financiada con fondos de la UE
([`HVDC-WISE/HVDC-Wise_lib`](https://github.com/HVDC-WISE/HVDC-Wise_lib)). Es **copyleft débil con
compatibilidad explícita, no permisiva**, y **engaña a los detectores por palabra clave** porque su
texto nombra GPL, LGPL, AGPL y MPL (T59). En EMEA hay que esperarla y clasificarla leyendo **la
primera línea** del archivo.

## Pase 16 (2026-11-24) — el portal de datos abiertos como plataforma, y la quinta confirmación de que no hay ERP de utility abierto

### Nueva categoría de plataforma: el portal de datos del operador con capa semántica y MCP

Hasta ahora este archivo trataba los portales de datos como **fuente**, no como **plataforma**. El
ONS brasileño convierte el suyo en plataforma, y publica las dos mitades permisivamente:

| Plataforma | Licencia | Qué es | Personalizable con IA |
|------------|----------|--------|------------------------|
| **Portal de Dados Abertos del ONS** + [TIAGO-Dados-Abertos](https://github.com/ONSBR/TIAGO-Dados-Abertos) | **Apache-2.0** (servidor) | `dados.ons.org.br`: **85 datasets** del sistema eléctrico brasileño, con un **servidor MCP oficial** y una capa semántica **ODCS v3.1.0** que declara schema, unidades y aditividad por columna. Motor DuckDB | **Es ya la capa de IA.** Lo personalizable es el conjunto de contratos: añadir datasets propios del cliente al mismo patrón de validación |
| [bitol-io/open-data-contract-standard](https://github.com/bitol-io/open-data-contract-standard) (ODCS) | **Apache-2.0** | El estándar de contrato de datos que hace posible lo anterior | Es el formato de la compuerta: la personalización **es** escribir contratos |

**Por qué esto es una vertical y no un repo.** El patrón es replicable sobre **cualquier portal de
datos de regulador u operador** —ANEEL, CAMMESA, CEN de Chile, EIA, ENTSO-E— y el trabajo facturable
es exactamente el que el ONS ya hizo y publicó: **escribir los contratos ODCS del dominio del
cliente**. El servidor es Apache-2.0 y reutilizable; el valor está en el modelado semántico, que es
consultoría de dominio. Detalle de ingeniería que lo hace vendible: **ningún LLM corre en el
servidor**, así que el despliegue no arrastra una decisión de soberanía de modelo. Receta 53.

### Previsión de carga y de afluencia como producto, con el modelo del operador dentro

| Plataforma | Licencia | Qué permite montar |
|------------|----------|--------------------|
| [ONSBR/prevcarga](https://github.com/ONSBR/prevcarga) / [PrevCargaDESSEM](https://github.com/ONSBR/PrevCargaDESSEM) | **Apache-2.0** / **MIT** | Previsión de carga para despacho de corto plazo (DESSEM), con copyright **CEPEL + ONS**: es el modelo del operador, no una aproximación académica |
| [ONSBR/smapOnsR](https://github.com/ONSBR/smapOnsR) | **MIT** | **SMAP/ONS** en R: afluencias. En un sistema hidrotérmico como el brasileño, la previsión de agua es la variable de la que cuelga el resto |

Para un *engagement* en Brasil esto cambia el punto de partida: no se propone construir un modelo de
previsión, se propone **operacionalizar, validar y poner interfaz al modelo que el operador ya
publica** — y eso es defendible ante el regulador precisamente porque es el modelo del operador.

### ⚠️ Quinta confirmación externa: sigue sin haber ERP ni CIS de utility open source

El barrido obligatorio de verticales (`open source platform energy ERP CRM MIT Apache`) devolvió,
una vez más, **suites generalistas y ningún sistema de utility**: Apache OFBiz (Apache-2.0), Krayin
(MIT), EPESI (MIT), ERPNext (**GPL-3.0**), Odoo (edición comunitaria + enterprise). El único hilo
energético es **opentaps**, que abandonó el ERP y se reorientó a construir aplicaciones de negocio
sobre datos de energía:

| Repo | Licencia | Nota |
|------|----------|------|
| [opentaps/opentaps_seas](https://github.com/opentaps/opentaps_seas) | ⚠️ **LGPL-3.0** | *Smart Energy Applications Suite*: el pivote de un ERP open source hacia datos de energía, sobre **VOLTTRON**. 88 ★, **último push 2024-02-07** |

Dos advertencias para no venderlo mal: **LGPL-3.0** es copyleft (enlazable, no forkeable en
silencio), y **lleva 21 meses sin push**. Vale como **precedente de arquitectura** —que el camino
ERP→energía se recorrió— no como base de producto. La conclusión de los pases 8, 9, 11 y 12 se
mantiene intacta: **el hueco de ERP/CIS de utility es real y es la oportunidad de producto más
grande y más vacía de este archivo.**

### VOLTTRON como plataforma de edificios y DER: usar la versión de Eclipse

[`eclipse-volttron/volttron-core`](https://github.com/eclipse-volttron/volttron-core) es
**Apache-2.0**; el canónico [`VOLTTRON/volttron`](https://github.com/VOLTTRON/volttron) (504 ★, PNNL)
es `NOASSERTION`. Para proponer VOLTTRON como plataforma de automatización de edificios/DER hay que
citar **la de Eclipse**. Complemento ya inventariado:
[`eclipse-volttron/volttron-openadr-ven`](https://github.com/eclipse-volttron/volttron-openadr-ven)
(Apache-2.0), el nodo **OpenADR** sobre esa plataforma.

## Pase 17 (2026-11-24) — la plataforma de datos de mercado como vertical, y la sexta confirmación de que no hay ERP de utility abierto

### `OpenElectricity` / `OpenNEM`: plataforma de datos de mercado eléctrico, personalizable y MIT

Vertical nueva en esta KB, y del tipo que el estudio puede tomar como **base de producto** y no
sólo como librería: una plataforma completa —ingesta, API, clientes oficiales y *front-end*— del
mercado eléctrico australiano (**NEM**), toda **MIT** y en desarrollo activo.

| Pieza | Repo | Licencia (byte-read) | ★ | Push | Qué aporta a la vertical |
|-------|------|----------------------|---|------|--------------------------|
| Plataforma | [opennem/opennem](https://github.com/opennem/opennem) | **MIT** (1.088 B) | 137 | 2026-11-05 | Ingesta y normalización de datos del NEM |
| Producto activo | [opennem/openelectricity](https://github.com/opennem/openelectricity) | **MIT** (1.077 B) | 14 | 2026-11-22 | **OpenElectricity**, la evolución viva del proyecto |
| API, cliente oficial | [opennem/openelectricity-python](https://github.com/opennem/openelectricity-python) | **MIT** (1.077 B) | 12 | 2026-10-07 | Cliente Python oficial — la vía de integración soportada |
| API, cliente oficial | [opennem/openelectricity-typescript](https://github.com/opennem/openelectricity-typescript) | **MIT** | 4 | 2026-10-07 | Cliente TypeScript oficial |
| Ingesta del operador | [opennem/nemweb](https://github.com/opennem/nemweb) | **MIT** (1.063 B) | 37 | 2023-04-04 | Lee directamente **NEMWEB de AEMO**: la fuente primaria |
| *Front-end* | [opennem/opennem-fe](https://github.com/opennem/opennem-fe) | **MIT** | 81 | 2026-10-16 | Interfaz de visualización ya construida |

**Cómo se personaliza con IA encima** —el patrón «Odoo» de esta KB aplicado aquí—: la plataforma ya
resuelve lo caro y aburrido (ingesta de NEMWEB, normalización, API estable, clientes oficiales,
*front-end*). El estudio **no reconstruye** nada de eso: añade por encima la capa de pronóstico y la
capa agéntica de consulta, con la compuerta de validación del pase 16 (**ODCS**) declarando unidades
y agregaciones válidas por *dataset*. Es exactamente la forma del portal de datos abiertos del pase
16, ahora con **cliente oficial mantenido por el proyecto**, que es lo que faltaba.

⚠️ **Límite de la vertical, declarado.** Es **específica del NEM australiano**: su valor está en que
el modelo de datos y los *parsers* ya hablan el idioma de AEMO. No es una plataforma de mercado
genérica y **no transfiere** a otro mercado sin reescribir la capa de ingesta — el mismo límite que
esta KB midió para APAC en el pase 15 («vender despliegue país por país, nunca una plataforma
regional»).

### Sexta confirmación: sigue sin existir un ERP/CRM de *utility* abierto

El barrido mandatado de plataformas verticales (`open source platform energy ERP CRM MIT Apache`)
volvió a devolver **ERP/CRM genéricos** y ninguna suite de *utility*:

- **Apache OFBiz** (Apache-2.0, proyecto *top-level* de Apache desde 2006) — automatización
  empresarial con módulos de CRM, **genérico**, no de *utility*.
- **Krayin**, **iDURAR**, **Huly** (MIT / Apache-2.0) — CRM/ERP genéricos.
- **Odoo** y **ERPNext** — **GPL-3.0**, lo que los deja fuera del criterio permisivo de esta KB como
  base a forkear (sí como despliegue).
- Lo específico del sector sigue siendo **piezas separadas**, no una suite: facturación
  ([killbill/killbill](https://github.com/killbill/killbill)), gestión de energía
  ([OpenEMS/openems](https://github.com/OpenEMS/openems)), IoT/telemetría
  ([openremote/openremote](https://github.com/openremote/openremote)) — las tres ya inventariadas.

> **Conclusión reconfirmada por sexta vez, y ya es una conclusión de mercado y no una medición
> fallida: no existe un ERP/CRM de *utility* abierto y permisivo.** El hueco es estructural. Para un
> *engagement* eso significa que **la integración es el producto**: el estudio compone facturación +
> gestión de energía + telemetría + datos de mercado, y ese ensamblaje es precisamente lo que no se
> puede comprar hecho.

## Pase 18 (2026-11-24) — el *nowcasting* nacional como vertical abierta, el marco beneficio-coste de LF Energy, y la séptima confirmación de que no hay ERP de utility abierto

### 1. Vertical nueva: pronóstico renovable a escala de sistema, con un producto abierto detrás

Esta KB tenía inventariado `openSTEF` (MPL-2.0, Alliander + RTE) como pieza de forecasting, y
`open-source-quartz-solar-forecast` como pronóstico **a nivel de sitio**. Lo que faltaba es el
vertical completo: **el pronóstico de generación renovable a escala de sistema, con interfaz de
sala de control**, y existe entero bajo MIT.

| Componente | Repo | Licencia (byte-read) | ★ | Push | Papel en la plataforma |
|------------|------|----------------------|---|------|------------------------|
| Modelo de pronóstico FV nacional | [openclimatefix/pvnet](https://github.com/openclimatefix/pvnet) | **MIT** (1.076 B) | 63 | 2026-10-30 | El modelo. 51 forks / 63 ★: colaboración, no escaparate |
| Variante sólo con datos abiertos | [openclimatefix/open-data-pvnet](https://github.com/openclimatefix/open-data-pvnet) | **MIT** | 56 | 2026-02-16 | **La versión desplegable sin contratos de datos privados**: el arranque de un piloto |
| Interfaz de operación | [openclimatefix/quartz-frontend](https://github.com/openclimatefix/quartz-frontend) | **MIT** | 112 | 2026-11-20 | *Front-end* del producto de *nowcasting* |
| Pronóstico a nivel de sitio | [openclimatefix/open-source-quartz-solar-forecast](https://github.com/openclimatefix/open-source-quartz-solar-forecast) | **MIT** | 163 | 2026-09-06 | *(ya inventariado)* El caso de un activo individual |
| *Nowcasting* de radar | [openclimatefix/skillful_nowcasting](https://github.com/openclimatefix/skillful_nowcasting) | **MIT** | 301 | 2026-11-23 | Horizonte 0–3 h, el que ningún modelo global cubre bien |
| Post-procesado contra observación | [metno/gridpp](https://github.com/metno/gridpp) | ⚠️ **LGPL-3.0** (7.651 B) | 65 | 2026-09-30 | Corrección de sesgo: convierte pronóstico global en pronóstico local. **Dependencia, no base a forkear** |
| Acceso a datos del modelo | [ecmwf/ecmwf-opendata](https://github.com/ecmwf/ecmwf-opendata) · [blaylockbk/Herbie](https://github.com/blaylockbk/Herbie) | **Apache-2.0** · **MIT** | 342 · 801 | 2026-11-20 · 2026-11-17 | EMEA / North America respectivamente |
| Verdad-terreno observada | [earthobservations/wetterdienst](https://github.com/earthobservations/wetterdienst) | **MIT** (1.082 B) | 457 | 2026-11-23 | Observación de servicios nacionales: lo que valida el pronóstico |

**Por qué cuenta como vertical y no como lista de repos.** La pila tiene las cuatro capas que esta
KB exige a una «vertical de partida»: ingesta (`ecmwf-opendata`/`Herbie`), modelo (`pvnet`),
corrección contra realidad (`gridpp` + `wetterdienst`) e **interfaz de operación**
(`quartz-frontend`). Y tiene precedente de operación: Open Climate Fix construyó esta familia
alrededor del *nowcasting* solar del sistema británico. **Todo MIT salvo `gridpp`**, que es
LGPL-3.0 y entra como dependencia enlazada.

⚠️ **Lo que falta en la pila y hay que presupuestar**: la capa de **almacenamiento versionado** del
cubo de entrada. Para auditar «por qué el pronóstico dijo eso el martes» hace falta
[earth-mover/icechunk](https://github.com/earth-mover/icechunk) (Apache-2.0, 708 ★) o equivalente.
No viene incluido y es la diferencia entre un piloto y un sistema defendible ante un regulador.

### 2. El artefacto comercial que esta KB llevaba siete pases necesitando

La sección «Marco de justificación de open source ante una utility regulada» (pase 7) se construyó
porque **no había cifra independiente** que sostuviera la conversación de compra. Ahora la hay:

> ***The Open Source Value Proposition for the Energy Sector*** — **LF Energy + LF Research**,
> publicado el **15 de septiembre de 2026 en Berlín**. Hallazgo titular: el software open source
> puede entregar **2–5× más valor neto** a un operador de red que la compra convencional.

**Qué hay dentro, y por qué es usable en una propuesta:**

- Introduce el **LF Energy Open Source Benefit-Cost Framework**, que organiza el valor en **cuatro
  componentes**: coste, riesgo, valor estratégico y valor social.
- **Método declarado**: el marco se validó con **simulaciones sintéticas** y **tres casos reales**.
- **La crítica que hace al proceso de compra es el gancho comercial**: las evaluaciones de compra
  habituales se concentran demasiado en coste de adquisición y de operación, y **omiten
  interoperabilidad, personalización, apalancamiento en la negociación y soberanía digital**.

**Cómo se usa, concretamente.** No se presenta como «el open source es más barato» —el propio marco
dice que el coste es **uno de cuatro** componentes. Se usa para **reencuadrar la hoja de
evaluación** del cliente: si la comparativa del cliente sólo tiene columnas de licencia y soporte,
el marco de LF Energy justifica añadir las cuatro, y en esas cuatro es donde un estudio de
integración gana. Es el complemento exacto de las secciones de licencia de esta KB: aquéllas dicen
**qué se puede usar**, ésta dice **cómo se defiende la decisión**.

⚠️ **Procedencia, honesta.** `linuxfoundation.org` y `lfenergy.org` son **inalcanzables** desde esta
sesión (el proxy no resuelve el host), así que el informe **no se ha leído byte a byte**. Los datos
anteriores —nombre, fecha, lugar, multiplicador, los cuatro componentes y el método de validación—
están corroborados por **cuatro fuentes independientes** vía `WebSearch`. **Pendiente para el
próximo pase con red: descargar el informe y verificar los tres casos y el cálculo del
multiplicador antes de citar el 2–5× en material de cliente.**

### 3. Séptima confirmación: no existe ERP/CRM de utility abierto

Consulta ejecutada: `open source platform utility energy ERP CRM MIT Apache 2026`. Candidatos
devueltos y su estado:

| Candidato | Qué es realmente |
|-----------|------------------|
| **Odoo** | ERP modular generalista. Dos ediciones: la comunitaria hay que verificarla pieza por pieza. **No es vertical de utility** |
| **Dolibarr** | ERP+CRM para pyme. Generalista |
| **SuiteCRM** | CRM que *se comercializa* para energía y utilities. El vertical está en el marketing, no en el modelo de datos |
| **Jmix** | Marco para construirte la aplicación. Es *build-your-own*, no producto |
| **opentaps** | Fue ERP+CRM abierto; su fabricante «pasó de ERP a Smart Energy» en 2019. **Parado** |
| **Gentrack Evolve** | Plataforma de utility, **no open source** |

**La respuesta del cuarto pase se confirma por séptima vez**: no hay «Odoo de la utility». La
consecuencia de propuesta no cambia y conviene repetirla porque es contraintuitiva para un cliente:
**el vertical no se compra, se compone** —`verticals/solutions.md` tiene ya seis verticales
compuestas (EVerest+CitrineOS para recarga, OpenEMS para EMS, el portal de datos abiertos, la
analítica de mercado, la lectura local de medidor, y ahora el pronóstico renovable).

### 4. Nota de alcance sobre una vertical que **no** se abre: riesgo de incendio y vegetación

Se buscó (`fire danger index license:mit`, `org:NCAR fire`) y el resultado está medido: techo de
**17 ★**. [NCAR/fire-indices](https://github.com/NCAR/fire-indices) (MIT, *push* 2024-09-19),
[NCAR/fire_behavior](https://github.com/NCAR/fire_behavior) (Apache-2.0, 11 ★, 2026-11-06),
[NCAR/finn](https://github.com/NCAR/finn) (MIT, 12 ★). **Hay índices permisivos y no hay
plataforma**: los motores reales viven acoplados dentro de WRF-Fire y código de investigación. Para
un PSPS o un plan de vegetación esto es **desarrollo a medida con componentes sueltos**, no
integración de una vertical existente, y hay que presupuestarlo como tal. Se declara como
delgadez medida, no como gap desconocido.

## Decimonoveno pase (2026-11-24): la plataforma de co-simulación que faltaba, y el motor de mercado que se customiza en vez de escribirse

Esta KB tiene desde el pase 11 a `HELICS` (co-simulación, Apache-2.0, laboratorios nacionales de
EE.UU.) y desde el pase 4 a `assume` (ABM de mercados, MIT, Fraunhofer). Lo que faltaba es el lado
europeo de las dos categorías, ausente por **forja** y no por vocabulario (**T83**).

| Plataforma | Licencia | Qué es y qué se customiza encima | Región origen |
|------------|----------|----------------------------------|---------------|
| [mosaik](https://gitlab.com/mosaik/mosaik) | **LGPL-2.1** | Plataforma de **co-simulación** de smart grids (OFFIS): acopla simuladores heterogéneos —red, mercado, edificio, movilidad— por una API común y un planificador de eventos. Se customiza **escribiendo adaptadores de simulador**, no tocando el núcleo | EMEA |
| [MIDAS](https://gitlab.com/midas-mosaik/midas) | **LGPL-3.0-only** | Conjunto de escenarios y simuladores **ya integrados** para `mosaik`. Es el «paquete de arranque»: baja el coste de la primera demo de semanas a días | EMEA |
| [AMIRIS](https://gitlab.com/dlr-ve/esy/amiris/amiris) | **Apache-2.0** | Motor de **escenario de mercado eléctrico** del DLR: actores que pujan bajo reglas regulatorias configurables. Se customiza **por fichero de escenario** (vía `fameio`), no por código | EMEA |
| [REMix](https://gitlab.com/dlr-ve/esy/remix/framework) | **BSD-3-Clause** | Plataforma de **optimización** tecno-económica de sistemas: la pregunta de coste mínimo. Complemento, no sustituto, de la anterior | EMEA |
| [FAME-Core](https://gitlab.com/fame-framework/fame-core) | **Apache-2.0** | El marco ABM genérico bajo AMIRIS. Si el cliente necesita un mercado que AMIRIS no modela, **esto es la base permisiva sobre la que construirlo** en vez de empezar de cero | EMEA |

**La distinción de licencia que decide la arquitectura, y es la misma lección que `OpenEMS` enseñó
en el pase 14.** Las dos plataformas de co-simulación son **copyleft débil**: `mosaik` LGPL-2.1,
`MIDAS` LGPL-3.0-only. Eso permite **enlazarlas desde código propietario** —un adaptador o un
producto que las invoque puede permanecer cerrado— pero obliga a publicar las modificaciones **del
propio `mosaik`**. Arquitectura correcta: `mosaik` como **dependencia enlazada y sin forkear**, con
toda la lógica de cliente en los adaptadores. Arquitectura que crea una obligación no presupuestada:
forkear `mosaik` para «adaptarlo al cliente». La pila **AMIRIS + REMix + FAME** no tiene esa
restricción (Apache-2.0 / BSD-3), así que **si el proyecto exige un motor embebible y cerrado, el
camino es FAME, no `mosaik`**.

⚠️ **Y lo que no son.** AMIRIS y FAME son **modelos basados en agentes**, no agentes LLM: agentes
económicos pujando, sin modelo de lenguaje en el lazo. Son el simulador **sobre el que** un copiloto
podría razonar. Venderlos como «agentes de IA» es una tergiversación que el cliente verifica leyendo
el README.

⚠️ **Madurez desigual dentro de la misma familia.** `FAME-Gui` lleva un año sin *push* (2025-11-29)
mientras `FAME-Core` y `FAME-Io` se mueven cada semana. La interfaz gráfica **no** entra en una
propuesta; el núcleo sí. Mismo criterio que esta KB aplicó a `solarforecastarbiter-dashboard`.

## Pase 20 (2026-11-28) — la cadena de programación hidrotérmica como vertical, y la **octava** confirmación de que no hay ERP de utility abierto

> Las plataformas reales de este plano no son aplicaciones con pantallas: son **cadenas de
> modelos** que una utility hidrotérmica ya opera (o compra). Eso cambia la forma del entregable:
> no se implanta un producto, se **ensambla y se audita una cadena**.

### Octava confirmación del hueco de ERP/CRM de utility

La pata obligatoria del pase (`open source platform energy ERP CRM MIT Apache`) devolvió, otra
vez, **cero ERP de utility abierto**. Lo que apareció es genérico y ya inventariado: Apache OFBiz
(Apache-2.0), Epesi y Krayin (MIT), Huly (Apache-2.0), Odoo y ERPNext (GPL-3.0). El único hilo
sectorial fue **opentaps**, que *dejó* de ser ERP: su propio sitio declara la transición «From ERP
to Smart Energy» en agosto de 2019 para construir aplicaciones sobre datos de energía, **y los
resultados no declaran su licencia**. Se registra como **no verificado**, no como opción.
**Octava confirmación consecutiva: el CIS/ERP de utility sigue siendo territorio propietario.**

### Las verticales abiertas del plano, por lo que reemplazan

| Cadena / plataforma | Licencia | Reemplaza o compite con | Qué se customiza encima |
|---|---|---|---|
| **Sienna** ([PowerSystems.jl](https://github.com/Sienna-Platform/PowerSystems.jl) + [PowerSimulations.jl](https://github.com/Sienna-Platform/PowerSimulations.jl) + [HydroPowerSimulations.jl](https://github.com/Sienna-Platform/HydroPowerSimulations.jl)) | **BSD-3-Clause** | Suites propietarias de simulación de operación | Modelo de datos del sistema, formulaciones, dispositivos hidráulicos |
| **PSR abierto** ([IARA.jl](https://github.com/psrenergy/IARA.jl) + [PSRClassesInterface.jl](https://github.com/psrenergy/PSRClassesInterface.jl) + [Quiver.jl](https://github.com/psrenergy/Quiver.jl) + [LightBenders.jl](https://github.com/psrenergy/LightBenders.jl)) | **MPL-2.0 / MIT mezclados** | Estudios de diseño de mercado de consultora | Reglas de mercado, productos, liquidación |
| **LAMPS/PUC-Rio** ([HydroPowerModels.jl](https://github.com/LAMPSPUC/HydroPowerModels.jl) + [StateSpaceModels.jl](https://github.com/LAMPSPUC/StateSpaceModels.jl) + [PWF.jl](https://github.com/LAMPSPUC/PWF.jl)) | **MIT** | Modelos internos no documentados | Política operativa, escenarios, lectura del formato brasileño |
| **Deltares** ([Wflow.jl](https://github.com/Deltares/Wflow.jl) + [Ribasim](https://github.com/Deltares/Ribasim)) | **MIT** | Modelos hidrológicos licenciados | Parametrización de cuenca, usos concurrentes del agua |
| [neuralhydrology](https://github.com/neuralhydrology/neuralhydrology) | **BSD-3-Clause** | Pronóstico estadístico interno | Entrenamiento por cuenca, transferencia a cuencas sin aforo |
| [OpenHPL](https://github.com/OpenSimHub/OpenHPL) | **MPL-2.0** | Modelos Modelica comerciales de central | Hidráulica de conducción, control de unidad |

### La vertical cerrada que hay que nombrar en toda propuesta EMEA

**SINTEF SHOP / EMPS / ProdRisk.** SHOP lo usan **~25 productores hidroeléctricos**, entre ellos
los noruegos que generan **~80 % de la electricidad de Noruega**; SINTEF lo ofrece **como servicio
de soporte de decisión**, con EMPS para largo plazo y ProdRisk para gestión estacional de
embalses. **No se localizó repositorio, licencia ni precio 2026.** Es la vertical de referencia
del plano en EMEA y **es comercial**: cualquier propuesta que presente el stack abierto en Europa
tiene que decir contra qué compite, porque el cliente ya lo sabe. El argumento honesto no es que
el stack abierto sea mejor, es que **~25 productores tienen acceso al estado del arte regional y
el resto no tiene ruta de adopción abierta** — y que SINTEF mismo publicó en 2026 el proyecto
**InterOpt** (socios ANEO, Hydro Energi, Å Energi) sobre cómo la IA haría que esas herramientas
aprendan de la experiencia. **La agenda está publicada; la herramienta, no.**

### Lo que NO se debe proponer en este plano

- **[gtopt-community/gtopt](https://github.com/gtopt-community/gtopt)** (AGPL-3.0, 38★, push
  2026-11-28) como base de un entregable alojado. Es el repo más estrellado que se llama
  *hydrothermal* y la reciprocidad AGPL alcanza al servicio.
- **[PREP-NexT/PREP-SHOT](https://github.com/PREP-NexT/PREP-SHOT)** (GPL-3.0, 586★) como cimiento
  de código cerrado. Como **benchmark y validador cruzado**, excelente.
- **[pywr/pywr](https://github.com/pywr/pywr)** (GPL-3.0) para un SaaS de recursos hídricos.
- **[VICResOpt](https://github.com/Critical-Infrastructure-Systems-Lab/VICResOpt)** (35★): **sin
  archivo de licencia** en la escalera de 7 nombres. No concedido, no adoptable.
- **`andrewrosemberg/HydroPowerModels.jl`** (46★): **archivado**. El mantenido tiene 13★ y la
  mitad del equipo lo va a encontrar al revés si ordena por estrellas.

---

## Pase 21 (2026-11-29) — el linaje de un producto comercial de medición de micro-redes, abierto en Apache-2.0; y la **novena** confirmación de que no hay ERP de utility abierto

### La vertical del pase: SparkMeter / ThunderCloud / GroundBolt

Este es el hallazgo de verticales más concreto en varios pases, y hay que contarlo con su historia
porque la historia **es** el argumento de confianza.

EarthSpark International opera micro-redes de pueblo en **Haití** desde 2012 (Les Anglais,
micro-red solar de 93 kW). Buscó medidores inteligentes de bajo costo para micro-redes, no los
encontró, **los construyó**, y de ahí escindió **SparkMeter**, hoy una compañía cuya tecnología se
cita en 9 a 20+ países según la fuente. Lo que está en GitHub ahora es ese linaje, en Apache-2.0.

| Pieza | Licencia (leída en bytes) | ★ | Push | Qué es |
|---|---|---|---|---|
| [EarthSpark/thundercloud](https://github.com/EarthSpark/thundercloud) | Apache-2.0 (11.358 B) | 9 | 2026-10-10 | La webapp (Python/Flask). Paquete `sparkmeter`. Gestión remota de micro-redes: usuarios, roles (`operator`/`vendor`/`api`), medidores, totalizadores. **20 contribuidores** |
| [EarthSpark/groundbolt-dev](https://github.com/EarthSpark/groundbolt-dev) | Apache-2.0 (11.358 B) | 0 | 2026-10-06 | El metarepo que declara los **5 componentes** del sistema y los clona |
| [EarthSpark/sparknet-http](https://github.com/EarthSpark/sparknet-http) | Apache-2.0 (11.358 B) | 2 | 2026-09-25 | El driver de medidor SparkNet-Http: binarios e imagen de contenedor |
| [EarthSpark/meter-driver-emulator](https://github.com/EarthSpark/meter-driver-emulator) | Apache-2.0 (11.358 B) | 0 | 2026-09-25 | Emulador en Python puro del contrato HTTP+SSE del driver — **se puede desarrollar sin hardware** |
| [EarthSpark/symmetricds](https://github.com/EarthSpark/symmetricds) | **GPL-3.0 (35.149 B)** | 0 | 2026-09-25 | Imagen Docker de SymmetricDS, que sincroniza **bidireccionalmente** las bases de tierra y nube |

### La arquitectura es el hallazgo, y contradice el supuesto de toda esta KB

**Un solo código base, tres nombres:** la webapp en `thundercloud/` es el paquete `sparkmeter`, se
llama **ThunderCloud** desplegada en nube y **GroundBolt** desplegada en la estación base en
tierra. La sincronización tierra↔nube es bidireccional vía SymmetricDS.

Eso no es un detalle de despliegue: es la **restricción de conectividad intermitente** escrita en
la arquitectura. Una micro-red en Haití debe **facturar y medir sin red de datos** y reconciliar
después. Veinte pases de esta KB asumieron operación conectada y en tiempo casi real (SCADA 95
menciones); este plano opera **offline-first**, y la prepago —comprar electricidad como crédito
telefónico— es la consecuencia comercial de lo mismo.

### Tres advertencias que hay que decir **antes** de proponerlo

1. **Su propio README dice que no es para producción.** Literal: *«Developer preview — not for
   production use… not ready to manage a live micro-grid and must not be deployed to production or
   used for real customer metering or billing. Expect breaking changes.»* Proponerlo como
   plataforma de facturación lista es falsable leyendo el README. Lo que **sí** es: una
   implementación de referencia Apache-2.0 del dominio de medición/facturación de micro-utility,
   con 20 contribuidores y actividad de este trimestre.
2. **El stack es Apache-2.0 con un componente GPL-3.0 en el medio.** Cuatro de los cinco
   componentes son Apache-2.0; `symmetricds` es **GPL-3.0** (35.149 B, idéntico en tamaño al de
   `offgridders`, ambos GPL canónico). Componer el sistema completo **incorpora copyleft en la
   capa de sincronización**. Es sustituible —es sincronización de base de datos, no lógica de
   negocio— pero hay que decidirlo a conciencia, no descubrirlo en auditoría.
3. **El nombre no se puede grepear.** Un inventario que busque «SparkMeter» no encuentra el repo
   `thundercloud`, y uno que busque «thundercloud» no encuentra la compañía. Tres nombres, un
   artefacto: es el caso de la **Receta 69** (verificar identidad de artefacto) aplicado a
   verticales.

### Novena confirmación del hueco de ERP/CRM de utility

La consulta obligatoria del pase (`open source platform energy ERP CRM MIT Apache`) devolvió,
por **novena** vez, **ningún ERP/CRM de utility abierto**. Lo que hay es horizontal —Apache OFBiz,
Epesi (MIT), MyCompany ERP (Apache-2.0), Krayin (MIT)— y `ERPNext` es **GPL-3.0**, no permisivo.

El dato nuevo y útil es **opentaps**: era una suite ERP/CRM abierta y **migró de ERP a Smart
Energy**, declarando que se enfocará en construir aplicaciones de negocio sobre datos de energía.
Es decir: el único proyecto que estuvo en ambos lados **abandonó el lado ERP**. Eso refuerza la
lectura de nueve pases — en utilities el ERP es SAP/Oracle y la oportunidad abierta está en la
**capa de operación y de datos**, no en el registro contable.

### Las verticales abiertas de este plano, por lo que reemplazan

| Si el cliente hoy usa… | La base abierta es… | Licencia | Honestidad |
|---|---|---|---|
| Consultora que entrega un plan de electrificación en PDF | [OnSSET](https://github.com/OnSSET/onsset) + [GEP explorer](https://github.com/global-electrification-platform/explorer) | MIT + MIT | Reemplazo real y con autoría institucional (KTH, Banco Mundial) |
| Nada: no sabe dónde está su red de MT | [gridfinder](https://github.com/carderne/gridfinder) | MIT | Infiere, no mide. Es una hipótesis de trazado que hay que validar en campo |
| Plataforma propietaria de medición de micro-red | [thundercloud/GroundBolt](https://github.com/EarthSpark/thundercloud) | Apache-2.0 (+GPL en sync) | **Developer preview.** Referencia de dominio, no producto |
| Dimensionamiento de mini-red en Excel | [microgridspy](https://github.com/microgridspy/microgridspy) | **EUPL-1.2** | El más activo, y **recíproco**: cambia la conversación comercial |

### Lo que NO se debe proponer en este plano

- **Un agente que decida la tecnología de conexión** (red / mini-red / autónomo). Es el núcleo del
  modelo de mínimo costo, es auditable y es política pública.
- **`thundercloud` como sistema de facturación en producción.** Su README lo prohíbe.
- **`MapYourGrid` como librería.** Es **CC-BY-4.0**, una iniciativa de mapeo, no software.
- **`okrasolar/building-identification`** como base de visión: **no tiene archivo de licencia** y
  sus autores lo marcan `[WIP]`.

## OptimCE: la plataforma de comunidad energética, Apache-2.0 y con CRM propio (pase 22, 2026-11-29)

**Es el hallazgo de vertical del pase y matiza una conclusión que esta KB venía repitiendo desde el
cuarto pase.** Durante nueve pases la respuesta a «¿cuál es el Odoo de la energía?» fue *no
existe*, y el pase 21 la reconfirmó por décima vez con `opentaps` (el único que estuvo en ambos
lados **migró de ERP a Smart Energy** y abandonó el lado ERP). Esa conclusión sigue siendo correcta
**para la utility**. Pero es **falsa para la comunidad energética**: OptimCE publica un CRM de
miembros, facturación, claves de reparto y generación de expediente regulatorio, todo
**Apache-2.0**, todo activo.

**Trece repositorios, todos Apache-2.0 (11.337 B), todos con push el 2026-11-28 (ayer):**

| Servicio | Repo | Rol |
|---|---|---|
| Monorepo de desarrollo | [OptimCE/monorepo](https://github.com/OptimCE/monorepo) | Agrega todos los servicios como submódulos + Docker Compose para correr la plataforma completa local |
| CRM backend | [OptimCE/crm-backend](https://github.com/OptimCE/crm-backend) | API del CRM de miembros (Node.js / TypeScript) |
| CRM frontend | [OptimCE/crm-frontend](https://github.com/OptimCE/crm-frontend) | Interfaz web (Angular) |
| **Claves de reparto** | [OptimCE/allocation-key-generation](https://github.com/OptimCE/allocation-key-generation) | Generación de la clave de reparto de energía compartida (Python) |
| **Simulación de claves** | [OptimCE/allocation-key-simulation](https://github.com/OptimCE/allocation-key-simulation) | Simula una clave sobre datos propios y devuelve autoconsumo, excedente, autosuficiencia y tasa de compartición |
| **Expediente regulatorio** | [OptimCE/administrative-document](https://github.com/OptimCE/administrative-document) | Seguimiento de dossier regulatorio y **generación de formularios CWaPE** (regulador valón) |
| Facturación | [OptimCE/billing](https://github.com/OptimCE/billing) | Servicio de facturación (Python) |
| Documentos | [OptimCE/document-generation](https://github.com/OptimCE/document-generation) | Generación documental (Python) |
| Datos en vivo | [OptimCE/live-data](https://github.com/OptimCE/live-data) | Ingesta de datos de medición |
| Notificaciones | [OptimCE/notification-dispatch](https://github.com/OptimCE/notification-dispatch) | Despacho de notificaciones |
| Tablón comunitario | [OptimCE/news-board](https://github.com/OptimCE/news-board) | Tablón de novedades de la comunidad (Python) |
| Directorio de DSO | [OptimCE/dso-lookup](https://github.com/OptimCE/dso-lookup) | Resolución de distribuidora; **código Apache-2.0 pero los datos son CC BY 4.0 de OptimCE** |
| Despliegue | [OptimCE/production](https://github.com/OptimCE/production) | Ejemplo de despliegue productivo |

**Procedencia e idioma:** nació de **Locomotrice**, proyecto de investigación valón (2023-2026) del
programa Win2Wal, co-liderado por la **Université de Liège (laboratorio BEMS)** y **CECOTEPE** con
cooperativas ciudadanas de energía. README en EN/FR/DE/NL y traducción gestionada en Weblate — un
dato operativo, no cosmético: la plataforma ya está preparada para multi-jurisdicción lingüística.

**Dos excepciones de licencia que hay que leer antes de redistribuir** (y son la confirmación de
T99 en otro proyecto): en `administrative-document`, los **formularios CWaPE en blanco** bajo
`document-templates/` son documentos del propio regulador, redistribuidos sin modificar, y **no
están cubiertos** por la concesión Apache; en `dso-lookup`, el código es Apache-2.0 pero **los
datos son CC BY 4.0**. La licencia del repo no es la licencia de todo lo que el repo contiene.

**Lo que esto habilita, y por qué encaja con lo que esta KB viene diciendo:** el entregable que
esta KB identificó cuatro veces por caminos independientes —el **expediente**: método, linaje de
datos, evaluación, dossier de aceptación (recuperación tarifaria en NA, industrialización según
ADB en APAC, trazabilidad ante el BID en LATAM)— **ya tiene una implementación de referencia open
source**, y es `administrative-document`. No hay que imaginarla.

**Advertencia de alcance:** OptimCE es **específico del contexto belga de energy sharing** y del
CWaPE. Lo portable es la **arquitectura** (CRM + clave de reparto + simulación + facturación +
expediente, con período de liquidación de 15 minutos), no los formularios.

### BREOS: dimensionamiento por miembro, BSD-3, y una feature que todavía **no existe**

[Str4vinci/breos](https://github.com/Str4vinci/breos) (BSD-3-Clause, 22★, `br=develop`, push
2026-11-29, PyPI 0.8.1 Beta) dimensiona PV + batería por edificio sobre **pvlib** y devuelve
autoconsumo, independencia de red, VAN y payback descontado en una corrida de CLI.

**Lo que hay que decir y no exagerar:** el **autoconsumo colectivo (ACC)** de BREOS es un **issue
abierto (#421, oct-2026)**, no una funcionalidad liberada. El plan declarado arranca con
coeficientes de reparto **fijos y proporcionales**, deja el reparto **dinámico** como modo
experimental posterior, e incluye un **libro de liquidación de 15 minutos**. Proponer BREOS hoy
como motor de reparto colectivo es falsable abriendo el issue. Como dimensionador por miembro
—que es el insumo de la clave de reparto— está listo.

## Pase 23 (2026-11-30) — la vertical marina es una **cadena de ciclo de vida**, no una plataforma; y la **décima** confirmación de que no hay ERP de utility abierto

**No hay un "Odoo de la eólica marina".** Se buscó (`open source platform energy ERP CRM MIT
Apache`) y lo que devuelve es lo de siempre: ERP/CRM genéricos permisivos (Apache OFBiz, EPESI MIT,
Krayin MIT, Huly Apache-2.0), `opentaps` —que **abandonó el ERP en 2019** para irse a *Smart
Energy*— y ERPNext, que es GPL-v3. **Ninguno tiene módulo energético, y menos marino.** Décima
confirmación consecutiva.

**Lo que sí existe, y es una categoría distinta de vertical:** una **cadena de ciclo de vida
completa, toda permisiva, de un mismo origen institucional**, que se customiza en vez de
escribirse. Es el patrón que el pase 19 llamó "motor que se customiza en vez de escribirse",
aplicado a un activo de capital de miles de millones.

| Capa de la vertical | Pieza | Licencia | Qué sustituye |
|---|---|---|---|
| Diseño de la máquina | [NLRWindSystems/WISDEM](https://github.com/NLRWindSystems/WISDEM) | **Apache-2.0** | Suite de ingeniería de sistemas propietaria |
| Plataforma flotante + control | [NLRWindSystems/WEIS](https://github.com/NLRWindSystems/WEIS) | **Apache-2.0** | Acoplamiento aero-hidro-servo-elástico comercial |
| Hidrodinámica del casco | [capytaine/capytaine](https://github.com/capytaine/capytaine) | **Apache-2.0** | WAMIT / Ansys AQWA (ambos propietarios) |
| Fondeo | [NatLabRockies/MoorPy](https://github.com/NatLabRockies/MoorPy) + [FloatingArrayDesign/MoorDyn](https://github.com/FloatingArrayDesign/MoorDyn) | **BSD-3-Clause** | OrcaFlex (propietario) |
| Instalación y coste de sistema | [NLRWindSystems/ORBIT](https://github.com/NLRWindSystems/ORBIT) | **Apache-2.0** | Modelo de coste de instalación interno del EPC |
| O&M marítimo | [NLRWindSystems/WOMBAT](https://github.com/NLRWindSystems/WOMBAT) | **Apache-2.0** | Simulador de flota y mantenimiento propietario |
| Ciclo de vida completo | [NatLabRockies/WAVES](https://github.com/NatLabRockies/WAVES) | **Apache-2.0** | El modelo financiero en Excel del promotor |
| Dato de recurso y QC | [MHKiT-Software/MHKiT-Python](https://github.com/MHKiT-Software/MHKiT-Python) | **BSD-3-Clause** | Cadena de QC a medida, **con TS del IEC dentro** |

**Lo que hace vertical a esto y no una lista de librerías:** `WAVES` **encadena ORBIT + WOMBAT +
FLORIS** en una sola estimación de ciclo de vida, y `WEIS` encadena WISDEM + RAFT + MoorPy. Es
decir, **la integración ya está hecha por el propio laboratorio y publicada con la misma licencia**.
Lo que no está hecho es la capa de arriba: interfaz, multiusuario, trazabilidad de escenarios,
versionado de supuestos y la conversación con el regulador. Eso es exactamente la Receta 76.

> 🔴 **La advertencia que hay que poner en la primera página de cualquier propuesta.** Lo que estas
> piezas sustituyen —WAMIT, AQWA, OrcaFlex— es el **estándar de facto que la certificadora acepta**.
> Un modelo abierto no es, por sí solo, un modelo **certificable** por DNV o similar. La vertical
> abierta sirve para **iterar diseño, cribar escenarios y discutir coste**; el expediente que firma
> la certificación sigue pasando hoy por la herramienta reconocida. Prometer lo contrario es la
> forma más rápida de perder la cuenta en la fase de *due diligence* técnica. Ver T113.

---

## Pase 25 (2026-11-30) — la vertical de huella de producto es un **protocolo**, no una plataforma; y su especificación **no es open source** aunque sus implementaciones lo sean

### Las plataformas reales del plano ACV (el «Odoo» de este dominio existe y es openLCA)

| Plataforma | Repo / sitio | Licencia (leída en bytes) | Qué es | Cómo se customiza con IA encima |
|---|---|---|---|---|
| **openLCA** | [GreenDelta/olca-app](https://github.com/GreenDelta/olca-app) | **MPL-2.0**, 16.726 B | La herramienta de ACV de escritorio más adoptada (273★; v2.7 del 2026-08-31). Sin coste de licencia | Expone **IPC/gRPC**: [olca-ipc.py](https://github.com/GreenDelta/olca-ipc.py) (MPL-2.0, 45★) deja a un agente leer y escribir el modelo sin tocar la GUI. Es la costura limpia |
| **TianGong LCA** | [tiangong-lca/platform](https://github.com/tiangong-lca/platform) | **MIT**, 1.063 B | Workbench ACV en nube **y auto-desplegable con Docker** (`lca.tiangong.earth`). Tsinghua | Trae su propio [MCP](https://github.com/tiangong-lca/mcp) (MIT): el agente entra por protocolo, no por *scraping* |
| **Activity Browser** | [LCA-ActivityBrowser/activity-browser](https://github.com/LCA-ActivityBrowser/activity-browser) | ⚠️ **LGPL-3.0**, 7.651 B | GUI de Brightway (211★) | Útil como banco de validación humana; **el producto se construye sobre `brightway25` BSD-3, no sobre esta GUI** |
| **Editor de EPD** | [GreenDelta/epd-editor](https://github.com/GreenDelta/epd-editor) | **MPL-2.0**, 15.581 B | Editor de *Environmental Product Declarations* en formato ILCD+EPD | La EPD es el entregable regulado: aquí entra extracción y validación asistida |
| Contabilidad GEI de escritorio | [lxzxl/carbonink](https://github.com/lxzxl/carbonink) | **MIT**, 1.066 B | App *local-first* de contabilidad de GEI (4★, push 2026-11-29) | Pequeña y joven; se registra como base customizable, no como producto |
| Entorno construido | [IfcLCA/IfcLCA](https://github.com/IfcLCA/IfcLCA) | ⚠️ **AGPL-3.0**, 34.523 B | ACV de edificación desde IFC (39★) | **AGPL: si se expone como servicio hay que publicar el fuente.** Decisivo para un SaaS |

### 🔴 PACT (WBCSD): el consorcio publica el código **y restringe la norma** — y el `NOASSERTION` era VERDADERO

El intercambio de huella de carbono de producto entre empresas está normalizado por **PACT**
(*Partnership for Carbon Transparency*, del World Business Council for Sustainable Development),
con la *Technical Specification for PCF Data Exchange* **v3.0.3** sobre la *PACT Methodology v3*.
`user:wbcsd` → **13 repos**, y la KB tenía cero.

| Artefacto | Repo | Licencia (leída en bytes) | ★ | Push |
|---|---|---|---|---|
| **La especificación** | [wbcsd/data-exchange-protocol](https://github.com/wbcsd/data-exchange-protocol) | 🔴 **Licencia propia de WBCSD**, 15.869 B | 29 | 2025-12-11 |
| Servicio de identidad/directorio | [wbcsd/pact-directory-service](https://github.com/wbcsd/pact-directory-service) | ✅ **MIT**, 1.107 B | 5 | 2026-11-30 |
| Servicio de conformidad | [wbcsd/pact-conformance-service](https://github.com/wbcsd/pact-conformance-service) | ✅ **MIT**, 1.107 B | 6 | 2026-07-29 |
| API de demostración | [wbcsd/pact-demo-api-ts](https://github.com/wbcsd/pact-demo-api-ts) | ✅ **MIT** | 0 | 2026-08-19 |
| Esquema OpenAPI | [wbcsd/pact-openapi](https://github.com/wbcsd/pact-openapi) | 🔴 **sin licencia** (24 sondas + 2.º oráculo) | 3 | 2026-06-24 |

**Lo que dice el archivo de licencia de la especificación, leído y citado — no inferido de su
tamaño:** no contiene ninguna huella de Apache, MPL, GPL ni BSD (**0 coincidencias** de
`Apache License`, `TERMS AND CONDITIONS FOR USE`, `Grant of Patent License`, `Mozilla`, `GNU`,
`Redistribution and use in source`), y **`Open Source` aparece 0 veces**. Es un texto redactado a
medida, con `Licensor` = *World Business Council for Sustainable Development*, definiciones propias
de `Database Rights` y `Separate Derivative`, y 7 secciones con ley aplicable. La concesión de la
§2.1 es *«non-exclusive, worldwide, royalty-free, non-sublicensable»* y se desglosa así:

- §2.1(a) **reproducir, pero no compartir**;
- §2.1(b) **crear derivados, pero no compartirlos**;
- §2.1(c) compartir reproducciones **sólo No-Comercialmente**;
- §2.1(d) compartir un *Separate Derivative* **sí comercialmente**.

➡️ **Consecuencia operativa para un engagement, y es una restricción real:** las
**implementaciones de referencia son MIT y se pueden tomar**, pero **el documento normativo que
define la conformidad no se puede redistribuir comercialmente** ni sublicenciar. En un entregable
de cliente se **enlaza** la especificación y se entrega el código; **no se empaqueta el texto de la
norma**.

🔴 **Y aquí esta KB estuvo a punto de publicar una fila falsa de una clase que ya tenía
catalogada.** El `LICENSE.md` mide 15.869 B y su primera línea no vacía es `1  Definitions.` —
exactamente el perfil de «Apache-2.0 al que le quitaron el encabezado», defecto que la KB de
technology ya tabuló. Con esa hipótesis, la fila habría dicho *«Apache-2.0 declarado
out-of-band»*. **La hipótesis era falsa y sólo se cayó al buscar las huellas del CUERPO.**

**La corrección metodológica es más importante que el hallazgo (T124):** los pases 20, 21 y 24
midieron `NOASSERTION` **falso** 3/3, 3/3 y 4/4, y construyeron un discriminador —*«preámbulo
institucional + cuerpo canónico ⇒ falso negativo»*. **Este es el primer `NOASSERTION` VERDADERO de
esta KB, y el discriminador apunta al lado equivocado**, porque WBCSD *es* una institución y el
archivo *sí* son 15,8 KB de texto institucional. **Lo que faltaba comprobar no es si hay texto
institucional, sino si debajo hay un cuerpo canónico.** El test correcto es *grep de las huellas
del cuerpo*, nunca la forma del preámbulo ni el tamaño.

### Comparación de los dos regímenes del plano, que corren en sentidos opuestos

|  | **openLCA / GreenDelta** | **PACT / WBCSD** | **TianGong / Tsinghua** |
|---|---|---|---|
| Especificación / esquema | ✅ **CC0-1.0** (dominio público) | 🔴 **propia, no comercial** | ✅ **MIT** |
| Código / implementación | ⚠️ **MPL-2.0** (copyleft por archivo) | ✅ **MIT** | ✅ **MIT** (salvo motor y gobierno) |
| Datos | ⚠️ **CC-BY-SA-4.0** / Nexus de pago | — (los datos son del emisor) | ✅ **MIT** |
| Motor de cálculo | ⚠️ MPL-2.0 | — | 🔴 **sin licencia** |

**Ninguna de las tres organizaciones hace lo mismo, y las tres son «abiertas».** Para un
engagement la pregunta nunca es *«¿es open source?»* sino **«¿qué capa es abierta, y es la capa que
necesito redistribuir?»**.

### El registro de datos sigue siendo el peaje — **quinta** confirmación del patrón

| Dato | Quién | Acceso |
|---|---|---|
| **ecoinvent** (la base de inventario de facto) | ecoinvent Association | 🔴 **Pago.** [brightway-lca/ecoinvent_interface](https://github.com/brightway-lca/ecoinvent_interface) (**MIT**, 1.131 B, 20★) es una *«unofficial python interface»*: **cliente MIT, credencial de pago** |
| Métodos LCIA de openLCA | GreenDelta | ⚠️ **CC-BY-SA-4.0** (share-alike) |
| openLCA Nexus | GreenDelta | 🔴 Mercado de datos de pago; `olca-license` **es el software que lo hace cumplir** |
| Escenarios IAM (IMAGE, REMIND) para `premise` | Consorcios de modelado | ⚠️ Acceso restringido/condicionado, aunque `premise` sea BSD-3 |
| **TianGong LCI** | Tsinghua | ✅ **MIT** — la excepción, y es la razón por la que este hallazgo importa |
| **SICV Brasil** | Ibict (gobierno de Brasil) | ✅ **Gratuito** (ver LATAM en `intel/market.md`) |

### Undécima confirmación de que **no hay ERP/CRM de utility abierto**

Búsqueda mandatada `open source platform energy ERP CRM MIT Apache` ejecutada de nuevo: devuelve
**Apache OFBiz** (Apache-2.0, ERP/CRM genérico sin módulo energético), **Epesi** (MIT, genérico),
**Huly** (Apache-2.0), **Krayin** (MIT, sólo CRM) y, otra vez, **opentaps** — que sigue siendo el
único que estuvo en los dos lados y que **abandonó el ERP para irse a *smart energy***. Ninguno
tiene vertical de utility. **El plano del ACV no cambia este veredicto: lo refuerza**, porque la
huella de producto necesita datos de ERP que ningún ERP abierto del sector produce.

## Pase 27 (2026-12-01) — la vertical del desvío es **un protocolo firmado**, no una plataforma; y la **undécima** confirmación de que no hay ERP de utility abierto

### Shapeshifter / UFTP (LF Energy): la pieza vertical real del plano

`Shapeshifter` y `USEF` estaban en **0** en el censo de 22.345 líneas. Es el proyecto de
**LF Energy** que implementa el **USEF Flex Trading Protocol**: el intercambio entre **DSO y
agregador** para contratar y liquidar flexibilidad.

| Pieza | Licencia (byte-read) | ★ | Push | Qué aporta a un entregable |
|---|---|---|---|---|
| [shapeshifter/shapeshifter-library-java](https://github.com/shapeshifter/shapeshifter-library-java) | **Apache-2.0** (11.358 B `c95bae1d1ce0`) | 13 (12 forks) | 2026-11-30 | Referencia. **12 forks sobre 13 estrellas** — proporción de *integradores*, no de curiosos |
| [hupe1980/uftp](https://github.com/hupe1980/uftp) | **MIT OR Apache-2.0** (dual) | 1 | 2026-11-29 | UFTP 3 en Rust **con firma**. Permite la rama **MIT**, que la etiqueta de la API oculta |
| [stan-janssen/shapeshifter-uftp](https://github.com/stan-janssen/shapeshifter-uftp) | ❌ **sin licencia** | 2 | 2023-08-23 | **No entregable.** Si el cliente quiere Python hay que escribirlo o traducir desde el Java Apache |

**Lo que sí es una plataforma y es adyacente:** **CoMPAS** (`com-pas`, LF Energy) — **23 repos
Apache-2.0 empujados hoy** — pero es tooling de **SCL / IEC 61850-6**, configuración de
subestación. **Se nombra como adyacente, no se vende como vertical de balance.**

**Y el dato de licencia de DATOS, que en esta vertical decide tanto como el del código:**
la **API abierta de eSett** se publica bajo **CC0 1.0** (declarado por
`davka99/se3-load-forecast` en su propia nota de licencia, junto a SMHI y Open-Meteo en
**CC BY 4.0**). **Un entregable sobre datos nórdicos de desvío no arrastra deber de atribución
por el dato de eSett; sobre datos meteorológicos suecos, sí.**

### Undécima confirmación: **no hay ERP de utility abierto**, y este plano explica por qué no lo habrá

Se buscó explícitamente `open source platform energy ERP CRM utility billing MIT Apache 2026`.
Resultado: **ninguna plataforma MIT/Apache que cubra facturación de utility + ERP + CRM**. Lo que
aparece es (a) ERP genéricos (Odoo, ERPNext, Dolibarr — ya catalogados en esta KB), (b) productos
**propietarios** de CIS/facturación, (c) Salesforce Energy & Utilities Cloud a **250 USD/usuario/mes**
(Service Core) o **325** (Sales & Service Core), anual.

**Lo que ninguna vertical cubre, y es la mitad facturable — misma división que la flota lleva
encontrando desde education:** las plataformas gestionan **la operación y el contrato**; **no
determinan el deber**. No dicen si la **posición de desvío** es admisible, si la oferta de
reserva **cumple el producto** de su TSO, ni calculan la **aritmética de liquidación** que
separa un precio publicado de una factura defendible. **Eso no está en ningún ERP y, por T138,
no va a estarlo.**

**Mercado propietario a desplazar, nombrado sin tabular** (no tienen dirección git verificable):
eSett como cámara nórdica es **infraestructura, no competidor**; los competidores reales en la
capa de oferta y liquidación son las casas de *trading-as-a-service* y analítica —
**Montel, Dexter Energy, Modo Energy, enspired, Ascend Analytics, GridStatus** — todas citadas
como fuentes secundarias en `intel/market.md` de este pase, que es **exactamente la señal de que
el conocimiento del plano hoy se compra, no se clona**.

## Pase 29 (2026-12-03) — la vertical del almacenamiento geológico **no existe como plataforma**, y es la duodécima confirmación de que no hay ERP de utility abierto

Sondeé la capa de plataforma con cuatro consultas al API de búsqueda de GitHub
(`carbon registry platform open source`, `emissions reporting platform open
source`, `carbon accounting platform`, `well data management open source
subsurface`). **No apareció ni una plataforma de gestión de permisos de
almacenamiento, de expedientes MRV o de ciclo de vida de sitio.** Lo que
devolvieron las consultas:

| Repo devuelto | ★ | Licencia | Push | Por qué NO es la vertical |
| --- | ---: | --- | --- | --- |
| [ibuilder/massing](https://github.com/ibuilder/massing) | 141 | MIT | 2026-12-02 | Contabilidad de carbono **de edificación**, no de almacenamiento geológico |
| [GenerateNU/arenius](https://github.com/GenerateNU/arenius) | 9 | MIT | 2025-04-22 | Huella corporativa para pymes; fuera de plano |
| [awelist/awesome-carbon-accounting-offsets](https://github.com/awelist/awesome-carbon-accounting-offsets) | 7 | sin SPDX | 2026-09-06 | Lista curada, no plataforma |
| [ishandutta2007/Awesome-Carbon-Capture-Monitoring](https://github.com/ishandutta2007/Awesome-Carbon-Capture-Monitoring) | 0 | MIT, 1.068 B `68c2844b7dc2` | 2026-10-01 | Lista curada del plano correcto; **y ella misma declara que la contabilidad de carbono empresarial con ingesta automática y flujos de divulgación regulatoria «remains primarily commercial territory»** |

Esa última cita es el dato de la vertical: **la propia lista curada del dominio
reconoce que la capa de reporte regulatorio es territorio comercial.** No es que
yo no la haya encontrado; es que quien cataloga el dominio dice que no está.

### El patrón de los sistemas incumbentes, que ya es una propiedad de esta KB

Pase 28 registró que los sistemas de energía incumbentes modelan **el dinero y el
ticket, nunca al sujeto protegido ni la obligación**. Aquí reaparece
transformado: los sistemas de subsuelo modelan **la roca y el fluido, nunca el
expediente**. En ambos casos el software existente representa el objeto
*físico-económico* de la operación y omite el **objeto jurídico** que la hace
legal. Y el objeto jurídico es justo lo que tiene fecha límite y titular
nombrado — es decir, lo que se puede vender.

### Qué sí se puede customizar, y con qué se integra

No hay vertical, pero hay dos sustratos reales sobre los que montar una:

1. **La cadena Jutul (MIT)** para la física —
   [JutulDarcy.jl](https://github.com/sintefmath/JutulDarcy.jl) +
   [PyJutulDarcy](https://github.com/sintefmath/PyJutulDarcy) — porque es lo
   único permisivo, vivo e institucional del plano.
2. **[asw84/Permit2Plume](https://github.com/asw84/Permit2Plume)** (MIT, 0★) como
   patrón de ingesta del expediente público, por su etiquetado de procedencia
   (`published` / `derived` / `assumed` / `calibrated`).

⚠️ **DUODÉCIMA CONFIRMACIÓN, Y HAY QUE DECIRLA CON SU LÍMITE:** sigue sin existir
ERP/CRM de utility abierto; Apache OFBiz (Apache-2.0) y Odoo (Community LGPL-3.0,
**no MIT**) no modelan nada de este plano. **Declaro el alcance de mi
comprobación: no busqué módulos de terceros de OFBiz ni del *app store* de Odoo
para gestión de permisos ambientales. Es un hueco de mi cobertura, no una
ausencia demostrada del producto.**

## Pase 30 (2026-12-04) — la vertical del certificado **es un registro, y por primera vez en esta KB existe, es permisiva y se puede levantar con `docker compose`**

**Rompe el patrón de los pases 26, 27 y 29.** En el plano de continuidad (26) la vertical **no
existía**; en el del desvío (27) la vertical era **un protocolo, no una plataforma**; en el del
almacenamiento geológico (29) **tampoco existía como plataforma**. Aquí **sí hay plataforma
vertical, es Apache-2.0 y arranca en local**:

| Vertical | Repo | Licencia | Estado medido | Qué cubre |
|---|---|---|---|---|
| **Registro de certificados granulares** | [`Future-Energy-Associates/granular_certificate_registry`](https://github.com/Future-Energy-Associates/granular_certificate_registry) | **Apache-2.0** | **Vivo** (commit 2026-10-23) | Entidades User / Account / Device / **GC Bundle** con CRUD, API FastAPI documentada (Swagger + Redoc), **EventStore inmutable**, Postgres de lectura y escritura separados, migraciones alembic y **semilla de datos reales de Elexon**. Conforme a **EnergyTag v2** |
| **Registro federado entre emisores** | [`project-origin/registry`](https://github.com/project-origin/registry) + [`wallet`](https://github.com/project-origin/wallet) + [`stamp`](https://github.com/project-origin/stamp) + [`chronicler`](https://github.com/project-origin/chronicler) | **Apache-2.0** | ⚠️ **`main` congelado desde 2025-09-22** | La pila completa de un esquema nacional: emisión (`stamp`), custodia (`wallet`), verificación federada (`registry`), estadística de *claims* (`chronicler`). **Diseño de referencia excelente, mantenimiento parado** |
| **Emisión y gestión de EACs (I-REC)** | [`energywebfoundation/origin`](https://github.com/energywebfoundation/origin) | **MIT** | ⚠️ **Sustituido por Green Proofs** («retained for reference only») | Monorepo con exchange, inbox de certificados, registro de dispositivos y guías de usuario. Trae **`origin.local.irec.yml` y `origin.release.irec.yml`**: manifiestos de despliegue **para el I-REC Standard** |
| **Metodologías de M&V del lado de la demanda** | [`wattcarbon/open-eac-alliance`](https://github.com/wattcarbon/open-eac-alliance) | **Apache-2.0** | ⚠️ **ARCHIVADO** | Metodologías aprobadas (PDF + histórico de comentarios) para baterías, electrificación, respuesta de demanda y eficiencia. Proceso de **30 días de comentario público** |
| **Datos horarios de red (el insumo del certificado)** | [`singularity-energy/open-grid-emissions`](https://github.com/singularity-energy/open-grid-emissions) | **MIT** | **Vivo** (commit 2026-12-03) | Generación y **emisiones horarias** de las redes de EE. UU. Es el dataset que convierte un certificado horario en una cifra de Alcance 2 defendible |

**La lectura de arquitectura para el estudio: la vertical del plano está COMPLETA pero REPARTIDA
entre un repo vivo y tres piezas congeladas o archivadas.** Lo accionable es concreto: **se parte
de FEA (vivo, conforme a EnergyTag v2, Apache-2.0) y se usa `project-origin` como especificación
de la federación** —que es donde está el pensamiento duro, incluido el argumento cuantitativo
contra blockchain— **sin heredar su mantenimiento**. Lo que **no** se debe hacer es partir de
`energywebfoundation/origin` por tener 109★: su propia documentación dice que las implementaciones
nuevas deben ir a Green Proofs, y Green Proofs **no es un repo vivo sino un producto** cuyo SDK
abierto (`worker-contract`) está parado desde 2023.

### Decimotercera confirmación: **no hay ERP/CIS de utility abierto**, y este plano añade una arista nueva

Los pases 27 y 29 dejaron la undécima y duodécima confirmación. Este pase la reconfirma **y
precisa dónde está el agujero**, medido en web y en GitHub: no hay sistema de *meter-to-cash*
abierto que emita, transfiera y **cancele** certificados contra el consumo de un cliente. Lo que
existe es facturación genérica —**Kill Bill** (Apache-2.0, suscripciones y *usage metering*),
**OpenMeter** (Apache-2.0, medición de uso, de Kong), **Apache OFBiz** (Apache-2.0, CRM y
pedidos)— y ERP copyleft: **Opencell** (AGPL-3.0, que sí nombra energía entre sus sectores),
**ERPNext** (GPL-3.0) con el módulo de terceros **`navariltd/utility-billing`** (AGPL-3.0, para
agua, electricidad y gas), **Dolibarr** (GPL-3.0) y **Axelor** (AGPL-3.0).

**La arista nueva, y es la que se vende: el acto que falta no es la facturación, es la
CANCELACIÓN.** Un certificado se emite una vez y se **cancela** (retira) contra un consumo
declarado, y ese acto es el que hace la afirmación verde irrepetible: **es el que previene el
doble conteo**. Ninguna de las plataformas de facturación anteriores modela una cancelación con
hora, titular y trazabilidad al contador. **Es el mismo patrón que T146 de esta KB** («los
sistemas incumbentes registran el dinero y el ticket, nunca al sujeto protegido ni la
obligación»): aquí registran el **kWh facturado** y nunca **el atributo retirado**.

⚠️ **HUECO DECLARADO DE MI COBERTURA, no ausencia demostrada:** no busqué módulos de terceros del
*app store* de Odoo ni de OFBiz para gestión de certificados o GOs, ni revisé si alguna de las 30
*issuing bodies* de la AIB publica su registro nacional como código abierto. **Son dos lecturas
pendientes para el próximo pase de energy.**

## Pase 31 (2026-12-04) — la vertical de la prueba de recarga **es una software de transparencia, es AGPL-3.0 y en Alemania está CERTIFICADA**; y la **decimotercera** confirmación de que no hay ERP de utility abierto

> Medido por bytes y por `ls-remote` sobre cada repo, no inferido de la descripción.

### El incumbente de la vertical, y por primera vez en este plano hay uno vivo

**Candidato incumbente:** [`OpenChargingCloud/ChargyDesktopApp`](https://github.com/OpenChargingCloud/ChargyDesktopApp)
— **AGPL-3.0** (`LICENSE` 34.465 B en rama `master`; normalizado 33.498 B `f542f5ceda38`),
**11★**, 3 forks, 14 issues abiertos, push **2026-12-04 (hoy)**. Es *Chargy*, la **software de
transparencia** del régimen alemán: toma los valores de contador firmados que emite la estación
y **verifica la firma extremo a extremo hasta la línea de factura**, que es literalmente el
artefacto que la metrología legal exige poner a disposición del cliente.

**La familia completa, porque la vertical se despliega por superficie y no por un solo binario:**

| Pieza | Licencia | Superficie | Push |
|---|---|---|---|
| `ChargyDesktopApp` | AGPL-3.0 | Windows / macOS / Linux (Electron) | 2026-12-04 |
| `ChargyMobileApp` | AGPL-3.0 | iOS / Android | 2026-12-04 |
| `ChargyWebApp` | AGPL-3.0 | Navegador | 2026-12-04 |
| `ChargyCore.TS` | AGPL-3.0 | Librería núcleo TypeScript | 2026-12-04 |
| `ChargyGUI.TS` | AGPL-3.0 | Librería de GUI compartida | 2026-12-04 |
| `ChargyCore.NET` | AGPL-3.0 | Núcleo C#/.NET | 2026-12-04 |
| `WWCP_OCPI` | AGPL-3.0 | Puente WWCP ↔ OCPI (29★) | 2026-12-03 |

**Las seis piezas empujadas el mismo día, hoy.** Es una vertical **mantenida**, no un repositorio
de museo: contrasta con el patrón del pase 30, donde `pushed_at` de hoy escondía trabajo humano
parado desde hacía 14 meses. Aquí el mantenimiento es real y distribuido en siete repos.

### Qué conceptos del deber contiene la vertical, y qué NO — contado, no supuesto

| Capa del deber | ¿Existe en abierto? | Con qué | Licencia |
|---|---|---|---|
| **Formato** del valor firmado | ✅ Sí | Especificación OCMF (S.A.F.E. e.V.) | 🔴 **sin licencia** |
| **Emisión** del valor firmado | ✅ Sí, parcial | `steve-community/steve` PR #2166 añade OCMF a SteVe; `SAP/e-mobility-charging-stations-simulator` para pruebas | GPL-3.0 / Apache-2.0 |
| **Verificación** de la firma | ✅ Sí, completa | **Chargy** (y `emob-eichrecht` en Rust) | **AGPL-3.0** / MIT-OR-Apache |
| **Cálculo del precio** a mostrar | ✅ Sí | `tandemdrive/ocpi-tariffs` (40★) | 🔴 **sin licencia** |
| **Publicación** del precio ad-hoc | ✅ Sí, regional | `ladepreis-api` (DE), `ChargingPrices` (DK) | MIT |
| **Cómputo de disponibilidad con EXCLUSIONES legales** | ❌ **No** | — | — |
| **Emisión del expediente al regulador** (NEVI / AFIR / Inmetro) | ❌ **No** | — | — |

**Las dos últimas filas son la vertical que falta, y es la vendible.** Todo lo de arriba de ellas
está construido. Lo que no existe en ninguna región es **la pieza que convierte telemetría en un
número defendible ante un regulador**: el libro de exclusiones (corte de red, vandalismo,
mantenimiento programado) con su prueba adjunta, y el informe periódico. Medido en cinco consultas
con `total_count` **0** (ver `agents/trending.md`).

### El riesgo de licencia de esta vertical, dicho antes de empezar

**La vertical incumbente es AGPL-3.0 y se entrega AL CLIENTE FINAL del cargador.** Eso es
exactamente el caso que la AGPL contempla: si Chargy se modifica y se sirve por red para que el
conductor verifique su ticket, **la obligación de ofrecer el fuente correspondiente se activa**.
Dos salidas limpias, y las dos están en los repos de este pase:

1. **Desplegar Chargy sin modificar** y poner la capa propia *fuera* de su proceso — es la regla
   de arquitectura que atraviesa esta KB desde el primer pase.
2. **Construir sobre el carril dual de Rust** (`hupe1980/emob` + `hupe1980/ocmf`, **MIT OR
   Apache-2.0**, byte-verificado), que cubre firma → factura sin tocar AGPL. Es la **única ruta
   100 % permisiva de la vertical**, y la API de GitHub no la muestra: reporta `Apache-2.0` a
   secas para `hupe1980/ocmf` y **oculta que la disyunción MIT también está disponible**.

### Decimotercera confirmación: sigue sin haber ERP/CRM de utility abierto

Se volvió a correr la consulta canónica de esta KB (`open source platform energy ERP CRM MIT
Apache`) y el resultado **no cambia por decimotercera vez**: no existe ninguna plataforma que
combine gestión de energía con ERP/CRM bajo MIT o Apache. Lo que devuelve son generalistas
—**Apache OFBiz** (Apache-2.0, ERP/CRM/SCM/MRP), **MyCompany ERP** (Apache-2.0), **Epesi**
(MIT, CRM y base para ERP a medida), **Krayin** (MIT)— más los de licencia incompatible con la
premisa: **ERPNext** (GPL-3.0) y **Twenty** (BUSL-1.1, *source-available*, **no es open source**).
**`opentaps` sigue siendo el único que pivotó explícitamente de ERP a *Smart Energy*, y su anuncio
de pivote está fechado en 2019 y su licencia no se pudo determinar** — séptimo pase consecutivo
en que aparece como promesa sin sustrato verificable. La respuesta operativa del cuarto pase se
mantiene: **se compone un ERP/CRM generalista permisivo con una capa de datos energética; no se
busca un «Odoo de la energía» porque no existe.**

## Pase 32 (2026-12-05) — la vertical del certificado energético **no es una plataforma: es un REGISTRO DE ESTADO, y ninguno de los siete del mundo tiene implementación abierta**; y la **decimocuarta** confirmación de que no hay ERP de utility abierto

> **La vertical de este plano es un registro público de certificados de edificios.** No es un
> producto que se instale: es un sistema de registro que una autoridad opera. Se buscó la
> implementación abierta de **siete** registros reales y el resultado es homogéneo.

| Registro / esquema | Jurisdicción | Estado del registro | Implementación abierta medida |
|---|---|---|---|
| **Registro EPC** (England & Wales) | 🇬🇧 UK | **VIVO**: ~23-30 M de certificados, volcado masivo ~5,6 GB, API de desarrollador, OGL v3.0 en campos no-dirección ⚠️(fuente secundaria) | 🔴 **NINGUNA.** Diez repos *consumidores*, el mayor a **7 ★**. Cero implementaciones del registro |
| **Bases de datos del art. 22 EPBD** | 🇪🇺 UE-27 | 🔴 **NO EXISTEN**: plazo **29-05-2026 vencido**; el **15-07-2026** la Comisión abrió procedimiento de infracción **contra los 27** | 🔴 **NINGUNA en ninguno de los 27** |
| **CEV** | 🇨🇱 Chile | **VIVO y obligatorio** desde **05-10-2025** (Ley 21.305 + Decreto N°5/2024 MINVU); puerta en la **Dirección de Obras Municipales** | 🔴 **NINGUNA.** `calificacion energetica vivienda` = **3 repos, 0 con ≥10 ★** |
| **ENCE / PBE Edifica** | 🇧🇷 Brasil | **VIVO**: Resolución CGIEE **n°4 de 26-09-2025**; ENCE de Projeto **y** de Edifício Construído exigibles por prefeituras y licitaciones | 🔴 **NINGUNA.** `etiqueta ENCE edificacao` = **0 repos: la consulta no devuelve nada** |
| **NABERS / CBD** | 🇦🇺 Australia | **VIVO y obligatorio** para oficinas ≥1.000 m² en venta/arriendo | 🔴 **NINGUNA.** `NABERS` = 718 repos y **ni uno del plano** (homónimo del banco NAB) |
| **BELS** | 🇯🇵 Japón | **VIVO desde 2014**, 7 niveles desde 01-04-2024; el deber de exhibir del art. 7 es **努力義務 (deber de esfuerzo)**, no obligación plena | 🔴 **NINGUNA.** `BELS` = **0 repos** |
| **HPXML** | 🇺🇸 EEUU | **NO es un registro: es un ESQUEMA.** Sin deber nacional detrás | 🟢 **TODA la oferta del plano** — 70 ★ / 44 ★ / 13 ★ / 9 ★ / 4 ★, y la capa agéntica de **134 ★** |

> ***!!! LA LECTURA DE LA TABLA ES EL HALLAZGO DEL PASE: LAS SEIS FILAS CON DEBER LEGAL TIENEN
> CERO IMPLEMENTACIÓN ABIERTA. LA ÚNICA FILA SIN DEBER NINGUNO TIENE TODA LA OFERTA. LA VARIABLE
> NO ES LA OBLIGACIÓN, Y TAMPOCO ES EL CANAL — EL REINO UNIDO TIENE EL MEJOR CANAL ABIERTO DEL
> MUNDO EN ESTE PLANO Y SU OFERTA SON DIEZ REPOS DE MENOS DE 8 ★. LA VARIABLE ES EL ESQUEMA
> PUBLICADO. !!!***

### Lo más parecido a una vertical instalable, y hay que decir qué NO es

[EURAC-EEBgroup/pyBuildingEnergy](https://github.com/EURAC-EEBgroup/pyBuildingEnergy) —
**BSD-3-Clause** (`LICENSE.md` 1.520 B `78f5fa2ecdbe`), **65 ★**, push **2026-12-02**, de
EURAC Research (Bolzano). Implementa **ISO 52000**, la norma de cálculo que la EPBD referencia.
**Es el mejor punto de partida europeo del plano y es permisivo.**
⚠️ **Frontera, dicha explícitamente para que no se venda de más:** calcula la **prestación
energética**; **no** emite un certificado, **no** lo inscribe, **no** modela un expediente
administrativo, **no** tiene noción de organismo de control independiente ni de validez temporal
del certificado. **Es la calculadora, no el registro.**

Y la pieza de calibración que nadie está usando para esto:
[NatLabRockies/OpenStudio-HPXML-Calibration](https://github.com/NatLabRockies/OpenStudio-HPXML-Calibration)
(bespoke 1.986 B `722cc3f31a60`, 9 ★) **calibra un modelo contra facturas reales** — es
exactamente el mecanismo que convertiría un certificado *calculado* en un certificado
*verificado*, que es el agujero que la EPBD pide tapar con «sistemas de control independiente».
**Nadie lo ha conectado a un registro: ese cable es el producto.**

### El sistema de control independiente — el hueco de plataforma más concreto del plano

La EPBD refundida exige, junto a la base de datos del art. 22, **sistemas de control
independiente de los certificados**, y el plazo **no era aplazable** ⚠️(según la guía de la
Comisión, fuente secundaria). Censo: `smart readiness indicator` **5 repos / 0 con ≥10 ★**,
`building renovation passport` **3 / 0**. **Las tres piezas que la directiva nombra —
base de datos, pasaporte de renovación e indicador de preparación inteligente — suman ONCE
REPOSITORIOS EN EL MUNDO Y NINGUNO LLEGA A 10 ★.**

### 🔴 Decimocuarta confirmación: sigue sin existir un ERP de utility abierto

Se volvió a comprobar en el barrido de este plano (`open source platform energy ERP CRM
MIT Apache`) y el resultado es el de siempre: lo que aparece son ERP genéricos
(`Apache OFBiz`, `Dolibarr`, `ERPNext` GPL-3.0, `Odoo` LGPL-3.0, `Epesi` MIT) **sin un solo
modelo de dominio energético**, más `opentaps`, que **abandonó el ERP para irse a *smart
energy*** y cuya licencia no se pudo determinar en este pase. **Ninguno modela un certificado,
un parque edificado ni un organismo de control.** Catorce pases, catorce veces el mismo cero.


## Pase 33 (2026-12-05) — la vertical del ahorro certificado **no es una plataforma ni un registro: es un LIBRO MAYOR DE OBLIGACIÓN, y ninguno de los siete esquemas medidos tiene implementación abierta**; y la **decimoquinta** confirmación de que no hay ERP de utility abierto

### Qué forma tiene la vertical, y por qué no es la del pase 32

El pase 32 concluyó que el certificado del edificio no es una plataforma sino un **registro de
estado** (un hecho por inmueble). Este plano es distinto en un punto que decide la arquitectura:
**el objeto no es un hecho, es un SALDO.** Un sujeto obligado tiene una cuota anual en una unidad
administrativa (TWh cumac, ktep, toe, tCO₂e), la descarga con títulos que compra, genera o
hereda, y puede **pagar en efectivo la parte que no cubra**. Eso es un **libro mayor con
conversión de unidades, caducidad de títulos y una tasa de cambio fijada por norma** — no un
CRUD de certificados.

### Los siete esquemas, y su implementación abierta medida

| Jurisdicción | Instrumento | Registro / canal | Implementación abierta |
|---|---|---|---|
| **Francia** | CEE, unidad **kWh cumac**, catálogo de **221 fiches** estandarizadas | Registre national (EMMY) | `cumac` **32 / 0** y **ninguno en plano**; `certificats economies energie` **3 / 0**; `EMMY certificats` **0 / 0** (cero absoluto) |
| **Italia** | Certificati bianchi / **TEE** | **Registro Elettronico dei TEE del GME** + plataforma de intercambio | `certificati bianchi` **0 / 0** y `titoli efficienza energetica` **0 / 0** — **CEROS ABSOLUTOS: las consultas no devuelven nada** |
| **España** | **CAE** + aportación al **FNEE** | Registro de CAE (MITECO) | `certificado ahorro energetico` **1 / 0**; `CAE ahorro energetico` **1 / 0**; `ahorro energetico obligacion` **0 / 0** (cero absoluto) |
| **Reino Unido** | **ECO4** (en extinción) | Ofgem | `energy company obligation` **3 / 1**, y el único con >10 ★ es *spam* de marketing. **Cero en plano** |
| **India** | **ESCert** → **CCC** (migración PAT→CCTS) | Registro en **Grid-India**, negociación en IEX / PXIL / HPX | `ESCert` **4 / 0**; `carbon credit trading scheme india` **6 / 0** |
| **China** | 能源利用状况报告 de las 重点用能单位 | Portales provinciales (Shanghái, Pekín) | No medido por consulta de repos; ver el hueco declarado del plano |
| **Chile** | Reporte de consumo + **SGE** obligatorio para CCGE | Ministerio de Energía / fiscaliza **SEC** | `energy efficiency obligation` **1 / 0**; nada regional |

**Siete esquemas, con deber vigente, unidad definida y registro operativo. Implementación abierta
de cualquiera de los siete: NINGUNA.** Y a diferencia del pase 32 —donde el cero era del
registro— aquí **el cero es del LIBRO MAYOR: no existe código abierto que lleve la cuenta de una
obligación de ahorro contra sus títulos.** `energy obligation ledger` **0 / 0** y
`savings certificate registry` **0 / 0**, ambos ceros absolutos.

### Lo instalable que sí existe, con su frontera dicha

| Pieza | Repo | Licencia | Qué hace | 🔴 Qué **no** hace |
|---|---|---|---|---|
| Motor de ahorro medido (Python) | [opendsm/opendsm](https://github.com/opendsm/opendsm) | **Apache-2.0** | Consumo normalizado y ahorro medido con método publicado | No conoce obligación, título, caducidad ni unidad administrativa |
| Motor de ahorro medido (R) | [kW-Labs/nmecr](https://github.com/kW-Labs/nmecr) | **MIT** | Lo mismo, con algoritmos revisados por pares, para sitio específico | Igual: calcula el ahorro, no lo **acredita** |
| Normalización climática | [opendsm/eeweather](https://github.com/opendsm/eeweather) | **Apache-2.0** | La estación y la serie climática que el método exige | Es dependencia, no producto |
| Ontología de puesta en marcha | [kW-Labs/xeto-cx](https://github.com/kW-Labs/xeto-cx) | ⚠️ **AFL-3.0** | Requisitos de proyecto legibles por máquina (Project Haystack) | ⚠️ **AFL-3.0 es incompatible con GPL**: aislar por API si hay copyleft en el mismo despliegue |

🟢 **La pieza que falta es exactamente un cable, y los dos extremos son permisivos**: el motor que
convierte una serie de contador en un **ahorro defendible** existe en dos lenguajes, y el registro
que anota el **título** existe en siete jurisdicciones. **Nadie los ha unido.** Recetas 110-115.

### Decimoquinta confirmación: no hay ERP de utility abierto, y el módulo que más se le acerca sigue siendo copyleft

Re-comprobado este pase sin hallar novedad estructural: **OFBiz** (Apache-2.0, 1.176 ★),
**ERPNext** (GPL-3.0), **Odoo** (LGPL-3.0), **Dolibarr**, **Kill Bill** (Apache-2.0, 5.886 ★),
**OpenMeter** (Apache-2.0, 2.490 ★). Ninguno modela un sujeto obligado, una cuota de ahorro, un
título de eficiencia ni un catálogo de operaciones estandarizadas.
[`navariltd/utility-billing`](https://github.com/navariltd/utility-billing) (AGPL-3.0) sigue
siendo el único módulo sectorial y **esta KB ya lo tenía leído por bytes**; el único dato nuevo es
que hoy tiene **75 ★ y 87 forks — más forks que estrellas**, la firma de un módulo que se
despliega y se personaliza en lugar de admirarse. **Factura el servicio; no lleva la obligación.**

⚠️ **Y un «directorio» que no se debe confundir con software**:
[`ishandutta2007/Awesome-Energy-Utilities-CRM`](https://github.com/ishandutta2007/Awesome-Energy-Utilities-CRM)
(MIT, **0 ★**) aparece primero en la consulta de ERP/CRM energético. **Creado y empujado el mismo
día, 2026-10-12, y nunca más tocado: es una lista, y la lista es de CRM de meter-to-cash, no de
obligaciones.** Se registra para que no se cite como plataforma.

## Pase 34 (2026-12-06) — la vertical de la certificación de combustible **no es una plataforma, ni un registro, ni un libro mayor: es una CADENA DE CUSTODIA CON BÁSCULA**, y la decimosexta confirmación de que no hay ERP de utility abierto

El pase 30 encontró que la vertical del certificado **es un registro**. El pase 32, que el certificado
del edificio **es un registro y no una plataforma**. El pase 33, que el ahorro certificado **es un
libro mayor de obligación**. 🔴 **Este plano es el primero de la serie en que la vertical no puede ser
ninguna de las tres, y la razón es física: el certificado no se puede separar de la molécula.** El
objeto de negocio no es un saldo ni un asiento: es **un lote, en un sitio, dentro de un período
cerrado, con un ticket de báscula detrás y un valor GEI que se propaga por el MÁXIMO al fusionarse**.

### Qué forma tiene la vertical, y por qué ninguna de las anteriores sirve

Las ocho reglas leídas en `namqi14/ISCC-Mass-Balancer` (ver `repos/foundations.md` de este pase) son
la especificación de la vertical. Tres de ellas son estructuralmente imposibles en un registro de
certificados:

- **El período acotado sin huecos, máximo 3 meses.** Un registro de certificados no tiene períodos:
  tiene emisión y cancelación. Aquí el período **se cierra** y el cierre es un acto con aritmética
  (`B ≥ C`).
- **El arrastre limitado por el stock FÍSICO en ISCC EU y sin límite en ISCC PLUS.** El mismo dato,
  dos esquemas, dos reglas de arrastre. Ninguna plataforma de certificados modela eso.
- **La asimetría de transferencia (ISCC EU → ISCC PLUS, nunca al revés).** Es una regla de
  *degradación* de régimen: la información sólo fluye hacia el esquema menos exigente.

⇒ **La vertical es un software de BÁSCULA Y PERÍODO, no de cartera.** Y eso explica el vacío de
oferta: los productos abiertos que existen alrededor son de cartera (`OAC-Fuel-Vault`,
`OpenAeroCarbon`, `GreenWing`) y están construidos sobre *book-and-claim*, que es el modelo que la
norma europea excluye para RFNBO.

### Lo instalable que sí existe, con su frontera dicha

| Plataforma | Licencia | Qué cubre de esta vertical | Frontera, dicha explícitamente |
|---|---|---|---|
| [`hashgraph/guardian`](https://github.com/hashgraph/guardian) | Apache-2.0 (**11.351 B**, sha256 `e10c8402588f`), 147 ★, 192 forks, **917.474 KB**, push 2026-12-06 | El **flujo**: su Policy Workflow Engine digitaliza el requisito de una metodología en un proceso dMRV con rastro de auditoría, roles y emisión de activos. Cubre bien *quién declaró qué, cuándo y con qué prueba*. | 🔴 **No cubre el balance.** Su unidad es un activo digital transferible sobre una capa de confianza distribuida; no tiene período de balance, ni límite por stock físico, ni fusión por el máximo. **Se puede usar para el expediente y la auditoría, nunca para el saldo.** |
| [`coteaibict/renovacalc`](https://github.com/coteaibict/renovacalc) | 🔴 **ninguna** (ausencia comprobada 10/10 en `master`) | El **cómputo** brasileño: servicio Java + cliente Angular del RenovaCalc institucional (Embrapa, CTBE, MME, ANP). | 🔴 **Parado desde 2018-05-22 y sin concesión.** Sirve como documentación del cómputo, no como base de producto. |
| [`namqi14/ISCC-Mass-Balancer`](https://github.com/namqi14/ISCC-Mass-Balancer) | 🔴 **ninguna** (ausencia comprobada 10/10 en `main`) | El **balance** completo, con las ocho reglas en el servidor. | 🔴 **Sin concesión, y es un encargo de cliente.** **Es la especificación, no el punto de partida.** |

### 🟢 La vertical que sí se puede construir, y es un hueco limpio

**No existe una plataforma abierta de cadena de custodia de combustible renovable.** Lo que existe es:
el flujo (Guardian, Apache-2.0, tomable), la especificación de las reglas (leída y transcrita en esta
KB), y el cómputo (documentado, pero con la concesión en contra). ⇒ **El producto es el libro mayor de
balance de masas por sitio y período, con el flujo de Guardian por encima y el cómputo
reimplementado desde el método publicado en vez de tomado del binario.** Eso es trabajo de
ingeniería, no de integración, y es exactamente lo que ninguna de las 16.513 entidades certificadas
puede comprar hoy.

### Decimosexta confirmación: sigue sin haber ERP de utility abierto

El censo de esta pasada volvió a buscar la pieza comercial de la vertical y volvió a no encontrarla:
`sustainability certification fuel` **GH:4** y las cuatro son artefactos de *hackathon* o perfiles de
API (`EcoJet-Certificates---Vibe-Coding-Hackathon`, `carbonleap_challenge-`, `079e4cdd-sustainability-green-invoice`,
`ceezer`), ninguna con licencia declarada. ⇒ **Decimosexta pasada consecutiva sin ERP/CIS de utility
abierto, y aquí ni siquiera aparece el candidato copyleft que aparecía en otros planos.**

## Pase 35 (2026-12-07) — la vertical de la etiqueta de producto **no es una plataforma de energía: es un PIM**, y los dos PIM incumbentes son 3.895 ★ propietario-por-omisión y 1.053 ★ sin licencia localizable; y la **decimoséptima** confirmación de que no hay ERP de utility abierto

> Medido por bytes sobre la rama por defecto real, no inferido del campo `license` de la API.

**La pregunta correcta de este plano no es «¿qué plataforma energética gestiona etiquetas?».** La
etiqueta energética de un producto es un **problema de datos de producto**: un atributo obligatorio,
por modelo, con ficha asociada, versionado, traducido a 24 lenguas y publicado en un catálogo de
comercio. El sistema incumbente de eso no es un EMS ni un CIS: es un **PIM** (*Product Information
Management*). Por eso la vertical de este plano cae **fuera** del inventario energético de esta KB,
y por eso ninguna de las 16 pasadas anteriores la había mirado.

### Los dos candidatos, y los dos fallan — cada uno de una forma distinta

| Candidato | ★ | Forks | Lo que dice la **API** | Lo que dicen los **bytes** | Veredicto |
|---|---|---|---|---|---|
| [pimcore/pimcore](https://github.com/pimcore/pimcore) | **3.895** | 1.509 | `NOASSERTION` | 🔴 **POCL — *Pimcore Open Core License Agreement*** (`LICENSE.md`, **24.927 B** `dd801206d504`, rama `2026.x`, *«Last Update: June 2025»*) | **No es open source.** No tomable |
| [akeneo/pim-community-dev](https://github.com/akeneo/pim-community-dev) | 1.053 | 537 | `NOASSERTION` | ⚠️ **Ningún fichero de licencia en `main`** — 7 rutas sondeadas (`LICENSE`, `LICENSE.md`, `LICENCE`, `COPYING`, `OSL-3.0.txt`, `LICENSE.OSL3`, `src/LICENSE`), todas **404**; el `README.md` existe (200) y **no contiene una línea de licencia** | **Licencia NO MEDIDA.** No proponible sin resolución legal |

### 🔴🔴 POCL es la forma más grave del defecto de licencia que esta KB ha registrado, y hay que leer el motivo textual

El acuerdo de Pimcore no es un copyleft fuerte ni una BUSL con fecha de conversión. Dice, en sus
propios considerandos y **citado literalmente**:

> *«(a) Software for which the source code is publicly available but which is not licensed out as
> open source software is "**Open Core Software**" and (b) Software for which the source code is not
> publicly available is "**Proprietary Software**", both covered by this Agreement.»*

> *«the exact products that are available under this Agreement are defined in the additional
> contractual documents or by inclusion of, or referral to, this Agreement within the source code or
> within the source code repositories; **if not provided for otherwise, a software element is
> Proprietary Software**.»*

⇒ **El estado por omisión de cualquier fichero no marcado es PROPIETARIO.** Eso invierte el supuesto
con el que trabaja cualquier auditoría de licencias, incluida la de esta KB: lo normal es que un
repositorio tenga una licencia de tronco y que las excepciones estén marcadas; aquí **no hay tronco,
y lo no marcado es lo cerrado**. Un escáner que lea `LICENSE.md` y vea *«available under the terms
of»* lo registrará como licenciado. **La determinación es POR FICHERO y hay que hacerla antes de
escribir una línea.** Es peor que la BUSL-1.1 que el pase 28 encontró en `u9n/dlms-cosem`: la BUSL
al menos convierte a Apache en una fecha, y declara su alcance.

### Qué sí se puede montar, y es la lectura útil del pase

**El gradiente de licencia de este plano corre por CAPA FUNCIONAL, no por región** — tercera
confirmación independiente de `T128`:

| Capa | Repos reales | Licenciados de forma usable | Tasa |
|---|---|---|---|
| **Acceso a la API / datos** | 7 | 6 MIT (uno con concedente sin rellenar) | **86 %** |
| **Datos abiertos derivados** | 3 | 2 CC-BY-4.0 | 67 % |
| **Vigilancia de lo declarado** | 5 | 4 MIT | 80 % |
| **Comercio / catálogo / PIM** | 3 (`labelfill`, Pimcore, Akeneo) | **0** | **0 %** |

⇒ **La recomendación de arquitectura es dejar el PIM donde está.** No se customiza Pimcore ni
Akeneo: se construye un **servicio de atributo de etiqueta** al lado, que lee EPREL por su API con
un cliente MIT, genera la etiqueta SVG con `marcmarine/energy-label` (MIT, 5 ★) y **expone el
resultado al PIM o al comercio por su propia interfaz**. El PIM pasa a ser consumidor, no sustrato,
y su licencia deja de ser un problema del proyecto.

### Decimoséptima confirmación de que no hay ERP de utility abierto

No se buscó esta vez en el vocabulario de utilities, y por eso la confirmación es **indirecta y se
declara como tal**: el inventario de este plano no produjo ninguna plataforma de gestión comercial
de energía nueva. La afirmación de las 16 pasadas anteriores se mantiene **sin medición nueva en
este pase** — se registra para no romper la serie, no como hallazgo.

## Pase 36 (2026-12-07) — la vertical del acceso al dato de consumo **no es una plataforma ni un registro: es un BRÓKER DE CONSENTIMIENTO**, y el incumbente es un vendedor cerrado de EE. UU.; y la **decimoctava** confirmación de que no hay ERP de utility abierto

> Pregunta de la sección: ¿qué sistema **ya existe** y se puede customizar con una capa agéntica
> encima, como Odoo en ERP u OpenMRS en salud?

### Qué clase de sistema es este plano

No es un ERP, ni un registro público (pase 35), ni un libro mayor de obligación (pase 33), ni una
cadena de custodia (pase 34). Es un **bróker de consentimiento**: un sistema cuyo objeto de dominio
central **no es el dato sino el PERMISO** sobre el dato, con ciclo de vida propio —otorgado,
acotado en alcance, acotado en plazo, revocable, auditable— y cuya función es traducir un permiso
en acceso y la retirada de un permiso en **cese de acceso**.

★★ **Esta KB no había encontrado antes una vertical cuyo agregado raíz sea un permiso.** Y explica
el censo: `permission administrator energy` → **0**. **No hay ni una implementación abierta de la
clase de sistema que este plano requiere, en ninguna región.**

### Los incumbentes, y están cerrados

| Sistema | Qué es | Licencia | Nota |
|---|---|---|---|
| **UtilityAPI** | bróker comercial de acceso a datos de utility en EE. UU.; opera el CMD de utilities como Consumers Energy | **propietario** | `utilityapi in:name,description` → **38** repos, **todos clientes de terceros**, ninguno el servicio |
| **Glowmarkt / Hildebrand** | acceso a datos de contadores SMETS2 británicos vía API | **propietario** (API) | cliente abierto: `AeroXuk/GlowmarktApi`, 4 ★, MIT |
| **Green Button Alliance (OpenESPI)** | implementación de **referencia** del estándar | 🟢 **Apache-2.0** | 🔴 **3 de 4 repos núcleo archivados el 2025-07-01**; el sucesor tiene 4 ★ |
| **ConsumerDataRight (Commonwealth of Australia)** | *mock data holder* energético del CDR | 🟢 **MIT** | 🔴 **archivado 2023-11-29** (sus hermanos de banca, vivos) |

⇒ **Los dos únicos sistemas de referencia con licencia permisiva del plano están archivados, y los
dos que están vivos son propietarios.** Es la peor combinación que esta KB ha registrado en una
vertical: **lo abierto está muerto y lo vivo está cerrado.**

### La vertical adyacente que SÍ está viva, y hay que decir qué es y qué no es

El ecosistema del **bypass** (446 repos `dsmr`, 207 `P1 smart meter`) está construido sobre
**plataformas de automatización doméstica** —Home Assistant, ESPHome, Domoticz, MQTT— que **sí**
cumplen el criterio de esta sección: son plataformas reales, extensibles y con capa agéntica
disponible (`discostu105/lox`, 41 ★, **Apache-2.0**, servidor MCP para controlador doméstico, push
de **hoy**).

🔴 **Pero NO son la vertical de este plano y confundirlas sería un error de alcance.** Home Assistant
gobierna **un domicilio con un residente que consiente operativamente**. El deber regulatorio
gobierna **una cartera de titulares con permisos revocables y rastro de auditoría**. Lo primero no
escala a lo segundo: no hay modelo de permiso, no hay revocación institucional, no hay no
discriminación entre terceros elegibles, y no hay registro de quién accedió a qué y bajo qué
consentimiento.

⇒ 🟢 **Lectura de compra: tomar del bypass los PARSERS (el formato) y construir el bróker de
consentimiento encima; NO tomar la plataforma doméstica como base de un producto institucional.**

### Decimoctava confirmación: **no hay ERP de utility open source**

Rastreado otra vez en este pase por la vía del CRM/ERP y del dato de cliente:
`opentaps` **abandonó el ERP en agosto de 2019** y pivotó a aplicaciones sobre datos energéticos
(apoyadas en VOLTTRON); **Apache OFBiz** es el framework ASF más cercano (ERP + CRM + SCM + CMMS/EAM
en Java) pero **sin especialización de utility**; **SuiteCRM** se comercializa al sector energético
sin ser vertical; **Dolibarr** es PyME genérico; `Util IT CRM-ERP` es **GPLv2**, no permisivo.
⇒ **Decimoctava confirmación consecutiva.** El dato de consumo del cliente final **no tiene sistema
de registro abierto**, y por eso el bróker de consentimiento no tiene dónde apoyarse.

## 🧮 Pase 37 (2026-12-08) — la vertical del deber declarativo **no es una plataforma: es un REGISTRO PÚBLICO AL QUE SE LE ENVÍA, y el incumbente es la propia Comisión Europea**; y la **decimonovena** confirmación de que no hay ERP de utility abierto

> Medido en el modelo de datos sobre el fichero crudo, no inferido de la descripción.

### Qué clase de sistema es este plano

Los tres pases anteriores buscaron un vertical y encontraron un **bróker** (36), un **registro**
(35) y un **motor de cómputo** (33). Este plano es el cuarto tipo y es el más incómodo de vender:
**el sistema de destino no es del cliente ni del proveedor — es del REGULADOR.** El obligado no
compra una plataforma: **rellena y envía**, y luego recibe una calificación que no controla.

| Capa | Quién la posee | ¿Hay vertical abierto? |
|---|---|---|
| El registro de destino | **la Comisión Europea** (base de datos europea de centros de datos) | ❌ no es software que se instale |
| El esquema de lo que se envía | el Reglamento (UE) 2024/1364 | 🔴 **`"ISO 30134"` = 0 repos; `"EN 50600"` = 1** |
| El cálculo del indicador | el obligado | ⚠️ 11 repos, techo 4 ★, 8 sin licencia |
| El dato de origen del numerador | *facilities* / BMS | 🔴 líder de 372 ★ **sin fichero de licencia** |
| El dato de origen del denominador | TI / plataforma | 🟢 **4.728 ★, permisivo 5 de 5** |

⇒ **La vertical vendible no es «una plataforma de PUE»: es el EXPEDIENTE — el paquete que hace
defendible un número ante un regulador que luego lo publica como una letra de la A a la G.**

### El incumbente del activo, y su límite es una DIMENSIÓN

[`netbox-community/netbox`](https://github.com/netbox-community/netbox) — **Apache-2.0**,
**22.050 ★**, 3.223 forks, push **hoy**. Es el *source of truth* de infraestructura más grande que
existe y es permisivo. **Qué modela realmente, leído en `netbox/dcim/models/power.py` (6.261 B):**

| Concepto | Está en el modelo | Qué es realmente |
|---|---|---|
| `PowerPanel`, `PowerFeed` | ✅ | topología de alimentación: panel → toma → rack |
| `voltage`, `amperage`, `phase` | ✅ | **placa de características**, no lectura |
| `max_utilization` | ✅ | `help_text`: *«Maximum permissible draw (percentage)»* — un **permiso** |
| `available_power` | ✅ (`editable=False`) | **derivado** de los anteriores |
| `kwh` | 🔴 **0 ocurrencias** | — |
| `energy` | 🔴 **0 ocurrencias** | — |
| `consumption` | 🔴 **0 ocurrencias** | — |
| metrología (`metered`, `meter_`) | 🔴 **0 reales** | los 4 aciertos son subcadenas de `diameter` |
| refrigeración (`max_flow`, `cooling_intake`) | ✅ | **topología** de refrigeración — relevante a `WUE` pero **sin volumen** |

⇒ ***!!! **MODELA VATIOS PERMISIBLES; EL DEBER PIDE KILOVATIOS-HORA MEDIDOS. NO ES UN *CONNECTOR*
QUE FALTA, ES UNA MAGNITUD QUE FALTA.** Y el mismo patrón se repite en el agua: hay tubería y
diámetro, no hay litros.*** !!!*** 🟢 Lo bueno: **no hay que sustituirlo.** El activo y su jerarquía
eléctrica ya están modelados, permisivamente y con comunidad de 22 k ⇒ la pieza a construir es la
**serie temporal al lado**, atada al `PowerFeed` como clave (`Receta 134`).

### La categoría adyacente que hay que decir qué es y qué no es

| Candidato | Licencia **en bytes** | Qué es | Qué NO es |
|---|---|---|---|
| [opendcim/openDCIM](https://github.com/opendcim/openDCIM) | 🔴 **ningún fichero** (27 rutas 404, control `master/README.md`=200); descripción dice «GPL v3» | Inventario de sala y rack, 372 ★ | **No es tomable**: la concesión vive en un metadato editable |
| [danbyte-net/danbyte](https://github.com/danbyte-net/danbyte) | **Apache-2.0** (11.358 B `cfc7749b96f6`) | IPAM/DCIM permisivo, push de ayer, 36 ★ | No modela energía medida |
| [floooh/dcimgui](https://github.com/floooh/dcimgui) | **MIT** | 🔴 **Dear ImGui** — aparece en todo censo de `DCIM` | **Nada que ver con centros de datos** |

### Decimonovena confirmación: **no hay ERP de utility open source**

El pase 36 dejó la decimoctava. Este pase la confirma **desde el otro lado del mostrador y sin
buscarla**: el obligado de este plano **no es una utility, es el centro de datos**, y aun así el
sistema que necesitaría —un expediente de cumplimiento con trazabilidad de medición— **no existe
abierto en ninguna de las cuatro regiones**. ⇒ **El hueco no es del sector eléctrico: es del
CUMPLIMIENTO MEDIDO como categoría de software.** `"data center infrastructure management"` **40**
repos en el mundo, contra **22.050 ★** en el *source of truth* del activo: **la industria modeló el
activo y no modeló su prueba.**

## ⏱ Pase 38 (2026-12-08) — la vertical del *ride-through* **no es una plataforma, ni un registro, ni un libro mayor, ni un bróker: es un FICHERO DE MODELO que el obligado entrega a su operador de red**; y la **vigésima** confirmación de que no hay ERP de utility abierto

**Plano:** el comportamiento eléctrico de la gran carga ante un hueco de tensión. **Puerta 17.**

### Qué es el sistema de este plano, visto desde el cliente

En los seis pases anteriores la vertical era un documento (certificado, etiqueta, declaración) o un
canal (bróker de consentimiento). **Aquí el entregable regulado no es un documento legible: es un
MODELO EJECUTABLE.** Lo que el operador de red exige de la gran carga es el **conjunto de ajustes de
protección y la caracterización dinámica** de la instalación, en el formato del simulador del propio
operador, para meterlo en su estudio de interconexión. ⇒ ***!!! **EL ENTREGABLE DE CUMPLIMIENTO ES
UN FICHERO DE MODELO DE UN SIMULADOR PROPIETARIO, Y POR ESO NO HAY —NI PUEDE HABER— UNA
«PLATAFORMA» DE ESTE PLANO: el formato lo fija el operador, no el mercado. El trabajo vendible no
es construir un sistema, es PRODUCIR Y DEFENDER ESE FICHERO.*** !!!*** Y encaja con el censo: el
deber tiene **1** repo y los simuladores que leen esos ficheros tienen cientos.

### Las plataformas que el cliente YA CORRE y que tocan este plano: **5 filas reales**

| Plataforma | Repo | Licencia **medida** | ★ | Qué es | Veredicto para este plano |
|---|---|---|---|---|---|
| **ThingsBoard** | [thingsboard/thingsboard](https://github.com/thingsboard/thingsboard) | 🔴🔴 **Business Source License 1.1** (6.844 B `9baf8f3e02ba`); la API dice `NOASSERTION` | **22.761** | Plataforma IoT: telemetría de activo | ⛔ **NO desplegable como sustrato multi-cliente sin licencia comercial.** `Change Date` = cuatro años; `Additional Use Grant` = **una sola instalación** y uso no competidor |
| **OpenEMS** | [OpenEMS/openems](https://github.com/OpenEMS/openems) | 🔴 **AGPL-3.0** (etiqueta; **sin fichero en 8 rutas raíz probadas**, control `README`→200) | 1.657 | Gestión energética: baterías, inversores, microrredes, tarifa dinámica | ⚠️ **Técnicamente el más cercano al control local de la carga, y la licencia más restrictiva del plano**: AGPL sobre un servicio obliga a publicar el servicio |
| **MicroPowerManager** | [EnAccess/micropowermanager](https://github.com/EnAccess/micropowermanager) | 🟢 **MIT** (1.076 B `220c78efbfee`) | 32 | Lo más parecido a un **ERP+CRM de utility** abierto: cliente, pago, dispositivo, *ticketing* | 🟢 **Usable y permisivo, pero es para mini-red y off-grid**: no tiene nada del dominio de milisegundos |
| **Odoo** | [odoo/odoo](https://github.com/odoo/odoo) | `NOASSERTION` (no leída en este pase) | **56.375** | ERP genérico | ❌ Fuera de dominio; se cita porque es el ERP de referencia de esta flota |
| **iDempiere** | [idempiere/idempiere](https://github.com/idempiere/idempiere) | `NOASSERTION` (no leída en este pase) | 683 | ERP+CRM+SCM genérico | ❌ Fuera de dominio; requeriría toda la verticalización |

### Vigésima confirmación: **no hay ERP de utility open source**

El pase 37 dejó la decimonovena. Este pase la confirma **desde el ángulo más desfavorable posible
para la tesis contraria**: aquí el obligado **no es una utility** (es el centro de datos) y el
sistema que necesita **no es administrativo** (es un modelo de simulación), y **aun así no existe
abierto**. 🟢 **Y aparece por primera vez en veinte pases un candidato honesto a ERP+CRM de utility
—`EnAccess/micropowermanager`, MIT, 32 ★, push del propio día— con su limitación dicha: está escrito
para operadores de mini-red, no para una distribuidora.** 📌 **Es la primera vez que esta serie
puede nombrar un artefacto en vez de un hueco, y conviene registrarlo sin exagerarlo: 32 ★ no es un
incumbente.**

🔴 **El dato de categoría del pase:** la pieza más estrellada de toda la vertical (**22.761 ★**) es
la que **no se puede usar**, y su etiqueta en la API (`NOASSERTION`) es exactamente la que un
filtro automático interpreta como «descuido del autor». **La BSL no es un descuido: es una decisión
comercial con fecha.** ⇒ **En este plano, el riesgo de licencia no está en los repos pequeños y
raros: está en el más grande y más obvio.**

⚠️ **Límites declarados:** de Odoo e iDempiere **no leí el fichero de licencia en este pase** (su
`NOASSERTION` queda sin resolver aquí); de OpenEMS afirmo **ausencia en 8 rutas de la raíz de
`HEAD`**, no ausencia en el repositorio; y **no desplegué ni ejecuté ninguna de las cinco
plataformas**.

## ⚖️ Pase 39 (2026-12-08) — la vertical de la metrología legal **no es una plataforma, ni un registro, ni un libro mayor, ni un bróker, ni un fichero de modelo: es un CERTIFICADO DE APROBACIÓN DE MODELO que custodia un ORGANISMO NOTIFICADO**; y la **vigesimoprimera** confirmación de que no hay ERP de utility abierto

**Qué es la vertical de este plano.** El artefacto que cierra el deber no es software ni un envío a
un registro: es un **certificado de aprobación de modelo** emitido por un organismo notificado
(EMEA), por un laboratorio acreditado (NA), por el **Legal Metrology Department** (India) o por la
**Dimel/INMETRO** (Brasil), y una **declaración sobre el software** que acompaña al instrumento.
⇒ ***!!! **ES LA PRIMERA VERTICAL DE ESTA KB CUYO INCUMBENTE NO ES UN PRODUCTO NI UNA AGENCIA QUE
PUBLICA, SINO UN TERCERO ACREDITADO QUE GUARDA UN PAPEL Y NO PUBLICA NADA. No hay plataforma que
customizar porque no hay plataforma: hay un expediente, un laboratorio y un sello.*** !!!

**Lo que eso cambia en la conversación comercial.** En las veinte verticales anteriores había
siempre un incumbente señalable —un PIM, un registro de estado, un bróker de consentimiento, la
propia Comisión Europea—. Aquí **el incumbente es un servicio profesional**, no un sistema, y por
eso el hueco de software no está *dentro* de la vertical sino **alrededor**: en el expediente que el
fabricante tiene que armar y mantener versión a versión de su firmware.

| Plataforma | Repo | Licencia (medida) | ★ | Push | Encaje real con este plano |
|---|---|---|---|---|---|
| **Odoo** | [odoo/odoo](https://github.com/odoo/odoo) | ⚠️ `NOASSERTION` (**sigue sin resolver**, ver abajo) | **56.380** | 2026-12-08 | ERP generalista. **Sin módulo de metrología legal ni de aprobación de modelo.** Serviría de soporte documental, no de cumplimiento |
| **iDempiere** | [idempiere/idempiere](https://github.com/idempiere/idempiere) | ⚠️ `NOASSERTION` (**sigue sin resolver**) | 683 | 2026-12-08 | ERP de comunidad. Igual: nada del plano |
| **MicroPowerManager** | [EnAccess/micropowermanager](https://github.com/EnAccess/micropowermanager) | 🟢 **MIT** | 32 | 2026-12-08 | Gestión de clientes, tarifas y **dispositivos** de mini-red. **Lo más cercano a un CRM de utility abierto que tiene esta KB**, y no cubre metrología legal |
| **OpenEMS** | [OpenEMS/openems](https://github.com/OpenEMS/openems) | 🟡 **AGPL-3.0** | **1.657** | 2026-12-08 | Gestión de energía. No es metrología legal y su copyleft es de red |
| **volkszaehler** | [volkszaehler/volkszaehler.org](https://github.com/volkszaehler/volkszaehler.org) | 🟡 **GPL-3.0** | 234 | 2026-11-22 | Registro de lecturas de contador. **Mide, pero no acredita**: no produce medida legalmente válida |
| **Chargy** | [OpenChargingCloud/ChargyDesktopApp](https://github.com/OpenChargingCloud/ChargyDesktopApp) | 🟡 **AGPL-3.0** | 11 | 2026-12-05 | 🥇 **La única pieza de esta tabla que SÍ es un artefacto de cumplimiento certificado**, y sólo para recarga de VE en Alemania |

⇒ **Vigesimoprimera confirmación consecutiva: no existe un ERP/CRM de utility abierto.** Y este pase
añade un matiz que las veinte anteriores no podían dar: **aquí no sólo falta el ERP, falta la
CATEGORÍA.** No hay ninguna plataforma abierta —ni buena ni mala ni abandonada— cuyo objeto sea
**gestionar el ciclo de vida de la aprobación de modelo y la verificación de un parque de
contadores**. `WELMEC` **0** repos, `"smart meter" "type approval"` **0** repos.

### 🥇 El hueco de vertical, dicho en una frase vendible

**El parque de contadores de una distribuidora es un inventario de instrumentos legalmente
aprobados, con fecha de caducidad de verificación por categoría, y nadie lo gestiona con software
abierto.** La India acaba de poner **períodos de reverificación en servicio** por escrito (Parte
XIV, ver `intel/market.md` · APAC); Brasil acaba de mover la **verificación inicial** a una
declaración del propio fabricante (Portaria 657/2025, ver LATAM). **Las dos reformas crean trabajo de
expediente, en direcciones opuestas, sobre el mismo inventario.** Eso es la `Receta 145`.

⚠️ **Deuda heredada que NO pagué:** el `NOASSERTION` de **Odoo** (56.380★) y de **iDempiere** lo
nominó el pase 38 (nominación 4) y **sigue abierto**: no leí sus ficheros de licencia en este pase.
Lo re-nomino abajo con la ruta exacta, porque ya son dos pases pendiente y uno de los dos es el
repositorio más estrellado de toda esta KB.

## 🔋 Pase 40 (2026-12-08) — la vertical del pasaporte de batería **no es una plataforma, ni un registro, ni un libro mayor, ni un bróker, ni un fichero de modelo, ni un certificado de aprobación: es un OPERADOR DE ESPACIO DE DATOS CON MERCADO DE APLICACIONES CERTIFICADAS**; y la **vigesimosegunda** confirmación de que no hay ERP de utility abierto

### La especie de esta vertical, y por qué importa que sea nueva

Las seis verticales anteriores de esta KB se resolvieron en seis especies distintas. **La séptima es
un intermediario de dos lados**: una **sociedad operadora** que corre la gobernanza del espacio de
datos (identidad, credenciales, catálogo, política de acceso) y, encima, un **mercado de
aplicaciones certificadas** que los obligados compran en vez de construir.

| Pase | Plano | Especie de la vertical |
|---|---|---|
| 34 | Certificación de combustible | Cadena de custodia con báscula |
| 35 | Etiqueta de producto | PIM |
| 36 | Acceso al dato de consumo | Bróker de consentimiento |
| 37 | Deber declarativo del centro de datos | Registro público al que se ENVÍA |
| 38 | *Ride-through* de la gran carga | Fichero de modelo entregado al operador de red |
| 39 | Metrología legal del contador | Certificado de aprobación de modelo en organismo notificado |
| **40** | **Pasaporte digital de la batería** | 🆕 **Operador de espacio de datos + mercado de apps certificadas** |

📌 **Consecuencia de encargo, y es distinta de las seis anteriores:** en las seis verticales previas
el cliente necesitaba **producir un artefacto** y entregarlo. **Aquí el cliente necesita ESTAR DENTRO
de una federación**: credenciales de miembro, un conector desplegado y un modelo semántico registrado.
**Eso no se construye desde cero: se ADHIERE.** ⇒ el trabajo vendible no es «hacemos tu pasaporte»,
es **integración + el submodelo que el mercado NO vende** (el cómputo del Anexo VII, ver
`compose/patterns.md`, `Receta 148`).

### Los incumbentes de la vertical

⚠️⚠️ **TODA esta tabla es de fuentes SECUNDARIAS (blogs de comparación, muchos de ellos de los
propios proveedores). No verifiqué ni una sola certificación, ni un despliegue, ni una cartera de
clientes. Está aquí como MAPA DE COMPETENCIA, no como hecho.**

| Proveedor | Qué es | Señal citada | Modelo |
|---|---|---|---|
| **Cofinity-X** | 🥇 **La sociedad OPERADORA del espacio de datos Catena-X** + su mercado | Dice tener ya «varias aplicaciones certificadas» de pasaporte de batería en su mercado | Operador / mercado |
| **Circulor** (producto *PROVE*) | Trazabilidad de cadena de suministro | El pasaporte del **Volvo EX90**, descrito por la propia empresa como el primero a escala completa; cita Volvo, Lucid, Aston Martin, Ford Otosan | Cerrado, SaaS |
| **Siemens** (*Battery Passport*) | SaaS en Siemens Xcelerator | **Construido sobre AAS y Catena-X** — la misma pila cuyo sustrato abierto medí en `repos/foundations.md` | Cerrado, SaaS, precio por tramos |
| **Spherity** (*VERA*) | DPP con **credenciales verificables** | Credenciales verificables + Catena-X | Cerrado |
| **Minespider** | Identidad de producto y **procedencia de materia prima** | Alcance deliberadamente estrecho: no es una suite de pasaporte | Cerrado |
| **Circularise · SAP · BASF (*Path.Era*, en Cofinity-X) · Narravero · Batteriepasswerk** | Aparecen en listas de 2026 | — | Cerrado |

🥇 **El dato de estandarización que más vale de este bloque, y es secundario:** un informe de mercado
afirma que **IDTA, Catena-X y Battery Pass publicaron en marzo de 2026 un modelo de pasaporte digital
de batería basado en AAS con SIETE SUBMODELOS.** ⚠️ **No lo verifiqué y no localicé el artefacto.**
🔵 **Si es cierto, encaja exactamente con lo que sí medí**: los siete repos `admin-shell-io/aas-specs-*`
en CC-BY-4.0 y la pila Tractus-X en Apache-2.0. **Es la nominación de lectura más barata del pase.**

### 🟢 Lo que esta vertical SÍ tiene de abierto, y es más de lo que esta KB está acostumbrada

A diferencia de las verticales de los pases 34-39 —donde el incumbente era cerrado y no había
sustrato abierto equivalente— **aquí el sustrato del operador ES abierto y está vivo**:
`eclipse-tractusx/tractusx-edc` (Apache-2.0, 96 ★ / **113 forks**),
`eclipse-tractusx/industry-core-hub` (Apache-2.0, 26 ★ / **37 forks**, empujado ayer),
`eclipse-tractusx/sldt-digital-twin-registry` (Apache-2.0, 19 ★ / **42 forks**).
**Lo que es cerrado no es el software: es la MEMBRESÍA.** Cofinity-X no vende el conector —el conector
es Apache-2.0— vende la **identidad federada y la certificación**.
⇒ ***!!! **§192 — EN UNA VERTICAL DE ESPACIO DE DATOS, EL LOCK-IN NO ESTÁ EN EL CÓDIGO SINO EN LA
GOBERNANZA. Medir la licencia del sustrato NO dice nada sobre la dependencia del cliente: hay que
preguntar quién emite las credenciales. Es la primera vertical de esta KB cuyo sustrato es
íntegramente permisivo Y cuyo incumbente es, igualmente, inevitable.*** !!!
📌 **Para una propuesta: esto es BUENO para Globant.** Si el carril es Apache-2.0 y el lock-in es la
membresía, entonces **el trabajo de integración es defendible y repetible por cliente**, y no hay un
proveedor de software al que haya que desplazar — hay un operador con el que hay que interoperar.

### 🔴 La vigesimosegunda confirmación: no hay ERP de utility abierto

Repetí la comprobación. **Nada ha cambiado.** Lo más cercano a un ERP abierto con módulo energético
sigue siendo el conjunto genérico (**Odoo**, **ERPNext**, **Apache OFBiz**) sin dominio eléctrico, y
el único proyecto que se acercó —**opentaps**— **abandonó el ERP para irse a *smart energy* en agosto
de 2019** y no ha vuelto. **Vigesimosegunda confirmación consecutiva.** 📌 **Dejo de tratarlo como
hallazgo: a 22 confirmaciones es una PROPIEDAD ESTRUCTURAL del sector, y la línea correcta en una
propuesta es «no existe y no va a existir; el ERP se queda cerrado y la capa de dominio se construye
al lado».**

### 🔴 Lo que NO medí de esta vertical

1. ⛔ **No entré en el mercado de Cofinity-X ni en ninguna consola de proveedor.** Cero
   verificaciones de certificación.
2. ⛔ **No hay precio real de ninguna fila.** «Por tramos de tamaño de empresa, a presupuesto» es lo
   que dice un blog.
3. ⛔ **No hay vertical NO EUROPEA en esta tabla.** El mercado del pasaporte de batería que localicé
   es íntegramente europeo, lo que es coherente con que el deber lo sea — **pero no busqué
   proveedores chinos, coreanos, japoneses ni indios, y su ausencia aquí no es evidencia de nada.**
4. ⚠️ **El modelo de los siete submodelos AAS de marzo de 2026 es la pieza que, si existe, cambia el
   dimensionado del encargo. Está SIN LOCALIZAR.**

## 🛡️ Pase 41 (2026-12-08) — la vertical del deber sobre la capa agéntica **no es una plataforma, ni un registro, ni un libro mayor, ni un bróker, ni un fichero de modelo, ni un certificado de aprobación, ni un operador de espacio de datos: es una FRONTERA DE AUTORIDAD DENTRO DE LA SALA DE CONTROL**; y la **vigesimotercera** confirmación de que no hay ERP de utility abierto

**La serie de este fichero, que ya es el activo más útil que tiene:** pase 36 → bróker de
consentimiento · pase 37 → registro público al que se envía · pase 38 → fichero de modelo que se
entrega al operador de red · pase 39 → certificado de aprobación custodiado por un organismo notificado
· pase 40 → operador de espacio de datos con mercado de aplicaciones certificadas · **pase 41 → una
FRONTERA DE AUTORIDAD: el registro de qué recomendó el agente, qué autorizó la persona y qué hizo el
sistema.**

🥇🥇🥇 **El artefacto de cumplimiento de este plano no es un fichero ni un hecho físico: es una
DECISIÓN CON TRAZA.** El automotive-p1078 estableció el **§174** (preguntar si el artefacto de
cumplimiento es un fichero o un hecho físico, porque de eso depende si habrá tier abierto).
***!!! §192 — HAY UNA TERCERA CATEGORÍA, Y ES LA DE ESTE PLANO: EL ARTEFACTO DE CUMPLIMIENTO ES UN
REGISTRO DE AUTORIDAD. No es un fichero que se entrega ni un hecho que se comprueba: es la prueba de
que una PERSONA autorizó lo que la máquina propuso. Y tiene una propiedad comercial propia: no se
puede comprar hecho, porque depende del organigrama del cliente, de sus procedimientos de operación y
de su matriz de delegación. ⇒ En deberes-fichero el trabajo es INTEGRACIÓN; en deberes-hecho-físico es
CONSTRUCCIÓN; en deberes-registro-de-autoridad es CONSULTORÍA DE PROCESO con un artefacto de software
pequeño colgando. Es el que peor se cotiza por hora de ingeniería y el que mejor se cotiza por
riesgo evitado. !!!***

### El incumbente, y está cerrado por los dos lados

**No hay vertical abierta que ocupe esta frontera.** Quien la ocupa hoy es la combinación de:

| Capa | Quién la ocupa | Abierto |
|---|---|---|
| Sala de control (dónde ocurre la decisión) | el **EMS / ADMS / SCADA** del fabricante | ❌ cerrado |
| Registro de riesgo de modelos y evidencia | la herramienta de **GRC** corporativa | ❌ cerrado |
| Nivel de autonomía por función | **nadie: no existe el campo** | — |

🔴 **La fila que importa es la tercera: el concepto que el deber exige —«en qué nivel de automatización
opera esta función y con qué evidencia»— NO TIENE CAMPO en ningún sistema, ni abierto ni cerrado.** Eso
es lo que hace que este plano sea vendible a pesar de no tener sustrato: **no se compite contra un
producto, se compite contra la ausencia de un concepto.**

### Los vendedores que esta KB ya conoce, y qué cambia aquí

Los nombres que aparecen una y otra vez en el mercado APAC de IA aplicada a *utilities* —**Siemens**,
**GE**, **Schneider Electric**, **ABB**, **Honeywell**, **IBM**, **Microsoft**, **Oracle**, **Enel**—
son **los dueños del EMS/ADMS**, es decir **los dueños del sitio donde ocurre la decisión**. ⚠️
**Secundario (informe de investigación de mercado).** 📌 **Consecuencia de encargo: la frontera de
autoridad se implementa SOBRE el producto del incumbente, no en su lugar. Cualquier propuesta que
suene a «reemplazamos tu EMS» muere en la primera reunión; la que funciona es «instrumentamos tu EMS
para que puedas demostrar quién autorizó qué».** 🔵 **`Power-Agent/PowerMCP` es exactamente el punto de
intercepción donde eso se puede hacer sin tocar el EMS.**

### Alianzas y movimientos del plano (todo secundario)

- **EMEA:** declaración de intenciones entre **catorce asociaciones industriales europeas**, con un
  **acuerdo modelo previsto para el segundo semestre de 2026**; y una alianza de *utilities* y empresas
  tecnológicas para descarbonizar los centros de datos de la UE. ⚠️ **Los miembros concretos no se
  identificaron en las fuentes.**
- **APAC:** **Honeywell + TCS** (febrero de 2026), operaciones autónomas con **India como primer
  mercado**. 🔵 **Es el movimiento más revelador del plano: se vende AUTONOMÍA donde el deber de
  gobernanza todavía no existe. El orden de llegada es producto primero, deber después.**
- **LATAM:** **Atlas Renewable Energy**, **ODATA**, **Voltron Technology** en el BRAVO Symposium 2026.

### 🔴 Vigesimotercera confirmación: no hay ERP de *utility* abierto

Lo volví a comprobar en este pase por la vía del prompt (`open source platform energy ERP CRM MIT
Apache`) y el resultado es el de siempre, con un matiz nuevo:

- **`opentaps`** —el único ERP/CRM que apuntó a energía— **pivotó a *smart energy* y abandonó el
  desarrollo ERP**; su `opentaps_seas` es **LGPL-3.0** y **no recibe push desde 2024-02-07**.
- **`Dolibarr`**, **`metasfresh`**, **`Odoo`**, **`ERPNext`** siguen siendo **ERP genéricos sin dominio
  eléctrico**, y los dos últimos arrastran el defecto de etiqueta de licencia que esta KB ya catalogó.
- **`VOLTTRON`** (Apache-2.0, del Pacific Northwest National Laboratory) **no es un ERP**: es una
  plataforma de datos de energía con MODBUS y BACnet. ⚠️ **Y su `slug` de Eclipse tiene 0 ★ — ver la
  trampa de identidad en `repos/foundations.md`.**
- La capa comercial de integración (**`energy.platform` de Cloudflight**) **no es open source** y se
  conecta a Odoo, Dynamics o SAP por REST.

📌 **Veintitrés pases diciendo lo mismo ya no es un hallazgo: es una característica del mercado. La
conclusión operativa no cambia — en energía no se parte de un ERP vertical, se parte de la plataforma
de dominio y el ERP se integra — y conviene decirlo en la primera reunión en vez de descubrirlo en la
tercera.**

## 🏭 Pase 42 (2026-12-08) — la vertical del deber de gestión energética **SÍ es una plataforma — la PRIMERA de toda la serie que lo es — y el bloqueo no es la ausencia, es una cláusula de 96 bytes que prohíbe quitarle el logo**

**La serie de este fichero, que ya es el activo más útil que tiene:** pase 36 → bróker de
consentimiento · pase 37 → registro público al que se envía · pase 38 → fichero de modelo que se
entrega al operador de red · pase 39 → certificado de aprobación custodiado por un organismo
notificado · pase 40 → operador de espacio de datos con mercado de aplicaciones certificadas ·
pase 41 → una frontera de autoridad dentro de la sala de control · **pase 42 → una PLATAFORMA DE
VERDAD, con 776 ★ y 282 forks, que NO SE PUEDE MARCAR BLANCA.**

🔵 **Por qué esto rompe la serie y hay que decirlo así en una propuesta.** Veintitrés pases de este
fichero concluyeron *«no existe ERP de utility abierto»*, y la vertical del plano terminaba siendo
siempre un artefacto que **no** era una plataforma. **Aquí la plataforma existe, está viva —push del
2026-12-08— y tiene comunidad real (282 forks, el segundo recuento de forks más alto que esta KB ha
medido en una pieza de dominio).** El bloqueo cambió de naturaleza: **ya no es «no hay nada que
forkear», es «hay algo que forkear y su licencia te prohíbe borrar su marca».**

### El incumbente, medido por bytes y no inferido de la descripción

**Candidato incumbente:** [`MyEMS/myems`](https://github.com/MyEMS/myems) — **776 ★, 282 forks**,
push **2026-12-08**. `LICENSE` de **1.158 B**: **MIT canónica** (el núcleo normaliza a la constante
de la flota, `1.020 B / fe2a9817987f`) **más 96 B de `ADDITIONAL CONDITIONS` que prohíben quitar o
modificar el logo y la información de copyright de MyEMS.** La API de GitHub reporta `NOASSERTION`
**y acierta**: el fichero **no** es MIT.

| Pregunta que decide el proyecto | Respuesta medida | Consecuencia |
|---|---|---|
| ¿Se puede desplegar y customizar? | **Sí** — el permiso MIT está íntegro | Es un punto de partida válido |
| ¿Se puede entregar con la marca del cliente? | **NO** sin acuerdo con el titular | **Mata el patrón «plataforma marca blanca»** |
| ¿Lo detecta un escáner SPDX? | **No**: da `NOASSERTION`, que la mayoría de los equipos trata como «hay que mirarlo» y luego se mira mal | El riesgo es de PROCESO, no de licencia |
| ¿Cubre el deber? | Parcialmente: da medición, línea base e informes; **no** da el expediente de auditoría ni el flujo de certificación | **El hueco vendible está encima, no debajo** |

⚠️ **Lo que NO medí y no debe afirmarse:** no desplegué MyEMS, no evalué su cobertura funcional
contra las cláusulas de ISO 50001 una por una, y no contacté al titular para saber si concede
excepciones de marca. **Las tres son tareas del pase 43.**

### 🥇 La otra mitad de la vertical: el regulador ya publicó SU lado, y eso cambia qué se construye

[`UKGovernmentBEIS/esos`](https://github.com/UKGovernmentBEIS/esos) (**Apache-2.0**, push
**2026-12-07**) es la aplicación por la que el obligado **notifica** el cumplimiento de ESOS. ⇒
**en el Reino Unido el extremo receptor del deber es software abierto y permisivo**, lo que
convierte el entregable del lado del cliente en un problema de **interoperabilidad contra un
contrato conocido**, no de adivinanza. 🟢 **Es la primera vez en esta KB que el REGULADOR y el
OBLIGADO pueden usar el mismo repositorio como especificación compartida.**

### ⚠️ La confusión de nombres que hay que evitar antes de proponer cualquier cosa

`OpenEMS/openems` tiene **1.657 ★ y 723 forks** —más que MyEMS en las dos cifras— y **no sirve para
este deber**. Es un EMS de **dispositivo/DER**: controla baterías, inversores y cargas locales. El
deber pide un **sistema de gestión ORGANIZATIVO** (usos significativos, línea base, indicadores,
plan de mejora, revisión por la dirección). 📌 **Las dos cosas se llaman «EMS» y no tienen nada que
ver. Un pase que ordene por estrellas y no lea la descripción propondrá OpenEMS para ISO 50001 y
entregará un controlador de baterías.** Y además `OpenEMS` es **AGPL-3.0**, lo que en la regla de
arquitectura de este fichero lo manda al contenedor aislado.

## 🏛️ Pase 43 (2026-12-09) — la vertical del deber de reporte mayorista **SÍ es una plataforma, y por primera vez en la serie es PERMISIVA, VIVA y no hay que pedirle permiso a nadie: un ETRM Apache-2.0 que se tocó hoy**

> **El sistema que contiene lo que hay que reportar es un ETRM** (*Energy Trading and Risk
> Management*): el libro de operaciones, las posiciones y los contratos. No es un ERP de utility
> —que esta KB lleva 23 pases confirmando que no existe— sino la categoría de al lado. Medido por
> bytes sobre el fichero, no inferido de la descripción.

**Candidato incumbente:** [`trustygenius/leanetrm`](https://github.com/trustygenius/leanetrm) —
**Apache-2.0 leída por bytes** (11.358 B · `cfc7749b96f6`), **19★ / 9 forks**, **push 2026-12-09
(hoy)**. ETRM open source para **electricidad, gas, GNL y crudo**. Su propio README declara abiertos
el *settlement* de futuros, el costeo de inventario, la valoración de crudo post-entrega y la
aceptación/pago de caja de PPA — **es un proyecto en construcción, y lo dice.**

| Candidato | Licencia **leída por bytes** | ★ / forks | Último push | Veredicto de arquitectura |
|---|---|---|---|---|
| [trustygenius/leanetrm](https://github.com/trustygenius/leanetrm) | **Apache-2.0** (11.358 B · `cfc7749b96f6`) | **19 / 9** | **2026-12-09** | 🟢 **La vertical.** Permisiva: **no necesita el contenedor aislado** de la regla de arquitectura de este repo |
| [OpenSourceRisk/Engine](https://github.com/OpenSourceRisk/Engine) | **BSD-style** (1.628 B · `cae7892665c0`, `license.txt` minúscula) · API: `NOASSERTION` | **844 / 325** | 2026-12-02 | 🟢 **La pata de riesgo que el ETRM no trae.** Permisiva y 44× más grande que la vertical |
| [badge/etrims](https://github.com/badge/etrims) | **MIT** (1.071 B · `d2e4d0764a77`) | 0 / 0 | **2019-10-23** | 🔴 Abandonado hace 7 años |
| [Anknoit/Enerra](https://github.com/Anknoit/Enerra) | 🔴 **sin fichero de licencia** (14 rutas, variantes de caja; `README`→200) | 0 / 0 | 2026-05-29 | 🔴 ETRM en Django **sin licencia**: intocable |
| [goreshv/ETRM-Master](https://github.com/goreshv/ETRM-Master) | 🔴 **sin fichero de licencia** (14 rutas) | 0 / 0 | 2026-11-07 | 🔴 Intocable, y sin descripción |

### 🥇🥇 Por qué este pase ROMPE la serie de las 23 confirmaciones, y por qué no la contradice

Veintitrés pases han confirmado que **no hay ERP de utility abierto**. Este pase no lo refuta: lo
**delimita**. ⇒ ***El hueco está en el ERP del negocio REGULADO (facturar al cliente final,
gestionar la red); la categoría del negocio MAYORISTA —el ETRM— SÍ tiene oferta abierta, permisiva
y viva.*** 📌 **Y es la primera vertical de toda la serie que no obliga al contenedor aislado:**
`leanetrm` es Apache-2.0 y `ORE` es BSD, así que la capa agéntica MIT puede vivir **en el mismo
proceso**. Compárese con el pase 42, cuya plataforma (`MyEMS`) estaba bloqueada por una cláusula de
96 bytes, y con el pase 28, cuyo incumbente (`navariltd/utility-billing`) es **AGPL-3.0**.

### 🔴 Lo que esta vertical NO resuelve, y hay que decirlo antes de proponerla

1. **`leanetrm` no reporta a nadie.** Es el libro de operaciones; **el deber es la presentación**, y
   el generador de `REMITTable1` **no está en ningún repo abierto medido en este pase**.
2. **19★ y 9 forks no son una plataforma de producción.** Es la vertical **correcta**, no una
   vertical **madura**. Cotizarla como Odoo sería deshonesto.
3. **En EMEA, aunque el ETRM sea perfecto, el fichero no se puede ENTREGAR** sin un RRM registrado
   por ACER. La vertical abierta llega hasta la puerta y se para ahí.
4. 🔴 **Censo re-corrido y negativo, por VIGESIMOCUARTA vez:** `energy ERP open source
   in:name,description` → **0**; `utility billing CIS open source in:name,description` → **0**.

## 🔌 Pase 44 (2026-12-10) — la vertical del deber de conectar **SÍ es una plataforma, y por tercera vez consecutiva lo es: un framework de modelado de ~2 GB con 128 ★ que ya trae el modelo de capacidad de acogida de serie** — pero la pieza reutilizable no es la plataforma, es el motor BSD-3 que lleva dentro

> Medido por bytes y por importación real, no inferido de la descripción.

**Candidato incumbente:** [`nreca-bts/omf`](https://github.com/nreca-bts/omf) — *Open Modeling
Framework* de **NRECA** (la asociación nacional de cooperativas eléctricas rurales de EE. UU.).
**128 ★**, **2.038.553 KB (~2 GB)**, push **2026-12-10** (hoy). 🔴 **Licencia: la API dice
`GPL-2.0` y NO se pudo leer por bytes** — seis nombres de fichero probados, 404 los seis (`G44-3`).

**Por qué es la vertical del plano y no otra cosa:** no es un mapa ni un registro ni un bróker —
es una **plataforma de modelado de distribución con modelos enchufables**, y uno de sus modelos
**es** el deber:

| Pieza | Medida | Qué es realmente |
|---|---|---|
| `omf/models/hostingCapacity.py` | **HTTP 200, 26.918 B** | El modelo de capacidad de acogida de la plataforma. 🟢 **Control negativo en el mismo directorio: `hostingCapacityZZINVENTED.py` → 404** |
| `from omf.solvers import mohca_cl` | línea **17** | La plataforma **no implementa** el cálculo: **importa MoHCA** |
| menciones de `mohca` en ese fichero | **25** | No es una referencia de cortesía: es la integración |
| nombres de algoritmo | `sandia1` ×4, `iastate` ×2 | Los **dos** algoritmos que MoHCA declara en su README |

📌 **Y de ahí sale la decisión de arquitectura del plano, que es contraintuitiva: la vertical
incumbente NO es lo que hay que adoptar.** El valor reutilizable es
[`sandialabs/MoHCA`](https://github.com/sandialabs/MoHCA) —**BSD-3-Clause leída por bytes**
(1.670 B, `8b0d321c841d`)— que **OMF sólo envuelve**. MoHCA expone su propia CLI
(`mohca_cl algo_name in_file.csv out_file_name.csv`), así que **se puede invocar sin arrastrar los
~2 GB ni el copyleft de la plataforma.** La vertical sirve para **validar** contra una referencia
reconocida del sector; el producto se construye sobre el motor.

### Qué NO existe en esta vertical, medido

| Pieza que un cliente pedirá | Estado medido |
|---|---|
| Mapa de capacidad de acogida listo para desplegar | 🔴 **No existe usable.** `hosting capacity map` = **11** repos en todo GitHub; **4 de ellos tienen `0 KB` y están VACÍOS** (`ls-remote` rc=2, sin refs), y el único MIT con pinta de producto declara **dato sintético** |
| Implementación abierta de **Capacitypedia** (la vista paneuropea de ENTSO-E + EU DSO Entity) | 🔴 **`Capacitypedia` = 0 repos.** La Acción 6 del plan de redes no tiene código público |
| Gestor del expediente de solicitud de conexión (el *workflow* del obligado) | 🔴 **No existe.** `grid connection request` = 11, ninguno es un gestor de expediente |
| Dato real de solicitudes de conexión reutilizable en EMEA | 🔴 Existe el *scraper* (`ree-grid-tracker`, REE España, push 2026-12-09) y **no tiene licencia** |
| ERP de utility abierto | 🔴 **Sigue sin existir.** ⚠️ **La cuenta de confirmaciones NO avanza este pase y se queda en la vigesimotercera (pase 41)**, porque —igual que en los pases 42 y 43— la vertical de este plano **sí** es una plataforma. **No reasignes la vigesimocuarta hasta que un plano vuelva a no tener vertical.** |

🔵 **Tercer pase consecutivo con vertical real (42 fábrica, 43 ETRM, 44 framework de modelado), y es
un cambio de régimen de la serie, no una casualidad:** los tres planos recientes tocan al **cliente
industrial o al operador**, no al hogar ni al contador, y ahí el open source sí tiene plataformas.

## 🧪 Pase 45 (2026-12-11) — la vertical del deber de ENSAYAR **SÍ es una plataforma, y por cuarta vez consecutiva lo es porque el plano toca al OPERADOR y al FABRICANTE, no al hogar**

> Verificado el **2026-12-11**. Licencias **leídas por bytes**; vida por `git ls-remote --exit-code`.

**La vertical de este plano son dos plataformas reales y una tercera a medio camino**, y las tres
son del lado del obligado, no del consumidor:

| Plataforma | Licencia (bytes) | ★ / forks | Push | Qué es, en términos de producto |
|---|---|---|---|---|
| [bsgip/envoy](https://github.com/bsgip/envoy) | **MIT** (1.074 / 1.059 norm `aa671735a391`) | 29 / 26 | 2026-11-26 | **Servidor de utility IEEE 2030.5 / CSIP-AUS completo y desplegable.** Es el *OpenMRS* de esta puerta: el sistema que una distribuidora opera, customizable con una capa agéntica encima. Publicado por la **ANU**, que es también **el organismo a través del cual se certifica** |
| [bsgip/cactus-orchestrator](https://github.com/bsgip/cactus-orchestrator) + [cactus-runner](https://github.com/bsgip/cactus-runner) + [cactus-ui](https://github.com/bsgip/cactus-ui) | **MIT** (dos textos distintos, 1.059 y 1.057 norm) | 3 / 2 · 7 / 5 · 4 / 2 | 2026-12-07/08 | **Banco de ensayo de conformidad como servicio.** API de orquestación + ejecutor + interfaz: los tres componentes que hacen falta para ofrecer **pre-certificación** como producto facturable |
| [the78mole/grid-flow-oss](https://github.com/the78mole/grid-flow-oss) | **MIT** (1.078 / 1.073 norm `0414fc028f63`) | 0 / 0 | 2026-07-21 | ⚠️ **A medio camino, pero es la forma correcta.** Plataforma **BPMN** de orquestación del alta de conexión (VDE-AR-N 4105) con eID/Passkey y validación del armario de contador **por IA**, sobre SpiffWorkflow + FastAPI + Next.js. **52 KB y 0 ★: es un esqueleto, no un producto.** Se cita porque **nombra el proceso correcto** |

🥇🥇 **Lo que hace a esta vertical distinta de las 44 anteriores: el banco de ensayo del
certificador ES el producto.** En todas las puertas anteriores de esta KB, lo que se podía vender
era *ayudar al obligado a pasar* una puerta cuyo instrumento era privado. Aquí el instrumento es
**MIT y público**, y lo publica **quien certifica**. 📌 **Eso convierte la pre-certificación en un
servicio de márgenes reales: se corre la suite EXACTA del certificador antes de pagar la cola de
4–6 semanas**, y lo que se vende es la ingeniería de hacer pasar el aparato, no el acceso.

### Lo que un cliente pedirá en este plano, y el estado medido

| Pieza que un cliente pedirá | Estado medido |
|---|---|
| Banco de ensayo de conformidad CSIP-AUS listo para correr | 🟢 **Existe, es MIT y lo publica el certificador.** `cactus-*` + `envoy`, seis repos, los seis tocados en las últimas tres semanas |
| El procedimiento de ensayo como dato legible por máquina | 🟢 **Existe:** `cactus-test-definitions`, **YAML versionado y en PyPI**. Se puede diffear entre versiones de la norma |
| Banco de ensayo `IEEE 1547.1` / `UL 1741 SB` para North America | 🔴 **No existe usable.** El único `1547.1` está parado 15 meses y declara su licencia por referencia; el único `UL 1741` **no tiene licencia** y ensaya el suplemento **superado** (`SA`, no `SB`) |
| Implementación abierta de `EN 50549` | 🔴 **`"EN 50549"` = 0 repos en todo GitHub.** La norma europea de conformidad **no tiene código público ninguno** |
| Implementación del certificado de unidad (el artefacto que prueba el ensayo) | 🔴 **0 en las cuatro regiones.** Lo que sí existe es el **acceso al registro**: `the78mole/zerez-mcp` (MIT, 9 días de vida) |
| Gestor del expediente de certificación del fabricante | 🔴 **No existe.** Ni en APAC, donde el banco sí existe |
| ERP de utility abierto | 🔴 **Sigue sin existir.** ⚠️ **La cuenta de confirmaciones NO avanza este pase y se queda en la vigesimotercera (pase 41)**, porque —igual que en los pases 42, 43 y 44— la vertical de este plano **sí** es una plataforma. **No reasignes la vigesimocuarta hasta que un plano vuelva a no tener vertical.** |

🔵 **Cuarto pase consecutivo con vertical real (42 fábrica, 43 ETRM, 44 framework de modelado, 45
servidor de utility + banco de ensayo), y el régimen ya está confirmado, no es casualidad:** cuando
el plano toca al **operador, al fabricante o al cliente industrial**, el open source tiene
plataformas; cuando toca al **hogar o al contador**, tiene *notebooks* de 0 ★. **Esta es la variable
que predice si una vertical existe, y lleva cuatro pases acertando.**

## 🔄 Pase 46 (2026-12-11) — la vertical del deber de MANTENER la conformidad **NO es una plataforma, y rompe cuatro pases consecutivos de que sí lo era**

> El pase 45 abrió con «*por cuarta vez consecutiva la vertical SÍ es una plataforma*». **Este pase
> la racha se corta, y el motivo es estructural, no de suerte de muestreo.**

🥇 **§244 — POR QUÉ AQUÍ NO HAY PLATAFORMA: EL OBLIGADO NO ES UN OPERADOR, ES UN **FABRICANTE CON UNA FLOTA DESPLEGADA****

Los planos de los pases 43-45 tocaban al **operador** (reporte mayorista, conexión, ensayo): un
actor con un centro de control, presupuesto de software y un sistema que ya existe — y ahí siempre
aparece una plataforma. Este plano toca a **quien fabricó el equipo y ya lo vendió**. Su obligación
se ejecuta sobre equipo de terceros, en tejados de terceros, con conectividad de terceros. **No hay
un sitio donde instalar una plataforma**, y por eso lo que existe son dos mitades que no se hablan:
un banco de ensayo (en el laboratorio) y un gestor de OTA (en la nube del fabricante).

| Mitad que existe | Dónde vive | Qué sabe | Qué NO sabe |
|---|---|---|---|
| Banco de ensayo CSIP-AUS (`cactus-*`, MIT) | Laboratorio del certificador | El perfil ensayado, con 152 procedimientos en YAML | **Qué firmware ensayó** (`swVer` 0) |
| Gestor de OTA (`hawkbit` EPL-2.0, `fwupd` LGPL-2.1) | Nube del fabricante | Qué versión corre cada equipo | **Que exista un certificado** |

**El producto que falta es el empalme**, y es pequeño: un registro que diga «*el certificado X cubre
las versiones de firmware {A, B}; este equipo corre C; por tanto está / no está cubierto*».

### Las plataformas reales de referencia en este plano

| Plataforma | Licencia | Qué es | Cómo se le pone IA encima |
|---|---|---|---|
| [`bsgip/envoy`](https://github.com/bsgip/envoy) + [`bsgip/cactus-ui`](https://github.com/bsgip/cactus-ui) | **MIT** | Servidor CSIP-AUS de referencia y la interfaz del banco de ensayo del certificador acreditado | Es el único sitio del stack donde se puede **añadir** el campo de versión sin pedir permiso: es MIT y es del propio certificador |
| [`eclipse-hawkbit/hawkbit`](https://github.com/eclipse-hawkbit/hawkbit) | ⚠️ EPL-2.0 | Gestión de campañas de actualización con estado por equipo | Como **servicio separado** (EPL-2.0: envolver por API, no enlazar) |
| [`fwupd/fwupd`](https://github.com/fwupd/fwupd) | ⚠️ LGPL-2.1 | Inventario de versiones de firmware por dispositivo | Igual: proceso aparte, frontera de proceso, no de enlace |
| [`theupdateframework/python-tuf`](https://github.com/theupdateframework/python-tuf) | **Apache-2.0** | Metadatos firmados de versión | **La base permisiva del registro de constancia**: ya firma «esta versión es la buena» |

⚠️ **Lo que NO se encontró, y se declara en vez de rellenarlo:** ninguna plataforma abierta de
**gestión de certificados de conformidad** (el objeto «certificado» con su alcance de versiones) en
ninguna de las cuatro regiones. No es que sea copyleft o caro: **no aparece**. Los registros que
existen son **de la autoridad** (base de datos de Einheitenzertifikate en Alemania, registro INMETRO
en Brasil, listas de producto aprobado en Australia) y **ninguno publica software**.

## 🗂️ Pase 47 (2026-12-12) — la vertical del deber de REGISTRAR **SÍ es una plataforma, pero la plataforma NO ES SOFTWARE: es el REGISTRO ESTATAL MISMO, publicado como dato abierto — y es la primera vez en 47 pases que la vertical de partida es un DATASET**

> La serie venía preguntando «¿hay una plataforma abierta que personalizar?». En este plano la
> respuesta correcta rompe la pregunta: **la pieza de partida con la que un estudio arranca no es un
> producto que se despliega, es el `Gesamtdatenexport` del Marktstammdatenregister**, un volcado
> diario `.xml`/`.csv` bajo **`DL-DE-BY-2.0`** (Datenlizenz Deutschland – Namensnennung – 2.0).

🥇🥇 **§255 — LA PUERTA Nº 20 TIENE DOS PUERTAS DE NATURALEZA DISTINTA, Y ES LA PRIMERA DE LA SERIE QUE LAS TIENE**

Las 19 puertas anteriores de esta KB se abrían (o no) de **una** manera: con dinero, con
acreditación, con permiso, con un campo que nadie escribió. Ésta tiene **dos hojas y sólo una
está abierta**:

| Hoja | Qué da | Condición de acceso | ¿Abierta? |
|---|---|---|---|
| **`Gesamtdatenexport`** (volcado masivo) | el registro **completo**, `.xml`/`.csv`, a diario | **ninguna**: descarga libre, licencia `DL-DE-BY-2.0`, sólo exige **mención de la fuente y enlace al dataset (URI)** | 🟢 **ABIERTA POR LEY** |
| **Webdienst SOAP** (API) | consulta unitaria y escritura | **clave de API** + **cupo diario de peticiones** | 🔴 **CON LLAVE** |

⇒ Y **la población abierta demuestra cuál de las dos usa la gente**: la mayoría de los 50 repos
atacan **el volcado**, no la API. 📌 **Cuando una misma fuente ofrece volcado libre y API con
llave, el tier abierto se construye sobre el volcado y la API se queda para el que ya tiene
relación con el organismo.** Para Globant eso define el reparto: **el volcado es producto, la API
es integración facturable.**

🔴 **La frontera de la licencia se desplaza del software al DATO, y esta vertical es donde se nota.**
`DL-DE-BY-2.0` es una licencia de **dato**: permite uso comercial y redistribución con atribución.
Eso significa que **un entregable que incorpore el registro arrastra una obligación de atribución
que ningún análisis de `license.spdx_id` detecta**, porque no está en ningún repositorio.

### La vertical, por región y medida

| Región | Plataforma / vertical de partida | Licencia del DATO | Licencia del SOFTWARE de referencia | Veredicto |
|---|---|---|---|---|
| **EMEA** 🇩🇪 | **MaStR `Gesamtdatenexport`** (Bundesnetzagentur) | 🟢 `DL-DE-BY-2.0` | 🔴 ancla `open-MaStR` **AGPL-3.0**; ruta MIT disponible (`mastr2sql` + `mastr`) | **Tomable hoy.** Es la única vertical completa del plano |
| **APAC** 🇦🇺 | **AEMO DER Register** | 🔴 no publicado por instalación (informes agregados; NER 7.15.5) | — (1 repo, 0★, sin licencia) | **No hay vertical.** Hay deber y no hay corpus |
| **LATAM** 🇧🇷 | **Dados abertos ANEEL (MMGD)** | 🟢 abiertos | ⚠️ techo 1★, licencias casi ausentes | **Vertical embrionaria**: el dato está, el software no |
| **North America** 🇺🇸 | **no existe registro por equipo**; lo más parecido son las colas de interconexión de los ISO | n/a | `interconnection queue` 85 repos, techo 3★ MIT | **No hay vertical del registro.** La hay del trámite ANTERIOR |

🔵 **Y la vigesimocuarta confirmación de que NO hay ERP de utility abierto.** Busqué
`open source platform energy ERP CRM MIT Apache` y el único candidato histórico, **opentaps**, dejó
el ERP/CRM en **2019** para irse a *smart energy* sobre VOLTTRON; **Dolibarr**, **metasfresh**,
**Odoo** y **ERPNext** son ERP genéricos sin modelo de red ni de registro regulatorio, y el
resultado que anuncia «Apache» se refiere al **servidor web**, no a la licencia. ⚠️ **Odoo aparece
listado con licencia *custom*: no es MIT ni Apache y no debe presentarse como tal.** ⇒ **Para el
plano del registro, la vertical sigue siendo el dataset estatal + piezas MIT, no un ERP.**

## Plataformas del plano de ACTUALIZAR el registro (pase 48, 2026-12-12)

> **La pregunta de esta sección es la de siempre: ¿qué sistema real existe, con nombre, que se
> pueda personalizar con IA encima?** En este plano la respuesta tiene una forma incómoda y hay
> que decirla entera: **los registros son plataformas de Estado y ninguno de los cuatro publica
> software**, mientras las plataformas abiertas que tocan sus campos son de **análisis**, no de
> **transacción**.

| Plataforma / registro | Quién la opera | ¿Software abierto? | ¿Se puede ACTUALIZAR por máquina? | Qué se puede poner encima |
|---|---|---|---|---|
| **Marktstammdatenregister (MaStR)** | Bundesnetzagentur (DE) | 🔴 **no** | 🔴 **ningún repo lo hace** (`T345`) | **auditoría de retraso** del `Betreiberwechsel` desde el volcado (`Receta 197`) |
| **AEMO DER Register** | AEMO (AU-NEM) | 🔴 **no** | 🔴 **0** por tres vías | conmutación de canal durante la migración al portal CER (`Receta 199`) |
| **NSW CER Installer Portal** | CER / NSW (AU) | 🔴 **no** | 🔴 **0** | **resolución de canal por código postal** (`T356`) |
| **Cadastro da distribuidora** (REN 1.000/2021) | cada distribuidora (BR) | 🔴 **no** | 🔴 **0**; `baixa de empreendimento` → **0 hits** | guardián del estado `desativada` que **no se borra** (`Receta 201`) |
| **`open-MaStR`** | OpenEnergyPlatform | 🟢 **sí**, ⚠️ **AGPL-3.0** | 🔴 no: **lee** el volcado y la API SOAP | herramienta interna; **no vendorizable** en entregable |
| **`assume-framework/assume`** | ASSUME (DE, investigación) | 🟢 **sí**, **MIT** | — (simulación de mercado) | el motor permisivo más grande del plano (133 ★) |
| **`PyPSA/powerplantmatching`** | PyPSA | 🟢 **sí**, **MIT** vía REUSE | — (conciliación de activos) | **conciliar censos de activos** entre fuentes: la pieza que `Receta 202` necesita |
| **`oklabflensburg/open-data-api`** | OK Lab Flensburg | 🟢 **sí**, **CC0-1.0** | — (publicación) | patrón de **API municipal** sobre campos del registro |

**8 filas: 4 registros de Estado sin software, 4 plataformas abiertas sin transacción.**

🔴 **La conclusión vertical del pase, y es la que cambia una propuesta:** en este plano **no existe
—ni abierta ni comercial— una plataforma de SINCRONIZACIÓN REGISTRAL**. Lo que existe es
**análisis sobre el volcado**. ⇒ **Un estudio no puede prometer «mantenemos tu registro al día»
por integración: puede prometer «te decimos qué hay desactualizado y con cuánto retraso», y eso
sólo donde existe el par de fechas** (`T344`). ⚠️ **Y no está establecido si el hueco de
sincronización es de open source o de TODO el mercado** — no se buscó proveedor comercial de
sincronización registral; es el `G48-7` colindante y **cambia el discurso por completo**.

📌 **La plataforma personalizable del plano, en una línea:** el par
**`open-MaStR` (lectura, AGPL, herramienta interna) + `powerplantmatching` (conciliación, MIT,
embarcable)** cubre leer y conciliar; **la capa de veredicto de plazo no existe en ningún sitio y
es la que este pase dejó escrita y ejecutable** (`compose/code/p48-registry-lateness/`, 67
aserciones verdes).

## El vertical de la rectificación: **no hay plataforma registral, y las que se customizan traen el histórico de serie** (añadido en el pase 49, 2026-12-13)

Buscado el vertical propio del plano —un producto que mantenga asientos
registrales energéticos con histórico y corrección— y **no existe**, ni abierto
ni comercial encontrado. ⚠️ **Y no está establecido cuál de las dos cosas es:
nadie ha buscado proveedor comercial** (`G48-7`, heredado y sigue sin cerrar).

### Lo que sí existe: plataformas generalistas con traza, verificadas por bytes

| Plataforma | Repo | ★ | Campo | Licencia **por bytes** | Qué aporta al plano |
|---|---|---|---|---|---|
| **Odoo** (ERP) | `github.com/odoo/odoo` | 56.465 | 🔴 `NOASSERTION` | **LGPL**, `LICENSE` **43.529 B** (rama por defecto `20.0`) | `mail.tracking` da histórico de campo de serie; el módulo se extiende |
| **ERPNext** | `github.com/frappe/erpnext` | 42.122 | `GPL-3.0` | **GPL-3**, `license.txt` **35.149 B** (minúsculas) | *Version* y *Document Follow* nativos |
| **Frappe Framework** | `github.com/frappe/frappe` | — | `MIT` | 🟢 **MIT**, `LICENSE` **1.117 B** | 🥇 **la base del anterior ES MIT**: el framework se puede embarcar aunque la app no |
| **VOLTTRON** | `github.com/VOLTTRON/volttron` | 504 | 🔴 `NOASSERTION` | 🟢 **Apache-2.0**, aviso corto de **905 B** | plataforma de agentes de PNNL/DOE para campo |
| **Dolibarr** | `github.com/Dolibarr/dolibarr` | — | — | **GPL**, `COPYING` **35.150 B** | ERP/CRM con `llx_*_extrafields` versionables |

🥇🥇🥇 **El dato vendible de esta tabla es `frappe/frappe`.** ERPNext es
**GPL-3** y no se embarca en un entregable de cliente, **pero su framework es
MIT con 1.117 B leídos**. ⇒ 📌 **El vertical de registro se construye sobre
Frappe (MIT), no sobre ERPNext (GPL).** Es la misma distinción que el `pase 48`
hizo con `open-MaStR`: herramienta interna frente a resultado entregable, pero
aquí **la frontera pasa por dentro del mismo proyecto.**

### 🔴 Dos plataformas enormes que un escáner de licencias declara desconocidas

**Odoo (56.465 ★) y VOLTTRON (504 ★) salen las dos `NOASSERTION`.** Y las
causas son **opuestas en tamaño**:

- **VOLTTRON**: el `LICENSE` es un **aviso de 905 B** («Licensed under the
  Apache License, Version 2.0…», *Copyright 2023, Battelle Memorial
  Institute*), no el texto canónico de 11.343 B.
- **Odoo**: el `LICENSE` son **43.529 B** — el texto LGPL **completo pero
  prefijado** por una frase propia («Odoo is published under the GNU LESSER…»).

⇒ 📌 **La ley de `automotive` («el campo es pesimista donde el fichero es
corto») se CONFIRMA y hay que generalizarla: no es la LONGITUD, es la
NO-LITERALIDAD. Cualquier `LICENSE` que no sea el texto canónico byte a byte
—aviso corto O texto completo con preámbulo— derrota al clasificador.**
🔴 **Las dos son utilizables y las dos se leerían como «licencia desconocida, no
usar».** En un vertical energético, **una de ellas es la plataforma de agentes
del Departamento de Energía de EE. UU.**

### Lo que ningún vertical del sector cubre, y es la mitad del plano

**Nadie ofrece el asiento.** Odoo, ERPNext y Dolibarr versionan **su propio**
documento; ninguno sabe qué es un `Marktstammdatenregister`, un `SEE-Nummer` ni
un `DER Register`. **El puente dominio↔mecanismo no existe en ningún repo
medido** — y ésa es la plaza del estudio, no un hueco del mercado abierto.

## El vertical de la puerta nº 23: **el producto que implementa la retención no sabe que existe un registro** (añadido en el pase 50, 2026-12-15)

> Medido por búsqueda de código dentro de cada repo, no inferido de la
> descripción.

**Candidato incumbente del plano:**
[`supernova1963/eedc-homeassistant`](https://github.com/supernova1963/eedc-homeassistant)
— **MIT** (`LICENSE` 1.070 B `d4885554b39c`), **52 ★**, push **2026-12-14**.
Panel de datos energéticos domésticos sobre Home Assistant, en alemán. Es **la
pieza más viva y más permisiva** que menciona plazos de guarda en energía.

**Qué conceptos del deber contiene, contados en ficheros:**

| Concepto | Hits | Qué es realmente |
|---|---|---|
| `Löschfrist` | **7** | **Plazo de borrado configurable del propio panel**: cuánto guarda *tu* instalación (`docs/ARCHITEKTUR.md`, `docs/HANDBUCH_EINSTELLUNGEN.md`, `eedc/frontend/public/help/einstellungen.md`) |
| `Aufbewahrungsfrist` | 1 | Mención en documentación de arquitectura |
| `Marktstammdatenregister` | presente | **Como FUENTE DE CONSULTA**, nunca como sujeto de retención |
| `Bundesarchiv` | **0** | — |
| `§ 9` / `MaStRV` art. | **0** | — |

⇒ 🔴 **El producto implementa la retención como AJUSTE y el deber como NADA.**
Sabe leer el registro y sabe caducar sus propios datos; **no sabe que el
registro tiene su propio régimen de caducidad, ni que el borrado registral pasa
por el Archivo Federal.** Son dos relojes que nadie ha conectado.

**Segundo candidato:** [`Gr33ndev/OpenAmpere`](https://github.com/Gr33ndev/OpenAmpere)
— **MIT** (1.068 B `e4d48a85bd55`), **13 ★**, push 2026-12-14. **17 hits de
`retention`**, uno en `src/openampere/config.py`: retención como **parámetro**.
Mismo diagnóstico, menos maduro.

### El incumbente del OTRO lado de la puerta, que es el que tiene las estrellas

[`securitybunker/databunker`](https://github.com/securitybunker/databunker) —
**MIT** (`LICENSE` 1.078 B `e0a47de1312e`), **1.501 ★**. Almacén de datos
personales con **caducidad, consentimiento, trazas de acceso y borrado
auditable**: es, funcionalmente, **el § 9 MaStRV implementado**.

| Concepto | Hits |
|---|---|
| `"smart meter"` | 🔴 **0** |

⇒ 🥇🥇 **La pieza que hace exactamente lo que el deber pide tiene 1.501 ★, es MIT,
y CERO de su código sabe qué es un contador.** Y la recíproca:
`intuitem/ciso-assistant-community` (**4.763 ★**, gestión de cumplimiento con
marcos RGPD) da **0 hits de `"Marktstammdatenregister"`**.

**Ése es el vertical de esta puerta: no hay que construir la capa, hay que
APUNTARLA.** Es una integración de semanas, no un producto de meses — y es
exactamente el tipo de intervención que el `pase 49` describió como *«la más
pequeña de valor más alto»*.

### Dónde encaja cada plataforma del catálogo en este plano

| Plataforma | Licencia | ¿Modela retención? | ¿Modela el DEBER registral? |
|---|---|---|---|
| [OpenEMS/openems](https://github.com/OpenEMS/openems) | AGPL-3.0 | parcial (series temporales) | 🔴 no |
| [`navariltd/utility-billing`](https://github.com/navariltd/utility-billing) (ERPNext/Frappe) | AGPL-3.0 | por política de ERP | 🔴 no |
| [securitybunker/databunker](https://github.com/securitybunker/databunker) | **MIT** | 🟢 **sí, y bien** | 🔴 no sabe de energía |
| [Power-Agent/PowerMCP](https://github.com/Power-Agent/PowerMCP) | **MIT** | 🔴 no | 🔴 no |
| Espejos de ley (`Gesetze-fuer-KI/bundesrecht`) | 🆕 no licenciable | — | 🟢 **contienen el deber, en texto** |

🥇 **La fila que no existía hasta este pase es la última: el DEBER ya está
disponible como DATO, versionado, en markdown y gratis.** Es la materia prima de
un vertical de cumplimiento registral, y nadie la ha conectado a las otras
cuatro filas.
