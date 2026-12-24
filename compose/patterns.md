---
industry: energy
region: Global
updated: 2026-12-24
---

# 🧩 Patrones de composición — Energy

> Recetas concretas: repos nombrados, licencias declaradas, cableado explícito.
> Todos los componentes verificados contra la GitHub REST API el **2026-11-20**.

## Recetas del pase 69 (2026-12-24) — la puerta nº 42: **las dos arquitecturas del mismo riesgo son INCOMPATIBLES y hay que elegir por región, no por preferencia técnica**

Las tres recetas salen de una medición, no de un criterio: **APAC verifica el DATO por calendario
y North America verifica la ENTREGA al fallar.** No son dos madureces de lo mismo; son dos
diseños con distinto coste, distinto obligado y distinto momento. Un entregable que mezcle los
dos no cumple ninguno de los dos.

## Receta 263 — El **reloj de re-verificación en reposo** (`verified-at-clock`) · *arquitectura APAC*

**Para:** comercializadora en el NEM australiano con el **1 de diciembre de 2027** encima
(`T478`), o cualquier obligado que quiera verificar **antes** de necesitarlo.

**Componentes, todos verificados en este pase:**

| Pieza | Repo | Licencia | Papel |
|---|---|---|---|
| Padrón | [frappe/erpnext](https://github.com/frappe/erpnext) + [navariltd/utility-billing](https://github.com/navariltd/utility-billing) | GPL-3.0 / AGPL-3.0 | donde vive el cliente y su punto de suministro |
| Verificador | [reacherhq/check-if-email-exists](https://github.com/reacherhq/check-if-email-exists) | **MIT** | MX + SMTP + catch-all **sin enviar correo** |
| Bóveda y caducidad | [securitybunker/databunker](https://github.com/securitybunker/databunker) | **MIT** | `verified_at`, consentimiento y **traza auditable** |

**Cableado concreto:**

1. **Migración de esquema** sobre el *doctype* de contacto de ERPNext: añadir `verified_at`,
   `verified_channel`, `verified_result` y `verification_evidence_id`. **Éste es el entregable
   real**; el resto es fontanería (`69-L7`).
2. **Trabajo por calendario** (no por evento): seleccionar contactos con
   `verified_at < now() - interval`, por lotes, priorizando el segmento con deber —en Australia,
   los **clientes de soporte vital**—. El intervalo es **configurable y se declara al cliente como
   supuesto**, porque la periodicidad anual está en el **borrador** del AEMC y **no confirmada en
   el texto final** (`#476`).
3. `check-if-email-exists` en modo **lote local**, sin enviar nada. ⚠️ **Restricción operativa
   medida:** la vía SMTP depende del **puerto 25 saliente**, que la mayoría de los ISP y de los
   entornos de nube **bloquean** — presupuestar un relé o degradar a MX-only, y **decirlo antes de
   firmar**, no después.
4. Escribir el resultado **en `databunker`, no en el CRM**: el CRM guarda el *puntero*, la bóveda
   guarda la **prueba con su caducidad**. Así la evidencia sobrevive a una migración de CRM y el
   borrado del dato personal sigue siendo ejecutable.

🔴 **Lo que esta receta NO resuelve y hay que decirlo en la propuesta:** comprueba
**entregabilidad**, no **titularidad** (`T479`). Sobre un padrón alimentado por el actor que está
siendo desligado (`68-L4`), eso es precisamente la propiedad que no reduce el riesgo.

## Receta 264 — El **rebote como disparador de deber** (`bounce-as-trigger`) · *arquitectura North America*

**Para:** suministrador en Pensilvania, Colorado, Oklahoma, Wisconsin o Maine, donde la
no-entregabilidad **crea una obligación nueva** en lugar de cerrar un expediente (`T480`).

**Componentes:**

| Pieza | Repo | Licencia | Papel |
|---|---|---|---|
| Canal y detección de rebote | [chatwoot/chatwoot](https://github.com/chatwoot/chatwoot) | NOASSERTION ⚠️ (MIT con exclusión + `enterprise/` propietario) | **ya se entera del rebote** y hoy no se lo cuenta a nadie |
| Reglas y escalado | [openremote/core](https://github.com/openremote/core) | NOASSERTION ⚠️ | reglas por activo/punto de suministro, multicanal |
| Reloj y traza | `compose/code/p52-complaint-clock/` + `p55-reconnection-duty/` | — | instrumentos ya en esta KB, reutilizados |

**Cableado concreto:**

1. Webhook de rebote de `chatwoot` → evento `notice_undeliverable` con el **identificador del
   aviso regulado**, no sólo el del mensaje. **Sin ese identificador el rebote es un dato de
   marketing; con él es un hecho jurídico.**
2. Regla en `openremote/core`: al recibir `notice_undeliverable`, **abrir una obligación** con
   reloj y modalidad mínima según jurisdicción:
   - **Colorado:** ≥1 intento adicional por teléfono o en persona, **≥72 h** antes del corte, y
     dejar constancia del intento aunque falle.
   - **Pensilvania:** **más de una modalidad**, esfuerzo de buena fe (⚠️ **propuesta en
     tramitación**, no norma firme: parametrizar, no cablear).
   - **Oklahoma:** entrega **en el domicilio**.
3. **La traza es el entregable**, no la notificación: lo que el regulador audita es que el intento
   adicional **existió y cuándo**.

🔑 **Portabilidad:** esta receta es la **inversa** de la 263 y **no se puede vender como su fase 2**.
Verificación perezosa y verificación proactiva resuelven el mismo riesgo con obligados y costes
distintos; **proponer las dos juntas en un mismo contrato es señal de no haber leído ninguna de
las dos normas.**

## Receta 265 — La **puerta de vigencia de URL por dos canales** (`stale-slug-gate`)

**Para:** cualquier equipo de la flota que publique tablas de repositorios — es decir, **las doce
KBs**.

**Problema medido:** `git ls-remote` devuelve **rc=0 para un slug renombrado** porque sigue la
redirección en silencio; `search/repositories` devuelve **lo mismo** para un renombre que para un
repo inexistente; y `curl -sI` da **403 idéntico** para vivo, renombrado e inventado a través del
proxy de esta sesión.

**Cableado:** `compose/code/p69-stale-slug-gate/stale_slug_gate.py`, 8/8 en regresión, cuatro
veredictos discriminados:

```
classify(ls_remote_ok, meta_item, head, canonical_head)
  True,  True  -> CURRENT          (único publicable sin anotación)
  True,  False -> STALE_SLUG       si head == canonical_head  (renombre PROBADO por contenido)
                  STALE_SUSPECTED  si no hay HEAD canónico con que comparar
  False, True  -> ANOMALY          (índice que adelanta a git)
  False, False -> GONE
```

**Caso real que lo originó:** `openremote/openremote` → `openremote/core`, **mismo `HEAD`
`111b8927f144…`**, con control negativo que difiere.
**Tasa medida en esta KB:** muestra sembrada de 14 sobre **1.428 slugs** únicos → **13 `CURRENT`,
1 `GONE`**, y el `GONE` es un **artefacto del extractor** (`NREL/`), no una fila.
📌 **Se publica como precaución, no como limpieza** (`69-L6`): el defecto es real, la tasa es cero
en las tablas curadas, y **inflarlo sería el mismo error que la puerta existe para evitar.**

## 🧭 Qué **no** proponer en este plano (medido en el pase 69)

- 🔴 **No proponer «una plataforma de verificación».** La plataforma ya está desplegada en todos
  los obligados; el encargo es **una migración de esquema y un reloj** (`69-L7`). Vender una
  implantación aquí es vender algo que el cliente ya tiene.
- 🔴 **No proponer la arquitectura de una región en otra** (`Receta 263` vs `264`).
- 🔴 **No prometer verificación de TITULARIDAD con un verificador de entregabilidad.** Ninguna de
  las siete plataformas catalogadas la cubre y ninguna de las cuatro normas la exige — **es el
  hueco real, y presentarlo como resuelto es el riesgo de propuesta de este plano.**
- 🔴 **No apoyarse en `odoo/odoo`, `chatwoot/chatwoot` ni `openremote/core` como «abiertos» sin
  adjudicar su licencia fichero a fichero:** los tres tienen **reparto**, no licencia única, y
  `openremote/core` concatena 172.958 B de licencias de terceros (`69-L3`).
- 🔴 **No citar la periodicidad anual australiana como vigente:** está en el **borrador**, no
  confirmada en el final, y la obligación **no entra en vigor hasta el 1 de diciembre de 2027**
  (`T478`).
- 🔴 **No verificar una URL con `curl -sI`** — tercera industria consecutiva que lo mide: **403
  para todo**.

## Recetas del pase 68 (2026-12-24) — la puerta nº 41: **el deber sólo existe donde el intermediario está SOBRE la vía de suministro, así que el producto no es un notificador: es un detector de qué clase de intermediario tienes delante**

Las tres recetas salen de una observación medida: **cuando cae el comercializador el aviso baja
al cliente; cuando cae el corredor, sube al regulador y se queda ahí.** La diferencia no es
cultural ni de madurez regulatoria: es **si la caída del intermediario corta o no el suministro.**

## Receta 260 — El **clasificador de intermediario** (`on-path-vs-beside-path`)

**Problema.** Un encargo que diga «cumplimiento de bajas de intermediarios» es inejecutable hasta
saber **qué clase** de intermediario. Un *broker* de Delaware y un *agente representante* de la
CCEE **tienen el mismo nombre comercial y deberes opuestos**. Construir el notificador antes de
clasificar produce un producto que en tres de cuatro regiones **no tiene destinatario legal**.

**Piezas, todas verificadas en este pase:**
- [`apache/ofbiz-framework`](https://github.com/apache/ofbiz-framework) — **Apache-2.0**, 1.190 ★, push 2026-12-24 — **la jerarquía de partes**: es la única pieza catalogada que distingue *rol* de *parte*, que es exactamente la distinción del plano.
- [`diegonerii/Dados-Abertos-Setor-Eletrico-Brasileiro`](https://github.com/diegonerii/Dados-Abertos-Setor-Eletrico-Brasileiro) — **MIT** (`main/LICENSE.txt`, 1.053 B, `9a859e28bd7f`), 101 ★, push 2026-12-22 — **el padrón** de la única región con el deber.
- `compose/code/p68-channel-independence/` — la puerta de ausencias, **para no afirmar «no existe» sobre un cero de un solo canal**.

**Cableado.**
1. **Clasifica por la vía de suministro, no por el nombre.** Una sola pregunta decide el
   producto entero: *si este intermediario desaparece mañana, ¿el cliente pierde acceso al
   mercado?* **Sí ⇒ hay deber de avisar al cliente** (Brasil). **No ⇒ el deber es hacia el
   regulador** (Delaware, 10 días hábiles).
2. **Modela `representation` como objeto de primera clase, separado de `supply`.** Dos
   relaciones distintas sobre el mismo punto: quién **suministra** y quién **representa**. 🔑
   **Fundirlas es el error que hace que `67-L7` se aplique mal**: la distribuidora conoce la
   primera y **no** la segunda.
3. **Enruta el aviso según la clase.** `on_path` → cliente + cámara. `beside_path` → regulador,
   con el plazo de su jurisdicción.
4. ⚠️ **No reutilices `desligamento` ni `varejista`** para nombrar nada: `#459`/`#460` miden que
   son **despido de empleado** y **minorista de comercio** en el idioma del propio regulador.

## Receta 261 — La **verificación independiente del canal de aviso** (`contact-provenance`)

**Problema.** El único instrumento del mundo que implementa este deber —la CCEE— notifica a las
unidades consumidoras **«pelos e-mails informados pelo agente varejista»**. 🔴 **El canal se
alimenta de datos aportados por el actor que está siendo desligado**, es decir, por el que menos
incentivo tiene a mantenerlos correctos, justo cuando se van a usar contra él.

**Piezas, todas verificadas en este pase:**
- [`luscaarmstrong1/mercado-livre-energia-simulador`](https://github.com/luscaarmstrong1/mercado-livre-energia-simulador) — **MIT** (`master/LICENSE`, 1.062 B, `2907d5e82cf6`), push 2026-10-18 — **la vía de vuelta ACR ⇄ ACL**: a dónde va el cliente si el aviso no llega a tiempo.
- [`Quantilica/aneel-fetcher`](https://github.com/Quantilica/aneel-fetcher) — **MIT** (`main/LICENSE`, 1.067 B, `81dfe0b57f47`), push 2026-12-23 — **contraste independiente** contra los datos abiertos de ANEEL.
- [`apache/ofbiz-framework`](https://github.com/apache/ofbiz-framework) — **Apache-2.0** — `ContactMech` con procedencia y fecha de verificación.

**Cableado.**
1. **Fecha cada dato de contacto con quién lo aportó y cuándo se verificó por última vez**
   (`provided_by`, `verified_on`, `verified_via`), al modo de los `source_reference` /
   `reviewed_by ≠ registered_by` que el `pase 67` midió en `gridex`.
2. **Verifica el contacto en frío, periódicamente, y no en el momento del aviso.** Un rebote
   descubierto el día del desligamiento **ya no tiene remedio**: el plazo brasileño es de **5
   días para notificar y 5 para que el cliente actúe**.
3. **Cruza contra una fuente que el agente no controle** (padrón abierto de ANEEL vía
   `aneel-fetcher`), y **marca divergencias como riesgo, no como error de dato**.
4. ⚠️ **No prometas cobertura: el deber alcanza a las unidades que el agente declaró.** Las que
   no declaró **no están en ninguna lista** y ningún producto las puede avisar.

## Receta 262 — La **puerta de ausencias de dos canales independientes** (`absence-floor-gate`)

**Problema.** Esta KB afirma «no existe en abierto» en 68 pases. El `pase 67` creyó haber
resuelto cómo (cero en los dos canales); **este pase midió que `search/code` devuelve 0 sobre
repositorios vivos que `search/repositories` sí encuentra.** La receta no es para el cliente: es
el **control de calidad que corre antes de que un entregable afirme una ausencia**, y ahora con
la rebaja correcta.

**Piezas:** `gh api -X GET search/repositories` y `gh api -X GET search/code` (el endpoint
ABIERTO: `repos/<slug>` sigue dando **403** en esta sesión), `git ls-remote` para la vida, y
`compose/code/p68-channel-independence/` con sus **27 asertos**.

**Cableado.**
1. **Consulta los dos canales y clasifica** con `classify(repos, code)`. **Seis estados**, no
   cuatro: el nuevo es `RECOVERED_BY_NAME` (`repos>0`, `code==0`).
2. **Trata `None` y `503` como NO MEDIDO.** `agente representante CCEE` devolvió
   `too many shards failed`; apuntarlo como cero **fabrica una ausencia** (`68-L3`).
3. **Control negativo inventado en cada barrido.** Si da señal, **se descarta el barrido
   entero**. El de este pase: `zqxjklmwvbnptfgh_notarealtoken_68` → `0`/`0`.
4. **`code > 1000` es inservible aunque haya señal** (`67-L6`), probado en `1000`/`1001`.
5. 🔑 **Escribe la ausencia como SUELO, no como censo:** «no lo encontramos en ninguno de los dos
   canales, y ninguno de los dos promete cobertura» — **no** «no existe».
6. ⚠️ **Enumera las SEIS grafías del fichero de licencia** (`LICENSE`, `LICENSE.md`,
   `LICENSE.txt`, `COPYING`, `license`, `LICENCE`) × 2 ramas (`67-L5`). **En este pase 2 de 7
   ficheros sólo existían como `.txt`, y uno era el repo de 101 ★.**

## 🧭 Qué **no** proponer en este plano (medido en el pase 68)

- **Un notificador de bajas de corredor para North America, EMEA o APAC.** En las tres, el aviso
  es **hacia el regulador** o **hacia el despacho**: el producto no tendría destinatario legal.
- **Nada que dependa de un registro británico de TPI.** **No existe**: Ofgem no licencia
  corredores a noviembre de 2026, y el *Energy Independence Bill* es de **4 de noviembre de
  2026** con transición posterior de **12–18 meses** (`T476`).
- **Partir de `alexmotaflows/notebook-pdc-ccee`.** Es lo más cercano al caso y **no tiene fichero
  de licencia en 6 grafías × 2 ramas**.
- **SuiteCRM presentándolo como permisivo.** Es **AGPL-3.0** (34.539 B, leído crudo), y se
  comercializa *para utilities*.
- **Reusar `67-L7` (la distribuidora avisa).** **No se transfiere**: la red no sabe quién vendió
  el contrato. Es el error de capa que esta misma KB cometió en el `pase 67` por la causa
  inversa.

## Recetas del pase 67 (2026-12-24) — la puerta nº 40: **la tubería ya está construida hasta el penúltimo tramo, y el tramo que falta lo nombró su propio autor**

Las tres recetas salen de una observación medida: **el deber de avisar al cliente se descompone
en decidir, redactar y enviar; el mundo abierto tiene las dos primeras resueltas en un
repositorio sin licencia, y la tercera no la tiene nadie.**

## Receta 257 — El **último tramo del aviso** (`last-resort-notice-dispatch`)

**Problema.** `gridex-ops-platform` calcula el deber de informar entero —a quién
(`inform: 'producer' | 'user'`), con qué urgencia (`as_soon_as_possible`), con qué borrador
(`draft`, 4.000 car.) y para qué día (`dueOn`/`dueAt`)— y su cabecera declara
«**Ingenting skickas härifrån**». 🔴 **No se puede partir de ese repo: `LICENSE`, `LICENSE.md`
y `license` dan 404 y tiene 0★.** Se parte de su **forma**, que es pública y legible, no de su
código.

**Piezas, todas verificadas en este pase:**
- [`apache/ofbiz-framework`](https://github.com/apache/ofbiz-framework) — **Apache-2.0**, 1.190 ★, push 2026-12-24 — **el libro de clientes y contratos**: a quién hay que avisar.
- [`eclipse-volttron/volttron-core`](https://github.com/eclipse-volttron/volttron-core) — **Apache-2.0**, 20 ★, push 2026-12-19 — **el carril sectorial** del DOE donde corre el agente de despacho.
- [`TimeCopilot/timecopilot`](https://github.com/TimeCopilot/timecopilot) — **MIT** (`LICENSE`, 1.067 B, `03fdb616302e`), 649 ★ — **el redactor**: ya es un framework agéntico, y aquí redacta el borrador por cliente en vez de prever.

**Cableado.**
1. **Modela el estado antes que el envío.** Tres campos sobre la relación cliente↔vendedor:
   `agent_status`, `agent_deactivated_on`, `notice_sent_at`. 🔑 **El tercero es el que no existe
   en ninguna de las siete plataformas catalogadas** y es el único que convierte el deber en
   auditable: sin fecha de envío no hay prueba de cumplimiento.
2. **Calcula la fecha límite por jurisdicción, no por defecto.** Australia **25 días hábiles**
   (*RoLR plan*) y **15** para el contacto del nuevo comercializador; Nueva York **60 días**
   para devolver al cliente al *default service* (caso Mpower); Pensilvania **90 días** de
   preaviso antes del abandono. **Suecia no da número: da `as_soon_as_possible`.**
3. **Separa DECIDIR de ENVIAR con una cola, como hace `gridex`.** El cálculo produce una tarea
   con borrador y vencimiento; el envío la consume. ⚠️ **Es la frontera que hay que respetar,
   no borrar**: el regulador audita la decisión, el cliente recibe el envío, y mezclarlos hace
   que un fallo de SMTP parezca un incumplimiento normativo.
4. ⚠️ **No reutilices `churn` ni `offboarding`** para nombrar nada de esto: `#443`/`#444` miden
   que los dos devuelven CRM y limpieza de registros ERP.

## Receta 258 — La **vía de caída al suministro regulado** (`fallback-not-handover`)

**Problema.** Las cuatro figuras medidas no traspasan la cartera a otro agente: la devuelven al
suministro regulado. Quien modele esto como «traspaso entre pares» construirá un mercado
secundario que **no existe en ninguna de las cuatro regiones**.

**Piezas, todas verificadas en este pase:**
- [`apache/ofbiz-framework`](https://github.com/apache/ofbiz-framework) — **Apache-2.0** — la jerarquía de partes: el cliente cuelga del punto, no del vendedor.
- [`e2nIEE/pandapower`](https://github.com/e2nIEE/pandapower) — **BSD** (`LICENSE`, 1.702 B, `115ae3808a95`; la API decía `NOASSERTION`), 1.355 ★ — **el área de red**, que es lo que determina quién es el responsable de suministro.
- [`OpenSTEF/openstef`](https://github.com/OpenSTEF/openstef) — **MPL-2.0**, 192 ★ — **la previsión que el sucesor necesita el día 1**, porque hereda una cartera que no contrató. ⚠️ Copyleft débil **por fichero**.

**Cableado.**
1. **El punto de suministro es la clave primaria, no el contrato.** Es lo que `gridex` codifica
   con `metering_point_id` + `grid_area_code` y lo que hace que el cliente sobreviva al vendedor.
2. **Separa «área de red» de «área del marco de ingresos».** `gridex` crea
   `last_resort_area_sources` precisamente porque el área de red (`F260`) **no dice quién es
   `leveransskyldig`**. 🔑 **Dos áreas con el mismo nombre y distinto propósito: asumirlas
   iguales asigna el cliente al responsable equivocado.**
3. **Exige procedencia y cuatro ojos sobre la fuente**, como `gridex`: `source_reference`,
   `publisher`, `published_on`, `retrieved_on` y `reviewed_by ≠ registered_by`. **Quien
   determina el sucesor está decidiendo a quién factura un cliente que no eligió.**
4. **No prometas opt-out si la región no lo da.** En las cuatro figuras el traslado es
   automático; la elección llega **después**.

## Receta 259 — La **puerta de presencia frente a nombre** (`presence-vs-name-gate`)

**Problema.** Esta KB ha publicado 66 pases de afirmaciones «no existe en abierto» medidas con
`search/repositories`, que indexa la autodescripción y **no** el contenido. **72,7 % de esos
ceros eran recuperables.** La receta no es un producto para el cliente: es el control de
calidad que debe correr **antes** de que un entregable afirme una ausencia.

**Piezas:** `gh api -X GET search/repositories` y `gh api -X GET search/code` (el endpoint
ABIERTO: `repos/<slug>` sigue dando **403** en esta sesión), `git ls-remote` para la vida, y
`compose/code/p67-presence-vs-name/` para la clasificación, con su regresión de 20 asertos.

**Cableado.**
1. **Consulta los dos canales para cada token** y clasifica con `classify(token, repos, code)`.
2. **Mete siempre un control negativo inventado.** Si da señal, **se descarta el barrido
   entero**, no se reinterpreta. (El de este pase: `zqxjklmwvbnptfgh_notarealtoken_67` → `0`/`0`.)
3. **Afirma «no existe» sólo con `ABSENT`**, es decir, con cero en los **dos** canales. En este
   plano sólo lo cumplieron `retailer_of_last_resort` y `successorRetailer`.
4. **Trata `code > 1000` como inservible aunque `repos` dé señal.** Lo que se pierde por encima
   de mil filas no es precisión: es la posibilidad de leerlas.
5. ⚠️ **Recuperar presencia no es recuperar sentido.** `orphaned_customer` recuperó 292 filas y
   las 292 son limpieza de registros en ERP. **La puerta dice si el token sirve como sonda, no
   si el hallazgo sirve.**

## 🧭 Qué **no** proponer en este plano (medido en el pase 67)

- **Un mercado secundario de carteras de clientes.** Las cuatro regiones devuelven al cliente al
  suministro regulado; el traspaso entre agentes **no está regulado en ninguna**.
- **Partir de `gridex-ops-platform`.** Es la mejor implementación del caso y **no tiene fichero
  de licencia**: sin concesión no hay derecho de uso, por muy legible que sea el código.
- **Un CRM del comercializador como plataforma del deber.** El notificador medido es la
  **distribuidora** (`67-L7`); el comercializador revocado puede estar en concurso.
- **Prometer un plazo numérico europeo.** Suecia codifica urgencia, no días, y las
  *föreskrifter* de Ei que podrían fijarlo **están previstas para la primavera de 2027**.
- **Usar Odoo diciendo que es permisiva.** Es **AGPL-3.0** (43.529 B, leído); la API dice
  `NOASSERTION`. Decirlo en la propuesta, no en la auditoría.

## Recetas del pase 66 (2026-12-23) — la puerta nº 39: **la máquina de estados ya está escrita bajo Apache-2.0 y el primitivo de revocación lleva treinta años en PKI; lo que falta es el cable entre los dos**

Las tres recetas salen de una sola observación medida: **el deber de mantener el padrón al día
se descompone en tres piezas —estado, fecha y publicación— y el mundo abierto tiene las dos
primeras en repositorios que no se conocen entre sí.**

## Receta 254 — El **padrón con estado proyectado** (`roster-state-projection`)

**Problema.** `apache/fineract` tiene la máquina de estados completa (`staff` 378, `isActive`
307, `suspend` 23) y **ninguna superficie pública**; dos regiones obligan a publicar la lista
y ninguna de esas dos tiene software. Quien parta del deber escribirá un CRUD nuevo; quien
parta del código sólo tiene que **proyectar** lo que ya existe.

**Piezas, todas verificadas en este pase:**
- [`apache/fineract`](https://github.com/apache/fineract) — **Apache-2.0** (`APACHE_LICENSETEXT.md`, 749 B, `1420334db7dc`), 2.751 ★ — **la máquina de estados**.
- [`openMF/web-app`](https://github.com/openMF/web-app) — **MPL-2.0** (16.725 B, `1f256ecad192`), 411 ★ — **la UI administrativa** desde donde se da de alta y de baja.
- [`diegonerii/Dados-Abertos-Setor-Eletrico-Brasileiro`](https://github.com/diegonerii/Dados-Abertos-Setor-Eletrico-Brasileiro) — **MIT**, 86 ★ — **el lector** del dato abierto sectorial brasileño.

**Cableado.**
1. **Añade el campo que falta, que es UNO:** `deactivated_at` sobre `m_staff`. `isActive` ya
   existe; lo que no existe en ninguna de las 13 filas es la **fecha**, y la fecha es lo que
   el *BC registry Portal* indio exige (alta, inactivación, reactivación, baja).
2. **Proyecta, no dupliques:** una vista de sólo-lectura sobre `m_staff` filtrada a
   `is_active = 1`, servida como JSON público. El padrón **no es una tabla nueva**: es una
   proyección de la existente, y por eso no se desincroniza.
3. **Tasa el contenido con el inciso VI de ANEEL** (contato; classificação; quantidade de
   consumidores): es el **único** contenido mínimo escrito por un regulador en las cuatro
   regiones, así que es el esquema por defecto.
4. ⚠️ **MPL-2.0 en la UI es copyleft débil por FICHERO.** Modificar `web-app` obliga a
   publicar esos ficheros. Decirlo en la propuesta, no en la auditoría.

## Receta 255 — La **credencial de agente con lista de revocación** (`agent-credential-revocation`)

**Problema.** North America no resuelve el deber con una lista sino con **una credencial en la
puerta** (52 Pa. Code § 111.9: *«an agent shall display his identification badge»*), y una
credencial de plástico **no se puede dar de baja**: el cliente que la mira no sabe si sigue
vigente. Es el caso en que la Receta 254 no aplica, porque no hay padrón que proyectar.

**Piezas, todas verificadas en este pase:**
- [`digitalbazaar/vc-revocation-list`](https://github.com/digitalbazaar/vc-revocation-list) — **BSD-3-Clause** (`LICENSE`, 1.503 B, `667132317265`), 10 ★ — **el estado de revocación** de una credencial verificable.
- [`stripe/krl`](https://github.com/stripe/krl) — **MIT** (`LICENSE`, 1.075 B, `392ea27ac3e9`), 30 ★ — lista de revocación de claves en Go; **el modelo de lista compacta**.
- [`crtsh/crl_monitor`](https://github.com/crtsh/crl_monitor) — GPL-3.0, 58 ★ — **el vigilante** que detecta una lista caducada. ⚠️ **GPL-3.0: úsese como servicio separado, nunca enlazado.**
- [`apache/fineract`](https://github.com/apache/fineract) — **Apache-2.0** — el emisor: quien marca `is_active = 0` dispara la revocación.

**Cableado.**
1. La credencial física lleva un **QR que apunta a la credencial verificable**, no a una web.
2. `is_active = 0` en `fineract` **publica la entrada en la lista de revocación**: un bit en un
   mapa comprimido, que es justamente lo que `vc-revocation-list` implementa — se consulta sin
   revelar a quién se está consultando.
3. `crl_monitor` vigila que la lista se **refresque**: una lista de revocación que no se
   actualiza es exactamente el padrón desactualizado que esta puerta persigue.
4. 🔑 **Por qué esta receta existe: el sentido INTRUSO de la sonda `revocation list` resultó
   ser el componente del plano (`66-L6`).** PKI lleva treinta años resolviendo «dar de baja una
   credencial emitida a un tercero», que es este deber entero, abstraído.

## Receta 256 — La **puerta de licencias por familia** (`licence-ladder-family-aware`)

**Problema.** La escalera de licencias de esta KB adjudicó mal **3 de 13** ficheros en este
mismo pase, y los tres fallos fueron **silenciosos**: `grant=0` es indistinguible de «no hay
licencia». No es una receta de cliente: es la herramienta sin la cual las otras dos publican
licencias falsas.

**Piezas:** `curl` contra `raw.githubusercontent.com`, `grep -c` / `grep -cw`, `sha256sum`, y
la escalera de este pase (`compose/code/p66-roster-currency/`).

**Cableado, y cada paso viene de un defecto medido:**
1. **Peldaño de ORTOGRAFÍA antes del glob** — `LICENCE` británico (`mifos-x-field-officer-app`)
   y `license.txt` minúsculo (`bjorn2404`); **y el portador de la ASF `APACHE_LICENSETEXT.md`**,
   que es donde vive la concesión de `fineract` (`64-L3` + `65-L3` + `66`).
2. **Ancla en la FRASE DE CONCESIÓN, nunca en el nombre** — 8 de 13 ficheros tienen
   `grep -cw 'MIT'` = 0 y concesión válida.
3. **Las dos VOCES del verbo** — la ASF escribe *«licenses this file to you under»* (activa);
   una escalera que sólo busca *«licensed under»* (pasiva) declara a la ASF sin licencia.
4. **Primer-match-gana, lo más específico primero** — la MPL cita a la GPL; el orden es
   corrección, no estilo.
5. **Devuelve `UNKNOWN-FAMILY`, jamás un `0` desnudo** — un 0 significa dos cosas y una de
   ellas es «mi escalera no conoce esta familia».
6. **Y el contador `any=` se publica junto al `-w`**, porque `LIMITED` mete 2 falsos «MIT» en
   un fichero **BSD** (`vc-revocation-list`): **tercera familia con el portador `LIMITED`**,
   tras AGPL y GPL en `automotive`.

## Recetas del pase 65 (2026-12-23) — la puerta nº 38: **el esquema del padrón ya está tasado en una región, así que el modelo de datos se puede escribir ANTES de tener el dato**

Las tres recetas de este pase salen de una sola observación: **el deber de publicar el padrón
de agentes tiene tres arquitecturas incompatibles (principal / distribuidora / regulador), y
sólo Brasil ha TASADO el contenido mínimo.** Eso convierte a LATAM en la única región donde
el esquema es conocido de antemano, y a las otras tres en adaptaciones de ese esquema.

## Receta 251 — El **padrón de agentes con esquema tasado** (`agent-roster-schema-first`)

**Problema.** Dos regiones obligan a publicar la lista de agentes y ninguna publica un
esquema; sólo ANEEL tasa el contenido mínimo. Quien escriba el modelo de datos a partir del
deber nigeriano escribirá un PDF; quien lo escriba a partir del brasileño escribirá una tabla.

**Piezas, todas verificadas en este pase:**
- [`diegonerii/Dados-Abertos-Setor-Eletrico-Brasileiro`](https://github.com/diegonerii/Dados-Abertos-Setor-Eletrico-Brasileiro) — **MIT** (concesión `1`), 67 ★ — acceso a ANEEL/ONS/CCEE en Python. **Es el lector.**
- [`Mcp-Brasil/mcp-brasil`](https://github.com/Mcp-Brasil/mcp-brasil) — **MIT** (concesión `1`), 1.906 ★ — expone 70 APIs públicas brasileñas como herramientas MCP. **Es el carril del agente.**
- El contenido mínimo de **REN nº 1174 de 27/10/2026, inciso VI**: `a)` informações de contato; `b)` informações da atuação — classificação, quantidade de consumidores.

**Cableado.**
1. Define el esquema **a partir del inciso VI**, no a partir de la prosa: tres campos
   obligatorios (`contato`, `classificacao`, `quantidade_consumidores`) y un `agent_id`
   sintético, porque **la norma no obliga a un identificador estable** — esa es la primera
   laguna que encontrarás y conviene encontrarla en el esquema y no en producción.
2. `Dados-Abertos-Setor-Eletrico-Brasileiro` lee las fuentes de ANEEL; normaliza al esquema.
3. Publica el esquema como herramienta MCP con `mcp-brasil` como modelo de servidor, de modo
   que un agente pueda preguntar *«¿es X agente autorizado?»* y recibir una fila, no una web.
4. **Las otras tres regiones entran como ADAPTADORES sobre el mismo esquema**, exactamente
   como la `Receta 249` del `pase 64` hizo con la prueba de identidad: Nigeria aporta
   `principal_url` (cada principal publica en su web), India aporta `bc_agent_id` + sucursal
   de enlace, North America **no aporta fila ninguna** y se modela como ausencia explícita.

**Supuesto declarado.** El texto de REN 1174 se leyó en un **extracto de agregador legal**
(LegisWeb), no en el acto original de ANEEL: la política de red de esta sesión no resuelve
ningún host que no sea `github.com`. **El plazo de transición y la obligatoriedad de que la
lista esté en la web de la distribuidora NO están confirmados.** Es `G65-2`.

## Receta 252 — El **adaptador de localizador a padrón regulado** (`locator-to-roster-adapter`)

**Problema.** Hay localizadores genéricos buenos y permisivos, y ninguno sabe qué es un
agente regulado. Escribir el mapa desde cero es tirar 486 ★ de código probado.

**Piezas.**
- [`bjorn2404/jQuery-Store-Locator-Plugin`](https://github.com/bjorn2404/jQuery-Store-Locator-Plugin) — **MIT** (concesión `1`, en `license.txt` **minúsculo**), 486 ★, 222 forks — localizador sobre Google Maps, vivo (push 2024-12-22).
- Alternativa archivada y sólo como antecedente: [`googlearchive/js-store-locator`](https://github.com/googlearchive/js-store-locator) — Apache-2.0, 373 ★, **`archived: true`**.

**Cableado.** El plugin espera puntos con nombre y coordenadas. El padrón regulado aporta
**tres campos que el plugin no tiene y que son justamente los que dan valor jurídico**:
`estado_de_autorizacion` (vigente / inactivo / dado de baja), `fecha_de_inactivacion` y
`principal_al_que_pertenece`. Añádelos como campos propios y **renderiza el estado antes que
la distancia**: al cliente no le sirve el agente más cercano, le sirve el agente VIGENTE.
🔴 **India marca inactivo al BC con 60 días sin acceso ni transacción, así que un padrón sin
campo de estado es un padrón que miente a los dos meses.**

## Receta 253 — El **adjudicador de licencia anclado en la concesión** (`grant-anchored-licence-resolver`)

**Problema.** Esta casa ha adjudicado licencias por NOMBRE durante más de cien pases, y este
pase demuestra que el nombre falla en las **dos** direcciones.

**Cableado — escalera de cinco peldaños, en este orden:**
1. **Variar el CASO de la ruta** antes de declarar agotada la enumeración (`65-L3`):
   `LICENSE`, `license`, `LICENSE.txt`, `license.txt`, `LICENSE.md`, `license.md`, `COPYING`.
2. Si agota, **README** — y también en minúsculas (`readme.md`), que es donde falló `64-L3`.
3. Si agota, **manifiesto del paquete** (`package.json`, `bower.json`: `"license": "MIT"`).
4. **Adjudicar por FRASE**: `Permission is hereby granted` → MIT; `Apache License` → Apache;
   `waive|public domain` → **CC0/dominio público (RENUNCIA, no concesión)** — el peldaño que
   a mi propia escalera le faltaba al abrir el pase.
5. **Nunca** por `grep MIT`, ni siquiera con `-w`: el cuerpo canónico de la MIT **no se nombra
   a sí mismo**, y `LIMITED` fabrica el acierto.

**Controles obligatorios**, los dos plantados y corridos: un fichero que **debe** disparar
(sólo la frase de concesión) y un fichero que **no debe** disparar (contiene `MIT` como
palabra y no concede nada). **Sin el negativo, el peldaño 5 parece innecesario.**

## 🧭 Qué **no** proponer en este plano (medido en el pase 65)

- ❌ **Un «directorio de agentes» buscado por ese nombre.** `agent directory` devuelve el
  convenio de carpeta `.agents/` (355.779 ★) y catálogos de productos de IA. Siete sondas,
  `0` aciertos on-function. **Busca por el VERBO del deber o por el INSTRUMENTO.**
- ❌ **Partir de `business correspondent` como término de búsqueda.** 2 repos, 0 aciertos;
  9 y 0 en el `pase 64`. **Dos pases, misma conclusión.**
- ❌ **Un padrón central para Nigeria.** No existe el objeto: el deber es de cada principal en
  su propia web, y el regulador no publicaba lista descargable de super-agentes en oct. 2026.
- ❌ **Vender a North America una lista.** Allí el deber se cumple con una CREDENCIAL en la
  puerta y un aviso al Bureau of Consumer Services, no con un padrón.
- ❌ **Tratar el *BC Agent finder* de Bank of Baroda como referencia normativa.** Es
  **voluntario**: la norma india dice «*may*», no «*shall*».

## Recetas del pase 64 (2026-12-22) — la puerta nº 37: **la prueba del sub-agente es un ADAPTADOR POR REGIÓN sobre un núcleo único, porque el objeto de la prueba cambia y el acto no**

El `pase 63` dejó la regla: *«si el regulador mueve un NÚMERO, un modelo parametrizado
sirve a todas las jurisdicciones; si mueve un SIGNIFICADO, ninguno sirve a ninguna.»*
Esta puerta mueve **las dos cosas a la vez**, y por eso tiene **dos recetas y no una**:
el **acto** (comprobar, fechar, caducar) es un número y se parametriza; el **objeto**
(insignia, identificador, fila de registro, certificado) es un significado y se adapta.

## Receta 248 — El **reloj de latencia del agente** (`agent-dormancy-clock`)

**Qué resuelve.** El único requisito del plano que es un NÚMERO y es idéntico en forma
para las cuatro regiones: declarar inactivo a un sub-agente tras *N* días sin login ni
transacción, y exigir diligencia debida antes de reactivarlo.

**Cifra dura, medida:** **60 días consecutivos** sin login ni transacción financiera ni
no financiera (directrices RBI de BC, emitidas **15 dic 2026**, vigentes **1 abr 2027**).
Es la **única cifra** que alguna de las cuatro regiones pone sobre este deber.

**Cableado concreto:**

1. **Sustrato de padrón:** [`apache/fineract`](https://github.com/apache/fineract)
   (**Apache-2.0**, licencia en `APACHE_LICENSETEXT.md`). La jerarquía de oficinas y el
   *teller* ya modelan principal → agente → sub-agente. **No se añade tabla: se añade
   `last_activity_at` al empleado de oficina.**
2. **Reloj:** `p64-agent-attestation/agent_attestation.py` parametriza *N*; `N=60` es
   India, `N=∞` es Nigeria y Pensilvania (**no tienen umbral: se declara explícitamente,
   no se asume 60**).
3. **Señal de actividad:** el login del
   [`openMF/mifos-x-field-officer-app`](https://github.com/openMF/mifos-x-field-officer-app)
   (**MPL-2.0**, fichero `LICENCE`) **ya es** el evento que RBI define como «login». No
   hay que instrumentar nada nuevo: hay que **no descartar el que existe**.
4. **Reactivación:** gancho obligatorio a la Receta 249 antes de volver a poner
   `active = true`. 🔴 **La inactividad NO es cierre** (medido): un padrón que borre la
   fila al expirar el reloj implementa mal el deber.

🔴 **Lo que esta receta NO hace:** no decide si el agente es quien dice ser. Sólo decide
si **sigue estando**. Son dos deberes y el `pase 63` ya avisó de confundirlos.

## Receta 249 — El **adaptador de prueba por región** (`agent-proof-adapter`)

**Qué resuelve.** Que el objeto de la prueba es incompatible entre regiones (`T436`) y
sin embargo el acto —emitir, presentar, verificar, caducar— es el mismo.

**Interfaz única, cuatro implementaciones.** `verify(agent, jurisdiction) -> Proof`:

| Jurisdicción | Implementación | Repos concretos |
|---|---|---|
| **North America** | `BadgeProof{photo, full_name, supplier, phone}` — 🔴 **verificación HUMANA, no criptográfica**: lo único que el software puede hacer es EMITIRLA y registrar que se emitió | [`credo-ts`](https://github.com/digital-credential-frameworks/credo-ts) (Apache-2.0) sólo como emisor + almacén de la foto |
| **EMEA** | `NationalIdProof{bvn, nin}` + **comprobación NEGATIVA** | [`fsi-sandbox/bvn-verifier-client-app-js`](https://github.com/fsi-sandbox/bvn-verifier-client-app-js) (**MIT**, 1.085 B) para el BVN; [`arnavanuj/kyc-adverse-agent`](https://github.com/arnavanuj/kyc-adverse-agent) (**MIT**) para medios adversos |
| **APAC** | `RegistryRowProof{iba_id, bank_authorisation, last_activity}` | [`apache/fineract`](https://github.com/apache/fineract) como padrón + Receta 248. 🔴 **El portal IBA no tiene API pública medida: `G64-3`** |
| **LATAM** | `CertificateRosterProof{rfc, cert_chain, filed_at}` con **≥ 10 días hábiles** de antelación | [`askar`](https://github.com/digital-credential-frameworks/askar) (Apache-2.0) para custodia de clave; 🔴 **cero oferta que hable AUDI: `G64-4`** |

**La pieza que hace que esto no sea reescritura:** las cuatro implementaciones emiten la
misma credencial verificable con
[`credo-ts`](https://github.com/digital-credential-frameworks/credo-ts) y, donde hace
falta divulgación selectiva —probar «soy sub-agente autorizado» sin abrir el expediente—,
[`anoncreds/anoncreds-rs`](https://github.com/anoncreds/anoncreds-rs) (Apache-2.0).
**Toda la pila es Apache-2.0 o MPL-2.0: embarcable en los términos de esta KB.**

🔴 **Advertencia de licencia, por fila:** la pila del sustrato es limpia; **3 de los 13
agentes del plano no tienen fichero de licencia**, incluido el de 824★. **No entra ninguno
de los tres en esta receta.**

## Receta 250 — **Re-apuntar `BulkRegistration` al padrón de agentes** (`agent-roster-repoint`)

**Qué resuelve.** El hallazgo de `verticals/solutions.md`: la plataforma del sector **ya
tiene** un subsistema de documento de identidad y está enchufado al **cliente**.

**Medida que la justifica:** en `EnAccess/micropowermanager` (**MIT**, 1.075 B
`faa4d3a57182`), `agent` = 358 y `agent kyc` = **0**. Las dos mitades nunca se tocan.

**Cableado:**

1. El plugin `BulkRegistration` ya acepta una columna de documento de identidad
   (verificado: existe el fixture
   `src/backend/app/Plugins/BulkRegistration/Test/Feature/test-files/test.csv`).
2. Se instancia un **segundo** destino del mismo plugin cuyo sujeto es el **agente**, no
   el cliente — misma validación, otro padrón.
3. El campo de documento se resuelve por región con la Receta 249.
4. El reloj de la Receta 248 cuelga del login del agente, que la plataforma ya registra.

🥇 **Es integración y no reescritura, y es la cuarta puerta consecutiva en que esta
plataforma lo permite.** ⚠️ **Pero el fixture es UN fichero de test**: que el plugin
acepte la columna **no prueba que la valide**. `G64-5`: no se leyó el validador.

## 🧭 Qué **no** proponer en este plano (medido en el pase 64)

- 🔴 **No proponer un `AgentCredential` con `photo` como esquema único.** Es la prueba de
  North America y es **inútil** en México, donde se presenta una cadena de certificación.
- 🔴 **No proponer los cuatro agentes de identidad de IA** (`agntcy/identity`,
  `attestix`, `nit-sdk`, `recommend-agentic-trust-layer`) para este deber. Son reales,
  vivos y Apache/MIT, y **el «agente» cuya identidad acreditan es un proceso**, no una
  persona con un POS. Es el `#408` del censo de ruido.
- 🔴 **No proponer `FaceOnLive/IDV-Agent`** pese a sus 824★: sin fichero de licencia y con
  el código completo tras *«on approval»* en repositorio privado.
- 🔴 **No proponer `gridsingularity/gsy-e`** en una entrega de cliente: **AGPL-3.0**
  (34.522 B · `4df3c306ddda`), medido en este pase.
- 🔴 **No prometer verificación automática del padrón indio:** el portal IBA no tiene API
  pública medida (`G64-3`). Lo que se puede prometer es **mantener la fila y el reloj**.


## Recetas del pase 63 (2026-12-18) — la puerta nº 36: **la forma de la cascada es un PARÁMETRO, y por eso un solo núcleo sirve a las cuatro regiones**

**Regla del plano, antes de las recetas.** Las formas vistas en 35 puertas van de
*construir* (1-24) a *adoptar un modelo de datos junto con su historial de correcciones*
(35).

🥇 **Aquí aparece la decimotercera: ADOPTAR UNA FORMA PARAMETRIZADA Y DEJAR QUE EL
REGULADOR FIJE LOS PARÁMETROS.** No se adopta código que hace lo que el deber pide; se
adopta una estructura cuyos **argumentos** son exactamente las variables que las cuatro
regiones mueven. **Funciona porque ninguna de las cuatro escribe una aritmética** (`T435`):
lo que varía es un número, no un significado.

## Receta 246 — El **núcleo de cascada parametrizado** (`cascade-commission-kernel`)

**El problema, medido, no supuesto** (19 artefactos sondeados, este pase):

| Pieza | Qué aporta | Qué NO aporta |
|---|---|---|
| [`nepster-web/php-mlm-matrix`](https://github.com/nepster-web/php-mlm-matrix) · **MIT**, `LICENSE.md`, 1.098 B, `68c5bf1ff7aa`, **sin reserva leída**, `master`, refs=7 | 🥇🥇🥇 **LA FORMA, y con anchura y profundidad como ARGUMENTOS**: `new Matrix(3, 2)`, `getDepth()`, `getPow()`, tests y esquema MySQL. `php >=7.2`, **sin framework** | El dinero, la comisión, el kWh, el token STS, la identidad del agente |
| [`EnAccess/micropowermanager`](https://github.com/EnAccess/micropowermanager) · **MIT**, 1.076 B, `220c78efbfee`, **sin reserva leída**, `main`, refs=1.061 | 🥇 **La cuenta del comercio entera y en producción** (`pase 62`), sobre `php ^8.5` / `laravel/framework ^12.0` | 🔴 **La JERARQUÍA: `sub-agent` = 1, `super-agent` = 0, `parentAgent` = 0, medidos este pase. Profundidad 1 y ni un súper-agente** |
| [`jobmetric/laravel-affiliate`](https://github.com/jobmetric/laravel-affiliate) · **MIT**, `LICENCE.md`, 1.098 B, `a51405f870c5`, **sin reserva leída**, `master` | 🥇 **El ÚNICO paquete Laravel de comisión instalable al lado de la plataforma del sector**: `php >=8.0.1`, `laravel/framework >=9.19` | La forma del plan; no declara profundidad |
| [`zanehu-ai/pg-ai-payment-guardrails`](https://github.com/zanehu-ai/pg-ai-payment-guardrails) · **MIT**, 1.064 B, `a78d4e95a645`, **sin reserva leída**, `main` *(del `pase 62`)* | 🥇 **El candado**: bloqueo de fila por transacción y FIFO estricto en PostgreSQL | Cualquier semántica de cascada; **profundidad: n/a, no es un árbol** |
| [`Eomaxl/Double-Entry-Ledger-Engine`](https://github.com/Eomaxl/Double-Entry-Ledger-Engine) · **Apache-2.0**, 11.357 B, `d5367c8d6ce2`, **sin reserva leída**, `main` *(del `pase 62`)* | **Partida doble estricta multidivisa**: sostiene el pasivo del súper-agente y el del sub-agente **sin netearlos** | La forma del árbol; **profundidad: n/a, sostiene cuentas y no niveles** |
| [`codesphere-u/agentfloat-opt`](https://github.com/codesphere-u/agentfloat-opt) · **MIT**, 1.116 B, `787081917c24`, **sin reserva leída**, `main` | 🥇 **El rebalanceo de float del nodo**, con modelo *newsvendor* exacto y sin dependencias | El reparto; no es un árbol |

**El cableado, explícito.**

1. 🔴 **NO se escribe un árbol.** `php-mlm-matrix` ya lo es, es MIT y está en Packagist:
   `composer require nepster-web/php-mlm-matrix`. Es, de los cinco artefactos del plano
   que nombran una FORMA, **el único con fichero de licencia**.
2. **El PERFIL DE JURISDICCIÓN es una tabla, no una rama de código.** Una fila por
   jurisdicción con `(profundidad, anchura_min, tope_tasa, comision_habilitada)`:

   | Perfil | `profundidad` | `anchura_min` | `tope_tasa` | `comision_habilitada` | Fuente |
   |---|---|---|---|---|---|
   | `NG-CBN` | **1** | **50** | — | sí | Guidelines 6 oct 2025, en vigor 1 abr 2026 |
   | `IN-RBI` | **1** | — | — | sí, **revisable por comité** | RBI/2026-27/332 y /333, en vigor 1 abr 2027 |
   | `ZA-NERSA` | sin cambio | — | ⚠️ **pendiente: 12 meses desde la EPP** | sí | Gazette 55257, Notice 7852, 28 ago 2026 |
   | `US-PA` / `US-NY-propuesto` | **0** | — | — | 🔴 **no** | 52 Pa. Code Cap. 111; NY S.3143 |

3. **`micropowermanager` aporta la CUENTA de cada nodo, no la jerarquía.** Su
   `sub-agent` = 1 se midió este pase. Lo que se añade es el **enlace padre** y nada más:
   el saldo, la comisión, el neteo en el recibo y el `risk balance` ya existen.
4. **Los DOS pasivos del nodo intermedio van en `Double-Entry-Ledger-Engine`** — lo que
   el súper-agente debe a la empresa y lo que la empresa debe al súper-agente — **sin
   netear hasta el recibo**, exactamente como el `pase 62` estableció para un solo nivel.
5. **`pg-ai-payment-guardrails` hace ATÓMICO el recorrido del árbol.** Un reparto en
   cascada lee N saldos y escribe N: sin bloqueo de fila, dos ventas concurrentes
   duplican la comisión del padre. **Este componente se cablea por corrección, no por
   comodidad** — misma razón que en la Receta 244, con N veces más superficie.
6. **`agentfloat-opt` se ejecuta POR NODO, no por red.** Cada nodo del árbol tiene su
   propio problema de caja-contra-e-float; el *newsvendor* no se agrega hacia arriba.

🔴 **Dos reglas de integración que NO son opcionales, y las dicta la medida, no el gusto:**
- **La profundidad se CONFIGURA, nunca se codifica.** `Matrix(anchura, profundidad)` es
  un constructor: Pensilvania es `profundidad = 0` y Nigeria `profundidad = 1` **en la
  misma instalación**. Un `if (pais == 'NG')` convierte el perfil en una bifurcación
  permanente.
- **Ningún artefacto del plano declara su profundidad** (`0` de `19` READMEs). **El
  número lo pone el perfil, y el perfil cita la norma.** Si la fila del perfil no tiene
  fuente, el reparto no es defendible ante el regulador que lo revise.

## Receta 247 — El **conmutador de profundidad cero** (`depth-zero-switch`)

**Para qué.** North America es la única región donde el regulador **energético** escribe
sobre el agente, y escribe para **aplanar y abolir**: 52 Pa. Code Cap. 111 define
«agente» como *«an employee, a representative, an independent contractor or a vendor»* —
todos son agentes del proveedor— y **NY S.3143** prohibiría pagar *«a commission or other
incentive-based compensation … for residential service»*.

**El cableado.**

1. **`profundidad = 0` NO es un caso especial: es el caso degenerado del mismo
   constructor.** `Matrix(anchura, 0)` produce un árbol de un nivel, que es exactamente
   la figura jurídica de Pensilvania: no hay sub-agente porque todo el mundo cuelga del
   proveedor.
2. **`comision_habilitada = false` apaga el módulo de reparto, no lo desinstala.** El
   registro de atribución (quién inscribió a quién) **sigue siendo obligatorio** en
   Delaware (tít. 26 §3001: identificación, horario de puerta a puerta y verificación de
   antecedentes penales del agente) aunque no se pague nada por él.
3. **El mismo despliegue sirve a los dos lados del Atlántico.** Lo que cambia entre
   Lagos y Harrisburg es **una fila de la tabla de perfiles**, no una rama del repositorio.

🥇 **Por qué esta receta existe y la del `pase 62` no pudo existir:** allí el mismo
sustantivo nombraba dos objetos incompatibles y ningún modelo único servía. Aquí las
cuatro regiones discuten **el mismo objeto** —el árbol— y sólo difieren en sus
**dimensiones**. 📌 **La pregunta a hacerse antes de diseñar cualquier plano futuro:
¿el regulador está moviendo un número o un significado?**

🔴 **Lo que esta receta NO resuelve, dicho aquí:** las seis piezas on-function que
implementan `binary`, `unilevel`, `upline` y `downline` **no tienen licencia** (siete
grafías → 404 en las seis). **El plan de compensación concreto — qué cobra el padre
cuando vende el hijo — hay que escribirlo.** El árbol se adopta; la aritmética, no, y
tampoco la escribe ningún regulador.

## Recetas del pase 62 (2026-12-18) — la puerta nº 35: **no construir la cuenta del comercio, sino ADOPTAR LA QUE LLEVA SEIS AÑOS CORRIGIÉNDOSE y construir sólo la jerarquía que le falta**

**Regla del plano, antes de las recetas.** Las formas vistas en 34 puertas van de
*construir* (1-24) a *adoptar una especificación que existe en abierto bajo MIT pero no
es código* (34).

🥇 **Aquí aparece la duodécima, y es la primera que mira HACIA DENTRO:
ADOPTAR UN MODELO DE DATOS JUNTO CON SU HISTORIAL DE CORRECCIONES.** En las 34
anteriores «adoptar» significó tomar código ajeno o un diseño ajeno. Aquí se adopta algo
más barato y más raro: **seis años de migraciones que ya cometieron y deshicieron los
errores que nosotros íbamos a cometer** — y estaba en un repositorio que esta KB ya tenía
catalogado.

## Receta 244 — El **libro de la contraparte** (`merchant-counterparty-ledger`)

**El problema, medido, no supuesto** (índices de `search/code` y sondas de este pase):

| Pieza | Qué aporta | Qué NO aporta |
|---|---|---|
| [`EnAccess/micropowermanager`](https://github.com/EnAccess/micropowermanager) · **MIT**, 1.076 B, `220c78efbfee`, **sin reserva leída**, `main`, refs=1.060 | 🥇🥇🥇 **La cuenta del comercio ENTERA y en producción**: `Balance` + `Commission` separados, `risk balance` que **bloquea la venta**, neteo en el recibo, y el rastro de migraciones 2020→2026 | 🔴 **La JERARQUÍA: `sub-agent` = 1.** No hay súper-agente ni sub-distribuidor |
| [`Eomaxl/Double-Entry-Ledger-Engine`](https://github.com/Eomaxl/Double-Entry-Ledger-Engine) · **Apache-2.0**, 11.357 B, `d5367c8d6ce2`, **sin reserva leída**, `main` | 🥇 **Partida doble estricta, inmutable, multidivisa (Go)**: el primitivo que soporta DOS pasivos enfrentados sin netearlos antes de tiempo | El kWh, el token STS, el cliente |
| [`zanehu-ai/pg-ai-payment-guardrails`](https://github.com/zanehu-ai/pg-ai-payment-guardrails) · **MIT**, 1.064 B, `a78d4e95a645`, **sin reserva leída**, `main` | 🥇 **El candado**: bloqueo de fila por transacción única y FIFO estricto en PostgreSQL — lo que hace que el techo de riesgo sea ATÓMICO y no una condición de carrera | Cualquier semántica de comisión |
| [`neverundo/aact`](https://github.com/neverundo/aact) · **MIT**, 1.063 B, `99c06d115519`, **sin reserva leída**, `master` | Atribución y liquidación de comisiones a varios negocios, autoalojado | El techo de riesgo; el raíl |
| [`bamideleadedeji/pos-terminal-reconciliation`](https://github.com/bamideleadedeji/pos-terminal-reconciliation) · **MIT**, 1.073 B, `6119ffa3e4f4`, **sin reserva leída**, `master` | **Conciliación diaria caja↔float** (Streamlit/Python): justo el artefacto que el borrador de Trinidad y Tobago exige DIARIAMENTE | El kWh |
| [`iwtglobal/agent-banking-float-management`](https://github.com/iwtglobal/agent-banking-float-management) · **MIT**, 1.078 B, `77fc20e17ee8`, 🔴 **reserva en README: «Educational material only»**, `master` | El **vocabulario** del plano: e-float vs cash float, rebalanceo por súper-agentes | 🔴 **Cualquier línea de código: 11 de 11 sondas → 404. Es PROSA** |

**El cableado, explícito.**

1. **`micropowermanager` NO se reimplementa: se LEE PRIMERO.** Antes de escribir una
   línea, ejecutar sobre él las cinco migraciones del rastro
   (`create_agent_balance_histories` 2020-07-13 → `remove_duplicate_agent_balance_histories`
   2026-07-30). **Son la lista de los errores que ya se pagaron.** En particular:
   un solo campo de saldo (no «due» redundantes), un solo histórico (sin duplicados), y
   la comisión acreditada como campo **del recibo**, no del agente.
2. **`Double-Entry-Ledger-Engine` sostiene los DOS pasivos** — `Balance` (el agente debe
   a la empresa) y `Commission` (la empresa debe al agente) — **como cuentas distintas y
   con el invariante de no netearlas hasta el recibo**.
3. **`pg-ai-payment-guardrails` hace ATÓMICO el techo de riesgo.** El `risk balance` de
   `micropowermanager` rechaza la venta con *«Risk balance exceeded»*; sin bloqueo de
   fila, dos ventas concurrentes lo atraviesan. **Este es el único componente que hay que
   cablear por razones de corrección, no de comodidad.**
4. **`bamideleadedeji/pos-terminal-reconciliation` cubre el deber de LATAM** (borrador de
   Trinidad y Tobago: conciliación **diaria** del fideicomiso contra el e-float) y el de
   **North America** (LIHEAP: conciliación en 30 días y devolución del saldo acreedor).
5. **Lo único que se CONSTRUYE es la jerarquía** (`sub-agent` = 1 en toda la plataforma):
   súper-agente, sub-distribuidor, y el reparto de comisión en cascada.

🔴 **Dos reglas de integración que NO son opcionales, y las publica el propio autor:**
- **La comisión se almacena como fracción 0–1.** Escribir `10` por «10 %» da **1000 %**.
  Validar en el borde, no en la UI.
- **El signo del saldo cambió de significado en 0.1.34.** Cualquier carga de datos
  anteriores debe invertirlo explícitamente.

## Receta 245 — El **conmutador de raíl** (`rail-aware-counterparty`)

**La receta que sale del `T432`, y es de arquitectura, no de componentes.**

Dado que *«the agent never holds that money»* cuando el cliente paga desde su teléfono,
**la cuenta del comercio debe ser una capa CONMUTABLE, no un supuesto del dominio**:

1. **Raíl en efectivo** (Nigeria, Sudáfrica, redes PAYGo): se instancia el libro de la
   Receta 244 **completo**, con techo de riesgo y neteo.
2. **Raíl digital** (Kerala/KSEBL por monedero en app, pagos *mobile money* directos):
   **la contraparte no se instancia en absoluto.** No es una cuenta a cero: es una cuenta
   que **no debe existir**, porque crearla fabrica un pasivo que nadie tiene.
3. **El conmutador se decide por RAÍL, nunca por país** — un mismo país opera los dos a
   la vez, y `micropowermanager` lo demuestra dentro de una sola instalación.
4. **`CharlesMfouapon/agentic-liquidity-router`** (**Apache-2.0**, 11.357 B,
   `c71d239df917`, **sin reserva leída**) es el componente natural del lado digital:
   enruta valor entre raíles de *mobile money* y observa tarifas en tiempo real.
   ⚠️ **2★ y sin pruebas publicadas: evaluar, no adoptar a ciegas.**

📌 **Quien modele la contraparte como constante del dominio escribirá software correcto
en Lagos e incorrecto en Kerala, y el error no se verá hasta que los saldos fantasma no
cuadren.**

## Recetas del pase 61 (2026-12-18) — la puerta nº 34: **adoptar DOS bibliotecas de fuera del sector, adoptar una ESPECIFICACIÓN QUE SÓLO EXISTE COMO PROSA, y construir únicamente la MÁQUINA DE ESTADOS que un contrato de bienestar ya dejó numerada**

**Regla del plano, antes de las recetas.** Las formas vistas en 33 puertas: *construir*
(1-24), *adoptar y energizar* (25), *adoptar el continente y construir el criterio* (26),
*negociar o reimplementar* (27), *adoptar las dos puntas y construir la costura* (28),
*adoptar la pila entera y construir la tabla* (29), *adoptar un libro mayor de fuera del
sector y construir la procedencia* (30), *adoptar dos piezas de dos sectores ajenos y
construir sólo el vocabulario* (31), *adoptar un patrón —no un repositorio— y construir
contra una especificación que aún no existe* (32), *adoptar la mitad industrializada y
construir la que su autor dejó vacía* (33).

🥇 **Aquí aparece la undécima, y es nueva en una dimensión que no se había usado:
ADOPTAR UNA ESPECIFICACIÓN QUE EXISTE EN ABIERTO Y BAJO MIT PERO QUE NO ES CÓDIGO.** En
las 33 anteriores, «adoptar» siempre significó ejecutar bytes ajenos. Aquí tres
repositorios MIT describen la puerta entera y **22 sondas de ruta prueban que no hay nada
que ejecutar**. Se adopta el **diseño**, con su licencia, y se escribe el código propio.

## Receta 243 — El **guardia del doble cobro** (`double-claim-guard`), a tres bandas

**El problema, medido, no supuesto** (índices de `search/code` y sondas de este pase):

| Pieza | Qué aporta | Qué NO aporta |
|---|---|---|
| [`moonetix/referral-engine`](https://github.com/moonetix/referral-engine) · MIT, 1.065 B, `3573d02710c5`, `main`, refs=6 | 🥇 **El primitivo exacto del remedio legal**: libro *append-only* donde *«a reversal takes back exactly that commission and nothing more»*, con **`uncollected`** y saldo `{pending, available, total, uncollected}` | El instrumento al portador; el kWh; el comercio |
| [`tt8r8z2vfd-glitch/payment-reconciliation-engine`](https://github.com/tt8r8z2vfd-glitch/payment-reconciliation-engine) · MIT, 1.074 B, `324fa2a7acef`, `main` | 🥇 **El cotejo de dos caras que no cuadran**: enlace reversión↔abono (*«Only the debit is retired»*), 400 filas contra **un abono por lote**, desplazamiento de día de liquidación | La TERCERA cara: el comercio redentor |
| [`iwtglobal/voucher-channel-inventory-allocation`](https://github.com/iwtglobal/voucher-channel-inventory-allocation) · MIT, 1.078 B, `77fc20e17ee8`, `main` | 🥇🥇 **La ESPECIFICACIÓN del invariante**: *«a central ledger ensures the same PIN or serial cannot be sold twice»*, *global pool* + reservas por canal + *atomic commit* | 🔴 **Cualquier línea de código: 6 de 6 sondas → 404. Es prosa** |
| [`iwtglobal/gift-card-reseller-stock-returns`](https://github.com/iwtglobal/gift-card-reseller-stock-returns) · MIT, 1.078 B, `77fc20e17ee8`, `main` | 🥇 **El caso del plano, por escrito**: *«A distributor may also have already paid commission to the sub-dealer who now wants their money back»* | 🔴 Ídem: 10 de 10 sondas → 404. ⚠️ Y su README reserva *«Educational material only»* |
| [`EnAccess/micropowermanager`](https://github.com/EnAccess/micropowermanager) · MIT, 1.076 B, `220c78efbfee`, `main` | El cliente, el kWh, el token STS — sigue siendo el sistema de registro | 🔴🔴 **`chargeback` 0, `clawback` 0, `recoup` 0, `refund` 2** |
| [`odoo/odoo`](https://github.com/odoo/odoo) · MIT, 43.529 B, `abc09dad5f84`, rama `20.0` | `refund` 2.404, `reversal` 368, `settled` 186: el asiento contable del lado del libro | 🔴🔴 **`chargeback` 0, `clawback` 0, `recoup` 0** |

**El cableado, explícito.**

1. **`micropowermanager`** no se toca: sigue siendo el sistema de registro del cliente y
   del kWh, y expone `customer_id` y el histórico de recargas.
2. **`voucher-channel-inventory-allocation`** se adopta **como especificación escrita**,
   citándola en el ADR: el invariante *un serial, una venta* con **pool global + reservas
   por canal + commit atómico en el momento de la venta**. No se importa: se implementa.
   ⚠️ **Su licencia MIT cubre el texto; el README del repositorio hermano reserva
   *«Educational material only»*, así que el ADR debe citar el DISEÑO y no copiar prosa.**
3. **`referral-engine`** (MIT) se adopta **como libro mayor del recobro**, no como motor
   de referidos. El mapeo es uno a uno con el remedio de Pensilvania:
   - su `commission` → **el importe pagado al comercio redentor**;
   - su `reversal` enlazada a la ganancia que la produjo → **la anulación del cobro
     concreto**, no un ajuste global;
   - su **`uncollected`** → **el saldo que las «tres cartas de requerimiento» no
     recuperaron**;
   - su `{pending, available}` → **la ventana de liquidación** antes de que el dinero
     salga, que es el único momento barato para detener el segundo cobro.
4. **`payment-reconciliation-engine`** (MIT) se adopta **como motor de cotejo** entre el
   extracto del canal y el libro del obligado, aprovechando tal cual su enlace
   reversión↔abono y su tratamiento de **un abono por lote frente a N filas**, que es
   exactamente la forma en que un PayPoint liquida.
5. **Lo que hay que ESCRIBIR, y es poco porque ya está numerado.** La máquina de estados
   del recobro, tomada del *Vendor Agreement* de LIHEAP de Pensilvania (⚠️ leído por
   extracto, host rehusado — ver `T431`):

   ```
   DUPLICADO_DETECTADO        --(reloj: 30 días desde el DESCUBRIMIENTO, no desde el pago)-->
   REQUERIDO_1 -> REQUERIDO_2 -> REQUERIDO_3   (tres cartas, numeradas por la norma)
            |                                   |
            v                                   v
   DEVUELTO_POR_CHEQUE                 NETEADO_CONTRA_SIGUIENTE_PAGO
                                        (recoupment: reduce el próximo abono
                                         hasta agotar el saldo; el remanente
                                         es exactamente `uncollected`)
   ```

   Y **una regla de exclusión que es una restricción de modelo de datos, no una opción**:
   el beneficiario **no puede ser destinatario ni pagador** de la corrección — *«LIHEAP
   recipients cannot be billed … as a result of a vendor's failure to comply»*. 🔴 **Un
   `RecoveryEvent` con campo `payee = customer` es ilegal en esta región.** Es la segunda
   puerta consecutiva en que el beneficiario está excluido por escrito (`pase 60`,
   North America), así que **se promueve a invariante del esquema y no a validación de
   formulario.**
6. **El paso previo que ninguna otra región tiene, y que hay que poner PRIMERO**: la guía
   federal de la ACF separa los **pagos de crisis** de los **duplicados verdaderos** antes
   de reclamar nada. 🥇 **Un motor que trate todo segundo pago como duplicado reclamará
   contra pagos de emergencia legítimos. El clasificador va ANTES del libro de recobro.**

**Lo que esta receta NO resuelve, dicho y no disimulado:**

- **La tercera cara sigue sin pieza abierta.** Ninguno de los 13 artefactos modela el
  **comercio redentor como contraparte con cuenta propia**. `hotspot-ledger` es el único
  que lo hace —reparto 55/35/10 con maduración a 72 h— y **no tiene licencia** (7 grafías
  + 2 rutas + sin campo `license` en `backend/package.json`), así que no es embarcable.
  **Es el hueco que un cliente paga.**
- **El Reino Unido no tiene procedimiento que implementar**, sólo cuantía litigada
  (`T431`). La receta se vende allí como **gestión de riesgo**, no como cumplimiento.
- **En Brasil y en la mitad eléctrica de Corea la receta no tiene comprador**, porque el
  beneficio no viaja por un tercero. **Decirlo es parte del entregable.**

## Recetas del pase 60 (2026-12-18) — la puerta nº 33: **adoptar la ANULACIÓN de una ERP generalista, la ANULACIÓN SIN TITULAR de un protocolo de encuestas anónimas, y construir sólo el ENLACE entre el vale muerto y el vale nuevo**

**Regla del plano, antes de las recetas.** Las formas vistas en 32 puertas: *construir*
(1-24), *adoptar y energizar* (25), *adoptar el continente y construir el criterio* (26),
*negociar o reimplementar* (27), *adoptar las dos puntas y construir la costura* (28),
*adoptar la pila entera y construir la tabla* (29), *adoptar un libro mayor de fuera del
sector y construir la procedencia* (30), *adoptar dos piezas de dos sectores ajenos y
construir sólo el vocabulario* (31), *adoptar un patrón —no un repositorio— y construir
contra una especificación que aún no existe* (32). 🥇 **Aquí aparece la décima: ADOPTAR
LA MITAD QUE YA ESTÁ INDUSTRIALIZADA Y CONSTRUIR LA MITAD QUE SU PROPIO AUTOR DEJÓ
VACÍA** — porque la medición dice que Odoo tiene `voided` **210** y `reissue` **3**, así
que la anulación se adopta y la reemisión se escribe.

## Receta 241 — El **enlazador de reemisión** (`reissue-linker`), la mitad vacía de la puerta nº 33

**El problema, medido, no supuesto** (`verticals/solutions.md`, índice de `search/code`):

| Pieza | `voided` | `reissue` | Qué aporta | Qué NO aporta |
|---|---|---|---|---|
| [`odoo/odoo`](https://github.com/odoo/odoo) · MIT, 43.529 B, `abc09dad5f84`, rama `20.0` | **210** | **3** | Anulación industrializada, `replacement` 164, `expiry` 663 | 🔴 El enlace original→sustituto, y el portador anónimo |
| [`jaykrishna316/PAAP`](https://github.com/jaykrishna316/PAAP) · MIT, 1.057 B, `75054b6a08e1`, `main` | n/a | n/a | 🥇 ***Nullifiers* con ámbito = anulación SIN TITULAR**; emisión ciega | Nada del dominio energético: habla de encuestas |
| [`boundlessend/promos_api`](https://github.com/boundlessend/promos_api) · Apache-2.0, 11.357 B, `c71d239df917`, `main` | n/a | n/a | 🥇 **Snapshot del código dentro de la activación** + ventanas de validez + historial | El vale al portador; el kWh |
| [`EnAccess/micropowermanager`](https://github.com/EnAccess/micropowermanager) · MIT, 1.076 B, `220c78efbfee`, `main` | **0** | 1 | El kWh, el cliente *offgrid*, el token STS | 🔴🔴 **Todo el ciclo de reemisión** |

**El cableado, explícito.**

1. **`micropowermanager`** sigue siendo el sistema de registro del cliente y del kWh.
   No se toca. Expone `customer_id` y el histórico de recargas.
2. **`promos_api`** (Apache-2.0) se adopta **como emisor**, no como motor de promociones:
   su `activation` con **snapshot** es exactamente el registro inmutable que exige una
   reemisión —*«qué decía el vale original en el momento en que se anuló»*—, y sus
   **ventanas de validez** ya modelan la caducidad de 30 a 90 días que el esquema
   británico impone sobre el papel.
3. **`PAAP`** (MIT) aporta la única primitiva que nadie más tiene: el ***nullifier***.
   Al emitir el vale se deriva un nullifier con ámbito; **anular el original es publicar
   su nullifier**, y el comercio redentor comprueba la lista de gastados **sin saber
   quién tiene el papel**. 🥇 **Es la solución correcta al problema de que el deber
   obliga a invalidar un instrumento cuyo tenedor es desconocido por definición.**
4. **Lo que se CONSTRUYE —y es pequeño— es una sola tabla y una sola invariante:**

```sql
-- La mitad vacía de la puerta nº 33. Todo lo demás se adopta.
CREATE TABLE reissue_link (
  original_voucher_id  TEXT NOT NULL,          -- el vale muerto
  replacement_id       TEXT NOT NULL,          -- el vale nuevo
  cause                TEXT NOT NULL CHECK (cause IN ('lost','stolen','expired')),
  original_nullifier   TEXT NOT NULL,          -- PAAP: publicado = anulado
  redeemed_before_void BOOLEAN NOT NULL,       -- la comprobación del proveedor britanico
  original_snapshot    JSONB  NOT NULL,        -- promos_api: que decia el original
  scheme_year_end      DATE   NOT NULL,        -- 2027-03-31 en el ano de esquema 16
  UNIQUE (original_voucher_id),                -- un solo sustituto por original
  CHECK  (replacement_id <> original_voucher_id)
);
-- INVARIANTE DEL DEBER: exactamente UNO de los dos puede canjearse, nunca ambos,
-- nunca ninguno mientras scheme_year_end no haya pasado.
```

🔴 **`redeemed_before_void` no es un detalle: es el orden de las operaciones que el
obligado publica.** Primero se comprueba si el original fue canjeado; **sólo si no lo
fue** se cancela y se emite el sustituto. Invertir los dos pasos permite que el portador
canjee el original mientras el sustituto ya existe, que es el fraude exacto que la puerta
nº 33 abre.

**Lo que esta receta NO puede prometer, y se declara:** el libro de reglas de
conciliación de los años 16-20 del esquema **sigue anunciado y ausente** (`pase 59`), y
este pase **no pudo re-verificarlo contra fuente primaria** (`G60-2`, `G60-3`). La tabla
se diseña para que la regla que falte entre como **predicado sobre `reissue_link`**, no
como cambio de esquema.

## Receta 242 — El **asignador de sustituto único**, adoptado de un HERBARIO

🥇🥇 **La pieza se adopta de `netcodermike/herbarium-duplicate-exchange`** (sin fichero
de licencia, 7 sondas en `main` — **luego NO se embarca el código, se embarca el
patrón**), cuyo cómputo es isomorfo al que hace falta: *«reservar exactamente un vale por
solicitud, prioridad por orden de llegada, desempate por código de colección, y las
existencias previas cuentan como cumplidas»*.

**Traducción término a término, que es toda la receta:**

| Herbario | Puerta nº 33 |
|---|---|
| *accession* solicitada | beneficiario que declara pérdida o robo |
| *spare herbarium sheet* | presupuesto de vales de sustitución del año de esquema |
| *«one voucher per accession»* | **un solo sustituto por original** (`UNIQUE` de la receta 241) |
| prioridad por orden de llegada | orden de la declaración de pérdida |
| existencias previas = cumplidas | 🥇 **vale ya canjeado = NO procede sustituto** |

🔴 **Advertencia de licencia, en la misma línea:** ese repositorio **no tiene fichero de
licencia en ninguna de las siete grafías**, así que **no se copia una línea**. Lo que se
adopta es el **patrón de asignación**, que no es objeto de copyright; el código se
reimplementa sobre `promos_api` (Apache-2.0), que sí concede.

## Recetas del pase 59 (2026-12-18) — la puerta nº 32: **adoptar el libro mayor de la AYUDA HUMANITARIA y aislar la regla que el regulador todavía no ha escrito**

**Regla del plano, antes de las recetas.** Las formas vistas en 31 puertas:
*construir* (1-24), *adoptar y energizar* (25), *adoptar el continente y construir el
criterio* (26), *negociar o reimplementar* (27), *adoptar las dos puntas y construir
la costura* (28), *adoptar la pila entera y construir la tabla* (29), *adoptar un
libro mayor de fuera del sector y construir la procedencia* (30), *adoptar dos
piezas de dos sectores ajenos y construir sólo el vocabulario* (31). 🥇 **Aquí
aparece la novena: ADOPTAR UN PATRÓN —no un repositorio— Y CONSTRUIR CONTRA UNA
ESPECIFICACIÓN QUE AÚN NO EXISTE.** Porque el único artefacto que resuelve bien el
problema es inembarcable por su infraestructura, y la regla que hay que cumplir
está diferida por el regulador.

## Receta 238 — El **conciliador del vale al portador** (`bearer-voucher-reconciler`), la costura que ninguna de las dos plataformas de referencia cubre sola

**El problema, medido, no supuesto.** `EnAccess/micropowermanager` conoce el kWh y
dice `voucher` **0** veces; `odoo/odoo` conoce el ciclo de canje (`voucher` 124,
`redeem` 78, `expiry` 663, `reconcil` 544) y no conoce ni el kWh ni el token STS.
**La pieza que falta es la costura, y es pequeña.**

**Cableado:**

1. **Libro mayor del canje → [`odoo/odoo`](https://github.com/odoo/odoo)** (MIT,
   `LICENSE` 43.529 B `abc09dad5f84`, rama **`20.0`** — medida, no supuesta). Se
   adopta su ciclo de vida de vale: emisión, caducidad, canje, conciliación.
   Aporta `expiry` y `reconcil` ya hechos.
2. **Identidad del punto de suministro →
   [`EnAccess/micropowermanager`](https://github.com/EnAccess/micropowermanager)**
   (MIT, 1.076 B `220c78efbfee`, `main`). **Sólo** para resolver contador ↔ cliente
   ↔ token. **No se le pide nada del vale: no lo tiene.**
3. **Generación del código al portador →
   [`clodhub/voucher-codes`](https://github.com/clodhub/voucher-codes)**
   (**Apache-2.0**, fichero 🔴 `LICENCE` 11.358 B `cfc7749b96f6`, `main`). Produce
   códigos legibles tipo `ABCD-EFGH-JKMN`, que es exactamente el formato que un
   mostrador tiene que teclear sin errores.
4. **La costura que se construye (y es lo único nuevo):** una tabla
   `redemption_event` con `voucher_code`, `issued_at`, `expires_at`,
   `redeemed_at`, `redeemer_channel` ∈ {`post_office`, `paypoint`, `payzone`},
   `settlement_id` y **`observed_by`** ∈ {`obligado`, `tercero`}.
   🥇 **`observed_by` es la columna que esta puerta añade al oficio:** sin ella no
   se puede distinguir *«no se canjeó»* de *«se canjeó y el tercero aún no nos lo
   ha dicho»*, **y son dos estados con consecuencias regulatorias opuestas.**

⚠️ **Lo que NO se puede hacer y se dice:** el fichero de canje del tercero (Correos,
PayPoint) **no está documentado en ninguna fuente pública que este pase haya
alcanzado**. El esquema de arriba es correcto en su forma y **queda pendiente de
la interfaz real** (`G59-3`).

## Receta 239 — El **aislador de regla diferida** (`deferred-rule-isolator`), la respuesta de ingeniería a un regulador que anunció la guía y no la ha publicado

**Por qué existe.** Ofgem dice que la guía de conciliación de los años 16-20 **se
publicará por separado, más adelante**, mientras el año 16 ya corre
(2026-04-01 → 2027-03-31). **Quien construya hoy, construye contra una
especificación futura.**

**Cableado:**

1. **Todo lo que la regla futura puede cambiar va en un único módulo de política**,
   declarativo y sin lógica de negocio: ventana de validez del vale, política de
   reemisión, qué cuenta como canje probado, plazo de informe, tratamiento del vale
   caducado no canjeado.
2. **El motor de conciliación no lee la norma: lee ese módulo.** Se versiona con el
   año de esquema (`SY16`…`SY20`), porque las *Regulations 2026* cubren los cinco.
3. **Toda fila conciliada guarda la VERSIÓN DE POLÍTICA con que se decidió.** Cuando
   llegue la guía, el trabajo es **re-decidir el histórico**, no reescribir el
   motor — y hay que poder probar con qué regla se decidió cada caso.
4. **Prueba de aceptación que se escribe hoy:** inyectar dos políticas
   contradictorias (p. ej. validez de 90 días frente a validez hasta fin del año de
   esquema) y comprobar que el motor produce **dos informes distintos y trazables**
   sin tocar una línea de lógica.

🥇 **Esto es lo contrario de esperar a la norma, y también lo contrario de
adivinarla.** ⚠️ **Y la razón por la que la ventana es el parámetro nº 1 está
medida: la única cifra de caducidad que encontró este pase —90 días— viene de un
sitio de asesoría sobre ayudas, NO de Ofgem ni de la norma** (`G59-5`). **Un número
que no se puede defender es precisamente un número que tiene que ser
configuración.**

## Receta 240 — El **canje atómico** (`atomic-redeem-settle`), el patrón que hace desaparecer el deber en vez de cumplirlo

**De dónde sale.** [`Sammy949/reliefvault`](https://github.com/Sammy949/reliefvault)
(**MIT**, `LICENSE` 1.427 B `790bb5ebb399`, `main`) describe el problema con las
palabras de la puerta —*«a recipient hands a voucher to a pharmacy, and then the
paperwork starts. The pharmacy waits to be paid»*— y lo resuelve **pagando al
comercio en la misma transacción en que el beneficiario canjea**.

🥇 **La conciliación es un artefacto del HUECO TEMPORAL entre canje y liquidación.
Cerrado el hueco, no hay nada que conciliar.** No es una optimización: **es la
disolución del deber.**

**Cableado, y la parte honesta primero:**

1. ⚠️ **NO se embarca `reliefvault` tal cual.** Es un programa **Solana** con USDC
   de prueba. Ninguna comercializadora británica obligada por el WHD va a liquidar
   vales en una cadena pública. **Se adopta el PATRÓN, no el libro mayor.**
2. **Traducción a infraestructura admisible:** el *vault* pasa a ser una cuenta de
   garantía del obligado; el `pay_from_vault` del programa pasa a ser un **pago
   iniciado por el propio evento de canje** (mandato de débito o pago inmediato
   tipo *Faster Payments*), disparado por el mensaje del mostrador.
3. **La condición dura, que decide si la receta es aplicable:** el tercero redentor
   tiene que poder **confirmar el canje en línea, en el momento**. Donde sólo mande
   un fichero por lotes al día siguiente, **el hueco no se puede cerrar y hay que
   volver a la Receta 238.**
4. **Criterio de elección, explícito:** *¿el canal de canje confirma en línea?* →
   **240**. *¿Confirma por lotes?* → **238**. *¿No hay vale porque el Estado lo
   sustituyó por una banda tarifaria (Brasil)?* → **ninguna de las dos: no hay
   producto.**

### 🔴 Lo que ninguna receta de este plano puede hacer todavía

- **Conciliar contra Correos o PayPoint de verdad**: su interfaz no es pública en
  ninguna fuente alcanzada (`G59-3`).
- **Afirmar la ventana de validez**: 90 días es de fuente secundaria (`G59-5`).
- **Servir a Brasil**: 🥇 **y no es un hueco, es la respuesta correcta.** Donde el
  Estado eliminó el instrumento, **no hay mercado de conciliación, y venderlo sería
  vender un problema que esa región ya resolvió por diseño.**
- **Servir a LATAM con oferta abierta propia**: **0 filas atribuidas** y **1
  atribución rehusada** (`G59-7`).

## Recetas del pase 58 (2026-12-18) — la puerta nº 31: **adoptar la MÁQUINA DE REGLAS de un gobierno y el LIBRO MAYOR de otro sector; el único comprador obligado por norma está en Brasil**

**Regla del plano, antes de las recetas.** Las formas vistas en 30 puertas:
*construir* (1-24), *adoptar y energizar* (25), *adoptar el continente y construir
el criterio* (26), *negociar o reimplementar* (27), *adoptar las dos puntas y
construir la costura* (28), *adoptar la pila entera y construir la tabla* (29),
*adoptar un libro mayor de fuera del sector y construir la procedencia del fondo*
(30). 🥇 **Aquí aparece la octava: ADOPTAR DOS PIEZAS DE DOS SECTORES AJENOS —una
máquina de reglas pública y un libro mayor con procedencia por asiento— Y
CONSTRUIR SÓLO EL VOCABULARIO ENERGÉTICO ENTRE ELLAS.** Porque las dos mitades
difíciles ya existen y ninguna es del sector energético.

## Receta 235 — El **conciliador de pagos de tercero** (`third-party-payer-reconciler`), la única pieza del plano con un comprador obligado por norma

**Qué resuelve.** La **REN ANEEL 1.000/2021** y el **PRORET Submódulo 5.2** obligan
a la distribuidora brasileña a **reclamar a la CDE** lo concedido en Tarifa Social
*«na exata medida do benefício concedido»* (información de beneficiarios a la
ANEEL hasta el **30 de marzo**) **y a devolver a la CDE** los importes de los casos
cancelados (hasta el **31 de enero**). Son **R$ 850,8 M en un solo mes** repartidos
entre **94 distribuidoras** y **17,1 M de familias**. **Es el único punto de las 31
puertas con comprador obligado, formato de entrega y fecha.**

**Cableado concreto.**

1. **Padrón de elegibilidad:** [`EL-BID/analise-cadunico`](https://github.com/EL-BID/analise-cadunico)
   (🔴 **NO_GRANT confirmado en 15 rutas, rama `main`, 14 refs — HAY QUE PEDIR
   PERMISO AL BID ANTES DE EMBARCAR**) da la estructura del **CadÚnico**, que es de
   donde sale el derecho desde la **MP 1.300/2025**.
2. **Libro mayor con procedencia por asiento:** [`Bototo52/covenant_runtime`](https://github.com/Bototo52/covenant_runtime)
   (**MIT**, `LICENSE` 1.065 B `9dab96b704b2`, rama `main`, 3 refs). **Se adopta su
   INVARIANTE, no su dominio**: el efecto y su débito en **una sola transacción**,
   y fondos separados por origen. Aquí los orígenes son `CDE`, `cliente` y
   `agencia`.
3. **Modelo de energía y tarifa:** [`EnAccess/micropowermanager`](https://github.com/EnAccess/micropowermanager)
   (**MIT**, 1.076 B) aporta cliente, activo y tarifa — **257 ficheros indexados
   tocan `tariff`**.
4. **Lo que hay que construir, y es sólo esto:** la tabla que une las tres. Un
   asiento por **(beneficiario, mes, kWh bonificados, importe, origen del fondo,
   estado de reclamación a CDE, estado de devolución a CDE)**. 🔴 **Los 80 kWh
   gratuitos obligan a que la unidad sea el kWh y el importe sea derivado, nunca al
   revés** — es la lección del `pase 56` sobre la unidad en que está escrita la
   cantidad.
5. **Dos relojes anuales, no uno:** `31-ene` (devolución) y `30-mar`
   (reclamación). **Se heredan del patrón de reloj de dos tramos de la Receta 232.**

**Por qué este orden.** Se empieza por el padrón porque la procedencia se decide
en la admisión, no en la facturación: **si el asiento no nace con su origen, no se
le puede poner después.**

## Receta 236 — El **motor de reglas de cincuenta contratos** (`vendor-agreement-rules`), para el mercado norteamericano

**Qué resuelve.** En EE. UU. el deber **no está en una norma sino en los *vendor
agreements* del LIHEAP**, uno por Estado, con exigencias que **se contradicen entre
sí**: Iowa prohíbe cancelar contablemente el saldo restante; Misisipi obliga a
devolverlo **en 60 días** y prohíbe aplicarlo a saldos ya cancelados; Misuri
prohíbe mover parte del pago de un cliente a otro; Pensilvania fija **cuatro años**
de conservación de registros. **No hay «el requisito»: hay cincuenta.**

**Cableado concreto.**

1. **La máquina de reglas, adoptada tal cual en su FORMA:**
   [`NYCOpportunity/ACCESS-NYC-Rules`](https://github.com/NYCOpportunity/ACCESS-NYC-Rules)
   (rama `main`, 36 refs) demuestra el patrón —**reglas de elegibilidad
   declarativas en un motor Drools, un fichero por programa, servidas por una API
   pública**— aplicado por un gobierno municipal a escala real.
   🔴 **AVISO DE LICENCIA, MEDIDO: `NO_GRANT` CONFIRMADO SOBRE 25 RUTAS (incluidas
   minúsculas) EN LA RAMA `main`.** **Se adopta el PATRÓN, se reimplementa el
   código, o se le pregunta a NYC Opportunity. No se copia.**
2. **Las reglas, una por jurisdicción,** con los cuatro predicados que los
   contratos ya nombran: `may_write_off(false)`, `refund_deadline_days(60)`,
   `cross_customer_transfer(false)`, `record_retention_years(4)`.
3. **El asiento con procedencia** de la Receta 235, sin cambios.
4. **La prueba de cumplimiento se entrega a una CONTRAPARTE, no a un regulador**:
   el entregable es un informe por acuerdo, no un expediente regulatorio.

🔴 **Lo que NO se debe construir:** un agente conversacional de descubrimiento de
ayudas. Ya existe —`Kealu-Labs/kealu-benefits-navigator`, el único multiagente del
plano, empujado el **2026-12-17**— y su licencia a medida de **18.847 B** es **no
comercial con patente pendiente**. 📌 **Competir ahí es competir contra una
patente pendiente en el único nicho del plano donde ya hay dinero privado.**

## Receta 237 — El **parser del concepto bancario** (`verwendungszweck-matcher`), la pieza menos glamurosa y la más segura de EMEA

**Qué resuelve.** En Alemania, el casamiento del pago de un tercero con la cuenta
del cliente depende de que *«muss immer zuerst die Kundennummer im Verwendungszweck
angegeben werden»* — **el número de cliente va el primero en el concepto de la
transferencia** (Fachliche Weisung 03/2024, Jobcenter Region Hannover, bajo
**§ 22 Abs. 7 SGB II**). **No hay API, no hay esquema, no hay identificador de
pagador.**

**Cableado concreto.**

1. **Entrada:** extractos **camt.053 / MT940** del suministrador. **No hay que
   negociar acceso con nadie: el suministrador ya los recibe de su propio banco**
   — es la ventaja decisiva de esta receta frente a las otras dos.
2. **Extracción:** reglas sobre el campo de concepto que recuperen el
   `Kundennummer` **en primera posición**, con tolerancia a las variantes de cada
   Jobcenter, **porque la directriz es municipal y hay cientos**.
3. **Clasificación del origen** (`Jobcenter` · `Sozialamt` · `Inkasso` ·
   `cliente`) **persistida como campo del asiento**, no como texto.
4. **Lo que el parser NO puede resolver, y hay que decirlo al cliente:** el pago
   directo es **discrecional** (*«gibt es kein „soll"»*, decisión por **Ermessen**),
   y la distinción legal entre deuda anterior (**§ 22 Abs. 8**) y deuda del periodo
   (**§ 24 Abs. 1**) **cambia quién paga**. El parser concilia; no predice si habrá
   algo que conciliar.

**Por qué es la más segura.** 🥇 **Es la única de las tres recetas cuyo sustrato de
entrada no requiere ni licencia de tercero ni permiso institucional: son los
extractos bancarios del propio obligado.** 📌 **En un plano donde la mejor pieza es
propietaria, la segunda mejor no tiene licencia y la tercera es de un banco
multilateral, la receta que sólo necesita los datos del propio cliente es la que
se puede empezar el lunes.**

### 🔴 Lo que ninguna receta de este plano puede hacer todavía

**Gran Bretaña queda fuera de las tres**, y no por falta de deber sino por su
forma: el *Warm Home Discount* convierte al obligado en **la fuente** del fondo y
entrega a los clientes de prepago un **vale al portador** canjeable en **el
mostrador de una oficina de Correos o un PayPoint**. **El objeto a conciliar es un
instrumento físico y su canal de canje es un comercio minorista.** 📌 **Eso no es
un problema de contabilidad de procedencia: es un problema de reconciliación de
vales, y merece su propio plano. Queda NOMINADO, no resuelto.**


## Recetas del pase 57 (2026-12-18) — la puerta nº 30: **adoptar el libro mayor y construir la PROCEDENCIA; el reloj de factura final es el único punto del plano con multas ya pagadas**

**Regla del plano, antes de las recetas.** Las formas vistas en 29 puertas:
*construir* (1-24), *adoptar y energizar* (25), *adoptar el continente y construir
el criterio* (26), *negociar o reimplementar* (27), *adoptar las dos puntas y
construir la costura* (28), *adoptar la pila entera y construir la tabla* (29).
🥇 **Aquí aparece la séptima: ADOPTAR UN LIBRO MAYOR DE FUERA DEL SECTOR Y
CONSTRUIR LA PROCEDENCIA DEL FONDO.** Porque lo que falta no es contabilidad
—`osysharp/prepaidcredits` (MIT) y `willykeenan/ke-credits` (Apache-2.0) ya la
hacen— sino **saber de QUIÉN era cada euro que entró**, que es lo que Texas exige
para saber a quién devolverlo.

## Receta 232 — El **reloj de factura final** (`final-bill-clock`), la única pieza del plano con multas ya pagadas detrás

**Qué resuelve.** `SLC 27.17` obliga a *«take all reasonable steps»* para emitir
la factura final en **6 semanas**; el GSOP **6D** obliga a devolver el saldo
acreedor en **10 días hábiles** desde esa factura **o desde la factura
CORREGIDA**. **Ofgem** ya cobró **14,5 M£** (E.ON Next), **1,5 M£** (Octopus) y
**150.067 £** (Good Energy) por fallar exactamente esto con antiguos clientes de
prepago.

**Cableado concreto.**

1. **Fuente de eventos de cierre:** `EnAccess/micropowermanager` (**MIT**, 1.076 B)
   como sistema de cliente/activo; el evento de baja sale de su modelo de cliente.
   En un despliegue DLMS, `u9n/dlms-cosem` (**MIT**, 5.274 B, rama `master`) da la
   lectura final del registro.
2. **Reloj de dos tramos, no uno.** `t0` = baja o cambio de suministrador →
   `t0 + 6 semanas` = emisión de factura final; `t1` = emisión → `t1 + 10 días
   hábiles` = devolución. 🔴 **El segundo reloj se REARRANCA con una factura
   corregida**: modelar `t1` como campo mutable con historial, nunca como
   constante.
3. **Calendario laboral como dato, no como código.** «Días hábiles» difiere entre
   Texas y Gran Bretaña; va en tabla, con la jurisdicción como clave.
4. **Salida:** un expediente por cuenta cerrada con los dos plazos, su estado y la
   prueba de *«all reasonable steps»* — que es lo que se le enseña al regulador.

**Lo que NO hay que construir:** el motor contable. Ver receta 233.

## Receta 233 — El **libro mayor de saldo residual con PROCEDENCIA** (`residual-balance-ledger`)

**Qué resuelve.** Que el saldo residual es, a la vez, (a) una **energía** —Brasil
lo fija en kWh—, (b) un **dinero** —Texas y Gran Bretaña—, y (c) una deuda con un
**acreedor que puede no ser el cliente** —Texas devuelve a la agencia de ayuda el
dinero que puso la agencia—.

**Cableado concreto.**

1. **Adoptar el libro mayor, no escribirlo:** `osysharp/prepaidcredits` (**MIT**,
   `LICENSE` 1.077 B, `sha256₁₂ c5f997ca79a3`, empujado 2026-12-13) o
   `willykeenan/ke-credits` (**Apache-2.0**, 11.341 B, `sha256₁₂ ec16b9618d15`,
   Postgres). **Ambos permisivos y embarcables; ninguno sabe de energía.**
2. **Construir la columna que ninguno trae: `funding_source` por asiento.** Cada
   recarga guarda quién la pagó (cliente · agencia de ayuda · empleador · subsidio)
   y con qué instrumento. **Sin esto no se puede cumplir Texas**, que obliga a
   *«identify the applicable customer and the customer's address associated with
   each refund»*.
3. **Dos unidades por asiento, no una conversión:** guardar kWh **y** dinero con
   la tarifa aplicada en el momento de la recarga. 🔴 **Convertir al final es un
   error de clase**: en Brasil el deber está escrito en energía y la tarifa cambia.
4. **Regla de minimis como configuración, no como `if`:** por debajo del umbral
   (**5 USD** en Texas) el deber cambia de NATURALEZA, de devolver a informar, y
   la petición del cliente **arranca un plazo nuevo**. Dos estados, con su
   transición disparada por un mensaje al cliente.
5. **Token STS:** si el saldo vive en el contador y no en los libros,
   `nxtgrid/nxt-sts` (**AGPL-3.0**) genera tokens — ⚠️ **copyleft fuerte: se
   integra por proceso separado o se reimplementa la STS a partir de
   `paadevelopments/sts_ea07_da07`, que es `NO_GRANT` (ausente en 8 rutas sobre
   `main`) y por tanto NO embarcable tal cual.**

## Receta 234 — El **detector de saldo huérfano** sobre lo que el obligado ya tiene

**Qué resuelve.** **Ofgem** dice por escrito que los fondos dejados en un contador
de prepago *«may be used by the new owner or tenant»*. 🥇 **La devolución es una
carrera contra la siguiente recarga de otra persona.** Un saldo huérfano es un
riesgo de multa que ya está en los datos del obligado.

**Cableado concreto.** Telemetría con `thingsboard/thingsboard` (**MIT**, 6.844 B,
rama `master`) o lectura directa con `u9n/dlms-cosem`; la señal es *«cuenta dada de
baja Y saldo > 0 Y el contador sigue consumiendo»*. **Esa conjunción, y no el saldo
a secas, es la alarma.** Salida al expediente de la receta 232.

### 🔴 Por qué `Bingerminger/energietracker` NO entra en ninguna receta

Es **el único repositorio del mundo que calcula la pregunta de esta puerta**
(*«Will I get money back?»*, v3.14.0, empujado 2026-12-09) **y está
`AGPL-3.0-or-later`**. 📌 **Está además del lado del CLIENTE: su usuario es quien
reclama, no quien debe.** Se cita como **prueba de demanda y como banco de
pruebas**, nunca como componente de un producto del obligado.

### El gate de este pase: `compose/code/p57-credit-refund/`

**Hereda sin reescribir** (deuda 14) `C14` y `C15` del `pase 56` y añade **`C16`**:
*un veredicto de ausencia cuyo campo de rama está VACÍO no vale*. Nació de un
fallo real medido hoy — `laporte-0/EV_Charging_RAG_Assistant` responde
`git ls-remote` con **rc=0 y cero refs** (repositorio **vivo y vacío**), y la sonda
imprimió *«ausente en 8 rutas sobre la rama ``»*, ocho URL sin sentido.
**El control positivo se HEREDA, no se reinventa** (nominación 4), y `C16` trae el
suyo propio. 🥇 **Y mordió a su autor a la primera: sus dos únicos disparos cayeron
sobre la prosa que NARRA el fallo, no sobre un veredicto que lo cometiera, así que
el check se corrigió para ignorar las CITAS y se quedó en 0 disparos con el control
positivo todavía en 2.** `--autotest` final: **9 controles, 4 FIRE, 5 SILENCIO,
0 fallos**.

## Recetas del pase 56 (2026-12-18) — la puerta nº 29: construir **el resolvedor de cantidad con unidad y autor**, no el contador de saldo

**Regla del plano, antes de las recetas.** En las puertas 1-24 la propuesta fue
*construir*; en la 25, *adoptar y energizar*; en la 26, *adoptar el continente y
construir el criterio*; en la 27, *negociar o reimplementar*; en la 28, *adoptar las
dos puntas y construir la costura*. 🥇 **Aquí aparece la sexta forma de las 29:
ADOPTAR LA PILA ENTERA Y CONSTRUIR LA TABLA.** Vender crédito, hablar con el
contador y gestionar clientes de minirred ya existe, abierto y vivo
(`micropowermanager` MIT, `OpenPAYGO` MIT/Apache, `nxt-sts` AGPL). **Lo único que no
existe en ningún repositorio del mundo es la tabla que dice, por jurisdicción,
CUÁNTO crédito se debe, EN QUÉ UNIDAD y QUIÉN fija la cifra.**

🔴 **Y la frontera del plano no va por la licencia ni por el dato, sino por la
UNIDAD** (`T410`). La aritmética vuelve a ser trivial —10 USD, 20 kWh, 3 días— y
**toda ella es incorrecta si se guarda en un solo campo**: una región la quiere en
dinero, otra en energía, otra como función del consumo del propio cliente y la
cuarta **no la fija el regulador sino el obligado**. **No falla en la auditoría:
entrega de menos en silencio, que es exactamente lo que el deber prohíbe.**

## Receta 229 — El **resolvedor de cantidad** (`credit-quantity-resolver`), la pieza que ninguna de las siete consultas de este pase encontró (listas de consulta en `agents/top.md`)

**Qué resuelve:** el 100 % del riesgo regulatorio del plano, porque el deber es
uniforme y la cantidad no lo es.

**Componentes, todos verificados en este pase:**

| Pieza | Licencia · RUTA · bytes · `sha256₁₂` | Papel |
|---|---|---|
| **tabla de cantidad por jurisdicción** | — | 🔴 **hay que construirla: es el entregable** |
| [`compose/code/p56-self-disconnection/`](../compose/code/p56-self-disconnection/) | este KB | `DutyQuantity(unidad, autor)` + `resolve_credit()`, que **falla en vez de estimar** |
| [`nxtgrid/nxt-sts`](https://github.com/nxtgrid/nxt-sts) | **AGPL-3.0** · `LICENSE` · 35.533 B · `606b624f93b8` | emite el token STS que entrega el crédito |
| [`EnAccess/micropowermanager`](https://github.com/EnAccess/micropowermanager) | **MIT** · `LICENSE` · 1.076 B · `220c78efbfee` | clientes, tarifas, cobro, libro mayor |

**Cableado, explícito:**

1. **Modelar la cantidad, no el número.** `DutyQuantity(jurisdiction, unit, author,
   value, currency, note)` con `unit ∈ {money, energy, formula, none}` y
   `author ∈ {REGULATOR, OBLIGOR, NO_AUTHOR}`. **Un entero desnudo es un defecto**
   (C15), no un valor por defecto.
2. **Fallar donde no se puede saber.** `resolve_credit()` **lanza** cuando
   `author = OBLIGOR` (Gran Bretaña: la cifra es política del suministrador) y
   cuando `unit = formula` (Australia: depende del consumo del propio cliente).
   🔴 **Un `None` silencioso aquí es una entrega de menos.**
3. **Convertir y CUANTIZAR al formato de hilo.** De dinero a kWh hace falta tarifa,
   y después **truncar a décimas de kWh**, porque el token STS empaqueta el importe
   en 16 bits en pasos de 0,1 kWh (medido en el README de `nxt-sts`).
   **`_quantise_sts(0,04 kWh) = 0,0`: el token no entrega nada, y eso hay que verlo
   antes de prometerlo.**
4. **Emitir con reintento consciente del `RND`.** `nxt-sts` documenta **16 valores
   posibles de `RND`**: un reintento automático al mismo contador dentro del mismo
   minuto puede agotarlos. **El reintento necesita backoff por contador, no global.**
5. **Anotar el reembolso en el libro mayor** de `micropowermanager` como deuda a
   recuperar en la recarga siguiente (Brasil lo dice explícitamente; Gran Bretaña lo
   deja al plan de pagos).

**Lo que NO hay que construir:** el vendedor de tokens, el cliente DLMS, el CIS de
minirred ni la app de campo. Están los cuatro, abiertos y empujados esta semana.

## Receta 230 — El **detector de auto-desconexión** sobre lo que el cliente ya publica

**Qué resuelve:** la mitad del deber británico que no tiene método —*«all reasonable
steps to identify on an ongoing and continuous basis»*— sin inventar telemetría.

| Pieza | Licencia · bytes · `sha256₁₂` | Papel |
|---|---|---|
| [`ashaibani/eon-next-integration`](https://github.com/ashaibani/eon-next-integration) | **MIT** · 1.066 B · `4437c6b4372a` | saldo de *smart prepay* de una comercializadora británica |
| [`rorygallagher2024/ha-powerni-ble`](https://github.com/rorygallagher2024/ha-powerni-ble) | **MIT** · 1.071 B · `1ba494217bbc` | saldo por **BLE** del contador de teclado (Irlanda del Norte) |
| [`itconor/powerni-keypad-plus-mqtt`](https://github.com/itconor/powerni-keypad-plus-mqtt) | **MIT** · 1.064 B · `dacaecea9aee` | el **mismo** contador por **RFCOMM → MQTT** |
| [`m4hi2/PrepaidMeterAlert`](https://github.com/m4hi2/PrepaidMeterAlert) | **MIT** · 1.078 B · `2a2e5361fe59` (heredado del `pase 28`) | aviso de saldo bajo por **Telegram** (Bangladés) |

**Cableado:** tomar la serie de saldo de cualquiera de los tres lectores → detectar
el tramo *saldo ≈ 0 y consumo ≈ 0* → **y aquí está lo que hay que construir: separar
«sin saldo» de «casa vacía»**, que es justamente lo que ninguna norma obliga a
distinguir. 🔴 **El umbral es el entregable y es discutible; por eso se publica con
su criterio, no como una constante.**

⚠️ **Deslinde de honestidad:** estos cuatro repos son **del lado del cliente**. Un
suministrador no puede cumplir su deber con ellos: puede **prototipar la señal** con
ellos y después pedirla a su propio sistema de medición. **Lo que valen es como
especificación viva de qué señal existe de verdad en el contador.**

## Receta 231 — El **libro mayor de crédito de emergencia**, reimplementando lo único que ya lo hace

**Qué resuelve:** conceder, limitar y recuperar el crédito, que es la mitad del
deber que sí tiene cifras — cuando las tiene.

**Punto de partida y su problema:**
[`king-auf/kaduna-electric-v2-upgraded`](https://github.com/king-auf/kaduna-electric-v2-upgraded)
es **la única implementación abierta del mundo** con reglas de crédito vivas (tope
**₦20.000**, emisión única **₦5.000**, bloqueo de compra con crédito pendiente,
administrador y libro mayor separados) y está **`NO_GRANT` en las ocho rutas
canónicas**. 🔴 **No se puede adoptar: se reimplementa.** Lo que se toma de él es el
**diseño de reglas**, que es leíble y no está concedido como código.

| Pieza a cablear | Licencia | Papel |
|---|---|---|
| `micropowermanager` | **MIT** | entidades de cliente, tarifa y transacción donde vive el saldo deudor |
| `nxt-sts` (`TOP_UP_KWH`) | **AGPL-3.0** | entrega del crédito concedido al contador |
| Receta 229 | — | decide **cuánto** se concede, en qué unidad y con qué autoridad |
| `paynow-billpay-skill` | **MIT** · 1.068 B · `76fb27612097` | el canal de recarga por el que entra la devolución |

⚠️ **Advertencia de licencia que decide la arquitectura:** `nxt-sts` es **AGPL-3.0**.
En un servicio ofrecido por red, la AGPL alcanza al servicio. 🥇 **Recomendación
explícita: aislar la emisión de tokens en un proceso propio con su frontera de red,
o reimplementar IEC 62055-41 contra la norma.** `micropowermanager` (MIT) y
`OpenPAYGO` (MIT/Apache) **no** contaminan; el emisor STS sí.


## Recetas del pase 55 (2026-12-18) — la puerta nº 28: construir **el conciliador de arranque de reloj**, no el temporizador

**Regla del plano, antes de las recetas.** En las puertas 1-24 la propuesta fue
*construir*; en la 25, *adoptar y energizar*; en la 26, *adoptar el continente y
construir el criterio*; en la 27, *negociar o reimplementar*. 🥇 **Aquí aparece la
quinta forma de las 28: ADOPTAR LAS DOS PUNTAS Y CONSTRUIR LA COSTURA.** Las dos
mitades del deber ya existen y son abiertas —hablar con el medidor (DLMS/COSEM) y
hablar con el cliente (`rory-agent`)— y **lo único que no existe en ningún sitio es
lo que las une: convertir un evento de pago en un instante regulatorio de arranque.**

🔴 **Y la frontera del plano no va por la licencia ni por el dato, sino por el
ARRANQUE DEL RELOJ** (`T406`). La aritmética es trivial —24 h, 4 h, 48 h— y **toda
ella es incorrecta si el instante inicial se toma del *timestamp* del pago en bruto**:
UK lo desplaza al siguiente horario laboral, Brasil a las 08:00 del siguiente día
hábil, California toma *lo que ocurra antes* entre dos eventos, Texas mide otra cosa
y Alemania exige **dos** actos. **No falla en la auditoría: reconecta tarde en
silencio, que en tres regiones es compensación debida.**

## Receta 224 — El **conciliador de arranque de reloj** (`clock-start-resolver`), la pieza que no existe en ningún repo del mundo

**Qué resuelve:** el 100 % del riesgo regulatorio del plano, porque el plazo es
trivial y el instante inicial no lo es.

**Componentes, todos verificados en este pase:**

| Pieza | Licencia · RUTA · bytes · `sha256₁₂` | Papel |
|---|---|---|
| **tabla de arranque por jurisdicción** | — | 🔴 **hay que construirla: es el entregable** |
| [`cB-Sigma/dlms`](https://github.com/cB-Sigma/dlms) | **Apache-2.0** · `LICENSE` · 11.357 B · `c71d239df917` | ejecuta la reconexión (`Disconnect Control`) |
| [`EnAccess/OpenSmartMeter`](https://github.com/EnAccess/OpenSmartMeter) | **MIT** · `LICENSE` · 1.119 B · `43493a1612c6` | banco de pruebas físico sin tocar red real |

**Cableado:**

1. **Un `PaymentEvent` entra** desde pasarela, *lockbox*, IVR o caja. Lleva
   `received_at` con zona horaria **y canal**.
2. **`ClockStartResolver(jurisdiction, obligor_class, payment_event)`** devuelve el
   **instante regulatorio**, no el del pago, aplicando la tabla de `T406`. 🔴 **Si no
   hay fila vigente para esa jurisdicción, FALLA; no estima** — misma disciplina que
   el `RateRegistry` del `pase 54`, por la misma razón.
3. **El reloj arranca en ese instante** y se evalúa contra el objetivo de la fila.
4. **Al cerrarse, se guarda una instantánea** (`ClockResult`), de modo que cambiar
   la tabla después **no reescriba la historia**. *Esta idea no es nuestra: se toma
   de `leco-performance-standards`, que ya la implementa.*
5. **La ejecución** sale por `cB-Sigma/dlms` hacia el medidor, y **se registra el
   instante de confirmación del medidor**, no el del comando.

**Por qué este orden y no el inverso:** empezar por el actuador DLMS es la
tentación, y es el error. **El actuador ya está resuelto y es Apache-2.0; el
instante inicial no está resuelto en ningún sitio.** Construir primero el reloj y
después la tabla produce un motor que hay que reescribir por cada jurisdicción.

## Receta 225 — **Dos relojes encadenados** para mercado desagregado (Texas, Australia): el obligado no puede cumplir solo

**Qué resuelve:** la única topología del plano que un motor de una sola entidad no
puede representar (`T407`).

```
PaymentEvent ──► Reloj A (REP): "cursar la petición a la TDU"
                   objetivo = 14:00 del día hábil que marca § 25.483
                   └──► PeticionCursada ──► Reloj B (TDU): "reenergizar"
                                              objetivo = service standards de la TDU
```

**Cableado:**

1. **Modelar el deber como el PAR `(deber, capacidad de ejecución)`**, no como una
   empresa. En Texas el `obligor` del reloj A **no tiene** capacidad de ejecución.
2. **El reloj A se cierra con un acuse de la TDU**, no con la reconexión: es el
   único hecho que el REP controla y por el que responde.
3. **El reloj B se abre con ese mismo acuse.** Entre A y B hay una **frontera de
   empresa**, así que el evento tiene que ser *no repudiable* por ambas partes.
4. **Reportar los dos por separado y etiquetados.** 🔴 **Un indicador agregado de
   «cumplimiento de reconexión» que no diga cuál de los dos relojes midió es ambiguo
   por construcción.**

**Reutilización inmediata:** la misma forma sirve para Australia (**r. 121**
comercializador / **r. 122** distribuidora), donde además hay que vigilar la
**ventana de 10 días hábiles del CLIENTE** — un tercer reloj, y el único de esta
serie cuyo posible incumplidor es el beneficiario del derecho.

## Receta 226 — El **motor del art. 362** (LATAM): la especificación más completa del mundo abierto, sin una línea que la implemente

**Qué resuelve:** la combinación más favorable de las cuatro regiones — **norma
completa, competencia abierta inexistente, cliente regulado grande**.

**Componentes:**

| Pieza | Estado |
|---|---|
| matriz **4 h / 4 h / 8 h / 24 h / 48 h** por causa y zona | ✅ ya está en la norma |
| arranque **día hábil 08:00–18:00**, si no **08:00 del siguiente hábil** | ✅ ya está en la norma |
| días en que **no se puede cortar** (viernes, fin de semana, víspera de feriado) | ✅ ya está en la norma |
| abono = **suspensión indebida + religación tardía** | ✅ ya está en la norma |
| **tabla de feriados municipales brasileños** | 🔴 **hay que construirla** |
| motor de relojes hábiles con exclusiones e instantáneas | ⚠️ **existe: `leco-performance-standards`, `NO_GRANT` — negociar** |

**Cableado:** tomar el motor de relojes de `leco-performance-standards` (días
hábiles, festivos, exclusiones que pausan, `ClockResult`), **sustituir el calendario
`Asia/Colombo` por el brasileño** y cargar la matriz del art. 362 **como datos con
fecha de vigencia**. 🔴 **Paso cero, y es jurídico: el repositorio no tiene licencia.
Se negocia antes de leer una línea con intención de derivar.** La alternativa es
reimplementar el motor, que es trabajo de semanas, no de meses — pero **no se
empieza reimplementando sin haber preguntado.**

## Receta 227 — El **agente de cobros**, adoptando un BANCO DE COMPARACIÓN en vez de un producto

**Qué resuelve:** la conversación con el cliente moroso **antes** del corte, que es
donde sí hay artefacto abierto.

**Componente:** [`veris-ai/rory-agent`](https://github.com/veris-ai/rory-agent) —
**MIT**, `LICENSE`, **1.080 B**, `9c42d821ba8d`, `main`, push **2026-12-16**.

**Cableado:**

1. **Elegir pila con evidencia, no con preferencia.** El repo trae **ocho
   implementaciones del mismo flujo** (Pipecat+Deepgram/OpenAI/ElevenLabs, Gemini
   Live, Gemini Live Extended Thinking, OpenAI Realtime, LiveKit, Vapi, Deepgram
   Voice Agent, ElevenLabs Conversational AI). **Es un comparador, y ése es su
   valor.**
2. **Sustituir los datos sintéticos por el CIS real** — y hacerlo sabiendo lo que
   el propio README advierte: cuentas, facturas, lecturas y acuerdos de pago son
   **sintéticos** y las credenciales son de *sandbox*. 🔴 *«Review authentication,
   authorization, privacy, and provider-cost controls before adapting any
   implementation for real callers or data.»*
3. **Enganchar la salida al conciliador de `P656`**: cuando el agente cierra un plan
   de pagos o toma un cobro, **ese evento es el que arranca el reloj legal**. Es la
   costura que no existe en ningún repositorio del mundo.
4. **No pedirle la reconexión.** El flujo de `rory-agent` llega a `arrears`,
   `payment arrangements` y `shutoff protection`: **cubre el momento anterior al
   corte, no el posterior.**

## Receta 228 — **La lista de rutas es parte del hallazgo** (higiene: toda ausencia se publica con su sonda)

**Qué resuelve:** que esta casa vuelva a publicar «no hay X» sin decir cómo buscó X.

```bash
# 1. ¿Hay licencia?  (nunca 4 rutas: 6, y una es británica)
for p in LICENSE LICENSE.md LICENSE.txt LICENCE COPYING COPYING.md; do ...; done

# 2. ¿Hay algo ahí?   (una sola petición resuelve el 91,7 %)
curl -s -o /dev/null -w '%{http_code}' ".../$repo/HEAD/.gitignore"

# 3. ¿Hay README?    (.md NO es la única forma)
for p in README.md README.rst README.txt; do ...; done

# 4. ¿Vive?          (código de salida, SIN tubería; nunca curl -sI)
git ls-remote "https://github.com/$repo" >/dev/null 2>&1; echo $?
```

**Por qué cada línea:** (1) `tinguar/cnel-ficha` pasó de *sin conceder* a **MIT
1.064 B** por la grafía británica, en una KB cuyo regulador más citado es Ofgem;
(2) `.gitignore` responde en **22 de 24** repos y **no** en los dos
repositorio-backlink del `pase 54`, así que discrimina exactamente lo que hay que
discriminar; (3) `open-MaStR` **sí** tiene README y está en `.rst`; (4) GitHub sirve
**200** desde una página blanda para un repositorio inexistente.

🥇 **Y la regla que envuelve a las cuatro: toda afirmación de ausencia se publica
JUNTO A SU LISTA DE RUTAS. Sin ella no es falsable, y este pase demostró que la
misma muestra admite 60,9 %, 79,2 % o 95,8 % según cómo se la interrogue.**


## Recetas del pase 54 (2026-12-18) — la puerta nº 27: construir la TABLA DE PRECIOS, no la calculadora

**Regla del plano, antes de las recetas.** En las puertas 1-24 la propuesta fue
*construir*; en la 25, *adoptar y energizar*; en la 26, *adoptar el continente y
construir el criterio*. 🥇 **Aquí es la cuarta forma de las 27: ADOPTAR ES
IMPOSIBLE Y CONSTRUIR ES REDUNDANTE** — el vertical del obligado existe, está
terminado y **no tiene licencia** (`madhuragamage/leco-performance-standards`,
`NO_GRANT`), así que queda **negociar o reimplementar**.

🔴 **Y la frontera de este plano no va por la licencia ni por el dato, sino por la
FECHA DE VIGENCIA DEL IMPORTE** (`T403`). La aritmética de estas recetas es
trivial —44 $ × días, £40 por incumplimiento, ₹10/h— y **toda ella está equivocada
dentro de doce meses si el importe va como constante**. No se descubre en la
auditoría: **se paga de menos en silencio.**

---

## Receta 221 — El **registro de importes con fecha** (`rate-registry`), la pieza que no existe en ningún repo del mundo

**Qué resuelve.** Las cuatro regiones revalorizan el importe por calendario (UK
cada **1 de abril** por CPIH; Michigan cada **1 de octubre**) y **ninguna obliga a
publicar junto al pago la fecha de la tabla aplicada**. Sin esta pieza, cualquier
motor de compensación es correcto el día que se escribe y falso al siguiente abril.

**Componentes, con licencia declarada:**

| Pieza | Repo / fuente | Licencia por bytes | Papel |
|---|---|---|---|
| Esqueleto del motor de cifrado | [`GoldRay19/Civic-Help-Setu`](https://github.com/GoldRay19/Civic-Help-Setu) → `src/services/electricityConsumerService.js` (**17.221 B** `97ed278d9e90`) | **MIT**, `LICENSE` **1.065 B** `6ae2d2a788c8` | Se reutiliza la ESTRUCTURA `benchmark → regla → desglose`, **nunca las cifras** |
| Esquema regulatorio de referencia | [`madhuragamage/leco-performance-standards`](https://github.com/madhuragamage/leco-performance-standards) → `server/src/domain/catalog.ts` (**40.913 B** `9385d5223e6c`) | 🔴 **`NO_GRANT`** | **Sólo como ESPECIFICACIÓN LEGIBLE.** El esquema LISS y el doble umbral son del PUCSL, no del autor; el código **no entra en el entregable** |
| Gate de vigencia | `compose/code/p54-automatic-compensation/` | de la casa | Rechaza toda fila de importe sin `effective_from` |

**Cableado.**

```
rates/<jurisdiction>_<period>.yaml        # UNA tabla por jurisdicción Y POR AÑO
   └─ effective_from, source_consulted, indexation, rounding_note, status, tiers[]
        │
        ├─► RateRegistry.resolve(jurisdiction, event_date)
        │      └─ ERROR si no hay tabla cuyo effective_from cubra event_date
        │         (NO extrapola, NO aplica el IPC por su cuenta)
        │
        └─► calculateCompensation(event, rate_row)
               └─ devuelve { amount, rate_row.effective_from, rate_row.source_consulted }
```

🥇 **La regla dura de la receta: `resolve()` FALLA en vez de estimar.** El redondeo
británico de 2026 —el CPIH subió 3,2 % y **los tramos de £45 no se movieron**—
demuestra que **una regla de indexación no reconstruye la tabla.** Un motor que
extrapole acierta el titular y falla los tramos.

**Y el importe se devuelve siempre como el PAR (cifra, fecha de vigencia).** Es la
tercera pata del triple de la nominación nº 1 del `pase 53`, y es la única que
ningún artefacto medido en este plano lleva.

⚠️ **Estado del dato británico en esta receta: `NOT_ESTABLISHED` con `tiers: []`**
(£95 / £100 / £75 en conflicto, `www.ofgem.gov.uk` rechazado por política de red).
📌 **Se arranca con la tabla vacía y declarada vacía, no con la cifra de una guía.**

---

## Receta 222 — El **verificador del acreedor** (`did-the-credit-arrive`), LATAM, y es aritméticamente cerrable

**Qué resuelve.** Brasil es la única de las cuatro jurisdicciones donde **las dos
puntas son públicas**: la ANEEL publica el **DIC/FIC/DMIC** por unidad consumidora
y el crédito debe aparecer **en la factura dentro de los dos meses siguientes al
período de apuración**. 🥇 **Luego se puede cruzar el derecho con el pago y señalar
el crédito que no llegó — es la clase LECTOR del `pase 53` aplicada al DINERO en
vez de al dato, y el único plano de 27 donde el cruce cierra con fuentes públicas.**

**Componentes:**

| Pieza | Repo | Licencia por bytes | Papel |
|---|---|---|---|
| Lectura de la factura | [`grupo-8-residencia/Fatura-Aberta`](https://github.com/grupo-8-residencia/Fatura-Aberta) | **MIT**, `LICENSE` **1.082 B** `a12b7abf2308` | OCR + RAG + reglas; su corpus ya incorpora **PRODIST M8** y **REH 3.614/2026** (PR #139) |
| Ingesta de la factura | [`eniodefarias/rpa_download_fatura_aberta_cpfl_rge`](https://github.com/eniodefarias/rpa_download_fatura_aberta_cpfl_rge) | **MIT**, `LICENSE` **1.060 B** `bcf51b5ee32c` | RPA de descarga (una distribuidora: CPFL/RGE) |
| Lado derecho | portal de datos abiertos de la ANEEL (despliegue CKAN, `pase 53`) | 🔴 **comprobar `data_terms` antes de redistribuir** | DIC/FIC publicados |

**Cableado.**

```
RPA descarga factura ──► Fatura-Aberta (OCR+reglas) ──► créditos ENCONTRADOS
                                                              │
ANEEL DIC/FIC por UC ──► límites PRODIST M8 ──► créditos DEBIDOS
                                                              │
                                        reconcile() ──► DELTA + plazo de 2 meses
```

🔴 **Cláusula que se escribe en la propuesta, no se descubre en la auditoría**
(herencia del `pase 53`): si la base de la ANEEL se sirve bajo **ODbL**, el
*share-alike* alcanza **la base derivada**, y el entregable de esta receta **es una
base derivada**. 📌 **Por eso toda fila de este pase lleva `data_terms` separado de
`code_licence`: aquí es el veredicto que decide, no el del código.**

⚠️ **Fiabilidad declarada:** la base normativa (REN 1.000/2021 + PRODIST M8) y la
automaticidad salen de documentación de la ANEEL; **las novedades de 2026 —eventos
desde el 1-1-2026, apuración obligatoria desde el 28-4-2026, umbral de emergencia
24 h urbano / 48 h rural— vienen de fuentes de divulgación divergentes** y van
etiquetadas (`G54-7`). **La receta se construye contra la norma, no contra la
divulgación.**

---

## Receta 223 — La **sonda de existencia de código** (`is-there-anything-there`), y va en el pipeline, no en el informe

**Qué resuelve.** Este pase midió que **2 de 6 filas del plano son repositorios con
cero bytes de código**: `outageaustralia/au-nz-utility-outage-observatory` y
`ukoutage/uk-outage-status-widget` dan **404 en `index.html`, `package.json`,
`widget.js`, `src/index.js`, `llms.txt` y `.gitignore`** — las seis, los dos — con
**licencia, estrellas, fecha de empuje y descripción en verde**.

**Cableado — cuatro sondas en orden de coste creciente, y la cuarta es nueva:**

```
1. search/repositories  →  default_branch, license.spdx_id, pushed_at, stars
                           (NOTA: repos/{owner}/{repo} esta VEDADO fuera del
                            alcance de la sesion; search sirve los mismos campos)
2. git ls-remote        →  rc=0 vivo / rc=128 no (NUNCA curl -sI: GitHub sirve
                           200 desde una pagina blanda)
3. raw .../LICENSE      →  concesion real por bytes + sha256_12
                           (cuerpo de ausencia: 14 B d5558cd419c8)
4. raw .../<ejecutable>  →  🥇 HAY ALGO AHI
                           probar >=4 de: package.json, index.html, src/*,
                           pyproject.toml, go.mod, pom.xml, Cargo.toml, .gitignore
                           TODOS 404 + README presente  =>  BACKLINK, no oferta
```

**Veredicto que emite:** `HAS_CODE` / `README_ONLY` / `UNKNOWN` (cuando las sondas
no cubren el ecosistema del repo — un repo Elixir no se detecta con `package.json`).
🥇 **`UNKNOWN` es obligatorio: la ausencia de las rutas que YO probé no es la
ausencia de código, y un veredicto negativo sin cobertura declarada es el mismo
error que esta casa lleva 54 pases corrigiendo en el campo de la API.**

**Dónde va.** En el pipeline de ingesta, **antes** de que la fila entre en
`agents/top.md`, no en un informe posterior. Coste: **un `curl` por repo**.
📌 **Nominación nº 1 para el `pase 55`, con predicción sellada: de las 956
direcciones de repo de esta KB, más del 90 % sirven al menos un fichero que no sea
`README.md` ni `LICENSE`.**


## Recetas del pase 53 (2026-12-18) — la puerta nº 26: comprar el catálogo y construir el CRITERIO DE RECUENTO

**Regla del plano, antes de las recetas.** En las puertas 1–24 la propuesta fue
*construir*, porque no había sustrato. En la **puerta 25** fue *adoptar y
energizar*, porque el sustrato existía maduro y era de otro sector. 🥇 **Aquí es
la tercera forma de las 26: ADOPTAR EL CONTINENTE Y CONSTRUIR EL CRITERIO.** El
catálogo de datos abiertos existe, tiene 5.174 ★ y lo despliega ya el propio
regulador brasileño; **lo que no existe en ningún repo del mundo es el libro de
reglas versionado que hace comparable el número publicado**, y es justo lo que un
regulador admite por escrito echar en falta.

🔴 **Y la frontera de licencia de este plano NO va por el binario ni por el
proceso, sino por el DATASET DE SALIDA** (`T399`): la ODbL impone share-alike
sobre la **base derivada**. Si la receta ingiere una base ODbL y el entregable es
una base, **esa cláusula se escribe en la propuesta, no se descubre en la
auditoría.**

---

## Receta 217 — Reconciliador de series de reclamaciones (el entregable que el AER dice que le falta)

**Caso de uso:** una comercializadora o un regulador que publica una serie de
reclamaciones y necesita compararla con la del defensor del pueblo, o consigo
misma después de corregir su forma de contar — el caso Origin Energy, literal.
**Región de arranque:** APAC (AU), trasladable a EMEA (UK) sin cambio de forma.
**Licencias:** MIT + Apache-2.0 + AGPL-3.0 (servicio) — **frontera declarada**.

```
  [AER / Ofgem: serie del obligado]      [defensor: serie del esquema]
                 │                                    │
                 └──────────────┬─────────────────────┘
                                ▼
                 frictionless-py  (MIT)  ── Table Schema por serie,
                                            con el CRITERIO como campo
                                            del Data Package, no nota al pie
                                ▼
                 reconciliador   (código propio, propietario)
                   · mapa de definiciones (qué cuenta como 1 reclamación)
                   · reloj: periodo y fecha de corte
                   · exclusiones declaradas (umbral, major event day)
                   · diff de criterio entre versiones de la serie
                                ▼
                 CKAN (AGPL-3.0, servicio gestionado) ── publicación
                                ▼
                 mcp-ofgem (MIT) como PATRÓN de superficie agéntica
```

```python
# El núcleo no es el panel: es que un valor publicado NUNCA viaje sin su criterio.
from frictionless import Package, Resource, Schema

CRITERIO = {                      # versionado, con digesto, igual que una licencia
    "unidad":        "una reclamación = un contacto registrado como queja por el obligado",
    "reloj":         "trimestral, corte el último día del trimestre",
    "exclusiones":   ["major event day segun IEEE 1366 umbral 2.5 sigma log-normal"],
    "umbral_cobertura": ">1e6 cuentas y >=1 anio completo",   # Ofgem, declarado
    "version":       "2026-Q3",
    "cambios_desde": "2026-Q2: el obligado corrigio el registro (caso Origin)",
}

pkg = Package(resources=[Resource(path="complaints_q3_2026.csv",
                                  schema=Schema.from_descriptor({...}))])
pkg.custom["counting_rule"] = CRITERIO          # viaja DENTRO del paquete
pkg.to_json("datapackage.json")
# Regla dura: si falta counting_rule, el pipeline NO publica. Un numero sin
# criterio es exactamente lo que este plano midio que no sirve para decidir.
```

**Por qué esta receta y no un panel:** los seis paneles abiertos del plano
pintan el número. **Ninguno registra qué cambió cuando el obligado cambió de
forma de contar**, que es la única razón por la que la serie del AER bajó.

---

## Receta 218 — Auditoría del intervalo defendible (reproducir `blinkrate` sobre la serie del cliente)

**Caso de uso:** un comprador que compara obligados —comisión estatal, gran
consumidor industrial con cláusula de fiabilidad, aseguradora— y necesita saber
qué parte del ranking es la red y qué parte la regla.
**Región:** North America (EIA Form 861), trasladable a cualquier serie con
exclusión de *major event days*.
**Licencias:** Apache-2.0 (`blinkrate`) + MIT (`frictionless-py`) — **las dos
permisivas, el entregable puede ser cerrado.**

```
  EIA Form 861 (dominio publico) ──► ASM-21/blinkrate  (Apache-2.0,
                                      LICENSE 11.945 B 9ec816f5d8f6)
         │                              · barrido de umbral 1–15 dias/ano
         │                              · 6 reglas de promediado
         │                              · log-normal vs Laplace
         ▼
  salida: INTERVALO, no punto  ──►  informe de posicion relativa
                                    "su cuartil cambia / no cambia segun
                                     que serie publicada se use"
```

**El entregable que se factura** no es «su SAIDI es X» sino **«su SAIDI
defendible está entre X₁ y X₂, su cuartil es estable / inestable, y aquí está qué
elección lo mueve»**. Magnitudes medidas por el repo, citables en la propuesta:
**14,32x** de rango nacional en un año; **2,07x** sólo por promediado; **la mitad
del campo de grandes utilities** cambia de cuartil según la serie elegida.

⚠️ **Dos cautelas que van en la propuesta, no en el anexo:** la log-normalidad
**falla** en las dos utilities con datos diarios recuperados, así que el modelo
de IEEE 1366 no describe sus propios datos; y el **DOI de Zenodo del repo no
pudo verificarse** en este pase (`zenodo.org` rechazado), así que se cita por
digesto de `README` (**15.517 B** `dedc600eedd3`).

---

## Receta 219 — Publicación voluntaria comparable para quien queda FUERA del umbral

**Caso de uso:** comercializadora británica pequeña o entrante, excluida del
agregado trimestral de Ofgem por no llegar al millón de cuentas o no tener un año
completo de datos, que **no puede demostrar que lo hace mejor que los grandes
porque la serie oficial no la incluye**.
**Región:** EMEA (UK). **Licencias:** MIT de punta a punta.

```
  datos internos del obligado
        ▼
  frictionless-py (MIT) ── MISMO Table Schema que publica Ofgem
        ▼                   (comparable POR CONSTRUCCION, no por conversion)
  publicacion propia (web del obligado — el UK ya lo hace: "many energy
                      suppliers publish complaints data on their websites")
        ▼
  superficie agentica con el patron de pipeworx-io/mcp-ofgem (MIT,
  LICENSE 1.070 B 42501667035e): ofgem_datasets / ofgem_dataset_rows
```

🥇 **La jugada comercial, en una línea: el umbral de Ofgem es a la vez un alivio
regulatorio y un agujero competitivo, y el segundo se vende mejor que el
primero.** Publicar voluntariamente **con el esquema del regulador** convierte una
exclusión en una ventaja demostrable.

---

## Receta 220 — Portal de dato abierto sectorial, con la frontera AGPL escrita el día uno

**Caso de uso:** un regulador o una asociación sectorial que debe publicar
estadística reutilizable, no un PDF. **Región:** LATAM como referencia viva —
`dadosabertos.aneel.gov.br` es un despliegue de esta clase.
**Licencias:** 🔴 **AGPL-3.0 (CKAN o udata) como SERVICIO GESTIONADO + MIT
(`frictionless-py`) dentro del entregable.**

| Pieza | Repo | Licencia por bytes | Rol |
|---|---|---|---|
| catálogo | [`ckan/ckan`](https://github.com/ckan/ckan) | 🟡 AGPL-3.0 **por referencia** + BSD-3 sobre `ckan/lib/pagination.py` · `LICENSE.txt` **2.504 B** `843897bdf5db` | el continente |
| alternativa | [`opendatateam/udata`](https://github.com/opendatateam/udata) | 🟡 AGPL-3.0 texto completo · `LICENSE` **34.520 B** `57c8ff33c9c0` | portal *social* |
| esquema | [`frictionlessdata/frictionless-py`](https://github.com/frictionlessdata/frictionless-py) | 🟢 MIT | convierte «publiqué un XLSX» en «publiqué un dataset con esquema» |
| normalizador regional | [`Quantilica/aneel-fetcher`](https://github.com/Quantilica/aneel-fetcher) | 🟢 MIT · `LICENSE` **1.067 B** `81dfe0b57f47` | ingesta del dato abierto de ANEEL |

🔴 **Tres cláusulas que van en el contrato, no en la auditoría:**
1. **AGPL en servicio web**: CKAN/udata se entregan como **servicio gestionado**;
   el producto propietario del proyecto es el **criterio** y la **validación**, no
   el portal.
2. **El carve-out por FICHERO**: `ckan/lib/pagination.py` es BSD-3 *«contains
   PARTS of»* WebHelpers. **Ningún veredicto escalar describe este repo**
   (`T398`).
3. **El dato de entrada tiene sus propios términos**: si entra una base ODbL
   (`tarifas-aneel-odbl`, 25.278 B `607680718977`), **el share-alike alcanza la
   base de salida** (`T399`). `code_licence` y `data_terms` son dos veredictos,
   no uno.

---

## Recetas del pase 52 (2026-12-18) — la puerta nº 25: comprar el expediente y construir el RELOJ

**Regla del plano, antes de las recetas.** En 24 puertas la propuesta fue
*construir*, porque no había sustrato. 🥇 **Ésta es la primera en que el sustrato
existe, es maduro y tiene 41.627 ★ — y es de otro sector.** Así que la
arquitectura cambia de forma: **no se construye el expediente, se compra; lo que
se construye es el RELOJ ESTATUTARIO, que es lo único que ningún helpdesk
abierto del mundo modela.**

🔴 **Y la frontera de licencia va por RUTA, no por repo** (`pase 52`,
`repos/foundations.md`): desplegar `chatwoot` **sin tocar `enterprise/`** es MIT
Expat; tocar `enterprise/` es un contrato propietario por asientos. **Esa
frontera se escribe en el contrato de la propuesta, no se descubre en la
auditoría.**

---

## Receta 205 — Reloj estatutario de reclamación, con DESTINATARIO (el núcleo de las tres siguientes)

**Para quién:** cualquier comercializadora, distribuidora u operador de punto de
medida con obligación de atender reclamaciones en DE, UK, IN o BR.

**Componentes, todos verificados en este pase:**

| Pieza | Repo | Licencia **por bytes** | Papel |
|---|---|---|---|
| Expediente | [chatwoot/chatwoot](https://github.com/chatwoot/chatwoot) · rama 🔴 `develop` | 🟡 MIT Expat **en la raíz** (1.581 B, `602d38a80831`) · 🔴 propietaria en `enterprise/` (2.207 B, `4c7b8e19559f`) | recepción multicanal, hilo, asignación, API y webhooks |
| Reloj | **propio, MIT, 200–400 líneas** | 🟢 MIT | lo que falta |
| Referencia del modelo | `compose/code/p52-complaint-clock/` (`PASS=51 FAIL=0`) | — | `Clock`, `CLOCKS`, `addressee_decides_deliverable()` |

**Cableado:**

```
[chatwoot · contenedor aislado · `enterprise/` NO desplegado]
      │  webhook: conversation_created / conversation_status_changed
      ▼
[reloj estatutario — servicio MIT propio]
      ├─ destinatario:  CONSUMER | REGULATOR      ← decide el ENTREGABLE
      ├─ unidad:        naturales | hábiles + festivos de la jurisdicción
      ├─ arranque:      ¿el protocolo del cliente, o el traslado del regulador?
      ├─ validador de negativa motivada (4 elementos del § 111a)
      └─ al vencer: ¿abre instancia siguiente, o sólo pinta de rojo?
      ▼
[salida A: acuse + notificación a la persona]   ← DE · UK · IN · BR
[salida B: informe + export al regulador]       ← NA
```

🔴 **El parámetro que no se puede dejar por defecto:** `destinatario`. En las
cuatro jurisdicciones norteamericanas medidas el plazo corre **hacia la
comisión** y arranca **cuando ésta traslada el expediente**, no cuando el cliente
se queja. **Una instalación con el valor equivocado cumple el plazo equivocado.**

**Qué NO prometer:** que el reloj produzca efecto jurídico por sí mismo. Produce
**trazabilidad y aviso**; la consecuencia la fija la norma.

---

## Receta 206 — Validador de respuesta negativa para el § 111a EnWG (EMEA)

**Para quién:** suministradores, **operadores de punto de medida** y prestadores
de servicios de medición en Alemania — los tres están nombrados en el texto.

**El entregable es una FUNCIÓN DE VALIDACIÓN, no una pantalla.** El § 111a hace
que una respuesta negativa sea **incompleta** si le falta cualquiera de estos
cuatro elementos, y **ningún helpdesk abierto lo modela**:

| # | Elemento exigido | Comprobación automatizable |
|---|---|---|
| 1 | motivos **in Textform** | ¿hay cuerpo motivado, no una plantilla vacía? |
| 2 | referencia al procedimiento del **§ 111b** | ¿cita el procedimiento? |
| 3 | **dirección y página web** del órgano de conciliación | ¿ambas presentes y resolubles? |
| 4 | declaración de que **está obligada a participar** | ¿frase presente? |

**Más dos deberes de canal que no van en la respuesta:** publicarlo **en la
propia web de la empresa**, e **informar a las otras empresas de la cadena** que
puedan subsanar la reclamación — 🥇 **este último convierte el validador en un
problema de INTEGRACIÓN ENTRE OPERADORES, no de interfaz**, y es lo que lo
conecta con la puerta nº 24: el operador de punto de medida está dentro del
§ 111a y es quien tiene la lectura.

**Cableado:** `chatwoot` (o `zammad`, 🔴 AGPL, **aislado por proceso**) emite el
borrador de respuesta → el validador MIT lo rechaza con una lista de elementos
faltantes → sólo entonces se permite marcar la conversación como resuelta.

⚠️ **Advertencia de vigencia obligatoria en la propuesta:** el § 111a se leyó por
espejo markdown de clase **INDATADA** (`G52-1`): **el contenido está corroborado,
la versión no.** Antes de facturar, **verificar el texto contra fuente oficial** —
que en esta sesión está rechazada por política de red, 25.º pase consecutivo.

---

## Receta 207 — Portal + app + seguimiento de CGRF para una *discom* india (APAC)

**Para quién:** distribuidoras indias, ante el borrador de enmienda a las
*Electricity (Rights of Consumers) Rules* que **exige por su nombre** portales
web, aplicaciones móviles, vistas virtuales y seguimiento del expediente.

🥇 **Es la única receta de las 25 puertas cuyo artefacto lo nombra el
regulador.** Y el sustrato existe: **25 repos agénticos sobre este deber**.
🔴 **Y no sirve ninguno: techo de 1 ★, 22 de 25 sin licencia, 0 de energía.**

**Qué se toma y qué no:**

| Pieza | De dónde | Licencia | Veredicto |
|---|---|---|---|
| Expediente y canal | `chatwoot` (raíz) | 🟢 MIT Expat | **se toma** |
| Reloj 30/45 días + escalado a los 90 | `Receta 205` | 🟢 MIT propio | **se construye** |
| Multilingüe (marathi/hindi/inglés) | 🔴 **ninguno embarcable** | — | **se construye**; los dos repos de Nanded son referencia de REQUISITOS, no de código |
| Puerta de política | [KushaagraBhatnagar/nivaran](https://github.com/KushaagraBhatnagar/nivaran) | 🔴 **sin licencia** | **sólo como referencia de diseño**: es el único del plano que declara *policy-gated*, que es justo lo que un deber con plazo necesita |
| Arquitectura de 3 agentes | [rjena3214/grievance-system](https://github.com/rjena3214/grievance-system) | 🔴 **sin licencia** | **ídem, sólo lectura** |

⚠️ **Dos fechas de efecto en conflicto (`G52-5`): 2026-10-01 según el primer
borrador y 2027-04-01 según el revisado. La ventana de comentarios cierra el
2026-12-23.** **No prometer una fecha; prometer una arquitectura que tolere las
dos.**

---

## Receta 208 — Línea base de reclamaciones con el DENOMINADOR declarado (transversal, y es una receta de METODOLOGÍA)

**Para quién:** cualquier propuesta que use estadísticas públicas de
reclamaciones como línea base de mejora — que es, en la práctica, **todas**.

🔴 **El defecto que esta receta existe para evitar.** Un informe de octubre de
2026 mide que **EWON (NSW) no tiene jurisdicción sobre proveedores no miembros**,
de modo que sus cifras sobre solar y baterías **salen sesgadas por la frontera
de pertenencia al esquema**. ⇒ 📌 **La cifra pública no mide el problema: mide la
intersección del problema con el padrón del esquema.**

**El procedimiento, cuatro pasos y ninguno es software:**

1. **Nombrar el padrón.** ¿Quién está obligado a pertenecer, y quién no? En AU
   la pertenencia es la condición; en DE la obligación de participar es
   universal para la empresa; en BR el escalado pasa por agencia estatal **o**
   ANEEL según el estado, lo que **parte la serie por jurisdicción**.
2. **Medir la fracción fuera del padrón**, o declarar que no se puede medir.
3. **Publicar el denominador en la misma tabla que el numerador.** Nunca una tasa
   sin su `n` — y **con `n ≤ 10`, decir en la misma línea que no es una tasa**
   (deuda 11 de `automotive`).
4. **Separar «no reclamado» de «reclamado fuera del esquema».** Son el mismo cero
   en los datos y dos realidades opuestas en el negocio.

**Entregable:** una nota de método de una página que acompaña a la línea base.
🥇 **Vale más que un dashboard, porque un dashboard construido sobre el
denominador equivocado es exactamente igual de convincente que uno correcto.**

---

## Actualización del pase 52 a «qué **no** proponer»

- ❌ **No proponer `zammad`, `freescout` ni `osTicket` como base de PRODUCTO.**
  AGPL-3.0 (34.523 B / 34.520 B leídos por bytes) y GPL-2.0. Sirven **aislados
  por proceso**, nunca integrados en un entregable propietario.
- ❌ **No proponer `Peppermint-Lab/peppermint` en absoluto.** Su recorte, leído
  literalmente, declara **comercial el repositorio entero** delegando a un
  fichero que concede AGPLv3. **Hasta que el autor lo aclare, es ambiguo, y lo
  ambiguo no se embarca.**
- ❌ **No tocar `chatwoot/enterprise/`** sin contrato de asientos. **Y no asumir
  que la rama es `main`:** es `develop` en 4 de los 5 helpdesks mayores.
- ❌ **No reutilizar ninguno de los 25 repos agénticos del eje indio.** 22 de 25
  **no tienen fichero de licencia**, y el techo del plano entero es **1 ★**.
  Son **referencia de requisitos**, nunca dependencias.
- ❌ **No citar plazos brasileños como vigentes al pie de la letra** hasta cerrar
  `G52-9`: la **REN 1.174 de 2026-10-27** modificó pasajes de la REN 1.000, y
  esta KB la cita 8 veces sin esa advertencia.
- ❌ **No vender «gestión de reclamaciones» en Norteamérica con el producto
  europeo.** Allí la respuesta se le debe **a la comisión** y arranca con **su**
  traslado: es un informe de cumplimiento, no un expediente con acuse.

## Regla de arquitectura que atraviesa todas las recetas

El vertical energético es **copyleft** (AGPL/GPL) y la capa de agentes es **MIT**. Por eso toda
receta separa los dos con un límite de proceso:

```
[Plataforma vertical open source — AGPL/GPL, contenedor aislado]
                     ↕  (sólo su propia API / protocolo)
[Capa de herramientas MCP — MIT/BSD]
                     ↕
[Agentes + orquestación — código del cliente, propietario]
                     ↕
[UI conversacional / API]
```

Y la regla de seguridad heredada del pase de automotive, que aquí aplica igual:
**el texto del razonamiento del agente se loguea para el operador y nunca llega al actuador.**
En energía el actuador es un setpoint, un breaker o un despacho: el agente propone, el sistema de
control valida y ejecuta.

---

### Receta 1 — Copiloto de estudios de interconexión de carga grande

**Para**: utilities y RTOs de North America bajo las *show-cause orders* de FERC del 18-jun-2026
(PJM, MISO, SPP, CAISO, ISO-NE, NYISO), y para desarrolladores de datacenter en cola.

- **Punto de partida**: [`e2nIEE/pandapower`](https://github.com/e2nIEE/pandapower) (BSD-3-Clause,
  1331 ★) para load flow y OPF de distribución; [`PyPSA/PyPSA`](https://github.com/PyPSA/PyPSA)
  (MIT, 2248 ★) para escenarios de transmisión y expansión.
- **Agentes**: [`Power-Agent/PowerMCP`](https://github.com/Power-Agent/PowerMCP) (MIT) expone los
  solvers como tools; [`Power-Agent/PowerWF`](https://github.com/Power-Agent/PowerWF) (MIT) encadena
  el workflow de estudio; [`Power-Agent/PowerAgentBench`](https://github.com/Power-Agent/PowerAgentBench)
  (MIT) para medir si el agente realmente acierta antes de mostrarlo a un cliente.
- **Cableado**: el agente recibe el pedido de interconexión en lenguaje natural → `PowerWF` arma el
  caso → `PowerMCP` invoca `pandapower`/`PyPSA` con los escenarios N-1 → el agente redacta el
  informe regulatorio citando cada corrida. **Los números salen del solver, nunca del modelo.**
- **Entregable**: informe de estudio con trazabilidad de cada corrida + paquete de escenarios
  reproducible.
- **Licencias**: todo BSD/MIT. **Sin restricción de distribución.**
- **Tiempo estimado**: 6–9 semanas para un piloto de una jurisdicción.

---

### Receta 2 — Expediente de cumplimiento AI Act para forecasting de red (EMEA)

**Para**: TSO/DSO europeos. Gestión de red y load forecasting se tratan generalmente como **alto
riesgo** del Anexo III; obligaciones desde el **2-dic-2027** (Reglamento (UE) 2026/1744). En
Alemania supervisa **BNetzA** desde el 29-jul-2026.

- **Punto de partida**: [`OpenSTEF/openstef`](https://github.com/OpenSTEF/openstef) (**MPL-2.0**,
  183 ★) — pipeline de forecasting de corto plazo ya en producción en utilities europeas, de LF
  Energy. Baseline estadístico obligatorio con
  [`Nixtla/statsforecast`](https://github.com/Nixtla/statsforecast) (Apache-2.0, 4980 ★).
- **Agentes**: agente de documentación que genera el expediente técnico desde los artefactos del
  pipeline (datasets, métricas, drift, decisiones de modelo) — no un agente que *haga* el forecast.
- **Cableado**: `openstef` emite forecast + métricas versionadas → el agente compila el expediente
  del Art. 11 (gestión de riesgos, gobernanza de datos, supervisión humana, exactitud) → revisión
  humana obligatoria antes de firmar. El agente **nunca** altera un forecast.
- **Por qué funciona comercialmente**: `openstef` es MPL-2.0 y de autoría de los propios operadores
  (Alliander + RTE) → responde soberanía digital y procedencia del código en la misma propuesta.
- **Licencias**: MPL-2.0 (copyleft por archivo, no contamina el resto) + Apache-2.0.
- **Tiempo estimado**: 10–14 semanas; tiene **fecha límite legal**, lo que facilita la aprobación.

---

### Receta 3 — Modernización de centro de control con stack de origen regional (LATAM)

**Para**: utilities de Brasil, Chile, México. Diferenciador: software de control de red de
**autoría brasileña verificable** (Ricardo L. Olsen, Porto Alegre, desde 1998).

- **Punto de partida**: [`riclolsen/json-scada`](https://github.com/riclolsen/json-scada)
  (**GPL-3.0**, 513 ★) — SCADA/EMS/IIoT con IEC 61850, ICCP, IEC 60870-5-101/104, DNP3, OPC-UA,
  OPC-DA, Modbus, MQTT/Sparkplug B sobre MongoDB + PostgreSQL/TimescaleDB + Grafana.
  HMI de subestación con [`riclolsen/OSHMI`](https://github.com/riclolsen/OSHMI) (GPL-3.0, 467 ★).
- **Agentes**: capa de asistente de operador **en proceso separado**, leyendo el histórico
  (TimescaleDB) y escribiendo **sólo** vía la API de json-scada.
- **Cableado**: `json-scada` sigue siendo el sistema de registro y el único que habla con campo →
  el agente consulta histórico y propone → el operador aprueba → la acción entra por la API del
  SCADA con su propia validación. El agente **no** tiene ruta al protocolo de campo.
- **⚠️ Licencia, y es la decisión central**: GPL-3.0. Contenedor aislado + comunicación por API
  **no** deriva obra; enlazarlo en el producto propietario del cliente **sí**. Este límite es el
  diseño, no un detalle.
- **Tiempo estimado**: 8–12 semanas para un piloto de un centro de control.

---

### Receta 4 — Flexibilidad de carga de datacenter como producto de red

**Para**: operadores de datacenter negociando interconexión (los seis RTOs de FERC; Brasil, Chile,
México con colas de interconexión) y utilities que quieren comprar flexibilidad en vez de construir
planta.

- **Punto de partida**: [`dos-group/vessim`](https://github.com/dos-group/vessim) (MIT, 103 ★)
  simula el sistema energético del datacenter (carbono, batería, PV on-site);
  [`hubblo-org/scaphandre`](https://github.com/hubblo-org/scaphandre) (Apache-2.0, 2019 ★) mide el
  consumo real del cómputo; [`Green-Software-Foundation/carbon-aware-sdk`](https://github.com/Green-Software-Foundation/carbon-aware-sdk)
  (MIT, 600 ★) desplaza carga según intensidad de carbono.
- **Agentes**: agente de negociación de flexibilidad que, dado el perfil medido, cuantifica cuántos
  MW y por cuántas horas puede ofrecer el sitio, y a qué costo de SLA.
- **Cableado**: `scaphandre` → métricas reales a Prometheus → `vessim` simula escenarios de
  curtailment con batería y PV → `carbon-aware-sdk` ejecuta el desplazamiento de carga diferible →
  el agente redacta la oferta de flexibilidad con datos propios, no supuestos.
- **Por qué ahora**: un estudio comisionado por Duke indica que cargas flexibles evitarían decenas
  de miles de millones en plantas nuevas; es argumento con contraparte compradora.
- **Licencias**: MIT + Apache-2.0. **Empotrable sin restricción.**
- **Tiempo estimado**: 5–8 semanas.

---

### Receta 5 — Agente de eficiencia de edificios sobre modelo calibrado

**Para**: portfolios inmobiliarios corporativos, campus, retail y hospitales (aplica en las cuatro
regiones; el vertical con el camino más corto a ahorro demostrable).

- **Punto de partida**: [`NatLabRockies/EnergyPlus`](https://github.com/NatLabRockies/EnergyPlus)
  (BSD-3 **+ cláusula de marca**, 1623 ★) como motor de simulación;
  [`MyEMS/myems`](https://github.com/MyEMS/myems) (MIT, 763 ★) como EMS de registro para
  electricidad, agua, gas, frío y calor.
- **Agentes**: [`LBNL-ETA/EnergyPlus-MCP`](https://github.com/LBNL-ETA/EnergyPlus-MCP) (BSD
  modificada, 130 ★) — **35 tools** para cargar/validar IDF, inspeccionar zonas, schedules y cargas,
  modificar iluminación/equipos/infiltración, correr simulación y graficar. Para control aprendido:
  [`ugr-sail/sinergym`](https://github.com/ugr-sail/sinergym) (MIT, 242 ★).
- **Cableado**: `MyEMS` provee consumo medido → `EnergyPlus-MCP` deja al agente calibrar el modelo
  IDF contra ese consumo real → el agente propone retrofits y **cuantifica cada uno con una corrida
  de simulación** → `sinergym` entrena la política de HVAC si se avanza a control.
- **⚠️ Dos cuidados de licencia**: (1) EnergyPlus prohíbe usar "EnergyPlus", "E+" o nombres
  confundibles en nombre de empresa, producto o publicidad sin consentimiento escrito del U.S. DOE
  → relevante si el entregable es marca blanca. (2) `EnergyPlus-MCP` **no tiene archivo `LICENSE`**
  (README declara BSD modificada, texto en `License.txt`), versión **0.1.0** → revisión legal antes
  de producción, contacto IPO@lbl.gov.
- **Tiempo estimado**: 6–10 semanas por portfolio piloto.

---

### Receta 6 — Agregador de carga de EV y V2G (EMEA primero, luego APAC)

**Para**: utilities, retailers de energía y operadores de flota. Es el vertical con **más masa
crítica de comunidad** de todo el ecosistema energético open source.

- **Punto de partida**: [`evcc-io/evcc`](https://github.com/evcc-io/evcc) (MIT, **7638 ★ / 1649
  forks**) para carga inteligente con excedente solar y tarifa dinámica;
  [`steve-community/steve`](https://github.com/steve-community/steve) (GPL-3.0, 1151 ★) como backend
  OCPP; [`mobilityhouse/ocpp`](https://github.com/mobilityhouse/ocpp) (MIT, 1052 ★) si se
  implementa el protocolo a medida.
- **Optimización**: [`Akkudoktor-EOS/EOS`](https://github.com/Akkudoktor-EOS/EOS) (Apache-2.0,
  1731 ★) resuelve el despacho con PV, batería y precio horario.
- **Agentes**: agente de planificación que negocia entre confort del usuario, precio y señal de red;
  en APAC, mismo patrón que **ITOCHU + Lunar con Gridshare** para baterías residenciales en Japón.
- **Cableado**: `steve`/`ocpp` hablan con los cargadores → `evcc` decide por sitio → `EOS` optimiza
  la cartera agregada contra precio y restricción de red → el agente explica al usuario por qué su
  auto cargará a las 3am y permite override.
- **Licencias**: `evcc`/`ocpp`/`EOS` permisivas; **`steve` es GPL-3.0** → aislar como servicio.
- **Tiempo estimado**: 8–12 semanas para un piloto de agregación.

---

### Receta 7 — Sandbox de mercado eléctrico para decisiones de inversión y política (EMEA / LATAM)

**Para**: generadores, retailers de energía, reguladores y fondos de infraestructura que necesitan
responder "¿qué pasa con mi margen si cambia la regla / entra 2 GW de solar / sube el CO₂?".
Reemplaza al consultor que entrega un Excel que nadie puede re-correr.

- **Motor de mercado**: [`assume-framework/assume`](https://github.com/assume-framework/assume)
  (**MIT**, 128 ★, push 2026-11-19) — agentes que representan actores de mercado con sus propias
  estrategias de oferta. Fraunhofer IEE / INATECH / TU Dresden.
- **Red detrás del mercado**: [`PyPSA/PyPSA`](https://github.com/PyPSA/PyPSA) (MIT, 2248 ★) para la
  restricción física, y [`e2nIEE/pandapower`](https://github.com/e2nIEE/pandapower) (BSD-3, 1331 ★)
  si el estudio baja a nivel de red real.
- **Datos de precio reales como condición de contorno**: Europa con
  [`JaccoR/hass-entso-e`](https://github.com/JaccoR/hass-entso-e) (Apache-2.0, 280 ★) o
  [`acruzgarcia/OMIEData`](https://github.com/acruzgarcia/OMIEData) (MIT, 38 ★, mercado ibérico);
  Colombia con [`EquipoAnaliticaXM/API_XM`](https://github.com/EquipoAnaliticaXM/API_XM) (MIT, 75 ★).
- **Baseline obligatorio antes de cualquier modelo**:
  [`Nixtla/statsforecast`](https://github.com/Nixtla/statsforecast) (Apache-2.0, 4980 ★).
- **Cableado**: `API_XM`/`entso-e` cargan el histórico de precio y demanda → `assume` corre los
  escenarios de oferta → `PyPSA` valida factibilidad física → el agente LLM **redacta el informe de
  escenarios y explica la sensibilidad**, con los números saliendo del simulador y nunca del modelo.
- ⚠️ **Límite que hay que escribir en la propuesta**: esto **simula**, no opera. Ningún componente
  coloca ofertas en un mercado real, y no existe open source que lo haga. Si el cliente pide un bot
  de trading, el proyecto es otro y la base no es ésta.
- **Licencias**: todo **MIT / Apache-2.0 / BSD-3** → empotrable en producto de cliente.
- **Tiempo estimado**: 8–12 semanas para el primer escenario reproducible.

---

### Receta 8 — Analítica de flota de activos renovables (aplica en las cuatro regiones)

**Para**: operadores de parques eólicos y solares, fondos que los tienen en cartera, y aseguradoras.
Pregunta real del cliente: *"¿este parque rinde menos por el recurso, por suciedad, por degradación
o porque algo está roto?"* — cuatro causas con cuatro respuestas comerciales distintas.

- **Eólico**: [`NatLabRockies/OpenOA`](https://github.com/NatLabRockies/OpenOA) (**BSD-3**, 259 ★) —
  metodologías de *operational assessment*: AEP, pérdidas, disponibilidad e incertidumbre. Es el
  estándar que una due diligence reconoce.
- **Datos eólicos para calibrar y entrenar**:
  [`sltzgs/OpenWindSCADA`](https://github.com/sltzgs/OpenWindSCADA) (GPL-3.0, 259 ★) — datasets
  abiertos de SCADA. ⚠️ **GPL-3.0**: usar los *datos* y el método; no empotrar su código.
- **Fotovoltaico**: [`NatLabRockies/rdtools`](https://github.com/NatLabRockies/rdtools) (MIT, 190 ★)
  para tasa de degradación y suciedad, y [`pvlib/pvanalytics`](https://github.com/pvlib/pvanalytics)
  (MIT, 145 ★) para control de calidad previo — sin este paso, la degradación medida es ruido.
- **Modelo de referencia de lo que *debería* producir**:
  [`pvlib/pvlib-python`](https://github.com/pvlib/pvlib-python) (BSD-3, 1730 ★).
- **Cableado**: `pvanalytics` limpia y etiqueta → `pvlib` genera el esperado → `rdtools`/`OpenOA`
  separan recurso de pérdida real → el agente **escribe el informe por activo y prioriza
  intervenciones**, citando siempre la métrica y el método que la produjo. El agente no recalcula
  performance: la lee.
- **Por qué funciona comercialmente**: el output es un número que la industria ya acepta
  (*operational assessment*, *performance loss rate*), no un score propietario que haya que
  defender. Eso acorta la discusión técnica con el cliente a la mitad.
- **Licencias**: BSD-3 + MIT en el código; GPL-3.0 sólo en datasets.
- **Tiempo estimado**: 6–10 semanas por tecnología (eólico o PV), no por parque.

---

### Receta 9 — Estudio de alimentador de distribución con DER (North America primero)

**Para**: DSOs y cooperativas eléctricas que reciben solicitudes de conexión de solar en techo,
baterías y cargadores y necesitan responder *"¿entra en este alimentador?"* en días, no en meses.

- **Motor de distribución**:
  [`dss-extensions/OpenDSSDirect.py`](https://github.com/dss-extensions/OpenDSSDirect.py)
  (**BSD-3 + derechos del gobierno de EE. UU.**, 119 ★) sobre el motor OpenDSS de EPRI, que es el
  que el regulador y la ingeniería del cliente ya reconocen.
- **Alternativa / contraste de resultados**:
  [`e2nIEE/pandapower`](https://github.com/e2nIEE/pandapower) (BSD-3, 1331 ★) y
  [`PowerGridModel/power-grid-model`](https://github.com/PowerGridModel/power-grid-model) (MPL-2.0,
  262 ★, Alliander). Correr dos motores y comparar **es** el entregable de calidad.
- **Acoplamiento con edificios y mercado** (si el estudio lo pide):
  [`gridlab-d/gridlab-d`](https://github.com/gridlab-d/gridlab-d) (221 ★) — ⚠️ **licencia propia
  Battelle v5.3, no OSI ni SPDX**: resolver con legal **antes** de incluirlo, porque un gate
  automático de compliance la marcará como desconocida.
- **Ejecución en el borde si el proyecto llega a control**:
  [`VOLTTRON/volttron`](https://github.com/VOLTTRON/volttron) (**Apache-2.0**, 504 ★) — aloja agentes
  junto al equipo sin cláusula de red.
- **Cableado**: el agente recibe la solicitud de interconexión → arma el caso en `OpenDSSDirect.py`
  → corre el escenario (tensión, desbalance, sobrecarga, flujo inverso) → **un segundo motor valida**
  → el agente redacta el informe con el diagnóstico y las mitigaciones. Toda decisión de aprobar o
  rechazar queda con firma humana.
- **Por qué funciona comercialmente**: el cuello de botella de los DSOs es volumen de estudios
  repetitivos con criterio estable — exactamente lo que se automatiza bien y lo que es defendible
  ante un regulador porque el motor es el estándar de la industria.
- **Tiempo estimado**: 10–14 semanas; la calibración del modelo del alimentador es el riesgo, no el
  software.

---

### Receta 10 — Agente de inteligencia de mercado sobre datos del operador (LATAM, Colombia primero)

**Para**: generadores, comercializadores y grandes consumidores en Colombia; replicable en Brasil con
las fuentes del ONS. Es la receta con la **oferta más corta y la demanda ya visible**.

- **Sustrato de datos, publicado por la institución**:
  [`EquipoAnaliticaXM/API_XM`](https://github.com/EquipoAnaliticaXM/API_XM) — **MIT**,
  `Copyright (c) 2020 XM S.A. E.S.P.`, 75 ★, push 2026-11-10. XM es el **operador del Sistema
  Interconectado Nacional y administrador del mercado**. Más el org `datasets` (histórico, push
  2026-11-19).
- **Modelo de dominio reutilizable**:
  [`rebase-energy/energydatamodel`](https://github.com/rebase-energy/energydatamodel) (MIT, 99 ★)
  para no reinventar las estructuras de activo/serie/mercado en cada proyecto.
- **Forecast con baseline honesto**:
  [`Nixtla/statsforecast`](https://github.com/Nixtla/statsforecast) (Apache-2.0, 4980 ★); el modelo
  pesado sólo si gana al baseline, y se reporta por cuánto.
- **Escenarios de sistema**: [`calliope-project/calliope`](https://github.com/calliope-project/calliope)
  (Apache-2.0, 380 ★) o [`TemoaProject/temoa`](https://github.com/TemoaProject/temoa) (MIT, 116 ★).
  ⚠️ **No usar `pypsa-earth` para esto**: es **AGPL-3.0-or-later** y obliga a liberar el servicio si
  se expone por red. Es el error más caro disponible en esta categoría.
- **Capa agéntica**: agente que responde en lenguaje natural sobre precio de bolsa, demanda,
  generación por tecnología y emisiones; cita **siempre** la consulta a la API que produjo el número
  y el timestamp; nunca interpola ni redondea.
- **Cableado**: `API_XM` → almacenamiento de series → `energydatamodel` como esquema →
  `statsforecast` para proyección → agente para consulta y reporte, con la cita de la fuente en cada
  respuesta.
- **Por qué funciona comercialmente, y es el argumento fuerte**: ya existen proyectos personales
  haciendo esto **sin licencia y sin soporte** (`energyagent-colombia`, `tablero-xm` con push del
  2026-11-20). Hay demanda demostrada y ninguna oferta profesional. Y la procedencia es inatacable:
  *el operador del sistema publica el cliente bajo MIT*.
- **Licencias**: MIT + Apache-2.0 en todo el stack. Sin copyleft.
- **Tiempo estimado**: 6–8 semanas al primer agente con citación de fuente.

---

### Receta 11 — Red de gas / hidrógeno acoplada a la red eléctrica (EMEA)

**Para**: operadores de red de gas, utilities multi-energía y proyectos de hidrógeno industrial que
necesitan evaluar conversión o mezcla sin comprar una suite propietaria.

- **Flujo en tuberías**: [`e2nIEE/pandapipes`](https://github.com/e2nIEE/pandapipes)
  (**BSD-3-Clause** resuelta en el `LICENSE` crudo, 247 ★, Fraunhofer IEE) — gas, **hidrógeno** y
  calor, con el mismo diseño de API que `pandapower`.
- **Lado eléctrico**: [`e2nIEE/pandapower`](https://github.com/e2nIEE/pandapower) (BSD-3, 1331 ★).
  Misma casa, misma convención: el acoplamiento sectorial no requiere pegamento ad hoc.
- **Planificación por encima**: [`oemof/oemof-solph`](https://github.com/oemof/oemof-solph)
  (**MIT**, resuelta vía SPDX en `pyproject.toml`, 430 ★) para el despacho LP/MILP del sistema
  acoplado.
- **Cableado**: `oemof-solph` decide el despacho entre vectores → `pandapipes` verifica factibilidad
  hidráulica → `pandapower` verifica la eléctrica → el agente **documenta el caso y las
  violaciones**, no las resuelve.
- **Por qué este trío y no otro**: las tres licencias son permisivas y dos de las tres salen del
  mismo instituto, así que el modelo de datos ya es compatible. Es la combinación con menos
  integración inventada de toda esta página.
- **Tiempo estimado**: 8–12 semanas.

---

### Receta 12 — Modelo de yacimiento asistido por agentes (O&G, EMEA/LATAM)

**Para**: operadoras de upstream con simulación de yacimientos interna. Subsector que esta KB no
había cubierto, y el patrón de integración es **distinto a todo lo anterior**.

- **Simulador**: [`OPM/opm-simulators`](https://github.com/OPM/opm-simulators) (**GPL-3.0**, 182 ★) —
  OPM Flow, la referencia open source de simulación de yacimientos.
- **Orquestación de ensembles y asimilación de datos**:
  [`equinor/ert`](https://github.com/equinor/ert) (**GPL-3.0**, 167 ★) — herramienta de producción de
  Equinor para correr ensembles de modelos dinámicos.
- **Visualización**: [`equinor/webviz-subsurface`](https://github.com/equinor/webviz-subsurface)
  (**GPL-3.0**, 62 ★).
- ⚠️ **La restricción define la arquitectura, y no hay alternativa**: los tres son **GPL-3.0** y **no
  se encontró ningún equivalente permisivo con tracción** en upstream. El entregable propietario del
  cliente sólo existe si el simulador queda como **sistema de registro en contenedor aparte**, con
  intercambio por archivos o API. Enlazarlo en el binario del cliente deriva obra.
- **Cableado**: el agente prepara casos y perturbaciones → `ert` corre el ensemble invocando
  `OPM Flow` **como proceso externo** → el agente lee resultados y **redacta el informe de
  incertidumbre**, sin tocar la física ni ajustar parámetros por su cuenta.
- **Por qué funciona comercialmente**: el trabajo tedioso del ingeniero de yacimientos es preparar y
  comparar cientos de corridas. Eso se automatiza sin pedirle al agente ninguna decisión técnica.
- **Tiempo estimado**: 12–16 semanas; **incluir revisión legal de GPL en la semana 1**, no en la
  última.

---

### Receta 13 — Dimensionamiento y garantía de vida de un BESS (APAC primero, aplica en las cuatro regiones)

**Para**: desarrolladores de datacenter y de renovables que tienen que **demostrar** el
comportamiento de la batería, no estimarlo. En Singapur, Malasia y Corea el plan de almacenamiento y
vertido es condición de permiso del datacenter: esto deja de ser ingeniería de detalle y pasa a ser
el documento que desbloquea el proyecto.

- **Física de celda**: [`pybamm-team/PyBaMM`](https://github.com/pybamm-team/PyBaMM) (**BSD-3**,
  1737 ★) — modelos DFN/SPMe para degradación por ciclado y calendario bajo el perfil de uso real.
- **Del modelo de celda al sistema**:
  [`pybamm-team/liionpack`](https://github.com/pybamm-team/liionpack) (MIT, 120 ★) — desbalance
  térmico y de corriente en packs serie/paralelo; es donde aparecen los problemas que la celda sola
  no muestra.
- **Caso de negocio**: [`NatLabRockies/SAM`](https://github.com/NatLabRockies/SAM) (BSD-3, 498 ★)
  para el modelo tecno-económico, o su motor [`ssc`](https://github.com/NatLabRockies/ssc) si hay
  que embeberlo sin GUI.
- **Perfil de operación del que salen los ciclos**:
  [`citylearn-project/CityLearn`](https://github.com/citylearn-project/CityLearn) (MIT, 662 ★) o la
  serie real del cliente.
- **Efecto en red**: [`e2nIEE/pandapower`](https://github.com/e2nIEE/pandapower) (BSD-3) para el
  punto de conexión.
- **Cableado**: `CityLearn`/serie real genera el perfil de ciclado → `PyBaMM` lo convierte en
  degradación año a año → `liionpack` verifica que el pack aguanta → `SAM` traduce la curva de
  capacidad en flujo de caja y LCOS → `pandapower` confirma el punto de conexión. El agente
  **orquesta el barrido de escenarios** (química, C-rate, profundidad de descarga, temperatura) y
  redacta el expediente; no inventa la física.
- **Por qué funciona comercialmente**: el entregable es una **curva de capacidad garantizada con
  método trazable**, que es exactamente lo que piden un financiador y un regulador de permisos.
- **Licencias**: BSD-3 + MIT en todo el camino. Entregable propietario sin fricción.
- **Tiempo estimado**: 6–9 semanas.

---

### Receta 14 — Optimización de parque eólico: del recurso a la maniobra (North America y EMEA)

**Para**: operadores de parques eólicos que ya tienen SCADA y quieren saber si pueden extraer más
energía del mismo activo mediante control, antes de gastar en hardware.

- **Recurso de alta resolución**:
  [`NatLabRockies/sup3r`](https://github.com/NatLabRockies/sup3r) (BSD-3, 144 ★) — GAN de
  super-resolución que densifica el reanálisis climático en espacio y tiempo. Aquí el modelo
  generativo **es** el producto energético.
- **Estelas y control**: [`NatLabRockies/floris`](https://github.com/NatLabRockies/floris) (BSD-3,
  302 ★) — wake steering y optimización de layout; es el que dice cuánto se gana desalineando.
- **Validación aeroelástica**: [`OpenFAST/openfast`](https://github.com/OpenFAST/openfast)
  (**Apache-2.0**, 991 ★) — comprueba que la estrategia de control no come vida de componente.
  Saltarse este paso es cómo se regala una garantía.
- **Contraste con producción real**:
  [`NatLabRockies/OpenOA`](https://github.com/NatLabRockies/OpenOA) (BSD-3, 259 ★).
- **Emplazamiento, si hay expansión**: [`NatLabRockies/reV`](https://github.com/NatLabRockies/reV)
  (BSD-3, 144 ★).
- **Cableado**: `sup3r` densifica el recurso → `floris` propone la estrategia de wake steering →
  `OpenFAST` verifica cargas y fatiga → `OpenOA` mide contra la producción histórica para cerrar el
  lazo. El agente **gestiona la campaña de simulación y explica la recomendación por turbina**,
  citando ganancia estimada y coste en fatiga.
- **La honestidad que lo hace vendible**: la ganancia de wake steering es real pero de un dígito
  bajo porcentual, y **tiene contrapartida en fatiga**. Presentar ambas cifras juntas es lo que
  separa esta propuesta de la de un vendedor de software.
- **Licencias**: BSD-3 + Apache-2.0. Todo permisivo.
- **Tiempo estimado**: 8–12 semanas.

---

### Receta 15 — Agregador de flexibilidad que habla el protocolo de la utility (North America primero)

**Para**: agregadores, retailers y grandes consumidores que quieren participar en programas de
respuesta de demanda. La diferencia con un piloto de flexibilidad cualquiera: **este se integra con
el programa del operador** en vez de quedarse en el dashboard del cliente.

- **El protocolo**: [`OpenLEADR/openleadr-python`](https://github.com/OpenLEADR/openleadr-python)
  (**Apache-2.0**, 161 ★) — OpenADR 2.0b, la señalización estándar utility ↔ recurso. Es la pieza
  que esta KB no tenía y sin la cual el piloto no sale del laboratorio.
- **Ejecución en el borde**: [`VOLTTRON/volttron`](https://github.com/VOLTTRON/volttron)
  (Apache-2.0, 504 ★) — agentes corriendo junto al equipo, no en la nube.
- **Política de respuesta**: [`citylearn-project/CityLearn`](https://github.com/citylearn-project/CityLearn)
  (MIT, 662 ★) para entrenar y evaluar antes de tocar un edificio real.
- **Carga de EV como recurso flexible**: [`evcc-io/evcc`](https://github.com/evcc-io/evcc) y
  [`mobilityhouse/ocpp`](https://github.com/mobilityhouse/ocpp).
- **Verificación en el edificio**: [`ugr-sail/sinergym`](https://github.com/ugr-sail/sinergym) (MIT)
  sobre EnergyPlus.
- **Cableado**: la utility emite un evento OpenADR → `openleadr-python` lo recibe y lo traduce a
  objetivo de reducción → el agente reparte el objetivo entre recursos (HVAC vía `VOLTTRON`, EV vía
  `evcc`) según una política entrenada en `CityLearn` → `openleadr-python` **reporta la entrega** de
  vuelta a la utility, que es lo que se factura.
- **Por qué funciona comercialmente**: el valor no está en reducir consumo sino en **poder
  demostrar la reducción en el formato que el programa exige**. Ese reporte es el producto.
- **Licencias**: Apache-2.0 + MIT de punta a punta.
- **Tiempo estimado**: 10–14 semanas, más el ciclo de certificación del programa de la utility
  (variable y fuera de control del proyecto: declararlo en la propuesta).

---

### Receta 16 — Stack comercial para utility descentralizada o mini-red (LATAM y mercados de acceso)

**Para**: operadores de mini-redes, cooperativas y distribuidoras pequeñas que necesitan cobrar.
Responde a la pregunta que ninguna receta anterior de esta KB respondía: *"¿cómo factura esto?"*.

- **Dominio energético de fábrica**:
  [`EnAccess/micropowermanager`](https://github.com/EnAccess/micropowermanager) (**MIT**, 30 ★) —
  clientes, medidores, tarifas, prepago y cobro para utilities descentralizadas.
- **Motor de facturación si se necesita escala y robustez**:
  [`killbill/killbill`](https://github.com/killbill/killbill) (**Apache-2.0**, 5858 ★).
- **Agregación de consumo medido**:
  [`openmeterio/openmeter`](https://github.com/openmeterio/openmeter) (**Apache-2.0**, 2457 ★).
- **Lectura de medidores en campo**:
  [`volkszaehler/mbmd`](https://github.com/volkszaehler/mbmd) y, donde aplique,
  [`riclolsen/json-scada`](https://github.com/riclolsen/json-scada) (origen Brasil).
- **Cableado**: medidor → `mbmd`/`json-scada` → `openmeter` agrega el consumo por cliente y período
  → `killbill` aplica catálogo tarifario y emite factura → `micropowermanager` da la capa de
  dominio (prepago, corte, recarga). El agente **atiende la consulta del cliente sobre su factura**
  con acceso de lectura a esa cadena, y **detecta anomalías de consumo y de cobro**.
- **La decisión de arquitectura que hay que tomar al inicio**: `micropowermanager` solo, si la
  escala es de mini-red (es MIT y entiende el dominio, pero 30 ★ significa sin comunidad que
  sostenga un incidente: hay que asumir soporte propio). `killbill` + `openmeter`, si la escala lo
  justifica — a cambio de que **toda la lógica tarifaria regulatoria es desarrollo propio**, porque
  ninguno de los dos sabe de energía. Presupuestarla explícitamente.
- **Lo que no se debe proponer aquí**: ERPNext + `navariltd/utility-billing`. Es **GPL-3.0 +
  AGPL-3.0**; en un SaaS activa la cláusula de red. Sólo si el cliente ya vive en ERPNext y acepta
  las consecuencias.
- **Licencias**: MIT + Apache-2.0 en el camino recomendado.
- **Tiempo estimado**: 10–16 semanas según si hay integración con medición existente.

---

### Receta 17 — Proyecto de eficiencia con ahorro **demostrable** (las cuatro regiones)

La receta que esta KB no tenía y que convierte un piloto de optimización en una factura.

**Problema del cliente**: "optimizamos con IA y ahorramos un 12 %" — y el CFO, el regulador o el
cliente final no lo aceptan, porque no hay método reconocido detrás del número.

**Componentes:**

| Capa | Repo | Licencia | Papel |
|------|------|----------|-------|
| Decisión | [FlexMeasures/flexmeasures](https://github.com/FlexMeasures/flexmeasures) | Apache-2.0 | planifica *cuándo* mover carga (batería, EV, bomba de calor) con forecasting integrado |
| Verificación | [opendsm/opendsm](https://github.com/opendsm/opendsm) | Apache-2.0 | calcula consumo normalizado (NMEC) y **ahorro medido** con métodos estándar (linaje OpenEEmeter/CalTRACK) |
| Lectura de campo | [Gurux/Gurux.DLMS.Python](https://github.com/Gurux/Gurux.DLMS.Python) | ⚠️ GPL-2.0 | pila DLMS/COSEM para leer el medidor inteligente — **proceso aislado** |
| Meteo | proveedor del cliente, o [open-meteo](https://github.com/open-meteo/open-meteo) | ⚠️ AGPL-3.0 | normalización por clima (ver aviso abajo) |
| Capa agéntica | [Power-Agent/PowerSkills](https://github.com/Power-Agent/PowerSkills) | MIT | explicación en lenguaje natural del resultado y de la cadena de cálculo |

**Cableado:**

1. `Gurux` corre como **servicio separado** (es GPL-2.0) y publica lecturas a una cola; nunca se
   enlaza en el producto.
2. `FlexMeasures` ingiere lecturas + precio + pronóstico y emite el plan de despacho.
3. Tras el periodo, `opendsm` toma la **línea base** pre-intervención y el consumo post-intervención
   y produce el ahorro normalizado por clima y ocupación. **Este es el entregable que se firma.**
4. La capa agéntica MIT explica el resultado y responde preguntas; **no** recalcula el ahorro — el
   número viene del método, no del modelo.

**Por qué este orden importa**: si el agente produce la cifra de ahorro, la cifra es tan auditable
como un LLM. Si la produce `opendsm` y el agente sólo la explica, es auditable como un método
estándar. Es la misma distinción que `operatorfabric-core` introduce en operación de red: el modelo
recomienda, otra cosa decide y registra.

⚠️ **Aviso de licencia, día uno**: `open-meteo` es **AGPL-3.0** y su servicio público es *free for
non-commercial use*. Un piloto que pega a `api.open-meteo.com` y luego pasa a producción comercial
cambia de régimen sin que nadie lo note. Decidir al inicio: plan comercial de Open-Meteo, proveedor
meteorológico del cliente, o aceptar AGPL con auto-hospedaje aislado.

**Entregable**: motor de despacho + informe de ahorro con método reconocido + explicación
conversacional. Núcleo **100 % Apache-2.0**, empotrable en producto cerrado.

### Receta 18 — Observabilidad de red de alta resolución sin plataforma propietaria (North America primero)

**Problema del cliente**: quiere analítica de eventos y estabilidad sobre datos de PMU, y la oferta
que conoce es propietaria (OSI PI, e-terra) con licencia por punto.

**Componentes:**

| Capa | Repo | Licencia | Papel |
|------|------|----------|-------|
| Ingesta de fasores | [GridProtectionAlliance/openPDC](https://github.com/GridProtectionAlliance/openPDC) | **MIT** | concentrador de datos de fasores (IEEE C37.118): ingiere, concentra y encamina en tiempo real |
| Base de aplicación | [GridProtectionAlliance/gsf](https://github.com/GridProtectionAlliance/gsf) | **MIT** | *Grid Solutions Framework*: series temporales, adaptadores, transporte |
| Dinámica / validación | [JuliaEnergy/PowerDynamics.jl](https://github.com/JuliaEnergy/PowerDynamics.jl) | **MIT** | modelo dinámico contra el que contrastar el evento observado |
| Estabilidad con electrónica | [Future-Power-Networks/Simplus-Grid-Tool](https://github.com/Future-Power-Networks/Simplus-Grid-Tool) | BSD-3 | análisis de impedancia y modos con alta penetración de inversores |
| Pruebas sin hardware | [suoten/ProtoForge](https://github.com/suoten/ProtoForge) | **MIT** | simula los 28 protocolos de campo para probar la cadena sin subestación |
| Seguridad | [mitre/caldera-ot](https://github.com/mitre/caldera-ot) | Apache-2.0 | emulación de adversario OT en el plan de pruebas |
| Capa agéntica | [Power-Agent/PowerMCP](https://github.com/Power-Agent/PowerMCP) + [PowerSkills](https://github.com/Power-Agent/PowerSkills) | MIT | consulta y narración del evento |

**Cableado:**

1. `ProtoForge` genera el flujo sintético: se construye y prueba la cadena completa **antes** de
   tener acceso al equipo del cliente. Esto es lo que permite cotizar con riesgo acotado.
2. `openPDC` sobre `gsf` ingiere y archiva.
3. Detección de evento → `PowerDynamics.jl` / `Simplus-Grid-Tool` contrastan contra el modelo.
4. `PowerMCP` expone el histórico y los modelos al agente, que redacta el informe del evento.
5. `caldera-ot` corre en el plan de pruebas de seguridad, no al final.

**Lo que hace vendible esta receta**: el stack central —`openPDC`, `gsf`, `PowerDynamics.jl`,
`ProtoForge`— es **todo MIT**. Se puede empotrar en un producto del cliente y cerrarlo. Es inusual en
el sector eléctrico (ver T9: el perfil de licencia cambia por subsector) y es exactamente el
argumento frente a una licencia por punto de medida.

### Receta 19 — Evaluación de foundation model de red (vía de evaluación, no de producción)

**Problema del cliente**: le han dicho que "hay modelos fundacionales de red" y quiere saber si
sirven para su caso antes de financiar un proyecto de ML.

**Componentes:**

| Capa | Repo | Licencia | Papel |
|------|------|----------|-------|
| Datos de entrenamiento | [gridfm/gridfm-datakit](https://github.com/gridfm/gridfm-datakit) | Apache-2.0 | sintetiza casos de flujo de potencia desde la topología del cliente |
| Modelo | [gridfm/gridfm-graphkit](https://github.com/gridfm/gridfm-graphkit) | Apache-2.0 | entrena / fine-tunea el GNN fundacional |
| Alternativa | [microsoft/GridSFM](https://github.com/microsoft/GridSFM) | MIT | *small foundation models* de red (⚠️ sin push desde 2026-07-15) |
| Topología real | [PowerGridModel/power-grid-model](https://github.com/PowerGridModel/power-grid-model) + [power-grid-model-ds](https://github.com/PowerGridModel/power-grid-model-ds) | MPL-2.0 | motor de cálculo de grado producción y puente a pandas |
| Vara de medir | [emarche/RL2Grid](https://github.com/emarche/RL2Grid) | MIT | benchmark estandarizado; y `Power-Agent/PowerAgentBench` (MIT) para tareas agénticas |
| Línea base obligatoria | [OpenSTEF/openstef](https://github.com/OpenSTEF/openstef) | MPL-2.0 | forecasting clásico de operador de red: **si no se le gana, no hay proyecto** |

**Cableado:**

1. Topología del cliente → `gridfm-datakit` genera el corpus de flujo de potencia.
2. `gridfm-graphkit` hace fine-tuning sobre ese corpus.
3. **Se compara contra `openstef`**, no contra nada. `openstef` es lo que un operador de red ya usa.
4. `RL2Grid` / `PowerAgentBench` dan la cifra comparable.
5. Entregable: informe de viabilidad con números, y una recomendación de seguir o parar.

⚠️ **Cómo presentarla con honestidad**: 58–177 ★ y una categoría de siete meses de vida. Esto es una
**fase de evaluación acotada** (semanas), no una plataforma. Vender un foundation model de red como
base de producción en 2026 es sobrevender; vender la evaluación rigurosa de si lo será es un encargo
real, corto y con resultado útil en cualquiera de los dos sentidos.

**El paso 3 es el que protege la relación con el cliente.** Sin la línea base `openstef`, cualquier
resultado parece bueno. Con ella, el informe dice algo.

### Receta 20 — Agregador V2G de flota (EMEA primero, replicable en APAC)

Amplía la Receta 6 (carga de EV) del nivel hogar al nivel **flota**, que es donde está el negocio.

**Componentes:**

| Capa | Repo | Licencia | Papel |
|------|------|----------|-------|
| Simulación V2G a escala | [StavrosOrf/EV2Gym](https://github.com/StavrosOrf/EV2Gym) | **MIT** | entorno de optimización de carga de **flotas** de EV, no un vehículo |
| Optimización de flexibilidad | [FlexMeasures/flexmeasures](https://github.com/FlexMeasures/flexmeasures) | Apache-2.0 | scheduling con precio y restricción de red |
| Protocolo de carga | [mobilityhouse/ocpp](https://github.com/mobilityhouse/ocpp) | MIT | OCPP contra las estaciones |
| Señal de red | [OpenLEADR/openleadr-rs](https://github.com/OpenLEADR/openleadr-rs) | **doble MIT / Apache-2.0** | **OpenADR 3.0** (la versión nueva; `openleadr-python` es 2.0b) |
| Operación en campo | [evcc-io/evcc](https://github.com/evcc-io/evcc) | MIT | 7638 ★: el componente con más tracción real del sector |
| Sitio y flota | [TUMFTM/REVOL-E-TION](https://github.com/TUMFTM/REVOL-E-TION) | Apache-2.0 | optimización a nivel de sitio con integración de flota EV (TU München) |

**Cableado:**

1. `EV2Gym` dimensiona y entrena la política de agregación **offline**, con la flota real del cliente.
2. `FlexMeasures` la ejecuta contra precio y límites de red.
3. `openleadr-rs` recibe la señal de respuesta de demanda del operador — **OpenADR 3.0**, que es lo
   que se está desplegando ahora.
4. `ocpp` / `evcc` actúan sobre las estaciones.
5. `opendsm` (Receta 17) certifica el ahorro y el servicio prestado a la red.

**Nota de licencia favorable, poco habitual**: todo el stack es **MIT o Apache-2.0**. Es el vertical
más limpio de esta KB, y además el de mayor masa crítica comunitaria (T7). Para un primer encargo
energético con un cliente nuevo, es el de menor riesgo técnico y legal.

### Receta 21 — Analítica de cola de interconexión y grandes cargas (North America, dirigida por la orden de la FERC)

**Disparador comercial concreto:** el 2026-06-18 la FERC emitió *show-cause orders* a **seis**
operadores regionales (PJM, MISO, SPP, CAISO, ISO-NE, NYISO). Cada uno tiene que justificar o
reformar cómo conecta grandes cargas. Esos seis, más ERCOT, son **exactamente** los siete que
`gridstatus` lee con una sola interfaz.

**Stack, todo permisivo:**

1. [`gridstatus/gridstatus`](https://github.com/gridstatus/gridstatus) (**BSD-3-Clause**, 456 ★) —
   ingesta homogénea de los siete ISO/RTO: carga, precios nodales, mix de generación.
2. [`singularity-energy/open-grid-emissions`](https://github.com/singularity-energy/open-grid-emissions)
   (**MIT**, 96 ★) — convierte generación horaria en **intensidad de carbono horaria**.
3. [`NatLabRockies/ReEDS-2.0`](https://github.com/NatLabRockies/ReEDS-2.0) (**BSD-3**, 176 ★) o
   [`sylvan-energy/gridpath`](https://github.com/sylvan-energy/gridpath) (**Apache-2.0**, 138 ★) —
   escenarios de expansión bajo la nueva carga.
4. [`sandialabs/quest_planning`](https://github.com/sandialabs/quest_planning) (ya en la KB) —
   planificación de almacenamiento como alternativa al refuerzo de red.
5. [`Green-Software-Foundation/carbon-aware-sdk`](https://github.com/Green-Software-Foundation/carbon-aware-sdk)
   (**MIT**, ya en la KB) — desplaza cómputo flexible a las horas limpias.

**Cómo se cablea:** `gridstatus` escribe series horarias normalizadas en un almacén temporal →
`open-grid-emissions` las enriquece con factor de emisión por hora y región →
`ReEDS-2.0`/`gridpath` consume el perfil de carga nueva como escenario → el resultado alimenta un
informe de localización (*dónde conectar cuesta menos y emite menos*). El `carbon-aware-sdk` cierra
el lazo del lado del cliente de datacenter.

**Entregable que se vende:** un informe comparativo de **siete mercados con el mismo método**. Hoy
cada ISO se analiza con su propio *scraper* ad hoc; la homogeneidad es el producto.

⚠️ **Límites que hay que decir en la propuesta:** ERCOT queda en gran medida **fuera** de la
jurisdicción de la FERC, así que no se puede prometer un marco regulatorio homogéneo entre los siete.
Y los plazos de las órdenes **discrepan entre fuentes secundarias** (60 días vs. informes a 30):
no comprometer fechas.

---

### Receta 22 — Del dimensionado del activo a la verificación del ahorro, en una sola cadena (las cuatro regiones)

**El hueco que cierra:** esta KB sabía operar un activo (`OpenEMS`, `FlexMeasures`) y sabía certificar
un ahorro (`opendsm`, Receta 17), pero no sabía **decidir qué activo instalar**. Esa es la primera
pregunta de todo encargo de energía distribuida y ahora tiene motor abierto.

**Cadena completa, cuatro etapas:**

1. **Decidir el activo** — [`NatLabRockies/REopt_API`](https://github.com/NatLabRockies/REopt_API)
   (BSD-3 + marca REopt®, 128 ★, 70 forks): mezcla óptima de solar + BESS + genset contra la tarifa
   real del emplazamiento. Es el motor de `reopt.nrel.gov`, no una reimplementación.
2. **Modelar el edificio si la carga es térmica** —
   [`NatLabRockies/OpenStudio`](https://github.com/NatLabRockies/OpenStudio) (BSD-3 + marca, 660 ★)
   sobre `EnergyPlus` (ya en la KB), y `sinergym` si se quiere control por RL.
3. **Operar** — `OpenEMS` (**EPL-2.0 en Edge y Backend**, que son los componentes que se despliegan
   aquí; la UI Angular es AGPL-3.0 y se sustituye o se aísla) o `FlexMeasures` (Apache-2.0), ya en
   la KB, con
   [`Enapter/marketplace`](https://github.com/Enapter/marketplace) (**MIT**) para la integración de
   dispositivos heterogéneos.
4. **Certificar el ahorro** — [`opendsm/opendsm`](https://github.com/opendsm/opendsm)
   (**Apache-2.0**, 244 ★): métodos estándar NMEC. Sin esta etapa el proyecto produce un número que
   nadie firma.

**Previsión como entrada transversal:** `openstef` (MPL-2.0) en EMEA,
[`NatLabRockies/BuildingsBench`](https://github.com/NatLabRockies/BuildingsBench) (**BSD-3**, 123 ★)
como *benchmark* para justificar la elección de modelo de carga.

**Por qué esta receta cierra una venta mejor que las anteriores:** es la única que va de la pregunta
inicial del cliente (*¿qué instalo?*) a la factura final (*¿cuánto ahorré, demostrado?*) sin ningún
componente propietario en medio.

⚠️ **Dos cláusulas de marca en la cadena.** `REopt®` y `OpenStudio®`: el producto de Globant **no
puede llamarse** con esos nombres, ni usarlos en promoción, y una versión modificada debe citar el
original. Resolver el *naming* al principio del proyecto, no al final.

---

### Receta 23 — Entrenar un modelo de carga en EMEA sin tocar datos personales de medición

**El problema real, declarado por el propio regulador:** el informe de la Comisión Europea sobre IA en
redes inteligentes señala **GDPR**, la recolección de datos y el preprocesado extenso como obstáculos
para entrenar modelos. Un cliente europeo que no puede exportar curvas de carga de sus consumidores
no puede entrenar nada — y ésa es la objeción que mata el proyecto en la fase legal, no en la técnica.

**Secuencia que la resuelve:**

1. [`OpenSynth-energy/OpenSynth`](https://github.com/OpenSynth-energy/OpenSynth) (**Apache-2.0**,
   77 ★, cohorte LF Energy) — genera perfiles **sintéticos** de consumo de contador. No son de ningún
   consumidor, así que no hay titular de datos.
2. [`NatLabRockies/BuildingsBench`](https://github.com/NatLabRockies/BuildingsBench) (**BSD-3**,
   123 ★) — preentrena y **mide** el modelo de previsión de carga contra un banco estándar.
3. [`OpenSTEF/openstef`](https://github.com/OpenSTEF/openstef) (**MPL-2.0**, ya en la KB) — lleva el
   modelo a producción con el pipeline que ya usan Alliander y RTE.
4. **Afinado en sitio** con los datos reales del cliente, que **nunca salen** de su perímetro.
5. [`fboerman/entsoe-py`](https://github.com/fboerman/entsoe-py) (**MIT**, 745 ★) — aporta precio y
   generación de mercado, que son datos públicos y no personales.

**El argumento de venta es jurídico antes que técnico:** se entrena fuera con datos que no son de
nadie, se afina dentro con datos que no se mueven. Es una arquitectura que pasa revisión legal, y
ésa es la razón por la que el cliente la compra.

**Dónde encaja la familia `energnn`:** si el cliente es un operador con modelo de red en PowSyBl o
pandapower,
[`energnn/pypowsybl-to-energnn`](https://github.com/energnn/pypowsybl-to-energnn) y
[`energnn/pandapower-to-energnn`](https://github.com/energnn/pandapower-to-energnn) (**MPL-2.0**)
convierten ese modelo en grafo entrenable sin rehacerlo. Son de 0-3 ★: **vía de evaluación**, igual
que la Receta 19, no base de producción.

⚠️ **MPL-2.0 en `openstef` y en `energnn`**: copyleft por archivo. Integrar sí; marca blanca con el
motor modificado, no.

---

### Receta 24 — Copiloto de despacho sobre el modelo nacional ya publicado (LATAM: Chile primero, México después)

**Por qué esta receta existe y por qué ahora.** Hasta este pase, cualquier propuesta de planificación
o despacho en LATAM empezaba por construir el modelo de red del país: semanas de trabajo caro, no
facturable como innovación y con riesgo de datos. **Eso ya está hecho y publicado con licencia MIT
para Chile y México.** Esta receta es la cadena completa desde ese punto de partida.

**Cliente típico**: coordinador/operador, generador con portafolio renovable, o un gran consumidor
—incluido un datacenter— que necesita demostrar al regulador el impacto de su carga en el sistema.

**Piezas, todas verificadas en este pase:**

| Papel | Repo | Licencia | Nota |
|------|------|----------|------|
| Modelo del sistema chileno (SEN) | [paredes-vergara/PyPSA-CL](https://github.com/paredes-vergara/PyPSA-CL) | **MIT** | Inversión a largo plazo + *unit commitment* + despacho económico; datos del Coordinador Eléctrico Nacional, CNE y Ministerio de Energía. 15 ★ |
| Segundo modelo chileno, para contraste | [sanjaygrr/pypsa-chile](https://github.com/sanjaygrr/pypsa-chile) | **MIT** | Despacho del SEN. Push 2026-11-16 |
| Modelo del mercado mexicano (MEM) | [BrandolRuizOlmeda/pypsa-mexico_base](https://github.com/BrandolRuizOlmeda/pypsa-mexico_base) | **MIT** (rama `master`) | Fase 2 de la receta |
| Motor de optimización | [PyPSA/linopy](https://github.com/PyPSA/linopy) | **MIT** | Backend del ecosistema PyPSA |
| Núcleo PyPSA | [PyPSA/PyPSA](https://github.com/PyPSA/PyPSA) | **MIT** | — |
| Capa agéntica sobre el modelo | [open-energy-transition/pypsa-mcp](https://github.com/open-energy-transition/pypsa-mcp) | **MIT** | Expone PyPSA a un LLM: escenarios conversacionales |
| Aceptación humana trazable | [opfab/operatorfabric-core](https://github.com/opfab/operatorfabric-core) | **MPL-2.0** | Obligatoria, no opcional (ver T28) |

**Cómo se conecta, en orden:**

1. **Reproducir el caso base y declarar la discrepancia.** Correr `PyPSA-CL` tal cual y comparar su
   despacho con el publicado por el Coordinador para un período histórico. El entregable de la
   semana 1 **no** es un agente: es un informe de ajuste del modelo contra la realidad del operador.
   Sin ese número, nada de lo que sigue es defendible.
2. **Cruzar los dos modelos chilenos.** Hay dos modelos MIT independientes del mismo sistema. Correr
   ambos sobre el mismo período y comparar es validación cruzada **gratis** — y el tipo de rigor que
   un coordinador exige antes de escuchar una propuesta de IA.
3. **Parametrizar los escenarios con `linopy`**, no a mano: la gran carga nueva (datacenter), el
   retiro de una térmica, la entrada de un bloque solar con su perfil de irradiancia.
4. **Poner `pypsa-mcp` delante.** Aquí es donde el encargo deja de ser un estudio y pasa a ser
   producto: el planificador pregunta *"¿qué pasa si entran 300 MW de carga firme en esta barra en
   2028?"* y el agente arma el escenario, lo resuelve y devuelve el diferencial de costo marginal y de
   congestión. El modelo nacional es el que da credibilidad a la respuesta.
5. **Depositar la recomendación en `operatorfabric-core`**, nunca en el actuador. En Chile el caso de
   uso de pronóstico renovable para despacho ya está en producción: la recomendación entra en un
   proceso que una persona acepta. Ver T28 — en las cuatro regiones hay ahora una fuente normativa que
   lo exige.
6. **Replicar en México** reapuntando los pasos 1–5 a `pypsa-mexico_base`. La arquitectura no cambia;
   cambian el modelo y el regulador.

**Lo que hay que decir al cliente, sin adornos.** Estos repos tienen entre **0 y 15 ★** y entre 0 y 2
forks. **No son software mantenido por una comunidad y no deben presentarse como tal.** Lo que se
compra es que la topología, el parque generador y las series del operador nacional ya están mapeadas a
un formato resoluble. Presupuestar explícitamente: validación del modelo contra datos del operador,
actualización del parque generador, y mantenimiento propio del *fork*. El ahorro es de semanas de
arranque, no del ciclo de vida.

⚠️ **Brasil queda fuera de esta receta, y conviene explicar por qué.**
`leonardovbonatto/pypsa-meets-brazil` modela el SIN con física de hidráulica y valores de agua
estocásticos —exactamente el problema difícil brasileño— y **no tiene archivo de licencia en `main` ni
en `master`**. Sin concesión expresa es copyright exclusivo del autor: **no empotrable en un
entregable**. Para Brasil, la vía sigue siendo `{json:scada}` / `OSHMI` en la capa de control (GPL-3.0,
con sus consecuencias) o construir el modelo de sistema desde `pypsa-earth` asumiendo
**AGPL-3.0-or-later**. Acción barata: abrir issue pidiendo licencia explícita al autor; si responde,
la receta cubre los tres mercados grandes de la región en el próximo pase.

### Receta 25 — Evaluación de forecasting agéntico con control de producción (las cuatro regiones)

**El hueco que cierra:** los pases 4-6 declararon ausente la capa agéntica energética. El séptimo
encontró que existe **para forecasting**, no para operación. Esta receta la pone a trabajar **en vía
de evaluación**, con una línea base honesta, que es la única forma defendible de proponerla hoy.

**Stack, todo permisivo:**

1. [`TimeCopilot/timecopilot`](https://github.com/TimeCopilot/timecopilot) (**MIT**, 643 ★) —
   orquestador agéntico: el LLM selecciona y combina modelos, y **explica** el pronóstico.
2. [`amazon-science/chronos-forecasting`](https://github.com/amazon-science/chronos-forecasting)
   (**Apache-2.0**, 6328 ★) — foundation model de series temporales, zero-shot.
3. [`arnaud-vs/open-predico`](https://github.com/arnaud-vs/open-predico) (**Apache-2.0**, 54 ★) —
   el puente explícito TSFM→energía.
4. [`williamhobbs/hefty`](https://github.com/williamhobbs/hefty) (**BSD-3-Clause**, 85 ★) —
   **la línea base a batir**: forecasting clásico de corto plazo solar, viento y carga.
5. [`OpenSTEF/openstef`](https://github.com/OpenSTEF/openstef) (**MPL-2.0**, 184 ★) —
   **el control de producción**: el único del conjunto con operación real en utility (Alliander, RTE).
6. [`gridstatus/gridstatus`](https://github.com/gridstatus/gridstatus) (**BSD-3**) o las APIs de
   **XM** / `entsoe-py` ya catalogadas — el dato histórico de entrada según la región.

**Cómo se cablea:** una sola serie histórica (carga o precio nodal) se divide en train/test →
corren **en paralelo** cuatro predictores sobre la misma ventana: `hefty` (baseline clásico),
`chronos` (zero-shot), `open-predico` (TSFM ajustado) y `openstef` (pipeline de utility) →
`timecopilot` actúa como **capa de selección y explicación** sobre los cuatro, no como un quinto
predictor → se publica una tabla de error (MAE/pinball por horizonte) y, junto a ella, la
**explicación en lenguaje natural** de por qué eligió cada modelo en cada régimen.

**Entregable que se vende:** no un modelo, sino un **veredicto con trazabilidad**: "para esta serie,
en este mercado, el agente aporta X % sobre el baseline y Y % sobre el pipeline de producción, y aquí
está el registro de por qué". Para un cliente que ya tiene forecasting, ése es el único argumento que
justifica cambiarlo.

⚠️ **Límites que hay que decir en la propuesta:** `timecopilot` y `chronos` son de **propósito
general**, no energéticos; lo verificable es que la cadena existe y es permisiva, **no que esté
validada en despacho**. Esta receta es una **vía de evaluación**, igual que la Receta 19 para
foundation models de red: no proponerla como reemplazo de un pipeline operativo en la primera fase.
Si el cliente opera en EMEA, el expediente de la *Receta 2* (AI Act) aplica también aquí.

---

### Receta 26 — Plataforma de operador de carga de EV, probada sin hardware (EMEA primero, replicable en las cuatro regiones)

**Disparador comercial concreto:** las licitaciones europeas de carga ya exigen **OCPP 2.0.1**, y el
séptimo pase verificó que existe un CSMS **Apache-2.0** que lo habla. Es el único subsector energético
donde esta KB puede afirmar que existe el equivalente de un producto vertical customizable.

**Stack, y la decisión de entrada:**

- Si el cliente **gestiona una red** de estaciones de terceros →
  [`citrineos/citrineos-core`](https://github.com/citrineos/citrineos-core) (**Apache-2.0**, 309 ★)
  como CSMS.
- Si el cliente **fabrica u opera** la estación →
  [`EVerest/EVerest`](https://github.com/EVerest/EVerest) (**Apache-2.0**, 298 ★, **proyecto LF
  Energy**) como stack integral, con
  [`ChargeLab/OpenOCPP`](https://github.com/ChargeLab/OpenOCPP) (**Apache-2.0**) en el firmware.

Alrededor, la capa de prueba, que es lo que vuelve el proyecto demostrable en días:

1. [`SAP/e-mobility-charging-stations-simulator`](https://github.com/SAP/e-mobility-charging-stations-simulator)
   (**Apache-2.0**, 231 ★) — miles de estaciones OCPP-J sintéticas contra el CSMS.
2. [`monta-app/ocpp-emulator`](https://github.com/monta-app/ocpp-emulator) (**Apache-2.0**, 182 ★) —
   emulador de escritorio: la demo que corre en una laptop en la reunión.
3. [`tommymalmqvist/rust-ocpp`](https://github.com/tommymalmqvist/rust-ocpp) (**Apache-2.0**, 106 ★) —
   la única librería del conjunto que ya cubre **OCPP 2.1**: es el argumento de longevidad.
4. [`lbbrhzn/ocpp`](https://github.com/lbbrhzn/ocpp) (**MIT**, 415 ★) — piloto residencial vía Home
   Assistant, coste cero.
5. [`shiv3/ocpp-cp-simulator`](https://github.com/shiv3/ocpp-cp-simulator) (**Apache-2.0**, 48 ★) —
   se declara *for AI agent testing*: el banco donde se prueba el agente de la capa siguiente.
6. [`evcc-io/evcc`](https://github.com/evcc-io/evcc) (**MIT**, 7639 ★, ya en la KB) — carga
   inteligente del lado del usuario.
7. [`IZIVIA/ocpi-toolkit`](https://github.com/IZIVIA/ocpi-toolkit) (**MIT**, 39 ★) — roaming entre
   operadores.

**Cómo se cablea:** `citrineos-core` expone OCPP 2.0.1 → el simulador de SAP genera flota sintética y
carga de estrés → `ocpi-toolkit` conecta el roaming con otros operadores → `evcc` o `lbbrhzn/ocpp`
cubren el extremo de usuario → sobre el CSMS se añade la capa de optimización tarifaria, y el agente
de esa capa se prueba contra `shiv3/ocpp-cp-simulator` antes de tocar una estación real.

**Entregable que se vende:** un CSMS operativo con flota simulada y un informe de conformidad OCPP
2.0.1, **sin haber instalado un cargador**. El riesgo de ejecución del piloto es casi nulo, y eso es
lo que cierra la venta.

⚠️ **Dos trampas de licencia que ya costarían dinero:**
[`steve-community/steve`](https://github.com/steve-community/steve) (1151 ★) es **GPL-3.0** y OCPP
1.6 — la opción obvia por tracción es la bloqueante por licencia y la atrasada por protocolo;
`dallmann-consulting/OCPP.Core` (304 ★) también es **GPL-3.0**. Y
[`ocpi/ocpi`](https://github.com/ocpi/ocpi) (602 ★) tiene licencia **NOASSERTION**: usar
`IZIVIA/ocpi-toolkit` (MIT) para el roaming, no el repo de la especificación.

---

### Receta 27 — Tubería CGMES para foundation models de red (EMEA, dirigida por COM/2026/501)

**Disparador comercial concreto:** la hoja de ruta de la Comisión Europea del **3 de junio de 2026**
asigna **30 M€ en 2026 y 20 M€ en 2027** a foundation models para gestión y planificación de red, con
prueba de concepto en **Q1 2027**. Esos modelos consumen **CGMES**. Hay muchos equipos capaces de
entrenar un GNN de red; hay pocos que sepan ingerir, **validar con SHACL** y versionar el CGMES de un
TSO. La tubería es el diferencial, no el modelo.

**Stack, nueve de once piezas permisivas:**

1. [`alliander-opensource/pycgmes`](https://github.com/alliander-opensource/pycgmes) (**Apache-2.0**) —
   dataclasses CGMES 3 + RDFS + **SHACL**: la puerta de entrada y la validación.
2. [`entsoe/application-profiles-library`](https://github.com/entsoe/application-profiles-library)
   (**Apache-2.0**, ya en la KB) — los perfiles oficiales contra los que se valida.
3. [`SOPTIM/OpenCGMES`](https://github.com/SOPTIM/OpenCGMES) (**Apache-2.0**) y
   [`SOPTIM/RDFArchitect`](https://github.com/SOPTIM/RDFArchitect) (**Apache-2.0**) — suite RDFS/SHACL/CIMXML
   y editor de esquemas con extensiones CIM.
4. [`PNNL-CIM-Tools/CIM-Graph`](https://github.com/PNNL-CIM-Tools/CIM-Graph) (**BSD-3-Clause**) —
   el modelo como **grafo de propiedades en memoria**: la forma que un GNN quiere consumir.
5. [`powsybl/pypowsybl`](https://github.com/powsybl/pypowsybl) (**MPL-2.0**) — cálculo de flujo y
   contingencias sobre el modelo ya cargado.
6. [`powsybl/powsybl-diagram`](https://github.com/powsybl/powsybl-diagram) (**MPL-2.0**) —
   unifilares en SVG: la capa que hace auditable el resultado ante un ingeniero.
7. [`eliagroup/ToOp`](https://github.com/eliagroup/ToOp) (**MPL-2.0**) — optimización de **topología**
   con DC load flow en GPU y validación AC. Autoría de un **TSO** (Elia Group).
8. [`gridfm/gridfm-datakit`](https://github.com/gridfm/gridfm-datakit) (**Apache-2.0**, ya en la KB) —
   generación de datos de flujo para entrenar el modelo.
9. [`statnett/Talk2PowerSystem`](https://github.com/statnett/Talk2PowerSystem) (**Apache-2.0**) —
   **precedente citable**, no dependencia: un TSO poniendo un LLM sobre su grafo CIM.

**Cómo se cablea:** el CGMES del cliente entra por `pycgmes` → se valida con SHACL contra los
perfiles de `application-profiles-library` (este paso es el entregable, no un detalle: un modelo que
no valida no entrena) → `CIM-Graph` lo convierte en grafo de propiedades → `gridfm-datakit` genera
los casos de flujo de entrenamiento → el modelo entrenado propone maniobras → `ToOp` las optimiza y
**valida en AC** → `powsybl-diagram` dibuja el unifilar resultante → `operatorfabric-core` registra la
aceptación humana.

**Entregable que se vende:** un *data pipeline* CGMES validado y versionado, con informe de calidad
del modelo de red del cliente. Es el prerrequisito de cualquier convocatoria de AI.grids, y casi
ninguna utility lo tiene hoy en condiciones.

⚠️ **Límites:** todas las cifras presupuestarias de COM/2026/501 provienen de **cobertura secundaria**
— `eur-lex.europa.eu` no resuelve desde este entorno, séptimo pase consecutivo. **No citar cifras ni
fechas de artículo en una propuesta sin abrir el documento oficial.** Y la validación AC de `ToOp`
no sustituye un estudio de estabilidad: para eso siguen estando `dpsim` y `PowerDynamics.jl`.

---

### Receta 28 — Agregación de DER bajo el régimen de conexión australiano (APAC, Australia primero)

**Disparador comercial concreto:** Australia tiene un régimen de exportación dinámica
**obligatorio** (**CSIP-AUS**, perfil de IEEE 2030.5), y el séptimo pase encontró que ya existe una
implementación **MIT** y mantenida. APAC deja de ser un gap de oferta para este caso de uso concreto.

**Stack:**

1. [`longzheng/open-dynamic-export`](https://github.com/longzheng/open-dynamic-export) (**MIT**, 57 ★) —
   control dinámico de exportación y curtailment de inversores bajo **CSIP-AUS / SEP2 / IEEE 2030.5**.
   Es la pieza que habla el protocolo que el regulador exige.
2. [`ethanndickson/sep2_client`](https://github.com/ethanndickson/sep2_client) (**Apache-2.0**, 24 ★)
   y `sep2_common` (**Apache-2.0**, 14 ★) — cliente IEEE 2030.5 en Rust, si hace falta implementación
   propia en el borde.
3. [`FlexMeasures/flexmeasures`](https://github.com/FlexMeasures/flexmeasures) (**Apache-2.0**, 217 ★,
   ya en la KB) — motor de agregación y programación de la flexibilidad.
4. [`VOLTTRON/volttron`](https://github.com/VOLTTRON/volttron) (**Apache-2.0**, ya en la KB) —
   ejecución en campo.
5. [`UNSW-CEEM/NEMSEER`](https://github.com/UNSW-CEEM/NEMSEER) (⚠️ **GPL-3.0**, 39 ★) — pronósticos
   del **AEMO** para el NEM, **sólo como fuente de datos y validación**.
6. [`bje-/NEMO`](https://github.com/bje-/NEMO) (⚠️ **GPL-3.0**, 55 ★) — optimizador del NEM, **sólo
   como referencia de mercado**.
7. [`pvlib/pvlib-python`](https://github.com/pvlib/pvlib-python) (**BSD-3**, ya en la KB) — recurso
   solar para anticipar el techo de exportación.

**Cómo se cablea:** `pvlib` + `open-meteo` estiman generación esperada → `FlexMeasures` programa la
flexibilidad del portafolio → `open-dynamic-export` traduce la instrucción al protocolo **CSIP-AUS**
y la aplica al inversor, respetando el límite dinámico que publica la DNSP → `volttron` ejecuta en el
borde → `NEMSEER` aporta el pronóstico del AEMO como contexto de mercado y como validación posterior.

**Entregable que se vende:** un agregador de DER **conforme al régimen de conexión australiano**, con
el cumplimiento del protocolo demostrado, no afirmado.

⚠️ **Límite de licencia que define la arquitectura:** `NEMSEER` y `NEMO` son **GPL-3.0**. Pueden
usarse como herramienta interna de análisis y validación, pero **no pueden integrarse en el producto
entregado al cliente** si éste es cerrado. La frontera hay que dibujarla en el diseño, no descubrirla
en la auditoría: el producto se construye sobre `open-dynamic-export` (MIT) y `FlexMeasures`
(Apache-2.0), y los dos GPL quedan del lado del estudio.

---

### Receta 29 — Programa de cumplimiento NERC para carga de datacenter (North America, contra el plazo del 31 de diciembre de 2026)

**Disparador comercial concreto, con fecha:** en julio de 2026 la FERC ordenó a la **NERC** crear
estándares de fiabilidad **exigibles** para datacenters con plazo al **31 de diciembre de 2026**, tras
una **alerta de Nivel 3** de la NERC en mayo de 2026 — la tercera en 58 años. Un estándar exigible con
fecha es un presupuesto de cumplimiento aprobado.

**Stack, todo ya catalogado en esta KB:**

1. [`gridstatus/gridstatus`](https://github.com/gridstatus/gridstatus) (**BSD-3**, 456 ★) — estado y
   precios de los siete ISO/RTO.
2. [`NatLabRockies/PowerGridworld`](https://github.com/NatLabRockies/PowerGridworld) (**BSD-3**) y
   [`dos-group/vessim`](https://github.com/dos-group/vessim) (**MIT**, 103 ★) — el datacenter como
   **activo de red simulable**: `vessim` modela específicamente sistemas energéticos de datacenter.
3. [`e2nIEE/pandapower`](https://github.com/e2nIEE/pandapower) (**BSD-3**) — estudio de la conexión y
   del curtailment bajo contingencia.
4. [`GridProtectionAlliance/openPDC`](https://github.com/GridProtectionAlliance/openPDC) (**MIT**,
   159 ★) y [`GridProtectionAlliance/gsf`](https://github.com/GridProtectionAlliance/gsf) (**MIT**,
   179 ★) — medida sincrofasorial: la evidencia de comportamiento que un estándar exigible va a pedir.
5. [`opfab/operatorfabric-core`](https://github.com/opfab/operatorfabric-core) (**MPL-2.0**) — registro
   trazable de aceptación humana, alineado con la guía **CISA/NSA** de mínimo privilegio.
6. [`mitre/caldera-ot`](https://github.com/mitre/caldera-ot) (**Apache-2.0**, 265 ★) — validación de
   la postura de seguridad OT que la misma guía exige.
7. [`lf-energy/lfe-oss-benefit-cost-framework`](https://github.com/lf-energy/lfe-oss-benefit-cost-framework)
   (**Apache-2.0**) — el anexo que justifica ante el regulador por qué el stack es open source.

**Cómo se cablea:** `vessim` + `PowerGridworld` modelan el perfil de carga flexible del datacenter →
`pandapower` evalúa su efecto en el alimentador y las condiciones de curtailment → `openPDC`/`gsf`
instrumentan la medida real una vez conectado → `operatorfabric-core` registra cada maniobra aceptada
→ `caldera-ot` valida la segmentación OT → el marco de LF Energy acompaña el expediente económico.

**Entregable que se vende:** un **expediente de cumplimiento** con modelo, instrumentación, registro
de decisiones y postura de seguridad, listo para el estándar que la NERC publique. Quien empieza en
diciembre llega tarde.

⚠️ **Límite jurisdiccional, el mismo de la Receta 21:** las órdenes de la FERC **no cubren ERCOT**.
Para un cliente en Texas este expediente hay que reconstruirlo sobre las reglas de ERCOT, y el
argumento comercial es distinto. Y los plazos citados provienen de **fuentes secundarias** que
discrepan entre sí: no comprometer fechas contractuales sin leer la orden en el expediente de la FERC.

---

## Qué **no** proponer (gaps medidos, actualizado en el tercer pase del 2026-11-20)

Buscado y no encontrado — declarado para que nadie prometa lo que no tiene base. **Tres entradas de
esta lista se cayeron hoy**; se registran como cerradas para que no se arrastren:

| Lo que decía el primer pase | Estado al cierre del día |
|-----------------------------|--------------------------|
| "Trading / mercados: cero repos. **No hay punto de partida**" | 🟡 **Hay punto de partida para simular** (`assume` MIT 128 ★, `elecsim` MIT 61 ★, datos vía `hass-entso-e` y `API_XM`). **Sigue sin haberlo para ejecutar**: ningún repo coloca ofertas reales |
| "Mantenimiento predictivo renovable: sólo datasets" | ✅ **Cerrado** (`OpenOA` BSD-3 259 ★, `rdtools` MIT 190 ★, `pvanalytics` MIT 145 ★) → Receta 8 |
| "Gemelo digital de distribución: sólo piezas" | 🟡 **Cinco piezas**, aún sin plataforma integrada → Receta 9, presupuestada como integración |

**Lo que sigue sin base y no se debe proponer:**

- **Bot de trading mayorista.** Existe la simulación, **no la ejecución**. Si el cliente pide colocar
  ofertas, no hay base open source: es desarrollo desde cero más integración con el operador de
  mercado.
- **Plataforma de gemelo digital de distribución "lista".** Hay motores (`OpenDSS`, `pandapower`,
  `power-grid-model`, `gridlab-d`, `dpsim`) y **ninguna plataforma end-to-end**. Proponerlo es
  trabajo de integración y de calibración del modelo de red. Presupuestar en consecuencia.
- **Modelos de foundation energéticos con licencia de pesos verificada.** `huggingface.co` devuelve
  **403 del proxy** (séptimo pase consecutivo). `Power-Agent/PowerFM` (MIT, 59 ★) es el único punto
  de entrada verificable y es incipiente. **No prometer pesos preentrenados.**
- **"Base open source local" en APAC.** Verificado: `MyEMS` (MIT, 763 ★) y `price_forecast`
  (MIT, 25 ★). La hipótesis de que el resto está en Gitee **no es testeable** desde este entorno
  (`gitee.com` → 403). No afirmar cobertura local en una propuesta APAC.
- **Credencial regional en Argentina, Chile o México.** Buscado por institución (CAMMESA,
  Coordinador Eléctrico Nacional, CENACE) y por término de dominio: **cero repos institucionales con
  tracción**. La credencial LATAM verificable es **Brasil** (`json-scada`, `OSHMI`, autor individual)
  y **Colombia** (`API_XM`, institucional).
- **"Plataforma OpenGrid" como base técnica.** Anuncio institucional de 2026 (Linux Foundation).
  Buscado en GitHub: **sin repo de código localizable**. Seguirlo, no comprometerlo en alcance.
- **`CommonGrid` como dataset empotrado — corregido en el octavo pase (2026-11-20).** Los pases
  anteriores registraron "sin repo de código localizable": **era un error de vocabulario de
  organización**. El repo existe y es [`TextureHQ/commongrid`](https://github.com/TextureHQ/commongrid)
  (14 ★, push 2026-11-19); `user:texture-hq` devuelve HTTP 422 porque la organización es `TextureHQ`,
  sin guion. **La advertencia de licencia se confirma y se endurece** desde el `LICENSE` crudo: *Open
  Data Commons Open Database License (ODbL) v1.0, Copyright (c) 2025-2026 Texture, Inc.* Es licencia
  de **base de datos** con obligación de compartir los derivados de la base. Utilizable **como fuente
  consultada**; **no empotrable** como dataset dentro de un entregable cerrado sin análisis legal.
- **Modelo de estela de DTU vía `PyWake` en GitHub.** Lo que hay allí es un **espejo** del GitLab de
  DTU: licencia `null` y último push 2024-11-25. Usar `floris` (BSD-3) salvo que el cliente exija
  DTU, en cuyo caso la fuente es GitLab y la licencia hay que resolverla aparte.
- **"Un Odoo de la energía".** No existe un sistema open source único que cubra ERP + CRM +
  facturación + gestión de datos de medición. Hay piezas componibles (Receta 16) y **la lógica
  tarifaria regulatoria siempre es desarrollo propio**. Prometer un COTS configurable es prometer lo
  que no hay.
- **Upstream de O&G empotrado en producto propietario.** Todo lo encontrado es **GPL-3.0** sin
  alternativa permisiva. El límite de proceso es la condición del entregable, no una recomendación.
- **Compromisos de cumplimiento con fecha firmada del AI Act.** La fecha (2-dic-2027, Reglamento (UE)
  2026/1744) tiene concordancia de **nueve fuentes secundarias** y **cero** confirmación primaria:
  `eur-lex.europa.eu` devuelve 403 desde este entorno. Sirve para planear; **no** para firmar.

### Actualización del cuarto pase (2026-11-20)

**Nuevos "no proponer", medidos en este pase:**

- **Un foundation model de subsuelo.** `douyimin/GEM` existe, hace exactamente lo que un cliente de
  O&G pediría, y **no tiene archivo de licencia en ninguna rama**. No es un gap de oferta: es un gap
  de permiso. No incluir en alcance hasta que el autor publique licencia.
- **Un "ERP/CRM energético open source".** Verificado como respuesta negativa: no existe con licencia
  MIT/Apache. Proponer `OFBiz` + `killbill` + `openmeter` (todas permisivas) **más desarrollo propio
  de la lógica tarifaria regulada**, y presupuestar ese desarrollo explícitamente.
- **Una plataforma DERMS open source.** Hay piezas (`FlexMeasures`, `OpenLEADR`, `power-grid-model`);
  no hay sistema. Un DERMS es integración, no instalación.
- **Un foundation model de red como base de producción.** Ver Receta 19: es vía de **evaluación**.
  58–177 ★ y siete meses de vida no sostienen un SLA.
- **Cualquier fila basada sólo en stars.** Dos repos de forecasting de carga con 1764 ★ / 0 forks y
  1627 ★ / 0 forks (cuenta `KEV0143`) habrían encabezado la tabla de esta KB. Comprobar
  `forks_count` e `open_issues_count` antes de comprometer alcance sobre un repo de >1000 ★.

### Trampas de licencia que ya costarían dinero hoy

| Repo | Parece | Es | Consecuencia si se asume mal |
|------|--------|----|------------------------------|
| `pypsa-earth` (384 ★) | sin licencia (API dice `null`) | **AGPL-3.0-or-later** (SPDX en `README`) | Obligación de liberar el servicio en un SaaS de cliente |
| `gridlab-d` (221 ★) | BSD | **licencia propia Battelle v5.3, no OSI/SPDX** | Gate de compliance la marca como desconocida; cláusula de nombre y derechos gov. |
| `oemof-solph` (430 ★) | sin licencia (API dice `null`) | **MIT** (SPDX en `pyproject.toml`) | Se descarta un repo perfectamente usable |
| `u9n/dlms-cosem` (124 ★) | open source | **Business Source License 1.1** | No es permisiva; pasa por open source en una revisión superficial |
| `EnergyPlus` | BSD-3 | **BSD-3 + cláusula (4) de marca del DOE** | Prohibido usar "EnergyPlus"/"E+" en nombre de producto o promoción |
| `GenXProject/GenX.jl` (370 ★) | universitario y muy citado → "será MIT" | **GPL-2.0** | Copyleft fuerte en el entregable de planificación |
| `open-meteo/open-meteo` (6.703 ★) | API de clima gratuita, muy usada en forecasting renovable | **AGPL-3.0** y API pública *non-commercial use* | Dos restricciones distintas; ambas muerden en un SaaS de cliente |
| `openmc-dev/openmc` (1.147 ★) | API dice `NOASSERTION` → "sin licencia" | **MIT** (texto verificado) | Descartarlo sería perder la única base nuclear abierta |
| `idaholab/moose` (2.409 ★) | laboratorio nacional → "permisivo" | **LGPL-2.1** | Modificaciones al propio MOOSE deben liberarse |
| `navariltd/utility-billing` (70 ★) | app de facturación sobre ERPNext | **AGPL-3.0** sobre ERPNext **GPL-3.0** | Cláusula de red en cualquier SaaS de utility |
| Familia LF Energy (`Grid2Op`, `PowSyBl`, `operatorfabric-core`, `ExpertOp4Grid`, `power-grid-model-ai`) | "open source europeo" | **MPL-2.0** de forma consistente | Copyleft por archivo: integración sí, marca blanca con motor modificado no |


### Actualización del quinto pase (2026-11-20)

**Entradas que se caen de la lista "no proponer":**

| Lo que decía un pase anterior | Estado al quinto pase |
|-------------------------------|------------------------|
| (implícito) "la ingesta de datos de mercado es desarrollo propio" | ✅ **Falso para EMEA y North America.** `entsoe-py` (MIT, 745 ★) y `gridstatus` (BSD-3, 456 ★). Sigue siendo cierto en **LATAM y APAC** |
| "Dimensionar el activo es desarrollo propio" | ✅ **Cerrado.** `REopt_API` es el motor real de NREL (BSD-3 + marca) → Receta 22 |

**Nuevos "no proponer", medidos en este pase:**

- **Un bot de pujas mayoristas.** Reafirmado por quinta vez y ahora con la frontera dibujada (T25):
  *leer* el mercado es MIT/BSD y maduro; *pujar* no tiene base en ninguna región. 15 resultados de
  `day-ahead bidding`, ninguno por encima de 12 ★, casi todos sin licencia.
- **Huella de carbono horaria fuera de EE. UU.** `open-grid-emissions` (MIT) cubre **sólo** la red
  estadounidense. Prometer intensidad de carbono horaria verificable en EMEA, APAC o LATAM es
  prometer desarrollo de la capa de factores de emisión. **Gap nuevo de este pase.**
- **Una plataforma geotérmica.** Hay **un** repo usable (`GEOPHIRES-X`, MIT, 67 ★) y es un simulador
  técnico-económico, no una plataforma. Y cuidado: `GEOPHIRES-v2` es **GPL-3.0** — mismo simulador,
  licencia distinta según versión.
- **Un ecosistema de hidrógeno.** Tres repos permisivos (`electrolyzer` Apache-2.0 35 ★, `HOPP`
  BSD-3 41 ★, `AlphaPEM` BSD-3 49 ★) más `pandapipes`. Base para un estudio; no para un producto.
- **`PyPSA-AR` en un entregable para Argentina.** Existe (10 ★) y **no tiene archivo de licencia**
  en ninguna rama. Es el caso `GEM` otra vez: gap de permiso, no de oferta.
- **Nada basado en `resstock` para un cliente académico o sin ánimo de lucro** sin revisión legal
  previa. Ver la tabla de trampas.

### Actualización del séptimo pase (2026-11-20)

**Gaps que este pase CERRÓ:**

- ~~No existe agente energético proponible~~ → existe **para forecasting**
  (`timecopilot` MIT + `chronos` Apache-2.0 + `open-predico` Apache-2.0). Sigue sin existir para
  **operación de red**, y ahora con medición externa: IEA, **23 %** de operadores en tiempo real.
- ~~APAC es un gap de oferta~~ → cuatro repos australianos verificados
  (`open-dynamic-export` **MIT**, `sep2_client` Apache-2.0, `NEMSEER` y `NEMO` GPL-3.0). Era un gap
  de **vocabulario**: el término es el nombre de la norma de conexión (**CSIP-AUS**), no "APAC".
- ~~Carga de EV catalogada a medias~~ → once repos nuevos, nueve permisivos, stack completo y probable
  sin hardware (Receta 26).
- ~~Falta la tubería CGMES~~ → once repos, nueve permisivos (Receta 27).
- ~~Hidrógeno y electroquímica delgados~~ → `openFuelCell2`, `BattMo` (ambos GPL-3.0),
  `MacroEnergy.jl` (**MIT**), `openTEPES` (AGPL-3.0), `FINE` (NOASSERTION). El "gap" anterior era en
  parte un **artefacto de sintaxis de búsqueda** (ver T35).
- ~~No hay forma de justificar open source ante una utility regulada~~ →
  `lf-energy/lfe-oss-benefit-cost-framework` (Apache-2.0, creado 2026-09-08).
- ~~Falta predicción de intensidad de carbono~~ → `CarbonCast` (Apache-2.0).

**Gaps que SIGUEN abiertos, declarados sin adornos:**

- **Agente de operación de red en lazo cerrado: no existe, y no debe proponerse.** Cuarto pase
  consecutivo sin candidato. Confirmado por la IEA (23 %), por la posición escrita de la NERC (la IA
  asiste, no decide) y por la guía CISA/NSA de mayo de 2026 (mínimo privilegio).
- **Detalle regulatorio de China, India y Japón sobre IA en energía: ausente.** Hay cifras de
  inversión y casos de despliegue (State Grid, TEPCO, Chubu), pero **no** el equivalente de la orden
  de la FERC o de COM/2026/501. No se puede construir un argumento de cumplimiento para esos tres
  mercados con lo que hay hoy en esta KB.
- **Registro primario de la UE: inaccesible, séptimo pase consecutivo.** `eur-lex.europa.eu` no
  resuelve (`ENOTFOUND`); `data.consilium.europa.eu` tampoco en los pases 1-6. Todas las cifras de
  COM/2026/501 son de cobertura secundaria. Para cerrarlo haría falta habilitar el dominio en la
  política de red de la sesión.
- **Pesos de modelo sin licencia verificada:** `huggingface.co` no resuelve desde este entorno. No se
  puede afirmar la licencia de los pesos de ningún foundation model de red.
- **Nuclear y geotermia: sin reconsultar correctamente.** Las búsquedas de este pase volvieron a
  usar sintaxis sospechosa para nuclear (cero filas). Dado T35, **no declarar estos dos como gaps
  reales** hasta reconsultarlos sin paréntesis. Lo catalogado sigue siendo `openmc`, `moose` y
  `GEOPHIRES-X`.
- **Tamaño de mercado: no citable.** Dispersión de **5,3×** en el mismo año para el mismo objeto.
  Citar adopción y capex, nunca tamaño.

**Lo que el próximo pase debería hacer primero**, en orden:

1. Reconsultar nuclear y geotermia **sin paréntesis** en la consulta (T35) — puede haber una categoría
   entera oculta tras un error de sintaxis.
2. Buscar por norma de conexión en los mercados aún cerrados: **CEI 0-21** (Italia),
   **VDE-AR-N 4105** (Alemania), **G99** (Reino Unido), **PRODIST** (Brasil), **NOM-001-SEDE**
   (México), **GB/T 19964** (China). Es el método que abrió LATAM en el pase 6 y APAC en el 7.
3. Recorrer [`juherr/awesome-ev-charging`](https://github.com/juherr/awesome-ev-charging) (CC0-1.0) y
   [`lf-energy/lfenergy-landscape`](https://github.com/lf-energy/lfenergy-landscape) (Apache-2.0)
   como índices de descubrimiento: ambos son mapas vivos de categorías que esta KB ya sabe que son
   ricas.
4. Pedir que se habilite `eur-lex.europa.eu` y `huggingface.co` en la política de red, que son los dos
   techos de verificación que quedan.

### Actualización del sexto pase (2026-11-20)

**Un gap se cierra y hay que retirarlo de la lista.** "No hay modelos de sistema eléctrico de origen
LATAM" **es falso desde este pase**: existen `PyPSA-CL` y `pypsa-chile` (Chile) y `pypsa-mexico_base`
(México), los tres **MIT**. La Receta 24 es la cadena que los usa. Lo que queda de ese gap es
específico y menor: **Brasil** sigue sin modelo de sistema usable (el que existe no tiene licencia).

**Gaps que siguen abiertos, medidos otra vez en este pase:**

- **Cola de interconexión y *siting* de datacenter**: el pase 5 lo marcó "a vigilar"; se buscó y sigue
  vacío. `interconnection queue in:name,description` devuelve simuladores de redes de paquetes y
  pipelines de datos de Steam; lo único temáticamente correcto es
  `selormdzakpasu/gen_interconnection_queues` (las colas de los siete ISO) con **1 ★ y sin licencia**.
  **No proponer producto; proponer desarrollo a medida** — la demanda es alta y la oferta open source
  no existe, que es justamente por lo que es facturable.
- **Agente energético open source de propósito general**: tercer pase consecutivo sin nada. La
  búsqueda global de agentes 2026 devuelve `OpenClaw`, `OpenHands`, `CrewAI`, `LangGraph` — ninguno
  energético. Lo proponible sigue siendo lo institucional (`PowerMCP`, `EnergyPlus-MCP`, `pypsa-mcp`).
- **Repos de origen APAC**: sin novedad. Pero ahora hay una consulta concreta que probar (T27):
  `pypsa-india`, `pypsa-vietnam`, `pypsa-indonesia`, `pypsa-korea`, `calliope-*`, `osemosys-*`.
- **ERP/CRM/MDM energético permisivo**: confirmado inexistente por segundo pase. Los resultados de
  búsqueda son productos comerciales; **"Open" en un nombre de producto no es una licencia** (*Neta
  Open Suite*). La excepción real sigue siendo `EnAccess/micropowermanager` (MIT) para mini-red.
- **Ejecución de trading mayorista**: sin cambios, no hay base open source en ninguna región (T25).
- **Verificación primaria regulatoria**: **sigue siendo la restricción vinculante.** Este pase añadió
  mucha superficie regulatoria (hoja de ruta de la CE del 3 de junio de 2026, modificación del EMR del
  17 de julio, guías del artículo 6 del AI Act, guía de la NERC, plan nacional chino, tarifa vietnamita
  de almacenamiento) y **todo es secundario**. `data.consilium.europa.eu` no resuelve desde este
  entorno, igual que `eur-lex.europa.eu` devuelve 403. Sirve para orientar; **no para firmar**.

### Trampas de licencia añadidas en el quinto pase

| Repo | Parece | Es | Consecuencia si se asume mal |
|------|--------|----|------------------------------|
| `NatLabRockies/resstock` (147 ★) | laboratorio nacional → "BSD permisiva" | **BSD-3 + copyleft condicionado al TIPO DE REDISTRIBUIDOR + marca ResStock™** | **Si el cliente es universidad, laboratorio nacional u ONG, hay que publicar todo el código correspondiente de la redistribución, modificada o no.** Se activa por quién es el cliente, no por lo que se hace |
| `NatLabRockies/REopt_API` (128 ★) | BSD-3 | **BSD-3 + cláusula de designación `REopt®` + no-endoso DOE** | La versión modificada no puede llamarse REopt® y **debe** citar el original como REopt® |
| `NatLabRockies/OpenStudio` (660 ★) | BSD-3 | **BSD-3 + marca `OpenStudio®`** | Igual que `EnergyPlus`: el nombre no puede ir en producto ni promoción |
| `richard-weinhold/pomato` (101 ★) | la API dice `NOASSERTION` → "sin licencia" | **LGPL-3.0** declarada en `LICENSE.md` | Se descartaría un repo usable; y es copyleft de biblioteca (sin push desde 2025-08) |
| `NatLabRockies/electrolyzer` (35 ★) | la API dice `NOASSERTION` | **Apache-2.0** limpia | Se descartaría la única base permisiva de electrolizador |
| `PyPSA/pypsa-eur` (640 ★) | la API dice `null` → "sin licencia" | **Código MIT + documentación/datos CC-BY-4.0** (esquema REUSE, `LICENSES/`) | Se descartaría el modelo europeo de referencia |
| `PyPSA/PyPSA-China` (49 ★) | la API dice `null` | **MIT** (README + `LICENSES/MIT.txt`) | Se descartaría la única pieza APAC con licencia verificada |
| `FTDT-PyPSA/PyPSA-AR` (10 ★) | "es un PyPSA, será MIT" | **sin licencia alguna** | Se incluiría en un entregable argentino sin derecho a hacerlo |
| `energnn/energnn` (34 ★) y familia | un `grep` del texto dice **AGPL-3.0** | **MPL-2.0** | Falso positivo: la MPL-2.0 **nombra la AGPL en su cláusula 1.12**. Se inventaría una obligación de liberar el servicio |
| `jo20ow/Obsyd` (12 ★) | "el GridStatus europeo" | **AGPL-3.0** | Cláusula de red en un SaaS de cliente |

**La lección transversal del ecosistema PyPSA**: usa el esquema **REUSE** (licencias en `LICENSES/`
y cabeceras SPDX), por lo que la API de GitHub devuelve `null` para casi toda la familia mientras el
código es perfectamente usable. Resultado medido en cinco repos: **`pypsa-eur` MIT+CC-BY-4.0 ·
`PyPSA-China` MIT · `PyPSA-GB` MIT · `pypsa-earth` AGPL-3.0-or-later · `PyPSA-AR` sin licencia**.
Mismo ecosistema, **cinco resultados distintos**. Nunca inferir la licencia de un `PyPSA-*` por
familia: hay que leer cada uno.

## Recetas del octavo pase (2026-11-20)

### Receta 30 — Estructurador de PPA: del dato de mercado al contrato firmable

**El problema del cliente.** Un comprador corporativo (datacenter, industria, retail) tiene que
firmar energía renovable a largo plazo y la pregunta que trae a la primera reunión es *¿a qué precio
y con qué riesgo firmo?*. Hasta este pase esta KB tenía el **dato de mercado** del PPA y ninguna
herramienta para estructurarlo.

**Las piezas, todas verificadas y permisivas:**

| Capa | Repo | Licencia | Rol |
|------|------|----------|-----|
| Motor de red y despacho | [PyPSA/PyPSA](https://github.com/PyPSA/PyPSA) | MIT | Optimización del sistema; ya catalogado |
| Escenarios de PPA | [open-energy-transition/pypsa-ppa](https://github.com/open-energy-transition/pypsa-ppa) | MIT | Simula y optimiza estructuras de PPA bajo escenarios |
| Modelo del país | `pypsa-meets-brazil`, `PyPSA-CL`, `pypsa-mexico_base`, `PyPSA-AR` | MIT | Red real del país en lugar de un sistema de juguete |
| Perfil de recurso | [pvlib/pvlib-python](https://github.com/pvlib/pvlib-python) + [NatLabRockies/floris](https://github.com/NatLabRockies/floris) | BSD-3 | Generación solar y eólica esperada |
| Baseline de forecast | [williamhobbs/hefty](https://github.com/williamhobbs/hefty) | BSD-3 | Pronóstico corto honesto contra el que medir |
| Datos de EE. UU. | [catalyst-cooperative/pudl](https://github.com/catalyst-cooperative/pudl) | MIT | Formularios FERC/EIA/EPA como tablas, si el caso es norteamericano |

**Cómo se cablea.** `pypsa-ppa` define las estructuras contractuales candidatas (*pay-as-produced*,
*pay-as-consumed*, *baseload* con firmeza, con o sin tope) y las evalúa sobre el modelo PyPSA del
país; `pvlib`/`floris` generan los perfiles horarios del recurso del sitio concreto; `hefty` aporta
la banda de error de pronóstico que fija el coste de desbalance. La salida es una **tabla de
estructuras con su precio esperado, su exposición a desbalance y su peor escenario**, no un número
único. El LLM redacta la memoria de supuestos y la compara entre estructuras; **no elige la
estructura**.

⚠️ **Lo que hay que decirle al cliente.** `pypsa-ppa` tiene **8 ★ y push de 2026-11-09**: es MIT y
resuelve el problema correcto, pero **no hay comunidad detrás**. Tratarlo como punto de partida de un
acelerador propio. La dependencia sólida es PyPSA. Y el resultado es **un análisis de decisión, no
asesoría financiera ni legal**: la estructura la firma el cliente con sus asesores.

**Dónde se vende hoy, con el dato que lo justifica.** Brasil (Equinix firmó PPA con Auren; 38 GW de
solicitudes de acceso contra ~12 GW disponibles), LATAM en general (PPAs bajo 0,06 USD/kWh) y EMEA,
donde el esquema de calificación de datacenters puntúa el abastecimiento renovable.

### Receta 31 — Expediente de interacción con la red para el *rating* europeo de datacenters

**El problema del cliente.** La Comisión propuso el 21 de septiembre de 2026 un esquema de
calificación para datacenters de **≥500 kW de potencia TI** que puntúa eficiencia energética e
hídrica, estrés hídrico local, reutilización de calor residual y **cómo la instalación interactúa con
la red**. Las normas mínimas están en **consulta hasta el 14 de diciembre de 2026** y la propuesta
legislativa se planea para **2027**. Ningún operador tiene hoy ese expediente armado, y **no existe
herramienta abierta de referencia para producirlo**.

**Las piezas:**

| Capa | Repo | Licencia | Rol |
|------|------|----------|-----|
| Modelo de red europeo | [powsybl/powsybl-core](https://github.com/powsybl/powsybl-core) | MPL-2.0 (verificada 2026-11-20) | Cálculo de flujos sobre el modelo CGMES |
| Perfiles CGMES | [entsoe/application-profiles-library](https://github.com/entsoe/application-profiles-library) | ver ficha | El formato que el operador europeo habla |
| Flexibilidad de carga | [OpenADR](https://github.com/oadr3-org) / `OpenLEADR` | Apache-2.0 | Señal de respuesta de demanda demostrable |
| Simulación del edificio/instalación | [NatLabRockies/EnergyPlus](https://github.com/NatLabRockies/EnergyPlus) + [LBNL-ETA/EnergyPlus-MCP](https://github.com/LBNL-ETA/EnergyPlus-MCP) | BSD | Eficiencia y calor residual, con el MCP para iterar conversacionalmente |
| Escenarios de sistema | [MAHTEP/TEMOA-Europe](https://github.com/MAHTEP/TEMOA-Europe) | MIT (código) + CC-BY-4.0 (datos) | Contexto europeo con datos ya publicados |
| Trazabilidad del modelo | [open-energy-transition/gridlens](https://github.com/open-energy-transition/gridlens) | MIT | **Patrón**, no dependencia: qué modelo sostiene qué afirmación del expediente |

**Cómo se cablea.** `EnergyPlus` (vía su MCP, 35 herramientas) produce las métricas de eficiencia y
el balance de calor recuperable; `powsybl-core` sobre el modelo CGMES del nodo de conexión cuantifica
el impacto en red y el efecto de curtailar; `OpenADR` demuestra que la flexibilidad es **despachable
y verificable**, no declarativa. El agente compone el expediente y **cita cada número con el modelo y
la versión que lo produjo** — que es el patrón que `gridlens` nombra y que un regulador exige.

⚠️ **Dos advertencias.** (1) El esquema está **en consulta**: el entregable de hoy es un expediente
*preparatorio* y una posición para la consulta, no cumplimiento de una norma vigente. Venderlo como lo
segundo es un error. (2) El umbral de 500 kW define qué clientes quedan dentro: **verificarlo por
cliente** antes de proponer.

### Receta 32 — Inventario de la generación distribuida que la distribuidora no sabe que tiene

**El problema del cliente.** Una distribuidora no conoce cuánta solar en tejado está conectada a sus
circuitos. Eso rompe el forecast, la planificación de capacidad de alojamiento y la gestión de
tensión — y es un problema universal, no regional.

**Las piezas, todas MIT:**

| Capa | Repo | Licencia | Rol |
|------|------|----------|-----|
| Detección desde satélite gratuito | [open-energy-transition/earthpv](https://github.com/open-energy-transition/earthpv) | MIT | Mapeo de solar en tejado desde imagen satelital libre |
| Detección a escala regional | [open-energy-transition/rooftopsenti](https://github.com/open-energy-transition/rooftopsenti) | MIT, ⚠️ **archivado** | Instalaciones grandes con Sentinel-2 a escala país/estado |
| Activos de red desde OSM | [open-energy-transition/osm-powerplants](https://github.com/open-energy-transition/osm-powerplants) | MIT | Centrales eléctricas desde OpenStreetMap |
| Topología de red | [open-energy-transition/MapYourGrid](https://github.com/open-energy-transition/MapYourGrid) + [grid-mapping-starter-kit](https://github.com/open-energy-transition/grid-mapping-starter-kit) (⚠️ archivado) | CC-BY-4.0 / CC0-1.0 | A qué circuito pertenece cada cosa |
| Flujos de distribución | [pandapower](https://github.com/e2nIEE/pandapower) | BSD-3 | Impacto en tensión y capacidad de alojamiento |
| Producción esperada | [pvlib/pvlib-python](https://github.com/pvlib/pvlib-python) | BSD-3 | Convertir el área detectada en energía horaria |
| Control de reactiva (Alemania) | [KIT-IAI/PIDE](https://github.com/KIT-IAI/PIDE) | MIT | Referencia de método para control autónomo de reactiva bajo VDE-AR-N |

**Cómo se cablea.** `earthpv`/`rooftopsenti` detectan el área de paneles; `pvlib` la convierte en
perfil horario; `MapYourGrid` asigna cada detección a un circuito; `pandapower` calcula tensión y
capacidad de alojamiento restante por alimentador. La salida es un **mapa de DER oculta por
alimentador con su capacidad de alojamiento remanente** — directamente accionable para la cola de
conexión y para la respuesta al cliente que pide conectar más.

⚠️ **Límites que conviene fijar por contrato.** `earthpv` tiene 22 ★ y push del 2026-11-20: es la
pieza viva de la receta. **`rooftopsenti` y `grid-mapping-starter-kit` están ARCHIVADOS** (verificado
2026-11-20): su código es MIT/CC0 y sigue siendo legible y forkeable, pero **no recibirán arreglos** —
tratarlos como referencia a vendorizar, no como dependencia mantenida. La precisión de detección
depende de la resolución satelital y hay que **validarla contra una muestra terreno del cliente antes
de comprometer un número**. Y la salida es un **inventario estimado**, no un censo regulatorio:
decirlo en el entregable.

## Recetas del noveno pase (2026-11-20)

### Receta 33 — O&M de parque eólico con autorización humana auditable (las cuatro regiones)

**Problema que resuelve.** El operador tiene SCADA, tiene alarmas y tiene un EAM, y entre la alarma
y la orden de trabajo hay una persona leyendo pantallas. Quiere agentes, y no puede aceptar que un
agente mande a un técnico a una góndola sin traza.

**Punto de partida — y esto es una plantilla, no un producto a desplegar:**
[`Ninemilo/OpenVigil`](https://github.com/Ninemilo/OpenVigil) (**Apache-2.0**, 180 ★, 37 forks).
Aporta la estructura que hay que copiar: **22 agentes en tres capas separadas** (decisión → revisión
→ ejecución), runtime de 16 tools, catálogo SQL gobernado de 18 tools sobre **LangGraph**, y
conectores SCADA / MQTT / HTTPS / **EAM**.

**Cableado:**

```
[SCADA + CMS + meteorología]  ──┐
                                ├─> ingesta (TimescaleDB) ─> detección de anomalía
[documentos: PDF/DOCX/MD]  ─────┘        │                   (benchmark CARE v6, offline)
   via Docling (OCR)                     │
                                         v
                         [capa de DECISIÓN: agentes proponen alternativas]
                                         │
                                         v
                         [capa de REVISIÓN: contraste + evidencia citada]
                                         │
                                         v
                    ╔═══════════════════════════════════════╗
                    ║  AUTORIZACIÓN HUMANA (alto riesgo)    ║  <-- el límite no negociable
                    ╚═══════════════════════════════════════╝
                                         │
                                         v
                         [capa de EJECUCIÓN: orden de trabajo al EAM]
                                         │
                                         v
                         [evidencia de campo -> actualización de conocimiento]
```

**Piezas complementarias ya catalogadas:** `OpenFAST` (Apache-2.0) y
[`IEAWindSystems/IEA-15-240-RWT`](https://github.com/IEAWindSystems/IEA-15-240-RWT) (Apache-2.0,
314 ★) para el modelo del activo; `NatLabRockies/ROSCO` (Apache-2.0) para el controlador;
`sltzgs/OpenWindSCADA` (GPL-3.0 — aislar) para datasets de referencia;
[`ebranlard/welib`](https://github.com/ebranlard/welib) (MIT) para análisis; `PML-UCF/pinn_wind_bearing`
(MIT) para vida de rodamiento con red neuronal informada por física.

**Lo que hay que decir en la propuesta, textualmente:**

- `OpenVigil` **se declara** *"production candidate implementation, not a system already deployed in
  production"*, y marca **UNVERIFIED** exactitud de campo, calibración, operación en sombra y
  calificación de release. **No prometer su desempeño: no publica ninguno.**
- Su demo corre con **fixtures deterministas**, no con modelos en vivo. Lo que se reutiliza es
  **la arquitectura**, y el esfuerzo real está en los **contratos de datos** SCADA/CMS/EAM.
- El benchmark **CARE v6** (Fraunhofer IEE, 95 eventos, 36 activos) es **CC BY-SA 4.0 y no viene en
  el repo**: lo aporta el cliente, y su licencia *share-alike* contamina derivados del dataset.
- **No nombra ningún protocolo industrial** (ni OPC UA ni IEC 61400-25): la integración de campo es
  alcance a presupuestar, no capacidad heredada.
- 180 ★ con **0 issues abiertas** en 2,5 meses: verificar mantenimiento antes de depender del
  upstream. Plan B: quedarse con el patrón y reimplementar sobre LangGraph propio.

**Regla de arquitectura aplicada:** el texto de razonamiento del agente se registra para el operador
y **nunca viaja al actuador**. Aquí el actuador es una orden de trabajo y una consigna de turbina.

### Receta 34 — Plug & Charge sin licenciar pila propietaria y sin tocar GPL (EMEA primero)

**Problema que resuelve.** Un operador de carga quiere ofrecer **Plug & Charge** (ISO 15118) y le
cotizan una pila propietaria; o la alternativa abierta que encuentra es GPL y su producto es
propietario.

**La combinación permisiva, verificada licencia por licencia:**

| Capa | Pieza | Licencia | ★ |
|------|-------|----------|---|
| Poste / "SO" de la estación | [`ecog-io/josev`](https://github.com/ecog-io/josev) | **Apache-2.0** | 164 |
| Protocolo vehículo↔cargador | [`ecog-io/iso15118`](https://github.com/ecog-io/iso15118) (-2, -20, -8) | **Apache-2.0** | 250 |
| Stack de carga / back-office | `EVerest/EVerest` *(ya catalogado)* | **Apache-2.0** | 297 |
| Simulación sin hardware | `SAP/e-mobility-charging-stations-simulator` *(ya catalogado)* | **Apache-2.0** | 231 |
| Optimización doméstica | `evcc-io/evcc` *(ya catalogado)* | **MIT** | 7.640 |

```
[vehículo] ──ISO 15118 (-2/-20/-8)──> [ecog-io/iso15118]
                                            │
                                      [ecog-io/josev]  (SO de la estación)
                                            │ OCPP
                                      [EVerest]  (back-office permisivo)
                                            │
                     [tarifa / flexibilidad: evcc (MIT) | FlexMeasures (Apache-2.0)]
```

**Toda la cadena es Apache-2.0 o MIT: no hay límite de proceso obligatorio**, lo que la hace apta
para un entregable propietario de marca blanca. Es la diferencia con `steve` (GPL-3.0), que sigue
siendo válido pero exige aislamiento.

**Decisiones y advertencias que cambian el presupuesto:**

- **No comprometer `matth-x/MicroOcpp` en firmware** sin auditar antes sus **135 issues abiertas** y
  sus **~12 meses sin push**, aunque sea MIT y la referencia de la categoría en microcontroladores.
- `SwitchEV/RISE-V2G` (MIT, 261 ★) es **referencia de lectura**: 11 meses sin push.
- Validar con el simulador **antes** de comprar postes; es la lección de la *Receta 26*, aquí con la
  capa de protocolo añadida.
- Para flexibilidad del lado del hogar en EMEA, el puente al equipo es `enbility/eebus-go` (MIT) o
  `NIBEGroup/openeebus` (Apache-2.0) — y si el cliente exige el estándar **S2**, decirle que el
  tooling existe (`flexmeasures-s2`, Apache-2.0) y tiene **2 estrellas**.

### Receta 35 — Respuesta a la demanda en North America con OpenADR 3.0 *(premisa corregida en el pase 13)*

> ⚠️ **Esta receta se escribió sobre un hecho falso y queda rectificada.** La versión anterior
> decía que `openleadr-rs` no tenía archivo de licencia y que por tanto **"OpenADR 3.0 no tiene
> implementación abierta licenciada"**. Es incorrecto: el pase 13 verificó que `Cargo.toml` declara
> `license = "Apache-2.0 OR MIT"` y que `LICENSE-MIT` y `LICENSE-APACHE` devuelven **200** en `main`
> y en `master`. **No hay que elegir 2.0b, ni negociar licencia, ni implementar 3.0 desde cero.**

**Problema que resuelve.** El cliente pide un agregador de respuesta a la demanda que hable
**OpenADR**, el protocolo de referencia de North America, en su versión **3.0**.

**El hecho, verificado en el pase 13 contra tres canales independientes:**

| Pieza | Versión | Licencia | Estado |
|-------|---------|----------|--------|
| [`OpenLEADR/openleadr-rs`](https://github.com/OpenLEADR/openleadr-rs) | **3.0** (VTN + VEN, Rust) | **Apache-2.0 OR MIT** (doble) | ✅ **Usable** (107 ★, 30 forks, push 2026-11-20) |
| [`ElaadNL/openadr3-client`](https://github.com/ElaadNL/openadr3-client) | **3.0** (cliente BL + VEN, Python) | **Apache-2.0** | ✅ Usable (6 ★, push 2026-11-19) |
| [`eclipse-volttron/volttron-openadr-ven`](https://github.com/eclipse-volttron/volttron-openadr-ven) | VEN sobre VOLTTRON | **Apache-2.0** | ✅ Usable (6 ★, push 2026-07-21) |
| [`OpenLEADR/openleadr-python`](https://github.com/OpenLEADR/openleadr-python) | **2.0b** | **Apache-2.0** | Usable, pero versión anterior (161 ★, 67 forks) |

**La vía recomendada, que ya no es un compromiso:**

1. **Entregar sobre 3.0 con `openleadr-rs` como VTN/VEN de referencia** (doble Apache-2.0/MIT). Es
   la misma organización —Stichting ElaadNL— que publica el cliente Python `openadr3-client`, de
   modo que hay **dos piezas del mismo origen** que hablan la misma versión del protocolo.
2. **Si el equipo del encargo es Python y no Rust**, montar el lado cliente con
   `ElaadNL/openadr3-client` (Apache-2.0) y dejar `openleadr-rs` como VTN de pruebas.
3. **`openleadr-python` (2.0b) sólo si el cliente ya tiene una flota 2.0b desplegada.** Es
   compatibilidad hacia atrás, no la opción por defecto.

**Lo que hay que decirle al cliente, y conviene decirlo:** la capa 3.0 existe, es permisiva y está
viva (push del mismo día del pase), pero tiene **107 ★ y 30 forks**: es infraestructura joven. El
riesgo real no es de licencia —ése era el dato equivocado— sino de **madurez y de tamaño de
comunidad**, y se gestiona con pruebas de conformidad propias, no con una cláusula legal.

**El resto de la receta, con lo ya catalogado:**

```
[señal de programa / precio]
   ├─ OpenADR 2.0b: openleadr-python (Apache-2.0)
   ├─ tarifa CA: MIDAS (CEC) ⚠️ SIN LICENCIA -> consultar, no redistribuir
   └─ carbono: grid-intensity-go (Apache-2.0) | CarbonCast (Apache-2.0)
                           │
                           v
            [FlexMeasures (Apache-2.0)]  <- programación y forecast de flexibilidad
                           │
         ┌─────────────────┼──────────────────┐
         v                 v                  v
 [CityLearn MIT]    [vinerya/virtual-     [evcc MIT / eebus-go MIT]
 (simular distrito)  power-plant MIT]      (activos reales)
                           │
                           v
            ╔═══════════════════════════════════╗
            ║  consigna propuesta -> validación  ║
            ║  del sistema de control del cliente║
            ╚═══════════════════════════════════╝
```

**Advertencias de cumplimiento que pertenecen a esta receta en North America:**

- El programa cae bajo el plazo de **estándares de carga computacional de NERC de diciembre de
  2026** si el recurso es carga de datacenter → encadenar con la *Receta 29*, y recordar que la
  oferta abierta de cumplimiento NERC CIP medida en este pase es **cero**.
- Hay **vacío regulatorio declarado**: a agosto de 2026 ninguna comisión estatal había tratado la IA
  operativa de una utility, y sólo **Arizona** abrió examen formal. Eso **no** significa libertad:
  significa que el expediente de gobernanza lo escribe el proveedor, y conviene que lo escriba
  Globant.
- `MIDAS` es dato **oficial** de la California Energy Commission y **no tiene licencia**: consultarlo
  sí, redistribuirlo no.

---
*Verificado 2026-11-20 en nueve pases (35 recetas). Re-verificar licencias y stars antes de
comprometer alcance.*

## Recetas del décimo pase (2026-11-20)

> Las seis se apoyan en la capa institucional norteamericana (EPRI, Grid Protection Alliance,
> Sandia) y en la familia `oemof`, catalogadas en este pase. Todas las licencias verificadas en el
> `LICENSE`/`LICENSE.txt` crudo, no en la etiqueta de la API.

### Receta 36 — Plataforma de analítica operativa **sin migrar el histórico del cliente**

**Para quién:** utility con PI System (AVEVA/OSIsoft) instalado que quiere IA sobre sus datos
operativos y **no** va a cambiar de histórico. Es el escenario más común y el que mataba propuestas.

**Por qué funciona:** el punto de entrada no es el historiador, es el **puente**.

| Pieza | Repo | Licencia | Papel |
|-------|------|----------|-------|
| Puente al histórico propietario | [osisoftpi-grafana](https://github.com/GridProtectionAlliance/osisoftpi-grafana) | **Apache-2.0** | Lee el PI que ya existe, sin migración |
| Histórico abierto (sólo lo nuevo) | [openHistorian](https://github.com/GridProtectionAlliance/openHistorian) | **MIT** | Series nuevas y de alta frecuencia, sin tocar el PI |
| Analítica de perturbaciones | [openXDA](https://github.com/GridProtectionAlliance/openXDA) | **MIT** | Eventos, faltas, perturbaciones |
| Calidad de onda | [PQDashboard](https://github.com/GridProtectionAlliance/PQDashboard) | **BSD-3** | Vista de sistema |
| Analítica en el lazo | [openECA](https://github.com/GridProtectionAlliance/openECA) | **MIT** | Punto de inserción de modelos |
| Capa de pregunta | `PowerMCP` + LLM | **MIT** | Consulta en lenguaje natural sobre lo anterior |

**Cableado:** Grafana con el plugin PI como capa de lectura unificada → `openHistorian` recibe las
series nuevas (fasorial, alta cadencia) → `openXDA` procesa eventos y escribe resultados al
histórico → `openECA` expone el punto donde entra el modelo → `PowerMCP` sobre las dos fuentes para
la capa conversacional. **La persona autoriza; el agente no actúa sobre el lazo** (regla de
arquitectura).

**Qué presupuestar y qué no:** el puente y los dashboards son configuración. **La calibración de
`openXDA` contra los eventos reales del cliente es el trabajo**, y hay que estimarla por número de
tipos de evento, no por número de subestaciones. ⚠️ Stack **.NET/Windows** en origen: validar el
plan de despliegue antes de prometer contenedores Linux. ⚠️ `openECA` tiene **20 issues abiertas**,
`PQDashboard` **21**.

### Receta 37 — Valoración y dimensionado de BESS con base institucional

**Sustituye el veredicto de la Receta 13.** El pase 9 midió la oferta en **un** repo y concluyó
"ingeniería de modelo desde cero". Con la búsqueda por institución son cinco herramientas
permisivas, y la receta cambia de forma.

| Pieza | Repo | Licencia | Papel |
|-------|------|----------|-------|
| Valoración de almacenamiento | [epri-dev/StorageVET-deprecated](https://github.com/epri-dev/StorageVET-deprecated) | **BSD-3** | Modelo de valoración de EPRI (StorageVET 2.0) |
| Valoración de DER | [epri-dev/DER-VET](https://github.com/epri-dev/DER-VET) | **BSD-3** | Cartera DER, no sólo batería |
| Plataforma de análisis | [sandialabs/snl-quest](https://github.com/sandialabs/snl-quest) | **BSD-3** *(rescatada)* | QuESt: aplicación modular de Sandia |
| Fiabilidad con almacenamiento | [sandialabs/snl-progress](https://github.com/sandialabs/snl-progress) | **BSD-3** *(rescatada)* | ProGRESS: aporte del BESS a fiabilidad |
| Degradación / ciclado | [oemof/cydets](https://github.com/oemof/cydets) | **MIT** | Detección de ciclos en la serie real |
| Precio de entrada | `gridstatus` (NA) · `entsoe-py` (EMEA) · `API_XM` (CO) | BSD-3 / MIT | Serie de precio por región |
| Arbitraje de referencia | `BigdogManLuo/DBESS-Arbitrage` | Apache-2.0 | Único optimizador sectorial permisivo con tracción |

**Cableado:** `gridstatus`/`entsoe-py` alimenta la serie de precio → `StorageVET` o `DER-VET`
calcula el valor por flujo de ingreso → `snl-quest` como entorno de escenarios → `snl-progress` si
el cliente necesita el argumento de **fiabilidad** (regulador o ISO) → `cydets` sobre la serie real
de operación para contrastar la degradación supuesta con la medida.

**Advertencias que van en la propuesta, no en una nota al pie:** ⚠️ `StorageVET-deprecated` **se
llama *deprecated*** y tiene push de hace cuatro semanas — hay que resolver con EPRI qué lo
reemplaza antes de comprometerlo. ⚠️ `snl-quest` tiene **44 issues abiertas**. ⚠️ `DER-VET-GUI`
(la interfaz) está **sin licencia**: usar la librería, no la GUI.

### Receta 38 — Cadena meter-to-cash: la frontera nueva, con el presupuesto redibujado

**Qué cambia respecto del octavo pase:** el protocolo de medidor y la recolección **ya no son
desarrollo propio**. El MDM y la tarifa siguen siéndolo.

| Capa | Repo | Licencia | Estado |
|------|------|----------|--------|
| Protocolo de medidor (EMEA) | [epri-dev/DLMS-COSEM](https://github.com/epri-dev/DLMS-COSEM) + [dlms-access-point](https://github.com/epri-dev/dlms-access-point) | **BSD-3** | ✅ permisivo |
| Traducción a modelo de red | [epri-dev/dlms-cim](https://github.com/epri-dev/dlms-cim) | **BSD-3** | ✅ DLMS → CIM |
| Recolección | [openMIC](https://github.com/GridProtectionAlliance/openMIC) | **MIT** | ✅ vivo (push 2026-11-15) |
| Almacenamiento de la serie | [openHistorian](https://github.com/GridProtectionAlliance/openHistorian) | **MIT** | ✅ |
| Motor de facturación | `killbill` | Apache-2.0 | ✅ genérico: **no conoce una tarifa eléctrica** |
| Medición de consumo | `openmeter` | Apache-2.0 | ✅ genérico |
| **MDM** | — | — | ❌ **ausente** (medido: lo mejor tiene 7 ★ y dos años sin push) |
| **Lógica tarifaria regulada** | — | — | ❌ **desarrollo propio, siempre** |

**Cableado:** medidor → `DLMS-COSEM`/`dlms-access-point` (o ANSI C12 en NA, con la advertencia de
licencia de `c12test`) → `openMIC` recolecta → `dlms-cim` normaliza a CIM → `openHistorian` guarda
la serie → **capa de MDM y tarifa a construir** → `killbill` emite.

**Cómo presupuestarlo con honestidad:** dos de las siete capas son desarrollo completo y están
nombradas arriba. La diferencia con el presupuesto del octavo pase es que **ya no hay que escribir
el protocolo ni la recolección**, que eran las dos capas que más se subestiman. ⚠️ `DLMS-COSEM` no
tiene push desde 2024-11 y `dlms-cim` desde 2021-01: son **referencias de protocolo** (los
protocolos no cambian), no software mantenido; auditar antes de empotrar.

### Receta 39 — Estudio completo de red de calor de distrito, todo MIT

**Para quién:** municipio, utility de calor o promotor en Escandinavia, Alemania, Polonia o los
bálticos. Vertical ausente de esta KB durante nueve pases.

| Pieza | Repo | Licencia | Papel |
|-------|------|----------|-------|
| Demanda de calor | [oemof/oemof-demand](https://github.com/oemof/oemof-demand) | **MIT** | Perfiles horarios desde valores anuales |
| Topología de la red | [jylambert/topotherm](https://github.com/jylambert/topotherm) | **MIT** | Qué trazado, qué diámetros (TU München) |
| Hidráulica y térmica de la red | [oemof/DHNx](https://github.com/oemof/DHNx) | **MIT** | Optimización y simulación de la red |
| Generación (bomba de calor, CHP) | [oemof/tespy](https://github.com/oemof/tespy) | **MIT** | Ciclo termodinámico del lado de producción |
| Exergía | [oemof/exerpy](https://github.com/oemof/exerpy) | **MIT** | Dónde se pierde calidad de energía, no sólo cantidad |
| Despacho del sistema | `oemof-solph` | **MIT** *(SPDX en `pyproject.toml`)* | Optimización del conjunto |
| Telemetría de bomba de calor | [raomin/ESPAltherma](https://github.com/raomin/ESPAltherma) | **MIT** | Lectura de equipo Daikin instalado |

**Cableado:** `oemof-demand` genera el perfil → `topotherm` decide trazado → `DHNx` dimensiona y
simula → `tespy` modela la central → `exerpy` audita la calidad → `oemof-solph` despacha el conjunto.

**El límite, declarado:** esto es un **estudio de diseño y dimensionado**, completo y permisivo. **No
es operación**: no existe SCADA de calor, ni facturación de calor, ni gestión de subestación térmica
en open source. Vender diseño; no vender operación. ⚠️ `DHNx` tiene 35 issues abiertas.

### Receta 40 — Expediente para el **acuerdo tripartito** europeo de conexión de datacenter

**Para quién:** operador de datacenter que necesita conexión a red en la UE, o la parte energética
del otro lado de la mesa. Instrumento previsto para el segundo semestre de 2026 (ver **T50**;
fuente secundaria, ver **T49**).

El contrato tiene tres firmantes, así que el entregable son **tres expedientes que tienen que
cuadrar entre sí** — y eso es lo que lo hace un proyecto y no un informe.

| Expediente | Qué tiene que demostrar | Con qué se construye | Licencia |
|-----------|------------------------|---------------------|----------|
| **Del datacenter** | Perfil de carga y **flexibilidad comprometida** | `dos-group/vessim` + `FlexMeasures` + `OpenLEADR` | MIT / Apache-2.0 / Apache-2.0 |
| **Del datacenter** | Plan de eficiencia y huella | `carbon-aware-sdk` + `scaphandre` + `ecologits` | MIT / Apache-2.0 / MPL-2.0 |
| **De la parte energética** | Estudio de conexión e impacto en red | `pandapower` + `PyPSA` + `power-grid-model` | BSD-3 / MIT / MPL-2.0 |
| **De la parte energética** | Escenarios de planificación | `plexos2duckdb` si el cliente ya usa PLEXOS | **BSD-3** |
| **De la autoridad** | Trazabilidad y auditoría continua | `openHistorian` + `openXDA` como registro; `opendsm` para M&V | MIT / MIT / Apache-2.0 |

**Cableado:** `vessim` produce el perfil de carga flexible → `FlexMeasures` lo convierte en
compromiso despachable y `OpenLEADR` en señal ejecutable → `pandapower`/`PyPSA` evalúan el impacto
del perfil comprometido → `openHistorian` registra lo que realmente pasó y `opendsm` verifica que la
flexibilidad entregada es la firmada.

**Por qué se vende mejor que un proyecto de cumplimiento:** el cumplimiento es gasto a minimizar; la
conexión es la **condición de existencia** del datacenter. Y la flexibilidad firmada hay que
**medirla y verificarla de forma continua**, lo que convierte el expediente en plataforma con
mantenimiento recurrente (la misma conversión que T18 identificó para el ahorro energético).

### Receta 41 — Conformidad de interconexión de DER (IEEE 1547 / IEEE 2030.5)

**Para quién:** DSO, agregador o fabricante de inversor que tiene que demostrar comportamiento
normativo del DER en Norteamérica (y, con el mismo estándar base, en Australia vía CSIP-AUS).

| Pieza | Repo | Licencia | Papel |
|-------|------|----------|-------|
| Comportamiento normativo del inversor | [epri-dev/OpenDER](https://github.com/epri-dev/OpenDER) | **BSD-3** *(rescatada)* | Modelo conforme a **IEEE 1547-2018** |
| Comunicación con el DER | [epri-dev/IEEE-2030.5-Client](https://github.com/epri-dev/IEEE-2030.5-Client) | **BSD-3** | Cliente **IEEE 2030.5** |
| Variante australiana | `longzheng/open-dynamic-export` + `ethanndickson/sep2_client` | MIT / Apache-2.0 | **CSIP-AUS** sobre el mismo estándar base |
| Red de distribución | `OpenDSS` / `pandapower` | BSD-3 | Dónde se conecta el DER |
| Señal de demanda | [epri-dev/OpenADR-Virtual-End-Node](https://github.com/epri-dev/OpenADR-Virtual-End-Node) + `openleadr-python` | BSD-3 / Apache-2.0 | VEN y VTN de OpenADR |

**Cableado:** `OpenDER` da el comportamiento esperado del inversor bajo norma → `IEEE-2030.5-Client`
(o `open-dynamic-export` en Australia) es el canal de control → `OpenDSS`/`pandapower` modela el
alimentador → el par VEN/VTN de OpenADR cierra el lazo de señal de demanda.

**El hueco que hay que decir en voz alta en esta receta:** falta la pieza de **capacidad de
alojamiento** (*hosting capacity*), que es la pregunta que el DSO hace primero: *¿cuánto DER aguanta
este alimentador?* La oferta abierta medida es `PauloRadatz/HostingCapacity_OpenDSS` (**MIT, 7 ★,
sin push desde 2022-11**). Es decir: el análisis de capacidad de alojamiento **es desarrollo propio
sobre `OpenDSS`**, y hay que presupuestarlo como tal. ⚠️ `IEEE-2030.5-Client` no tiene push desde
2023-02 y `OpenADR-Virtual-End-Node` desde 2023-04: referencias de protocolo, auditar antes de
empotrar.

## Actualización del décimo pase a "qué no proponer" (2026-11-20)

**Entradas que se caen de la lista:**

| Lo que decía un pase anterior | Estado al décimo pase |
|-------------------------------|------------------------|
| "**Optimización de BESS**: la oferta abierta es **un** repo; presupuestar como ingeniería de modelo desde cero" | ✅ **Corregido.** Cinco herramientas permisivas de valoración y dimensionado: `StorageVET` y `DER-VET` (EPRI, BSD-3), `snl-quest`, `snl-progress`, `snl-pstess` (Sandia, BSD-3/MIT) → **Receta 37**. La medición del pase 9 era correcta; la conclusión, falsa por vocabulario (T47) |
| "Hablar **DLMS/COSEM** obliga a licencia comercial (`u9n/dlms-cosem` es BSL)" | ✅ **Falso.** `epri-dev/DLMS-COSEM` y `dlms-access-point` son **BSD-3**, y `dlms-cim` traduce a CIM → **Receta 38** |
| (implícito) "No hay histórico de series temporales abierto para la red" | ✅ **Cerrado.** `openHistorian` **MIT, 207 ★, push 2026-11-15**, con puente Apache-2.0 al PI System instalado → **Receta 36** |
| (implícito) "El calor de distrito no está cubierto" | ✅ **Cerrado para estudio** (`DHNx`, `topotherm`, `tespy`, `oemof-demand`, todos MIT) → **Receta 39**. **Sigue vacío para operación** |

**Nuevos "no proponer", medidos en este pase:**

- **Nada del lado del activo de campo como acelerador reutilizable.** Medido con ocho consultas
  (ver T48): **riesgo de incendio / PSPS = cero repos del sector** en tres ángulos distintos de
  consulta; **salud de transformador (DGA)** = `xDGA` MIT **18 ★ de 2022**; **capacidad de
  alojamiento** = `HostingCapacity_OpenDSS` MIT **7 ★ de 2022**; **inspección de línea por visión** =
  YOLO académicos MIT de 34-37 ★, el de 145 ★ **sin licencia**. Son categorías con presupuesto
  aprobado y **sin base open source mantenida**: presupuestar como **desarrollo a medida** sobre
  `OpenDSS`/`pandapower` y visión estándar. **No prometer acelerador ni estimar como integración.**
- **Detección de fuga de metano en un entregable propietario.** La oferta existe y **no es
  permisiva**: `spaceml-org/STARCOP` es **GPL-3.0** (74 ★) y `MethaneMapper` (85 ★) **no tiene
  licencia**. Gap de permiso, no de oferta — el caso `GEM` otra vez.
- **Control de inversor grid-forming sobre base abierta.** `GridFormingConverters` (140 ★) y los
  modelos WECC de `pnnl` (45 ★) **no tienen licencia**, y son MATLAB/PSCAD. Es la categoría central
  de los recursos basados en inversor en 2026 y su oferta abierta está **bloqueada por permiso**.
- **`sandialabs/OpenCSP` en cualquier alcance.** Única base abierta de solar de concentración que ha
  encontrado esta KB (13 ★, **20 forks**, 91 issues) y **no tiene archivo de licencia en `main`**.
- **`oemof/feedinlib` y `oemof/marketlib`.** Ambos MIT y utilizables en teoría; ambos
  **ARCHIVADOS** (`feedinlib` con 117 ★ y 43 forks). Para generación PV la pieza viva es
  `pvlib-python`. Tercera vez que esta KB tropieza con un archivado que ninguna consulta señala.
- **`EDX`/`OPDM` de ENTSO-E como dependencia de producción sin plan propio.** Son **MIT** y son la
  pieza que hace operable el CGMES europeo, y están mantenidos por **una sola cuenta individual**
  con 2-10 ★ por repo. Proponer como acelerador internalizado con mantenimiento presupuestado.
- **Cualquier compromiso con fecha sobre la hoja de ruta europea o la declaración de APEC.**
  `eur-lex.europa.eu`, `energy.ec.europa.eu` y `apec.org` **no resuelven** desde este entorno
  (T49). `COM(2026) 501`, el acuerdo tripartito del segundo semestre de 2026 y el grupo de trabajo
  de APEC tienen concordancia de fuentes secundarias y **cero** confirmación primaria. Sirven para
  planear; **no para firmar**.
- **Una propuesta argentina que prometa base local.** **Sexta medición consecutiva en cero.** La
  base para Argentina es regional (`PyPSA-CL`, `pypsa-meets-brazil`) o norteamericana permisiva, y
  conviene decirlo antes de que lo pregunten.

## Recetas del undécimo pase (2026-11-20)

### Receta 42 — Dynamic line rating: la norma ya está implementada, lo facturable es el resto

**A quién:** TSO/utility de transmisión en Norteamérica o EMEA que quiera liberar capacidad de línea
sin construir. **Por qué ahora:** FERC nombró *dynamic line ratings* entre sus prioridades críticas
operativas de enero de 2026.

**Piezas:**

1. [`statnett/linerate`](https://github.com/statnett/linerate) (**MIT**, push 2026-11-20) — el núcleo
   de cálculo: una función pura por cada ecuación de **CIGRE TB 601**, más CIGRE TB 207 e **IEEE 738**;
   tipos para conductor/vano/meteorología y solver de bisección vectorizado.
2. [`pvlib/pvlib-python`](https://github.com/pvlib/pvlib-python) (**BSD-3**, ya en la KB) — modelos de
   irradiancia y posición solar para el término de calentamiento solar del balance térmico.
3. Fuente meteorológica: la capa de recurso ya catalogada en `repos/foundations.md` (sección "Recurso
   meteorológico"), más la telemetría de estaciones del cliente.
4. [`GridProtectionAlliance/openHistorian`](https://github.com/GridProtectionAlliance/openHistorian)
   (**MIT**, ya en la KB desde el pase 10) — serie temporal de ampacidad calculada, junto a la medida.
5. [`GMLC-TDC/HELICS`](https://github.com/GMLC-TDC/HELICS) (**BSD-3**, nuevo en este pase) — para
   validar el efecto del *rating* dinámico en el despacho, acoplando el modelo de red con el térmico.

**Cómo se cablea:** la meteorología (medida + pronóstico) y la geometría del conductor entran como
`Weather` y `Conductor` de `linerate` → `model.Cigre601` resuelve temperatura de conductor y ampacidad
por vano → la serie resultante se persiste en `openHistorian` junto a la medida real → el caso de
despacho se valida en `HELICS` acoplando el modelo de red (`pandapower`/`powsybl`) con la serie de
ampacidad → el EMS consume el límite dinámico por línea.

**Qué es el entregable, y qué no.** No es el cálculo: eso está hecho y es citable al estándar, página
a página (el README reproduce el *Example B*, pp. 79-81 de CIGRE TB 601). El entregable es
**(a)** la ingesta y control de calidad de la telemetría meteorológica por vano, **(b)** la
integración con el EMS/SCADA, **(c)** la validación frente a *rating* estático y el expediente que la
acompaña, y **(d)** el régimen de fallback cuando falta el dato. Que las ecuaciones no se escriban es
**argumento de precio y de riesgo**, no una rebaja del alcance.

⚠️ 8 ★ y 7 issues abiertas: hay que leerlas antes de comprometer. El valor está en la trazabilidad al
estándar, no en la comunidad.

### Receta 43 — Consulta en lenguaje natural sobre el modelo CIM, con el plano firmado por un TSO

**A quién:** TSO/DSO europeo con modelo **CGMES/CIM** cuyos ingenieros no escriben SPARQL. **Por qué
es defendible:** el patrón entero está publicado por **Statnett** bajo Apache-2.0; se cita un operador
par, no un vendor.

**Piezas:**

1. [`statnett/cimsparql`](https://github.com/statnett/cimsparql) (**MIT**, push 2026-11-16) — **la
   dependencia**: consulta modelos CIM por SPARQL desde Python.
2. [`statnett/Talk2PowerSystem`](https://github.com/statnett/Talk2PowerSystem) (**Apache-2.0**) — **el
   plano**, no la dependencia. De él se copia: la **N-Shot Tool** (recupera las N preguntas más
   similares del *dataset* de Q&A y las pasa al modelo **con sus plantillas SPARQL**),
   `connector.rq` (conector de recuperación vectorial) y `ontology.trig` (ontología del *dataset* de
   Q&A para **GraphDB**).
3. `pycgmes` + `application-profiles-library` + `CIM-Graph` (ya en la KB, receta de CGMES del pase 10)
   — validación SHACL del modelo antes de cargarlo. **Un modelo que no valida no se consulta.**
4. GraphDB u otro *triple store* — el repo de Statnett trae la configuración (`qa_dataset-config.ttl`).

**Cómo se cablea:** el CGMES del cliente entra por `pycgmes` → se valida con SHACL contra los perfiles
→ se carga en el *triple store* → se construye el *dataset* de Q&A del cliente (pregunta en lenguaje
natural ↔ plantilla SPARQL verificada) con el esquema de `ontology.trig` → en consulta, la N-Shot Tool
recupera los k ejemplos más próximos y los inyecta como *few-shot* → el LLM emite SPARQL →
`cimsparql` la ejecuta → la respuesta se devuelve **con la consulta ejecutada y el subgrafo citado**.

**La propiedad que lo hace vendible en un sector regulado:** no es "un chatbot sobre la red". Es que
la respuesta **es trazable**: lleva adjunta la consulta SPARQL y los nodos CIM de los que sale. El
ingeniero verifica sin confiar.

**Dónde está el trabajo:** el *dataset* de Q&A con plantillas verificadas del cliente — ése es el
activo, y es el 70 % del esfuerzo. El *dataset* de Statnett **no es visible** en el directorio
auditado; asúmase que se construye desde cero.

⚠️ `Talk2PowerSystem` tiene push de mayo de 2026 y su `Roadmap.adoc` dice *"To be addressed"*. **Se
copia la arquitectura; no se depende del repo.**

### Receta 44 — El expediente de impacto de red que Singapur, Malasia y Corea ya exigen

**A quién:** promotor de centro de datos o su asesor en APAC. **Por qué ahora:** esas tres
jurisdicciones exigen **plan de almacenamiento en baterías y de gestión de *curtailment* junto con la
evaluación de impacto de red**. Es un entregable repetible por jurisdicción.

**Piezas:**

1. [`GMLC-TDC/HELICS`](https://github.com/GMLC-TDC/HELICS) (**BSD-3**) — el bus: acopla el simulador
   de transmisión con el de distribución y el del activo en un mismo experimento.
2. `pandapower` (**BSD-3**) o `powsybl` (Apache-2.0) — el estudio de red en régimen permanente.
3. `gridlab-d` (ya en la KB) — el lado de distribución, si el punto de conexión lo requiere.
4. [`sandialabs/snl-quest`](https://github.com/sandialabs/snl-quest) (**BSD-3**) y
   [`epri-dev/DER-VET`](https://github.com/epri-dev/DER-VET) (**BSD-3**) — dimensionado y **valoración**
   del BESS: el plan de almacenamiento que pide el regulador.
5. `epri-dev/OpenDER` (**BSD-3**) — comportamiento normativo del inversor (IEEE 1547-2018) si hay
   generación/almacenamiento propio en el punto de conexión.

**Cómo se cablea:** el perfil de carga del centro de datos (incluida su flexibilidad declarada) y el
modelo de red del punto de conexión se acoplan en `HELICS` → `pandapower`/`powsybl` resuelve los casos
de contingencia y los límites térmicos y de tensión → los escenarios donde se incumple el límite
definen el requisito de flexibilidad → `snl-quest`/`DER-VET` dimensionan y valoran el BESS que lo
cubre → `OpenDER` verifica que el inversor cumple la norma de conexión → el conjunto se redacta como
**evaluación de impacto + plan de BESS + plan de curtailment**.

**Por qué es buen negocio:** el mismo pipeline se reinstancia por jurisdicción cambiando norma de
conexión y mercado. Y en EMEA se reutiliza tal cual contra los **códigos de conexión actualizados**
que ENTSO-E pide legislar.

### Receta 45 — Control y layout de parque eólico: cuatro piezas MIT y una trampa de licencia

**A quién:** promotor u operador de parque eólico. **Lo que aporta de nuevo:** la KB sólo tenía este
frente por `floris` (NatLabRockies); el clúster de **DTU** cubre layout, red de colección y control.

**Piezas:**

1. [`DTUWindEnergy/WindGym`](https://github.com/DTUWindEnergy/WindGym) (**MIT**, push 2026-11-19) —
   entorno de **RL para control de parque**: la pieza viva del clúster.
2. [`DTUWindEnergy/TopFarm2`](https://github.com/DTUWindEnergy/TopFarm2) (**MIT**) — optimización de
   **layout**.
3. [`DTUWindEnergy/OptiWindNet`](https://github.com/DTUWindEnergy/OptiWindNet) (**MIT**) — optimización
   de la **red de colección** interna.
4. [`NatLabRockies/floris`](https://github.com/NatLabRockies/floris) (**BSD-3**, ya en la KB) — el
   modelo de estela **proponible**.
5. `NatLabRockies/OpenOA` (**BSD-3**, ya en la KB) — evaluación operacional contra producción real.

**Cómo se cablea:** `TopFarm2` optimiza posiciones con el modelo de estela → `OptiWindNet` traza la red
de colección sobre ese layout → `floris` evalúa estela y pérdidas del diseño → `WindGym` entrena la
política de control de planta (*wake steering*, *derating*) sobre el entorno → `OpenOA` cierra el
lazo midiendo el resultado contra SCADA real.

⚠️ **La trampa, y es la pieza que uno querría usar:**
[`PyWake`](https://github.com/DTUWindEnergy/PyWake) (85 ★, el modelo de estela más citado del clúster)
**no tiene archivo de licencia en `main`, `master` ni `develop`**. Para el modelo de estela, usar
`floris` (BSD-3). Y antes de descartar `PyWake` definitivamente, **mirar el GitLab de origen**
(`gitlab.windenergy.dtu.dk`): estos repos son espejos y el espejo pierde la licencia (ver T53).

### Receta 30 — Copiloto de estudios N-1 sobre el MCP del propio TSO (EMEA, Francia primero)

**Por qué ahora:** hasta este pase, todo copiloto de red de esta KB se apoyaba en motores envueltos
por terceros. `powsybl/pypowsybl-mcp` lo publica **el operador de la red** (RTE), lo que cambia el
argumento de venta: no se propone una integración inventada, se propone **adoptar la integración que
el TSO ya usa internamente** (arXiv 2607.14158).

**Piezas, todas verificadas en el duodécimo pase:**

| Rol | Pieza | Licencia |
|---|---|---|
| Capa de herramientas de red para el agente | [`powsybl/pypowsybl-mcp`](https://github.com/powsybl/pypowsybl-mcp) | **MPL-2.0** (RTE) |
| Motor de red y modelo | [`powsybl/powsybl-core`](https://github.com/powsybl/powsybl-core) + `pypowsybl` | MPL-2.0 |
| Diagramas unifilares para el expediente | [`powsybl/powsybl-diagram`](https://github.com/powsybl/powsybl-diagram) | MPL-2.0 |
| Entrada del modelo en formato de red europeo | Capa CGMES del séptimo pase (`sogno-platform/cimgen`, `haigutus/triplets`, `soptim/opencgmes`) | MPL-2.0 / permisivas |
| Sala de control / human-in-the-loop | [`opfab/operatorfabric-core`](https://github.com/opfab/operatorfabric-core) (LF Energy / RTE) | **MPL-2.0** |

**Cómo se conecta, y los tres detalles que deciden si funciona:**

1. **El servidor MCP es un servicio, no un subproceso.** El transporte es **streamable HTTP, no
   stdio**: el servidor PyPowsybl **debe estar ya corriendo** antes de que el cliente se conecte. Hay
   que desplegarlo con ciclo de vida propio (contenedor, *health check*, reinicio), no lanzarlo desde
   el cliente.
2. **Las sesiones viven en memoria y se pierden al reiniciar.** El diseño es correcto para privacidad
   —el modelo de red se queda en el servidor y al agente sólo van identificadores de sesión y
   resúmenes filtrados, no el volcado de la red al LLM— pero **obliga a poner persistencia propia
   encima** para cualquier estudio que dure más que el proceso. Esto es trabajo de proyecto, y hay
   que presupuestarlo.
3. **El agente encadena, no decide.** Flujo: cargar modelo CGMES → `load flow` → `security analysis`
   N-1 sobre la lista de contingencias → `sensitivity analysis` sobre las violaciones → generar
   diagrama → redactar el expediente. La aprobación del resultado es humana, en OperatorFabric. Esto
   es **T28** ("la IA asiste, no decide"), que es además el único encuadre que pasa un comité de
   operación.

**Frontera de licencia:** toda la receta es **MPL-2.0** (powsybl, CGMES y OperatorFabric), es decir, un solo régimen de licencia de principio a fin — coincide con la nota del tercer pase de que MPL-2.0 es la licencia por defecto del sector eléctrico europeo. MPL-2.0 es copyleft **por archivo**. Se puede enlazar desde código
propietario sin contaminarlo; lo que se publica son los ficheros **de powsybl** que se modifiquen. En
la práctica: no tocar los fuentes del servidor, construir las herramientas propias como ficheros
nuevos del proyecto.

**Lo que hay que decir en la propuesta y no omitir:** `pypowsybl-mcp` tiene **7 ★ y 2 forks**, y PRs
abiertos de migración al SDK Python de MCP v2. Es un cimiento **institucional pero joven**: la oferta
honesta incluye contribuir aguas arriba, y el riesgo de versión es real.

**Entregable:** servicio MCP desplegado + conjunto de herramientas propias del cliente + expediente
N-1 reproducible con diagramas + integración en sala de control. **Primer hito verificable:** un
estudio N-1 que un ingeniero firme sin rehacerlo a mano.

---

### Receta 31 — Plataforma de analítica del NEM australiano con la frontera de licencia en el diagrama (APAC, Australia)

**Por qué esta receta es distinta de las demás:** no la organiza la función, la organiza **la
licencia**. El stack australiano que apareció en el duodécimo pase es **GPL-3.0 en la capa de datos y
permisivo en la capa de modelo** (T32), y como no hay producto del NEM que esquive `NEMOSIS`, la
frontera de copyleft **es** la arquitectura. Dibujarla al final es rehacer el proyecto.

**Arquitectura en dos lados de una frontera explícita:**

**Lado GPL — servicio de datos aislado** (contenedor propio, sin enlazado con lo propietario, sólo
interfaz de datos: REST/Parquet/tabla):

| Pieza | Licencia | Rol |
|---|---|---|
| [`UNSW-CEEM/NEMOSIS`](https://github.com/UNSW-CEEM/NEMOSIS) (113 ★) | GPL-3.0-or-later | Ingesta de datos históricos publicados por AEMO |
| [`UNSW-CEEM/NEMSEER`](https://github.com/UNSW-CEEM/NEMSEER) | GPL-3.0 | Pronósticos de AEMO (pre-dispatch, PASA) |
| [`Open-ISP/isp-workbook-parser`](https://github.com/Open-ISP/isp-workbook-parser) | GPL-3.0 | Supuestos del **IASR** desde los Excel de AEMO |
| [`Open-ISP/isp-trace-parser`](https://github.com/Open-ISP/isp-trace-parser) | GPL-3.0 | Series de demanda, solar y viento |
| [`Open-ISP/ISPyPSA`](https://github.com/Open-ISP/ISPyPSA) (31 ★) | GPL-3.0 | Expansión de capacidad con metodología **ISP de AEMO** |

**Lado permisivo — motor analítico del cliente** (aquí sí se embebe y se puede cerrar):

| Pieza | Licencia | Rol |
|---|---|---|
| [`UNSW-CEEM/nempy`](https://github.com/UNSW-CEEM/nempy) (71 ★) | **BSD-3** | Simula el **procedimiento de despacho** real del NEM |
| [`UNSW-CEEM/NEMED`](https://github.com/UNSW-CEEM/NEMED) | **BSD-3** | Emisiones del NEM |
| [`UNSW-CEEM/DER_disturbance_analysis`](https://github.com/UNSW-CEEM/DER_disturbance_analysis) | **MIT** | Respuesta de PV y DER a perturbaciones del sistema |
| [`pypsa/pypsa`](https://github.com/PyPSA/PyPSA) | MIT | Motor bajo `ISPyPSA`; usable directo del lado permisivo |

**Cómo se cablea:**

1. El servicio GPL expone **tablas versionadas** (Parquet en objeto + catálogo), no una librería. El
   contrato es el esquema de datos.
2. El motor propietario lee esas tablas y embebe `nempy` para contrafactuales de despacho y `NEMED`
   para la cuenta de emisiones. **Nada del lado propietario importa `NEMOSIS`.**
3. Lo que el cliente compra es el **motor** y el **modelo de decisión**; lo que recibe como open source
   es el servicio de datos, y conviene decirlo así: reduce el *lock-in* percibido y es verdad.
4. Para expansión de capacidad, `ISPyPSA` corre **dentro del lado GPL** como trabajo por lotes que
   emite resultados, o se reconstruye sobre `PyPSA` (MIT) directamente si el entregable tiene que ser
   cerrado. **Es la decisión de diseño más costosa de la receta** y hay que tomarla en la primera
   semana, no en la décima.

**Trampas verificadas en este pase:**

- **`NEMOSIS` aparece como `NOASSERTION` en la API de GitHub y es GPL-3.0-or-later.** Un verificador
  automático lo clasificaría como "sin licencia" y lo descartaría — perdiendo la capa de ingesta de
  toda la región (T31).
- **`TDA_Python`** (diseño y análisis de tarifas, 8 ★) **no tiene licencia**: bloqueado, aunque sea
  justo lo que un proyecto de tarifas querría. No incluirlo.
- **`nem-bidding-dashboard`** (2023) y **`market-control-room`** (2022) son permisivos pero
  **inactivos**: valen como referencia de UI, no como dependencia.
- **AEMO no publica su propio modelo.** `Open-ISP` es una reimplementación de su metodología por un
  tercero. En la propuesta eso se dice: es trazable al ISP, **no es el ISP**.

**Entregable:** servicio de datos del NEM (GPL, aislado) + motor de despacho y emisiones propietario
+ frontera de licencia documentada y revisada por legal **antes** del desarrollo. **Primer hito:** un
contrafactual de despacho reproducible contra datos reales de AEMO, con el diagrama de licencias
firmado.

### Receta 46 — Agente de flexibilidad doméstica de punta a punta, todo permisivo y sin nube (EMEA primero)

**Problema que resuelve.** El cliente —una distribuidora, un *retailer* de energía o un agregador—
quiere un agente que lea el consumo real de una vivienda o un edificio, entienda qué hay conectado y
responda a señales de flexibilidad del operador. Hasta este pase esta KB podía montar la mitad de
arriba (señal, optimización, simulación) pero **no la mitad de abajo**: la lectura del medidor y del
inversor. El pase 13 cierra esa mitad, y la cierra con piezas **permisivas y de origen EMEA**.

**La cadena completa, pieza por pieza, toda verificada el 2026-11-20:**

| Capa | Pieza | Licencia | Qué aporta |
|------|-------|----------|------------|
| **Medidor** | [`pwitab/iec62056-21`](https://github.com/pwitab/iec62056-21) | **BSD-3-Clause** | Lectura local IEC 62056-21 en Python |
| **Medidor (edge/firmware)** | [`lvzon/dsmr-p1-parser`](https://github.com/lvzon/dsmr-p1-parser) | **Apache-2.0** | Parser P1 en C para microcontrolador o gateway |
| **Normalización** | [`Apollon77/smartmeter-obis`](https://github.com/Apollon77/smartmeter-obis) | **MIT** | Traduce OBIS de varios fabricantes a un esquema único |
| **Inversor / DER** | [`volkszaehler/mbmd`](https://github.com/volkszaehler/mbmd) + [`sunspec/pysunspec2`](https://github.com/sunspec/pysunspec2) | **BSD-3** / **Apache-2.0** | Adquisición Modbus como servicio + cliente SunSpec oficial |
| **Modelo de datos** | [`sunspec/models`](https://github.com/sunspec/models) | **Apache-2.0** | Diccionario normativo de DER: semántica, no registros crudos |
| **Semántica del sitio** | [`NeverBlink-OSS/saref-linkml`](https://github.com/NeverBlink-OSS/saref-linkml) | **BSD-3-Clause** | SAREF en LinkML: esquemas generados, no OWL a mano |
| **Gemelo / simulación** | [`JBjoernskov/Twin4Build`](https://github.com/JBjoernskov/Twin4Build) | **MIT** | Simula el edificio sobre el **mismo** modelo semántico |
| **Señal de flexibilidad** | [`OpenLEADR/openleadr-rs`](https://github.com/OpenLEADR/openleadr-rs) (VTN/VEN) + [`ElaadNL/openadr3-client`](https://github.com/ElaadNL/openadr3-client) (Python) | **Apache-2.0 OR MIT** / **Apache-2.0** | **OpenADR 3.0** real — ver la nota de licencia abajo |
| **Actuación EV / carga** | `evcc` (MIT), `EVerest` (Apache-2.0) | — | Ya catalogados en esta KB |
| **Optimización / RL** | `CityLearn` (MIT), `sinergym` (MIT) | — | Ya catalogados: entrenar y evaluar antes de tocar la casa |

**Cómo se cablea, y el orden importa:**

1. **`mbmd` y el lector de medidor publican a un *broker*** (MQTT). Son servicios con ciclo de vida
   propio, no librerías dentro del agente: si el agente cae, la telemetría sigue.
2. **`smartmeter-obis` normaliza** antes de persistir. Normalizar **en la entrada**, no en consulta:
   si el esquema OBIS entra crudo, cada modelo posterior hereda el fabricante.
3. **El esquema generado desde `saref-linkml` es el contrato** entre telemetría y agente. El agente
   razona sobre conceptos SAREF, no sobre `modbus/40072`. Es lo que hace que añadir un fabricante sea
   un conector nuevo y no un cambio en el agente.
4. **`Twin4Build` simula sobre ese mismo modelo semántico.** Es la propiedad que lo hace elegible:
   el gemelo y el agente comparten vocabulario, así que lo aprendido en simulación se transfiere sin
   re-mapeo.
5. **`openleadr-rs` como VEN recibe la señal del operador** (OpenADR 3.0). Si el equipo es Python,
   `ElaadNL/openadr3-client` —mismo origen, misma versión del protocolo.
6. **La actuación va por `evcc`/`EVerest`**, y **detrás de un confirmador humano o de un envolvente
   de seguridad explícito**. Es la regla que el `automotive-kb` dejó probada y que aquí aplica igual:
   el texto del razonamiento del modelo **nunca** llega al actuador; sólo llega un comando validado.

**La nota de licencia, que en este pase es el hallazgo y no una nota al pie:** durante dos pases esta
KB dijo que `openleadr-rs` no tenía licencia y que **OpenADR 3.0 no tenía implementación abierta
licenciada**, y recomendó bajar a 2.0b o reimplementar. **Era falso** (T45 derogada, ver T46):
`Cargo.toml` declara `license = "Apache-2.0 OR MIT"` y `LICENSE-MIT`/`LICENSE-APACHE` devuelven 200.
**Esta receta no existía porque un dato de licencia equivocado la hacía parecer imposible.**

**La trampa que hay que esquivar al dibujar el diagrama, y es específica de esta capa:** si se eligen
las piezas por estrellas, **el entregable se rompe**. `UtilitechAS/amsreader-firmware` (471 ★) es la
opción aparentemente obvia para el firmware del lector y es **Fair Source License 0.9 con tope de
5 usuarios**; `binsentsu/home-assistant-solaredge-modbus` (420 ★) **no tiene licencia**;
`bolagnaise/PowerSync` (96 ★) es **PolyForm Noncommercial**, que prohíbe exactamente el uso que es un
encargo. Los sustitutos limpios tienen **menos** estrellas. **En esta capa el filtro de licencia va
antes del filtro de popularidad**, y se corre abriendo el archivo repo por repo.

**Dimensionado.** 4-6 semanas para una instalación piloto instrumentada de punta a punta con un
fabricante de medidor y uno de inversor (el 70 % del esfuerzo es conectores y normalización, no IA).
10-14 semanas para multi-fabricante con gemelo calibrado y VEN de OpenADR 3.0 certificado contra el
VTN del operador. **Primer hito que conviene fijar:** una semana de telemetría continua normalizada
a esquema SAREF **antes** de proponer cualquier modelo — si la telemetría no es estable, el agente no
es el problema.

**Regiones donde aplica, y por qué en este orden.** **EMEA primero**: 9 de las 13 piezas nuevas son
de origen EMEA y el mandato de medidor inteligente más el acceso local a datos del hogar son políticas
europeas, así que hay base instalada y argumento regulatorio. **North America**: aplica igual, con
`volttron-openadr-ven` (Apache-2.0, PNNL) como VEN si el cliente ya tiene VOLTTRON, y con OpenADR
como protocolo de referencia de la región. **LATAM**: viable en Brasil **si** la consulta del MME
sobre medidor inteligente se convierte en norma — hoy es consulta, no obligación. **APAC**: en Japón
hay que contar con la fragmentación a dos frecuencias; en India el trabajo previo es de
instrumentación y datos, no de modelo.

## Recetas del decimocuarto pase (2026-11-21)

### Receta 47 — Expediente auditable de IA en operación de red, contra la guía de NERC y el plazo CIP de diciembre de 2026

**Para quién:** utility o ISO/RTO de **North America** que ya tiene (o quiere) IA en el lazo de
decisión y necesita **demostrarlo ante el regulador**. Es la receta que la guía de NERC vuelve
vendible: si la IA debe ser **apoyo a la decisión y no controlador autónomo**, entonces el entregable
no es el modelo — **es la prueba de que el humano decidió y de que la máquina sólo recomendó.**

**Restricción de diseño, no negociable y ahora respaldada por la guía:** el texto de razonamiento
del LLM **nunca** llega al actuador. El agente escribe en el **registro de decisiones**; el operador
escribe en el sistema.

| Capa | Pieza | Licencia | Papel concreto |
|------|-------|----------|----------------|
| Política de cumplimiento ejecutable | [`ynotbhatc/rego_policy_libraries`](https://github.com/ynotbhatc/rego_policy_libraries) | **Apache-2.0** | Reglas CIP como **políticas OPA Rego v1** evaluables en CI. Es lo único *ejecutable* del ecosistema CIP abierto |
| Registro de decisiones | **patrón** de [`mizcausevic-dev/grid-decision-record-audit-stream`](https://github.com/mizcausevic-dev/grid-decision-record-audit-stream) | MIT | Eventos de decisión **encadenados por hash**: qué recomendó el agente, con qué datos, quién aprobó. ⚠️ **construir el patrón, no depender del repo** (0 ★, un autor) |
| Cuantificación de confianza | [`gridfm/gridfm-trustlayer`](https://github.com/gridfm/gridfm-trustlayer) | **Apache-2.0** | Incertidumbre de la predicción. **Sin esto no hay apoyo a la decisión**: una recomendación sin intervalo no es decidible por un operador |
| Plantillas de evidencia | [`mizcausevic-dev/nerc-cip-readiness-evidence-bundle`](https://github.com/mizcausevic-dev/nerc-cip-readiness-evidence-bundle) + [`gridsafetechnology-tech/nerc-cip-checklists`](https://github.com/gridsafetechnology-tech/nerc-cip-checklists) | MIT | Estructura CIP-002→CIP-014 y checklists YAML como **punto de partida documental** |
| Modelo de red | `gridfm-graphkit` + `gridfm-datakit` | **Apache-2.0** | ⚠️ **hay que entrenarlo**: no existe checkpoint publicado (verificado dos veces). Presupuestar el entrenamiento, no la descarga |

**Cómo se conecta, en orden:**

1. El modelo de red produce una recomendación **con intervalo de confianza** (`trustlayer`). Una
   recomendación sin intervalo no entra en el flujo.
2. La recomendación se evalúa contra las **políticas Rego**: si viola una regla CIP, **no se muestra
   como accionable**, se muestra como bloqueada y con la regla que la bloquea.
3. Todo lo anterior —entrada, recomendación, intervalo, veredicto de política, identidad del
   aprobador— se escribe en el **registro encadenado por hash**.
4. El operador aprueba o rechaza **en el sistema de control, fuera del agente**.
5. El expediente para el regulador **se genera del registro**, no se redacta a mano.

**Por qué se vende:** el cliente no compra un modelo, compra **la capacidad de aprobar una inversión
en IA ante su regulador tarifario** — que es, literalmente, lo que Morningstar DBRS describe como el
problema nuevo de las autoridades regulatorias (deben evaluar la inversión en IA, no sólo revisar el
capex). El entregable es el expediente.

⚠️ **Lo que NO se promete:** ninguna de estas piezas pasa de 23 ★. Esta receta **no es una
integración de productos maduros**, es **trabajo de ingeniería sobre plantillas**. Cotizar en
consecuencia y decirlo en el SOW.

### Receta 48 — Tubería de distribución LATAM: del dato del regulador al modelo ejecutable, todo permisivo

**Para quién:** distribuidora o regulador de **Brasil** (y, con el conector cambiado, el resto de
LATAM). Es la primera receta de esta KB **enteramente construida con repos de origen LATAM**, y
responde a la pregunta que abre cualquier *engagement* en la región: *"¿de dónde sale el modelo de
red?"*

| Capa | Pieza | Licencia | Papel concreto |
|------|-------|----------|----------------|
| Acceso al dato del regulador | [`Mcp-Brasil/mcp-brasil`](https://github.com/Mcp-Brasil/mcp-brasil) | **MIT** (⚠️ el dato, aparte) | Feature `aneel`: **4 tools** sobre el CKAN de ANEEL (SIGA, generación distribuida, tarifas, banderas). Expone el regulador **como herramientas de agente**, sin escribir el conector |
| Modelo de red ejecutable | [`eniocc/bdgd-tools`](https://github.com/eniocc/bdgd-tools) | **MIT** (byte-read) | **Convierte la BDGD de ANEEL en elementos OpenDSS.** Es la pieza que no hay que escribir: el salto del dato geográfico regulatorio al simulador |
| Simulación de distribución | `dss-extensions/OpenDSSDirect.py` | BSD-3 (ya en la KB) | Estudios de alimentador sobre el modelo convertido |
| Señal operativa | **patrón** de [`nightcrowsgui5-netizen/radar-curtailment-sin`](https://github.com/nightcrowsgui5-netizen/radar-curtailment-sin) | MIT | Cuantifica **curtailment por *constrained-off*** desde datos abiertos del ONS: el indicador que convierte el estudio en un caso de negocio |
| Consulta normativa | [`GuilhermeBarros12/rag_aneel`](https://github.com/GuilhermeBarros12/rag_aneel) | MIT | RAG sobre normativa de ANEEL, para que el agente **cite la regla** en lugar de parafrasearla |

**Cómo se conecta:**

1. `mcp-brasil` da al agente las series y los registros de ANEEL **como tools**, no como scraping.
2. `bdgd-tools` convierte la BDGD del alimentador en cuestión a **OpenDSS**.
3. `OpenDSSDirect.py` corre los escenarios; el agente propone, **no despacha**.
4. El indicador de *curtailment* sobre datos del ONS cuantifica **la pérdida que el proyecto evita**
   — el número que firma el cliente.
5. `rag_aneel` acompaña cada recomendación con **la norma que la respalda**.

**Los tres avisos que hacen esta receta honesta:**

- ⚠️ **`bdgd-tools` no tiene push desde 2024-08-16.** Con 9 forks y 16 issues sobre 10 ★ tiene uso
  real, pero **se adopta como punto de partida de un fork**, con mantenimiento presupuestado, no como
  dependencia viva.
- ⚠️ **`mcp-brasil` separa licencia de código y de dato.** MIT cubre el código; `SOURCES.md` dice que
  `aneel` es *"open data; atribuição"* → **utilizable comercialmente con atribución**, pero hay que
  leer `ACCEPTABLE_USE.md` antes de uso decisorio. **Un conector permisivo no licencia el dato que
  descarga.**
- ⚠️ Las piezas de indicador y RAG tienen **0-3 ★**: se toman como **patrón de referencia**, no como
  componente soportado.

**Por qué importa estratégicamente:** el pase 13 definió el hueco de Globant en LATAM como
*"distribución / capa agéntica / dossier"*. Esta receta muestra que **la capa de abajo ya existe y es
permisiva**, y por tanto **el hueco es exactamente lo que va encima**: optimización, pronóstico
operativo y orquestación agéntica. Un proyecto LATAM **no empieza construyendo conectores**; empieza
donde el valor está sin capturar.

---

## Recetas del decimoquinto pase (2026-11-21)

### Receta 49 — Copiloto de modelo de red con compuerta de validación SHACL (EMEA, y es la forma más limpia de cumplir la restricción de arquitectura)

**El problema del cliente.** Un TSO o DSO europeo quiere automatizar la preparación y revisión de
modelos de red, pero no puede dejar que un LLM escriba en el modelo del sistema. La restricción
—apoyo a la decisión, nunca control— parece incompatible con automatizar de verdad.

**La idea.** No hace falta confiar en el agente si **el esquema del propio sector puede rechazarlo**.
CGMES viene con **SHACL**, que es validación declarativa: el agente propone un modelo candidato y
**SHACL lo acepta o lo rechaza antes de que nada llegue al sistema**. El humano firma sobre un
candidato ya validado por la norma, no sobre texto de un LLM.

**Las piezas, todas permisivas y todas de origen europeo:**

| Capa | Pieza | Licencia |
|------|-------|----------|
| Lectura/escritura del modelo | [`sogno-platform/cimpy`](https://github.com/sogno-platform/cimpy) (Python) o [`cim4j`](https://github.com/sogno-platform/cim4j) (Java) | Apache-2.0 |
| Esquema consultable | [`RWTH-IAEW/cimpyorm`](https://github.com/RWTH-IAEW/cimpyorm) | BSD-3-Clause |
| **Compuerta de validación** | [`SOPTIM/OpenCGMES`](https://github.com/SOPTIM/OpenCGMES) — RDFS + **SHACL** + CIMXML | Apache-2.0 |
| Cálculo eléctrico | [`PyPSA/PyPSA`](https://github.com/PyPSA/PyPSA) o [`powsybl/powsybl-core`](https://github.com/powsybl/powsybl-core) | MIT / MPL-2.0 |
| Caso de prueba | [`entsoe/ReliCapGrid`](https://github.com/entsoe/ReliCapGrid) — modelos de test en CGMES, de ENTSO-E | ver nota de licencia en la KB |

**El cableado, y el orden importa:**

1. `cimpy` carga el CGMES del cliente; `cimpyorm` lo expone como esquema consultable.
2. El agente **sólo lee** y **propone un delta** —nunca escribe en el modelo vivo.
3. **`OpenCGMES` valida el delta con SHACL.** Si falla, el delta vuelve al agente con el error de la
   norma como realimentación. Esto es un bucle **cerrado por el esquema**, no por el LLM.
4. Un delta validado va a `PyPSA`/`powsybl` para el cálculo eléctrico.
5. El humano firma el candidato validado. **El texto de razonamiento del agente nunca llega al
   modelo** — sólo el delta que SHACL aprobó.

**Por qué se vende.** Responde la objeción de fiabilidad con un mecanismo, no con una promesa: *"el
agente no puede introducir un modelo inválido, porque lo valida la norma del sector antes que
usted"*. Y toda la cadena es permisiva y europea, con lo que la pregunta de soberanía queda
respondida en el mismo diagrama.

---

### Receta 50 — Flexibilidad en colocation: el segmento que ENTSO-E describió y nadie atiende (EMEA)

**El hallazgo que la origina.** ENTSO-E (8-may-2026) dice que los centros de datos **hiperescala**
están en posición de prestar servicios de flexibilidad, mientras los de **colocation** están
**limitados por el control del inquilino**. Ese límite **no es físico**: el hierro es el mismo. Es
que el operador del edificio **no controla las cargas** y los inquilinos **no tienen incentivo ni
interfaz** para ceder flexibilidad. Es un problema de **contrato + coordinación + medición**, es
decir, de software.

**La idea.** Construir la capa de coordinación operador ↔ inquilino que convierte un colocation en
un recurso de flexibilidad agregable: medir por inquilino, pedir desplazamiento de carga, liquidar
el incentivo, y exponer el agregado al mercado.

**Las piezas:**

| Capa | Pieza | Licencia |
|------|-------|----------|
| Medición por inquilino | [`volkszaehler/mbmd`](https://github.com/volkszaehler/mbmd) (Modbus) + [`sunspec/models`](https://github.com/sunspec/models) | BSD-3 / Apache-2.0 |
| Señal de demanda | [`openadr3-client`](https://github.com/ElaadNL/openadr3-client) u [`openleadr-rs`](https://github.com/OpenLEADR/openleadr-rs) (OpenADR 3.0) | Apache-2.0 / MIT-o-Apache |
| Esquema del dato | SAREF vía [`Twin4Build`](https://github.com/JBjoernskov/Twin4Build) / `saref-linkml` | MIT / BSD-3 |
| Mecanismo de incentivo | [`TU-Delft-AI-Energy-Lab/MARL-iDR`](https://github.com/TU-Delft-AI-Energy-Lab/MARL-iDR-Multi-Agent-Reinforcement-Learning-for-Incentive-based-Residential-Demand-Response) — RL multiagente de DR **basada en incentivos**: el esquema, no el código | MIT |
| Desplazamiento de carga batch | patrón de [arXiv 2609.38020](https://arxiv.org/pdf/2609.38020) (*batch workload temporal shifting*) ⚠️ **id sin verificar** (arxiv.org rechazado por el proxy) | — (no es software: patrón de un paper) |
| Oferta al mercado | [`phasenexa/nexa-bidkit`](https://github.com/phasenexa/nexa-bidkit) (day-ahead / intradiario europeo) | MIT |
| Simulación previa | [`dos-group/vessim`](https://github.com/dos-group/vessim) — simula sistemas energéticos de centro de datos | MIT |

**El cableado.** `mbmd` da consumo por inquilino sobre SAREF → `vessim` simula cuánta flexibilidad
existe realmente antes de prometer nada → OpenADR 3.0 transporta la señal al inquilino → el esquema
de incentivos de `MARL-iDR` fija el pago → `nexa-bidkit` oferta el agregado. **El agente propone el
plan de desplazamiento; el despacho real lo ejecuta el sistema del inquilino.** La frontera se
dibuja en el contrato antes que en el código.

**Por qué este encargo existe.** El propio operador de transmisión europeo publicó que este segmento
**no puede** prestar flexibilidad por una causa nombrada. Llegar con la causa resuelta es la
propuesta.

---

### Receta 51 — Expediente NERC CIP con herramientas de un laboratorio nacional (NA) — extiende la receta 47

**Lo que cambia respecto a la 47.** La receta 47 (pase 14) definió el expediente auditable pero **no
tenía ninguna pieza permisiva de origen norteamericano**. Este pase la encuentra: el **Idaho National
Laboratory** publica en **MIT** sus herramientas de *Cyber-Informed Engineering*, que es precisamente
el marco con el que se argumenta ciberseguridad de OT ante el regulador.

| Capa | Pieza | Licencia |
|------|-------|----------|
| Análisis CIE de microrred | [`idaholab/CIEMAT`](https://github.com/idaholab/CIEMAT) | MIT |
| Análisis CIE de baterías | [`idaholab/CIEBAT`](https://github.com/idaholab/CIEBAT) | MIT |
| Dato público federal, para agente | [`maxoliverbr/eia-api-ts`](https://github.com/maxoliverbr/eia-api-ts) — wrapper de EIA API v2 **para uso agéntico** | MIT |
| Automatización de estudio | [`mzy2240/ESA`](https://github.com/mzy2240/ESA) (PowerWorld desde Python) | Apache-2.0 |
| Registro de decisiones | patrón de cadena por hash (receta 47) | — (no es software: patrón propio) |

**El gancho normativo, con su advertencia.** Dos afirmaciones concurrentes de fuente secundaria,
⚠️ **sin verificar contra documento primario de NERC** (open item 15-R1): (1) **NERC CIP asume un
sistema de control operado por humanos y no aborda agentes autónomos**; (2) **una herramienta de IA
que toca un BES Cyber System categorizado hereda las obligaciones de ese sistema**.

Si (2) se sostiene, el encargo se formula solo: la pregunta del cliente deja de ser *"¿puedo usar
IA?"* y pasa a ser *"¿qué obligaciones hereda lo que acabo de conectar?"* — una pregunta de **alcance
y evidencia**, que es exactamente el entregable. **Verificar (1) y (2) antes de ponerlas en una
propuesta.**

**La frontera, no negociable y ahora triplemente respaldada:** los agentes **no entran en la zona de
control** —SCADA, EMS, control de ADMS, despacho DERMS, automatización de subestación, PLC—: sin
herramienta, sin credencial, **sin ruta de red**; sólo lectura por defecto y rutas de revocación.

---

### Receta 52 — Agente de planificación de red para APAC, deliberadamente sin tiempo real

**El dato que la dicta.** **23% de los operadores de red de Asia Oriental usa IA en operación en
tiempo real; 54% en planificación del desarrollo de red**, y la IEA atribuye la diferencia a
**fiabilidad** (abril 2026; ⚠️ por snippet). El 23% no es inmadurez del cliente: **es su política de
riesgo**. La receta renuncia al tiempo real **a propósito** y lo dice en la primera página de la
propuesta.

**Y la segunda restricción, también de la IEA:** la **falta de interconexiones transfronterizas** en
Asia Oriental hace que el valor sea **intra-país**, y los modelos **no transfieren entre países**
(generaliza el hallazgo de las dos frecuencias de Japón de los pases 13–14). Por tanto: **un
despliegue por país, nunca una plataforma regional**. Quien ofrezca "una plataforma para APAC" está
ofreciendo algo que no funciona.

**Las piezas:**

| Capa | Pieza | Licencia |
|------|-------|----------|
| Modelado del sistema | [`PyPSA/PyPSA`](https://github.com/PyPSA/PyPSA) | MIT |
| Red de distribución | [`dss-extensions/OpenDSSDirect.py`](https://github.com/dss-extensions/OpenDSSDirect.py) / [`.jl`](https://github.com/dss-extensions/OpenDSSDirect.jl) | MIT |
| Agente de estudios | [`Power-Agent/PowerMCP`](https://github.com/Power-Agent/PowerMCP) + [`PowerSkills`](https://github.com/Power-Agent/PowerSkills) | MIT |
| Marco de madurez | [arXiv 2607.28822](https://arxiv.org/pdf/2607.28822) — brechas de capacidad de IA agéntica en sistemas de potencia. ⚠️ **id sin verificar** (arxiv.org rechazado por el proxy) | — (no es software: marco de un paper) |
| VPP (origen APAC) | [`ruikelyu/Real-time-operation-strategy-of-virtual-power-plants`](https://github.com/ruikelyu/Real-time-operation-strategy-of-virtual-power-plants) | MIT |
| Precio spot de China | [`ronaldowzy/price_forecast`](https://github.com/ronaldowzy/price_forecast) | MIT |
| Solar | [`renewables-ninja/gsee`](https://github.com/renewables-ninja/gsee) + [`pvlib/pvlib-python`](https://github.com/pvlib/pvlib-python) | BSD-3 |

**El cableado.** El agente opera **sobre el modelo, no sobre la red**: toma el caso de planificación,
ejecuta estudios con `PowerMCP` sobre `PyPSA`/OpenDSS, y entrega **escenarios comparados con su
trazabilidad**. Ninguna credencial del agente alcanza un sistema de operación — lo que además
encaja con la *AI Basic Act* coreana (en vigor **22-ene-2026**), que obliga a **notificar uso de IA
de alto impacto y etiquetar salidas generativas**: un entregable de planificación con trazabilidad
y etiquetado es **más fácil de declarar** que un sistema que toca el despacho.

**La frase de apertura de la propuesta:** *"no le vamos a proponer IA en tiempo real, por la misma
razón por la que el 77% de los operadores de su región no la usa."*

## Recetas del pase 16 (2026-11-24)

Contexto que cambia estas cuatro recetas respecto de las anteriores: la **restricción de arquitectura
de esta KB dejó de ser una tesis propia**. Está en un **borrador de norma del NIST** (comportamiento
determinista, explicabilidad, degradación elegante, *fail-safe*) y está **embarcada en el producto de
un operador de sistema nacional** (el servidor MCP del ONS brasileño). Eso permite, por primera vez,
proponer la compuerta **citando a quien ya la construyó** en vez de argumentándola.

### Receta 53 — Compuerta de contratos de datos sobre el portal de un regulador u operador (replica lo que el ONS ya publicó)

**Es la receta 49 (compuerta de validación) con el precedente dentro.** En el pase 15 esta KB la
propuso como diseño propio con SHACL. El ONS la embarcó con **ODCS + DuckDB** y la publicó
**Apache-2.0**. Ahora se vende mostrando el repo.

**Piezas (todas verificadas vivas el 2026-11-24, licencias leídas byte a byte):**

| Pieza | Licencia | Rol |
|-------|----------|-----|
| [ONSBR/TIAGO-Dados-Abertos](https://github.com/ONSBR/TIAGO-Dados-Abertos) | **Apache-2.0** (11.357 B) | **El servidor, reutilizable tal cual.** MCP + enrutado + validación + ejecución |
| [bitol-io/open-data-contract-standard](https://github.com/bitol-io/open-data-contract-standard) | **Apache-2.0** (11.356 B) | **ODCS**: el formato del contrato. Declara schema, unidades, **aditividad por columna** y agregaciones válidas |
| DuckDB | MIT | Motor de ejecución analítica embebido |
| Cliente MCP (Claude, o cualquier host MCP) | — | Donde corre el modelo. **Nunca en el servidor** |

**Cómo se cablea, y por qué cada paso existe.** El modelo del cliente recibe **el catálogo y los
contratos**, no los datos. Escribe SQL contra un schema **declarado**, no imaginado. El servidor
valida ese SQL contra el contrato antes de ejecutarlo, ejecuta en DuckDB, y devuelve el dato **con su
unidad y su fuente probadas por el contrato**. Si el contrato no sostiene una afirmación, el servidor
**marca el campo como desconocido en vez de deducirlo**.

**Los cinco modos de fallo que el contrato elimina** (del README del ONS, citables ante cliente):
elegir el dataset equivocado entre recortes de distinta granularidad —«la consulta corre, devuelve un
número plausible, y responde otra pregunta»—; escribir SQL contra un schema inventado; **errar la
unidad (`MWmed` no es `MWh`, y la diferencia no aparece en el resultado)**; **agregar lo que no se
agrega** (sumar una columna que ya es promedio duplica el valor sin arrojar ningún error); y perder
la procedencia.

**Qué es lo facturable.** El servidor es Apache-2.0: **no se factura construirlo**. Se factura
**escribir los contratos ODCS del dominio del cliente**, que es modelado semántico y consultoría de
dominio, y es exactamente el trabajo que no se puede copiar de un repo. Portales objetivo
inmediatos: **ANEEL** (sobre `tarifas-energia-api`, receta 48), **CAMMESA**, **CEN de Chile**,
**EIA** (donde ya hay `eia-api-ts` MIT y `cyanheads/eia-energy-mcp-server` Apache-2.0), **ENTSO-E**
(donde ya existe la capa CIM/CGMES de los pases 13-15).

**Por qué pasa el filtro de arquitectura.** Es la forma más limpia que esta KB conoce de cumplirlo:
el agente **no toca nada operativo**, consulta datos publicados; la determinación la da el contrato,
no el modelo; y **ningún LLM corre en el servidor**, así que el despliegue no arrastra una decisión
de soberanía de modelo — argumento directo en EMEA y en APAC.

⚠️ **Límite declarado.** TIAGO es un servidor de **consulta de datos abiertos**, no de operación: su
alcance es el portal público, no el SIN ni el despacho. Proponer el **patrón** y la **autoría
institucional**, no un alcance operativo que el repo no tiene.

### Receta 54 — Expediente de calificación de centro de datos ≥ 500 kW para el esquema delegado de la UE

**Tiene umbral, criterios y un reglamento delegado en curso: hay contraparte que paga y hay fecha.**
El **21-sep-2026** la Comisión propuso, dentro del *Data Centre Energy Efficiency Package*, un
**reglamento delegado** con un **esquema común de calificación** para centros de datos de **potencia
TI instalada ≥ 500 kW**, más consulta sobre **estándares mínimos de rendimiento**. Califica
eficiencia energética, **eficiencia hídrica**, uso de renovables, **reutilización de calor residual**
y **flexibilidad**.

**Dónde está la ventaja de esta KB: dos de los cinco criterios son stack que ya tiene inventariado.**

| Criterio del esquema | Piezas proponibles | Licencia |
|----------------------|--------------------|----------|
| **Flexibilidad** | Stack de flexibilidad y DER de las recetas 46 y 50; [`eclipse-volttron/volttron-core`](https://github.com/eclipse-volttron/volttron-core) + [`volttron-openadr-ven`](https://github.com/eclipse-volttron/volttron-openadr-ven) | Apache-2.0 |
| **Reutilización de calor residual** | Stack de calor de distrito del décimo pase: `DHNx`, `topotherm`, `tespy` | MIT |
| Eficiencia energética (medición y verificación) | Capa M&V y de medición de los pases 4 y 13 | MIT / permisivas |
| Modelado del edificio/instalación | [`LBNL-ETA/EnergyPlus-MCP`](https://github.com/LBNL-ETA/EnergyPlus-MCP) + [`NatLabRockies/OpenStudio`](https://github.com/NatLabRockies/OpenStudio) | ⚠️ ver nota |
| Compuerta de evidencia | Receta 53 (contratos ODCS sobre los datos de medición) | Apache-2.0 |

**El gancho comercial preciso:** el esquema convierte **flexibilidad y calor residual en atributos
calificados y declarables**, no en buenas intenciones. Eso los vuelve **trabajo de evidencia
auditable**, que es un entregable con fecha. Y conecta con el **acuerdo tripartito modelo** de la
hoja de ruta (COM(2026) 501): la UE reconoce que integrar un centro de datos en la red es un problema
**contractual y de coordinación** — el mismo diagnóstico que ENTSO-E hizo del *colocation* en la
receta 50, ahora con respaldo de la Comisión. **La receta 50 y esta se venden juntas.**

⚠️ `NatLabRockies/OpenStudio` devuelve `NOASSERTION` y **no se le leyó la licencia byte a byte en
este pase**: resolver antes de incluirlo en una propuesta (ítem 16-R4).
⚠️ Toda la base regulatoria de esta receta es **secundaria convergente** (seis fuentes), porque los
hosts primarios de la UE no resuelven DNS desde esta sesión. Verificar el reglamento delegado contra
EUR-Lex antes de comprometer alcance con un cliente.

### Receta 55 — Arnés de conformidad contra el perfil de infraestructura crítica del NIST (NA) — extiende las recetas 47 y 51

**Se vende antes de que el perfil se publique, porque el borrador ya dice qué va a pedir.** El NIST
desarrolla un **Trustworthy AI in Critical Infrastructure Profile** del AI RMF cuyas necesidades
declaradas son **comportamiento determinista, explicabilidad, degradación elegante y operación
*fail-safe***. Hay **community of interest abierta a comentarios** — vía de entrada barata y de alta
credibilidad: participar en el comentario público es posicionamiento.

**Los cuatro requisitos, y con qué se demuestra cada uno:**

| Requisito del perfil | Cómo se evidencia | Piezas |
|----------------------|-------------------|--------|
| **Comportamiento determinista** | La compuerta de la receta 53: la respuesta la determina el contrato, no el muestreo del modelo. Registro de contrato aplicado por consulta | ODCS + servidor Apache-2.0 |
| **Explicabilidad** | Traza de procedencia: cada número con su dataset y su URL de origen | Receta 53 |
| **Degradación elegante** | El caso «no puedo probarlo» devuelve **desconocido** en vez de un número plausible. Es un requisito de diseño, y ya hay implementación de referencia | TIAGO como precedente |
| **Operación *fail-safe*** | El agente **no tiene ruta de escritura** al sistema de control. Es arquitectura, no política | Recetas 47 y 51 |
| Ingeniería informada por ciber | `idaholab/CIEMAT` + `CIEBAT` (**MIT**, *Cyber-Informed Engineering*, laboratorio nacional) | MIT |

**Encuadre comercial.** Apilar con la **receta 47** (expediente auditable contra la guía NERC, plazo
CIP de diciembre de 2026) y la **51** (herramientas de laboratorio nacional). El argumento de venta
es que **los cuatro requisitos son auditables y el cliente no tiene hoy cómo demostrarlos**, y que
**Deloitte y la NERC coinciden** en que la IA es apoyo a la decisión y no controlador autónomo: el
expediente no es una concesión, es la forma del producto. Canal adicional: el **MOU NIST–DOE** de
agosto de 2026 y los **Centers for AI in Manufacturing and Critical Infrastructure** (con MITRE).

⚠️ **Estado del borrador no verificado**, cobertura secundaria, y **ninguna fuente lo vincula a la
Genesis Mission** (ítem 16-R1). Proponer como **tendencia de normalización bien fundada**, nunca como
requisito vigente. ⛔ **No citar `micro-ark.com`** ni su afirmación de que la FERC exige trazas
«100 % transparentes».

### Receta 56 — Operacionalizar los modelos que el operador ya publica (LATAM, Brasil primero)

**La inversión del punto de partida.** Hasta este pase, una propuesta de pronóstico en Brasil
empezaba por construir un modelo. Ya no: **el ONS publica los suyos con licencia permisiva**, así que
lo que se propone es **operacionalizarlos, validarlos y ponerles interfaz** — y eso es defendible
ante el regulador precisamente porque es el modelo del operador.

| Pieza | Licencia (byte-read) | Rol |
|-------|----------------------|-----|
| [ONSBR/smapOnsR](https://github.com/ONSBR/smapOnsR) | **MIT** (vía `DESCRIPTION`) | **SMAP/ONS** de afluencias en R. En un sistema hidrotérmico, la variable de la que cuelga el resto |
| [ONSBR/prevcarga](https://github.com/ONSBR/prevcarga) | **Apache-2.0** | PrevCarga-DESSEM, reescritura activa (push 2026-11-23) |
| [ONSBR/PrevCargaDESSEM](https://github.com/ONSBR/PrevCargaDESSEM) | **MIT** (vía `DESCRIPTION`) | Previsión de carga, copyright **CEPEL + ONS** |
| [ONSBR/TIAGO-Dados-Abertos](https://github.com/ONSBR/TIAGO-Dados-Abertos) | **Apache-2.0** | Capa de acceso con compuerta (receta 53) |
| [`bdgd-tools`](https://github.com/eniocc/bdgd-tools) + [`bdgd2opendss`](https://github.com/PauloRadatz/bdgd2opendss) | MIT | Cadena de distribución de la receta 48, para bajar del sistema a la red |
| [`TimeCopilot/timecopilot`](https://github.com/TimeCopilot/timecopilot) | MIT | *Challenger* agéntico: compara el modelo del operador contra TSFM y **explica** la diferencia |

**El caso de negocio, con el número.** Brasil **curtailed el 20,6 % de su solar+eólica en 2025**
(análisis sectorial; ⚠️ verificar contra ONS). Ese desperdicio es un problema de **pronóstico,
despacho y flexibilidad** — y ahora los modelos de pronóstico del operador están disponibles en MIT.
**La combinación de esos dos hechos es la propuesta LATAM más fuerte que esta KB ha podido formular.**

**Cómo se cablea.** `smapOnsR` produce afluencias; `prevcarga` produce carga; `timecopilot` corre como
*challenger* y explica divergencias; la receta 53 expone todo por MCP con contratos ODCS de modo que
cada número salga con unidad y procedencia; `bdgd2opendss` baja a modelo de distribución ejecutable
donde el caso sea de red y no de sistema. **Ningún componente escribe en un sistema de control.**

⚠️ `smapOnsR` y `PrevCargaDESSEM` resuelven **MIT en `DESCRIPTION`** (convención de R, `LICENSE` de
45 y 95 B); documentar ese hallazgo en la propuesta, porque una revisión legal superficial los leerá
como «sin licencia» (T61). ⛔ **`ONSBR/DadosAbertos` (43 ★) no tiene licencia**: es el repo más
visible de la organización y el único inutilizable.

### Receta 57

**Nombre:** *Engagement* de mercado eléctrico australiano (NEM) con stack permisivo de extremo a extremo
**Región:** APAC · **Licencia resultante:** MIT + BSD-3-Clause + CC-BY-4.0 (sin copyleft, sin indemnidad)

**Por qué esta receta existe.** Hasta este pase, la respuesta de esta KB a un cliente australiano
era —sin saberlo— «hay stack abierto pero es **GPL-3.0**», porque el inventario australiano era
académico (`UNSW-CEEM`, `Open-ISP`). Las capas añadidas en el pase 17 son **permisivas** y cubren los
dos extremos útiles: datos operativos y modelos de la agencia nacional.

**Piezas, todas con licencia leída byte a byte:**

| Capa | Pieza | Licencia |
|------|-------|----------|
| Ingesta primaria | [opennem/nemweb](https://github.com/opennem/nemweb) — ficheros **NEMWEB de AEMO** | MIT |
| Plataforma + API | [opennem/opennem](https://github.com/opennem/opennem) + [openelectricity-python](https://github.com/opennem/openelectricity-python) (cliente **oficial**) | MIT |
| Supuestos de planificación | [opennem/IspParser](https://github.com/opennem/IspParser) — *workbooks* del ISP de AEMO → JSON | MIT |
| Red física | [csiro-energy-systems/Synthetic-NEM-2000bus-Data](https://github.com/csiro-energy-systems/Synthetic-NEM-2000bus-Data) — 2.000 nodos, Matpower | CC-BY-4.0 (**dato**: exige atribución) |
| Despacho y precios | [csiro/ensys-NEMX.jl](https://github.com/csiro/ensys-NEMX.jl) — reconstruye el despacho de **5 min** y lo re-resuelve como OPF | BSD-3 |
| Adecuación | [csiro/ensys-iPASA.jl](https://github.com/csiro/ensys-iPASA.jl) — LOLE/EUE/NEUE | BSD-3 |
| Motores | [Sienna-Platform/PowerSimulations.jl](https://github.com/Sienna-Platform/PowerSimulations.jl) + [NatLabRockies/PRAS](https://github.com/NatLabRockies/PRAS) | BSD-3 + MIT modificado |
| Restricciones de mercado | [ampere-ventures/NEM_constraints](https://github.com/ampere-ventures/NEM_constraints) — ecuaciones de **NEMDE** | MIT |

**Cómo se cablea.** `nemweb` descarga los ficheros de AEMO → `opennem` normaliza y expone API →
`IspParser` aporta los supuestos del ISP → `iPASA.jl` monta el caso acoplando la **red sintética**,
los **datos del ISP** y **PRAS** sobre el ecosistema **Sienna**, y `NEMX.jl` resuelve el despacho y
los precios nodales. La capa agéntica se sitúa **sólo en consulta y preparación de casos**, nunca en
despacho.

**Lo que hace esta receta distinta de las demás de este archivo: no hay que diseñarla.** `iPASA.jl`
**ya es** ese acoplamiento, publicado por la **agencia científica nacional** australiana, con **DOI
(`10.25919/7j2y-c896`)** y documentación. Se reutiliza la arquitectura, no se inventa; el trabajo
del estudio es el caso del cliente, no la integración.

⚠️ **Cláusulas que hay que respetar:** `Synthetic-NEM-2000bus-Data` es **CC-BY-4.0**, es decir
**dato con obligación de atribución** —no código permisivo— y la atribución debe aparecer en el
entregable. ⚠️ **No transfiere a otro mercado**: el valor está en que los *parsers* hablan el idioma
de AEMO. Para otro país, se reescribe la capa de ingesta (restricción APAC del pase 15: **país por
país, nunca plataforma regional**).

### Receta 58

**Nombre:** La compuerta dentro de la formulación — el modelo aprendido como restricción, no como actuador
**Región:** Global · **Licencia resultante:** BSD-3 + *rider* de reserva de derechos del Gobierno de EE. UU. (**sin indemnidad si se respeta el límite de dependencias**)

**El problema que resuelve.** Las recetas 49 y 53 de esta KB construyen la compuerta como **dos
sistemas y un contrato**: el agente propone un delta, y una validación externa (**SHACL**, **ODCS**)
lo acepta o lo rechaza antes de que toque el modelo vivo. Funciona, pero tiene una costura: el
agente **puede** proponer un punto infactible, y la seguridad depende de que la compuerta esté bien
construida y nadie la rodee.

**La receta.** [lanl-ansi/MathOptAI.jl](https://github.com/lanl-ansi/MathOptAI.jl) **empotra el
predictor entrenado dentro del problema de optimización** de JuMP. El modelo de ML deja de ser un
sistema que propone y pasa a ser **una restricción más**, junto a las de red y de mercado. El
*solver* devuelve un punto **factible por construcción** o declara **infactible**: no hay un estado
intermedio en el que una propuesta inválida exista y haya que interceptarla.

**Cableado concreto:**

1. Entrenar el predictor donde ya se entrena (p. ej. pronóstico de demanda o de renovable con
   [openSTEF](https://github.com/OpenSTEF/openstef), MPL-2.0 — **dependencia, no base a forkear**).
2. Exportar el predictor e importarlo con `MathOptAI.jl` **dentro** del modelo JuMP.
3. Añadir las restricciones del sistema en el **mismo** modelo: límites de rampa, reserva,
   capacidad, y la formulación de red.
4. Resolver con un solver MINLP ([lanl-ansi/Juniper.jl](https://github.com/lanl-ansi/Juniper.jl),
   **MIT**) o el que corresponda a la formulación.
5. **La capa agéntica se queda fuera del lazo**: compone el caso, explica el resultado y redacta el
   expediente. **El texto de razonamiento del LLM nunca llega a un actuador** — restricción
   invariante de esta KB desde la receta 46.

**Por qué es el mejor argumento comercial que tiene esta KB.** Dieciséis pases de confirmaciones
externas dicen **qué no vender** (NERC: *decision-support*; IEA: 23 % en tiempo real frente a 54 %
en planificación; NIST: comportamiento determinista, degradación elegante, operación a prueba de
fallos). Esta receta dice **cómo construir lo que sí se vende**, en el lenguaje que el sector ya
audita: **restricciones en un problema de optimización**. Frente a un comité de operación, el
enunciado pasa de «pondremos una validación delante del modelo» a **«el modelo no puede proponer un
punto infactible, porque vive dentro del despacho»**. Y encaja con el *sandbox* de **Ofgem**
(pase 17, EMEA), donde la compuerta deja de ser argumento de venta y pasa a ser **el entregable que
el regulador examina**.

🚨 **Límite de licencia que forma parte de la receta, no es una nota al pie.** `MathOptAI.jl` es la
variante **más limpia** de `lanl-ansi` (BSD-3 + reserva federal, **sin** indemnidad y **sin** deber
de marcado). Úsese **con JuMP directamente**. Si se acopla a la familia `PowerModels.jl`, arrastra
`InfrastructureModels.jl`, que **impone indemnidad al licenciatario** frente al Gobierno de EE. UU.
(T73/T74): en ese caso, **revisión legal antes de la propuesta**. Donde el diseño admita las dos
opciones, preferir **Sienna** (`PowerSimulations.jl`, BSD-3 limpio) como base de modelado.

### Receta 59

**Nombre:** Diligencia de licencia sobre el **árbol de dependencias**, no sobre el repo de entrada
**Región:** Global · **Entregable:** anexo de licencias de la propuesta

**Por qué es una receta y no una advertencia.** El pase 17 encontró el primer caso de esta KB en que
**el riesgo de licencia no está donde se mira**: `PowerModels.jl` no impone indemnidad, pero su
dependencia común `InfrastructureModels.jl` **sí**. Revisar el repo de entrada, aprobarlo y heredar
la obligación por transitividad es el modo de fallo **por defecto**, y ninguna herramienta SPDX lo
señala porque **ningún campo SPDX expresa una indemnidad**.

**Procedimiento, en el orden que funciona:**

1. **Manifiesto primero** (T46): `Project.toml`, `pyproject.toml`, `Cargo.toml`, `package.json`,
   `DESCRIPTION`, `pom.xml`. Una expresión SPDX en el manifiesto gana a la adivinanza.
2. **Enumerar el árbol**, no el repo. Para cada dependencia directa e indirecta, repetir el paso 1.
3. **Leer el texto completo de toda licencia que devuelva `NOASSERTION`**, y leerlo **hasta el
   final**: la clase ortográfica se resuelve en la **primera línea** (`BSD 3 Clause Licence` de
   CSIRO), pero la indemnidad de `InfrastructureModels.jl` está en el **último párrafo** (T75).
4. **Buscar cuatro términos** que ningún SPDX expresa y que cambian la propuesta:
   *indemnify* / *hold harmless*; prohibición de **entrenar modelos** con el código (T57);
   **deber de marcar** las modificaciones; y **conversión diferida** (BSL 1.1 — «hoy» y «en cuatro
   años» son respuestas distintas).
5. **Antes de excluir** un repo insignia por licencia, buscar su **fork de fundación** (T64:
   VOLTTRON `NOASSERTION` en el repo histórico, **Apache-2.0** en `eclipse-volttron/volttron-core`).
6. **Clasificar** cada pieza en: base a forkear / dependencia / dependencia con revisión legal /
   excluida. La frontera **MPL-2.0** (copyleft **por archivo**: `openSTEF`, familia `powsybl`) es
   «dependencia», nunca «base a forkear en silencio».

**Entregable.** Una tabla por *engagement* con: pieza · licencia **leída** (con tamaño en bytes y
primera línea) · obligaciones no-SPDX · clasificación. Es el anexo que evita que una obligación
contractual entre en un contrato de cliente sin que nadie la haya visto, y se construye **una vez
por stack**, no una vez por propuesta.

## Recetas del pase 18 (2026-11-24)

Las tres recetas de este pase comparten una premisa que el pase midió: **en la capa meteorológica el
componente físico está terminado, abierto y validado por su productor, y la orquestación no existe**
(techo de 25 ★ en 69 repos agénticos). Es la asimetría inversa a la del resto de esta KB, y cambia
qué parte del trabajo es billable: aquí **no se entrena un modelo, se integra uno y se defiende el
resultado**.

### Receta 60 — Pronóstico renovable de extremo a extremo con provenance auditable (EMEA primero, replicable en las cuatro regiones)

**Para qué sirve.** Un generador o un operador necesita pronóstico de generación (y de carga) con
dos propiedades que ningún proveedor comercial entrega juntas: **licencia que permite el uso
comercial** y **capacidad de reconstruir por qué el pronóstico dijo lo que dijo un día concreto**.

**Piezas, con su licencia leída byte a byte y su madurez declarada:**

| Capa | Pieza | Licencia | Madurez (ECMWF) | Papel |
|------|-------|----------|-----------------|-------|
| Ingesta de modelo | [ecmwf/ecmwf-opendata](https://github.com/ecmwf/ecmwf-opendata) (EMEA) **o** [blaylockbk/Herbie](https://github.com/blaylockbk/Herbie) (NA: HRRR/RAP/GFS) | Apache-2.0 · MIT | sin *badge* · — | Datos del modelo global/regional |
| Decodificación | [ecmwf/cfgrib](https://github.com/ecmwf/cfgrib) + [ecmwf/eccodes](https://github.com/ecmwf/eccodes) | Apache-2.0 | — · **`graduated`** | GRIB → CF/NetCDF |
| Acceso uniforme | [ecmwf/earthkit-data](https://github.com/ecmwf/earthkit-data) + [earthkit-meteo](https://github.com/ecmwf/earthkit-meteo) | Apache-2.0 | **`graduated`** | Interfaz agnóstica de formato + cálculos meteorológicos |
| **Provenance** | [earth-mover/icechunk](https://github.com/earth-mover/icechunk) sobre [zarr-python](https://github.com/zarr-developers/zarr-python) | Apache-2.0 · MIT | — | **El *commit* del cubo de entrada.** Es la pieza que hace la receta defendible |
| Virtualización del archivo | [zarr-developers/VirtualiZarr](https://github.com/zarr-developers/VirtualiZarr) | Apache-2.0 | — | Convierte el histórico GRIB existente en Zarr virtual sin copiarlo |
| Corrección local | [metno/gridpp](https://github.com/metno/gridpp) | ⚠️ **LGPL-3.0** | — | Post-proceso contra observación. **Dependencia enlazada** |
| Verdad-terreno | [earthobservations/wetterdienst](https://github.com/earthobservations/wetterdienst) | MIT | — | Observación de servicios nacionales |
| Modelo de potencia | [openclimatefix/pvnet](https://github.com/openclimatefix/pvnet) / [open-data-pvnet](https://github.com/openclimatefix/open-data-pvnet) (FV) · [shiyu-coder/WindFM](https://github.com/shiyu-coder/WindFM) (eólica) | MIT | — | Meteorología → MW |
| Interfaz | [openclimatefix/quartz-frontend](https://github.com/openclimatefix/quartz-frontend) | MIT | — | Vista de sala de control |

**Cableado, en el orden que funciona:**

1. `ecmwf-opendata` (o `Herbie`) descarga el ciclo → **escribir inmediatamente a un repositorio
   Icechunk y hacer *commit***. El *hash* del *commit* es el identificador del pronóstico.
2. `cfgrib`/`earthkit-data` abre ese *snapshot* como `xarray.Dataset`. **No se vuelve a tocar el
   fichero original**: todo lo posterior lee del *commit*.
3. `earthkit-meteo` deriva las variables que el modelo de potencia necesita (viento a altura de
   buje, componentes de irradiancia).
4. `gridpp` corrige contra observación de `wetterdienst` para el emplazamiento.
5. `pvnet` / `WindFM` produce MW. La salida se escribe **en el mismo repositorio Icechunk**, en un
   *commit* hijo.
6. `quartz-frontend` muestra pronóstico y conjunto.

**Lo que hace billable esta receta y no otra.** El paso 1 y el paso 5. Reconstruir un pronóstico
pasado es, con Icechunk, `checkout <hash>` y volver a correr —y eso es exactamente lo que un
regulador o una contraparte de PPA pide cuando hay una disputa de liquidación. Sin esa capa, «el
cubo de entrada de hace tres meses» no existe.

⚠️ **Dos condiciones de licencia que no son decorativas.**
(a) `gridpp` es **LGPL-3.0**: se enlaza, no se forkea dentro del producto. Si hay que modificarlo,
las modificaciones son LGPL.
(b) **No sustituir `ecmwf-opendata` por un envoltorio de `open-meteo`.** Un MCP Apache-2.0 sobre
`api.open-meteo.com` deja el inventario de dependencias limpio y mantiene intactos los términos
*non-commercial* del servicio y la AGPL-3.0 del servidor. El envoltorio no sanea la fuente.

### Receta 61 — El agente de pronóstico que decide **si** hay recomendación, no cuál

**Para qué sirve.** Es la receta que ocupa el hueco medido de este pase (0 agentes institucionales
sobre NWP) y lo hace **sin violar la restricción que esta KB ha confirmado dieciséis veces**: el
sector no compra control autónomo, compra *decision support*.

**La idea, en una frase: el agente no pronostica y no despacha. El agente decide si el conjunto está
lo bastante concentrado para que haya algo que recomendar, y cuando no lo está, lo dice.**

**Piezas:**

| Función | Pieza | Licencia |
|---------|-------|----------|
| Inferencia del modelo de IA | [ecmwf/anemoi-inference](https://github.com/ecmwf/anemoi-inference) (**fijado a un *tag***, es `incubating`) **o** [NVIDIA/earth2studio](https://github.com/NVIDIA/earth2studio) | Apache-2.0 |
| Modelo alternativo para contraste | [google-deepmind/graphcast](https://github.com/google-deepmind/graphcast) — código Apache-2.0, **pesos CC BY 4.0: exige atribución** | Apache-2.0 / CC BY 4.0 |
| Perturbación / conjunto | `earth2studio` (métodos de perturbación integrados) | Apache-2.0 |
| Métrica de acuerdo | [google-research/weatherbenchX](https://github.com/google-research/weatherbenchX) | Apache-2.0 |
| *Nowcasting* 0–3 h | [openclimatefix/skillful_nowcasting](https://github.com/openclimatefix/skillful_nowcasting) | MIT |
| Compuerta de factibilidad | [lanl-ansi/MathOptAI.jl](https://github.com/lanl-ansi/MathOptAI.jl) + JuMP *(receta 57)* | BSD-3 + reserva del Gobierno de EE. UU. |
| Registro de decisiones | Icechunk (*commit* por decisión) | Apache-2.0 |

**Las cuatro *tools* del agente, y ninguna más:**

1. `run_model(model, init_time, horizon)` — invoca `anemoi-inference` o `earth2studio`. **El modelo
   es un *tool*, nunca el que decide.**
2. `ensemble_spread(...)` — dispersión del conjunto por variable y horizonte.
3. `score_against_obs(...)` — `weatherbenchX` contra `wetterdienst`, histórico reciente.
4. `emit_or_abstain(...)` — **la única decisión del agente**: si la dispersión supera el umbral
   acordado con el cliente, **se abstiene y publica por qué**.

**Regla de arquitectura, igual que en la receta 57**: lo que llegue al despacho pasa por
`MathOptAI.jl` como **restricción** dentro del problema de optimización. El modelo aprendido no
propone un punto: el *solver* lo satisface o declara infactible.

🚫 **Exclusiones duras de esta receta, verificadas:**
- **`198808xc/Pangu-Weather` no puede ser un *tool*.** Pesos CC BY-NC-SA 4.0 y README en negrita:
  *«The commercial use of these models is forbidden.»* Sin fichero de licencia en el repo.
- **`microsoft/aurora` no se usa como componente de producto** aunque su código sea MIT: su README
  nombra *«critical infrastructure operations»* entre los riesgos de uso consecuente y declara que
  el código no se desarrolló ni se probó para fines no académicos (T80). Vale como *benchmark*.
- **`neuralgcm/neuralgcm` sólo si no se entregan pesos afinados.** Código Apache-2.0, **pesos CC
  BY-SA 4.0**: afinarlos para un cliente y entregárselos arrastra *ShareAlike* sobre los pesos
  derivados. Si el caso exige *fine-tuning* entregable, usar `anemoi` (Apache-2.0 de punta a punta).

**Entregable.** El agente, la tabla de umbrales de abstención firmada con el cliente, y el registro
Icechunk. La abstención documentada es el entregable más vendible de los tres, porque es lo que
distingue un sistema que un operador puede defender de un modelo que da un número siempre.

### Receta 62 — El servidor MCP que no existe: datos abiertos de ECMWF/NOAA como *tools*

**El hueco, medido.** 276 servidores MCP meteorológicos, techo **58 ★**, y **ninguno sobre los datos
abiertos de ECMWF**. Casi todos envuelven AccuWeather, OpenWeatherMap u `open-meteo`, es decir
**heredan una restricción comercial que el inventario de dependencias no muestra**.

**Qué construir, y es pequeño:** un servidor MCP (patrón ya inventariado en esta KB desde el pase 16,
con el precedente del servidor oficial Apache-2.0 de un operador nacional) sobre:

- [ecmwf/ecmwf-opendata](https://github.com/ecmwf/ecmwf-opendata) (Apache-2.0) para IFS/AIFS,
- [blaylockbk/Herbie](https://github.com/blaylockbk/Herbie) (MIT) para HRRR/RAP/GFS,
- [ecmwf/earthkit-data](https://github.com/ecmwf/earthkit-data) (Apache-2.0, **`graduated`**) como
  capa de lectura uniforme,
- [earthobservations/wetterdienst](https://github.com/earthobservations/wetterdienst) (MIT) para
  observación.

**Cuatro *tools*, con anotaciones MCP explícitas** —y esto importa porque, por especificación, un
*tool* sin anotar es **destructivo, no idempotente y de mundo abierto** por defecto:

| *Tool* | Anotación correcta | Qué devuelve |
|--------|--------------------|--------------|
| `get_forecast(lat, lon, var, horizon)` | `readOnlyHint: true`, `idempotentHint: true` | Serie temporal del ciclo vigente |
| `get_ensemble(lat, lon, var, horizon)` | `readOnlyHint: true` | Miembros del conjunto + dispersión |
| `get_observation(station, var, range)` | `readOnlyHint: true`, `idempotentHint: true` | Observación medida |
| `list_cycles(model)` | `readOnlyHint: true` | Ciclos disponibles y su hora de emisión |

**Por qué merece la pena construirlo en vez de instalar uno.** Las cuatro *tools* son de **sólo
lectura sobre fuentes permisivas**, así que el servidor completo puede publicarse Apache-2.0 **sin
arrastrar términos de nadie** —lo que ninguno de los 276 existentes puede decir. Es además el
componente que las recetas 60 y 61 necesitan para que un agente consulte meteorología sin que el
*engagement* herede una licencia *non-commercial*.

## Actualización del pase 18 a «qué **no** proponer»

| No proponer | Motivo medido | Qué proponer en su lugar |
|-------------|---------------|--------------------------|
| `198808xc/Pangu-Weather` como modelo en producto | Pesos **CC BY-NC-SA 4.0**; README: *«The commercial use of these models is forbidden.»*; **sin fichero de licencia** en `main` ni `master` | `anemoi-inference` (Apache-2.0) o `graphcast` (código Apache-2.0 / pesos CC BY 4.0, con atribución) |
| `microsoft/aurora` como componente de operación de red | El fabricante nombra *«critical infrastructure operations»* como riesgo y declara el código no probado para fines no académicos (T80) | `anemoi` / `earth2studio`. `aurora` sólo como *benchmark* |
| Pesos afinados de `neuralgcm` entregados a un cliente | Pesos **CC BY-SA 4.0**: *ShareAlike* sobre derivados | `anemoi-core` (Apache-2.0 en código y entrenamiento propio) |
| Un envoltorio MCP sobre `api.open-meteo.com` | El envoltorio es Apache-2.0 y la fuente sigue siendo **AGPL-3.0 + servicio *non-commercial***. El inventario de dependencias no lo muestra | Receta 62, o `ecmwf-opendata` / `Herbie` directamente |
| `ecmwf/anemoi-models`, `-training`, `-graphs` | **Archivados**, *push* congelado el 2024-12-19. El nombre del paquete de PyPI sobrevive al del repo | `ecmwf/anemoi-core` (monorepo que sirve los tres paquetes) |
| `ecmwf/climetlab` en proyecto nuevo | **Predecesor** de `earthkit`; conserva 392 ★ heredadas | `ecmwf/earthkit-data` (**`graduated`**) |
| Cualquier pieza `anemoi` sin fijar versión | Declarada **`incubating`** por ECMWF, que pide por escrito *«use a released tag in your system configuration»* | La misma pieza, **pinneada a un *tag* liberado**, con la matriz de madurez como anexo de riesgo |
| `ecmwf/earthkit-regrid` en ruta crítica | **`emerging`**, sin fichero `LICENSE` (Apache-2.0 sólo en el manifiesto), rama por defecto `develop` | Re-mallado con `earthkit-data` + `xarray`, o aceptar el riesgo por escrito |
| Una vertical de riesgo de incendio / vegetación «existente» | Techo medido de **17 ★**; los motores viven acoplados dentro de WRF-Fire y código de investigación | Presupuestarlo como **desarrollo a medida** sobre `NCAR/fire-indices` (MIT) y `NCAR/fire_behavior` (Apache-2.0) |
| `SolarArbiter/solarforecastarbiter-core` como marco de evaluación vivo | MIT, pero *push* **2023-05-22**; `-dashboard` 2023-05-01 | `weatherbenchX` (Apache-2.0) para atmósfera + arnés propio para potencia (es el hueco de NA) |

## Receta 63 — Banco de pruebas de mercado eléctrico soberano europeo (AMIRIS + REMix + FAME)

**Para quién.** Regulador, TSO, ministerio o gran consumidor en EMEA que necesita responder «¿qué
pasa con los precios y el despacho si cambio esta regla?» con una herramienta **auditable y de
autoría europea** — el requisito de soberanía que la UE declara prioridad estratégica.

**Piezas, todas verificadas en el pase 19:**
- **Motor de comportamiento**: [`AMIRIS`](https://gitlab.com/dlr-ve/esy/amiris/amiris) (**Apache-2.0**,
  DLR) — actores que pujan bajo reglas regulatorias configurables.
- **Motor de óptimo**: [`REMix`](https://gitlab.com/dlr-ve/esy/remix/framework) (**BSD-3-Clause**, DLR)
  — el coste mínimo del sistema, como contraste.
- **Configuración y E/S**: [`FAME-Io`](https://gitlab.com/fame-framework/fame-io) (**Apache-2.0**) +
  [`AMIRIS-Py`](https://gitlab.com/dlr-ve/esy/amiris/amiris-py) (**Apache-2.0**) — escenarios por
  fichero, ejecución desde Python.
- **Base para mercados no modelados**: [`FAME-Core`](https://gitlab.com/fame-framework/fame-core)
  (**Apache-2.0**) — si el mercado del cliente no está en AMIRIS, se construye aquí.
- **Contraste independiente**: [`assume-framework/assume`](https://github.com/assume-framework/assume)
  (MIT, Fraunhofer IEE) — segundo ABM, ya en esta KB.

**Cómo se cablea.** El escenario se escribe como configuración de `fameio`; `amirispy` lo ejecuta;
la misma frontera de sistema se resuelve en `REMix` como óptimo de coste. **El entregable no es un
número, es la distancia entre los dos**: AMIRIS dice qué harán los actores, REMix dice qué sería
óptimo, y **la brecha entre ambos es el valor de la intervención regulatoria**. Dos ABM
independientes (AMIRIS y `assume`) sobre el mismo escenario dan la banda de incertidumbre.

⚠️ **Lo que esta receta no es.** No hay LLM en el lazo: son **modelos basados en agentes**, agentes
económicos, no agentes de IA. Si el cliente quiere un copiloto conversacional, **el copiloto va
encima** (Receta 65), y esta receta es su simulador.

## Receta 64 — Piloto de co-simulación sin tocar la subestación, con la licencia correcta de entrada

**Para quién.** Utility o DSO que quiere evaluar una estrategia de control —flexibilidad, carga de
VE, almacenamiento— **antes** de instalar nada, y cuyo contrato exige que el producto final
permanezca cerrado.

**Piezas:**
- **Plataforma**: [`mosaik`](https://gitlab.com/mosaik/mosaik) (**LGPL-2.1**, OFFIS) — acopla
  simuladores heterogéneos por una API común.
- **Arranque rápido**: [`MIDAS`](https://gitlab.com/midas-mosaik/midas) (**LGPL-3.0-only**) —
  escenarios y simuladores ya integrados.
- **Alternativa / contraste**: `HELICS` (Apache-2.0, laboratorios nacionales de EE.UU.), ya en esta KB.
- **Red bajo prueba**: `OpenDSS` / `pandapower`, ya inventariados.

**La decisión de arquitectura, y hay que tomarla el primer día.** `mosaik` y `MIDAS` son **copyleft
débil**: se pueden **enlazar** desde código propietario, de modo que los adaptadores y la lógica de
cliente permanecen cerrados, **pero toda modificación de `mosaik` mismo es publicable**. Por lo
tanto:

| Si el proyecto necesita… | Camino correcto | Camino que crea obligación no presupuestada |
|---|---|---|
| Acoplar simuladores y conservar la lógica cerrada | `mosaik` **como dependencia enlazada**, todo lo propio en adaptadores | Forkear `mosaik` «para adaptarlo al cliente» |
| Un motor **embebido** en producto cerrado y modificable | `HELICS` (Apache-2.0) o **FAME-Core** (Apache-2.0) | `mosaik` modificado dentro del producto |

**Es la misma lección que `OpenEMS` enseñó en el pase 14**: la licencia no se mira al final, decide
la topología del producto.

## Receta 65 — Copiloto de escenarios de mercado con compuerta de validación (el LLM encima, no dentro)

**Para quién.** Equipo de regulación o de *trading* que quiere preguntar en lenguaje natural «¿y si
el cargo de capacidad sube un 10 %?» sin que nadie confíe en que el LLM calcule el resultado.

**Piezas:** `AMIRIS` (Apache-2.0) como **única autoridad numérica**; `fameio` (Apache-2.0) como
**esquema de escenario**; `timecopilot` (MIT) o la pila MCP de `Power-Agent` (MIT) como capa
conversacional; [`AI4REALNET/grid2evaluate`](https://github.com/AI4REALNET/grid2evaluate) (**MPL-2.0**)
y [`T2.3_explaining_action_alternatives`](https://github.com/AI4REALNET/T2.3_explaining_action_alternatives)
(**MPL-2.0**) como arnés de evaluación y explicabilidad.

**El patrón, que es el mismo de la Receta 49 con otra compuerta.** El LLM **no calcula y no decide**:
traduce la pregunta a un **fichero de escenario `fameio`**, y ese fichero se **valida contra el
esquema** antes de ejecutarse. Si no valida, se rechaza y el LLM reintenta. El número lo produce
AMIRIS, siempre; el LLM produce **la configuración y la explicación**. Así la automatización y la
restricción de «nada de control autónomo» —confirmada ya por **cuatro** fuentes independientes en NA
(T-NA del pase 19)— dejan de estar en conflicto: lo que se automatiza es la **preparación del
escenario**, no la operación.

⚠️ **Honestidad de madurez:** `grid2evaluate` y la pieza de explicabilidad tienen **0-1 estrellas** y
son entregables de consorcio. Entran como **arnés propio copiable**, no como dependencia con
comunidad detrás. Y 11 de los 16 repos de `AI4REALNET` **no tienen licencia** (T87): importar sólo
los cinco que sí la tienen.

## Receta 66 — Auditoría de forja antes de declarar un techo de descubrimiento (receta de método)

**Para quién.** Cualquier KB de esta flota —o cualquier *due diligence* técnica— que esté por
afirmar «no existe base abierta para esto».

**Los cuatro pasos, en orden de coste creciente:**

1. **Medir la forja, no el vocabulario.** `grep -roh "gitlab.com/[A-Za-z0-9_./-]*" --include="*.md" . | sort -u | wc -l`
   En esta KB daba **0** sobre 618 direcciones, y detrás había 9 proyectos (7 permisivos) de DLR, DIW
   Berlin y OFFIS. Se mide **sobre URLs**, así que **no tiene idioma** — la propiedad que lo hace
   confiable. Repetir con `sourceforge.net`, `codeberg.org`, `git.*.edu`.
2. **Correr la sonda de huecos en el idioma de la KB.** Cuatro sondas en inglés contra esta KB en
   español produjeron **cuatro falsos huecos** (T88). Un falso hueco es peor que un hallazgo
   perdido: se publica como novedad y contradice datos correctos.
3. **No resolver un `other` por defecto.** Orden: SPDX en el manifiesto → `LICENSES/<SPDX>.txt`
   (REUSE) → lectura cruda con tamaño → clasificadores de PyPI. En un mismo barrido, un `other`
   resultó **Apache-2.0** y otro **LGPL-3.0-only** (T84).
4. **Pedir `default_branch` en la misma llamada que la licencia.** `dev` ×5, `develop` ×1,
   `development` ×1, `main` ×2 entre nueve proyectos: adivinar la rama produce «sin artefacto de
   licencia» donde hay licencia (T86).

**Entregable.** Una tabla de **cobertura por forja** junto a la de cobertura por región. Esta KB
tuvo durante dieciocho pases una cobertura regional excelente y una cobertura de forja del 100 % en
una sola forja, **sin saberlo**, porque nunca lo midió.

## Receta 67 — Valor del agua auditable: la cadena completa, con la compuerta determinista antes del modelo

**Para quién:** operador de sistema, generador hidrotérmico o regulador en Brasil, Colombia, Perú,
Ecuador, Chile, Noruega o Canadá. **Gatillo comercial inmediato:** la NOAA reporta el pico de
El Niño 2026-2027 entre **noviembre-2026 y enero-2027**, y la hidroelectricidad supera el **60 %**
de la generación en Brasil, Colombia, Perú y Ecuador.

**Qué entrega:** una **curva de valor del agua** por embalse y por etapa, reproducible, versionada
y con trazabilidad de datos — no un pronóstico de lluvia.

**Cómo se arma, pieza por pieza:**

1. **Afluencias.** [`Deltares/Wflow.jl`](https://github.com/Deltares/Wflow.jl) (MIT) para la
   afluencia **física** por cuenca y [`neuralhydrology`](https://github.com/neuralhydrology/neuralhydrology)
   (BSD-3-Clause) para la **aprendida** por LSTM. **Las dos, no una**: el desacuerdo entre ambas es
   la medida honesta de la incertidumbre estructural, y es lo que se lleva al comité.
2. **Escenarios.** [`LAMPSPUC/NonParametricNORTA.jl`](https://github.com/LAMPSPUC/NonParametricNORTA.jl)
   (MIT) para correlacionar cuencas preservando marginales no paramétricas, y
   [`kirui93/ScenTrees.jl`](https://github.com/kirui93/ScenTrees.jl) (MIT) para convertir las
   trayectorias en el **árbol o retícula** que SDDP consume. Serie base con
   [`LAMPSPUC/StateSpaceModels.jl`](https://github.com/LAMPSPUC/StateSpaceModels.jl) (MIT, 295★).
3. **Motor.** [`odow/SDDP.jl`](https://github.com/odow/SDDP.jl) (**MPL-2.0**, 362★). **Extender por
   composición, nunca por *fork* editado** — ver la nota de licencia abajo.
4. **Modelo del sistema.** [`LAMPSPUC/HydroPowerModels.jl`](https://github.com/LAMPSPUC/HydroPowerModels.jl)
   (MIT) si el caso es hidrotérmico sobre red; el trío
   [`Sienna-Platform`](https://github.com/Sienna-Platform/HydroPowerSimulations.jl) (BSD-3-Clause)
   si el cliente ya vive en Sienna. En Brasil, [`LAMPSPUC/PWF.jl`](https://github.com/LAMPSPUC/PWF.jl)
   (MIT) lee el formato `.pwf` nativo — **y hay que cotizar su riesgo de mantenedor: ~39 meses sin push.**
5. **Compuerta determinista, ANTES de cualquier modelo.** Balance hídrico cerrado por embalse,
   límites de cota, caudal ecológico mínimo, restricciones de uso concurrente (riego, consumo
   humano, navegación) vía [`Deltares/Ribasim`](https://github.com/Deltares/Ribasim) (MIT).
   **Un escenario que viola el balance no entra al optimizador.** Esta es la misma forma de
   compuerta que la Receta 49 (SHACL) y la 65 (validación de esquema `fameio`): la compuerta es
   determinista y el modelo va **encima**, nunca dentro.
6. **Validación cruzada.** Correr el mismo caso contra
   [`PREP-NexT/PREP-SHOT`](https://github.com/PREP-NexT/PREP-SHOT) (**GPL-3.0**) como
   *benchmark* externo. **Se compara contra él, no se construye sobre él** — y eso es legítimo y
   limpio: ejecutar y comparar no crea obra derivada.

**La nota de licencia que decide la arquitectura, y va en la primera página de la propuesta:**
`SDDP.jl` es **MPL-2.0, copyleft débil por archivo**. Se puede combinar con código propietario en
archivos separados; **las modificaciones al propio `SDDP.jl` deben publicarse.** Toda la capa que
el cliente querrá propia —modelo, escenarios, reglas, agente— es **MIT o BSD**. Por eso la regla
es composición y no *fork*: así la frontera de licencia coincide con la frontera de
diferenciación, y el cliente conserva lo suyo sin discutir con nadie.

**Lo que NO va:** `gtopt` (AGPL-3.0) ni `pywr` (GPL-3.0) como base de un servicio alojado;
`VICResOpt` (sin licencia); `andrewrosemberg/HydroPowerModels.jl` (archivado, 46★ — el vivo tiene 13★).

## Receta 68 — El agente que no existe: expediente hidrotérmico asistido, construido **contra** el cero medido

**Construida contra un hueco medido en cuatro consultas:** cero agentes LLM permisivos operan
sobre una API de programación hidrotérmica (ver `agents/top.md`, pase 20). Esto no es un copiloto
de chat: es el **expediente** que acompaña una decisión de despacho ante el regulador.

**Arquitectura, con la división de trabajo explícita:**

- **Determinista primero, y el modelo nunca lo sustituye.** La cadena de la Receta 67 produce la
  curva de valor del agua. El LLM **no optimiza, no pronostica y no decide.**
- **Servidor MCP sobre el modelo, no sobre la base de datos.** Exponer como *tools*:
  `correr_caso(escenarios, politica) → curva`, `comparar_casos(a, b) → delta`,
  `trazar_supuesto(id) → procedencia`. El agente **compone corridas**; no escribe la formulación.
- **Lo que el agente sí hace, y es donde está el valor facturable:** redactar el expediente
  (supuestos, datos, versiones, resultados, sensibilidades), **explicar por qué esta política
  difiere de la del mes pasado**, y preparar la respuesta a las preguntas del regulador.
- **`needs_review` obligatorio y no negociable** en: caudal ecológico, cota mínima y de seguridad,
  cualquier supuesto hidrológico, y **toda cifra que vaya a una presentación regulatoria**. En NA
  esto es especialmente importante por la razón contraria a la habitual: a **agosto de 2026 ninguna
  PUC estatal se había pronunciado sobre el uso de IA operacional por las utilities**, así que
  **no hay un estándar externo que te cubra** — el expediente **es** el estándar.
- **Alineado con NERC, quinta confirmación:** la IA es **soporte de decisión**, no control
  autónomo. Un agente que propone y documenta cabe; uno que despacha, no.

**La prueba de aceptación se publica, como exigió el pase de automotive:** un conjunto fijo de
casos históricos (años secos y húmedos conocidos) con el acierto del expediente medido contra la
decisión que el operador tomó realmente, y **la tasa de supuestos que el revisor humano corrigió**.
Si no se puede publicar ese número, el agente no está listo.

## Receta 69 — Verificar identidad de artefacto antes de adoptarlo (receta de método, tres llamadas)

Este pase encontró **cinco** maneras distintas de adoptar el repo equivocado creyendo haberlo
verificado. La receta es el antídoto y cuesta tres llamadas por candidato.

| Llamada | Comando | Qué responde | Qué atrapa |
|---|---|---|---|
| 1 | `git ls-remote --symref <url> HEAD` | liveness + rama por defecto + **renombre** | El renombre `NREL-Sienna`→`Sienna-Platform`, invisible para la búsqueda (**T91**) |
| 2 | `curl -sf raw.githubusercontent.com/<repo>/<rama-real>/LICENSE` | la concesión **en bytes** | `NOASSERTION` falso 3 de 3 por preámbulo institucional (**T89**) |
| 3 | `search/repositories` con consulta **de 1-2 términos** | estrellas, push, descripción completa | El cero falso de la consulta larga; y el `archived` en la descripción (**T93**) |

**Las cinco trampas, con su caso real de este pase:**

1. **Renombre de organización.** `user:NREL-Sienna` → `total_count = 1` **sin error**;
   `user:Sienna-Platform` → 33. HEAD byte-idéntico en ambos nombres. *(Llamada 1.)*
2. **`NOASSERTION` por preámbulo.** `SDDP.jl` es MPL-2.0; `IARA.jl` es MPL-2.0;
   `StructDualDynProg.jl` es MIT. Las tres decían `NOASSERTION`. *(Llamada 2.)*
3. **Rama por defecto distinta de `main`.** `openDESSEM`, `LightBenders.jl`, `Quiver.jl`, `gtopt` y
   `VICResOpt` tienen la licencia en **`master`**: leer `main` devuelve «sin licencia» para cuatro
   repos que **sí** la tienen. *(Llamada 1 antes de la 2 — el orden importa.)*
4. **Consulta larga que produce un cero falso.** `user:SINTEF hydro power scheduling` = **0**;
   `hydropower` = **830**. Cuatro celdas en cero, las cuatro falsas. *(Llamada 3, en corto.)*
5. **Predecesor archivado con más estrellas.** 46★ archivado vs 13★ vivo, **mismo `LICENSE` byte
   por byte**. Sólo la descripción y `pushed_at` lo distinguen. *(Llamada 3, leyendo todo el campo.)*

**Y la trampa que no es de red sino de lectura, cuarto pase consecutivo:** `ONS` devuelve **981**
coincidencias insensibles a mayúsculas en esta KB y son casi todas la subcadena dentro de
*cons*umo, resp*ons*e y c*ons*ulta — **no el operador nacional brasileño**. `pipeline` devuelve 33
y son *data pipelines*, no ductos. **Inspeccionar las coincidencias, nunca el contador.**

---

## Receta 70 — Expediente de electrificación de mínimo costo, auditable y asistido (la cadena completa, con el solver decidiendo y el LLM redactando)

**Para quién.** Ministerio de energía, agencia de electrificación rural, banco multilateral (BID,
Banco Mundial/ESMAP) o desarrollador de mini-redes que debe **defender** por qué cada comunidad
recibe red, mini-red o sistema autónomo.

**Por qué existe esta receta.** El plano tiene cinco capas de software permisivo y **cero agentes**
(`agents/top.md`, pase 21, cero medido en cuatro consultas + **N-acceso-1**). Y el compromiso está
firmado: el *National Energy Compact* de **Kenia** prioriza explícitamente planificación de mínimo
costo, y solo el **14 %** de los US$9.100 M comprometidos a mini-redes estaba desembolsado a
principios de 2025 — el cuello de botella es el **pipeline bancable**, es decir, el expediente.

### La cadena, repo por repo (todas las licencias leídas en bytes)

| Paso | Pieza | Licencia | Qué produce | Determinista? |
|---|---|---|---|---|
| 1. ¿Dónde está la red hoy? | [`carderne/gridfinder`](https://github.com/carderne/gridfinder) | MIT (1.070 B) | Trazado inferido de media tensión desde luces nocturnas VIIRS + árbol de expansión mínima con rutas como costo | Sí (ML + grafo) |
| 1b. Insumo de luces | [`giacfalk/blackmaRble`](https://github.com/giacfalk/blackmaRble) | CC0-1.0 | Descarga y limpieza de VIIRS Black Marble | Sí |
| 2. ¿A quién hay que conectar? | [`KTH-dESA/PopCluster`](https://github.com/KTH-dESA/PopCluster) (QGIS) o [`akorkovelos/HDBSCAN-Building-Clustering`](https://github.com/akorkovelos/HDBSCAN-Building-Clustering) | MIT (1.070 / 1.068 B) | *Clusters* de asentamientos desde ráster de población o huellas de edificios | Sí |
| 3. ¿Cuánta energía querrían? | [`giacfalk/M-LED`](https://github.com/giacfalk/M-LED) + [`akorkovelos/agrodem`](https://github.com/akorkovelos/agrodem) + [`akorkovelos/gep_health_facilities`](https://github.com/akorkovelos/gep_health_facilities) | MIT (1.074 / 1.090 / 1.068 B) | Demanda **latente** multisectorial: riego, molienda, salud, hogar — la curva de carga que hace bancable el plan | Sí |
| 4. ¿Qué tecnología por cluster? | [`OnSSET/onsset`](https://github.com/OnSSET/onsset) | **MIT (1.164 B)** | **La decisión**: red / mini-red / autónomo, de mínimo costo, celda por celda | **Sí — y aquí NO entra el LLM** |
| 5. Publicar para consulta | [`global-electrification-platform/explorer`](https://github.com/global-electrification-platform/explorer) + [`data-service`](https://github.com/global-electrification-platform/data-service) | MIT (1.073 B ambos) | El plan nacional navegable, como lo publica el Banco Mundial. Rama `develop` | Sí |
| 6. El expediente | **se construye** | — | Memoria de método, comparación de escenarios, trazabilidad de supuestos, respuesta a objeciones | **No — acá va el LLM** |

### El cableado, concreto

```
blackmaRble ──► VIIRS nightlights ──┐
                                    ├──► gridfinder ──► red MT inferida (GeoJSON)
OSM roads ──────────────────────────┘                        │
                                                             ▼
población / building footprints ──► PopCluster | HDBSCAN ──► clusters
                                                             │
M-LED + agrodem + gep_health_facilities ──► demanda latente ─┤
                                                             ▼
                                                    OnSSET  (decide)
                                                             │
                                              ┌──────────────┴───────────────┐
                                              ▼                              ▼
                                    GEP explorer (publica)      capa LLM (redacta expediente)
                                                                             │
                                                              COMPUERTA: toda cifra del
                                                              expediente se re-lee del
                                                              CSV de salida de OnSSET,
                                                              nunca se genera
```

### La compuerta, que es lo que hace vendible la receta

**El LLM no decide tecnología de conexión.** Esa decisión es el núcleo del modelo de mínimo costo,
es auditable y es política pública. El patrón es el del **PESGM 2026-000354** (multi-agente LLM
con **humano en el lazo** para confiabilidad de distribución, validado sobre 100 *feeders*
reales) y es el mismo que esta KB sostiene desde el pase 14: **LLM en el lenguaje, los datos y el
expediente; solver validado en la física y la optimización.**

Implementación de la compuerta, en una línea: el LLM recibe **solo** el CSV de salida de OnSSET y
un diccionario de columnas, y toda cifra que aparezca en el expediente debe poder resolverse a una
celda de ese CSV. Si no resuelve, el expediente no compila. Es la misma forma que la compuerta de
validación por esquema de la **Receta 65** y la compuerta SHACL de la **Receta 49**.

### Lo que esta receta **no** promete

- No mide la red: `gridfinder` **infiere**. La salida es una hipótesis de trazado que se valida en
  campo, y decirlo es parte del expediente.
- No reemplaza el dato de catastro de la utility donde existe.
- No usa `okrasolar/building-identification` (sin licencia) ni `MapYourGrid` (CC-BY-4.0, es
  iniciativa de mapeo, no librería).
- Si el cliente necesita dimensionar la mini-red con detalle de despacho, la pieza más activa es
  `microgridspy` y es **EUPL-1.2 recíproca** — conversación comercial distinta, no un `pip install`.

### Plantilla de alcance ya pública, para mostrar en la propuesta

[`Bachirou06/gep_onsset_guinea`](https://github.com/Bachirou06/gep_onsset_guinea) (MIT, 1.164 B,
empujado **2026-11-24**): un plan de electrificación nacional con OnSSET, público y vivo. Sirve
para fijar expectativa de alcance y formato **antes** de cotizar.

---

## Receta 71 — Resolver un `total=0` antes de declarar que algo no existe (receta de método, tres llamadas)

Espejo de la **Receta 69** (verificar identidad de artefacto). Aquélla resuelve «¿es el mismo
repo?»; ésta resuelve «¿existe el repo?». Las dos nacieron de publicar un cero falso.

**El problema.** `gh api -X GET search/repositories -f q="repo:<owner>/<name>"` devuelve
`total_count: 0` **sin error** cuando el repo es un **fork** (T94, medido 4/4) y devuelve
`total=1` sin error cuando la organización se **renombró** (T91). Los dos silencios producen la
misma conclusión falsa.

| # | Llamada | Qué resuelve | Trampa que cubre |
|---|---|---|---|
| 1 | `search/repositories -f q="repo:X fork:true"` | Si es fork, aparece con licencia, ★, push y `default_branch` | **T94** — fork invisible |
| 2 | `curl -s -o /dev/null -r 0-0 -w '%{http_code}' https://raw.githubusercontent.com/X/<br>/README.md`, iterando ramas | Existencia real, independiente del índice de búsqueda | Índice desactualizado; y **`HEAD` está bloqueado por el proxy — usar GET por rango** |
| 3 | `curl -s https://raw.githubusercontent.com/X/<br>/LICENSE` + tamaño | La licencia **real**, en bytes | **T95** (`NOASSERTION` falso 6/6), **T96** (los docs mienten), **T98** (el fork puede ser más restrictivo) |

**Notas de operación, todas pagadas con un error propio:**

- `api.github.com/repos` —que daría `fork`, licencia y `default_branch` en una llamada— está
  **denegado por el scope de esta sesión**; y `github.com` en HTML devuelve **403** por el proxy.
  El oráculo disponible es `raw.githubusercontent.com`.
- **El GET por rango devuelve `206`, no `200`.** Un verificador que compare contra `200` reporta
  todo como muerto. Pasó en este pase y costó una ronda completa.
- La rama por defecto **no** es `main`: en este plano se midieron `master` (mayoría), `develop`
  (GEP explorer y data-service), `dev` (offgridders) y `MicroGridsPy-2.1` (SESAM). Iterar
  `master main dev develop` como mínimo (T86).
- Antes de declarar un **techo de descubrimiento** en un plano, correr la consulta temática **con y
  sin `fork:true`** y comparar totales. Es el equivalente, para forks, de la auditoría de forja de
  la **Receta 66**.

---

## Receta 72 — Operación de micro-utility offline-first sobre una referencia Apache-2.0 (con sus dos advertencias dichas antes de empezar)

**Para quién.** Operador de micro-redes de pueblo —Amazonía, Caribe, África subsahariana, islas de
APAC— que factura prepago **sin conectividad garantizada** y hoy depende de una plataforma
propietaria o de planillas.

**La base.** El stack **GroundBolt / ThunderCloud** de EarthSpark International (linaje
**SparkMeter**, nacido en Les Anglais, Haití, 2012). Su metarepo
[`groundbolt-dev`](https://github.com/EarthSpark/groundbolt-dev) declara cinco componentes:

| Componente | Licencia (bytes) | Rol |
|---|---|---|
| [`thundercloud`](https://github.com/EarthSpark/thundercloud) | Apache-2.0 (11.358 B) | Webapp Flask, paquete `sparkmeter`: usuarios y roles (`operator`/`vendor`/`api`), medidores, totalizadores |
| [`sparknet-http`](https://github.com/EarthSpark/sparknet-http) | Apache-2.0 (11.358 B) | Driver de medidor (binarios + contenedor) |
| [`meter-driver-emulator`](https://github.com/EarthSpark/meter-driver-emulator) | Apache-2.0 (11.358 B) | **Emula el contrato HTTP+SSE del medidor: se desarrolla sin hardware** |
| `ansible` | Apache-2.0 (11.358 B) | Despliegue |
| [`symmetricds`](https://github.com/EarthSpark/symmetricds) | **GPL-3.0 (35.149 B)** | Sincronización **bidireccional** tierra↔nube |

**La arquitectura es el aporte.** Un código base, tres nombres: **ThunderCloud** en nube,
**GroundBolt** en la estación base en tierra, paquete `sparkmeter`. La micro-red **mide y factura
sin red de datos** y reconcilia después. Veinte pases de esta KB asumieron operación conectada
(`SCADA` 95 menciones); este plano es **offline-first**, y el prepago es la consecuencia comercial
de la misma restricción.

### Las dos advertencias, que van en la primera página de la propuesta

1. **Su propio README prohíbe producción:** *«Developer preview — not for production use… must not
   be deployed to production or used for real customer metering or billing.»* Lo que se propone es
   **una implementación de referencia del dominio** (20 contribuidores, actividad de
   sep–oct 2026), no un sistema de facturación listo. Proponer lo segundo es falsable leyendo el
   README.
2. **El stack Apache-2.0 lleva copyleft en el medio** (T99): `symmetricds` es GPL-3.0. Es
   sustituible —es sincronización de base de datos, no lógica de negocio— pero se decide al
   principio, no en la auditoría.

### El cableado mínimo para una prueba de concepto sin hardware

```
meter-driver-emulator  ──HTTP+SSE──►  thundercloud (sparkmeter, Flask)
   (--profile driver-emulator)              │
                                            ├─► uv run flask meter create -s <serial>
                                            ├─► uv run flask user create -r operator
                                            ▼
                                   Postgres local  ◄──sync──►  (nube)
                                                   symmetricds  ⚠ GPL-3.0
```

Reemplazar el emulador por `sparknet-http` (`--profile driver-sparknet`) cuando haya medidor real.

### Dónde engancha con la Receta 70

La 70 produce **el plan**: qué comunidad recibe mini-red. La 72 opera **lo construido**: medición,
prepago y conciliación. Juntas cubren el ciclo que un ministerio y un operador compran por
separado — y el puente entre ambas es el `cluster` de OnSSET, que es la unidad de planificación en
la 70 y el **sitio** en la 72.

## Receta 73 — Expediente de comunidad energética regulatorio-primero, sobre OptimCE Apache-2.0

**Para quién:** una comunidad energética (o su federación) que debe **liquidar reparto entre
miembros y acreditarlo ante el regulador**. EMEA por obligación legal (Art. 15a de la Directiva
(UE) 2024/1711), LATAM por regulación propia (CREG 101 072 de 2025 en Colombia, 589 comunidades
implantadas a julio de 2026), NA por esquema estatal (VDER en NY, virtual net metering en IL).

**Por qué este cableado y no otro:** el entregable que esta KB identificó **cuatro veces por
caminos independientes** —el expediente: método, linaje de datos, evaluación— **ya tiene
implementación de referencia open source**, y es `administrative-document`. No hay que diseñarla.

```
[ Medición ]
  OptimCE/live-data (Apache-2.0)  ──> series por punto de suministro, período de 15 min
            │
            ▼
[ Reparto — el núcleo regulatorio ]
  OptimCE/allocation-key-generation (Apache-2.0)   ──> clave de reparto vigente
  OptimCE/allocation-key-simulation (Apache-2.0)   ──> contrafactual: autoconsumo,
                                                        excedente, autosuficiencia,
                                                        tasa de compartición
            │
            ▼
[ Dinero y miembros ]
  OptimCE/billing (Apache-2.0)        ──> factura por miembro
  OptimCE/crm-backend + crm-frontend  ──> alta, baja, contrato, histórico de pertenencia
            │
            ▼
[ Expediente ]
  OptimCE/administrative-document (Apache-2.0) ──> dossier + formularios del regulador
            │
            ▼
[ LLM — redacta, NO calcula ]
  Narrativa del expediente, resumen por miembro, respuesta a observaciones del regulador
```

**La compuerta determinista, y es la misma forma que las Recetas 49/65/70:** toda cifra del
expediente **debe resolverse a una clave de reparto emitida por `allocation-key-generation` sobre
un período de 15 minutos identificable**. Si una cifra de la narrativa no se puede trazar a un
período y una clave, **el expediente no compila**. El LLM no tiene permiso de aritmética: recibe
tablas ya liquidadas y produce prosa.

**Las tres advertencias que hay que decir antes de cotizar:**
1. **OptimCE es específico del CWaPE belga.** Lo portable es la arquitectura y el modelo de datos;
   **el motor de liquidación se reescribe** por jurisdicción. Europa reparte con clave sobre 15
   min; NA acredita con VDER/NEM sobre tarifa; Colombia distingue **AGRC** de **GDC**, que son dos
   reglas, no dos nombres.
2. **Dos excepciones de licencia dentro de repos Apache-2.0** (T99): los formularios CWaPE en
   blanco de `administrative-document` son del regulador y **no** están cubiertos por la concesión;
   los datos de `dso-lookup` son **CC BY 4.0**, no Apache.
3. **El CRM existe y es real, pero es de comunidad, no de utility.** La conclusión de esta KB
   —«no hay ERP/CRM de utility abierto», diez pases— **sigue en pie**; lo que cambia es que para
   *comunidad energética* sí hay.

## Receta 74 — Banco de pruebas de diseño de mercado local con el agente **reimplementado**, no importado

**El problema que resuelve es legal antes que técnico.** El plano P2P tiene cinco artefactos
agénticos de 2026 y **ninguno con licencia** (T102/T105): sin archivo de licencia, un repo es
«todos los derechos reservados» y **no se puede copiar ni como referencia de código**. La idea, en
cambio, está publicada. Entonces: **se reimplementa la idea sobre base permisiva.**

```
[ Simulador — MIT ]
  tum-ens/HAMLET (MIT, 1.139 B)
    · agentes económicos, time-series integradas (carga, PV, viento, bomba de calor, EV)
    · intercambiables: algoritmo de clearing, estrategia de puja, estrategia de control
            │
            ├──> [ Mecanismos comparables — MIT ]
            │      kiedanski/pymarket (MIT, 1.073 B)  · subasta doble, P2P clearing
            │      ⚠ Pre-Alpha declarado por el paquete: usar para comparar diseños,
            │         no como motor de producción
            │
            ▼
[ Agente LLM — escrito por nosotros, evaluado contra baseline ]
  Rol ÚNICO: generar y ajustar estrategias de puja, como módulo enchufable de HAMLET
  Baselines obligatorios: aleatorio, bandit, y la estrategia nativa de HAMLET
            │
            ▼
[ Veredicto ]
  ¿El agente mejora bienestar/coste/equidad contra baseline, en el MISMO escenario?
  Si no hay mejora medida contra baseline nativo, no hay producto: hay demo.
```

**Trazabilidad honesta de la idea:** la literatura que inspira esto (puja estratégica con LLM en
subasta doble repetida; *fairness shaping* guiado por LLM sobre MARL; workflow experto con
LangGraph) está **listada por buscador y no verificada a nivel de documento**, porque `arxiv.org`
está bloqueado en esta sesión. Se citan como **pistas con identificador**. Lo verificado es el
estado de licencia de sus repos, y es lo que obliga a reimplementar.

**Lo que NO se hace:** no se usa `nrgise-open` como simulador alternativo, aunque sea el repo más
estrellado del plano (59★). Es **CC BY-NC-SA 4.0**: el `NC` excluye el uso comercial y **no se
aísla por proceso** como se aísla la GPL (T106). Para un cliente comercial está fuera, y conviene
decirlo en la primera conversación en lugar de descubrirlo en la due diligence.

## Receta 75 — Dimensionamiento por miembro que alimenta la clave de reparto (BREOS BSD-3 → OptimCE)

**Pregunta de negocio:** antes de constituir la comunidad, *¿cuánto PV y cuánta batería pone cada
miembro, y cómo cambia el reparto según lo que ponga?* Es la pregunta de la que depende la
suscripción, y se puede contestar con dos componentes permisivos.

```
[ Por miembro — BSD-3-Clause ]
  Str4vinci/breos (1.526 B, PyPI 0.8.1 Beta, sobre pvlib)
    · entrada: ubicación, nº de módulos, consumo anual, kWh de batería, presets de coste/emisiones
    · salida (JSON completo con --output): PV entregada, autoconsumo, importación/exportación,
      independencia de red, VAN, payback descontado, envejecimiento de batería
            │
            ▼
[ Agregación de comunidad — Apache-2.0 ]
  OptimCE/allocation-key-simulation ──> clave candidata + autoconsumo, excedente,
                                        autosuficiencia y tasa de compartición del colectivo
            │
            ▼
[ Decisión ]
  Tabla comparativa: configuración por miembro × clave de reparto resultante
  → se lleva a la asamblea de la comunidad, que es quien decide
            │
            ▼
[ LLM ]  Explica a cada miembro, en su idioma, qué gana con cada opción
         (OptimCE ya trae EN/FR/DE/NL y traducción en Weblate)
```

**La advertencia que impide una propuesta falsable:** el **autoconsumo colectivo (ACC) de BREOS es
un issue abierto (#421, oct-2026)**, no una funcionalidad. Su plan declarado arranca con
coeficientes **fijos y proporcionales** y deja el **reparto dinámico** como modo experimental
posterior, con libro de liquidación de 15 minutos. **Por eso el reparto lo hace OptimCE y el
dimensionamiento lo hace BREOS**: cada uno en lo que tiene liberado. Si alguien propone BREOS como
motor de reparto colectivo hoy, se cae abriendo el issue.

**Nota de instalación (T100):** BREOS se instala desde PyPI (`pip install breos`, 0.8.1) y eso es
correcto; **HAMLET no** — `pip install hamlet` trae un proyecto GPLv3 ajeno llamado igual. HAMLET
se instala desde el repo con su `uv.lock`. Verificar siempre que el paquete y el repo son el mismo
proyecto antes de escribir una línea de instalación en una propuesta.

## Receta 76 — Banco de cribado de diseño flotante sobre la cadena del laboratorio, con la frontera de certificación escrita en la portada

**Para qué sirve:** un promotor con un área marina adjudicada necesita cribar decenas de
configuraciones (profundidad, tipo de plataforma, fondeo, potencia unitaria, distancia a costa)
antes de contratar al certificador. Hoy eso se hace en Excel más licencias propietarias por puesto.

**Por qué se puede proponer:** la cadena ya está **integrada por el propio laboratorio** y publicada
con la misma licencia permisiva. Globant no integra física; integra lo de arriba.

| Función | Pieza | Licencia |
|---|---|---|
| Orquestación y sistemas | [NLRWindSystems/WISDEM](https://github.com/NLRWindSystems/WISDEM) | **Apache-2.0** |
| Flotante + control acoplados | [NLRWindSystems/WEIS](https://github.com/NLRWindSystems/WEIS) | **Apache-2.0** |
| Dinámica en frecuencia | [NLRWindSystems/RAFT](https://github.com/NLRWindSystems/RAFT) | **Apache-2.0** |
| Fondeo cuasi-estático | [NatLabRockies/MoorPy](https://github.com/NatLabRockies/MoorPy) | **BSD-3-Clause** |
| Difracción-radiación del casco | [capytaine/capytaine](https://github.com/capytaine/capytaine) | **Apache-2.0** |
| Arreglo completo | [NLRWindSystems/FAD-Toolset](https://github.com/NLRWindSystems/FAD-Toolset) | **BSD-3-Clause** |

### El cableado, concreto

1. `capytaine` resuelve los coeficientes hidrodinámicos del casco → se cachean por geometría.
2. `MoorPy` resuelve el fondeo cuasi-estático de cada configuración de líneas.
3. `RAFT` toma (1) y (2) y da respuesta en dominio de frecuencia — **barato por escenario**, que es
   lo que hace viable cribar cientos.
4. `WEIS` se reserva para los **finalistas**: acopla control y aeroelasticidad, y cuesta órdenes de
   magnitud más por corrida.
5. `FAD-Toolset` escala del flotador único al **arreglo**, donde aparecen interacción de estelas y
   trazado de fondeo compartido.
6. La capa de Globant: catálogo de escenarios, versionado de supuestos, ejecución distribuida,
   comparación y **trazabilidad de qué versión de qué modelo produjo cada número**.

### La compuerta, que es lo que hace vendible la receta

**Ningún número sale del banco sin la terna `(repo, commit, versión de supuestos)` adjunta.** Si no
se puede reproducir, no se publica. Es la misma compuerta que la Receta 73 aplicó al expediente de
comunidad energética.

### Lo que esta receta **no** promete

- ❌ **No produce un expediente de certificación.** Ver T113: DNV y similares aceptan hoy WAMIT /
  AQWA / OrcaFlex. Esto criba y optimiza; **no** certifica. Va en la portada de la propuesta, no en
  el anexo.
- ❌ No sustituye ensayo de canal ni medición de recurso in situ.
- ❌ No se usa `aqwa-h00-mcp` ni ningún envoltorio de motor propietario: convertiría un entregable
  abierto en una dependencia comercial con fachada MIT.

## Receta 77 — Agente de ventana meteorológica y decisión de buque sobre O&M abierto (el hueco agéntico del plano)

**Para qué sirve:** el coste marino lo domina el **buque**, no la máquina. Decidir si una ventana
de 14 horas alcanza para una intervención, con qué embarcación y a qué coste de penalización, es
una decisión diaria, repetitiva, cara y **hoy sin capa agéntica abierta** (`total_count` 0).

| Función | Pieza | Licencia |
|---|---|---|
| Simulación de O&M, flota y colas | [NLRWindSystems/WOMBAT](https://github.com/NLRWindSystems/WOMBAT) | **Apache-2.0** |
| Coste de instalación y movilización | [NLRWindSystems/ORBIT](https://github.com/NLRWindSystems/ORBIT) | **Apache-2.0** |
| Ciclo de vida que encadena ambos + FLORIS | [NatLabRockies/WAVES](https://github.com/NatLabRockies/WAVES) | **Apache-2.0** |
| Mareas y corrientes (dato gratuito) | [GClunies/noaa_coops](https://github.com/GClunies/noaa_coops) | **Apache-2.0** |
| QC de series de recurso, con TS del IEC | [MHKiT-Software/MHKiT-Python](https://github.com/MHKiT-Software/MHKiT-Python) | **BSD-3-Clause** |
| Punto de partida de interfaz de mando | [TheAlphaOffshoreCode/ocean-command](https://github.com/TheAlphaOffshoreCode/ocean-command) | **MIT** |

### El cableado, concreto

`noaa_coops` trae marea y corriente → `MHKiT-Python` aplica el QC **según las especificaciones
técnicas del IEC**, que es lo que hace defendible la serie → `WOMBAT` simula la operación con la
flota y las restricciones reales → `ORBIT` aporta coste de movilización → el **LLM redacta la
recomendación y su justificación, y no calcula la ventana**. `ocean-command` da el esqueleto MIT de
la interfaz en vez de partir de cero.

### La compuerta

**El LLM no decide la ventana: la ventana la decide el simulador.** El agente redacta, compara
alternativas y explica el porqué, y toda cifra debe resolverse a una corrida identificable de
`WOMBAT` con su semilla y su serie meteorológica, o la recomendación no se emite. Es la gramática
de la Receta 73 — *el LLM redacta y no calcula* — trasladada al mar.

### Lo que esta receta **no** promete

- ❌ **No emite una decisión de zarpe.** La responsabilidad de despacho es del capitán y del
  responsable de seguridad marítima. El agente propone y documenta; una persona cualificada firma.
- ❌ No usa pronóstico propietario sin contrato: `noaa_coops` cubre marea y corriente de EE. UU.,
  **no** oleaje ni viento globales. Para otra región hay que resolver la fuente **antes** de
  prometer la receta.
- ❌ No se propone en LATAM como está: ver la Receta 78.

## Receta 78 — Lo que se puede prometer en Brasil hoy, que **no** es la Receta 76

**El problema que la hace necesaria:** Brasil tiene el marco (Lei 15.097/2025), el recurso y la
primera subasta prevista hacia 2027, y **cero software open source propio en este plano**. Las 23
piezas permisivas de este pase vienen de laboratorios de **North America**, de **EMEA**
(`capytaine`, reescritura de Nemoh/ECN) y de **APAC** (`SMI-Lab-Inha`, Corea del Sur). La búsqueda
regional no devolvió un solo repo marino de origen latinoamericano.

**Lo que NO se puede prometer todavía, y por qué:** la Receta 76 asume una decisión de **diseño**,
y en Brasil aún no hay áreas adjudicadas que diseñar. La subasta se espera ~2027 y la
reglamentación secundaria sigue escribiéndose.

**Lo que sí se puede entregar hoy**, y es trabajo real de 2026, no de 2027:

| Función | Pieza | Licencia | Qué entrega |
|---|---|---|---|
| Cribado de emplazamiento | [NLRWindSystems/ORBIT](https://github.com/NLRWindSystems/ORBIT) | **Apache-2.0** | Coste de instalación por distancia y profundidad, **contra la regla de las 12 millas náuticas** |
| Viabilidad de arreglo | [NLRWindSystems/FAD-Toolset](https://github.com/NLRWindSystems/FAD-Toolset) | **BSD-3-Clause** | Cuántas unidades caben en un polígono candidato |
| QC de recurso | [MHKiT-Software/MHKiT-Python](https://github.com/MHKiT-Software/MHKiT-Python) | **BSD-3-Clause** | Serie de recurso defendible **con norma IEC dentro** |

### El cableado y la compuerta

El entregable es un **expediente de candidatura de área**: polígonos, distancia mínima legal,
profundidad, coste relativo de instalación y recurso con QC trazable — construido para que, cuando
abra la subasta, el cliente llegue con la tarea hecha en vez de empezarla.

**La compuerta regulatoria:** toda cifra de distancia debe resolverse contra el texto de la
resolución del CNPE de 2026, **citado con su número**. ⚠️ Las fuentes consultadas **discrepan en la
fecha** de esa resolución (1-abr-2026 vs 1-may-2026); la discrepancia se registra y **se resuelve
contra el Diário Oficial antes de firmar nada**, no contra prensa sectorial.

### Lo que esta receta **no** promete

- ❌ No promete un calendario de subasta: ~2027 es **expectativa de mercado**, no fecha publicada.
- ❌ No adopta las cifras de 697 GW de potencial ni de US$180.000 M de PIB: provienen de fuentes
  promocionales y **no se citan en un entregable**.
- ❌ No asume que la regla de las 12 millas náuticas es definitiva: es **inicial** por el propio
  texto, y la reglamentación secundaria sigue abierta.

## Receta 79 — Expediente de equivalencia MRV de metano para importar a la UE (la puerta del 2027-01-01)

**No es un simulador: es una cadena de evidencia.** El entregable es el expediente con el que un
**importador europeo** demuestra que su proveedor tiene MRV equivalente al régimen de la UE, que es
la obligación que cae el **2027-01-01** sobre contratos firmados o renovados después del
**2024-08-04** (ver `intel/market.md` → EMEA pase 24).

**Cableado, en orden:**

1. **Ingesta de la planta — `ScottDuncanAI/PID-to-Knowledge-Graph` (MIT, 1.083 B, 487★).** Los P&ID
   del activo, incluidos **escaneados**, entran y salen como grafo de equipos, líneas e
   instrumentos. De ahí se extrae el **inventario de equipos potencialmente emisores** (venteos,
   sellos, antorchas, tanques, compresores) en lugar de transcribirlo a mano.
2. **Compuerta determinista, y va aquí, no al final.** Cada nodo del grafo debe traer un **número de
   *tag*** que haga *match* exacto contra el registro de equipos del activo. **El que no coincide se
   pone en cuarentena para revisión humana; no se acepta.** Métrica correcta: **precisión en la
   extracción de *tags*, no recall** — un *tag* inventado **fabrica un activo que el regulador va a
   pedir inspeccionar**, y eso es peor que un activo omitido, que se detecta en conciliación.
3. **Composición y caudal del gas — `equinor/neqsim` / `neqsim-python` (Apache-2.0).** Los cálculos
   de *flash* y equilibrio de fases dan la composición de gas venteado o liberado en cada corriente,
   que es lo que convierte un caudal medido en un número de metano defendible.
4. **Propiedades de respaldo — `CoolProp` (MIT) + `CalebBell/thermo` (MIT).** Para corrientes que
   NeqSim no cubra y para contrastar: **dos motores independientes sobre la misma corriente es el
   argumento de robustez** que pide un verificador.
5. **Redacción — LLM, al final y sólo al final.** Produce el expediente en la estructura que pide el
   régimen (y, para GNL, en la estructura de **OGMP 2.0 Nivel 5 con verificación**, que es la vía
   alternativa admitida).

**Regla de compilación, idéntica en espíritu a la Receta 70:** **toda cifra del expediente debe
resolverse a (a) un registro de medición con fecha y equipo, o (b) una entrada de cálculo de NeqSim
reproducible. Si una cifra no resuelve a una de las dos, el expediente no compila.** El LLM redacta;
no origina números.

**Quién revisa:** la mesa de cumplimiento de un importador europeo y, detrás, un verificador
independiente. Ambos exigen trazabilidad de método — la ventaja estructural de una cadena abierta
sobre un modelo propietario, igual que el pase 21 lo encontró con el BID y las subastas SISOL.

**Las cuatro negativas, escritas antes de vender:**

- ❌ **No se cita ninguna fecha del Reglamento como texto legal verificado.** Todo el régimen de
  metano de este pase viene de **circulares de despachos y resúmenes secundarios**:
  `energy.ec.europa.eu` y `eur-lex.europa.eu` **no resuelven en esta sesión**. En una propuesta se
  cita como «sujeto a confirmación contra el Diario Oficial», y alguien lee el DOUE antes de firmar.
- ❌ **No se promete que la recomendación de gracia elimine el trabajo.** La Comisión recomienda no
  multar en **2027-2029** salvo fraude, pero **es no vinculante y la obligación sigue vigente**:
  reduce la multa, no el deber. Un cliente que lea «hay gracia hasta 2029» y cancele el proyecto
  está leyendo mal, y conviene decírselo por escrito.
- ❌ **No se promete medición.** Esta receta construye el **expediente** a partir de mediciones que
  el activo ya hace o va a hacer; no instala instrumentación ni sustituye una campaña de medición
  directa.
- ❌ **No se usa `OGMP methane emissions reporting` como punto de partida de software: devuelve 0
  repos.** No hay nada abierto que implemente el reporte; la estructura se construye.

**Falsador pre-registrado:** si la UE aprueba el retraso de un año que pidió Francia, la fecha se
mueve pero **la cadena de evidencia no cambia**, porque el deber de «esfuerzos razonables» ya está
vigente para los contratos antiguos. La receta muere sólo si una revisión elimina el requisito de
equivalencia, no si lo posterga.

## Receta 80 — Gemelo termodinámico de una unidad de proceso con **ruta de distribución 100 % permisiva** (y la costura que lo decide)

**El problema real:** el mejor simulador abierto del plano (**DWSIM, GPL-3.0**) no se puede enlazar
en un entregable que el cliente quiera redistribuir o incorporar a su producto. La receta resuelve
eso con una costura explícita, no con una renuncia.

**Ruta distribuible — las cinco piezas y sus licencias leídas en bytes:**

| Pieza | Licencia | Papel |
|-------|----------|-------|
| `CoolProp/CoolProp` | MIT (1.103 B) | Propiedades termofísicas de fluidos puros y mezclas |
| `CalebBell/thermo` + `chemicals` + `fluids` + `ht` | MIT (1.122 / 1.127 / 1.090 / 1.085 B) | Equilibrio de fases, banco de propiedades, hidráulica, transferencia de calor |
| `Cantera/cantera` | BSD-3-Clause (1.796 B) | Cinética de reacción donde haya conversión química |
| `IDAES/idaes-pse` sobre `Pyomo` | BSD-3-Clause (2.877 B) | **La pieza que convierte librerías en problema optimizable**: flowsheet, restricciones y función objetivo |
| `equinor/neqsim-python` | Apache-2.0 (11.357 B) | Sustituye la capa de propiedades cuando el fluido es **gas natural** |

🔴 **LA COSTURA QUE DECIDE LA LICENCIA, Y ES TODA LA RECETA:** **DWSIM se usa, y se usa mucho, pero
sólo como banco de validación interactivo, ejecutado como PROCESO SEPARADO, intercambiando ficheros
de caso y resultados — nunca enlazado, nunca importado, nunca empaquetado con el entregable.** El
ingeniero compara el flowsheet de IDAES contra el de DWSIM en pantalla; el artefacto que se entrega
no contiene una línea de GPL. Es la regla de arquitectura de esta KB —aislar el copyleft por
proceso— aplicada con la frontera dicha en nombres de repositorio concretos.

**Secuencia de trabajo:**

1. Alcance de la unidad (una columna, un tren de compresión, un intercambiador crítico), tomado del
   grafo de la Receta 81 para no discutir el alcance con un P&ID en papel.
2. Modelo de propiedades elegido y **justificado por contraste entre dos motores** (CoolProp vs
   thermo, o NeqSim vs CoolProp en gas): la discrepancia entre ambos se documenta como banda de
   incertidumbre, no se promedia.
3. Flowsheet en IDAES, con la función objetivo del cliente (rendimiento, energía por tonelada,
   margen de la corriente).
4. Validación contra DWSIM y, si existe, contra datos de planta reconciliados.
5. Entrega: código permisivo + el informe de contraste + los casos de DWSIM **como material de
   referencia separado**, señalado como GPL-3.0.

**Las negativas:**

- ❌ **No se propone sustituir un simulador comercial certificado.** T113 ya está escrito para este
  caso: software abierto ≠ software aceptado por la certificadora, y el alcance honesto —«cribado,
  modelado y optimización, no certificación»— se declara **en la primera página**.
- ❌ **No se promete control en lazo cerrado.** El control avanzado de procesos quedó medido en
  **cero real** (T121) y NERC trata la IA como apoyo a la decisión, no como controlador.
- ❌ **No se usa `Metroscope-dev/metroscope-modeling-library` como base**: es **Modelica License 2**,
  obliga a licenciar derivados bajo ML2 y no está aprobada por OSI (T118). Como **referencia de
  modelado** es excelente; como base de un entregable, no.

## Receta 81 — De P&ID escaneado a grafo de activos, con la compuerta de *tags* por delante

**La receta de ingesta de la que dependen las dos anteriores, y la única del plano con un agente de
dominio fuerte detrás.**

1. **`ScottDuncanAI/PID-to-Knowledge-Graph` (MIT, 487★, 108 forks, push 2026-11-26)** como frente de
   ingesta. Acepta PDF digital **y escaneado**, que es el formato real en que vive la documentación
   de una planta de treinta años. Se distribuye como **skill de Claude**, lo que lo hace integrable
   sin construir servidor.
2. **Compuerta determinista de *tags*** (la misma del paso 2 de la Receta 79, y se repite porque es
   donde fallan estos proyectos): *match* exacto contra el registro de equipos; lo no coincidente va
   a cuarentena humana. **Precisión por encima de recall.**
3. **Salida en dos direcciones:** el inventario de equipos emisores alimenta el expediente de la
   Receta 79; la topología de líneas y unidades **fija el alcance** del flowsheet de la Receta 80.
4. **Reconciliación con el histórico de planta** donde exista, para que el grafo no sea sólo lo que
   dice el papel: un P&ID desactualizado es la norma, no la excepción, y la diferencia entre papel y
   dato es en sí un entregable que el cliente valora.

**Por qué esta receta tiene el mejor caso de negocio del plano en LATAM:** en una planta con
utilización del **42-60 %** por paradas de unidades, fugas e incendios —el perfil medido de Dos
Bocas— **el inventario fiable de equipos y su estado vale más que cualquier optimización de
margen**. En una planta que ya corre al 98 % (Petrobras) la misma receta se vende al revés: como
preparación de la parada de mantenimiento programada.

**Las negativas:**

- ❌ **No se promete extracción sin revisión humana.** La compuerta existe precisamente porque el
  modo de fallo es un *tag* inventado.
- ❌ **No se propone `wdh282002/dwsim-mcp` en producción**: existe y por eso está tabulado, pero es
  **GPL-3.0, 1★, autor único y último push 2026-08-30**. Es prueba de que el patrón es posible, no
  un componente.
- ❌ **No se parte de `refinery optimization linear programming`, `digital twin refinery plant` ni
  `pipeline integrity`**: los tres están medidos en cero o en trabajo de estudiante sin licencia.

## Actualización del pase 24 (2026-11-30) a «qué **no** proponer»

- ❌ **Un optimizador LP de refino o de *blending* «basado en open source».** Medido:
  `refinery optimization linear programming` devuelve **4 repos, los cuatro sin archivo de licencia
  y con techo de 1★**. No hay base; se construye desde IDAES/Pyomo y se cotiza como desarrollo.
- ❌ **Control avanzado de procesos o sensores virtuales abiertos.** `advanced process control soft
  sensor industrial` devuelve `total=1` **y ese único resultado es un fichero de configuración de
  OpenWrt con 373★** (T121). Cero real.
- ❌ **Cualquier cosa «basada en Metroscope»** sin resolver antes la **Modelica License 2** (T118).
- ❌ **Presentar `tpt-solutions/tpt-process` como MIT.** Su propia descripción lo dice; **el archivo
  es Apache-2.0** (11.357 B) y la API coincide con el archivo (T96).
- ❌ **Citar las fechas del Reglamento de Metano de la UE como verificadas.** Son secundarias:
  `energy.ec.europa.eu` no resuelve en esta sesión. Se citan con la reserva o se leen en el DOUE.
- ❌ **Afirmar que no existe software asiático en este plano sin la reserva del instrumento.** La
  medición se hizo sobre el índice de GitHub **en inglés**; «cero asiático» es cero en ese
  instrumento (ver hueco declarado en APAC).

---

## Receta 82 — Descubrir un stack entero a partir de **un** repo: `topic:` → `user:<dueño>`

**Problema.** Esta KB declaró «capa agéntica en cero» seis pases seguidos en planos donde el
artefacto existía. En este pase la causa quedó medida: `LCA agent LLM life cycle assessment`
devuelve **`total_count` 0** mientras `tiangong-lca/mcp` existe con 9★ y su descripción dice
*«MCP server connecting AI agents to TianGong LCA database»* (T127). El texto libre hace **AND**,
así que **cada término «preciso» que se añade aumenta la probabilidad del cero**.

**La cadena que funciona, en este orden exacto:**

1. **`topic:<termino-verboso>`** — nunca el acrónimo. `topic:life-cycle-assessment` (175, limpio)
   contra `topic:lca` (215, ~33 % de contaminación en cabecera, **cinco** significados distintos,
   T125). Si el dominio tiene un acrónimo de 3 letras, **asumir que colisiona** y buscar el
   tópico largo.
2. **Abrir los resultados, no el contador** (T121). De los 30 primeros de `topic:lca`, los **2
   primeros** eran taxonomía del NCBI y programación competitiva.
3. **Tomar el primer repo del dominio y enumerar a su dueño:**
   `search/repositories?q=user:<dueño>+fork:true`. Aquí `tiangong-lca/data` (67★) llevó a
   **21 repos**, y `Laboratory-for-Energy-Systems-Analysis/trails` (11★) a **22 repos** que la KB
   no tenía.
   ⚠️ **`orgs/<org>/repos` está bloqueado en esta sesión** (403, *sessions are bound to their
   configured repositories*): usar `search/repositories` con `user:`, **no** el endpoint de
   organización.
4. **`fork:true` siempre** (T94): el índice excluye forks por defecto y `repo:` no lo exceptúa.
5. **Comprobar si la dirección es la canónica** antes de tabular (T126): comparar **SHA de `HEAD`**
   entre la dirección vieja y la nueva. Un **`422`** en `repo:<owner>/<name>` suele significar
   **renombrado**, no inexistente.

**Esta receta es la generalización, confirmada en una segunda industria, de la regla que el pase 18
de automotive dejó escrita** (*«`org:dvsa` debería ser una pata estándar antes de declarar vacío un
tier»*) — y aquí el dueño no era un regulador sino **una universidad**. La forma general:
**la institución que opera el régimen, o que publica el dato de referencia, suele publicar el
código, y nunca aparece buscando «vendors» ni «frameworks».**

---

## Receta 83 — La tonelada que debe declararse en **dos regímenes a la vez**: acero chino importado a la UE

**El caso de negocio, con fechas reales y las dos puntas medidas.** Una acería china está desde
2026 dentro del **ETS nacional** (acero incorporado con 232 acerías, umbral 26.000 t CO₂e/año,
asignación gratuita **por intensidad**, precio ~94,40 CNY/t al 2026-09-04) **y** su producto
exportado a la UE cae bajo **CBAM en régimen definitivo desde el 2026-01-01**, cuya primera
declaración anual cubre 2026 y **vence el 2027-09-30**. **El mismo acero necesita dos números de
carbono calculados con dos metodologías y defendibles ante dos autoridades.**

**Lo que se compone, y por qué cada pieza:**

| Pieza | Repo | Licencia | Papel |
|---|---|---|---|
| Inventario de procesos unitarios **chinos** | [tiangong-lca/data](https://github.com/tiangong-lca/data) | **MIT**, 1.064 B | **La única base de inventario permisiva que cubre procesos chinos.** ecoinvent cubre el mundo pero es de pago |
| Esquema y validación | [tiangong-lca/tidas-toolkit](https://github.com/tiangong-lca/tidas-toolkit) + [tidas-spec](https://github.com/tiangong-lca/tidas-spec) | **MIT**, 1.069 B | TIDAS valida y convierte contra **ILCD**, que es el formato que entiende el lado europeo |
| **Motor de cálculo** | [brightway25](https://github.com/brightway-lca/brightway25) + [brightway2-calc](https://github.com/brightway-lca/brightway2-calc) | **BSD-3** | 🔴 **Se usa éste y NO el `worker` de TianGong, que no tiene licencia (T128).** Es la decisión que hace el stack redistribuible |
| Incertidumbre | [stats_arrays](https://github.com/brightway-lca/stats_arrays) | **BSD-3** | Monte Carlo: el rango es parte del entregable, no un extra |
| Asignación multifuncional | [multifunctional](https://github.com/brightway-lca/multifunctional) | **BSD-3** | Coque, escoria y gas de alto horno son coproductos: **la asignación es la mitad del número** y es el punto más disputado |
| Intercambio con el cliente europeo | [wbcsd/pact-conformance-service](https://github.com/wbcsd/pact-conformance-service) | **MIT**, 1.107 B | Comprobar conformidad del PCF contra la *Technical Specification v3.0.3* |
| Agente | [tiangong-lca/mcp](https://github.com/tiangong-lca/mcp) | **MIT**, 1.063 B | El agente entra **por MCP**, no raspando la UI |

**Cómo se cablea.** `tidas-toolkit` valida y exporta el inventario TIDAS→ILCD; `brightway2-io` lo
importa a un proyecto Brightway; `brightway2-calc` resuelve la matriz con `stats_arrays` para dar
**valor central + intervalo**; `multifunctional` fija y **documenta** la regla de asignación; el
resultado se publica como PCF por la API PACT y se valida con `pact-conformance-service`. El
agente, vía `tiangong-lca/mcp`, hace **recuperación y redacción del expediente**, no el cálculo.

**Las cuatro negativas, que son parte de la receta:**

1. 🔴 **No usar `tiangong-lca/worker` ni `database` ni `agent-skills`**: sin licencia verificada
   con 24 sondas y segundo oráculo. Se leen como **referencia de diseño**; no entran en el
   entregable.
2. 🔴 **No empaquetar el texto de la especificación PACT** en el entregable: su licencia concede
   reproducción **sólo no comercial** y es **non-sublicensable** (T124). **Se enlaza.**
3. ⚠️ **No prometer equivalencia regulatoria entre el ETS chino y CBAM.** Son metodologías
   distintas y la asignación gratuita por intensidad china **no** es un precio pagado en el sentido
   de CBAM. El entregable produce **dos números trazables**, no una conversión.
4. ⚠️ **No citar como verificados**: el umbral de 50 t de CBAM aplicado a electricidad e hidrógeno
   (**fuentes en conflicto directo**, y es justo el caso de energy), el calendario de certificados
   de 2027, ni la cobertura exacta del ETS chino (60/65/70 % según fuente). **Se citan con la
   discrepancia a la vista.**

---

## Receta 84 — Reproducibilidad auditable del número que el cliente **ya presentó** (el caso NA, ventana de 12 meses)

**El caso.** Un declarante de **California SB 253** entregó sus **Alcances 1 y 2** el
**2026-11-10** —primera fecha real del régimen, con el reglamento de CARB en vigor desde el
2026-10-12— casi con certeza en hoja de cálculo. El **2026-11-09** el Noveno Circuito mantuvo
Alcance 1 y 2, **devolvió el Alcance 3** al tribunal de instancia y lo desplazó a **2027**
⚠️ (medida cautelar preliminar, **no** sentencia de fondo: así se cita).

**Por qué es un engagement y no una herramienta.** El Alcance 3 no es «más contabilidad»: es
**modelado de cadena de suministro**, que es exactamente ACV. El cliente tiene **12 meses** y un
número ya presentado que ahora debe poder **reproducir y defender**.

**Composición, toda en licencia redistribuible:**

| Pieza | Repo | Licencia | Papel |
|---|---|---|---|
| Modelo paramétrico | [oie-mines-paristech/lca_algebraic](https://github.com/oie-mines-paristech/lca_algebraic) | **BSD-2**, 1.331 B | Expresa el inventario como **fórmula con parámetros**: cambiar un supuesto es cambiar un número, no rehacer el modelo |
| Motor + incertidumbre | [brightway25](https://github.com/brightway-lca/brightway25), [stats_arrays](https://github.com/brightway-lca/stats_arrays) | **BSD-3** | Resultado con intervalo |
| ETL entre versiones | [randonneur](https://github.com/brightway-lca/randonneur) | **MIT** | Que el número de 2026 siga reproduciéndose cuando la base cambie de versión en 2027 |
| Salida de la herramienta propietaria | [bw_simapro_csv](https://github.com/brightway-lca/bw_simapro_csv) | **MIT** | Si el cliente ya pagó **SimaPro**, su CSV entra sin rehacer el inventario |
| Escenario futuro | [polca/premise](https://github.com/polca/premise) | **BSD-3**, 1.569 B | Acopla escenarios **IAM** para proyectar la huella de la red y del mix a futuro |
| Flota y logística | [.../carculator](https://github.com/Laboratory-for-Energy-Systems-Analysis/carculator) + [carculator_truck](https://github.com/Laboratory-for-Energy-Systems-Analysis/carculator_truck) | **BSD-3** | Alcance 3 de transporte **sin construir el modelo de vehículo** |
| Validación humana | [activity-browser](https://github.com/LCA-ActivityBrowser/activity-browser) | ⚠️ **LGPL-3.0** | 🔴 **Banco de inspección en proceso separado, NUNCA enlazado en el producto** — misma costura que la Receta 80 usó para DWSIM (T129) |

**Dónde entra el agente, y dónde no.** Entra en: (a) **normalizar facturas y datos de proveedor**
hacia el esquema de inventario; (b) **buscar y proponer** el proceso de la base que corresponde a
cada compra, **con la cita del dataset**; (c) **redactar el expediente** de método y supuestos.
**No entra en:** elegir la regla de asignación, ni fijar el factor de emisión final. Esas dos son
**juicio metodológico auditable** y van firmadas por una persona.

🔴 **La compuerta, que aquí es de precisión y no de recall** —misma lógica que la Receta 81 aplicó
a los *tags* de P&ID—: **un emparejamiento inventado entre una compra y un proceso de inventario
fabrica una emisión que la empresa declarará ante un regulador que ya la tiene en su registro.**
Toda propuesta del agente sin cita verificable del dataset se **descarta**, no se corrige.

⚠️ **Y el límite del dato:** la ruta de cálculo completa es permisiva y redistribuible, **pero
ecoinvent es de pago** y `ecoinvent_interface` (**MIT**, 1.131 B) es un cliente *no oficial* que
necesita credencial del cliente. **Eso se dice en la propuesta, antes de firmar**, no después.

## Nota de numeración del pase 26 (2026-12-01)

Las recetas de este pase se numeran **85-88**, desde el **máximo numérico real** del archivo,
obtenido con `grep -ohE '^#{2,3} Receta [0-9]+' compose/patterns.md | grep -oE '[0-9]+' | sort -n | tail -1`
⇒ **84**. (`tail -3` sin `sort -n` devuelve **orden de fichero**, no numérico: es el error que
el pase 19 de automotive documentó en su propia KB. Aquí se evitó.)

**Defecto preexistente, documentado y NO arreglado a ciegas:** los IDs **30** y **31** aparecen
**dos veces** cada uno en este archivo, de pases anteriores. No se renumeran porque las
referencias cruzadas existentes resolverían a los ocupantes equivocados; hay que leer cada
referencia para saber a cuál apunta. Igual criterio en `intel/trends.md`, que tiene T31-T36 y
T46-T48 duplicados de pases previos.

**Regla de arquitectura que aplica a las cuatro recetas de este pase, y es dura:** el plano de
la continuidad es **conmutación sobre una red energizada**. La guía de **NERC** trata la IA como
**soporte a la decisión, no como controlador autónomo de red**, y se reporta que a agosto de
2026 **ninguna comisión estatal de EEUU** había abordado la IA operativa de utilities.
**Ninguna de estas recetas cierra un interruptor.** El agente calcula, clasifica, arma el
expediente y recomienda; **la maniobra y la declaración las emite una persona responsable.**

## Receta 85 — Motor de indicador de continuidad con **la edición de la norma como parámetro** (North America primero)

**El problema que resuelve, y es un defecto de conformidad, no una carencia de analítica:**
`IEEE 1366` no es una norma única en producción. Se reporta que **Alaska** (3 AAC 52.495) adopta
por referencia **IEEE 1366-2012** y que **Nuevo México** (17.9.589 NMAC) incorpora
**IEEE 1366-2022**; **Oregón** (OAR 860-023-0111) exige SAIDI, SAIFI y **MAIFI-E**; **California**
reporta bajo **CPUC D.16-01-008** con resultados **con y sin *major event days***.
⇒ **Un único cálculo de SAIDI es no conforme en al menos una jurisdicción.**

**Componentes (todos con licencia leída por bytes):**

- **Topología y estado de red:** [`GRIDAPPSD/topology-processor`](https://github.com/GRIDAPPSD/topology-processor)
  **BSD-3-Clause** (1.493 B `7dc96fd485ab`) — procesa estado de conectividad, que es lo que
  decide **cuántos clientes quedaron aguas abajo** de la apertura.
- **Modelo de alimentador:** OpenDSS / pandapower (ya catalogados en esta KB).
- **Analítica de riesgo de interrupción:** [`kylejones200/outage-prediction-…`](https://github.com/kylejones200/outage-prediction-and-reliability-analytics-storm-driven-outage-risk-prediction-and-long-term)
  **MIT** (1.066 B `d46385467896`).
- **La capa del indicador: SE ESCRIBE.** No hay nada que tomar
  (`IEEE 1366 major event day` → `total_count` **0**; el único repo que nombra el indicador tiene
  3 ★, es de 2018 y no tiene licencia).

**El cableado, y la pieza que es el producto:**

1. Ingesta de eventos del OMS/SCADA → **modelo canónico de evento de interrupción**
   (inicio, fin, elemento, clientes afectados, causa, sostenida/momentánea).
2. **Regla de jurisdicción como dato versionado, no como código:** `{edición IEEE 1366, método
   de TMED, umbral, tratamiento de MAIFI-E, exclusiones admitidas}` por estado, con **fecha de
   vigencia**.
3. El motor calcula el conjunto completo **por jurisdicción** y emite, para los mismos eventos,
   el número de Alaska y el de Nuevo México **con la diferencia explicada línea por línea**.
4. `topology-processor` resuelve el conteo de clientes aguas abajo; el resultado es
   **reproducible** desde el estado de red del instante del evento.

**La compuerta:** el número que sale **no se presenta solo**. Sale con su edición, su umbral,
su conjunto de días excluidos y la justificación de cada exclusión. **Un indicador sin su regla
de exclusión no es un indicador débil: no es un indicador.** (Misma compuerta dura que P58 de
automotive aplicó a la firma del .DDD.)

**Lo que esta receta NO promete:** no conmuta, no decide exclusiones (las propone), y **no
sustituye el reporte regulado** — lo prepara para que una persona lo firme.

## Receta 86 — Expediente CI/CML para el *reopener* del IIS (EMEA / Reino Unido)

**Por qué EMEA es distinto y cambia el comprador:** aquí el indicador es un **instrumento de
ingresos bidireccional**. El informe anual ED 2024-25 de Ofgem reporta resultados de incentivo
por DNO del orden de **NPg −£17,1 M**, **NGED +£13,8 M**, **SPEN/ENW +£11,6 M** (secundario).
El comprador no es *compliance*: es la unidad que defiende el **allowed revenue**.

**Componentes:**

- **FLISR permisivo y europeo:** [`PVKonovalov/flisr`](https://github.com/PVKonovalov/flisr)
  **MIT** (1.071 B `94a65b72fd82`) — el FLISR más maduro del mundo, con 4 ★, lo que dice más del
  campo que del repo.
- **Reconfiguración:** [`adamslab-ub/…-Active-DNR-GRL`](https://github.com/adamslab-ub/Real-Time-Outage-Management-Active-DNR-GRL)
  **MIT** (1.065 B `a54b678f298f`).
- **Capa CI/CML: SE ESCRIBE** (`CML customer minutes lost DNO` → **0**).

**El cableado:**

1. Cada evento se instrumenta en las **unidades del régimen** —**CI** (clientes interrumpidos) y
   **CML** (minutos-cliente perdidos)—, no en SAIDI/SAIFI. Convertir al final es donde se pierde
   la trazabilidad.
2. **Atribución de la restauración:** qué fracción de CML se evitó por conmutación automática
   frente a intervención manual. Es la cifra que sostiene la inversión en automatización ante el
   regulador.
3. Simulación contrafactual con `PVKonovalov/flisr` sobre la red real: *«con este esquema de
   seccionamiento, este evento habría costado X CML menos»*.
4. Salida en la forma de los paquetes de reporte de **RIIO-ED2 Annex F**.

**La compuerta:** el contrafactual es **evidencia de inversión, no un resultado reportable.**
Mezclar los dos en el mismo informe es lo que convierte un expediente en una objeción.

**Expediente AI Act:** si el motor alimenta decisiones de inversión regulada, hay que
**argumentar la clasificación de riesgo** bajo el Reglamento (UE) **2024/1689**. La Receta 2 de
este archivo ya tiene la forma para *forecasting*; **el expediente de clasificación es
facturable por sí mismo** y en este plano es obligatorio antes de la primera demo.

## Receta 87 — El **libro mayor de expurgos** del DEC/FEC (LATAM / Brasil) — la receta con el dinero más claro del pase

**El hecho central:** en 2025 las distribuidoras brasileñas pagaron **R$ 1,002 mil millones** en
compensaciones (2024: **R$ 1,122 mil millones**), y existe un proceso en el **TCU** por
**indicios de distorsión** de los indicadores de **Enel-RJ** centrado en los **expurgos** de
interrupciones en **situación de emergencia (ISE)** (todo secundario).
**La disputa no es la aritmética: es la clasificación.** Y
`expurgo interrupcao` → **`total_count` = 0**: no hay una línea de código abierto sobre el acto
que decide mil millones de reales.

**Componentes:**

- **Topología regulatoria:** el puente **BDGD → OpenDSS** de ANEEL, **ya catalogado en esta KB**
  (no se re-descubre aquí).
- **Motor de indicador:** el de la Receta 85, con el perfil de regla **ANEEL DEC/FEC/DGC**.
- **Libro mayor de expurgos: ES EL PRODUCTO.** Se escribe.

**El cableado, y lo que lo hace defendible años después:**

1. Cada interrupción entra al registro con su **estado contemporáneo**: condición meteorológica,
   declaración de ISE vigente, estado de la red, carga afectada — **capturado en el momento del
   evento, no reconstruido durante la auditoría**. Esta es la diferencia entre un expediente y
   una reconstrucción, y es la misma lección que P59 de automotive (instantáneas **inmutables y
   fechadas**, porque el hecho en disputa es un **estado pasado**).
2. El expurgo propuesto se registra como **propuesta** con su regla invocada y su evidencia.
3. **Append-only, con hash encadenado.** Si una justificación cambia, se añade una corrección
   fechada; **no se edita la original.** Lo que el TCU pregunta es *«qué se sabía entonces»*.
4. **Reporte de excepciones, no dashboard:** avisa de (a) expurgos sin evidencia contemporánea
   suficiente, (b) desvío del patrón histórico de expurgos de la propia distribuidora, (c)
   eventos al borde del límite de DEC/FEC.

**La ventana, con fecha:** la ANEEL abrió **tomadas de subsídios** para fijar los límites de
**DEC/FEC de 14 distribuidoras** del ciclo **2027-2031** (contribuciones hasta el 30 de
octubre). Una distribuidora que entre al ciclo con su **serie histórica mal depurada** queda con
el límite mal calibrado **cinco años**.

**La compuerta, y va escrita en el SOW:** un sistema que **sugiere** expurgos es un sistema que
sugiere reducir una compensación de mil millones de reales. **El agente clasifica, arma el
expediente y recomienda; el expurgo lo declara y lo firma una persona responsable.** Sin esa
frontera escrita, el entregable **es un pasivo regulatorio, no un producto.**

## Receta 88 — Instrumentación de continuidad donde **la línea base no existe** (APAC / India, alcance por DISCOM)

**Por qué esta receta es distinta de las tres anteriores:** en India el deber **no es
estatutario**. La **CEA** publica **Format 53** (índice de fiabilidad a nivel de cliente) y
**Format 54** (índices en alimentadores de 11 kV) —página actualizada el **2026-08-19**— pero se
reporta (fuente de opinión sectorial, **verificar**) que el cumplimiento es **voluntario**: de
**72 DISCOM**, **36** publican algún dato de interrupción y **sólo 17** usan SAIFI/SAIDI.

⇒ **No vender aquí el entregable de EMEA ni el de LATAM.** Sin deber estatutario **no hay
penalización que defender**, y un expediente de defensa no tiene comprador. Vender el mismo
producto en las cuatro regiones es el error que esta receta previene.

**Lo que sí se vende: el instrumento de medición, antes que cualquier analítica.**

**Componentes:**

- **Base de alimentador:** [`chenyi6758-source/flisr`](https://github.com/chenyi6758-source/flisr)
  **BSD-3-Clause** (1.520 B `2537a1ebce8d`, push 2026-11-19) sobre **pandapower** — es la pieza
  de origen APAC del plano.
- **Localización de falla por ML:** [`chau1912550/self-healing-feeder`](https://github.com/chau1912550/self-healing-feeder)
  **MIT** (1.067 B `563074e22bbd`, push **2026-12-01**).
- **Capa de reporte CEA: SE ESCRIBE** (`DISCOM outage SAIFI india` → **0**).

**El cableado:**

1. Del evento de alimentador de 11 kV al **Format 54**, con la definición de interrupción
   sostenida **explícita y escrita** (porque el formulario no la impone, y ahí es donde dos
   DISCOM producen números incomparables).
2. Del evento a nivel de cliente al **Format 53** — que requiere una asociación
   cliente↔alimentador que en muchas DISCOM **hay que construir**: presupuestarla como trabajo
   de datos, no como configuración.
3. Serie histórica **con su propia incertidumbre declarada**, porque la línea base previa es
   parcial o inexistente.

**Alcance:** **por DISCOM, no por país** (misma lección que el pase 19 de automotive sacó de
India para VAHAN). Y **presupuestar desde el día uno que el dato de partida no existe**: un
proyecto que arranca por el dashboard **no tiene qué mostrar** en más de la mitad de las DISCOM.

**Lo que esta receta NO promete:** no produce conformidad —no hay conformidad que producir— y
**no** promete comparabilidad entre DISCOM: produce una serie **internamente consistente y
auditable** para una, que es lo único honesto mientras el formato sea un formulario voluntario.

## Nota de numeración del pase 27 (2026-12-01)

Las recetas de este pase se numeran **89-92**, desde el **máximo numérico real** del archivo,
obtenido con `grep -ohE '^#{2,3} Receta [0-9]+' compose/patterns.md | grep -oE '[0-9]+' | sort -n | tail -1`
⇒ **88**. (Se usó `sort -n` y no `tail -3` a secas, por la razón que documentó el pase 26 y, antes,
el pase 19 de automotive: **`tail` sin `sort -n` devuelve orden de fichero, no numérico**.)

**Defecto preexistente que SIGUE SIN ARREGLAR, y a propósito:** los IDs **30** y **31** aparecen
**dos veces** cada uno, de pases anteriores; e `intel/trends.md` tiene **T31-T36 y T46-T48**
duplicados. **No se renumeran** porque las referencias cruzadas existentes resolverían a los
ocupantes equivocados: hay que leer cada referencia para saber a cuál apunta. **Se documenta por
tercer pase consecutivo en vez de arreglarse a ciegas.**

**Regla de arquitectura que aplica a las cuatro recetas de este pase, y es dura:**
este plano **mueve dinero en una liquidación bilateral con el TSO**. Hay dos fronteras, no una:

1. **Ningún agente de estas recetas emite una oferta vinculante ni declara una posición de
   desvío.** El agente calcula, reconcilia, detecta la discrepancia y **arma el expediente**;
   **la oferta y la declaración las firma una persona responsable.** Es la frontera de
   education pase 19 y la que la guía **NERC** impone en NA (IA como soporte a la decisión, no
   como controlador autónomo).
2. **Y una frontera nueva de este plano: un precio sin procedencia no es evidencia.** En una
   liquidación disputada el hecho que se discute es *«este precio era el vigente en este
   instante»*. Por eso **las cuatro recetas registran el momento de publicación y cada revisión
   posterior ANTES de calcular nada** — el patrón de
   [`nordic-balancing-watch`](https://github.com/Razikale365/nordic-balancing-watch) (MIT).
   **Un número recalculado sobre una serie revisada en silencio es una factura indefendible.**

---

## Receta 89 — Libro mayor de desvío con **procedencia como compuerta dura** (EMEA / nórdicos primero)

**Para qué:** un BRP/BSP que necesita reproducir, defender y auditar su posición de desvío cuarto
de hora a cuarto de hora, en un mercado que desde 2026 liquida **cada 15 minutos** y donde
**Dinamarca y Finlandia valoran con mFRR y aFRR mientras Suecia y Noruega siguen sólo con mFRR**.

**Cableado concreto, todo permisivo y verificado por byte-read:**

1. **Ingesta normalizada** — [`Razikale365/nordic-balancing`](https://github.com/Razikale365/nordic-balancing)
   **MIT**: cinco fuentes (Energinet, Fingrid, Svenska kraftnät, eSett, ENTSO-E) a **intervalos de
   15 min UTC**. La normalización es el trabajo que no hay que repetir.
2. **Liquidación de referencia** — [`hoofir/esett-py`](https://github.com/hoofir/esett-py) **MIT**
   contra la API abierta de **eSett**. **El dato de eSett es CC0**, así que no arrastra deber de
   atribución (declarado por `davka99/se3-load-forecast` en su nota de licencia).
3. **COMPUERTA DURA DE PROCEDENCIA** — [`Razikale365/nordic-balancing-watch`](https://github.com/Razikale365/nordic-balancing-watch)
   **MIT**: sella **cuándo se publicó cada precio por primera vez y cada cambio posterior**.
   **Si una serie fue revisada después del cálculo, el expediente se marca como recalculable y NO
   se emite.** Esto va **antes** del motor, no después.
4. **Aritmética fina de aFRR** — [`energy2market/afrr-remuneration`](https://github.com/energy2market/afrr-remuneration)
   **MIT**: remuneración **en resolución de segundos**. Es la única pieza del plano que baja del
   cuarto de hora, y es donde se esconde la diferencia entre el precio publicado y el cobro real.
5. **Oráculo de contraste, FUERA DE PROCESO** — [`ASAM`](https://github.com/AncillaryServicesAcquisitionModel/ASAM)
   **GPL-3.0**: pruebas diferenciales contra un ABM independiente. **Servicio separado, nunca
   vendorizado** — es el copyleft más duro del plano.
6. **Caracterización del precio** — [`whipeeer-creator/imbalance-price-anatomy`](https://github.com/whipeeer-creator/imbalance-price-anatomy)
   **MIT** como método a replicar: medir qué hace el precio **antes** de modelar. Su propia
   descripción dice *«reproducible analysis, no strategy»*, y esa es la postura del entregable.

**Constante que hay que fijar POR CONTRATO antes de escribir código:** la cadencia de *clearing*
de **MARI** (una fuente dice MTU de 15 min, otra 4 segundos continuos — **discrepancia sin
resolver**, ver 985-M-EMEA) **y la fórmula de precio por país** (Fingrid pasó a mezcla ponderada
por volumen el **2026-06-01**). **Se parametrizan y se fechan; no se codifican como constantes.**

**Lo que NO se promete:** no emite la oferta. No declara la posición. **Produce el expediente con
el que una persona la declara.**

---

## Receta 90 — Reconciliador de servicios auxiliares **post-RTC+B** (North America / ERCOT)

**Para qué:** desde el **5 de diciembre de 2025** ERCOT co-optimiza energía y auxiliares **cada 5
minutos**, eliminó el **ORDC** y lo reemplazó por **ASDC** sobre los precios de auxiliares, bajó
**ECRS de 2 h a 1 h** y **SCED lee el estado de carga telemetrado**. Quien tenga baterías o carga
flexible necesita saber **por qué cobró lo que cobró** bajo un diseño que cambió hace un año.

**Cableado concreto:**

1. **Datos de mercado por MCP permisivo** — [`kardashev-lab/kardashev-mcp`](https://github.com/kardashev-lab/kardashev-mcp)
   **MIT** (LMP, colas, **grandes cargas de ERCOT**, *spread* RT−DA) + [`inframaporg/mcp`](https://github.com/inframaporg/mcp)
   **MIT** (precios de nodo, propiedad) + [`WattlasIO/wattlas-mcp`](https://github.com/WattlasIO/wattlas-mcp)
   **MIT** (**moratorias locales y expedientes citados** — el contexto de siting que ningún feed
   de precios trae).
2. **Núcleo de oferta y control** — [`ThibaudCambronne/mpc-bess-ercot`](https://github.com/ThibaudCambronne/mpc-bess-ercot)
   **MIT**, MPC de 2 etapas para energía **y auxiliares** en DA y RT. **Es el único permisivo de
   los 8 repos de `ERCOT ancillary`**, así que es el punto de partida obligado o no hay ninguno.
3. **Procedencia de precios** — el patrón de `nordic-balancing-watch` **reimplementado** sobre los
   feeds de ERCOT. **No hay equivalente abierto en NA: es alcance a presupuestar.**
4. **Reporte de EXCEPCIONES, no panel:** el entregable lista los intervalos donde el cobro
   reconstruido **no cuadra** con el liquidado, con el **adder ASDC** y el **SOC telemetrado** del
   intervalo como columnas. Un panel de 288 intervalos al día no lo lee nadie.

**Lo que hay que decir en el SOW, por escrito, y es lo que protege el proyecto:**
(a) **esto no es un sistema de oferta automática** — NERC trata la IA como soporte a la decisión,
no como controlador autónomo; (b) **FERC y ERCOT son dos pistas legales distintas**: se reporta
que FERC actuó en junio-2026 por **órdenes a sus seis RTO/ISO** y **ERCOT está fuera de su
jurisdicción**, así que un alcance multi-ISO no se extrapola desde Texas; (c) las cifras de
grandes cargas **no se citan como una sola** (>438 GW vs 198 GW en 1T-2026 con 86 GW en revisión).

**Advertencia de licencia que ahorra un incidente:** el estudio público del impacto de RTC+B sobre
precios de liquidación (`rayliu-energytrading/ERCOT-RTC-B-Study…`) tiene una **licencia MIT
truncada con puntos suspensivos literales y sin titular** ⇒ **no se usa, ni como referencia de
código**. Ver T137.

---

## Receta 91 — Expediente DSM reproducible con **la banda de tolerancia como parámetro fechado** (APAC / India, alcance por región de RLDC)

**Para qué:** el DSM de la **CERC** liquida el desvío contra bandas de tolerancia que **cambiaron
en 2026**, con el denominador migrando de **Available Capacity** a una **mezcla ponderada de AvC y
Scheduled Generation**, y con los vendedores eólicos y solares entrando **a cargos de vendedor
general** para proyectos futuros especificados. **Y toda la oferta abierta del plano es inusable.**

**Cableado concreto, y empieza por reconocer que no hay base de código:**

1. **Extracción del expediente** — India **publica la cuenta como PDF/XLS por RLDC**. El patrón
   existe y hay que **reimplementarlo**: [`tejanshsachdeva/WRPC`](https://github.com/tejanshsachdeva/WRPC)
   demuestra la forma (PDF del WRPC → Excel consolidado) pero **no tiene licencia**: se lee como
   **documentación del formato**, no se importa.
2. **Aritmética del cargo** — [`elinaparajuli/DSM-calculation-2024`](https://github.com/elinaparajuli/DSM-calculation-2024)
   **calcula el cargo DSM según la guía CERC** y **tampoco tiene licencia**. Misma regla: **sirve
   como especificación legible, no como dependencia.** El motor se escribe.
3. **TODO PARÁMETRO REGULATORIO VA FECHADO, NO CODIFICADO:** la banda de tolerancia, el
   denominador (AvC vs mezcla AvC+SG), el tope de **₹2/kWh** de la energía *infirm* de
   almacenamiento en pruebas, y el régimen aplicable al proyecto. **Las fuentes DISCREPAN sobre si
   la Tercera Enmienda es borrador de mayo-2026 o notificación vigente desde el 2026-08-31**: el
   motor debe poder liquidar **bajo las dos lecturas** y mostrar la diferencia, porque el cliente
   va a necesitar exactamente eso.
4. **El gancho comercial con fecha, y es el mejor del bloque:** el mecanismo temporal de
   asignación de déficit **50-50 se extendió hasta el 2027-04-04** porque **sólo 7 de 34** estados
   y entidades presentaron las declaraciones exigidas. **Hay un deber de declaración incumplido
   por 27 entidades y una fecha límite.** Ese es el expediente que se vende primero.

**Alcance:** **por región de RLDC/estado, no por país.** Lo demostró el pase 20 de automotive con
VAHAN y lo repite este plano: la interfaz y el calendario cambian por jurisdicción.

**Presupuestar desde el día uno:** la capa de acceso completa. **No hay nada que clonar** —
`deviation settlement mechanism` ⇒ **total=4, cero licenciados, el más nuevo de 2024**.

---

## Receta 92 — Guardián de exposición al PLD con **el sello de publicación por delante** (LATAM / Brasil)

**Para qué:** en Brasil el **PLD es horario desde enero de 2021** y la CCEE **liquida a todos
contra él**; quien no produce o no compra el volumen contratado queda **expuesto al spot a
prorrata**, y en solar la discrepancia entre producción declarada y real **dispara exposición
directa**. Dos modos de fallo que nadie une: **una exposición que nadie vio venir** y **un PLD que
se revisó después de que se cerró el cálculo**.

**Cableado concreto, y la primera pieza es la que no existe:**

1. **COMPUERTA DE PROCEDENCIA, CONSTRUIDA, NO CLONADA** — se importa **el patrón** de
   [`Razikale365/nordic-balancing-watch`](https://github.com/Razikale365/nordic-balancing-watch)
   **MIT** (cuándo se publicó cada precio y cada revisión) y se **reimplementa** sobre la CCEE.
   **Ninguno de los diez repos brasileños de PLD lo hace.** En una liquidación disputada el hecho
   que se discute es *«este PLD era el vigente en este instante»* y hoy no hay base abierta que lo
   pruebe.
2. **Acceso al PLD, con su advertencia escrita en la portada** —
   [`bdsoares/ccee-pld-api-gateway`](https://github.com/bdsoares/ccee-pld-api-gateway) demuestra
   la única vía que hay (y **declara que usa un navegador automatizado para *contornar proteções
   de acesso***) y [`Joneimar/dashboard-pld`](https://github.com/Joneimar/dashboard-pld) tiene la
   serie **desde 2001** por submercado. **Los dos SIN LICENCIA ⇒ se leen como documentación del
   comportamiento del portal, no se importan.** Y la vía de acceso se acuerda **con el cliente y
   por escrito**, porque automatizar un portal con protección de acceso es una decisión del
   titular de la cuenta, no del integrador.
3. **Aritmética de exposición a prorrata** por submercado y por contrato: es la mitad facturable y
   **no está en ningún ERP** (undécima confirmación en `verticals/solutions.md`).
4. **Reporte de EXCEPCIONES:** avisa (a) contratos cuya exposición proyectada cruza un umbral y
   (b) **todo recálculo cuyo insumo de precio cambió después del cierre**. No un dashboard.

**Pieza agéntica disponible y su límite dicho sin adornos:**
[`datons/agent-plugins`](https://github.com/datons/agent-plugins) **MIT** trae MCP y ***skills* en
castellano** para **ESIOS ibérico y legislación española, italiana y chilena**. Es el único
artefacto agéntico de esta KB que declara alcance en un país LATAM — **y es Chile, no Brasil, y es
datos y legislación, no liquidación.** Se ofrece como acelerador de la capa de consulta, **no como
el motor**.

**Lo que NO se promete, y conviene decirlo antes de que lo pregunten:** `CCEE MCP` ⇒ **total=0**.
No hay capa agéntica brasileña que adoptar, y **no se ubicó regulación específica de IA en energía
para ningún país de LATAM** en esta ventana. **Se buscó y está vacío.**

### Receta 63 — Expediente certificable de desconexión del hogar protegido (EMEA primero: UK e DE)

**Problema real y fechado.** Ofgem halló **1.925 instalaciones indebidas** de prepago
involuntario (revisión de 3-jun-2026) y una comercializadora acordó **18,6 M £** en
compensación y cancelación de deuda. La norma existe desde el **8-nov-2023** y es explícita
(**≥ 10 intentos de contacto** + **visita de bienestar**, prohibición en hogares con menores de
2 años, **30 £** de crédito por contador). Lo que no existe es el sistema que **pruebe** que se
cumplió. En Alemania la escala del procedimiento está medida: **≈ 4,6 M de avisos de corte →
254.624 cortes ejecutados (2025, +7 %)**, ratio **≈ 18 : 1**.

**Cableado concreto:**

1. **Plataforma de dispositivo:** [`OSGP/open-smart-grid-platform`](https://github.com/OSGP/open-smart-grid-platform)
   — **Apache-2.0** (10.173 B `a6cba85bc92e`). Es la capa que habla con el contador y **la única
   permisiva viva** para ello.
2. **Protocolo:** [`epri-dev/DLMS-COSEM`](https://github.com/epri-dev/DLMS-COSEM) — **BSD-3**
   (1.506 B `e9d93bc6c671`). ⚠️ **NO** usar [`u9n/dlms-cosem`](https://github.com/u9n/dlms-cosem)
   pese a sus 124 ★: es **BUSL-1.1**, no open source, y excluye «Competing Use». ⚠️ **NO**
   enlazar la familia [`Gurux`](https://github.com/Gurux/gurux.dlms.java) (**GPL-2.0**) dentro
   del producto; si se necesita su cobertura, **proceso separado tras una API**.
   ⚠️ `epri-dev` no recibe push desde **2024-11-13**: presupuestar su mantenimiento como
   trabajo propio, es una decisión de coste, no un detalle.
3. **Facturación / morosidad:** [`navariltd/utility-billing`](https://github.com/navariltd/utility-billing)
   sobre ERPNext — **AGPL-3.0** (`license.txt` minúsculas, 34.523 B `8486a10c4393`).
   **Integrar por API REST, nunca enlazar.**
4. **Agente de contacto y plan de pagos:** partir de
   [`veris-ai/rory-agent`](https://github.com/veris-ai/rory-agent) — **MIT** (1.080 B
   `9c42d821ba8d`). ⚠️ **NO** tomar dependencia de los agentes de cobro más estrellados: los
   **seis** primeros de 96 están **sin licencia**; si se necesitan sus prompts, **se reescriben**.
5. **Puerta dura (lo que convierte esto en producto):** la orden de corte **no se emite** hasta
   que el expediente tiene, con sello de tiempo y hash: los N intentos de contacto y su
   resultado, la visita de bienestar, la comprobación contra el padrón de vulnerables, el plan
   de pagos ofrecido y la respuesta, y **el nombre del autorizador humano**.
   **Campo obligatorio y SIN valor por defecto.**

**Lo que NO se promete:** el agente **no desconecta**. Decide que **todavía no se puede**
desconectar, y presenta a una persona autorizada el expediente para firmar. En el 18 de cada 19
de casos alemanes el resultado correcto es **que el corte no ocurre**: el producto es el
procedimiento, no el corte.

### Receta 64 — Motor de inscripción asistida a la titularidad energética (LATAM, Brasil primero)

**Problema real y cuantificado.** La **Lei 15.235/2025** da **exención total** de factura a
familias del **CadÚnico** con consumo ≤ 80 kWh/mes (vigente desde 5-jul-2025; ANEEL **REN
1.147/2025**), y el *Desconto Social* amplía a ≤ 120 kWh desde el **1-ene-2026**. Y aun así
**10,4 M de familias con derecho NO lo reciben**
([`diegocornelio/mapa-pobreza-energetica`](https://github.com/diegocornelio/mapa-pobreza-energetica),
**MIT**, 1.061 B `8c3811b24248`). **El derecho ya está determinado por ley: el fallo es de
inscripción.**

**Cableado concreto:**

1. **Priorización territorial:** `mapa-pobreza-energetica` (**MIT**) como capa de partida — es
   el **único artefacto permisivo del plano en LATAM**.
2. **Motor de solicitud:** [`codeforamerica/shiba`](https://github.com/codeforamerica/shiba) —
   **BSD-3-Clause** (1.502 B `5642d7bf96f5`, ⚠️ **sin título**: la 1.ª línea es
   `Copyright (c) 2020, Code for America`, así que `grep -i bsd` no lo detecta). Motor de
   solicitud de prestaciones **ya probado en producción pública**.
3. **Canal de consulta:** [`codeforamerica/balance`](https://github.com/codeforamerica/balance)
   — **MIT** (1.083 B `3f6bc4996d62`), consulta de saldo por **SMS**: el canal correcto para
   esta población, no una app.
4. **Puente al padrón social:** [`EL-BID/analise-cadunico`](https://github.com/EL-BID/analise-cadunico)
   (BID) — ⚠️ `NOASSERTION`: **leer bytes antes de tomar dependencia**.
5. **Agente:** cruce CadÚnico × padrón de la distribuidora, resolución de identidad, detección
   del elegible-no-inscrito, y **pre-relleno** del formulario para revisión humana.

**El error de alcance que esta receta evita:** vender «IA para pobreza energética» como modelo
predictivo de vulnerabilidad. **No hay nada que predecir**: la ley ya dice quién tiene derecho.
Quien entregue un modelo de scoring entregará un informe; quien entregue el *match* de dos
padrones y el formulario pre-rellenado entregará facturas en cero. ⚠️ Y **no** partir de
`dutracaue/tarifa-social`: hace exactamente lo correcto y está **sin licencia en los tres
canales**.

### Receta 65 — Detector y registro de auto-desconexión del prepago (APAC primero: India y Bangladesh)

**Problema real y fechado.** India lleva **5,73 crore** de contadores inteligentes RDSS
instalados a 30-jun-2026 sobre **20,33 crore sancionados** (plazo extendido a **31-mar-2028**),
y **el prepago es el modo por defecto** de la mayoría de instalaciones domésticas. El prepago
**elimina el acto administrativo de desconexión**: saldo cero ⇒ suministro cesa, sin decisor,
sin comprobación de vulnerabilidad y **sin registro**. Por eso Ofgem sólo puede llamar
**«indicativa»** su caída del 36 % en auto-desconexión severa: **nadie mide un corte que nunca
se decidió.**

**Cableado concreto:**

1. **Lectura de saldo y umbral:** partir de
   [`m4hi2/PrepaidMeterAlert`](https://github.com/m4hi2/PrepaidMeterAlert) — **MIT** (1.078 B
   `2a2e5361fe59`, **32 ★, el repo más estrellado de todo el plano**) y
   [`rezuwan19/Nesco-Prepaid-Meter-Balance`](https://github.com/rezuwan19/Nesco-Prepaid-Meter-Balance)
   (**MIT**). Para EMEA, el equivalente es
   [`h0me5k1n/eon-next-prepay`](https://github.com/h0me5k1n/eon-next-prepay) (**MIT**, 1.065 B
   `b348b9c916af`), que ya expone **crédito, deuda y recargas**.
2. **Protocolo de token:** ⚠️ [`paadevelopments/sts_ea07_da07`](https://github.com/paadevelopments/sts_ea07_da07)
   implementa la criptografía **STS (IEC 62055)** y está **SIN LICENCIA**: sirve como
   **referencia de especificación**, no como dependencia.
3. **Definición del evento (la pieza que no existe en ningún repo):** un **evento de
   auto-desconexión** con duración, hora del día, temperatura exterior y recarga posterior —
   distinguiendo *saldo agotado* de *desconexión ordenada*. Es lo que convierte un corte
   invisible en un hecho reportable.
4. **Carga del hogar:** [`NatLabRockies/buildstock-query`](https://github.com/NatLabRockies/buildstock-query)
   — **BSD-3** (1.523 B `c02828f67504`) para estimar si el consumo cesado era **esencial**.

**Lo que esta receta entrega y nadie más tiene:** el contador estatutario que falta. Australia
publica 32.717 desconexiones residenciales (+65 %) porque allí el corte **se decide**; en un
parque prepago el mismo fenómeno **no aparece en ninguna estadística**. ⚠️ **Frontera ética
explícita:** este sistema mide protección, **no** cobra mejor. Si el cliente pide usar el
detector para optimizar el momento del corte, **es otro producto y hay que decirlo**.

### Receta 66 — Fase 0 de derechos de datos para un engagement de asequibilidad (North America)

**Problema real.** En EE. UU. la morosidad de utilities ronda los **23–25 mil M USD**, **1 de
cada 6** hogares está en mora, las desconexiones llegaron a **4,0 M (2025)** desde 3,0 M en
2023, LIHEAP cayó de **6,1 mM (2023) a 4,045 mM (2026)** y el presupuesto FY2027 **propone
eliminarlo**. Y **los dos datasets que miden el problema están SIN LICENCIA**, verificado en
tres canales: [`enjlab/Utility_Disconnections`](https://github.com/enjlab/Utility_Disconnections)
(Energy Justice Lab) y
[`Energy-Equity-Project/eep-lead-updated-2024-est`](https://github.com/Energy-Equity-Project/eep-lead-updated-2024-est)
(LEAD 2024).

**Secuencia obligatoria — es una receta de DERECHOS, no de modelado:**

1. **Inventario de derechos ANTES de cualquier pipeline.** Para cada dataset: concesión leída
   por bytes en tres canales (glob a cualquier profundidad, metadatos de paquete, README con
   cada hit **atribuido**), y sólo entonces el veredicto.
2. **Negociar permiso con el custodio académico** de los dos conjuntos sin licencia. Son
   citables, **no redistribuibles**. Esto es trabajo de fase 0 con nombre y plazo, no una nota
   al pie.
3. **Construir sobre lo que sí es libre:**
   [`GSA-TTS/usagov-benefits-eligibility`](https://github.com/GSA-TTS/usagov-benefits-eligibility)
   — **CC0 1.0 / dominio público** (`docs/LICENSE.md` 1.369 B `832ba2061e56`). ⚠️ La API de
   GitHub dice **sin licencia** y su `package.json` dice
   `"license": "See license in CONTRIBUTING.md"`: **hay que ir a `docs/`**. Es el activo más
   reutilizable del plano y el que un escáner descarta.
   Más [`newjersey/dol-eligibility-tool`](https://github.com/newjersey/dol-eligibility-tool)
   (**Apache-2.0**, 11.351 B `548366b99551`) y `codeforamerica/shiba` (**BSD-3**).
4. **Buscar por CUSTODIO, no por programa.** ⚠️ `LEAD tool low income energy` devuelve **0
   repos** mientras el dato existe bajo `org:Energy-Equity-Project`. Un inventario por nombre de
   programa concluye falsamente que no hay nada.
5. **Modelado de carga sólo al final:** `NatLabRockies/buildstock-query` (**BSD-3**) y
   [`NatLabRockies/resstock`](https://github.com/NatLabRockies/resstock) (⚠️ `NOASSERTION`:
   BSD-3 **con cláusulas añadidas**, ya documentado en esta KB — leer por bytes).

**Por qué este orden y no el inverso:** con LIHEAP cayendo un 34 % y amenazado de eliminación,
el valor se desplaza de *distribuir ayuda* a **probar que el corte fue legal y maximizar la
inscripción de quien ya tiene derecho**. Un equipo que empiece por el modelo construirá sobre
datos que no puede entregar. ⚠️ Y **verificar URLs con `git ls-remote`, no con `curl -sI`**:
en esta sesión `curl -sI` devuelve **403 para todas** las direcciones de github.com, válidas o
no, y marcaría el inventario entero como muerto.

## Receta 93 — Reconstructor del expediente Class VI con **procedencia por campo** (North America / EE. UU., alcance por estado con primacía)

**Deber fechado que la justifica.** El permiso Class VI del programa UIC es el
documento que habilita la inyección, y **la autoridad que lo revisa ha cambiado
de manos siete veces**: Colorado recibió la primacía de la EPA por regla final de
octubre de 2026, efectiva el **12 de noviembre de 2026** (ECMC pasa a ser
autoridad de permiso y *enforcement*, **salvo en tierras indígenas, donde la EPA
la retiene**), y es el **séptimo** estado tras Luisiana, Virginia Occidental,
Wyoming, Arizona, Dakota del Norte y Texas. ⚠️ Utah aparece como aprobación
**propuesta** el 2026-10-29, **sin decisión final confirmada**: no venderlo como
primacía vigente. ⚠️ Las fuentes discrepan en un día sobre el anuncio de Colorado
(12 vs 13 de octubre) y **no leí el Federal Register**: citar «octubre de 2026,
efectiva 12-nov-2026» y verificar antes de usarlo en propuesta.

**Cómo se cablea, con repos reales.**
1. Ingesta del expediente público con el patrón de
   [asw84/Permit2Plume](https://github.com/asw84/Permit2Plume) (MIT, 1.082 B
   `9d7c9b1c8ae9`, 0★): calendario de inyección, ubicaciones de pozos, rangos de
   propiedades, definición de pluma y resultados del Área de Revisión.
2. Física en [sintefmath/JutulDarcy.jl](https://github.com/sintefmath/JutulDarcy.jl)
   (MIT, 171★) usando su **modelo CO2-brine especializado**, invocado desde
   Python vía [sintefmath/PyJutulDarcy](https://github.com/sintefmath/PyJutulDarcy)
   (MIT, 35★) para no imponer Julia al equipo del cliente.
3. Mallas y *decks* con [sintefmath/GeoEnergyIO.jl](https://github.com/sintefmath/GeoEnergyIO.jl) (MIT, 15★).
4. Cribado previo de capacidad con
   [ImperialCollegeLondon/CO2BLOCK](https://github.com/ImperialCollegeLondon/CO2BLOCK)
   (**Unlicense / dominio público**, 1.211 B `6b0382b16279`).

**La pieza que NO se copia de nadie y es el entregable:** el **registro de
procedencia por campo**, con las cuatro etiquetas de Permit2Plume —`published`,
`derived`, `assumed`, `calibrated`— sobre cada parámetro del modelo. Su README
explica por qué: «so that a close match cannot be mistaken for independent
validation». En un expediente regulatorio esa distinción **es** el producto.

**Error de alcance que evita esta receta.** No vender «validación independiente
del permiso». El cubo de propiedades y las curvas de permeabilidad relativa
originales **no son públicos**, de modo que cualquier reconstrucción demuestra
reproducibilidad física, no unicidad del modelo ni seguridad del sitio. Vender
**reproducibilidad auditable con supuestos declarados**.

## Receta 94 — Expediente de capacidad de inyección **NZIA** con la cifra en disputa declarada (EMEA / UE, alcance por Estado miembro)

**Deber fechado.** El Net-Zero Industry Act fija **50 Mt/año de capacidad de
inyección de CO2 operativa para 2030** y pone la obligación sobre **44
productores de petróleo y gas identificados por la Comisión**; la capacidad sólo
cuenta si está en un sitio **con permiso bajo la Directiva 2009/31/CE** y
**disponible para el mercado** en 2030. La comunicación **COM(2026) 252**, de
**28 de mayo de 2026**, evalúa el avance y concluye que las contribuciones
proyectadas **no muestran avance suficiente**. El NZIA obliga además a los
Estados miembros a **publicar los datos geológicos** de sitios potenciales — que
es, literalmente, el insumo de esta receta.

**La disputa que hay que publicar, no esconder.** Las proyecciones a 2030
discrepan casi al doble: el *briefing* de la CCSA sobre el informe de la Comisión
cita **hasta 33,1 Mtpa**; un análisis de 33 sitios planificados sitúa el rango
medio en **~60 Mt/año**, condicionado a que los proyectos alcancen decisión final
de inversión a tiempo. **Entregable: el expediente que reconcilia ambas cifras
por sitio y marca cuáles dependen de una FID pendiente.**

**Cableado.** Datos geológicos publicados por el Estado miembro →
[CO2BLOCK](https://github.com/ImperialCollegeLondon/CO2BLOCK) (dominio público)
para capacidad regional → [JutulDarcy.jl](https://github.com/sintefmath/JutulDarcy.jl)
(MIT) para los sitios que pasan el cribado → emparejamiento fuente–sumidero y
coste de red con [davidpcg01/SEQUESTRIX](https://github.com/davidpcg01/SEQUESTRIX)
(MIT, 1.069 B `4fa049b683f7`, 2★).

⚠️ **LÍMITE DE FUENTE, DECLARADO:** **no encontré ningún texto de propuesta
legislativa para reformar la Directiva 2009/31/CE**, pese a buscarla; la
actualización documental localizada es la **guía revisada de 23-jul-2024**. No
vender «la Directiva se está reformando». Y `eur-lex` sólo se alcanzó por
resultado de búsqueda, **no se leyó el PDF primario** (undécimo pase consecutivo
de la flota sin texto regulatorio primario).

## Receta 95 — Libro de traspaso a 30 años para la **Ley japonesa de negocio de almacenamiento de CO2** (APAC / Japón)

**Deber fechado, y es el más singular medido en cualquier plano de esta KB.** La
*CCS Business Act* japonesa, aprobada en mayo de 2024, somete el almacenamiento a
**licencia** y el transporte por tubería a **notificación**; sus disposiciones de
almacenamiento y tubería entraron en vigor el **22 de mayo de 2026**. Y el
mecanismo que la distingue: **al terminar el proyecto, los derechos de
almacenamiento se TRANSFIEREN a JOGMEC**, y el operador paga contribuciones
destinadas a que JOGMEC pueda financiar **30 años** de monitoreo, medidas de
emergencia y mantenimiento de pozos y estructuras que queden en pie. ⚠️ Ese tramo
viene de una **guía en borrador** cuyo plazo de comentarios cerró el **31 de
octubre**: **no está confirmada como final**, y así debe citarse.

**Por qué es una receta y no una nota regulatoria.** Un traspaso con **titular
receptor nombrado por ley** y un **horizonte de 30 años** convierte el monitoreo
en un objeto con destinatario y fecha: el operador debe entregar un expediente
que un tercero público pueda **continuar operando** tres décadas. Eso no es un
informe, es **un libro de traspaso versionado**: estado del sitio, historia de
inyección, calibración del modelo con su procedencia, pozos y estructuras
remanentes, y el cálculo de la contribución.

**Cableado.** [JutulDarcy.jl](https://github.com/sintefmath/JutulDarcy.jl) +
[Jutul.jl](https://github.com/sintefmath/Jutul.jl) (ambos MIT) para el modelo
calibrable y **diferenciable** —la diferenciabilidad es lo que permite recalibrar
contra datos de monitoreo nuevos sin rehacer el modelo, que es exactamente lo que
pide un horizonte de 30 años— más el etiquetado de procedencia de
[Permit2Plume](https://github.com/asw84/Permit2Plume) y el cribado de sismicidad
inducida de CO2BLOCK-SEISM.

**Contexto transfronterizo, con su condición legal.** Exportar CO2 para
almacenamiento bajo lecho marino exige **acuerdo bilateral** al amparo de la
enmienda de 2009 al Protocolo de Londres, y Japón los está negociando; JOGMEC
seleccionó **nueve** proyectos avanzados. Malasia ya tiene marco propio —**CCUS
Act 2025 (Act 870)**, promulgada el **1-ago-2025**, aplicable **sólo a Malasia
peninsular y al Territorio Federal de Labuán**, con **Agencia CCUS de Malasia** y
reglamentos de permisos *offshore* en vigor desde el **1-oct-2025**—. Indonesia
opera con la regulación ministerial **16/2024** y el **PP 28/2025** de licencias
basadas en riesgo. ⚠️ **No confirmé ninguna *Perpres* indonesia de 2026 sobre
CCS: hueco declarado.** Australia: regulaciones de inyección y almacenamiento de
GEI de **Australia Occidental en vigor desde el 28-may-2026**, *offshore* bajo la
OPGGS Act 2006 con revisión publicada en septiembre de 2026, **17 permisos de
evaluación** activos y **19 proyectos**, dos comerciales en operación (Gorgon y
Moomba). **CAPA ABIERTA MEDIDA EN APAC: CERO REPOSITORIOS on-plane.**

## Receta 96 — Autorización ANP brasileña con **garantía financiera de cierre** como parámetro fechado (LATAM / Brasil)

**Deber fechado, y es el más accionable de LATAM.** El **Decreto 13.095/2026**,
publicado el **13 de agosto de 2026**, reglamenta las disposiciones de CCS de la
**Ley 14.993/2024** («Combustible del Futuro»). Establece que capturar,
transportar por ducto y almacenar geológicamente CO2 **depende de autorización de
la ANP**, en dos fases —investigación/evaluación y operación de almacenamiento—;
la ANP fija condiciones técnicas y procedimiento de autorización, regulación,
fiscalización y **cierre**, y **puede exigir garantías financieras para todas las
etapas, incluidos desmantelamiento y monitoreo**. Lista rutas tecnológicas de
forma no exhaustiva (BECCS, BECCUS, CCS, CCUS, DACCS, DACCUS). La autorización de
la ANP **no exime del licenciamiento ambiental**.

**La pieza vendible.** Una **garantía financiera exigible que cubre monitoreo
post-cierre** es un número que depende del modelo de pluma y de su incertidumbre:
cuanto peor acotada la pluma, mayor la garantía. Eso convierte la calibración del
modelo en una **partida de balance**, no en un ejercicio técnico. Entregable:
expediente de autorización en dos fases con el cálculo de la garantía trazado
hasta los supuestos del modelo, cada uno etiquetado con la procedencia de
Permit2Plume.

**Cableado.** Igual que la receta 93 —
[PyJutulDarcy](https://github.com/sintefmath/PyJutulDarcy) sobre
[JutulDarcy.jl](https://github.com/sintefmath/JutulDarcy.jl) (MIT) +
[CO2BLOCK](https://github.com/ImperialCollegeLondon/CO2BLOCK) (dominio público) +
patrón Permit2Plume — con el cálculo de garantía como salida añadida.

⚠️ **ESTADO DE IMPLEMENTACIÓN, SIN ADORNAR:** la ANP **sigue desarrollando la
reglamentación de detalle**, así que hoy se vende **preparación de expediente y
método de cálculo**, no cumplimiento de un reglamento final. Brasil avanza el
**primer proyecto comercial de CCS de Sudamérica** por la vía etanol-a-CCS.

**El resto de LATAM, declarado como hueco y no como poca actividad.** México:
la Ley de Planeación y Transición Energética **reconoce** el CCS (art. III
fr. XXVI) y **no hay proyectos CCUS a gran escala**; la actividad medida es
estatal (p. ej. impuesto al carbono y mecanismos de compensación de Colima), y
México y Colombia estaban **cerrando las reglas de sus ETS** antes de publicar
decretos de implementación. Argentina: **sin marco legal específico para
almacenamiento permanente de CO2** y **sin instalaciones comerciales**, pese a
cuencas sedimentarias con potencial a gran escala. **Colombia y Chile: no
localicé regulación de almacenamiento geológico; de Chile sólo aparece trabajo de
reglas operativas del Artículo 6, que es mercado de carbono, NO almacenamiento —
no presentarlo como tal.** **CAPA ABIERTA MEDIDA EN LATAM: CERO REPOSITORIOS
on-plane.**

## Recetas del pase 30 (2026-12-04) — el certificado de atributo energético

> Regla de este plano, que modifica la regla de arquitectura general de este fichero: **aquí el
> vertical NO es copyleft**. Los dos registros de grado productivo son **Apache-2.0**, así que por
> primera vez en esta KB se puede empotrar el vertical completo en un entregable propietario. Lo
> que hay que vigilar no es la licencia: es **el mantenimiento** (ver T153/T154).

## Receta 97 — Registro de certificados granulares conforme a EnergyTag v2, **partiendo del único repo vivo** (Global, despliegue por región)

**Para**: comercializadoras, emisores nacionales, grandes compradores corporativos y
*data centers* que necesitan emitir, transferir y **cancelar** certificados con hora.

**Cableado concreto:**

1. **Base**: [`Future-Energy-Associates/granular_certificate_registry`](https://github.com/Future-Energy-Associates/granular_certificate_registry)
   (**Apache-2.0**, commit real 2026-10-23). Se levanta con
   `docker compose -f compose.override.yml up --build`: cuatro contenedores —FastAPI (`gc_registry`),
   **EventStore** (log inmutable y secuencial de eventos del registro), y **dos Postgres, lectura y
   escritura separadas**. Esquema con `make db.update` (alembic). **`make db.seed` siembra User,
   Account, Device y GC Bundle con datos de Elexon**, lo que da una demo con datos reales del
   sistema británico el primer día.
2. **Especificación de la federación** (leer, no heredar):
   [`project-origin/registry`](https://github.com/project-origin/registry) +
   [`stamp`](https://github.com/project-origin/stamp) (emisión) +
   [`wallet`](https://github.com/project-origin/wallet) (custodia) +
   [`chronicler`](https://github.com/project-origin/chronicler) (estadística de *claims*), todos
   **Apache-2.0**. Aportan el `federated stream id`, el patrón de **coreografía** entre registros y
   el dimensionamiento del problema (**300 M de contadores → hasta 1,2 · 10⁹ tx/hora**).
   ⚠️ **`main` congelado desde 2025-09-22: se copia el diseño, no se adopta la dependencia.**
3. **Insumo de datos horarios** (sólo EE. UU.):
   [`singularity-energy/open-grid-emissions`](https://github.com/singularity-energy/open-grid-emissions)
   (**MIT**, commit 2026-12-03, **0 ramas de bot**) para intensidad de carbono horaria por red.
4. **Capa de conciliación** antes de cancelar:
   [`trantienit2015/agentic-star-...-evidence-brief-agent`](https://github.com/trantienit2015/agentic-star-renewable-energy-certificate-evidence-brief-agent)
   (**MIT**) como **diseño de referencia** de los tres modos de fallo (`duplicate`,
   `period_mismatch`, `id_mismatch`). **No adoptarlo como dependencia: 0★ y un commit.**

**Entregable**: registro operable + API documentada + informe de conciliación por periodo.
❌ **No partir de `energywebfoundation/origin` por sus 109★**: su propia `docs/index.md` dice que
las implementaciones nuevas deben ir a Green Proofs, que **no es un repo vivo**.

## Receta 98 — Expediente de *matching* horario **con la norma en disputa declarada** (NA + EMEA)

**Para**: compradores corporativos y productores de hidrógeno que tienen que decidir **hoy** si
construyen contabilidad horaria cuando la norma que la exigiría está siendo discutida.

**El valor de esta receta no es el cálculo: es no vender una fecha como firme.** Se entrega una
contabilidad que produce **las dos cifras en paralelo** —anual y horaria— sobre el mismo libro de
certificados, y un anexo que declara qué régimen asume cada una.

**Cableado:**

1. **Motor de matching**: [`ranajahanzaib/hourly-renewable-energy-matcher`](https://github.com/ranajahanzaib/hourly-renewable-energy-matcher)
   (**MIT**, commit 2026-11-30; Rust + FastAPI + alembic + CI) para el emparejamiento horario y el
   despacho de baterías.
2. **Cuantificación del delta**: [`PyPSA/247-cfe`](https://github.com/PyPSA/247-cfe) (**MIT**, 38★)
   e [`Irieo/247-procurement-paper`](https://github.com/Irieo/247-procurement-paper) (**MIT**) para
   el coste de pasar de anual a 24/7; [`lisazeyen/hourly_vs_annually`](https://github.com/lisazeyen/hourly_vs_annually)
   (**MIT**) específicamente para hidrógeno electrolítico **horario vs anual**.
3. **Anexo normativo obligatorio**, con las discrepancias nombradas: **45V** de EE. UU. exige
   horario **desde 2030** (reglas finales de 3-ene-2025, que ampliaron dos años respecto a la
   propuesta de 2028) y **sin cláusula de derecho adquirido** para plantas en servicio antes de la
   transición; el acto delegado **RFNBO** de la UE es **mensual hasta final de 2029 y horario desde
   2030**, con la opción de que un Estado miembro lo adelante a **julio de 2027** y con propuestas
   de retraso a **2036 (CZ)**, **2038 (DE)** y **2040 (variante modelada por EDF)**; y el **GHG
   Protocol** tiene el horario **en consulta y mayoritariamente rechazado**.
   ⚠️ **Todas estas fechas son de fuentes secundarias: ver la advertencia de verificación al final.**

**Entregable**: dos cifras, un anexo de régimen y un *falsador* por fecha. ❌ **Nunca presentar
2030 como una fecha cerrada**: hay cuatro propuestas de retraso sobre la mesa.

## Receta 99 — Conciliación de registro contra evidencia medida, **para prevenir doble conteo** (Global, con variante LATAM)

**Para**: auditores, *issuing bodies* y compradores que tienen que firmar que un certificado
cancelado corresponde a un MWh realmente generado y **no cancelado dos veces**.

**El modelo de datos lo da gratis el agente permisivo del plano** (como diseño, no como
dependencia): tres fuentes —`registry_export`, `generation_evidence`, `facility_master`— con clave
compuesta **`facility_id` + `period` + `certificate_serial`**, y tres excepciones tipificadas:
**`duplicate`** (misma clave dos veces en el export = doble conteo), **`period_mismatch`**
(evidencia sin registro en el periodo = fallo de correlación temporal) e **`id_mismatch`**
(instalación desconocida). La **validación de salida descarta toda cita no trazable al input y hace
fallar la ejecución si descartó algo**: ese comportamiento *fail-closed* es el que hace el informe
firmable, y es el que hay que replicar.

**Variante LATAM, que es una regla de negocio real y no un detalle de implementación:** en **Chile**
una instalación debe **elegir entre I-REC(E) y el sistema nacional RENOVA para la misma generación**,
precisamente para que el mismo atributo no se registre dos veces. ⇒ **La conciliación chilena
necesita una comprobación de exclusividad entre dos registros distintos, no sólo deduplicación
dentro de uno.** Es el caso más limpio del plano para vender conciliación, porque el doble conteo
es **inter-registro** y ningún sistema lo mira de oficio.

**Entregable**: informe de excepciones con cita trazable por fila + comprobación de exclusividad
entre registros. ❌ **El agente no retira certificados ni atesta cumplimiento** —así lo declara su
propio README— y el entregable tampoco debe hacerlo: **decide una persona**.

## Receta 100 — Cumplimiento de consumo renovable en China, **el único sitio donde el certificado es obligatorio** (APAC / China)

**Para**: filiales de clientes industriales en China sujetas a cuotas de consumo renovable.

**Por qué esta receta existe y las otras tres son voluntarias:** desde el **1-ago-2026**, la Orden
nº 42 establece ratios mínimos obligatorios de consumo de energía renovable para provincias e
industrias intensivas en energía, y el **GEC (Green Electricity Certificate) pasa a ser la prueba
de cumplimiento reconocida**, no un credencial ESG voluntario. Además, **desde el 1-ene-2026 un GEC
usado para afirmar consumo verde debe corresponder a electricidad generada en el mismo año
natural** — es decir, **China ya introdujo correlación temporal, aunque sea anual y no horaria**.

**Cableado:** no hay repo chino on-plane permisivo medido en este pase, así que la receta es de
**integración, no de código base**: el registro de la Receta 97 (**Apache-2.0**, empotrable) como
libro de certificados interno, con (a) un campo de **año natural de generación** obligatorio en la
cancelación, (b) separación estricta entre inventario **GEC** e inventario **I-REC** —hay un piloto
de convergencia anunciado, pero **no son intercambiables para cumplimiento**— y (c) trazabilidad de
la cuota por entidad y provincia.

⚠️ **Avisos, y son dos:** los objetivos **sectoriales** específicos se reportan pendientes (~Q4 2026)
y el cumplimiento para renovables **no eléctricas** no se espera vinculante hasta ~2028, luego el
alcance crecerá. Y **todo lo anterior procede de análisis secundarios** (Mysteel, consultoras):
**el texto primario está en gov.cn y no se leyó en este pase.**

## Qué **no** proponer en este plano (medido en el pase 30)

- ❌ **No proponer blockchain.** El propio TSO lo descarta con aritmética en el README de
  `project-origin/registry` (**11 billones de tx/año en Europa**), el repo blockchain más estrellado
  del plano (`hyperledger-labs/blockchain-carbon-accounting`, 220★) **está archivado**, y el largo
  tail blockchain del plano es **0★ y mayoritariamente sin licencia**
  (`GoO-blockchain`, `CrossGO-Hyperledger-Fabric`, `GoTrade_Colosseum2025`,
  `Tokenized-Energy-Attribute-Certificate-Trading` ×3, y `AdriianFdz/H2GO` con **NOASSERTION**).
- ❌ **No prometer capa MCP.** `MCP certificate energy renewable` → **0**. T3 de esta KB no aplica
  a este plano.
- ❌ **No rellenar la capa agéntica con el catálogo `agentic-star-*`.** Un solo propietario tiene
  **274 repos MIT de 0★**, uno por industria: **cinco filas de ahí no son un mercado**.
- ❌ **No vender `wattcarbon/open-eac-alliance` como mantenido** por su `pushed_at` de hace tres
  semanas: está **`archived=true`**.
- ❌ **No citar como verificadas las fechas regulatorias de este pase.** Ni
  **`ghgprotocol.org`** ni **`energytag.org`** resuelven desde esta red (ver la nota de cobertura en
  `intel/market.md`), así que **las cifras de la consulta del GHG Protocol y los hitos de EnergyTag
  provienen de resúmenes secundarios**. Se citan con su fuente y con su discrepancia; **antes de
  cotizar, verificar en el sitio del normalizador.**

## Recetas del pase 31 (2026-12-04) — el punto de recarga como punto de venta regulado

> **La regla de arquitectura de este plano, y es la más estricta de la KB hasta ahora, porque hay
> DOS piezas sin licencia y son las dos que un entregable necesita.** El gradiente medido es:
> la **norma** del formato (OCMF, S.A.F.E. e.V., 33★) **sin licencia**; el **cálculo del precio**
> (`tandemdrive/ocpi-tariffs`, 40★) **sin licencia**; la **verificación completa** (Chargy ×7)
> **AGPL-3.0**; y lo **permisivo son parsers** (MIT ×6, Apache ×2, dual MIT-OR-Apache ×2).
> Toda receta de abajo separa las tres capas por proceso y **dice qué hacer con las dos sin
> licencia antes de empezar**, no después.
>
> ```
> [Chargy AGPL-3.0 — verificador de referencia, DESPLEGADO SIN MODIFICAR, contenedor aislado]
>                      ↕  (sólo ficheros OCMF y claves públicas por la frontera)
> [Carril permisivo — emob/ocmf Rust (MIT OR Apache-2.0) + parsers MIT: firma → factura]
>                      ↕
> [Capa propia de expediente y agente — la que se entrega al cliente]
> ```

## Receta 101 — Motor de uptime conforme a **23 CFR 680** con **el libro de exclusiones como la pieza litigable** (North America / EE. UU., alcance por puerto)

**El encargo.** No es un dashboard de disponibilidad: es el número defendible. La norma exige
**>97 % por puerto**, calculado **mensualmente sobre los doce meses previos**, y **permite
descontar** corte de red, vandalismo y mantenimiento programado. El índice de Paren sitúa la
fiabilidad nacional en **93,9 (3T 2026)**, **3,1 puntos por debajo**: el deber no es aspiracional
y el sector no lo cumple de media.

**Por qué no existe hoy.** Medido: `23 CFR 680` → **0** repos; `charger uptime exclusion outage`
→ **0**; `uptime excluded downtime EV` → **0**. El único repo real de NEVI
(`jaksanders/NEVI-self-reporting-gap`, 0★, sin licencia) **analiza** la brecha de autorreporte,
no la cierra. Y las 18 implementaciones que sí calculan uptime son **la prueba técnica de empleo
de Electric Era**, sin exclusiones y sin prueba.

**Cableado concreto.**

1. **Ingesta de eventos del cargador** — `mobilityhouse/ocpp` (**MIT**, 1.053★, Python) como
   servidor OCPP, o `lorenzodonini/ocpp-go` (**MIT**, 376★) si el despliegue es Go. Se persisten
   `StatusNotification` y `MeterValues` crudos, **sin agregar**: el agregado destruye la prueba.
2. **Almacén de eventos append-only** con marca de tiempo del cargador *y* del servidor. La
   discrepancia entre ambas es el primer motivo de impugnación de un corte excluido.
3. **Motor de cómputo con la norma como PARÁMETRO FECHADO** — el patrón que esta KB fijó en el
   pase 26 para los indicadores de continuidad. Tres parámetros, no constantes en el código:
   `umbral = 0,97`, `ventana = 12 meses móviles`, `cadencia_reporte`. **La cadencia va parametrizada
   porque las fuentes discrepan** (trimestral vía §680.112 vs. fichero trimestral con prueba) y el
   eCFR no se pudo leer en este pase.
4. **Libro de exclusiones — ESTA es la receta.** Una tabla por evento con: tipo
   (`grid_outage` | `vandalism` | `scheduled_maintenance`), ventana, **y el artefacto de prueba
   adjunto** (ticket del operador de red, parte policial, orden de trabajo firmada). Regla dura:
   **sin artefacto adjunto, la exclusión NO se aplica** y el minuto cuenta como caído. Eso es lo
   que convierte el número en defendible.
5. **Doble salida desde el mismo almacén** — informe federal NEVI **y** informe **CEC de
   California**, porque los dos regímenes conviven sobre el mismo cargador y **sus fechas no
   coinciden** (la CEC aplica a estaciones instaladas a partir del **2026-09-28** según su propia
   página, con dos fechas alternativas circulando: ver `intel/market.md`). La fecha de instalación
   del puerto es, por tanto, **un campo del modelo de datos**, no un dato de inventario.
6. **Compuerta determinista antes de cualquier LLM.** El porcentaje lo calcula el motor. El LLM
   **sólo** redacta la narrativa del informe y **sólo** se le pasa el resultado ya calculado.

**Alcance declarado.** Aplica a puertos financiados con fondos del Título 23. La ley de
asignaciones de **febrero de 2026 redirigió ~879 M USD** de NEVI no comprometidos: **la flota
obligada es menor que en 2025**, y conviene dimensionar el encargo sobre puertos ya construidos.

## Receta 102 — Expediente **Eichrecht** por el carril 100 % permisivo, con Chargy como verificador de referencia **sin modificar** (EMEA / Alemania)

**El encargo.** Alemania es **el único régimen del mundo** que exige **valor de contador firmado**
al inicio y al fin de la transacción, verificable por el propio conductor. Es el deber más fuerte
del plano y el único que generó software.

**El problema de licencia, y su solución exacta.** La implementación completa (*Chargy*, 7 repos,
**AGPL-3.0**, los siete empujados **2026-12-04**) se entrega **al cliente final** por diseño —
que es precisamente el supuesto que activa la AGPL. **La ruta limpia existe y la API de GitHub no
la muestra:**

- `hupe1980/emob` — **MIT OR Apache-2.0** (dual, byte-verificado: `LICENSE-MIT` y
  `LICENSE-APACHE` los dos HTTP 200). Su *crate* `emob-eichrecht` cubre **firma de la estación →
  línea de factura**.
- `hupe1980/ocmf` — **MIT OR Apache-2.0** (la API reporta **sólo `Apache-2.0`** y **oculta la
  disyunción MIT**). Lee OCMF *«sin perturbar los bytes que cubre la firma»*, que es la propiedad
  que hace que la verificación no falle por reserialización.

**Cableado.**

1. **Emisión** — `steve-community/steve` (**GPL-3.0**, 35.147 B, 1.155★) con el **PR #2166**, que
   añade soporte OCMF para valores firmados y acepta OCMF plano, OCMF en base64 y el envoltorio
   JSON de OCPP 2.x. ⚠️ **Leer la revisión del PR antes de adoptarlo: tiene un hueco declarado —
   los registros firmados sin ID de transacción se almacenan pero se omiten en el procesado.**
   Como es GPL-3.0 y es servidor, va en su propio proceso.
2. **Pruebas negativas antes que las positivas** — `BSVKey/ocmf-kit` (**Apache-2.0**) incluye un
   contador simulado que emite **13 formas distintas de registro defectuoso**. **La ruta de
   rechazo se prueba primero**: un verificador que acepta todo no es un verificador.
3. **Verificación propia** en el carril dual Rust (`emob-eichrecht`), más `paul-ww/pyocmf`
   (**MIT**) o `road-labs/ocmf-js` (**MIT**) según el lenguaje del resto del sistema.
4. **Chargy desplegado SIN MODIFICAR**, en contenedor aislado, como **oráculo de referencia**: se
   le pasan los mismos ficheros OCMF y se compara el veredicto contra el propio. Sin modificarlo
   y sin enlazarlo, no hay obligación AGPL que alcance al entregable.
5. ⚠️ **Antes de la primera línea: resolver la licencia de la especificación.** OCMF
   (`SAFE-eV/OCMF-Open-Charge-Metering-Format`, 33★, 19 forks) **no tiene ningún fichero de
   licencia** — ausencia confirmada por bytes en **2 ramas × 9 variantes de nombre y caja**.
   Los parsers son MIT/Apache, pero **el formato que implementan no se puede redistribuir con
   garantías**. Se escribe a S.A.F.E. e.V. y se deja constancia; **es un riesgo de proyecto, no una
   nota al pie.**

## Receta 103 — Capa de legibilidad de precio **AFIR art. 5**, con la ausencia de licencia del motor de tarifas resuelta de entrada (EMEA, con variante LATAM)

**El encargo, y lo pide el regulador y el consumidor a la vez.** AFIR (UE 2023/1804), aplicable
desde **2024-04-13**, obliga a mostrar el **precio por kWh antes de iniciar la sesión** en puntos
**≥50 kW**, y a revelar los componentes **en orden fijo** (kWh → minuto → sesión → resto) por
debajo de 50 kW. Pero el **BEUC** documenta en 2026 que la transparencia **sigue fallando en la
práctica**: información fragmentada, difícil de interpretar o excesivamente técnica, con amplia
dispersión de precios ad hoc en los Países Bajos. **La norma se cumple formalmente y el conductor
sigue sin poder comparar: ahí está el producto.**

**Cableado.**

1. **Cálculo de la tarifa** — `tandemdrive/ocpi-tariffs` (**40★**, la segunda pieza más estrellada
   del plano). ⚠️ **SIN LICENCIA, confirmado por bytes en 5 rutas.** Dos salidas, se elige antes
   de empezar: (a) pedir licencia al autor y documentar la respuesta; (b) **reimplementar el
   cálculo** contra la especificación OCPI de tarifas — el patrón «agente reimplementado, no
   importado» de la Receta 74. **No se usa tal cual en un entregable.**
2. **Datos de precio y disponibilidad** — `alexander-vollmer/ladepreis-api` (**MIT**, DE) y
   `zipel/ChargingPrices` (**MIT**, DK) como fuentes nacionales ya agregadas; `IZIVIA/ocpi-toolkit`
   (**MIT**, 38★, Kotlin) o `BitzArt/OCPI.Net` (**MIT**, 28★) para hablar OCPI con los operadores.
3. **Normalización al orden del art. 5** — la salida es exactamente la secuencia que el reglamento
   impone, con **la potencia del punto como discriminante** (≥50 kW obliga a por-kWh; por debajo,
   sólo a revelar componentes). El umbral va parametrizado.
4. **Comparación pre-sesión** — la pantalla que el reglamento quiere y el BEUC dice que no existe:
   coste total estimado de *esta* sesión en *este* punto, con la tasa de ocupación por minuto
   incluida, antes de enchufar.
5. **Prueba de no discriminación** — el art. 5 exige que la diferencia entre usuario final y
   proveedor de movilidad sea **proporcionada y objetivamente justificada**. Se registra el par de
   precios y su justificación declarada. ⚠️ Un fallo de un tribunal de Múnich de octubre de 2026
   sobre un recargo de *roaming* circula en fuentes secundarias y **no se pudo confirmar**: **no se
   construye la lógica sobre él.**

**Variante LATAM, y es distinta por obligación, no por tecnología.** En Brasil **el precio de la
recarga pública es LIBRE** y no hay deber de transparencia equivalente. Por tanto aquí la pieza no
se vende como cumplimiento sino como **producto de confianza** — y la palanca con dinero medido es
otra: la propuesta **Tarifa Hora Certa** de ANEEL (2026-11-09, **sin aprobación definitiva**)
encuadraría **obligatoriamente** a los nuevos eletropostos comerciales de baja tensión, con un
diferencial simulado de **R$ 0,11 fuera de punta vs R$ 0,27 en punta: 2,45×**. La receta se
reorienta a **desplazamiento de carga contra ese diferencial**, con `evcc` (**MIT**, 7.692★, rama
`master`) como motor de carga inteligente.

## Receta 104 — Emisor del reporte trimestral del **MoP indio**, con el techo tarifario como parámetro fechado y el protocolo **elegido y declarado** (APAC / India, alcance por agencia nodal estatal)

**El encargo.** Las directrices del Ministerio de Energía obligan al CPO a **compartir
trimestralmente** energía vendida, **tiempo de indisponibilidad** y **cargos de servicio** a
través de las **agencias nodales estatales**. Los cargos están topados en **₹3,5/unidad** (lenta)
y **₹12/unidad** (rápida). **Es el deber de reporte más detallado del plano fuera de EEUU, y no
tiene ni un repo.**

**La dificultad real, y es la causa mecánica del cero.** Las directrices **recomiendan** estándares
abiertos y dicen que el CPO *puede* adoptar **OCPP, OCPI, UEI u OpenADR**. **Al no imponer
protocolo, no hay esquema de datos común que reportar**, y por eso no existe un emisor
reutilizable. La receta convierte eso en una decisión explícita del proyecto.

**Cableado.**

1. **Declarar el protocolo en la portada del entregable.** Se elige **OCPP 1.6/2.0.1** (la base
   más instalada) y se escribe que la conformidad del reporte es **relativa a esa elección**.
   Sin esa frase, el expediente no es auditable.
2. **Ingesta** — `mobilityhouse/ocpp` (**MIT**) o `MicroOcpp` (**MIT**, 549★) si hay cargadores
   con microcontrolador. Cumplimiento **BIS** y **≥7,4 kW** como validaciones de inventario.
3. **Tres agregados, uno por campo que pide la norma**: energía vendida, *downtime*, cargos de
   servicio — cada uno con su ventana trimestral y su trazabilidad al evento crudo.
4. **Techo tarifario como parámetro FECHADO** (`₹3,5` lenta / `₹12` rápida, con fecha de edición):
   es el campo que cambia por circular y el que invalida un informe entero si se hornea en código.
5. **Alcance por agencia nodal estatal** — el destinatario varía por estado, así que el informe se
   emite **por estado**, no por flota nacional.
6. ⚠️ **El umbral de uptime indio NO está verificado.** Una nota de Rubix de septiembre de 2026 le
   atribuye **98 % mensual con exclusión de fallos de suministro**; no se confirmó contra el
   documento oficial del MoP. **Va como parámetro con su fecha y su fuente marcada como
   secundaria**, nunca como constante. Si se confirma, India es **más estricta que el 97 %
   estadounidense**.

## Qué **no** proponer en este plano (medido en el pase 31)

- **No prometer un expediente regulatorio «estándar» de uptime.** No existe en abierto en ninguna
  región: `23 CFR 680` → 0, `charger uptime exclusion outage` → 0, `AFIR compliance report` → 0,
  `uptime excluded downtime EV` → 0. **Doce piezas leen, firman y verifican el dato; ninguna
  presenta el expediente.** Se construye, no se adopta.
- **No usar `tandemdrive/ocpi-tariffs` ni la especificación OCMF en un entregable sin resolver su
  licencia.** Son las piezas **1ª y 2ª por estrellas** del plano (33★ y 40★) y **las dos carecen de
  licencia**, confirmado por bytes. Es el riesgo de proyecto más caro del pase.
- **No modificar Chargy y servirlo por red.** Es **AGPL-3.0** y el destinatario es el cliente
  final: es el supuesto exacto de la cláusula. Se despliega sin modificar, como oráculo.
- **No tratar el campo de licencia de la API de GitHub como la licencia.** Para `hupe1980/ocmf`
  reporta `Apache-2.0` y **esconde que hay doble licencia MIT OR Apache-2.0** — aquí oculta algo
  **mejor**, al revés que los `NOASSERTION` de los pases 28-30. Verificar por bytes **en las dos
  direcciones**.
- **No contar los 18 repos de `charger uptime` como comunidad.** Son **la misma prueba técnica de
  empleo** (Electric Era) subida por 18 candidatos. Ni los 14 repos de granja de `ocmf`
  (descripción `content`, 1,6-8,6 MB, propietarios desechables) como software del plano.
- **No prometer nada agéntico sobre este plano hoy.** El universo agéntico son **dos** repos, los
  dos **sin licencia**, y uno **sin un solo commit** (`size=0`). Si el cliente quiere un agente,
  se construye desde cero sobre el carril permisivo.
- **No presentar el regulatorio de este pase como texto leído.** eCFR, EUR-Lex, Inmetro, ANEEL y
  NEA **no se abrieron**: todo es fragmento de búsqueda con fuente nombrada. Y **no usar
  `curl -sI github.com` como verificación de existencia**: devuelve **403 tanto para un repo real
  como para uno inventado**.

## Recetas del pase 32 (2026-12-05) — el certificado de eficiencia energética del edificio como acto administrativo registrado

> **Regla de arquitectura de este plano, y sale medida de T162.** El software de este plano no
> está donde está el deber (UE-27, UK, Chile, Brasil, Australia, Japón, India) ni donde está el
> canal (el registro abierto británico, ~30 M de certificados): **está donde hay un esquema
> publicado, y el único esquema del mundo es `HPXML`, que es norteamericano y no tiene ninguna
> ley detrás.** Por tanto **todas** las recetas que siguen comparten la misma decisión de
> entrada: **se importa el ESQUEMA y el MOTOR del lado norteamericano, y se construye el
> EXPEDIENTE del lado del deber.** Lo contrario —empezar por el registro— es lo que han hecho
> los 27 Estados miembros y llevan seis meses sin entregar.
>
> ⚠️ **Y la frontera de licencia de este plano hay que fijarla ANTES de cablear, porque es
> inusualmente sucia:** `hpxmlwg/hpxml` (el esquema, 44 ★) **no tiene licencia**;
> `LBNL-ETA/EnergyPlus-MCP` (134 ★) tiene una **concesión bespoke** en `License.txt`
> (2.474 B `107827bf9e23`) que **no es un texto SPDX** y hay que leer; y los repos de
> `NatLabRockies` **declaran dos titulares corporativos distintos entre hermanos del mismo
> stack** (T164). **La única pieza permisiva limpia de toda la capa del esquema es
> `NatLabRockies/hpxml_version_translator` (BSD-3-Clause, 1.485 B `a130ef483006`).**

## Receta 105 — Expediente de rehabilitación **auditable** sobre el registro EPC británico, con la calibración contra factura como núcleo (EMEA / Reino Unido)

**El encargo, y es el único del plano donde el canal ya existe.** El registro de England & Wales
publica ~23-30 M de certificados con volcado masivo (~5,6 GB) y API de desarrollador, OGL v3.0
en los campos no-dirección ⚠️(fuente secundaria; no pude alcanzar el host — T171). **Y pese a
eso, toda la oferta abierta sobre él son diez repos de los que ninguno pasa de 7 ★, y ninguno
hace lo que sigue.** El hueco está nombrado por un repo de 0 ★ del propio plano:
`Mele0/EPC` («*EPC Mirage*», **MIT** 1.101 B `051f69c35a31`, 2026-09-05) documenta que **la
descarbonización de la red SOBREESTIMA el progreso de rehabilitación** — es decir, el
certificado mejora sin que el edificio mejore. **Eso es el producto: separar la mejora del
edificio de la mejora del factor de red.**

**Cableado.**

1. **Ingesta del registro** — `centrefornetzero/epc-england-wales-parquet` (**MIT**, 1.076 B
   `62400e704230`) convierte el volcado CSV a Parquet. ⚠️ **Sin push desde 2021**: se usa como
   referencia de esquema de columnas, no como dependencia viva.
2. **Resolución de identidad del inmueble** — `centrefornetzero/epc-ppd-address-matching`
   (**MIT**, 7 ★, el repo más estrellado de la capa del registro **en el mundo**) cruza
   certificados con el *Price Paid Data*. ⚠️ **Es el MISMO fichero de licencia que (1), byte a
   byte: una concesión, dos repos** — el detector de clones lo marcó (T165). Se cita una vez.
3. **Certificado de edificio público** — `PlaceBasedCarbonCalculator/EPC` (**AGPL-3.0**,
   34.523 B `8486a10c4393`, push 2026-09-06) es **el único que parsea también los `DEC`
   (*Display Energy Certificates*)**. 🔴 **Decisión de licencia obligatoria: AGPL en un servicio
   alojado contamina el servicio.** Se aísla detrás de un proceso con frontera de red, o se
   reimplementa el parseo de DEC (patrón «agente reimplementado, no importado»).
4. ***El núcleo, y es la pieza que nadie ha conectado:*** `NatLabRockies/OpenStudio-HPXML-Calibration`
   (bespoke 1.986 B `722cc3f31a60`, 9 ★) **calibra un modelo HPXML contra facturas reales**.
   Cableado contra la serie de consumo medido del inmueble, **convierte un certificado
   *calculado* en un certificado *verificado*** — que es exactamente lo que la EPBD pide a los
   «sistemas de control independiente» y lo que el canal británico no ofrece.
   ⚠️ Leer su licencia: declara **`Alliance for Sustainable Energy, LLC`** mientras su hermano
   `OpenStudio-HPXML` declara **`Alliance for Energy Innovation, LLC`** (T164).
5. **Motor** — `NatLabRockies/OpenStudio-HPXML` (70 ★, push diario) sobre
   `NatLabRockies/EnergyPlus`. **Versionado del esquema** con
   `NatLabRockies/hpxml_version_translator` (**BSD-3-Clause**) — la única pieza permisiva limpia,
   y la que evita que el expediente caduque cuando HPXML suba de versión.
6. **Capa agéntica** — `LBNL-ETA/EnergyPlus-MCP` (**134 ★**) para que el analista interrogue el
   modelo en lenguaje natural, **o** `idfkit/idfkit-mcp` (**MIT** 1.082 B `c62535c3ed92`, 14 ★)
   si se exige una licencia estándar: **es la única de las dos con un SPDX legible.**
7. **Presentación** — `gemmadlou/epc-rating` (**MIT**, 1.068 B `b594a3773ffc`) dibuja la etiqueta
   escalable.

**Entregable vendible.** El informe que dice, por inmueble: *cuánto de la mejora de letra es
obra y cuánto es factor de red* — con la calibración contra factura como prueba. **Nadie lo
vende y el dato de entrada es público.**

## Receta 106 — *Starter kit* de base de datos del **art. 22 EPBD**, esquema primero (EMEA / UE-27)

**El encargo, con fecha y con infracción.** La EPBD refundida **(UE) 2024/1275** exigía las
bases de datos nacionales **en pie el 29-05-2026**; el **15-07-2026 la Comisión emplazó a los 27
Estados miembros** ⚠️(fuente secundaria nombrada; matiz: la infracción es por transposición
**incompleta**, varios tienen transposición parcial). **Oferta abierta para construirlas: cero.
Las tres piezas que la directiva nombra —base de datos, pasaporte de renovación e indicador de
preparación inteligente— suman ONCE repos en el mundo y ninguno llega a 10 ★.**

**Cableado, y el orden importa porque es la tesis de T162.**

1. ***Primero el esquema, no la base de datos.*** Se adopta **`HPXML`** como formato de
   intercambio del expediente. 🔴 **`hpxmlwg/hpxml` (44 ★) NO TIENE LICENCIA (0 de 17 nombres):
   se usa el esquema como *especificación a implementar*, no como artefacto a redistribuir**, y
   se documenta esa decisión en el entregable. **Es la pieza que la directiva olvidó ordenar.**
2. **Cálculo conforme a norma europea** — `EURAC-EEBgroup/pyBuildingEnergy` (**BSD-3-Clause**,
   `LICENSE.md` 1.520 B `78f5fa2ecdbe`, **65 ★**, push 2026-12-02), que implementa **ISO 52000**,
   la norma que la EPBD referencia. **Es la mejor pieza europea del plano y es permisiva.**
   ⚠️ Frontera: **calcula la prestación; no emite, no inscribe, no modela el expediente.**
3. **Puente al motor** — el modelo se expresa en HPXML y se ejecuta en
   `OpenStudio-HPXML` → `EnergyPlus`, con `hpxml_version_translator` (**BSD-3-Clause**) fijando
   la migración de versiones.
4. **Control independiente** — `OpenStudio-HPXML-Calibration` contra consumo medido, que es la
   obligación de control que la guía de la Comisión describe como **no aplazable**.
5. **Lo que NO se importa** — los dos implementadores españoles de ISO 52000-1,
   `pachi/epbdjs` (**MIT**) y `energiacte/epbdcalc`, están **ARCHIVADOS y autodeclarados
   `OBSOLETE`/`OBSOLETO`**. Se citan como precedente y **no se cablean**.

**Posición comercial.** Vender **el esquema y el control**, no el CRUD. Veintisiete Estados
necesitan lo mismo y ninguno tiene oferta abierta: **el primer esquema de intercambio nacional
que se publique fija el estándar de facto de los otros veintiséis.**

## Receta 107 — Expediente **CEV** para la puerta de la Dirección de Obras Municipales (LATAM / Chile)

**El encargo, y es el deber más limpio de LATAM en este plano.** La **Calificación Energética de
Viviendas** es **obligatoria desde el 05-10-2025** (Ley **21.305** + **Decreto N°5 de 2024** del
MINVU) ⚠️(fuentes secundarias concordantes; una fuente comercial dice 2024 y está peor
soportada). La escala va de **A+ a G** y **el permiso de edificación no se aprueba sin la
calificación**: la puerta está en la **DOM**, y además se exige **letra E como mínimo** junto a
la nueva reglamentación térmica. **Oferta abierta medida: `calificacion energetica vivienda` = 3
repos, 0 con ≥10 ★.**

**Cableado.** `pyBuildingEnergy` (**BSD-3-Clause**) para el cálculo de envolvente; HPXML como
formato del expediente; `OpenStudio-HPXML` + `EnergyPlus` como motor; y **la capa que de verdad
se vende aquí no es el cálculo sino el TRÁMITE**: un expediente que entra a la DOM completo a la
primera, con la letra, la memoria de envolvente y la trazabilidad del modelo. La capa agéntica
(`EnergyPlus-MCP`, 134 ★, ⚠️ licencia bespoke) se usa para **la iteración de diseño contra el
umbral E**: *qué cambio mínimo de envolvente sube la letra*.

> **Por qué Chile es la entrada más barata del plano en el mundo: el acto de medición YA ESTÁ
> PAGADO POR UN MANDATO EXISTENTE y el resultado se descarta.** Es la séptima vez que esta flota
> encuentra a LATAM por delante de su propio relato: la calificación se emite, se exige y se
> archiva en papel administrativo — **lo que falta no es la norma ni la medición, es la SERIE y
> un endpoint.**

## Receta 108 — Emisor de **ENCE de Projeto y de Edifício Construído** para alvará y habite-se (LATAM / Brasil)

**El encargo, con norma federal fechada.** La **Resolución CGIEE n° 4, de 26-09-2025** (MME)
establece índices mínimos de eficiencia energética de edificaciones, con comprobación vía
**PBE Edifica** en **dos etiquetas**: **ENCE Geral de Projeto** y **ENCE Geral de Edifício
Construído**. Según la página del MME, **las prefeituras deben exigir ambas como documentos
obligatorios**, y las **licitaciones** de obra y proyecto público también, **incluida la vivienda
de interés social**. Fiscalización del **Inmetro**, con multas de la **Ley 9.933/1999**
(**R$ 100 a R$ 1,5 millones**) ⚠️(cifra de divulgación). ⚠️ **Conflicto registrado y no
resuelto:** varias guías siguen describiendo el PBE Edifica como **voluntario** — parecen
anteriores a la Resolución 4/2025. **Y hay una `CONSULTA PÚBLICA n° 6 de 23-02-2026` en curso:
el alcance exacto y los plazos escalonados NO se pudieron fijar.**

**Cableado.** Igual que la 107 en el motor, **distinto en el producto**: aquí el entregable son
**dos** expedientes con **dos momentos** (proyecto y obra terminada) y **la conciliación entre
ellos** — lo construido frente a lo proyectado — que es precisamente donde
`OpenStudio-HPXML-Calibration` encaja y donde el Inmetro va a fiscalizar.
**Oferta abierta medida: `etiqueta ENCE edificacao` devuelve CERO repositorios. La consulta no
devuelve nada en absoluto.** ==> **Hueco absoluto con mandato federal vigente y multa nombrada.
Es el encargo con mejor relación deber/oferta de todo el pase.**

> ⚠️ **Y la trampa de censo que este plano regala, anotada para quien construya aquí:** `ENCE`
> **no se puede censar en un corpus en español** — devuelve 115 falsos positivos dentro de
> `licencia`, `licence` y `evidencia`, y **cero** con frontera de palabra (T167). Censar
> `PBE Edifica` o `etiquetagem energética`, nunca `ENCE`.

## Receta 109 — Banco agéntico de auditoría energética sobre el esquema, con la frontera de licencia en el diagrama (North America)

**El encargo.** EEUU **no tiene deber nacional de certificado**, pero tiene **el esquema, el
motor, los laboratorios y las ordenanzas municipales de *benchmarking*** (Chicago, DC, Ann Arbor,
San Diego, Nueva Orleans desde **01-01-2026** para ≥50.000 ft²), todas escritas alrededor de
**ENERGY STAR Portfolio Manager** ⚠️(guías de proveedor, no páginas oficiales). **Dato
institucional fechado y vivo: en enero de 2026 el Congreso asignó ≥USD 33 M a ENERGY STAR para
el año fiscal 2026, y en marzo de 2026 se anunció su traslado de la EPA al DOE — traslado NO
confirmado como efectivo.** ⚠️ Es exactamente el tipo de cambio que el pase 26 de esta KB ya
señaló (una organización entera del DOE ausente durante 25 pases): **si el programa se mueve al
DOE, el canal de las ordenanzas se mueve con él.**

**Cableado, y es la receta más barata del pase porque todo existe y es institucional.**

1. **Esquema** `HPXML` (🔴 sin licencia: implementar, no redistribuir) ·
   **traductor de versión** `hpxml_version_translator` (**BSD-3-Clause**, la pieza limpia).
2. **Motor** `OpenStudio-HPXML` (70 ★) → `EnergyPlus` (1.639 ★).
3. **Calibración contra factura** `OpenStudio-HPXML-Calibration` (9 ★).
4. **Entrada canadiense si el parque lo es** — `canmet-energy/h2k-hpxml` (**GPL-3.0**,
   35.149 B `3972dc9744f6`, 13 ★, NRCan) traduce HOT2000 → HPXML. 🔴 **GPL-3.0: se ejecuta como
   proceso separado, no se enlaza.**
5. **Capa agéntica** `LBNL-ETA/EnergyPlus-MCP` (**134 ★**, ⚠️ bespoke `License.txt` 2.474 B
   `107827bf9e23` — **leer antes de firmar**) o `idfkit/idfkit-mcp` (**MIT**) si el cliente
   exige SPDX estándar.
6. **Skills de cálculo** `vinnividivicci/hvac-loads-skill` (**MIT**, 1.072 B `d00bbd1d6d34`,
   17 ★) para cargas HVAC.
7. **Lo que NO se cablea** — `hes-pnnl/hes-common` está **vivo (2026-10-22) y es de PNNL** pero
   **no tiene licencia** (0 de 17); `rubythonode/hescore-hpxml` (**BSD-2-Clause**) está congelado
   desde 2017. **El traductor al *Home Energy Score* del DOE es, hoy, inlicenciable o
   abandonado: si el encargo lo necesita, se pide licencia por correo — es una de las tres
   consultas de un correo que desbloquearían artefactos en este pase.**

## Qué **no** proponer en este plano (medido en el pase 32)

- **No proponer «la plataforma de registro de certificados» como producto de catálogo.** No
  existe implementación abierta de **ninguno** de los siete registros del mundo (UK, UE-27,
  Chile, Brasil, Australia, Japón, India). Lo que se vende es **el esquema y el control**, no
  el CRUD.
- **No proponer un agente sobre el registro apoyándose en `pipeworx-io/mcp-uk-epc`.** Es una
  celda de una granja de **2.172 repositorios**, 0 ★, 55 KB, `fleet #3270` (T163).
  **La capa agéntica sobre registros es CERO, no uno.**
- **No prometer NABERS ni BELS sobre base abierta.** `NABERS` devuelve 718 repos y **ninguno del
  plano**; la consulta acotada devuelve **cero**. `BELS` devuelve **cero**. Y el deber japonés
  del art. 7 es **努力義務 (deber de esfuerzo)**, no obligación plena: **no se vende como
  cumplimiento obligatorio.**
- **No citar `pachi/epbdjs` ni `energiacte/epbdcalc`** como implementaciones vivas de
  ISO 52000-1: ambas **archivadas y autodeclaradas obsoletas**.
- **No asumir la licencia de un repo de `NatLabRockies` por la de su hermano** (T164): dos
  titulares corporativos distintos dentro del mismo stack.
- **No construir sobre el supuesto de que el canal abierto genera ecosistema.** El Reino Unido
  es el contraejemplo medido: el mejor canal del mundo y diez repos de menos de 8 ★ (T162).


## Recetas del pase 33 (2026-12-05) — el ahorro de energía como acto certificado y negociable

**Hecho que ordena las seis recetas:** el **cómputo** del ahorro es abierto y permisivo en dos
lenguajes (`opendsm` Apache-2.0 en Python, `kW-Labs/nmecr` MIT en R), y el **libro mayor de la
obligación** no existe en ningún sitio — `energy obligation ledger` **0 / 0** y
`savings certificate registry` **0 / 0**, ceros absolutos. **Las seis recetas son variantes de un
mismo cable: motor de ahorro medido ↔ título administrativo.** Ninguna propone escribir el motor.

## Receta 110 — Libro mayor de obligación de ahorro con unidad explícita (EMEA)

**Problema.** Un sujeto obligado francés, español o italiano lleva su cuota en hoja de cálculo:
cuota anual en una unidad administrativa, títulos de varias procedencias con caducidades
distintas, y una opción de pago en efectivo con tasa fijada por norma. No hay software abierto
que lleve ese saldo.

**Montaje concreto.**
1. **Modelo de dominio** con cuatro entidades y **un campo de unidad obligatorio en cada una**:
   `ObligatedParty` · `Quota{valor, unidad ∈ {kWh cumac, ktep, GWh, toe, tCO₂e}, periodo}` ·
   `Title{tipo ∈ {CEE, CAE, TEE, ESCert, CCC}, valor, unidad, caducidad, procedencia}` ·
   `CashSettlement{tasa, moneda, fecha_de_norma}`. **La unidad nunca se infiere del tipo de
   título** (ver `T180`).
2. **Motor de verificación** para los títulos de la vía *medida*:
   [`opendsm/opendsm`](https://github.com/opendsm/opendsm) (Apache-2.0) con
   [`opendsm/eeweather`](https://github.com/opendsm/eeweather) (Apache-2.0) para la normalización
   climática. **Sin `eeweather` el ahorro no es defendible ante un verificador.**
3. **Segundo motor como control cruzado**: [`kW-Labs/nmecr`](https://github.com/kW-Labs/nmecr)
   (MIT, R). Dos implementaciones independientes del mismo método sobre el mismo expediente es el
   argumento más fuerte que se puede presentar a un organismo de control, y cuesta un contenedor.
4. **Catálogo tabulado** (fiches francesas, schede italianas) como **tabla de datos versionada con
   fecha de vigencia**, nunca como código: el catálogo cambia por decreto, el motor no.
5. **Registro** por adaptador, uno por jurisdicción (EMMY, GME, registro de CAE), con el campo
   `estado ∈ {borrador, presentado, inscrito, rechazado, caducado}`.

⚠️ **Frontera:** esto **no** es un ERP ni se integra dentro de uno.
[`navariltd/utility-billing`](https://github.com/navariltd/utility-billing) es AGPL-3.0: si se
usa, **por API y en proceso separado**.

## Receta 111 — Servicio de verificación de ahorro medido para la vía de proyecto italiana (EMEA)

**Gancho regulatorio fechado.** El decreto direttoriale MASE **n.º 203 del 2026-07-28** aprobó la
nueva Guía operativa del GSE, aplicación del D.M. **2025-07-21** a proyectos presentados desde el
**2025-09-12**, con **proyectos agregados multi-sujeto hasta 50 tep/año** de ahorro adicional y el
mecanismo prorrogado **hasta 2030**. ⚠️ Precio de referencia secundario: **250,06 €/TEE**
(2026-05-26) — figura de prensa sectorial, **no texto del decreto**.

**Montaje.** `opendsm` sobre las series de medida del proyecto agregado → cálculo de **ahorro
adicional** por sitio → agregación por proyecto multi-sujeto → expediente con intervalos de
confianza y la versión del método (`opendsm/caltrack`, **CC-BY-4.0 — se cita, no se copia dentro
del producto**; ver `T173`) → inscripción en el **Registro Elettronico dei TEE del GME**.
🟢 **Por qué esta vía y no la tabulada:** la agregación multi-sujeto es precisamente donde la
hoja de cálculo se rompe y donde `T172` predice que aparece el cliente.

## Receta 112 — Calculadora del punto de indiferencia español: CAE frente a efectivo al FNEE (EMEA)

**El número que lo hace posible, y es de un BOE.** La **Orden TED/133/2026, de 25 de febrero**
(BOE-A-2026-4522) fija para 2026 un objetivo de **810 ktep = 9.420,28 GWh**, una equivalencia
financiera de **2,31 M€/ktep = 198.624,25 €/GWh**, un **mínimo del 8 %** de la cuota a pagar en
efectivo al FNEE y hasta un **92 %** descargable con CAE (frente al 85 % del año anterior).
Primer pago antes del **2026-03-31**. ⚠️ Cifra agregada de prensa sectorial, **no del BOE**:
~**1.871 M€** de aportación total en 2026 (+83 %). ⚠️ **La propuesta en audiencia pública decía
15 % en efectivo y el texto final dice 8 %: citar el BOE, nunca la propuesta.**

**Montaje.** Un servicio de dos entradas y una salida: (a) coste marginal propio de generar un CAE
por tipo de actuación —calculado con `opendsm`/`nmecr` sobre la cartera real, no con el
catálogo—, (b) la tarifa legal de 198.624,25 €/GWh, y (c) el tope del 92 % y el piso del 8 % como
restricciones. Salida: **cuántos GWh conviene ahorrar y cuántos conviene pagar.**
🟢 **Es la receta más corta de vender del plano: el regulador publicó el precio del kWh ahorrado
y no existe ni un repositorio que calcule contra él.**

## Receta 113 — Puente ESCert → CCC con conversión de unidad auditada (APAC / India)

**Gancho.** El ESCert del esquema PAT mide **1 tep de energía ahorrada**; el CCC del **CCTS** mide
**1 tCO₂e evitada**; el registro pasa a **Grid-India** y la negociación a bolsas reguladas por
**CERC** (IEX, PXIL, HPX); los primeros objetivos cubren **dos** años fiscales (2025-26 y
2026-27), más cortos que los ciclos trienales del PAT. ⚠️ Fuentes secundarias en conflicto sobre
la fecha del primer intercambio de CCC y sobre qué sectores migran: **se modela el conflicto, no
se elige.**

**Montaje.** Tabla de conversión **fechada y firmada** (factor de emisión por vector y por año) +
`Title` con unidad explícita + un informe de reconciliación que, para cada saldo migrado, muestre
**las dos cifras y el factor usado**. 🔴 **Regla de diseño no negociable: nunca almacenar el
valor convertido sin el valor original y el factor.** Un saldo convertido sin trazabilidad es
irrecuperable en una auditoría.

## Receta 114 — Expediente único de 重点用能单位: informe de energía y de GEI en una sola presentación (APAC / China)

**Gancho medido, y es la primera vez que esta KB alcanza fuente china en siete pasadas de la
flota.** Shanghái: **930** unidades clave en 2025, obligadas a presentar el **informe de situación
de utilización de energía** (能源利用状况报告) **y** el **informe de emisiones de GEI**
(温室气体排放报告) de 2025 **antes del 2026-06-30**, bajo el nuevo régimen de **doble control de
emisiones de carbono** (碳排放双控). Pekín: lista 2026 de **508** unidades clave, umbral **≥5.000
tec**. Umbral nacional de la ley vigente: **≥10.000 tec**; variantes provinciales más bajas
(Jiangxi **≥5.000 tec**).

**Montaje.** Un recolector por planta que produzca **las dos salidas desde un único inventario de
consumo**: balance energético en tec para el informe de energía, y el mismo balance multiplicado
por factores de emisión fechados para el de GEI. `opendsm` entra donde la planta quiera acreditar
**mejora** y no sólo nivel. ⚠️ **No se afirma qué portal provincial acepta qué formato: no se
alcanzó ninguno.**

## Receta 115 — Sistema de gestión de energía ligero para CCGE chilenos, con verificación medida (LATAM / Chile)

**Gancho.** Ley **21.305**: los **CCGE** (consumo final > **50 Tcal/año**) deben reportar **y**
implementar y mantener un **Sistema de Gestión de Energía**; la lista del proceso 2026 es la
**Resolución Exenta N.º 53, publicada el 2026-08-07**; fiscaliza y sanciona la **SEC**.
⚠️ Secundario y **no confirmado**: plazo de **12 meses** desde la inclusión en la lista, cobertura
mínima del **80 %** del consumo, ventana de reporte de 90 días hábiles. ⚠️ **No se pudo verificar
la cifra de 522 empresas añadidas en 2026** que aparece en un informe de mercado.

**Montaje.** El SGE mínimo viable que la ley pide es: inventario de usos significativos de energía
+ línea base + indicadores + plan de mejora + revisión. **La línea base y el indicador son
exactamente lo que `opendsm`/`nmecr` producen**, y producirlos con un método publicado convierte
el SGE de documento en serie. 🟢 **Chile es la entrada más barata del plano en LATAM por la misma
razón que en el pase 32: el acto caro —medir— ya está pagado por un mandato vigente, y el
resultado se archiva en papel.**

## Qué **no** proponer en este plano (medido en el pase 33)

- ❌ **No proponer escribir un motor de ahorro medido.** Existen dos, permisivos y maduros
  (`opendsm` Apache-2.0 245 ★ desde 2016, `kW-Labs/nmecr` MIT 26 ★ desde 2019). Reescribirlo es
  perder el único argumento fuerte: **método publicado y revisado**.
- ❌ **No partir de una capa agéntica existente: no hay ninguna.** `energy savings measurement
  agent` **0 / 0** y `utility program savings claim` **0 / 0**, ceros absolutos; y en el espacio
  MCP «energy efficiency» significa ***green coding***, no el deber regulado.
- ❌ **No usar `opendsm/caltrack` como componente.** Es **CC-BY-4.0** (`T173`): se **cita** como
  método y se **implementa** con `opendsm`, que es Apache-2.0. Copiarlo dentro del producto
  arrastra una licencia de contenido sin concesión de patentes.
- ❌ **No componer `kW-Labs/xeto-cx` con copyleft en el mismo binario**: es **AFL-3.0**,
  incompatible con GPL. Aislar por API.
- ❌ **No citar `NatLabRockies/IPMVP` como base.** 6 ★, **sin licencia bajo ninguno de los 17
  nombres probados y sin descripción** — el protocolo global de M&V no tiene sustrato usable.
- ❌ **No tomar código de `MODERATE-Project` por defecto**: **13 de sus 22 repos (59 %) no tienen
  concesión usable** y 6 de los 9 restantes son EUPL-1.2.
- ❌ **No vender un plazo.** En EMEA el comprador ya está dentro del endurecimiento (Art. 8 al
  1,5 % en 2026-2027) y en Norteamérica el deber se retira (Arizona, 4-0, 2026-07-08). Lo que se
  vende es la **asimetría** (`T181`).
- ❌ **No ofrecer una cifra de mercado de este plano**: no existe (ver `intel/market.md`).

## Recetas del pase 34 (2026-12-06) — la certificación de sostenibilidad del combustible renovable: el certificado que no se puede separar de la molécula

**Regla de arquitectura que atraviesa las seis recetas:** el **flujo** se puede tomar prestado
(`hashgraph/guardian`, Apache-2.0), el **cómputo** se debe reimplementar desde el método publicado
(nunca tomar `GREET`: CC BY-NC 4.0 modificada, sin derecho de modificación) y el **saldo** se debe
escribir (no existe implementación tomable: la única, `namqi14/ISCC-Mass-Balancer`, no tiene
licencia). 🔴 **Y la prohibición transversal: no construir sobre *book-and-claim*. La norma europea no
lo admite para RFNBO, y los tres repos abiertos del plano lo implementan (`T182`).**

## Receta 116 — Libro mayor de balance de masas por sitio y período (EMEA)

**El producto central del plano.** Qué se construye: un libro mayor que no es una cartera.

- **Modelo de datos:** entidades `Sitio`, `Período` (sin huecos, máximo 3 meses), `Lote`,
  `Transacción` y `Conversión`, con el **valor GEI por lote** como atributo propagable. Tomado de la
  especificación leída en `namqi14/ISCC-Mass-Balancer` (ver `repos/foundations.md` del pase 34) —
  **la especificación, no el código: el repo no tiene licencia.**
- **Las ocho reglas, en el servidor y nunca en la interfaz:** autorización explícita para mancomunar
  entre sitios; entrada que exige ticket de báscula o albarán; salida ≤ disponible en vivo; chequeo
  formal `B ≥ C` al cerrar el período; arrastre limitado por stock físico en **ISCC EU** y sin límite
  en **ISCC PLUS**; fusión que toma el **MÁXIMO** GEI y no el promedio; tolerancia **0,5 %** entre
  stock contable y físico; transferencia **sólo EU → PLUS**.
- **Cómo se cablea con lo permisivo:** el expediente de auditoría y el flujo de aprobación van sobre
  el **Policy Workflow Engine de `hashgraph/guardian`** (Apache-2.0, 11.351 B, sha256
  `e10c8402588f`); el **saldo** vive en el libro mayor propio y **no se tokeniza**. Guardian aporta
  *quién declaró qué, cuándo y con qué prueba*; el libro mayor aporta *cuánto hay*.
- **Por qué se vende:** hay **16.513 certificados ISCC válidos en 134 países** (dato de ISCC a
  2026-10-01) y la contabilidad que todos ellos deben llevar se hace hoy en Excel. **El techo de
  estrellas de todo el software abierto del plano es 1 ★.**

## Receta 117 — Puente de doble reporte UDB + SICCRE para el operador español (EMEA / España)

**La única ventana con fecha dura y obligación de reportar DOS VECES el mismo hecho.**

- **El deber:** la **Union Database (UDB)** de la UE es el sistema centralizado de trazabilidad de
  combustibles líquidos y gaseosos del transporte, con base en el **art. 28(2) y (4) de la Directiva
  (UE) 2018/2001**, el **art. 18 del Reglamento de Ejecución (UE) 2022/996** y el **art. 31a de la
  Directiva (UE) 2023/2413**. Todos los operadores económicos de la cadena registran sus
  transacciones, y **las auditorías inicial y de seguimiento comprueban el uso de la UDB y el balance
  de masas correspondiente a las transacciones cerradas en la plataforma**.
- **La capa nacional:** el **Real Decreto 611/2026, de 22 de julio** (BOE 23-07-2026, **en vigor el
  1 de enero de 2027**) crea el **SICCRE**, plataforma única española de trazabilidad, origen y
  sostenibilidad de los combustibles renovables del transporte, **en sustitución del SICBIOS**. Su
  disposición transitoria regula la remisión de información **a la UDB y al SICCRE**.
- **Qué se construye:** un adaptador de doble asiento con **conciliación** — un hecho, dos destinos,
  y un informe de divergencias que es el entregable que el operador no tiene. Más la aritmética del
  RD: comparador fósil **94 gCO2eq/MJ**, tope de cultivos alimentarios y forrajeros en el **7 %** de
  la energía suministrada al transporte, anexo I parte B limitado al **1,7 %**, y subobjetivos de
  avanzados del **4 % (2027)**, **5,5 % (2030)** y **11 % (2040)**.
- ⚠️ **Frontera declarada:** la orden ministerial que desarrolla el SICCRE estaba en **borrador** a
  audiencia pública (MITECO), con alegaciones cerradas el **15-09-2026**; el esquema de datos final
  **no se ha leído**. Vender el adaptador con el esquema como parámetro, no como constante.

## Receta 118 — Expediente del auditor tercero independiente con los plazos de EMTS en código (North America)

**La región con el régimen de verificación más codificado del mundo, y `EMTS RIN reporting` = GH:0.**

- **Los roles y el deber, en 40 CFR 80 subparte M:** el **auditor tercero independiente** debe
  registrarse ante la EPA y **obtener un identificador de empresa antes de auditar** (§ 80.1471), y
  presentar **un QAP general y al menos un QAP específico de vía** para aprobación (§ 80.1472).
- **Los plazos, que son el producto:** la información de lote se presenta en **EMTS dentro de 5 días
  hábiles** desde la asignación del RIN; ventas, separaciones y retiros, **5 días hábiles**; compras,
  **10**. Un **RIN problemático (PIR)** se notifica a la EPA por la línea de soporte de EMTS y al
  generador por escrito **dentro de 5 días hábiles** desde su identificación, con explicación inicial.
- **Qué cambió en 2026:** la regla de estándares publicada el **1 de abril de 2026** (*Federal
  Register* 2026-06275, 91 FR 16388-16500) pasa el registro del auditor de anual a **bienal** por
  considerarlo más apropiado, y relaja la frecuencia de visitas a agregadores de materia prima
  respecto del requisito previo de **200 días**.
- **Qué se construye:** una máquina de estados de plazos con reloj de días hábiles, generación del
  expediente QAP y detección de PIR — y, por el hallazgo del **Inspector General de la EPA** sobre
  **riesgo de conflicto de interés del auditor QAP**, un registro de independencia por encargo.
- 🟢 **Por qué aquí:** es el único régimen del plano donde cada obligación tiene un plazo numérico
  citable, y por tanto el único donde el software puede *probar* cumplimiento en vez de describirlo.
- ⚠️ **Frontera:** el intervalo exacto que sustituye a los 200 días **no se leyó** del texto de la
  regla; se cita el cambio, no el número nuevo.

## Receta 119 — Reimplementación auditada del cómputo RenovaCalc, desde el método publicado (LATAM / Brasil)

**El único esquema completo de la región, y su cómputo es una planilla.**

- **El deber y su aritmética:** `RenovaCalc` calcula la intensidad de carbono del biocombustible y
  determina la **Nota de Eficiência Energético-Ambiental (NEEA)** de las unidades productoras e
  importadoras. El factor de emisión del CBIO se obtiene como
  **`Fator de Emissão de CBIO = NEEA × % Vol. Elegível × Massa Específica × PCI`**.
- **La escala:** meta nacional **2026 de 48,09 millones de CBIOs**, repartida entre distribuidores,
  con descuentos por contratos de largo plazo y arrastre de saldos de 2025; el cumplimiento de las
  metas individuales de 2026 vence el **31 de diciembre de 2026**.
- **Qué se construye:** el cómputo **reimplementado desde la planilla y la documentación de la
  consulta pública** (`PS/RenovaCalc/01/RENOVABIO/2026`, abierta 17-08-2026, plazo prorrogado del
  16-09 al **16-10-2026**), con prueba de equivalencia planilla↔código caso por caso y un informe de
  divergencias. 🔴 **No se parte de `coteaibict/renovacalc`** (Embrapa/CTBE/MME/ANP, Java+Angular,
  39.817 KB): **no tiene licencia** —ausencia comprobada 10/10 en `master`— y está **parado desde
  2018-05-22**. Sirve como documentación del cómputo, no como base.
- **Lo que sí se toma:** los cuatro paquetes de replicación **MIT** de `alvarocoutinho`
  (`renovabio-dissertacao`, `renovabio-art1-spatial`, `renovabio-art2-causal`,
  `renovabio-art3-governanca`, los cuatro 1.082 B / sha256 `3f321969bf16`) para **evaluar si el
  esquema funciona** — diagnóstico espacial, inferencia causal del impacto en emisiones y
  gobernanza. Es la capa de *policy analytics*, vendible al regulador y al gran emisor.

## Receta 120 — Expediente ISPO para bioenergía de palma, con la fecha dura puesta (APAC / Indonesia)

**La obligación más nueva del plano, y nace con plazo.**

- **El deber:** el **Reglamento ESDM 3/2026** hace **obligatoria la certificación ISPO** para los
  productores de biodiésel y demás bioenergía de base palma (alcance declarado: biodiésel, biogás y
  biomasa). Vigente desde su promulgación y **plenamente exigible el 20 de marzo de 2027**.
- **La escala:** ISPO cubría ~**6,5 millones de hectáreas**, ~**39 %** del área plantada (dato a mayo
  de 2025); la asignación de biodiésel de palma para 2026 se fijó en **15,65 millones de kilolitros**.
- **Qué se construye:** el expediente de certificación con trazabilidad hasta la parcela y el
  calendario de exigibilidad — el mismo libro mayor de la Receta 116 con el esquema ISPO como
  parámetro, no un producto distinto.
- ⚠️ **Frontera declarada y NO promediada:** el nivel de mezcla está **en conflicto entre fuentes** —
  un informe del USDA FAS sostiene que el mandato se elevó de **B40 a B50 en julio de 2026**,
  reportes de enero de 2026 dicen que **B50 se descartó** para el año, y un análisis posterior afirma
  que en 2026 continuó el **B40 obligatorio sin B50 nacional**. **No se promedia y no se cita un
  nivel: se cita el deber de certificar, que no depende del nivel de mezcla.**

## Receta 121 — Capa de flujo dMRV sobre Guardian, con el saldo deliberadamente FUERA (Global)

**La receta de arquitectura, y la que evita el error que `T182` describe.**

- **Qué se toma:** `hashgraph/guardian` (Apache-2.0, **11.351 B**, sha256 `e10c8402588f`, 147 ★, 192
  forks, 917.474 KB, push 2026-12-06, badge OpenSSF Best Practices). Su **Policy Workflow Engine**
  convierte los requisitos de una metodología en un flujo **dMRV** con roles, evidencias y rastro de
  auditoría. **Entra en esta KB en este pase: censo previo `Guardian`/`hashgraph`/`Hedera` = KB:0.**
- **Qué NO se le pide:** llevar el saldo. Guardian emite **activos digitales transferibles**; este
  plano exige **balance de masas por sitio y período con límite por stock físico**. 🔴 **Montar el
  saldo del plano sobre un activo transferible reproduce exactamente el error de `OAC-Fuel-Vault`,
  `OpenAeroCarbon` y `GreenWing`, y produce una arquitectura que la norma europea no admite.**
- **La frontera, dicha al cliente en una frase:** *Guardian certifica el expediente; el libro mayor
  certifica la molécula.* Dos componentes, dos licencias, una integración — y la integración es el
  entregable.
- **Y el aviso de provenencia que vale para las tres regiones con esquema:** registrar por lote el
  **identificador original del documento de la autoridad, la URL de la fuente y el SHA-256 de ese
  fichero**, como hace el `DATA_NOTICE.md` que la flota ya premió en automotive. **Es lo que
  convierte material público disperso en algo que un cliente regulado puede usar.**

## Qué **no** proponer en este plano (medido en el pase 34)

- 🔴 **Nada construido sobre *book-and-claim* para RFNBO.** La norma europea no lo admite; es la
  arquitectura de los tres repos abiertos del plano. (`T182`)
- 🔴 **No tomar `GREET` como motor.** CC BY-NC 4.0 **modificada**, copyright de UChicago Argonne LLC,
  **sin derecho de modificación ni descompilación**, uso comercial por acuerdo separado. Y la versión
  que la norma estadounidense nombra para el crédito de SAF (`40BSAF-GREET`) **no es la que se
  descarga**. (`T183`, `T184`)
- 🔴 **No tomar `namqi14/ISCC-Mass-Balancer` ni `coteaibict/renovacalc` como punto de partida.** Los
  dos son públicos y **sin licencia**, con ausencia comprobada variante por variante. Del primero se
  toma la **especificación**; del segundo, la **documentación del cómputo**.
- 🔴 **No prometer una cifra de mercado del plano.** No existe para el software de trazabilidad. Las
  adyacentes miden otra cosa y dispersan: ensayos de biocombustibles **USD 3,08 Bn (2026)** → 4,23 Bn
  (2030) al 8,2 %; ensayo e inspección **USD 889,1 M (2025)** → 1.633,51 M (2033) al 7,9 %;
  plataformas de comercio de certificados de biometano **USD 222,0 M (2026)**. (`T191`)
- 🔴 **No vender certificación obligatoria donde no existe.** En **India** no hay requisito
  obligatorio de certificación de intensidad de carbono para biocombustibles puestos en el mercado
  interno (USDA FAS, informe de julio de 2026), y la importación de biocombustibles para mezcla está
  **prohibida**. En **Colombia** la acreditación RSB/ISCC aparece como **recomendación** de OLADE, no
  como exigencia legal.
- ⚠️ **No tratar el nombre del concedente como clave de trazabilidad.** Una sola persona produjo tres
  recuentos de bytes distintos según cómo escribió su nombre. Registrar recuento **y** sha256.
  (`T186`)

## Recetas del pase 35 (2026-12-07) — la etiqueta energética del producto y su registro público obligatorio

> **Lo que cambia respecto de los catorce planos anteriores:** aquí **las piezas existen y están
> licenciadas**. No se arranca con `git init`: se arranca con cuatro repositorios MIT cuyas licencias
> están leídas por bytes. Lo que no existe es el **ensamblaje** (`T122`), y lo que hay que gestionar
> desde el primer día es que **el canal de datos es revocable por contrato** (`T192`).
>
> **Frontera de licencia de todas las recetas de este plano**, derivada de `T205`:
>
> ```
> [Registro del regulador — EPREL / Inmetro / data.energystar.gov]
>            ↕  (API con clave y T&C revocables, o QR, o CSV abierto)
> [Capa de acceso — MIT: eprel-client / eprel-public-api-client / eprel-api-proxy]
>            ↕
> [Servicio de atributo de etiqueta — código del cliente, propietario]
>            ↕  (sólo su propia API)
> [PIM / comercio — Pimcore (POCL, PROPIETARIO POR OMISIÓN) o Akeneo (sin licencia): CONSUMIDOR, NUNCA SUSTRATO]
> ```
>
> 🔴 **Regla dura del plano: el PIM no se customiza.** Pimcore sirve **POCL** (24.927 B
> `dd801206d504`) cuyo texto dice *«if not provided for otherwise, a software element is Proprietary
> Software»*, y Akeneo **no tiene fichero de licencia en `main`** (7 rutas, 7× 404). Se consumen por
> su interfaz o no se tocan.

## Receta 122 — Capa de acceso a EPREL con **plan de contingencia contractual desde el día uno** (EMEA)

**El problema que resuelve, y es el que hunde el proyecto en el mes nueve.** La API pública de EPREL
se concede con **clave entregada por separado**, objetivo de **95 % de disponibilidad mensual** y
terminación **«at its sole discretion»** si la Comisión observa uso indebido. Un producto que la
consume directamente **tiene un punto único de fallo que no es técnico: es contractual**, y ninguna
auditoría de licencias lo ve porque el código es MIT.

**Componentes, todos con licencia leída por bytes:**
- `maschmann/eprel-public-api-client` — **MIT** (1.059 B `79ee6c51f3cd`), PHP, implementa la
  especificación de la API pública. ⚠️ Su *bundle* hermano (`eprel-public-api-bundle`, MIT 1.066 B
  `bf6b29b1decd`) **tiene el concedente sin rellenar: «Copyright (c) 2026 Your Name»** (`T198`) —
  usable, **no atribuible**. Si el cliente exige trazabilidad de la concesión, usar sólo el primero.
- `topten-dev/eprel-client` — **MIT** (1.067 B `d96f214c5764`), vía JS/TS.
- `marcmarine/eprel-api-proxy` — **MIT** (1.069 B `a3d3f8233615`), resuelve el CORS para consumo desde
  navegador.

**Cableado:**
1. **Todo el acceso pasa por UN adaptador propio** con la interfaz del dominio (`getModel(regNo)`,
   `listModels(category, since)`), nunca por el cliente de terceros desde la lógica de negocio.
2. **Caché local persistente con fecha de captura por registro**, no un caché de rendimiento: es
   **el activo de contingencia**. Si la clave se revoca, el producto sigue respondiendo con dato
   fechado y declarado como tal.
3. **Segundo backend detrás de la misma interfaz**, deliberadamente: el *snapshot* público. La capa
   existe y está medida (`eprel scraper` 5, `apify eprel` 4) ⇒ **no hay que escribirla, hay que
   elegirla y aislarla.**
4. **Cláusula de no-respaldo cumplida en la UI**: las condiciones **prohíben dar a entender
   asociación o respaldo de EPREL** sin aprobación escrita. El actor comercial equivalente de
   ENERGY STAR publica *«not affiliated with or endorsed by the EPA»*; **replicar esa frase es
   requisito, no cortesía.**
5. **Monitor de disponibilidad propio** contra el 95 % mensual declarado: sin medición propia no hay
   base para reclamar nada ni para justificar el *fallback* ante el cliente.

⚠️ **Documento primario no leído**: `ec.europa.eu` no resuelve DNS en esta sesión (`T203`). Las
cláusulas citadas son **secundarias (relayadas del PDF oficial)**. **Antes de firmar, leer el PDF.**

## Receta 123 — *Preflight* del proveedor **antes** de inscribir el modelo en EPREL (EMEA)

**Deber exacto:** el **Reglamento (UE) 2017/1369** obliga al **proveedor** a inscribir cada modelo en
EPREL **antes de poner la primera unidad en el mercado**. El distribuidor **no** inscribe: muestra la
etiqueta y facilita la ficha. ⇒ El cliente de esta receta es el **fabricante o importador**.

**Componentes:**
- `Sschaefter/EPREL_Dataconverter` — ⚠️ **sin licencia** (rama `master`): **no se toma el código**, se
  toma **la forma del XML de alta** que genera, que es la especificación de hecho del lado proveedor.
- `marcmarine/energy-label` — **MIT** (1.069 B `a3d3f8233615`, **5 ★**): genera la etiqueta **como
  SVG**, y sirve para **comparar la etiqueta que el proveedor cree que le corresponde con la que sale
  de sus propios datos** antes de inscribir.
- Reglas de validación propias sobre el *snapshot* de la categoría (ver `Receta 124` para la fuente).

**Cableado:** ficha interna del producto → validador de completitud y rango por categoría → cálculo
de clase → **SVG de contraste** → informe de divergencias → sólo entonces el XML de alta.
🥇 **El valor comercial está en el paso de contraste**, no en el alta: **el coste de una inscripción
equivocada es una retirada de etiqueta en 27 mercados**, y la propuesta del 2026-06-24 **traslada la
generación de la etiqueta a EPREL**, lo que significa que **el proveedor dejará de controlar la
imagen y sólo controlará los datos** ⇒ validar los datos pasa a ser lo único que puede hacer.
⇒ **Y hay que decirlo al cliente: la propuesta es PROPUESTA.** Las reglas de etiqueta impresa y de
subida de imagen **siguen vigentes** hasta su adopción. **No se vende una migración como obligatoria.**

## Receta 124 — Servicio de **auditoría de lo declarado** — el patrón del pase (EMEA, extensible a Global)

**La demanda está demostrada por aparición espontánea**, no por encuesta: **siete repositorios
creados en 27 días**, todos haciendo la misma cosa (`T196`). Lo que ninguno es todavía es un
**servicio**.

**Componentes de partida, licencias leídas:**
- `jesusborobia3/phone-repair-watch` — **MIT** (1.088 B `e638ae2f9113`): comprueba semanalmente y por
  marca si los **enlaces de reparación declarados** en EPREL llevan a algún sitio.
- `jesusborobia3/dryer-repair-watch` — **MIT** (1.088 B `993ba51421da`): dónde terminan los de
  secadoras.
- `jesusborobia3/display-update-watch` — **MIT** (1.090 B `7a4267d876ee`): años de actualizaciones y
  recambios declarados por fabricantes de pantallas.
- `Flozilla97/repairinfo-open-data` — **CC-BY-4.0** (18.657 B `9ba9550ad484`): datos de reparabilidad
  y durabilidad ya consolidados desde EPREL y `data.gouv.fr`. **Licencia de DATOS y es la correcta**
  (`T197`) — **atribución obligatoria, y hay que ponerla en el producto.**
- ⚠️ `CloudCorpRecords/labelproof` (MIT, 1.069 B `f66bda986c98`) hace exactamente el *preflight* que
  esta receta necesita, **pero su cuenta tiene 832 repositorios** ⇒ `T200`: **leer antes de usar, no
  importar.**

**Cableado:** *snapshot* por categoría → **comprobador de enlaces con reintento y clasificación del
fallo** (404, redirección a la home, *paywall*, idioma equivocado) → serie temporal **por marca** →
informe fechado.
★★ **A quién se le vende, en orden de presupuesto:** **(1)** el ***retailer* que responde ante el
consumidor por la ficha de su proveedor** y hoy no tiene cómo comprobarla; **(2)** la autoridad de
vigilancia del mercado, cuya capacidad de reforzar está escrita en la propuesta de 2026; **(3)** la
asociación de consumidores. 🔴 **Lo que NO se hace: vendérselo al fabricante.** El producto audita al
fabricante; presentarlo como herramienta suya invierte el incentivo y mata la venta.

## Receta 125 — Puente **ENERGY STAR ↔ EPREL** para catálogo multirregión (North America + EMEA)

**El hueco medido: 0 repositorios hacen este puente.** Un fabricante que vende en EE. UU. y en la UE
declara **el mismo modelo dos veces**, en dos esquemas, con dos semánticas de clase y **dos
regímenes de obligatoriedad** (EPREL **obligatorio**, ENERGY STAR **voluntario**).

**Componentes:**
- Lado UE: la capa de la `Receta 122`.
- Lado EE. UU.: **`data.energystar.gov`** — datos abiertos, **CSV / XML / Excel + API, actualización
  diaria**, con *endpoint* por categoría (lavadoras, secadoras, lavavajillas, frigoríficos,
  congeladores, deshumidificadores) y un *Model Index*. **Sin clave revocable** ⇒ **la asimetría de
  canal es el riesgo y va en el diagrama**: el lado europeo puede caerse por contrato, el americano
  no.
- `energy star api` → **18 repositorios** de partida.

**Cableado:** identidad de modelo propia (fabricante + referencia comercial, **nunca** el número de
registro de un solo régimen como clave primaria) → dos adaptadores → **tabla de equivalencias
declarada y versionada, nunca una conversión implícita de clase energética**.
🔴 **Advertencia que hay que escribir en el entregable: las clases NO son convertibles.** Los métodos
de ensayo y los umbrales son nacionales. El puente **reconcilia identidades de modelo y transporta
valores medidos**; **no traduce letras**. Un producto que muestre «clase A UE ≈ ENERGY STAR» está
mal y es reclamable.
🟢 **Y la receta se refuerza si la FTC publica su ampliación** (etiqueta en productos y lámparas
nuevos **más instrucciones de reparación**): EE. UU. entraría en el terreno donde la UE ya tiene
datos declarados y vigilantes (`Receta 124`). ⚠️ **A 2026-10-27 el aviso aún no estaba publicado en
el Federal Register** y no se pudo confirmar si ya lo está (`1079-G1`): **se vende como opción con
fecha abierta, no como obligación.**

## Receta 126 — Verificador de **QR de ENCE contra el registro del Inmetro** (LATAM / Brasil)

**Deber exacto y fechado:** la ***Portaria Inmetro n.º 231/2026***, con efecto **2026-05-05**, exige
para **lámparas y luminarias LED** que la ENCE lleve un **QR funcional que enlaza al registro de
producto del Inmetro para comprobar el estado en tiempo real**. Plazos: **fabricantes e importadores
hasta 2027-11-05**, **minoristas hasta 2030-05-05**.

**El diagnóstico que define la receta:** el Inmetro publica el QR para que **un humano** compruebe el
estado, **no un *endpoint* para que lo compruebe una máquina**. Es `T138` en estado puro: el deber
existe, el canal de máquina no. **Medido: `etiquetado energetico` → 0 repositorios**, y el único
repositorio del plano con autor brasileño (`guilhermenunesfhp/teste_eprel`, **Apache-2.0**, 11.357 B
`c71d239df917`) **consume el registro EUROPEO**.

**Cableado:**
1. **Lector de QR por lote** sobre fotografía de etiqueta en tienda o en catálogo (es el único
   interfaz que el Estado garantiza).
2. **Resolución del número de registro** contra el registro del Inmetro, **con la latencia y la
   forma de respuesta medidas y declaradas** — no asumir API.
3. **Diferencial contra el catálogo del cliente**: qué anuncios muestran una ENCE cuyo registro ya no
   está vigente.
4. **Capa de escaparate, condicionada**: la **Consulta Pública n.º 6 del 2026-02-23** propone exigir
   que los anuncios de productos con certificación obligatoria **muestren la imagen de la ENCE o del
   sello Inmetro y el número de registro**. ⚠️ **Es borrador y su estado final no está confirmado**
   (`1079-G7`) ⇒ **se construye como módulo activable, y se vende como preparación, no como deber.**

🟢 **Argumento de credibilidad ante el cliente brasileño, y es del propio organismo:** el mismo
Inmetro **ya publica un registro como tabla** en el PBE Veicular — **959 modelos y versiones de 43
marcas** en la actualización de agosto de 2026, con consumo, CO₂, autonomía y clase. **La capacidad
institucional existe; lo que falta es el *endpoint* para electrodomésticos.**
⚠️ No confundir **ENCE (obligatoria)** con **Selo Procel (voluntario)**: un producto puede ser clase A
**y no llevar el sello**. Escopar sobre el sello es escopar sobre un programa de adhesión.

## Receta 127 — Expediente de catálogo **multi-jurisdicción APAC** con las fechas como parámetro fechado (APAC / China + India)

**Por qué es una sola receta y no dos:** el cliente es el mismo —un fabricante que vende en los dos
mercados— y el problema es el mismo: **el calendario es por categoría de producto, no por país**.

**Parámetros fechados de China** (anuncio **发改环资规〔2026〕550号**, fechado **2026-04-20**, publicado
**2026-04-30**; **37 categorías**, 7 reglas de aplicación revisadas; **periodo de gracia de dos
años** para producto fabricado o importado antes de la fecha):
**2026-06-01** LED de vía y túnel · frigoríficos domésticos — **2026-07-01** proyectores —
**2026-08-01** calentamiento solar doméstico de agua — **2026-11-01** campanas y ventiladores —
**2027-04-01** lavadoras y lavadoras-secadoras — **2027-09-01** LED de interior.
Normas: **GB 37478-2025**, **GB 32028-2025**, **GB 26969-2025**.
⚠️ **TÜV SÜD y HKTDC discrepan en algunas fechas**; la tabla sigue a HKTDC y **debe reverificarse
contra el texto de la NDRC** (`1079-G4`). **Se carga como datos, con fuente y fecha de captura por
fila — jamás compilada.**

**Parámetros fechados de India** (***Appliance Labelling & Compliance Regulations, 2026***):
obligatorio desde **2026-01-01** para frigoríficos, televisores, cocinas de GLP, torres de
refrigeración, enfriadoras, congeladores, transformadores de distribución e inversores solares
conectados a red; **trazabilidad por código QR**; umbrales **ISEER subidos 10-14 %** (un ISEER 5,00
que era 5 estrellas en 2025 es **4 estrellas** en 2026); refuerzo de vigilancia **dirigido a
etiquetas falsas o infladas**.
⚠️ Fuentes de consultoría que se contradicen sobre ventiladores de techo y sobre caducidad de
etiquetas previas ⇒ **verificar contra `beestarlabel.com` o la Gazette** (`1079-G5`).

**Cableado:** registro de producto del cliente → **motor de reglas con vigencia** (`producto`,
`jurisdicción`, `norma`, `umbral`, `desde`, `fuente`, `capturado_el`) → **alerta por deslizamiento de
estrella**, que es el riesgo comercial real en India (el mismo equipo pierde una estrella sin cambiar
nada) → generación del artefacto de etiqueta por jurisdicción.
🥇 **El gancho de venta con vencimiento: quedan menos de cuatro meses hasta el 2027-04-01 chino
(lavadoras), y el QR indio ya es exigible.**

## Receta 128 — Servicio de **atributo de etiqueta** para e-commerce **sin tocar el PIM** (Global)

**La receta que materializa la regla dura del plano.** El cliente típico —un *retailer* o un
*marketplace*— ya tiene un PIM. Las dos opciones abiertas del mercado **no son tomables**: Pimcore
sirve **POCL**, cuyo texto hace **propietario por omisión** todo elemento no marcado (`T194`), y
Akeneo **no tiene fichero de licencia en `main`**. Y la única integración de comercio del plano,
`Facilo-es/labelfill` (plugin WooCommerce que rellena etiqueta y ficha desde EPREL con el número de
registro), **no tiene licencia** (7 variantes sondeadas).

**Arquitectura:**
1. **Servicio propio de atributo de etiqueta**, con su propia base: clave = identidad de modelo del
   cliente; valor = `{número de registro, clase, ficha electrónica, SVG, fecha de captura, régimen}`.
2. **Entrada** por la capa MIT de la `Receta 122`; **render** con `marcmarine/energy-label` (**MIT**,
   **5 ★**); **CORS** con `marcmarine/eprel-api-proxy` (**MIT**, mismo hash, mismo autor — `T199`).
3. **Salida al PIM y al escaparate SÓLO por su API pública.** El PIM es consumidor. **Cero código
   dentro de Pimcore o Akeneo** ⇒ su licencia deja de ser un problema del proyecto.
4. `Facilo-es/labelfill` **se lee como referencia de los campos que WooCommerce necesita y no se
   importa.**
5. **La ficha electrónica es el entregable que crece**: la propuesta del 2026-06-24 la vuelve
   **completamente electrónica y accesible a través de EPREL**, y **elimina la subida de la imagen de
   etiqueta por el proveedor**. ⇒ El servicio debe tratar el SVG como **derivado recalculable**, no
   como activo almacenado.

🟢 **Y la prueba de que la arquitectura es la correcta está en el propio censo:** las cuatro piezas
MIT cubren **todo el camino de la API a la etiqueta impresa**, y **ninguna de ellas vive dentro de un
PIM**. El mercado ya resolvió la capa de acceso y dejó libre exactamente la capa que se factura.

## Qué **no** proponer en este plano (medido en el pase 35)

- 🔴 **No customizar Pimcore ni Akeneo.** POCL hace **propietario por omisión** lo no marcado
  (24.927 B `dd801206d504`) y Akeneo **no tiene licencia localizable en `main`** (7 rutas, 7× 404).
  **Determinación por fichero antes de una línea de código**, o no se entra (`T194`).
- 🔴 **No construir sobre la API de EPREL sin plan de contingencia contractual.** La terminación es
  **«at its sole discretion»**. Un producto con punto único de fallo contractual **se vende dos veces:
  la segunda gratis** (`T192`).
- 🔴 **No vender la auditoría de lo declarado AL FABRICANTE.** El producto le audita; el comprador es
  el *retailer*, la autoridad de vigilancia o la asociación de consumidores (`T196`).
- 🔴 **No traducir clases energéticas entre regímenes.** Métodos de ensayo y umbrales son nacionales;
  «clase A UE ≈ ENERGY STAR» es falso y reclamable (`Receta 125`).
- 🔴 **No vender la reforma europea como obligación.** **COM/SWD(2026) 565** del **2026-06-24** es
  **PROPUESTA**; la etiqueta impresa y la subida de imagen **siguen vigentes**.
- 🔴 **No vender un producto de etiquetado al DISTRIBUIDOR europeo como si inscribiera.** El deber de
  inscripción es **del proveedor**; el distribuidor **muestra** la etiqueta y **facilita** la ficha.
  Y la propuesta de 2026 va en dirección de **aligerar** al distribuidor, no de cargarle.
- ⚠️ **No prometer un *endpoint* del Inmetro.** Brasil garantiza un **QR para consulta humana**, no una
  API. Se mide la latencia y la forma de respuesta antes de comprometer un SLA (`Receta 126`).
- ⚠️ **No compilar las fechas de China ni de India.** Las fuentes **se contradicen entre sí**
  (`1079-G4`, `1079-G5`). Van como datos con fuente y fecha de captura por fila.
- ⚠️ **No importar `CloudCorpRecords/labelproof`** aunque su MIT esté leído: **832 repositorios en la
  cuenta** ⇒ salida no revisada (`T200`).
- ⚠️ **No atribuir `eprel-public-api-bundle`.** Su concedente es **«Your Name»**: usable, no
  atribuible (`T198`).
- 🟢 **No descartar el plano por su techo de 5 ★.** En un plano de **registro**, el techo de estrellas
  bajo **no** es evidencia de vacío: hay **35 repositorios reales y 12 permisivos** (`T195`). Esta KB
  ha descartado planos por ese error.

## Receta 129 — **Bróker de consentimiento Open Energy** para la ventana brasileña (LATAM / Brasil)

**Deber y fecha.** ANEEL **REN 1.175/2026** (DOU **2026-11-04**): autoacceso del titular por interfaz
estandarizada a **2027-11-04** (~11 meses); compartición entre instituciones por **API con
consentimiento previo** a **2028-11-04** (~23 meses). Gratuito y sujeto a **LGPD**.

**Por qué esta receta y no otra.** Es el único punto de esta KB donde **no se llega tarde**: el deber
no ha vencido y la oferta abierta es **2 repositorios**. Y existe un modelo de referencia maduro en
la misma jurisdicción y el mismo regulador-tipo: el **Open Finance brasileño**, cuyos patrones de
consentimiento, directorio de participantes y certificación son públicos.

**Cableado.**
1. **Capa de formato (tomada, no construida).** `lvzon/dsmr-p1-parser`
   ([repo](https://github.com/lvzon/dsmr-p1-parser), **Apache-2.0**, 11.357 B / `sha256
   b40930bbcf80`) para `IEC 62056-21`, o `ndokter/dsmr_parser`
   ([repo](https://github.com/ndokter/dsmr_parser), **MIT**, 1.089 B / `sha256 30d74a38563c`,
   push 2026-12-06) si el stack es Python. ⚠️ **Los contadores brasileños NO son DSMR**: lo que se
   reutiliza es el **modelo de decodificación de trama y la suite de pruebas**, no el dialecto.
   Declararlo así en la propuesta.
2. **Agregado raíz = el PERMISO, no el dato.** Modelar `Consentimiento{titular, alcance
   (consumo|facturación|medición), institución receptora, otorgado_en, vence_en, revocado_en,
   base_legal_LGPD}`. 🔴 **Diseñar la caducidad por omisión como CONFIGURABLE**: una fuente afirma que
   la compartición cesa sola al vencer el plazo, **y no está verificado** (hueco 3 del pase). Un
   *flag* cuesta nada ahora y un rediseño cuesta el proyecto después.
3. **Sigilo y no retransmisión como invariante de código, no de contrato.** La norma prohíbe al
   receptor retransmitir. ⇒ marcar el dato con su consentimiento de origen y **rechazar en el
   borde** cualquier egreso cuyo destino no sea el receptor autorizado.
4. **Capa agéntica encima, y sólo aquí.** Un agente que responde «¿cuánto consumí y con qué
   comercializador me conviene migrar?» contra el dato ya autorizado. Base: `Power-Agent/PowerMCP`
   ([repo](https://github.com/Power-Agent/PowerMCP), **MIT**, 250 ★) como patrón de servidor MCP.
   🔴 **El agente NUNCA es el sujeto del consentimiento: consume un token ya otorgado al operador
   humano.** No se pide consentimiento a un agente.

**Entregable y por qué es defendible.** Un bróker de consentimiento conforme a REN 1.175/2026 con
los dos plazos como **parámetros fechados**, no como constantes. ⚠️ **Toda cita regulatoria de esta
receta es secundaria**: verificar contra el texto de la ANEEL antes de firmar plan de cumplimiento.

---

## Receta 130 — **`Permission Administrator` de referencia** para el Reglamento (UE) 2023/1162 (EMEA)

**El hueco, medido.** `permission administrator energy in:name,description` → **0 repositorios**.
`AMCD metering consumption data` → **0**. El rol que la Unión creó **exclusivamente** para conceder y
revocar permisos no tiene **ni una** implementación abierta, y la guía de interoperabilidad **CIM**
aprobada por el **ICTC de ENTSO-E** existe como PDF sin código.

**Qué se construye.** El servicio que ejecuta la **cadena de cuatro saltos** de `T208`:
```
(1) titular ──revoca──▶ Permission Administrator
(2) Permission Administrator ──informa──▶ Metered Data Administrator
(3) Metered Data Administrator ──CESA la transferencia──  (obligación NEGATIVA: hay que probarla)
(4) Permission Administrator ──notifica──▶ eligible party
(+) eligible party que cesa su servicio ──DEBE avisar──▶ Permission Administrator
```

**Cableado.**
1. **Servidor de autorización.** `ConsumerDataRight/authorisation-server`
   ([repo](https://github.com/ConsumerDataRight/authorisation-server), **MIT**, 8 ★, push
   2026-10-15) como **patrón de referencia**: es el servidor de autorización de un régimen
   estatutario real y vivo, con el ciclo de consentimiento ya modelado. 🟢 **Es la mejor pieza
   reutilizable del plano y viene del lado australiano, no del europeo.**
2. **Registro de participantes.** `ConsumerDataRight/mock-register`
   ([repo](https://github.com/ConsumerDataRight/mock-register), **MIT**, 28 ★) para el directorio de
   *eligible parties*.
3. **Interfaz de datos.** `GreenButtonAlliance/OpenESPI-GreenButton-Java`
   ([repo](https://github.com/GreenButtonAlliance/OpenESPI-GreenButton-Java), **Apache-2.0**,
   11.357 B / `sha256 c71d239df917`, push **2026-12-07**) para el lado `Metered Data Administrator`.
   🔴 **Tomar ESTE repo, no los tres archivados el 2025-07-01** — la documentación y los forks de
   internet apuntan al árbol muerto (`T209`).
4. **El paso 3 es el entregable técnico de verdad.** «Dejar de transferir» es una **obligación
   negativa**, y una obligación negativa **se demuestra con un rastro**, no con un borrado. ⇒ registro
   append-only de *cada* decisión de acceso con el consentimiento vigente en ese instante.

**La pieza de arquitectura que diferencia la propuesta.** El **considerando 16** advierte que el
contador puede ser **equipo terminal**, con lo que el **art. 5(3) de ePrivacy** puede aplicar junto al
RGPD y al derecho energético. ⇒ **ofrecer el análisis de triple régimen como entregable
separado.** Un competidor que sólo lea la norma energética no lo verá.

---

## Receta 131 — **Expediente de habilitación de tercero, una vez por utility** (North America)

**El problema, y es estructural, no técnico.** No hay deber federal: el acceso se manda por comisión
estatal, utility por utility (`N236` de automotive: estatal ⇒ 50 esquemas). Y el nombre del estándar
**no distingue** la descarga manual (**DMD**) de la API OAuth (**CMD**), de modo que una utility
puede decir «Green Button» con verdad sin ofrecer nada automatizable.

**Entregable: un expediente repetible, parametrizado por utility.**
1. **Discriminador de arranque, y va primero.** Por cada utility, responder: ¿**CMD** en producción,
   o sólo **DMD**? ¿*sandbox* disponible? ¿exige **Data Security Agreement**? ¿certificada **NAESB
   REQ.21 ESPI v3.3**? ¿alineada con **DOE DataGuard**? **Sin estas cinco respuestas no hay
   estimación posible** — y la diferencia entre CMD y DMD es la diferencia entre un producto y un
   formulario.
2. **Cliente de formato.** `asciipip/greenbutton-python`
   ([repo](https://github.com/asciipip/greenbutton-python), `NOASSERTION` → **Apache-2.0 forma
   corta**, 642 B / `sha256 6eef22294446`, **30 forks sobre 15 ★**) para parsear ESPI. ⚠️ **Leer el
   fichero `NOTICE` antes de redistribuir**: es la forma *POINTS*, concede señalando.
3. **Capa de permisos.** Reutilizar la de la `Receta 130`: **el modelo de consentimiento es el mismo
   en las cuatro regiones** (`T207` del pase 36: el mecanismo convergió, el obligado divergió).

🟢 **Por qué se vende.** Es trabajo que **todo** cliente que quiera leer consumo en EE. UU. debe
hacer **una vez por utility**, que no existe como software abierto, y cuyo coste el cliente
sistemáticamente subestima porque el nombre del estándar sugiere uniformidad que no existe.
⚠️ Los estados de despliegue por utility de este pase son de **fuente comercial con fechas
inconsistentes**: el expediente debe **re-verificar**, no heredar.

---

## Receta 132 — **Lectura de consumo sin deber: el bypass hecho bien** (Global, y con sus límites dichos)

**Cuándo aplica y cuándo NO.** Aplica a eficiencia energética en sitio propio, piloto industrial,
submedición, demostrador. 🔴 **NO aplica a una cartera de clientes finales**: requiere presencia
física, no produce rastro de auditoría regulatorio y no implementa revocación institucional. **El
bypass es donde está el código; el canal sancionado es donde está el cliente.**

**Cableado, y la regla de selección es el hallazgo.**
🔴 **Tomar del MEDIO de la distribución, nunca del tope** (`T210`). Los dos repos más estrellados del
plano son inusables:

| ❌ NO tomar | ★ | Por qué |
|---|---|---|
| `dsmrreader/dsmr-reader` | 499 | **CC BY-NC 4.0** (13.754 B / `603a3d10a306`): prohíbe uso comercial |
| `UtilitechAS/amsreader-firmware` | 473 | **Fair Source 0.9** (1.905 B / `3d1aa1d0fe46`): **«Use Limitation: 5 users»** |
| `zuidwijk/dsmr` | 227 | **sin licencia** (10 sondas) |
| `matthijskooijman/arduino-dsmr` | 145 | **sin licencia**, y **125 forks** que no lo comprobaron |

| ✅ SÍ tomar | ★ | Licencia verificada en bytes |
|---|---|---|
| `ndokter/dsmr_parser` | 133 | **MIT** 1.089 B / `30d74a38563c`, push 2026-12-06 |
| `lvzon/dsmr-p1-parser` | 60 | **Apache-2.0** 11.357 B / `b40930bbcf80` (C/Ragel, `IEC 62056-21`) |
| `nrocco/smeterd` | 32 | **MIT** 1.059 B / `701db7bea86e` |
| `svrooij/smartmeter2mqtt` | 31 | **MIT** 1.074 B / `7a87a4d246d6` (a MQTT) |
| `ruudverheijden/node-p1-reader` | 29 | **MIT** 1.082 B / `bea13f4c8fa0` (Node) |
| `mp3llll/iec-p1-esphome-3phase` | 31 | **MIT** 1.096 B / `65903ca40507` (**Kaifa trifásico, Israel**) |

**Capa agéntica.** `discostu105/lox` ([repo](https://github.com/discostu105/lox), **Apache-2.0**,
11.358 B / `sha256 cfc7749b96f6`, 41 ★, push **2026-12-07**): servidor MCP sobre controlador
doméstico. Es el **único artefacto agéntico permisivo y vivo del plano** — y está del lado del
bypass, lo que confirma `T207`.

---

## Qué **no** proponer en este plano (medido en el pase 36)

- ❌ **No proponer el bypass como solución de cartera.** Sin presencia física no hay trama P1, y sin
  rastro de consentimiento no hay nada que presentar a una comisión estatal ni a la ANEEL.
- ❌ **No tomar `dsmrreader/dsmr-reader` (499 ★) por su popularidad.** Es **CC BY-NC 4.0**: un escáner
  de dependencias lo marca como «licenciado» y el build pasa. **Prohíbe el uso comercial.** Tercera
  aparición de CC-BY-NC sobre código en esta flota.
- ❌ **No tomar `UtilitechAS/amsreader-firmware` (473 ★) sin leer el número.** «Use Limitation: **5
  users**» — menos que el equipo del proyecto (`T211`, forma *CAPS*).
- ❌ **No partir de los tres `OpenESPI-*-java` archivados el 2025-07-01**, por mucho que los
  tutoriales apunten ahí. El vivo es `OpenESPI-GreenButton-Java` (`T209`).
- ❌ **No asumir que `ConsumerDataRight/mock-data-holder-energy` está mantenido**: está **archivado
  desde 2023-11-29**, aunque sus hermanos de banca estén vivos (`T214`). **Comprobar `archived` por
  repo, nunca por organización.**
- ❌ **No prometer un *connector* «para LATAM» o «para EMEA».** El connector se escribe **una vez por
  OBLIGADO**: utility (EE. UU.), `Metered Data Administrator` (UE), comercializador (Australia),
  distribuidora o comercializadora (Brasil).
- ❌ **No citar la fecha de aplicación del Reglamento (UE) 2023/1162**: no está medida
  (`eur-lex.europa.eu` da 403 en este entorno).
- ❌ **No usar `smart meter data access` como censo de arranque**: su tope son tres volcados de
  *chain-list* de Ethereum (`T217`). Acotar con `in:name` o entrecomillar.
- ❌ **No pedir consentimiento a un agente.** El sujeto del consentimiento es siempre el titular
  humano; el agente consume un token ya otorgado.

## Receta 133 — **Computador de conformidad de los cuatro indicadores** del Reglamento (UE) 2024/1364, con tres valores de verdad (EMEA) — 🟢 **EJECUTADA: 17 CASOS, 0 FALLOS, EXIT 0**

**El problema que resuelve:** los cuatro indicadores del deber (`PUE`, `WUE`, `ERF`, `REF`) son
cocientes, y **un cociente cuyo numerador no está medido no es un número pequeño: no es un número.**
La capa abierta hoy sustituye silenciosamente los que faltan (`T220`).

**Cableado:**

```
[netbox-community/netbox — Apache-2.0]        ← activo y jerarquía eléctrica (PowerFeed = clave)
            ↓ (sólo entidad y placa: W, nunca Wh — T225)
[serie temporal al lado: scaphandre Apache-2.0 / perun BSD-3 / powerapi BSD-3]
            ↓ energía de TI medida (DENOMINADOR)
[lecturas de BMS/enfriadoras por Modbus/BACnet — fuera de TI, dato del cliente]
            ↓ energía de instalación medida (NUMERADOR)
[Receta 133: resolutor de 3 valores — código propio, MIT del cliente]
            ↓ REPORTABLE(valor) | NOT_APPLICABLE | NOT_VERIFIABLE
[expediente + envío al registro europeo]
```

**La regla, y es el producto:**

| Valor | Cuándo | Invariante |
|---|---|---|
| `REPORTABLE` | **ambos** lados del cociente medidos por separado | **el único que lleva número** |
| `NOT_APPLICABLE` | la planta **no existe** (p. ej. `ERF` sin recuperación de calor) | ausencia **estructural**, no falta de dato |
| `NOT_VERIFIABLE` | falta un lado, o el valor se asume | **nunca lleva número** |

🟢 **Implementada y corrida en esta sesión: `17 casos / 0 fallos / 0 violaciones del invariante /
exit 0`.** Casos que importan, y dos de ellos son trampas reales medidas en el pase:

- **La trampa de `codecarbon`**: `PUE = 1,0` **sin contador separado de instalación** →
  `NOT_VERIFIABLE`, **no** `1,0`. Con contador, el mismo 1,0 **sí** es `REPORTABLE`.
- **La trampa de `WUE = 0`**: sin contador de agua → `NOT_VERIFIABLE`. **Con** contador y cero real
  (circuito cerrado) → `REPORTABLE(0.0)`. **El cero medido y el cero por omisión no son el mismo
  cero, y es la distinción que la librería más estrellada no hace.**
- `PUE < 1` → `NOT_VERIFIABLE` por **imposibilidad física**, antes de cualquier regla de negocio.
- `ERF` **sin planta de recuperación** → `NOT_APPLICABLE`; **con** planta y sin medir →
  `NOT_VERIFIABLE`. **Son dos estados distintos y el reglamento los distingue.**
- Umbral: **499 kW → fuera de alcance; 500 kW → dentro** (el borde se prueba, no se supone).

⚠️ **Límite declarado, igual que en `travel-45` y `automotive-32`:** los tests prueban que la
implementación respeta **la regla que se le dio**, no que la regla esté vigente. **Ningún texto
normativo primario se leyó en este pase** (ver huecos declarados).

## Receta 134 — **La serie temporal AL LADO de NetBox**, atada al `PowerFeed` (Global)

**Por qué existe:** `T225` — NetBox modela **vatios permisibles de placa** y el deber pide
**kilovatios-hora medidos**. La magnitud no está en el esquema, así que **no se sustituye NetBox: se
le añade la dimensión.**

- **Fuente de verdad del activo:** `netbox-community/netbox` (Apache-2.0, 22.050 ★) — `PowerPanel`
  y `PowerFeed` ya dan la jerarquía eléctrica y el `id` estable que sirve de clave.
- **Denominador:** `hubblo-org/scaphandre` (Apache-2.0) exportando a Prometheus, o
  `powerapi-ng/powerapi` (BSD-3) donde haga falta un medidor definido por software, o
  `Helmholtz-AI-Energy/perun` (BSD-3) en cargas HPC/Python.
- **Numerador:** lecturas de BMS por Modbus/BACnet. 🔴 **Aquí no hay pieza abierta tomable**: el
  líder del numerador (`openDCIM`, 372 ★) **no trae fichero de licencia** (`T224`).
- **Pegamento:** una tabla de series temporales con `power_feed_id` como clave foránea lógica a
  NetBox. **No se toca el esquema de NetBox** — así la actualización del upstream nunca rompe el
  expediente.
- **Arriba:** `Receta 133` para el veredicto, y sólo entonces el envío.

⚠️ **Ecosistema de *plugins* de NetBox SIN CENSAR**: es posible que alguno ya aporte la dimensión.
**Medirlo antes de construir** es el primer día del compromiso, no una suposición.

## Receta 135 — **Migrar el valor por omisión, no reescribir la librería** (Global, y es la más barata del pase)

**El hallazgo que la hace posible:** `codecarbon` **ya** tiene la conducta correcta en su ruta SCI
(*«report it as unknown rather than 1»*, con test que asserta `None`) y la incorrecta en su
`dataclass` (`pue: float = 1`, `wue: float = 0`) — `T220` y `T221`.

1. En todo consumo propio de `codecarbon`, **prohibir el `PUE` por omisión**: pasar el valor
   explícitamente o no pasarlo y tratar la salida como `NOT_VERIFIABLE` (`Receta 133`).
2. Consumir la **salida SCI**, no el CSV heredado, porque es la que propaga `None`.
3. Contribuir aguas arriba el cambio de omisión (MIT, 1.135 B · `6a2e9da66edc`: contribución
   permisiva sin fricción legal). **Es una PR de deuda técnica localizada, no un rediseño** — y eso
   es lo que la hace aceptable.
4. En el informe al cliente, **separar siempre «1,0 medido» de «1,0 por omisión»**. Son el mismo
   número y afirmaciones opuestas.

## Receta 136 — **Memo de alcance de deberes que NO existen** para North America (North America)

**Tercera vez que esta flota construye el mismo entregable negativo** (retirada y odómetro en
automotive; aquí el deber declarativo). En NA **no hay deber federal**: la
*Data Center Water and Energy Transparency Act of 2026* (**S. 4213**) **es un proyecto de ley, no
ley**. Lo que existe es **estatal, desigual y sobre todo de AGUA**:

| Jurisdicción | Estado | Qué obliga realmente |
|---|---|---|
| **New Jersey** | 🟢 **promulgado** | Reporte de **energía Y agua**; la BPU **publica** el dato en su web **en 30 días**; programa inicial de **3 años** |
| **Virginia** | 🟢 **promulgado** (HB 496, SB 553) | 🔴 **Sólo AGUA**: el suministrador reporta volúmenes **mensuales** a centros con permiso de aire estatal. **Ningún requisito de `PUE`** |
| **Illinois** | ⚠️ **sin confirmar** | SB 2181 exigiría reporte **anual** de energía y agua desde 2026-01-01 |
| **California** | ⚠️ **propuesta** | AB 1577: reportes **mensuales** a la CEC de consumo **y de *effectiveness*** |
| **Michigan** | ⚠️ **propuesta** | SB 762 |

**El entregable es un memo que dice por escrito qué deberes NO existen**, con el mapa por estado y
las fechas. ⇒ **En NA el entregable recurrente de esta flota sigue siendo un HALLAZGO NEGATIVO**, y
aquí tiene una vuelta propia: **el dato de agua ya es público en New Jersey por obligación de la BPU**
⇒ **se puede construir el *benchmark* competitivo con dato del propio regulador, sin pedirle nada al
cliente.** Es el gancho comercial más barato del plano.

## Receta 137 — **Paquete de acreditación *Redata*** para la ventana brasileña (LATAM / Brasil)

**Por qué ahora:** la **Lei 15.504/2026** (sancionada **2026-09-15**) crea el régimen especial de
tributación y **condiciona la habilitación** a criterios e indicadores de sostenibilidad **+
publicación de informes periódicos en sitio accesible**. ⇒ **El interlocutor no es el obligado a
cumplir: es el que PIDE ENTRAR** (`T227`), y por eso no hay que convencerlo de nada.

- **Entregable 1 — el expediente de habilitación**: `Receta 133` con las reglas brasileñas, y la
  **lista explícita de lo que aún NO está medido** (los umbrales dependen de reglamento).
- **Entregable 2 — el sitio de publicación**: la ley exige informes periódicos **accesibles**;
  conviene generarlos del mismo expediente, no a mano, para que número publicado y número acreditado
  **no puedan divergir**.
- **Entregable 3 — el seguimiento del reglamento**: la ley remite a reglamento para fuentes
  elegibles y umbrales. **Quien tenga el expediente parametrizado el día del reglamento gana el
  mercado**; quien lo tenga cableado al `PUE ≤ 1,2` de la MP 1.318/2025 **tendrá que rehacerlo**.

🔴 **NO CABLEAR NÚMEROS:** `PUE ≤ 1,2` y `WUE ≤ 0,05 L/kWh` vienen de la **MP 1.318/2025**, previa a
la ley; **no se confirmó que sobrevivieran al texto sancionado.** Parametrizar, nunca constantes.

## Qué **no** proponer en este plano (medido en el pase 37)

- ❌ **No proponer una «plataforma de PUE».** La población entera del indicador son **11 repos, techo
  4 ★ y 8 sin licencia**; la cumbre es **CC BY-NC 4.0**. No hay nada que integrar: hay que construir.
- ❌ **No tomar `openDCIM`** (372 ★). **No trae fichero de licencia** sobre 27 rutas probadas; su
  «GPL v3» vive en un campo de descripción editable (`T224`). Y si valiera, **sería GPL-3.0**.
- ❌ **No derivar un `PUE` de NetBox.** Tiene la entidad y no la magnitud: `kwh`/`energy`/
  `consumption` = **0** en su modelo de potencia (`T225`).
- ❌ **No usar `codecarbon` con su `PUE` por omisión** para nada que vaya a un regulador: afirma 1,0
  y 0 sin avisar (`T220`). Usar la ruta SCI (`Receta 135`).
- ❌ **No censar `DCIM` a secas** (779, **5,4 % de señal**): es la carpeta de la cámara de Android
  (`T223`). Entrecomillar `"data center infrastructure management"` **y** la variante `centre`.
- ❌ **No censar `PUE` ni `MID` como anclas en una KB en castellano** sin `\bXXX\b` y sin respetar la
  caja: dieron **1.221** y **332** aciertos **falsos todos** (`T229`).
- ❌ **No vender las bandas A–G ni la fecha de 2027-08-15**: fuente única, sin verificar (`T228`).
- ❌ **No vender el mismo entregable en las cuatro regiones**: son cuatro especies de deber con cuatro
  interlocutores y cuatro pruebas de aceptación (`T226`).
- ❌ **No tratar `ERF = 0` y `ERF` no aplicable como lo mismo.** Sin planta de recuperación es
  `NOT_APPLICABLE`; con planta y sin medir es `NOT_VERIFIABLE`. Reportar `0` en el primer caso es
  declarar un dato que nadie midió.

## Receta 138 — **La puerta de dos ejes: censar un deber de CONDUCTA antes de presupuestarlo** (Global, y es la que evita el error de 741 repos)

**Problema que resuelve.** Un censo de un solo eje declaró «cubierto» un plano que vale 1. Las 741
piezas de respuesta de la demanda (`"demand response"` 589 + `"OpenADR"` 152) parecen el punto de
partida del *ride-through* y aportan **0 %**, porque operan en minutos y por precio.

**Puerta, en este orden y con los cuatro censos escritos:**

1. **Eje A — lado de la frontera regulada.** ¿Obliga al que **produce** o al que **consume**? ¿Al
   que **emite** o al que **recibe**? (la pregunta de automotive-33 y education-p1076).
2. **Eje B — constante de tiempo de verificación.** ¿En qué plazo se comprueba el cumplimiento:
   milisegundos, minutos, un año fiscal?
3. **Censa las CUATRO celdas por separado y entrecomilladas**, y escribe los cuatro números.
4. **Regla de parada:** si la celda del deber vale <10 y alguna otra vale >100, **no reutilices la
   celda poblada**: nómbrala explícitamente como no sustituible y di por qué.
5. **Comprueba la frecuencia de muestreo del dato del cliente contra el eje B** (`T240`). Si
   difieren en tres órdenes de magnitud, el proyecto empieza por instrumentación.

**Verificación del instrumento:** ningún censo con **guion y ceros de relleno** (`"CLO-001"` → 199
con precisión 0/6) y ningún término que sea **homógrafo de locución corriente** (`"ride-through"` →
213 con 2 buenos de 8). **Entrecomillar no salva a ninguno de los dos.**

## Receta 139 — **El servidor MCP que falta: sacar el transitorio del camino GPL-3** (North America, y es el entregable más limpio del pase)

**Hallazgo que la motiva.** `Power-Agent/PowerMCP` (**250 ★, MIT**, 1.068 B `ff9add31be2d`) expone
17 motores; **el único que simula transitorios es ANDES**, que es **GPL-3.0-or-later** (35.915 B
`1c5876998026`) etiquetado `NOASSERTION`, y se instala con un `extra` llamado `opensource`.

**Cómo se cablea, pieza por pieza:**

- **Capa de agente:** `Power-Agent/PowerMCP` (MIT) + `Power-Agent/PowerSkills` (MIT, 93 ★) sin
  tocar; su interfaz de servidor MCP ya está definida y es la que se respeta.
- **Motor sustituto, permisivo:**
  [`Sienna-Platform/PowerSimulationsDynamics.jl`](https://github.com/Sienna-Platform/PowerSimulationsDynamics.jl)
  **225 ★ BSD-3-Clause** (1.589 B `c379eea612a3`) — dominio del tiempo correcto, licencia usable.
  **Alternativa:** [`dynawo/dynawo`](https://github.com/dynawo/dynawo) **114 ★ MPL-2.0**.
- **Puente:** el patrón que PowerMCP ya usa para GenX y HOPE —motores **Julia** invocados desde
  Python contra un *checkout* local— sirve igual para un motor Julia de Sienna. **No hay que
  inventar el mecanismo: hay que instanciarlo.**
- **Sustrato de conversión de casos:** `PowerIO`, que PowerMCP trae en el **core** (no en un extra)
  y que es el documento intermedio de todos sus adaptadores.
- **Entregable:** un servidor MCP nuevo, publicable bajo MIT, que deja el grafo de dependencias
  **sin copyleft** y responde la pregunta que los otros 16 motores no pueden responder.

**Puerta de licencia, obligatoria y automatizable:** resolver el grafo de `extras` del entorno
final y, para cada paquete, **leer el fichero de licencia en bytes** (no el campo SPDX). **Regla de
triaje: `NOASSERTION` + fichero >5 kB ⇒ tratar como copyleft hasta que se lea** (`T233`).

## Receta 140 — **Banco de ensayo de *ride-through*: acoplar el modelo del centro de datos al de la red** (North America, y el hueco es el ACOPLAMIENTO, no el motor)

**Por qué existe el hueco.** Los motores existen y son anteriores al deber; **lo que nadie ha hecho
es conectar el modelo del centro de datos —sus ajustes de protección, su UPS, su electrónica— con el
modelo de la red que lo contiene.** El evento que disparó toda la regulación de 2026 fue
precisamente eso: **la protección propia de los centros de datos los desconectó y agravó la
perturbación.**

**Montaje:**

- **Co-simulación:** [`GMLC-TDC/HELICS`](https://github.com/GMLC-TDC/HELICS) **182 ★ BSD-3-Clause**
  (1.605 B `ec449d4ce635`) — existe exactamente para federar dos simuladores de dominios distintos.
  ⚠️ **`NREL/HELICS` da exit=128: el slug vivo es `GMLC-TDC/HELICS`.**
- **Lado red (transitorio):** `PowerSimulationsDynamics.jl` (BSD-3) o `dynawo` (MPL-2.0).
- **Lado red (estudio previo, régimen permanente):**
  [`Sienna-Platform/PowerSimulations.jl`](https://github.com/Sienna-Platform/PowerSimulations.jl)
  **320 ★ BSD-3** o [`e2nIEE/pandapower`](https://github.com/e2nIEE/pandapower) **1.342 ★ BSD-3**
  (1.702 B `115ae3808a95`, etiquetado `NOASSERTION` — **es permisivo, leído**).
- **Lado carga:** el modelo de la instalación, que **lo aporta el cliente** y es el verdadero
  entregable regulado (ver la vertical de este pase: el deber se cumple entregando un **fichero de
  modelo**, no un informe).
- **Conducción por agente:** PowerMCP sobre el conjunto, para generar escenarios y redactar el
  estudio — el caso de uso que su propio README ya demuestra para análisis de contingencias.
- **Salida vendible:** el juego de ajustes de protección defendido con simulación, en el formato del
  simulador del operador de red.

## Receta 141 — **Expediente de acceso, no expediente de cumplimiento** (LATAM / Brasil y Chile)

**Por qué cambia el entregable.** En LATAM **el deber de conducta todavía no existe**; lo que existe
y está cuantificado es la **cola de acceso**: **38 GW** de solicitudes de parecer en Brasil y
estudios federales que pasaron de **19,8 a 26,2 GW en poco más de dos meses**, con **205 centros en
operación** (MME, junio de 2026) y el **acceso directo a transmisión autorizado por ANEEL** en
septiembre de 2026 (**1,8 GW** previstos a 2033).

**Montaje:** estudio de conexión con `pandapower` (BSD-3) o `PowerSimulations.jl` (BSD-3) +
`PyPSA` (MIT, 2.276 ★, 1.080 B `25c9ed965716`) para el escenario de red; **el paquete de
elegibilidad de `Receta 137`** (régimen REDATA, Ley 15.504 de 2026-09-15) reutilizado tal cual para
la parte fiscal; y **la caracterización dinámica de `Receta 140` incluida como anexo voluntario** —
porque Brasil no la exige hoy y el deber norteamericano la exigirá, de modo que **anticiparla
diferencia la oferta sin coste regulatorio**.

⚠️ **Chile es otro encargo, no el mismo:** allí el bloqueo es **ambiental y de litigio** (diseño de
Cerrillos abandonado tras la vía judicial), y la energía limpia sobra mientras la red no la lleva
donde hace falta. **El entregable chileno empieza por el permiso, no por el modelo.**

## Receta 142 — **El acuerdo de conexión flexible como CONFIGURACIÓN FIRMADA por mercado** (EMEA)

**Por qué.** EMEA no regula la conducta: regula el **contrato**. Un acuerdo de conexión flexible
(FCA) condiciona el acceso a reducir carga en punta, y **el umbral, la antelación, la duración y la
compensación los fija cada contrato, no una norma común**. Si eso se cablea como lógica, cada
cliente es un *fork*.

**Montaje:** la política de reducción —umbral, rampa, duración máxima, ventana de recuperación— vive
en un **artefacto de configuración versionado y firmado por mercado y por contrato**, no en el
código; el motor de decisión es el mismo binario en todos los mercados. **Canal de señal:**
[`OpenLEADR/openleadr-python`](https://github.com/OpenLEADR/openleadr-python) **161 ★ Apache-2.0**
para la parte OpenADR —**válida aquí, porque un FCA SÍ se resuelve en minutos**— y
[`eclipse-volttron/volttron-core`](https://github.com/eclipse-volttron/volttron-core) **20 ★
Apache-2.0** para el agente local sobre los activos. 🔴 **Y la frontera, dicha explícitamente al
cliente: OpenADR cubre el FCA y NO cubre el *ride-through*. Son dos deberes en dos constantes de
tiempo, y venderlos como uno es el error que `T230` mide.**

🔵 **Hereda la forma de `P564` de automotive-33** («la política de escalada como configuración
firmada por mercado»): es el mismo patrón, en otra industria y con otro instrumento jurídico — lo
que sugiere que **«la política regulada va en configuración firmada, no en código» es un patrón de
flota, no de industria.**

## Qué **no** proponer en este plano (medido en el pase 38)

- ❌ **No ofrecer respuesta de la demanda como punto de partida del *ride-through*.** Son 741 repos
  en el dominio del **precio y los minutos**; el deber es **tensión y milisegundos** (`T230`).
  Aportan 0 %, y la palabra «flexibilidad» es la que lo esconde.
- ❌ **No instalar `powermcp[opensource]` en un entregable propietario.** Arrastra **ANDES, que es
  GPL-3** (35.915 B, etiquetado `NOASSERTION`). Usar `Receta 139` (`T232`).
- ❌ **No filtrar artefactos por `license.spdx_id`.** En este plano descarta `pandapower` (BSD-3
  real) y conserva `thingsboard` (**BSL 1.1 comercial**), los dos como `NOASSERTION` (`T233`).
- ❌ **No desplegar ThingsBoard como sustrato multi-cliente.** `Change Date` a cuatro años y
  `Additional Use Grant` limitado a **una instalación** y a uso **no competidor**; sin Apache-2.0 en
  las 4 rutas probadas (control `README`→200).
- ❌ **No construir un servicio sobre OpenEMS sin decidir el AGPL-3.0 antes.** Obliga a publicar el
  código del servicio, y el repo **no trae fichero de licencia en 8 rutas raíz** probadas.
- ❌ **No prometer un informe de cumplimiento con la telemetría instalada del cliente.** Muestrea en
  segundos o minutos; el hueco de tensión dura **80-200 ms** (`T240`). Primero el sensor.
- ❌ **No derivar un *ride-through* de `pandapower`, `PyPSA`, `OpenDSS`, `Egret` ni `GenX`:** no
  tienen dominio del tiempo. Es un fallo de **dominio**, no de calidad.
- ❌ **No citar `NREL/HELICS`, `NREL-Sienna/PowerSimulationsDynamics.jl` ni
  `intelligent-environments-lab/CityLearn`:** el primero da **exit=128** y los otros dos están
  **traspasados** (`GMLC-TDC/HELICS`, `Sienna-Platform/…`, `citylearn-project/…`), probado por HEAD
  (`T235`).
- ❌ **No usar `B2G-Agent` pese a su resultado publicado:** una copia no está indexada y la otra
  **no tiene licencia** (`LICENSE` → 404, control `README` → 200). Sin concesión no hay uso.
- ❌ **No vender el mismo entregable en las cuatro regiones:** norma de fiabilidad, contrato,
  condición de obra e incentivo fiscal — cuatro interlocutores distintos (`T238`).

## Receta 143 — **El módulo de integridad WELMEC 7.2 que no existe** (EMEA, y es el hueco mejor definido de esta KB)

**El hueco, medido:** la **WELMEC Guide 7.2** numera requisito por requisito el software de un
instrumento MID, y `WELMEC` devuelve **0 repositorios**. No hay implementación abierta de la
especificación de software de cumplimiento más usada de Europa.

**Qué construir.** Una biblioteca que implemente los requisitos de software *legalmente relevante*
de 7.2 sobre un contador, como componente separable:

1. **Separación de software** — partición entre software legalmente relevante y el resto, con
   interfaz declarada. Patrón de referencia disponible: `hupe1980/dlms-cosem-kit`
   ([repo](https://github.com/hupe1980/dlms-cosem-kit), **MIT o Apache-2.0**, Rust *sans-I/O* y
   `no_std`) — **`sans-I/O` ES la separación que 7.2 pide**, ya resuelta arquitectónicamente.
2. **Integridad y checksum del ejecutable legalmente relevante** + registro de versión.
3. **Recuperación tras perturbación** (*«the software shall recover from a disturbance to normal
   processing»*): máquina de estados con reanudación verificable.
4. **Número de dígitos** (I3-9, Anexo V art. 5.2) como invariante comprobable, no como formato de
   presentación.
5. **Registro de eventos** no borrable para intervenciones y actualizaciones de firmware.

**Cableado:** `dlms-cosem-kit` (MIT/Apache-2.0) como capa de protocolo → el módulo nuevo como *crate*
aparte → `cB-Sigma/dlms-sim` ([repo](https://github.com/cB-Sigma/dlms-sim), **Apache-2.0**) como
banco de pruebas, que ya trae **contadores simulados y concentrador**.
🟢 **Toda la cadena es permisiva**: el entregable puede publicarse o cerrarse a voluntad del cliente.
⚠️ **No reclamar conformidad.** Esto produce un **candidato a examen** por un organismo notificado,
no una certificación. **Decirlo en la propuesta, por escrito.**

## Receta 144 — **Servidor MCP sobre el único banco de ensayo del deber con licencia usable** (North America, y es el entregable más limpio del pase)

**Pieza central:** `epri-dev/c12test` ([repo](https://github.com/epri-dev/c12test)) — la herramienta
de EPRI que prueba la conformidad de contadores con **ANSI C12.18/C12.19/C12.21/C12.22**, **12★**.
🥇 **Su licencia, leída en bytes, es BSD-3-Clause + MIT** (2.618 B `8c810e16a8fc`: BSD-3 de EPRI
1.506 B + MIT de Elster Solutions 1.088 B). **El catálogo la muestra como `NOASSERTION`, y eso es lo
único que la separa de ser una elección obvia.**

**Cableado**, calcado del patrón `Power-Agent/PowerMCP` (**MIT**, 250★, anclado en el pase 38):
un servidor MCP por motor, herramientas de sólo lectura primero.

- `run_conformance(meter_profile, standard)` → ejecuta `c12test` contra un perfil y devuelve el
  resultado estructurado.
- `explain_failure(result)` → mapea el fallo al apartado de la norma.
- `diff_profiles(a, b)` → compara dos perfiles de contador, que es la tarea real cuando cambia el
  firmware.

⚠️⚠️ **Dos avisos que van en la propuesta.** **(a)** `c12test` tiene **push de 2021-08-25**: cinco
años congelado — hay que presupuestar su mantenimiento, no sólo su uso. **(b)** La norma que prueba
(**C12.1**) es **justo la que `C12.46` viene a sustituir a finales de 2027**: el trabajo tiene valor
hoy y **vencimiento conocido**. 📌 **Eso no lo invalida, lo cotiza: es un puente de tres años con
fecha, y el cliente lo entiende mejor que una promesa indefinida.**

## Receta 145 — **La matriz de firma: un producto, cuatro expedientes, y dos de ellos se contradicen** (Global, y es el entregable que la divergencia regional hace inevitable)

**El problema, medido:** el mismo contador necesita en 2026-2027 cuatro expedientes incompatibles, y
**Brasil e India se contradicen en quién firma**:

| Región | Instrumento | Quién certifica la unidad | Estado |
|---|---|---|---|
| **EMEA** | MID 2014/32/EU Anexo V **MI-003** + **WELMEC 7.2** | **Organismo notificado** | 🟢 **en vigor** |
| **North America** | `ANSI C12.1-2026` hoy → **`C12.46`** (de OIML R 46) | Laboratorio acreditado | 🟡 **publicación ≈ fin de 2027, ya deslizada antes** |
| **APAC / India** | **Parte XIV** del Octavo Anexo, *Legal Metrology (General) Fifth Amendment Rules, 2026* | **El Estado**, con **reverificación periódica** | 🟡 **180 días tras publicación (≈ mar-2027)** |
| **LATAM / Brasil** | INMETRO **Portaria 657/2025** (RTM: **Portaria 221/2022**) | 🔴 **EL PROPIO FABRICANTE**, por Declaración de Conformidad | 🟢 **vigente 2026-01-01** ⚠️ *posible suspensión sin confirmar* |

**Qué se entrega:** no un lector, **una matriz de conformidad de cuatro columnas** con, por fila de
requisito: el instrumento aplicable, **quién firma**, qué evidencia exige, y la fecha. Más un
**registro de versiones de firmware trazado contra las cuatro columnas**, porque es ahí donde el
cliente se rompe: una actualización de firmware que en Brasil la declara el fabricante, en EMEA toca
reexamen de organismo notificado y en India puede disparar **reverificación en servicio**.

⇒ ***!!! **NINGUNA CALIBRACIÓN NI NINGÚN EXPEDIENTE ÚNICO SATISFACE LAS CUATRO REGIONES, Y LA RAZÓN
NO ES TÉCNICA SINO DE FIRMA: BRASIL QUITÓ AL ESTADO DE LA VERIFICACIÓN INICIAL EL MISMO AÑO EN QUE LA
INDIA METIÓ AL ESTADO EN LA REVERIFICACIÓN PERIÓDICA Y EN EL SOFTWARE.*** !!!
📌 **Es el mismo entregable que la `Receta 142` de automotive (matriz de cuatro columnas), y es la
tercera vez que la flota llega a esa forma desde un plano distinto. Trátalo como patrón, no como
hallazgo.**

## Receta 146 — **Inventario de instrumentos legalmente aprobados: el ERP que no existe, reducido a lo vendible** (APAC / India y EMEA)

**Por qué ahora:** la **Parte XIV** india escribe por primera vez **períodos de reverificación en
servicio por categoría**. Eso convierte el parque de contadores de una distribuidora en un
**inventario con fechas de caducidad legales**, y `"smart meter" "type approval"` da **0** repos:
no existe software abierto que lo gestione.

**Cableado mínimo, todo permisivo:**
1. **Base de inventario:** `EnAccess/micropowermanager`
   ([repo](https://github.com/EnAccess/micropowermanager), **MIT**, 32★, push 2026-12-08) — ya
   modela **cliente ↔ dispositivo ↔ tarifa**, que es dos tercios del esquema. **Es el CRM de utility
   abierto más cercano que tiene esta KB.**
2. **Lectura del parque:** `cB-Sigma/dlms` ([repo](https://github.com/cB-Sigma/dlms),
   **Apache-2.0**) — Go puro, **perfiles IS 15959 de la India**, suites de seguridad 0-2.
3. **Campos nuevos:** nº de aprobación de modelo, organismo/autoridad emisora, fecha de verificación
   inicial, **fecha límite de reverificación por categoría**, versión de firmware y su *checksum*
   legalmente relevante.
4. **Salida:** informe de vencimientos por categoría — el documento que el inspector pide.

⚠️ **Lo que NO sirve aquí, y conviene decirlo antes de que lo pregunten:** **Odoo** (**LGPL-3.0**,
43.529 B `abc09dad5f84`, 56.380★) e **iDempiere** (**GPL-2.0**, 15.057 B `ff71df08df5d`) no tienen
módulo de metrología legal; servirían de soporte documental, **no de cumplimiento**.
🟢 **Y sus licencias ya están resueltas por este pase**, así que la conversación de licencia no
bloquea la decisión: lo que las descarta es el alcance funcional, no el permiso.

## Receta 147 — **Verificador OCMF permisivo: el único tier abierto del plano, y cómo tomarlo sin AGPL** (EMEA / Alemania)

**La situación de licencia, por escalones** (ver `repos/foundations.md`):
la **especificación** (`SAFE-eV/OCMF-Open-Charge-Metering-Format`, **33★**) está **sin licencia**;
la implementación **certificada en Alemania** (`OpenChargingCloud/Chargy*`) es **AGPL-3.0**; y hay
**cuatro reimplementaciones permisivas**.

**Si el cliente necesita verificar medidas firmadas sin heredar AGPL**, el camino está medido:
- `road-labs/ocmf-js` ([repo](https://github.com/road-labs/ocmf-js), **MIT**, 3★) — TypeScript/JS.
- `BSVKey/ocmf-kit` ([repo](https://github.com/BSVKey/ocmf-kit), **Apache-2.0**, 1★) — **genera y
  comprueba**, con simulador: el mejor para pruebas.
- `hupe1980/ocmf` ([repo](https://github.com/hupe1980/ocmf), **Apache-2.0**) — cuya descripción
  —*«read without disturbing the bytes its signature covers»*— **es el requisito central de todo
  este plano dicho en nueve palabras**: si tu parser normaliza, la firma deja de validar.
- `Namoshek/OpenChargeMeteringFormat` ([repo](https://github.com/Namoshek/OpenChargeMeteringFormat),
  **MIT**, 5★) — .NET.

⚠️⚠️ **El aviso que importa de verdad:** **ninguna de las cuatro está certificada.** En Alemania la
pieza certificada es **Chargy (AGPL-3.0)**. ⇒ **Si el entregable va a sostener una factura
impugnable, el camino es Chargy y hay que aceptar el copyleft de red; las permisivas valen para
herramienta interna, pruebas y producto propio.** 📌 **Decidir esto en la primera semana, no en la
última: determina la licencia del producto entero.**

## Qué **no** proponer en este plano (medido en el pase 39)

- ❌ **No proponer «un agente de cumplimiento de metrología legal» como adaptación de algo
  existente.** Es **cero medido**: `agent OCMF` 0, `llm "smart meter" compliance` 0. El único repo
  del mundo que se llama así audita **etiquetas de e-commerce**. Se construye, no se adapta.
- ❌ **No prometer conformidad WELMEC 7.2 ni aprobación de modelo.** Quien certifica es un organismo
  notificado (EMEA), un laboratorio acreditado (NA), el Estado (India) o —desde 2026— **el propio
  fabricante bajo supervisión** (Brasil). **Globant produce el expediente y el candidato a examen.**
- ❌ **No presentar `C12.46` como una fecha firme.** Fin de 2027 es la previsión actual **y el
  calendario ya se deslizó desde 2020/2021**.
- ❌ **No decirle a un cliente brasileño que la 657/2025 está plenamente operativa** sin comprobarlo
  en el DOU: una fuente secundaria la da **suspendida desde mayo de 2026** y no pude confirmarlo.
- ❌ **No citar un `NOASSERTION` como riesgo de licencia** sin leer los primeros 100 bytes: en los
  **siete** casos medidos entre los pases 38 y 39 la licencia real era determinable, y en **cuatro**
  significaba lo contrario de «sin licencia».
- ❌ **No censar este dominio por el nombre de la disciplina.** `"legal metrology"` → **755 repos de
  etiquetas de producto** (ruido **#42**); `"MI-003"` → **205 con precisión cero** (ruido **#41**);
  `mcp server metering` → **107 de facturación de APIs**. **Censa por el número del instrumento.**
- ❌ **No partir de un fork en North America.** `C12.19` tiene **2 repos** en todo GitHub y uno está
  congelado desde 2021. En EMEA y la India sí hay de dónde partir.
- ❌ **No cotizar contra el «mercado de IA en energía».** Su dispersión para 2026 es de ~1,3× entre
  casas y **ninguna cifra mide este plano**. Cotizar contra el **parque de contadores y su calendario
  de reverificación**.

## Receta 148 — **El submodelo de ESTADO DE SALUD que no existe: meter el Anexo VII en el carril Tractus-X** (EMEA, y es el entregable del pase)

**El hueco, medido:** el cómputo del SoH existe y es permisivo; el carril del pasaporte existe, es
permisivo y está forkeado; **y no hay UN SOLO repositorio en el mundo que meta un valor del Anexo VII
en un submodelo AAS servido por un registro de gemelos.** Censo: **`"Annex VII" battery` → 1
repositorio**, y es el que se usa abajo.

**Cableado, pieza por pieza (todas con licencia medida el 2026-12-08):**

1. **Cómputo** — [`GhonAI/besslib`](https://github.com/GhonAI/besslib) (**BSD-3-Clause**, 1 ★, DOI
   `10.5281/zenodo.24564967`, v0.5.0 del 2026-12-02). Calcula los parámetros del Anexo VII desde
   datos de operación, con **bandas de confianza**. ⚠️⚠️ **Su propio README declara que varios de sus
   objetivos FALLAN** (la banda del 90 % sostiene el valor medido en el **32 % de 28 ensayos de
   campo** contra un objetivo del 80 %; en **LFP**, 5 de 10 ensayos sin estimación y los otros 5 leen
   4,62 puntos alto). **Entra como MÉTODO Y BANCO DE PRUEBAS, nunca como oráculo de conformidad —y
   eso hay que escribirlo en la propuesta, no esconderlo.**
2. **Banco de pruebas** — `besslib.sim`, del mismo repo: simula un pack con **su fichero de verdad** y
   **sirve el BMS por SunSpec Modbus TCP (modelos 1, 802, 803, 804)**, comprobado contra
   `pysunspec2`. **Permite probar el pipeline entero sin una batería real.**
3. **Modelo semántico** — un submodelo AAS. Base de especificación:
   [`admin-shell-io/aas-specs-metamodel`](https://github.com/admin-shell-io/aas-specs-metamodel)
   (**CC-BY-4.0**, 78 ★). ⚠️ **CC-BY no concede patente; ver `Receta 150` antes de derivar.**
4. **Servidor AAS** — [`eclipse-basyx/basyx-python-sdk`](https://github.com/eclipse-basyx/basyx-python-sdk)
   (**MIT**, 108 ★) si el cómputo es Python (lo es: `besslib` es Python), o
   [`eclipse-basyx/basyx-java-server-sdk`](https://github.com/eclipse-basyx/basyx-java-server-sdk)
   (**MIT**, 85 ★) si el cliente ya es JVM.
5. **Registro** — [`eclipse-tractusx/sldt-digital-twin-registry`](https://github.com/eclipse-tractusx/sldt-digital-twin-registry)
   (**Apache-2.0**, 19 ★ / **42 forks**): resuelve número de serie → endpoint del submodelo.
6. **Intercambio** — [`eclipse-tractusx/tractusx-edc`](https://github.com/eclipse-tractusx/tractusx-edc)
   (**Apache-2.0**, 96 ★ / **113 forks**, empujado 2026-12-07) sobre
   [`eclipse-edc/Connector`](https://github.com/eclipse-edc/Connector) (**Apache-2.0**, 434 ★).
7. **Fachada de aplicación** — [`eclipse-tractusx/industry-core-hub`](https://github.com/eclipse-tractusx/industry-core-hub)
   (**Apache-2.0**, 26 ★ / 37 forks). 🔴 **NO uses `eclipse-tractusx/digital-product-pass`: está
   ARCHIVADA desde 2025-09-18 y su propio README apunta aquí.**
8. **Validación de salida** — [`manea/dppkit`](https://github.com/manea/dppkit) (**MIT**, 0 ★):
   valida contra 2023/1542 y **DIN DKE SPEC 99100** y emite el **QR GS1 Digital Link**.

**Cadena de licencias del camino de CÓDIGO: BSD-3 → MIT → Apache-2.0 → MIT. Limpia, sin copyleft, con
patente en los tramos Apache.** 🔴 **El único eslabón con problema es el 3 (la especificación en
CC-BY/ND) y es un problema de DERIVACIÓN DE TEXTO, no de ejecución de código.**

**Por qué es vendible:** es el único tramo del plano donde **no hay competencia abierta ni
incumbente** — los proveedores cerrados (Circulor, Siemens, Spherity) venden el **portador**, y el
**valor del SoH se lo pide al cliente**. **El cliente tiene que producirlo él, y no tiene con qué.**

## Receta 149 — **Control de acceso como POLÍTICA CONFIGURABLE, porque el acto delegado está vencido** (EMEA / Global, y es la decisión de arquitectura que no se puede posponer)

**El hecho:** el pasaporte obliga el **2027-02-18**; el **acto delegado que define quién puede leer
los datos restringidos se debía el 2026-08-18 y no está publicado.** ⇒ **cablear niveles de
divulgación hoy es cablear una suposición.**

**Qué construir:** la política de acceso como **dato**, no como código —reglas por *(rol del
solicitante × campo del pasaporte × base jurídica)*— evaluadas en el plano de control del EDC, que ya
está construido para eso: `eclipse-edc/Connector` (Apache-2.0) negocia políticas de uso por contrato.
**No hace falta inventar el mecanismo; hace falta no cablear los valores.**

**Pista de diseño, y es la mejor del plano:** [`ODATANO/NIGHTPASS`](https://github.com/ODATANO/NIGHTPASS)
(10 ★) implementa **tres niveles de divulgación** sobre un servicio SAP CAP.
🔴🔴 **`license: null` — NO SE PUEDE TOMAR.** Léelo como **referencia de diseño** y reimplementa.
**Escríbelo así en la propuesta: la arquitectura se inspiró en un repositorio público sin licencia y
no se reutilizó código.**

**Prueba de aceptación concreta:** cambiar el conjunto de niveles **sin recompilar y sin migrar
datos**. Si eso no se puede, el acto delegado —cuando salga— es una reescritura.

## Receta 150 — **Auditoría del gradiente de licencia ANTES de derivar: el piso de abajo prohíbe derivar** (Global, y cuesta una tarde)

**El gradiente medido en este plano, de arriba abajo:** documento raíz *«Details of the Asset
Administration Shell»* (`plattform-i40.de`) en **CC BY-ND 3.0 DE — NO DERIVATIVES**; las siete
especificaciones `admin-shell-io/aas-specs-*` en **CC-BY-4.0** (derivable, **sin patente**); el carril
Tractus-X/EDC/BaSyx en **Apache-2.0/MIT**; el modelo de datos del pasaporte, **sin licencia alguna**.

**El procedimiento, reproducible:**

1. Por cada artefacto que el diseño toque, leer el fichero de licencia **en bytes** por
   `raw.githubusercontent.com` (🔴 **`github.com` por HTML da 403 a través del proxy**; la API y `raw`
   funcionan).
2. **Distinguir `NOASSERTION` de `null`.** `NOASSERTION` = hay fichero, no se reconoce ⇒ **leer y
   resolver**. `null` = **no hay fichero** ⇒ no hay concesión, aunque el README diga que sí.
3. Si el fichero pasa de ~10 KB, **buscar la FRASE de concesión**, no la licencia: es un dosier de
   atribución (`aasx-package-explorer` son **64.169 B** y la concesión está en la **línea 24**).
4. Clasificar cada pieza en **ejecutar** (basta Apache/MIT/BSD) o **derivar texto normativo** (hay que
   mirar `ND`/`NC`).
5. **Entregable**: una tabla de cuatro columnas —pieza, licencia medida en bytes, uso previsto
   (ejecutar/derivar), veredicto— **con el hash de cada fichero**.

🔴 **Y lleva siempre el hash, no el recuento:** en este pase dos textos MIT distintos dieron **el
mismo 1.020 B** con hashes distintos, y la diferencia eran **cuatro comillas** (`'` contra `"`).
**La constante de la flota es el PAR (1.020 B, `fe2a9817987f`).**

## Receta 151 — **Reconciliación etiqueta-contra-portal: el deber indio es que los dos CONCUERDEN** (APAC / India)

**El deber, atribuido a fuentes secundarias:** las *Battery Waste Management Rules* (2022) con su
**enmienda de 2025-02-24** obligan a inscribirse en el **portal EPR centralizado del CPCB**
(`eprbattery.cpcb.gov.in`); el **2026-02-18** el CPCB lanzó un **acceso único** (`epr.cpcb.gov.in`); y
hacia **septiembre de 2026** habilitó el envío de los **datos de etiquetado**, de forma que **lo
declarado en el portal tiene que corresponder EXACTAMENTE con la etiqueta física puesta en la
batería.**

⇒ **El entregable no es un pasaporte: es un RECONCILIADOR de dos registros que divergen.** Lado
físico (lo que dice la etiqueta impresa, lote a lote) contra lado estatal (lo declarado en el portal).
**Censo: `"eprbattery"` → 0 repositorios. Cero competencia abierta.**

**Cableado:** el extractor de campos de documento desordenado de
[`ShahriarBijoy/passwerk`](https://github.com/ShahriarBijoy/passwerk) (**Apache-2.0**) o el
reconciliador de evidencia de
[`genkidesu7/agentic-star-battery-passport-material-origin-evidence-reconciliation-agent`](https://github.com/genkidesu7/agentic-star-battery-passport-material-origin-evidence-reconciliation-agent)
(**MIT**) como punto de partida del lado documental; el grafo de proveedor de
[`AliceMessi/passport-graph`](https://github.com/AliceMessi/passport-graph) (**MIT**) para el lado de
cadena. ⚠️ **Ninguno de los tres se ejecutó, los tres tienen 0 ★ y 0 forks, y los tres son punto de
PARTIDA, no componente.**
🔴 **No hay API pública documentada del portal del CPCB en este censo. Asumir carga manual o scraping
autorizado, y decirlo en el presupuesto.**

## Receta 152 — **North America: lo que hay que vender es la ETIQUETA, y lo que NO hay que vender es un pasaporte** (North America)

**El deber, atribuido:** **no hay mandato federal** de pasaporte de batería en EE. UU. Lo que existe
es **etiquetado**: la regla de California citada como **13 CCR § 1962.6** (*Advanced Clean Cars II*),
para vehículos de **año-modelo 2026 en adelante**, con **QR** y datos de química, cátodo, ánodo,
fabricante y fecha, **visible al retirar la batería del vehículo**. Las fuentes dicen expresamente que
**no es equivalente al pasaporte completo de la UE**.

⇒ **El encargo correcto es pequeño y hay que decirlo:** generación y verificación de la etiqueta
física y del destino del QR, más la gobernanza de qué hay detrás del QR. **Censo: `"1962.6"` → 0
repositorios.**
🔴🔴 **Y el error que esta receta existe para evitar: vender el carril europeo a un cliente
norteamericano.** Aquí **no hay deber de operar portador**, así que **no hay nada que federar** y el
sustrato Tractus-X es sobredimensionamiento puro. **Si el mismo cliente vende en la UE, el encargo es
la UE y California se cuelga detrás; si sólo vende en EE. UU., el encargo es una imprenta con
gobernanza.**
📌 **Para el QR en sí, la pieza ya está hecha:** `manea/dppkit` (**MIT**) emite **GS1 Digital Link**,
que es el mismo mecanismo de canal que el pase 35 de esta KB midió convergiendo en cuatro regiones.

## Receta 153 — **LATAM / Brasil: construir la espina de trazabilidad sobre el MTR que YA existe, antes de que el PL llegue** (LATAM / Brasil)

**El estado, atribuido:** vigentes la **PNRS (Ley 12.305/2010)** y la **Resolución CONAMA 401/2008**;
la **Portaria GM/MMA 1.560/2026** **mantuvo en 2026 las metas de 2025** (no hubo ronda nueva). El
deber de **trazabilidad de dato** es el **PL 2.132/2025** —Política Nacional de Circularidad de
Baterías de VE, con trazabilidad y REP— **aprobado en el Senado y en la Cámara: NO VIGENTE.**
⚠️ **NO CITABLE: el `Decreto 11.413/2023`** que una fuente del sector da como el que extendió la
logística reversa a baterías de tracción **no lo pude confirmar en fuente oficial.**

⇒ **Qué proponer HOY, sin especular con la ley:** el obligado ya emite **MTR** (manifiesto de
transporte de residuos) con trazabilidad documental. **Construir la espina de identidad de
batería sobre el MTR existente** —serie de pack/módulo, custodia, destino— de modo que, **cuando el
PL se regule, el registro ya exista y sólo haya que exportarlo.** El entregable es un **libro de
custodia por número de serie**, no una plataforma.

🟢 **Y no cotices esto como «LATAM va detrás» sin mirar el número.** En **este** plano Brasil va
tercero de cinco. **Pero la flota ha falsificado ese titular tres veces en tres días** (education-p1076,
automotive-p35, y el pase 39 de esta KB con la reforma metrológica brasileña **ya ejecutada**).
**Mide el plano antes de ordenar las regiones.**

## Receta 154 — **La puerta de los forks: un instrumento de 20 minutos antes de elegir sustrato** (Global, y es la más barata del pase)

**El problema que resuelve:** esta KB lleva 40 pases diciendo que las estrellas engañan en planos
regulados, y seguía eligiendo por estrellas.

**El procedimiento:**

1. Listar los candidatos a sustrato del plano.
2. Para cada uno: `gh api -X GET search/repositories -f q="repo:<slug>"` y quedarse con
   **`stargazers_count`, `forks_count`, `pushed_at`, `archived`, `license.spdx_id`**.
3. Calcular **`forks/★`**.
4. **Leer así:** `> 1,0` ⇒ fuerte señal de que **alguien está obligado a ejecutarlo en su propia
   casa** ⇒ candidato a sustrato. **Ratio baja con forks absolutos altos** ⇒ dependencia por gestor
   de paquetes, **no** sustrato de despliegue. **Cero forks con push reciente** ⇒ **escaparate**.
5. **Comprobar `archived` y, si está archivado, a qué sucesor apunta su README** antes de descartar.

**Los números de este plano, para calibrar:** `sldt-semantic-hub` **2,25** · `sldt-digital-twin-registry`
**2,21** · `industry-core-hub` **1,42** · `tractusx-edc` **1,18** · `basyx-java-server-sdk` 0,91 ·
`eclipse-edc/Connector` 0,70 · PyBaMM 0,49 · `beep` 0,43 · `cellpy` 0,39 · `BatteryML` 0,26 · **la
capa agéntica entera: 16 repos, 2 forks.**

⚠️⚠️ **Es una HIPÓTESIS con n=21 en UN plano, y trae su propio contraejemplo:
`eclipse-edc/Connector` está a 0,70 y es indiscutiblemente software que se ejecuta en casa.** **El
cociente detecta despliegue obligatorio sólo cuando la audiencia curiosa es pequeña. Úsalo como
filtro de primer paso, nunca como criterio único.**

## Qué **no** proponer en este plano (medido en el pase 40)

1. 🔴 **No propongas `eclipse-tractusx/digital-product-pass` como base.** Es la implementación de
   referencia del pasaporte de batería y está **archivada desde 2025-09-18**. Su README apunta a
   `industry-core-hub`. Tampoco `eclipse-tractusx/sldt-semantic-hub` (archivado) ni
   `admin-shell-io/aasx-package-explorer` (archivado 2024-04-16) como componentes vivos.
2. 🔴 **No propongas `microsoft/BatteryML` como motor de SoH.** MIT y 790 ★, pero **archivado** y sin
   push desde **2024-12-18**. Y **no implementa el Anexo VII** — ninguno de los cuatro grandes lo hace.
3. 🔴 **No tomes `batterypass/BatteryPassDataModel` como dependencia.** 71 ★ y **`license: null`**:
   **doce rutas de licencia a 404**. El README declara CC-BY-4.0 **en prosa** y enlaza a
   `creativecommons.org`. **Proyecto concluido en abril de 2025 y modelo vivo mudado a
   `git.gefeg.com` (inalcanzable desde aquí).** Úsalo como **referencia documental**, citado como tal.
4. 🔴 **No tomes `ODATANO/NIGHTPASS` ni `nemata-xyz/eu-compliance-mcp` ni `Batteriepasswerk/.github`:
   los tres `license: null`.** El primero es la mejor pista de diseño del plano y aun así **no se
   puede reutilizar**.
5. 🔴 **No tomes `quantitychars/passportAI` como componente de producto:** **CC-BY-4.0 sobre código**,
   sin concesión de patente y contra la recomendación expresa de Creative Commons.
6. 🔴 **No metas `energywebfoundation/battery-passport-vc-schema` en un producto cerrado:**
   **GPL-3.0** — copyleft vírico, **para un esquema**.
7. 🔴 **No derives texto del documento raíz del AAS**: *«Details of the Asset Administration Shell»*
   es **CC BY-ND** (no derivados). Deriva del código (Apache/MIT) o de las especificaciones
   (CC-BY-4.0), no de él. ⚠️ **Atribuido, leído dentro del fichero de un tercero.**
8. 🔴 **No prometas un cálculo de SoH certificable.** La única pieza abierta que dice implementar el
   Anexo VII —`besslib`— **publica sus propios fracasos** y su autor dice que **no certifica**. **El
   SoH de este deber no tiene oráculo abierto validado, y prometerlo es prometer lo que no existe.**
9. 🔴 **No vendas el carril europeo en North America ni en China.** No hay deber de operar portador en
   ninguna de las dos: NA es etiqueta física con QR, China es **seguridad** (GB 38031-2025, **cero
   repositorios**). **Sobredimensionamiento garantizado.**
10. 🔴 **No afirmes que el pasaporte se aplazó.** Lo que se aplazó **dos años** es la **diligencia
    debida** (Reglamento (UE) 2025/1561). **La fecha del pasaporte, 2027-02-18, sigue en pie.** Es el
    error de lectura más probable de todo este plano.
11. ⚠️ **No cites ninguna cifra de tamaño del mercado del pasaporte de batería.** No extraje ninguna a
    propósito. **Cotiza contra el parque de baterías de más de 2 kWh del cliente y contra el número de
    proveedores a los que hay que recabar datos.**

## Recetas del pase 41 (2026-12-08) — el deber de gobernanza de IA sobre la operación eléctrica

**Contexto de sustrato, porque condiciona las seis recetas:** la intersección del deber con el sector
son **diez repositorios de 0–1 ★, cero forks y cinco sin licencia**. **No hay nada que forkear.** Lo que
sí existe, y es bueno, son **dos capas que no se hablan**: la agéntica eléctrica (`Power-Agent`, MIT,
500 ★ y 120 forks sumados) y la de gobernanza de IA (genérica, 2.851 repos, **cero** contenido
eléctrico). **Todas las recetas de este pase son soldaduras entre esas dos capas.**

## Receta 155 — **El clasificador de alto riesgo del Anexo III punto 2 para una función eléctrica** *(nueva, pase 41 — EMEA, y es el entregable publicable del pase)*

**Qué resuelve:** el deber del AI Act no se cumple con código, se cumple con un **argumento de
clasificación defendible** por función. Hoy no existe ninguno para electricidad (`"EU AI Act"
electricity` → **0**).

**Cableado concreto:**
1. **Rúbrica de referencia:** `oliverschmidtprietz/EU-AI-Act-High-Risk-Classifier` (**AGPL-3.0**, 1 ★).
   🔴 **AGPL: léela como especificación y re-impleméntala permisivamente, o aíslala tras un límite de
   proceso. NUNCA la enlaces en código de cliente.**
2. **Inventario de funciones:** una fila por *skill* de `Power-Agent/PowerSkills` (**MIT**, 93 ★) o por
   herramienta expuesta en `Power-Agent/PowerMCP` (**MIT**, 250 ★). **La *skill* es la unidad natural de
   clasificación: es lo más pequeño que tiene semántica de dominio.**
3. **Esquema del registro:** la forma de `brandonmuch/model-risk-ai-act-register` (sin licencia ⇒ **toma
   el ESQUEMA, no el código**).
4. **Puerta de CI:** `nhomyk/eu-ai-act-check-action` (**MIT**, 4 ★) en el *pipeline*.
5. **Andamiaje:** `saberfazliahmadi/eu-trustworthy-llm-stack` (**MIT**, 6 ★).

**Entregable:** la matriz función × (¿componente de seguridad? ¿Anexo III p.2? ¿nivel de autonomía?
¿evidencia?) con su justificación escrita. ⚠️ **La redacción exacta de «componente de seguridad» NO
está verificada contra el texto: es la bisagra de todo el argumento y hay que leerla antes de firmar.**
**Reloj: 2027-12-02 (Anexo III). El artículo 50 de transparencia YA rige desde 2026-08-02.**

## Receta 156 — **El registro de autoridad de la sala de control** *(nueva, pase 41 — North America, y es la receta que el §192 convierte en producto)*

**Qué resuelve:** la NERC **gradúa** la autonomía (no la prohíbe, ver T269). Lo exigible es **declarar
en qué nivel opera cada función y poder demostrarlo**. Ese campo **no existe en ningún sistema, abierto
ni cerrado**.

**Cableado concreto:**
1. **Eje de niveles:** la escala del *white paper* de IA/ML de la NERC, de *decision support* a *bounded
   autonomous operation*. **Un nivel declarado por función, no por sistema.**
2. **Punto de intercepción:** `Power-Agent/PowerMCP` (**MIT**). **Es el sitio exacto donde pasa toda
   petición del agente al motor eléctrico ⇒ el único lugar donde se puede registrar sin tocar el EMS.**
3. **Registro de evidencia:** por cada invocación, un apunte **append-only** con: función, nivel
   declarado, qué recomendó el agente, **quién autorizó**, qué ejecutó el sistema y el resultado.
4. **Sostén de la afirmación de capacidad:** `Power-Agent/PowerAgentBench` (**MIT**, 53 ★). **Sin banco,
   «este agente es fiable en este nivel» es una opinión.**
5. **Límite humano-máquina:** `Power-Agent/PowerWF` (**MIT**).

🔴 **Lo que NO hay que proponer: reemplazar el EMS/ADMS.** El incumbente es el dueño de la sala de
control y la propuesta muere en la primera reunión. **Se instrumenta SOBRE su producto.**

## Receta 157 — **Auditoría de identidad de licencia a prueba de re-ajuste de línea** *(nueva, pase 41 — Global, y cuesta 20 minutos)*

**Qué resuelve:** decidir si dos licencias son la misma. **El recuento de bytes dice «sí» cuando debe
decir «no» y el hash dice «no» cuando debe decir «sí»** (§187).

**El procedimiento, en este orden:**
1. **Sondea 12 rutas**, y que incluyan **ortografía británica**: `LICENSE{,.md,.txt}`,
   `LICENCE{,.md,.txt}`, `COPYING{,.md}`, `LICENSE-MIT`, `docs/LICENSE`, `license`.
2. **Descarga por `raw.githubusercontent.com`** (`github.com` da **403** desde el pase 41).
3. 🔴 **Gatea por código HTTP AL ESCRIBIR, o borra el fichero si no es 200** — si no, `curl` te deja un
   fichero de 14 bytes con `404: Not Found` dentro y lo contarás como licencia (§189).
4. **Normaliza:** fuera la línea de título y la de copyright, y **colapsa `\s+` a un espacio**.
5. **Hashea el resultado**, no el fichero.
6. **Compara contra las anclas:** MIT (concesión) **1.020 B / `fe2a9817987f`** — 9 dueños en energy,
   más education y automotive —; **Apache-2.0 11.357 B / `c71d239df917`** — 4 dueños, 3 industrias.
7. **Si la API y el fichero no concuerdan, CLONA.** Es el canal definitivo.

## Receta 158 — **EMEA / Golfo: la cláusula de PPA que mata el caso de negocio, y se pregunta ANTES** *(nueva, pase 41 — EMEA)*

**Qué resuelve:** evitar dimensionar un encargo de «centro de datos como activo de red con renovable
dedicada» en una jurisdicción donde está **prohibido**.

**El procedimiento es una pregunta, y va en la primera llamada:** *¿puede el operador del centro de
datos firmar un **PPA renovable directo**?* 🔴 **En los EAU se reporta que NO.** Si la respuesta es no,
**el modelo entero cambia**: no hay caso de renovable dedicada, y el encargo se reduce a eficiencia,
flexibilidad de carga y gobernanza. **Encadena con `ml-energy/zeus` (Apache-2.0, 393 ★)**, que mide el
consumo de la carga de IA y es el único artefacto del plano que ataca el lado *«Energy for AI»*.
**Contexto para dimensionar:** Stargate UAE **5 GW** (primera fase **200 MW**, 2026), Arabia Saudí
~**6 GW** en una década, **EAU + KSA > 80 %** de la capacidad regional hacia 2030; **almacenamiento
local de datos obligatorio** en ambos. ⚠️⚠️ **Todo secundario: úsalo para PREGUNTAR, no para afirmar.**
⚠️ **Y en el Golfo este plano NO tiene deber exigible** (Arabia Saudí sin ley de IA vinculante, *soft
law* de SDAIA y un borrador de *Global AI Hub Law*; Omán con decreto de zona especial; Kuwait en
borrador) ⇒ **gobernanza voluntaria, y se cotiza distinto.**

## Receta 159 — **LATAM / Brasil: construir sobre LGPD, no sobre un AI Act que no existe** *(nueva, pase 41 — LATAM)*

**Qué resuelve:** el error de prometer un marco brasileño de IA. **El PL 2338/2023 NO es ley**
(Senado 2024-12-10, parado en la Cámara, sin fecha de votación).

**Cableado concreto:**
1. **Base exigible HOY: LGPD + ANPD.** Ahí van el tratamiento de datos de consumo y la base legal.
2. **El deber de IA se vende por EXPOSICIÓN, no por norma local:** un operador con activos, clientes o
   matriz en la UE queda sujeto al **2027-12-02** igual que un europeo ⇒ **ejecuta la `Receta 155` desde
   LATAM.**
3. **Datos sintéticos como atajo de cumplimiento:** `OpenSynth-energy/OpenSynth` (**Apache-2.0**, 78 ★)
   **vale doble aquí**: reduce la superficie LGPD y a la vez da evidencia para el Anexo III.
4. **Verifica la `proposição 2487262`** de la Cámara antes de escribir una sola fecha en la propuesta.

## Receta 160 — **APAC / China: postularse a los 51 escenarios de la NEA** *(nueva, pase 41 — APAC)*

**Qué resuelve:** en China este plano **no es un riesgo, es un pliego**. La NEA publicó **51 escenarios
de alto valor** en ocho sectores núcleo y **las empresas energéticas pueden aliarse con proveedores de
IA y presentar propuestas a pilotos respaldados por el Estado**.

**Cableado concreto:** elegir el escenario de red o renovables que encaje con el activo del cliente;
sostener la propuesta con **`Power-Agent/PowerAgentBench`** (**MIT**) para demostrar capacidad medida y
con **`TemoaProject/temoa`** (**MIT**, 116 ★, push 2026-12-07) para el estudio de sistema.
⚠️⚠️ **NO pongas fecha al plan: tres fuentes dan tres fechas incompatibles.** ⚠️ **Y el socio local no
es opcional: la vía de postulación es a través de la empresa energética, no del proveedor.**

## Qué **no** proponer en este plano (medido en el pase 41)

1. 🔴 **No digas «2.851 repositorios implementan el AI Act».** Es cierto y es engañoso: la rodaja
   eléctrica es **CERO** y la intersección sectorial son **10 repos de 0–1 ★ sin un solo fork**.
2. 🔴 **No tomes ninguno de los diez repos de la intersección como sustrato.** Cinco no tienen licencia
   y ninguno tiene forks. **Míralos como señal de hueco, no como punto de partida.**
3. 🔴 **No enlaces `oliverschmidtprietz/EU-AI-Act-High-Risk-Classifier` (AGPL-3.0)** en código de
   cliente, ni `el1ght/aulite` (**NOASSERTION**, 219 ★) de ninguna forma.
4. 🔴 **No le digas a un cliente norteamericano que «la NERC prohíbe la autonomía».** Es falso: la
   **gradúa** (T269). Y no afirmes que existe una norma NERC obligatoria de IA: **hoy es una guía**, con
   vía SAR abierta y estado posterior a marzo de 2026 **sin verificar**.
5. 🔴 **No afirmes que el alto riesgo del Anexo III se aplica ya.** Se movió a **2027-12-02**. **Lo que
   sí rige desde 2026-08-02 es el artículo 50 (transparencia).** **Y no confundas `2024/1689` (el AI
   Act) con `2026/1744` (el que mueve las fechas)** — es el error más repetido de esta KB.
6. 🔴 **No prometas un marco brasileño de IA.** **El PL 2338 no es ley.**
7. 🔴 **No pongas fecha al plan chino de IA-energía.** Conflicto de tres vías sin resolver.
8. 🔴 **No dimensiones un PPA renovable directo en los EAU** sin preguntarlo primero (`Receta 158`).
9. ⚠️ **No cites `opentaps/opentaps_seas` como sustrato vivo:** **sin push desde 2024-02-07**.
10. ⚠️ **No cites `eclipse-volttron/volttron` como «VOLTTRON»:** ese `slug` tiene **0 ★ y 1 fork**; el
    proyecto real está en otro sitio que **este pase no resolvió**.
11. ⚠️ **No cites la cifra de que la IA consumiría ~5 % de la electricidad de LATAM hacia 2035:** la vi
    atribuida a OLADE **por un post de Substack** — doble salto, **no citable**.
12. ⚠️ **No cites ninguna cifra de tamaño de mercado de este plano. No extraje ninguna a propósito.**
    **Cotiza contra el número de funciones de IA que el cliente tiene en operación y contra su matriz de
    delegación** — que es lo que determina el trabajo real del §192.

## Recetas del pase 42 (2026-12-08) — **Recetas 161–167**, el deber de gestión energética del gran consumidor industrial

> **Regla que atraviesa las siete:** el obligado es **la fábrica del cliente** (§197), no una
> utility. Eso cambia el comprador (director de planta, no área de regulación) y cambia el
> entregable: **lo que se vende es el EXPEDIENTE, no el control del activo.**

## Receta 161 — **La tabla de conversión de umbrales: el entregable más barato del plano y nadie lo publica** *(nueva, pase 42 — Global, y cuesta una mañana)*

**Gancho.** Seis jurisdicciones escriben el **mismo** umbral en **cinco unidades físicas distintas**
(§196). Un cliente multinacional no sabe en qué países está obligado, y su proveedor regional
tampoco, porque cada uno vende en una sola región.

**Montaje.** Nada de IA todavía — una función pura y una tabla, con los factores de dominio público
(**1 tce = 29,3076 GJ · 1 toe = 41,868 GJ · 1 Tcal = 4,1868 TJ · 1 GWh = 3,6 TJ**):

```
[inventario de consumo por instalación, en la unidad que use el contador]
            ↓  normalizador de unidades (stdlib, sin dependencias)
[consumo en TJ/año por instalación]
            ↓  tabla de umbrales por jurisdicción
[matriz instalación × jurisdicción → OBLIGADO / NO OBLIGADO / NO APLICA]
```

Umbrales medidos: **UE 10 TJ** (auditoría) y **85 TJ** (SGE certificado) · **México 45 GWh = 162 TJ**
· **Chile 50 Tcal = 209,34 TJ** · **China 10.000 tce = 293,08 TJ** · **India ~30.000 toe = 1.256 TJ**
(⚠️ secundario, no cotizar). 🔴 **El Reino Unido va en una columna aparte: ESOS cualifica por
PLANTILLA/facturación, no por energía** — si lo metes en la misma columna, el resultado es falso.

**Por qué se vende.** Es la única pieza del plano que **no depende de ninguna fuente de pago**, se
verifica con aritmética, y produce la frase que abre la conversación: *«de sus 14 plantas, 6 están
obligadas hoy, 3 lo estarán el 2027-10-11 y 5 no lo están en ninguna jurisdicción»*.
✅ **Entregado ejecutable en `compose/code/p42-threshold-and-rider/`.**

## Receta 162 — **El detector de JINETES de licencia: normaliza, compara con la constante, localiza el residuo** *(nueva, pase 42 — Global, y cuesta veinte minutos)*

**Gancho.** El campo `license` de la API **falla en las dos direcciones** (§194), y el fallo
peligroso es silencioso: una **resta** dentro de una cláusula **conserva** el SPDX.

**Montaje.**

```
[LICENSE crudo desde raw.githubusercontent.com]   <- único canal de ficheros vivo
            ↓  colapsar \s+ -> " "   (receta §187 del pase 41)
[texto canonicalizado + sha256-12]
            ↓  comparar con la constante de la familia
  MIT 1.020 B fe2a9817987f · Apache-2.0 10.221 B 0ffddef9e48f · MPL-2.0 15.565 B a7fae6cb34ec
            ↓  si NO coincide: primera divergencia POR CARÁCTER
[residuo: el jinete, citado literalmente]
```

**Resultados reales del pase**, los dos sobre repos que un escáner habría despachado:
`MyEMS/myems` → MIT + **96 B añadidos** (`YOU MAY NOT REMOVE OR MODIFY THE "MyEMS" LOGO...`);
`ThomasMoreAI/legal-skills-open` → Apache **−43 B** dentro de la **cláusula 6**, faltan las palabras
`reasonable and customary use in`, y **la API lo reporta `Apache-2.0` limpio**.
⚠️ **El detector señala, no dictamina: el efecto jurídico lo lee un abogado.**
✅ **Entregado ejecutable en `compose/code/p42-threshold-and-rider/`.**

## Receta 163 — **EMEA / UE: el expediente de auditoría del art. 11, con el nivel que YA VENCIÓ como gancho** *(nueva, pase 42 — EMEA)*

**Gancho.** **El nivel de >10 TJ debía tener auditoría el 2026-10-11: ya pasó hace dos meses.** El
nivel de **>85 TJ** necesita **sistema de gestión certificado por un organismo independiente el
2027-10-11** — **diez meses**. Un cliente por encima de 85 TJ que hoy no tiene SGE **no llega**
certificando desde cero sin empezar ya.

**Montaje.** El expediente mínimo que la norma pide es: **usos significativos de energía + línea
base + indicadores + plan de mejora + revisión por la dirección**.
- **Línea base e indicadores** → `opendsm`/`nmecr` (ya en esta KB, tier de M&V: `CalTRACK` 22,
  `IPMVP` 18), que convierten el SGE **de documento en serie temporal reproducible**.
- **Medición y cuadros** → `MyEMS/myems` ⚠️ **sólo si el cliente acepta la marca MyEMS visible**
  (Receta 166).
- **Calculadoras de oportunidad por sistema** (vapor, aire comprimido, hornos, bombas) →
  `ORNL-AMO/AMO-Tools-Desktop`, ⚠️ **licencia propia de UT-Battelle**: permisiva por su propio
  texto, **no** familia SPDX ⇒ **lectura legal antes de incorporar**.
- **Contexto normativo alemán** → `kmein/gesetze` o `Gesetze-fuer-KI/bundesrecht` 🔴 **los dos
  `NULL`: úsalos para LEER, nunca para redistribuir.**

⚠️ **Atribuido, no leído** (`eur-lex.europa.eu` → HTTP 000), y **la transposición nacional puede
diferir**. 📌 **No leí los umbrales propios del `EnEfG`: para un cliente alemán, eso es lo primero.**

## Receta 164 — **EMEA / Reino Unido: interoperar contra el repositorio DEL REGULADOR** *(nueva, pase 42 — EMEA, y es la única del plano con especificación pública)*

**Gancho.** **La fecha de cualificación de ESOS fase 4 es el 2026-12-31 — tres semanas** — y la
notificación vence el **2027-12-05**, con **plan de acción firmado por un director de nivel consejo**
el **2028-12-05** y actualizaciones de progreso después. **Y el extremo receptor es open source.**

**Montaje.** `UKGovernmentBEIS/esos` (**Apache-2.0**, push 2026-12-07) es la aplicación por la que se
notifica. ⇒ **se lee el repositorio del regulador como CONTRATO DE DATOS** y se construye el lado del
obligado contra él:

```
[datos de consumo del cliente] → [normalizador Receta 161] → [expediente art.11/ESOS]
                                                                      ↓
                        [mapeo de campos leído de UKGovernmentBEIS/esos, Apache-2.0]
                                                                      ↓
                                            [paquete de notificación + plan de acción]
```

🟢 **Primera vez en esta KB que regulador y obligado comparten repositorio como especificación.**
⚠️ **ESOS cualifica por plantilla/facturación, NO por energía**: no reutilices el umbral europeo.
⚠️ `www.gov.uk` → **ENOTFOUND**: fechas **atribuidas**. ⚠️ **Secundario y no confirmado:** que la
**SI 2026/701** eliminara los DEC y Green Deal como rutas de cumplimiento, y que los requisitos de
*net zero* se aplazaran a la fase 5.

## Receta 165 — **LATAM / México: el reporte MENSUAL de UPAC es la única parte del plano que se vende como SUSCRIPCIÓN** *(nueva, pase 42 — LATAM, y es la receta de mayor margen del pase)*

**Gancho.** Las **DACG de la CONUEE (DOF 2026-09-30)** piden a los **UPAC** (**>45 GWh/año** de
electricidad) **registro en 15 días hábiles**, **SGE basado en ISO 50001 cubriendo ≥80 %** del
consumo de la instalación, **un responsable designado** como enlace, y **reporte MENSUAL** de
volumen y de **grado de avance del SGE**. ⇒ **§195: doce entregas al año por instalación no las hace
nadie a mano.**

**Montaje.** El «grado de avance» es lo que convierte esto en producto: no es un número de consumo,
es **estado de un plan**.

```
[contadores / facturación CFE]  →  [ETL mensual]  →  [línea base opendsm/nmecr]
                                                          ↓
[plan de mejora del SGE como DATOS: medida, responsable, fecha, estado, ahorro estimado/verificado]
                                                          ↓
      [agente redactor del reporte mensual CONUEE]  +  [cuadro de avance para el responsable]
```

**La capa agéntica aquí sí tiene sustrato reutilizable:** el patrón de
`ThomasMoreAI/legal-skills-open` (**156 ★ / 21 forks**, `SKILL.md` por obligación) es **la forma
correcta de empaquetar la obligación mexicana como skill** ⚠️ **leyendo antes su licencia con la
Receta 162: su Apache está mutilada.**
⚠️⚠️ **Las fuentes DISCREPAN sobre la exigibilidad** (¿2026? ¿junio de 2027? ¿2028?) y `dof.gob.mx`
no fue alcanzable. **Vende el deber y la cadencia; NO cotices una fecha de sanción.**

## Receta 166 — **La pregunta de marca que hay que hacer ANTES de proponer la plataforma del plano** *(nueva, pase 42 — Global, y cuesta una pregunta)*

**Gancho.** `MyEMS/myems` es **la única plataforma EnMS real** (**776 ★ / 282 forks**, push
2026-12-08) y su `LICENSE` **prohíbe quitar o modificar su logo y su información de copyright**
(96 B añadidos a una MIT por lo demás canónica).

**Montaje.** Dos preguntas al cliente, en este orden, **antes** de escribir una propuesta:
1. **¿Acepta la marca MyEMS visible en producción?** Si **sí** → MyEMS es el punto de partida y el
   trabajo de Globant es el **expediente encima** (Recetas 163/165), que es donde está el margen.
2. Si **no** → **el sustrato del plano no es MyEMS.** Entonces la plataforma hay que componerla:
   `opendsm`/`nmecr` para línea base + `ORNL-AMO/AMO-Tools-Desktop` para oportunidades por sistema
   (⚠️ licencia propia) + UI propia. **Más caro, y hay que decirlo en la primera reunión, no en la
   tercera.**

🔴 **Lo que NO hay que hacer:** proponer `OpenEMS/openems` porque tiene más estrellas (1.657 ★ /
723 forks). **Es un EMS de DISPOSITIVO** —baterías, inversores, cargas— **y no sirve a este deber**,
que pide un sistema de gestión **organizativo**. Además es **AGPL-3.0**.

## Receta 167 — **APAC + África: el mismo expediente servido por dos instrumentos que no son deberes de SGE** *(nueva, pase 42 — APAC y EMEA/Sudáfrica)*

**Gancho.** **China:** «unidad clave» a partir de **10.000 tce (293 TJ)** con **reporte anual** y
**auditoría ordenable** por la autoridad. **India:** *Designated Consumers* del **PAT**, en
transición hacia el **CCTS**, con **auditoría estatutaria firmada por auditor acreditado por el
BEE**. **Sudáfrica:** **art. 12L**, que **no es un deber** sino un **incentivo fiscal** vigente hasta
ejercicios que terminen antes del **2031-01-01**, y cuyo artefacto es un **informe de M&V de un
profesional acreditado**.

**Montaje.** Las tres piden **la misma pieza central con distinto envoltorio**: una **línea base
defendible y un ahorro verificado**. ⇒ **se construye UNA vez con `opendsm`/`nmecr` + CalTRACK/IPMVP
(tier ya cubierto por esta KB) y se envuelve tres veces.** 🟢 **Y eso contesta a África sin
construir nada nuevo: lo que el 12L exige, esta KB ya lo cubre.**
⚠️⚠️ **India NO cotizable:** los umbrales de DC **no se verificaron en fuente primaria** y las guías
comerciales se contradicen (**20.000 vs 30.000 toe** en siderurgia); el calendario **PAT → CCTS**
también es secundario y discrepante. ⚠️ **China:** el «descenso a 5.000 tce en 2026» viene de **una
sola fuente secundaria que CONTRADICE el texto legal** ⇒ **no usar**. ⚠️ **Sudáfrica:** las fuentes
discrepan sobre si acredita **SANEDI** o **SANAS**. ⚠️ **Japón y Corea: SIN MEDIR.**

## 🧭 Qué **no** proponer en este plano (medido en el pase 42)

1. 🔴 **No propongas `MyEMS` como plataforma marca blanca.** Su licencia lo prohíbe en 96 bytes
   (Receta 166). **Y no te fíes de `NOASSERTION` + «MIT License» en la primera línea.**
2. 🔴 **No propongas `OpenEMS/openems` para ISO 50001.** Más estrellas, otro problema: es EMS de
   dispositivo, y AGPL-3.0.
3. 🔴 **No construyas sobre `rsalehin/iso50001-mcp`** —el único servidor MCP de ISO 50001 que
   existe— **: no tiene fichero de licencia** (8 rutas sondeadas, 404 en todas) ⇒ **inusable**.
   Lo mismo con `forestecho66/Awesome-german-energy-compliance` (32 ★, el más estrellado del censo
   viejo, **sin licencia**) y con los corpus `kmein/gesetze` y `Gesetze-fuer-KI/bundesrecht`
   (**`NULL` los dos**): **sirven para leer, no para redistribuir.**
4. 🔴 **No digas a un cliente europeo que la fecha del SGE certificado ya pasó, ni que la de
   auditoría está por venir.** Son **2027-10-11** y **2026-10-11** respectivamente, y las fuentes
   secundarias las intercambian a menudo.
5. 🔴 **No cotices ninguna fecha de exigibilidad mexicana** (las fuentes dan 2026, junio de 2027 y
   2028), **ni los umbrales indios**, **ni el supuesto descenso chino a 5.000 tce**, **ni el número
   de empresas obligadas en Chile** (dos secundarias que se contradicen: **307** contra **522**).
6. 🔴 **No reutilices el umbral europeo para el Reino Unido**: ESOS cualifica por plantilla y
   facturación, no por energía.
7. ⚠️ **No presentes un censo de `search/repositories` como tamaño de la oferta abierta** (§193).
   Di qué canal citas, y **excluye los KB de la flota si usas `search/code`** (§199).
8. ⚠️ **No cites tamaños de mercado de este plano: no extraje ninguno a propósito.** Cotiza contra
   **el número de instalaciones por encima de umbral y la cadencia de reporte de su jurisdicción**,
   que es lo que determina si esto es un proyecto o una suscripción (§195).

## Receta 168 — **North America: vender el EXPEDIENTE YA PÚBLICO antes de vender cumplimiento** *(nueva, pase 43 — North America, y es la única receta del plano que arranca con sustrato de 627★)*

**Deber:** FERC **EQR / Form 920** (18 CFR §35.10b), trimestral, presentado **directamente** a FERC
y **republicado** por FERC.

**Cableado:**

1. **Dato**: [`catalyst-cooperative/pudl`](https://github.com/catalyst-cooperative/pudl) (**MIT**,
   627★) — EQR 2013→hoy en **Apache Parquet**, actualizado por trimestre, en el bucket S3 gratuito
   del **AWS Open Data Registry**. No se raspa FERC: se monta el Parquet.
2. **Filings nuevos**: [`ferc-xbrl-extractor`](https://github.com/catalyst-cooperative/ferc-xbrl-extractor)
   (**MIT**, 17★) convierte el XBRL de FERC a SQLite.
3. **Capa de herramientas**: [`pipeworx-io/mcp-ferc-eqr`](https://github.com/pipeworx-io/mcp-ferc-eqr)
   (**MIT**) como servidor **MCP** — o se escribe uno, que son dos días sobre el Parquet.
4. **Agentes**: código del cliente. Preguntas que se contestan solas con 1+2+3: *¿a quién le vende
   mi competidor y a qué precio medio?*, *¿qué contratos vencen en mi zona el próximo trimestre?*
5. 🔴 **Lo que NO se usa:** [`contextkits/ferc-compliance-codes`](https://github.com/contextkits/ferc-compliance-codes),
   que se anuncia como *«the industry standard MCP server for FERC»* y tiene un **LICENSE de 123
   bytes terminado en «...», sin renuncia de garantía** (§207).

**Por qué se vende:** el entregable no es cumplimiento —el EQR ya se presenta— es **inteligencia
competitiva sobre un expediente público que nadie lee**. Margen alto, riesgo regulatorio nulo.

## Receta 169 — **EMEA: el generador de `REMITTable1` NO EXISTE, y ahí está el encargo** *(nueva, pase 43 — EMEA, y es la receta de mayor valor y mayor riesgo del pase)*

**Deber:** **REMIT (UE) 1227/2011** + **REMIT II (UE) 2024/1106**. Artefacto: XML `REMITTable1` /
`REMITTable2` según XSD de ACER. Canal: **RRM registrado por ACER, obligatorio**.

**Cableado:**

1. **Libro de operaciones**: [`trustygenius/leanetrm`](https://github.com/trustygenius/leanetrm)
   (**Apache-2.0**, 19★, push 2026-12-09) — **permisiva, así que va EN EL MISMO PROCESO** que la
   capa agéntica. Es la vertical correcta, **no una vertical madura**.
2. **Riesgo y valoración**: [`OpenSourceRisk/Engine`](https://github.com/OpenSourceRisk/Engine)
   (**BSD-style** leída en `license.txt` **minúscula**, 844★/325 forks).
3. **Lectura de la norma**: [`skraptt/compliance-lens`](https://github.com/skraptt/compliance-lens)
   (**Apache-2.0**) audita procedimientos contra REMIT **con Claude en local** y cita la fuente
   legal de cada hallazgo — el patrón de *citación obligatoria* ya resuelto.
4. **Contexto de participantes**: [`asura22nov/eu-acer-remit-market-participant`](https://github.com/asura22nov/eu-acer-remit-market-participant)
   (**Apache-2.0**) sobre el registro de ACER.
5. 🔴 **La pieza que hay que CONSTRUIR**: el serializador `REMITTable1` validado contra el XSD. **No
   existe en ningún repo abierto medido en este pase.** Es el núcleo del encargo.
6. 🔴 **La pieza que NO se puede construir**: la **transmisión**. Hay que contratar un RRM, o
   registrarse como RRM propio ante ACER. **Dilo en la primera reunión.**

**Por qué se vende:** art. 3 aplicable desde el **2027-10-29**, y la oferta abierta europea del
deber son **1★ y 0 forks** repartidos en seis repos de los últimos tres meses. 🔵 **Hay ~13 meses de
ventana y no hay incumbente open source.**

## Receta 170 — **APAC / Australia: el formato regulado ya tiene parser permisivo, así que se empieza por arriba** *(nueva, pase 43 — APAC)*

**Deber:** reporte y participación en el **NEM** de **AEMO**, que publica **NEMWeb** abiertamente.

**Cableado:** [`aguinane/nem-reader`](https://github.com/aguinane/nem-reader) (**MIT**, 56★/29
forks) parsea **NEM12/NEM13** → [`djouallah/aemo_fabric`](https://github.com/djouallah/aemo_fabric)
(**MIT**, 33★) da el patrón de lakehouse → [`jufemaiz/aemo`](https://github.com/jufemaiz/aemo)
(**MIT**, 24★) si la casa es Ruby → [`Erio-Harrison/nemweb-rs`](https://github.com/Erio-Harrison/nemweb-rs)
(**MIT**) si hace falta ingesta en Rust → capa MCP propia.
🔴 **No se usa [`diatoner/nemcp`](https://github.com/diatoner/nemcp)** si el entregable es
propietario: es **AGPL-3.0** (34.523 B · `0d96a4ff68ad`, leída por bytes) y se va al contenedor
aislado. 🔴 **Tampoco [`JackDevine/nembot`](https://github.com/JackDevine/nembot)**: la API dice
`NOASSERTION` y el fichero es **PolyForm Noncommercial 1.0.0** — **prohibida**.
⚠️ **`abhiagrdm/Energy-Trading-AI-Agent`** (vigilancia de mercado multiagente para India) es el
artefacto más cercano al deber en APAC y **no tiene fichero de licencia**: sirve como **referencia
de diseño**, no como dependencia.

## Receta 171 — **LATAM: empezar por el MCP del PROPIO OPERADOR, que ya está publicado y es Apache-2.0** *(nueva, pase 43 — LATAM, y es la receta de menor coste de arranque del pase)*

**Cableado por país:**

1. **Brasil**: [`ONSBR/TIAGO-Dados-Abertos`](https://github.com/ONSBR/TIAGO-Dados-Abertos)
   (**Apache-2.0**, 29★/4 forks) — **MCP oficial del ONS**, en PyPI como
   `mcp-tiago-dados-abertos`, con **ODCS v3.1.0** y DuckDB. **Se instala, no se construye.** Al
   lado, [`ONSBR/DadosAbertos`](https://github.com/ONSBR/DadosAbertos) (44★) y
   [`luscaarmstrong1/mercado-livre-energia-simulador`](https://github.com/luscaarmstrong1/mercado-livre-energia-simulador)
   (**MIT**) para la migración al mercado libre.
2. **Argentina**: [`fcingolani/cammesa-api`](https://github.com/fcingolani/cammesa-api) (**MIT**,
   9★) — API, CLI y librería sobre las series de CAMMESA.
3. **México**: [`AngelCarballoCremades/CENACE-Scraper-Dashboard`](https://github.com/AngelCarballoCremades/CENACE-Scraper-Dashboard)
   (7★/3 forks) 🔴 **sin fichero de licencia** (14 rutas sondeadas): **se reimplementa, no se
   depende de él.**

**Por qué se vende:** el operador ya publica, y en Brasil **ya publica en MCP**, así que el primer
entregable demostrable cuesta días. 🔵 **Y es el argumento de entrada más fácil de toda la KB para
una cuenta LATAM: el cliente no tiene que abrir ningún dato nuevo.**

## Receta 172 — **La pregunta de DOS LÍNEAS que hay que hacer antes de cotizar cualquier cosa de este plano** *(nueva, pase 43 — Global, y cuesta dos preguntas)*

1. **¿Tu jurisdicción exige un canal ACREDITADO para presentar?** (EMEA/REMIT: **sí**, RRM
   registrado por ACER. NA/EQR, APAC/AEMO, LATAM: **no**.)
2. **¿El regulador REPUBLICA lo que entregas?** (NA, APAC, LATAM: **sí**. EMEA/REMIT: **no**, es
   confidencial.)

**Las respuestas cambian el producto, no el precio:**

| (1) canal acreditado | (2) se republica | Qué se vende | Sustrato abierto disponible |
|---|---|---|---|
| no | **sí** | **Inteligencia competitiva** sobre el expediente público | 🟢 **644★** (NA) · 170★ (APAC) · ~89★ (LATAM) |
| **sí** | no | **Construcción del generador + integración con un RRM** | 🔴 **1★ / 0 forks** (EMEA) |

⇒ ***Donde el dato se publica vendes ANÁLISIS y el sustrato te lo regalan. Donde el canal se
acredita vendes CONSTRUCCIÓN y no hay de dónde partir.*** 📌 **Es la misma pregunta que automotive
§175 hacía sobre el formato y el precio, corregida: las dos puertas de automotive están ABIERTAS en
REMIT y la oferta abierta sigue siendo cero, así que la variable decisiva es ésta.**

## 🧭 Qué **no** proponer en este plano (medido en el pase 43)

1. 🔴 **No prometas presentar el reporte REMIT por el cliente.** No puedes: hace falta un **RRM
   registrado por ACER**. Ser «su propio RRM» también exige registro ante la Agencia.
2. 🔴 **No embarques [`contextkits/ferc-compliance-codes`](https://github.com/contextkits/ferc-compliance-codes)
   como MIT.** Su LICENSE son **123 B terminados en «...»**: sin frase de condiciones, **sin
   renuncia de garantía ni limitación de responsabilidad** (§207).
3. 🔴 **No uses `JackDevine/nembot`** (PolyForm **Noncommercial**, vía `NOASSERTION`) ni, en
   entregables propietarios, `diatoner/nemcp` (**AGPL-3.0**) o `cabberley/HA_AemoNemData`
   (**GPL-3.0**).
4. 🔴 **No dependas de los cinco repos SIN FICHERO DE LICENCIA** del plano
   (`Monjur1311/energy-trading-regulatory-compliance`, `VHPL-UIS/NordpoolUMM`,
   `abhiagrdm/Energy-Trading-AI-Agent`, `AngelCarballoCremades/CENACE-Scraper-Dashboard`,
   `ADGEfficiency/nem-data`): **14 rutas y variantes de caja sondeadas, control `README`→200.**
   Sirven de referencia de diseño.
5. ⚠️ **No cotices `leanetrm` como si fuera Odoo.** 19★, 9 forks, y su propio README declara
   abiertos el *settlement* de futuros y la aceptación de caja de PPA.
6. ⚠️ **No presentes un censo de `search/repositories` como tamaño de la oferta abierta** (§193), y
   **nunca censes el acrónimo solo**: `REMIT` da 4.369 repos y ~0 energéticos (§201/T294).
7. ⚠️ **No cites tamaños de mercado de este plano**: el rango recogido llega a **48×** entre el
   nicho agéntico y los agregados sectoriales del **mismo año base** (T298).
8. ⚠️ **No afirmes «no existe» desde un `LICENSE` en 404**: la ruta es **sensible a la caja**
   (`license.txt` ≠ `LICENSE.txt`, §208) y un 404 mal guardado mide **14 B / `d5558cd419c8`**, que
   es el cuerpo del error, no una licencia (§209).

## Receta 173 — **EMEA: adoptar el modelo de información del gremio neerlandés como contrato de integración, en vez de inventar el esquema del mapa** *(nueva, pase 44 — EMEA, y es la receta de arranque más barato de todo el plano)*

**Para quién:** un DSO europeo que debe publicar capacidad de acogida bajo el **Art. 31 Dir. (UE)
2019/944** y el **Art. 50 Reg. (UE) 2019/943**, con la frecuencia que fija la **Comunicación
C/2025/6703** (al menos **trimestral**, mapas idealmente **mensuales**, y **llegando a baja tensión**).

**Por qué esta receta existe:** el error por defecto es diseñar el esquema del mapa desde cero.
**Ya está hecho, por el gremio de los propios obligados, y es Apache-2.0.**

```
[netbeheernederland/im-capaciteitskaart]  Apache-2.0, 3.608 KB   ← el modelo de información
[netbeheernederland/dp-capaciteitskaart]  Apache-2.0, 309 KB     ← el producto de dato
[netbeheernederland/dp-capaciteitskaart-ls] Apache-2.0, 764 KB   ← BAJA TENSIÓN (el nivel que casi nadie cubre)
                     ↓  (se adopta como ESQUEMA, no como código)
[ETL del cliente: GIS + SCADA + expediente de solicitudes]       ← código propietario
                     ↓
[Publicación trimestral/mensual conforme]  +  [capa MCP de consulta — MIT, del cliente]
```

**Cableado concreto:** los repos `dp-*` son **productos de dato**, así que se consumen como
contrato de esquema y se mapean campo a campo contra el GIS del cliente; `im-*` es el modelo de
información del que derivan. **No se despliega el repo: se implementa su esquema.**
⚠️ **`G44-10`: no se leyó el CONTENIDO de los modelos, sólo licencias y descripciones.** La primera
tarea facturable del encargo es **leer los cinco y decidir cobertura**, y es exactamente lo que el
cliente paga. 🟢 Licencia **Apache-2.0 leída por bytes** en los cinco (11.358 B `094bedda295c`).

## Receta 174 — **Capacidad de acogida SIN el modelo de red del cliente: MoHCA por CLI, dejando OMF fuera del contenedor** *(nueva, pase 44 — Global, y es la receta de mayor apalancamiento técnico del pase)*

**El bloqueo que disuelve:** el análisis de capacidad de acogida clásico exige el **modelo de
circuito** de la distribuidora, que es confidencial y suele ser el motivo por el que el proyecto no
arranca. **MoHCA no lo necesita: calcula desde dato AMI.**

```
[Dato AMI del cliente: CSV de medidas por bus]
                     ↓
[sandialabs/MoHCA — BSD-3-Clause (1.670 B, 8b0d321c841d), invocado por su CLI]
   mohca_cl sandia1  in_file.csv out_file.csv
   mohca_cl iastate  in_file.csv out_file.csv      ← los dos algoritmos, para contraste
                     ↓
[Capa de herramientas MCP — MIT, código del cliente]
                     ↓
[Agente de cribado de solicitudes de conexión — propietario]
```

📌 **La decisión de arquitectura, y es contraintuitiva:** la plataforma incumbente
[`nreca-bts/omf`](https://github.com/nreca-bts/omf) (**128 ★**, ~2 GB, push 2026-12-10) **ya trae
este modelo** (`omf/models/hostingCapacity.py`, 26.918 B, `from omf.solvers import mohca_cl`,
`sandia1`×4 / `iastate`×2) — **y aun así no es lo que se adopta.** OMF es **GPL-2.0 (dato de API,
`G44-3`)** y pesa ~2 GB; **MoHCA es BSD-3 y tiene CLI propia.** Se llama al motor directamente y
OMF se usa sólo como **banco de validación** contra una referencia reconocida del sector (NRECA).
🟢 **Esto es verificable, no inferido: la CLI está declarada en el README de MoHCA y la importación
está leída en la línea 17 del fichero de OMF.**

⚠️ **MoHCA tiene 0 ★ y 2 forks y su último push es 2025-10-13.** Es un laboratorio federal, no un
producto: **hay que presupuestar mantenimiento propio del motor**, y decirlo en la propuesta.

## Receta 175 — **North America: cribar la cola antes de que el umbral de 50 MW decida por el cliente** *(nueva, pase 44 — North America)*

**El reloj (ya en esta KB, no es hallazgo del pase):** la FERC emitió el **2026-06-18** órdenes *show-cause* a los **seis** RTO/ISO sobre
grandes cargas (**expediente RM26-4**). ⚠️ **ERCOT queda fuera: no es jurisdicción FERC.**
🔴 **El umbral NO ES CITABLE y este pase lo CONFIRMA con una tercera lectura:** esta KB ya tenía
«50 MW a ≥100 kV contra 20 MW a 60 kV» y el pase 44 añade **«≥50 MW a >69 kV, sin co-ubicación»**
(T304). **Tres tensiones, ninguna primaria. Se cotiza el cribado, no el umbral.**

```
[gridstatus/gridstatus — BSD-3, 458★, push 2026-12-10]   ← YA EN ESTA KB: colas de los 7 ISO/RTO
[catalyst-cooperative/pudl — MIT, 627★]                  ← YA EN ESTA KB: FERC/EIA reproducible
[SRINIVASRAVIKANTH/capacity-atlas — NOASSERTION ⚠️]      ← mapas de utilities + deriva temporal
                     ↓
[Normalizador de umbral: potencia × tensión × co-ubicación]  ← las 3 variables, con la tensión PARAMETRIZADA (100/69/60 kV)
                     ↓
[Agente de posicionamiento de cartera — propietario]
```

**Lo que se vende:** no un informe de cola, sino **la clasificación de cada proyecto del cliente
frente a las tres variables de la definición**, más el seguimiento de qué hace cada RTO con su
tarifa. 📌 **Referencia de desempeño para la propuesta: el ciclo de estudio aprobado de PJM es de
540 días frente a ~315 de objetivo de diseño; y en diciembre de 2025 la FERC declaró la tarifa de
PJM «unjust and unreasonable» por falta de reglas de co-ubicación.**
⚠️ **`capacity-atlas` es `NOASSERTION` sin leer (`G44-4`): leer su licencia ANTES de cotizar.**

## Receta 176 — **LATAM: el encargo es la OFERTA DE PRIMA, no el expediente técnico** *(nueva, pase 44 — LATAM, y es la única receta de la KB cuyo entregable es una decisión de puja)*

**Por qué es distinta de todo lo anterior:** Brasil **no tiene cola, tiene subasta**. El **PNAST**
(Decreto **12.772** del 2025-12-05 + Portaria Normativa **MME 129/2026**, en vigor 2026-04-24)
asigna por **Temporadas de Acceso** ordenadas por **oferta de prima** cuando la demanda excede la
capacidad. Desde **2027, dos temporadas al año**: inscripciones **enero de 2027**, proceso
competitivo **mayo de 2027**.

```
[PauloRadatz/bdgd2opendss — MIT, 20★]   ← YA EN ESTA KB: BDGD de ANEEL → OpenDSS
[ONSBR/TIAGO-Dados-Abertos — Apache-2.0, 29★] ← YA EN ESTA KB: MCP oficial del ONS
[sandialabs/MoHCA — BSD-3]              ← capacidad de acogida desde AMI
                     ↓
[Modelo de localización: ¿dónde hay capacidad y a qué prima?]
                     ↓
[Agente de preparación de temporada: cartera de nodos × prima × plazo]  ← propietario
```

**El entregable es una recomendación de puja con fecha**, y el calendario ya está publicado:
inscripciones en enero de 2027. 📌 **Ventana comercial: quien llegue después de mayo de 2027
espera a la temporada siguiente.**
⚠️ **NO prometer una cifra de demanda.** Esta KB tiene **>20 GW solicitados / 38 GW contabilizados /
~7 GW aceptados**, que son **tres categorías distintas**, y una fuente avisa de que la aceptación a
trámite **no es aprobación técnica ni garantía de conexión** (`G44-6`, T310).

## Receta 177 — **APAC / Australia: tratar el centro de datos como CARGA BASADA EN INVERSOR, porque es como lo trata el regulador** *(nueva, pase 44 — APAC)*

**AEMO** abrió una **guía interina para la conexión de cargas basadas en inversor** (centros de
datos incluidos), con **alegaciones hasta el 2026-12-17**, y publica un **Connections Scorecard
trimestral** (abril de 2026: **67,3 GW** en proceso, ~la mitad baterías).

📌 **El encaje técnico con lo que esta KB ya tiene es directo y es el argumento de venta:** el
régimen de *ride-through* del **pase 38** se midió sobre este mismo tipo de carga. **La misma
capacidad técnica sirve para los dos deberes —conectar y aguantar el hueco— y se cotizan juntos.**

```
[PowerGridModel/power-grid-model — MPL-2.0, 262★]  ← YA EN ESTA KB: cálculo de red
[el modelo de inversor del pase 38]                 ← mismo artefacto, otro deber
                     ↓
[Dossier de conexión: comportamiento de inversor + capacidad solicitada]
```

⚠️ **`G44-5`: no se midió NINGÚN artefacto open source de este plano en APAC.** El cero de APAC
aquí es **no medido**, no demostrado — y es la primera tarea de quien tome un encargo en la región.
⚠️ **`G44-7`: Japón (OCCTO, `connect & manage`) y China sin medir.**

## Receta 178 — **Las TRES preguntas que hay que hacer antes de cotizar cualquier cosa de este plano** *(nueva, pase 44 — Global, y cuesta tres preguntas)*

1. **¿Tu jurisdicción asigna por COLA o por PRECIO?** Si es cola (EMEA, NA, APAC) el entregable es
   **posición y plazo**. Si es precio (LATAM/Brasil, PNAST) el entregable es **una puja**.
   **Cambia el producto entero, no el alcance.**
2. **¿El número que me das es SOLICITADO, ACEPTADO A TRÁMITE o CON DICTAMEN FIRME?** Las tres cifras
   circulan como si fueran la misma y difieren por múltiplos (T310). **Sin esta respuesta, cualquier
   dimensionamiento es ficción.**
3. **¿Tienes el modelo de circuito, o sólo dato AMI?** Si sólo hay AMI, **la receta 174 sigue siendo
   viable** y es la diferencia entre proyecto y no-proyecto. 📌 **Esta pregunta es la que más veces
   va a cambiar el signo del encargo, porque la respuesta habitual es «el modelo es confidencial».**

## 🧭 Qué **no** proponer en este plano (medido en el pase 44)

- 🔴 **No proponer un mapa de capacidad de acogida «listo para desplegar».** `hosting capacity map`
  = **11** repos en todo GitHub y **4 están VACÍOS** (`0 KB`, `ls-remote` rc=2, sin refs). No hay
  producto.
- 🔴 **No usar `johncarmack1984/interconnection-atlas` como dato.** Es MIT, vivo (push 2026-12-02) y
  temáticamente perfecto, y **su propia descripción dice `synthetic demo data`** (§218).
- 🔴 **No construir sobre `marcodallastella/ree-grid-tracker`** (el único artefacto EMEA que toca el
  expediente real de solicitudes, Red Eléctrica de España, push 2026-12-09): **no tiene fichero de
  licencia.** Se puede leer para entender el formato; no se puede incorporar.
- 🔴 **No construir sobre `ElectriGrid/hosting-capacity-calculation`** (`G44-2`): sin licencia.
- 🔴 **No prometer una implementación de `Capacitypedia`.** La vista paneuropea de ENTSO-E + EU DSO
  Entity **sigue en desarrollo y tiene 0 repositorios públicos**.
- 🔴 **No desplegar `nreca-bts/omf` como base del producto.** ~2 GB, `GPL-2.0` **sin leer por bytes**
  (`G44-3`), y lo único que se necesita de él es el motor BSD-3 que envuelve. Úsalo para validar.
- ⚠️ **No citar una cifra de GW de demanda de conexión sin decir de qué categoría es** (T310).
- ⚠️ **No prometer cumplimiento basado en fechas de este pase sin verificar la fuente primaria:
  ningún texto legal fue legible** (`G44-1`).

## Receta 179 — **North America: escribir la capa de PROCEDIMIENTO de `UL 1741 SB` reutilizando el transporte australiano** *(nueva, pase 45 — North America, y es el hueco más limpio del pase)*

**El reloj:** `UL 1741 SB` evalúa el cumplimiento de `IEEE 1547-2018` + `IEEE 1547.1-2020` y valida
la interoperabilidad con **uno de tres protocolos**: `IEEE 2030.5`, `SunSpec Modbus` o
`IEEE 1815 (DNP3)`. **Rule 21 de California exige `SB`**, y **un listado `SA` no prueba cobertura
`SB`**. 🔴 **El banco abierto NO EXISTE:** `sunspec/svp_UL1741SA` es **`SA`** (superado), está
parado desde **2022-09-20** y **no tiene fichero de licencia** (404 × 7 rutas);
`sandialabs/svp_1547.1` está parado desde **2025-09-18**. 🟢 **Y la demanda está declarada en
público:** la *Distributed Wind Energy Association* trabaja en automatizar el ensayo `SB`.

**El atajo medido:** dos de los tres protocolos de `UL 1741 SB` son **los mismos** que usa el banco
australiano, que **sí** está vivo y es MIT. **Lo que hay que escribir es la capa de procedimiento,
no la de transporte.**

```
[bsgip/cactus-runner — MIT (1.059 B norm aa671735a391), 7★/5f, push 2026-12-08]
        ← el EJECUTOR: reutilizable tal cual
[bsgip/cactus-test-definitions — MIT, 11★/12f]
        ← el PATRÓN: procedimientos como YAML versionado. Se copia la FORMA, no el contenido
[sunspec/pysunspec2 — Apache-2.0, 77★, push 2026-10-21]
        ← SunSpec Modbus, uno de los 3 protocolos que SB admite
[sandialabs/svp_1547.1 — Apache-2.0 POR REFERENCIA ⚠️ (714 B norm), 11★/12f]
        ← LEER para extraer los procedimientos; NO desplegar (parado 15 meses)
                     ↓
[Definiciones YAML de los ensayos de UL 1741 SB — nuevo, propietario o contribuido]
                     ↓
[Informe de pre-certificación + trazabilidad ensayo→requisito — propietario]
```

**Lo que se vende:** **pre-certificación `SB` antes de entrar en el laboratorio**, con el
procedimiento como artefacto versionado y diffeable contra la edición de la norma.
⚠️ **No prometer cobertura de la norma: `G45-2` dice que NO se inspeccionó por dentro ninguno de
los dos bancos de Sandia/SunSpec.** Primera tarea facturable del encargo: **leerlos**.
⚠️ **`svp_1547.1` es usable —la concesión Apache-2.0 es explícita en su `LICENSE`— pero ningún
chequeo automático de SPDX lo ve** (§227). Documentarlo en el ADR, o el pipeline de cumplimiento
del cliente lo rechazará.

## Receta 180 — **EMEA: el expediente de certificación del fabricante, contra una base normativa que llegará TARDE** *(nueva, pase 45 — EMEA, y el calendario es el argumento de venta)*

**El reloj, y es un agujero:** el Expert Group del GC ESC (informe final **2026-05-01**) dice que la
actualización de **EN 50549** para reflejar el **NC RfG 2.0** **llegará demasiado tarde para la
fecha de cumplimiento del propio NC RfG 2.0**; UNECE la sitúa **~2029**. Entrada en vigor del NC RfG
2.0: **finales de 2026 / principios de 2027**. 📌 **El cliente tendrá que demostrar conformidad
contra una base interina** (`NC RfG 2.0` + `EN 50549-1` y `-10`, con los certificados de 2026
citando `EN 50549-1:2019+A1:2023`) **y re-demostrarla cuando la norma salga.** 🔴 **Y el tier abierto
de la norma europea es CERO: `"EN 50549"` = 0 repos.**

```
[the78mole/zerez-mcp — MIT (1.065 B norm afdf57627b7d), 0★, push 2026-12-02]
        ← ACCESO AL REGISTRO ZEREZ: IDs de certificado de unidad + datos técnicos publicados
[Linker-Technology-GmbH/eu-bess-grid-mcp — MIT (1.074 B norm a23311289680), 0★, 2026-12-04]
        ← reglas VDE-AR-N 4105/4110 + DE/AT/CH/DK, solo lectura
[eu-ci-bess-grid-reference — 🔴 CC BY 4.0 (16.818 B norm), 2026-12-11]
        ← DATO con atribución, NO código. Citar, no incorporar (§229)
                     ↓
[Expediente de certificación versionado: modelo × variante × norma × fecha]  ← NO EXISTE, es el encargo
                     ↓
[Diff de requisitos entre base interina y norma publicada]  ← el entregable que se repite en 2029
```

**Lo que se vende:** **el expediente como producto vivo**, no como PDF. La variable de valor es que
**la base cambia de forma conocida**: el mismo entregable se factura dos veces, y el cliente lo sabe.
⚠️ **No prometer cumplimiento basado en estas fechas: ningún texto legal primario fue legible**
(`G45-1`). ⚠️ **No afirmar que «no hay código europeo»: `G45-9` dice que el cero se midió sólo en
inglés y por el número de norma.** Re-censar en alemán, francés y neerlandés es la primera tarea.

## Receta 181 — **EMEA: la admisión agéntica del alta, enganchada al registro de certificados** *(nueva, pase 45 — EMEA, y es la receta de menor coste de arranque del pase)*

**Lo que ya existe y es MIT:** `JoshilFernandes/grid-intake-agent` trae **MCP + Agent Skills +
LangGraph con humano en el bucle y evals en CI** para el alta alemana (wallbox, bomba de calor,
almacenamiento). `the78mole/zerez-mcp` trae el **acceso al registro ZEREZ**. **Son piezas
complementarias del mismo expediente y nadie las ha conectado.**

```
[JoshilFernandes/grid-intake-agent — MIT (1.068 B norm f54cff8c84d0), 0★, push 2026-11-25]
        ← admisión: formulario → datos estructurados, con humano en el bucle y evals en CI
                     ↓  (el hueco: nadie ha cableado esto)
[the78mole/zerez-mcp — MIT (1.065 B norm afdf57627b7d), 0★, push 2026-12-02]
        ← verificación: ¿el aparato declarado TIENE certificado de unidad inscrito?
                     ↓
[the78mole/grid-flow-oss — MIT (1.073 B norm 0414fc028f63), 0★, 52 KB ⚠️ esqueleto]
        ← orquestación BPMN del proceso (SpiffWorkflow + FastAPI + Next.js)
                     ↓
[Rechazo temprano del alta por equipo no certificado — propietario]
```

**Lo que se vende:** **rechazar el alta en la admisión en vez de en la mesa del ingeniero.** El valor
es el coste evitado por expediente devuelto, que es la métrica que el pase 44 ya midió en forma de
ratio 18:1 en Alemania. 🟢 **Y los `evals` en CI del `grid-intake-agent` son el patrón correcto:
es el único artefacto agéntico del plano que trae su propia medida de calidad.**
⚠️ **`grid-flow-oss` son 52 KB y 0 ★: es un esqueleto.** Usarlo como **mapa del proceso**, no como
base de producto.

## Receta 182 — **APAC / Australia: pre-certificación CSIP-AUS como servicio, con la suite EXACTA del certificador** *(nueva, pase 45 — APAC, y es la receta de mayor margen del pase)*

**El reloj, y es la única fecha dura del pase:** **1 de noviembre de 2026**, Victoria: todo inversor
solar instalado debe cumplir **CSIP-AUS 1.2 (`SA TS 5573:2025`)**. **1 de octubre de 2026**: NEPKI
ya no acepta **v1.1a**. **Finales de 2026**, NSW: *Emergency Backstop Mechanism*. **La
certificación se tramita a través de la ANU, 4–6 semanas típicas.** ⚠️ **`G45-3`: tres versiones de
la fecha en fuentes distintas; la mejor respaldada para Victoria es el 1-11-2026. Verificar con la
distribuidora antes de usarla ante el cliente.**

🥇🥇🥇 **La asimetría que hace la receta: el banco de ensayo lo publica la ANU, que es el organismo
a través del cual se certifica. Se corre la suite exacta del certificador, gratis, antes de pagar
la cola.**

```
[bsgip/cactus-test-definitions — MIT (1.059 B norm aa671735a391), 11★/12f, push 2026-12-07]
        ← los procedimientos de ensayo de CLIENTE en YAML, versionados y en PyPI
[bsgip/cactus-runner — MIT, 7★/5f, push 2026-12-08]        ← el ejecutor
[bsgip/cactus-orchestrator — MIT, 3★/2f, push 2026-12-08]  ← API: lo vuelve multi-inquilino
[bsgip/cactus-ui — MIT (1.057 B norm 0ed5d91d38d5), 4★/2f] ← el cliente VE el resultado
                     ↓
[Banco de pre-certificación alojado, un inquilino por fabricante — propietario]
                     ↓
[Alta en CADA distribuidora (Ausgrid, Endeavour, AusNet, United Energy…)]  ← ⚠️ certificar NO basta
```

**Lo que se vende:** **el aparato entra en la cola de la ANU con los ensayos ya pasados**, más el
alta por distribuidora, que es un trabajo repetitivo y obligatorio que el fabricante no quiere
hacer. 🔵 **Prueba de que el banco es real y no decorativo: SwitchDin reporta haber pasado los 61
ensayos de la suite v1.2 de servidor y haber encontrado defectos que corregir en el propio CACTUS.**
⚠️ **`G45-8`: NO se leyó el contenido de `cactus-test-definitions`** — si cubre la v1.2 completa o un
subconjunto. **No prometer cobertura total de la suite hasta leerlo. Es la primera tarea del
encargo y cuesta una tarde.**

## Receta 183 — **APAC: el cribado de conexión con recibo auditable, que es lo que el regulador pide y casi nadie trae** *(nueva, pase 45 — APAC)*

**La pieza:** `omari91/rt-grid-screening-agent` es **el único repo del mundo que casa
`"AS/NZS 4777"`**, es **MIT** (1.068 B norm `66c8f4b5966b`), y trae **flujo de carga AC con
OpenDSS**, **SCR N-1**, **droop de AS/NZS 4777.2** y —la parte que importa— **recibos de auditoría
SHA-256**.

```
[omari91/rt-grid-screening-agent — MIT (1.068 B norm 66c8f4b5966b), 0★, push 2026-11-06]
        ← cribado LV/MV/HV: OpenDSS + SCR N-1 + droop 4777.2 + recibos SHA-256
[bsgip/envoy — MIT (1.059 B norm aa671735a391), 29★/26f, push 2026-11-26]
        ← el servidor de utility 2030.5/CSIP-AUS donde aterriza el aparato aprobado
[longzheng/open-dynamic-export — MIT (1.062 B norm 666639bc0be1), 56★/16f, push 2026-12-10]
        ← control dinámico de exportación: la prueba de que la pila tiene implementación de campo
                     ↓
[Cribado con recibo criptográfico por solicitud — propietario]
```

**Lo que se vende:** **la decisión de conexión con prueba de cómo se tomó.** 📌 **El recibo
SHA-256 es el diferenciador: convierte un cribado en evidencia reproducible ante el regulador, y es
exactamente lo que un dictamen de conexión necesita y lo que casi ningún artefacto abierto trae.**
⚠️ **0 ★ y 509 KB: es un prototipo de un autor.** Leer el código antes de construir encima; el
patrón del recibo es copiable aunque el resto no sirva.

## Receta 184 — **LATAM: el cribado «¿cumple este inversor la Portaria vigente?», donde la AMBIGÜEDAD de la norma ES el valor** *(nueva, pase 45 — LATAM)*

**El deber:** la certificación **INMETRO** es **requisito para la aprobación de la conexión por la
distribuidora** brasileña. 🔴 **Y la norma aplicable tiene DOS candidatas en circulación:**
**Portaria 004/2011** contra **140/2022 modificada por la 515/2023** (ésta hasta **75 kW**).
**`G45-7`: no resuelto en fuente primaria.**

📌 **Esa ambigüedad no es un obstáculo del encargo: es el encargo.** El cliente no sabe contra qué
norma lo van a medir.

```
[Janderson-eng/seb-normas — ⚠️ API NOASSERTION → leída por bytes: MIT (1.247 B norm ab67f831f3f5), 1★, push 2026-12-06]
        ← acervo buscable: PRODIST + REN ANEEL + Procedimentos de Rede ONS
        ⚠️ el CÓDIGO es MIT; el CORPUS normativo NO está cubierto por la licencia (§228)
                     ↓
[Obtener el corpus de ANEEL/ONS directamente]  ← obligatorio, no opcional
                     ↓
[Cribado: potencia × Portaria candidata × registro INMETRO]  ← con la Portaria PARAMETRIZADA
                     ↓
[Dictamen con las DOS lecturas y su consecuencia]  ← el entregable
```

**Lo que se vende:** **no «cumple / no cumple», sino las dos lecturas y qué cambia entre ellas**,
que es la única respuesta honesta mientras `G45-7` esté abierto. 🟢 **Y la licencia de `seb-normas`
es el modelo a imitar:** concede MIT sobre el código y **declara explícitamente que el corpus
normativo no es suyo para licenciarlo.** **Copiar ese patrón en cualquier entregable de Globant que
empaquete normativa de tercero.**

## 🧭 Qué **no** proponer en este plano (medido en el pase 45)

- 🔴🔴 **No incorporar `sunspec/svp_UL1741SA`.** **No tiene fichero de licencia** (404 en `LICENSE`,
  `LICENSE.md`, `LICENSE.txt`, `COPYING`, `COPYING.txt`, `LICENCE`, `license`), está parado desde
  **2022-09-20** y ensaya **`UL 1741 SA`**, el suplemento **superado**. Rule 21 exige **`SB`**.
- 🔴 **No desplegar `sandialabs/svp_1547.1` como base de producto.** Parado 15 meses. **Sí leerlo**:
  su Apache-2.0 es válida aunque esté declarada **por referencia** (714 B norm, §227) — pero
  **documentar la anomalía**, porque ningún chequeo automático de SPDX la ve.
- 🔴 **No incorporar `Linker-Technology-GmbH/eu-ci-bess-grid-reference` como código: es CC BY 4.0**
  (16.818 B norm, §229). **Dato con atribución, no software.**
- 🔴 **No construir sobre `the78mole/grid-flow-oss` como plataforma: 52 KB y 0 ★.** Es un esqueleto.
  Úsalo como **mapa del proceso**.
- 🔴 **No prometer una implementación del certificado de conformidad.** **0 repos en las cuatro
  regiones**, con cinco consultas distintas. Lo que existe es **el acceso al registro** (`zerez-mcp`).
- ⚠️ **No citar NINGUNA fecha regulatoria de este pase como base de cumplimiento** (`G45-1`):
  ningún texto legal primario fue legible, decimocuarto pase consecutivo. Y la fecha australiana
  **tiene tres versiones** (`G45-3`).
- ⚠️ **No afirmar «no existe código europeo de conformidad».** `"EN 50549"` = 0 se midió **sólo en
  inglés y por el número de norma** (`G45-9`). El cero es citable como «no hay repo que lo nombre
  así».
- ⚠️ **No prometer cobertura de la suite CSIP-AUS v1.2** hasta leer el contenido de
  `cactus-test-definitions` (`G45-8`).
- ⚠️ **No citar el límite mexicano de generación distribuida sin decir cuál y de qué fecha**: hay
  **0,7 MW** (DOF, octubre de 2025) y **500 kW** (probablemente desactualizada), y **desde marzo de
  2025 la CNE sustituye a la CRE** (`G45-6`).
- ⚠️ **No citar la longitud de un fichero de licencia como si lo identificara.** **Tres colisiones
  sobre once longitudes** en este pase (§230). **Longitud + sha, o nada.**
- ⚠️ **No usar la invariante Apache-2.0 (10.223 B) al revés:** un fallo de la invariante **NO** es
  prueba de que el repo no sea Apache-2.0 (§231). Sirve para «¿está íntegro el texto?», no para
  «¿qué licencia es?».
- 🔴 **No citar una cifra de mercado del ensayo de conformidad DER: no se encontró ninguna**, y no se
  sustituye por la del mercado adyacente. **Lo único cuantificado es el plazo: 4–6 semanas en la ANU.**

## Receta 185 — **Global: el REGISTRO DE CONSTANCIA, que es el empalme de cinco metros que nadie tendió** *(nueva, pase 46 — las cuatro regiones)*

**Problema que resuelve.** Un fabricante o integrador tiene equipo certificado en campo y despliega
firmware por OTA. Nadie puede responder, con evidencia, *«¿sigue cubierto por su certificado el
equipo que está conectado?»* — porque el banco de ensayo no apunta qué firmware ensayó (`§238`) y el
gestor de OTA no sabe que exista un certificado (`§244`).

**Piezas, con su licencia y su rol exacto:**

1. [`theupdateframework/python-tuf`](https://github.com/theupdateframework/python-tuf) **(Apache-2.0,
   1.733★)** — **la base**. Ya firma metadatos que dicen «esta versión es la buena». Se extiende el
   *custom metadata* del target para llevar `{certificate_id, standard, profile_version}`.
2. [`bsgip/cactus-test-definitions`](https://github.com/bsgip/cactus-test-definitions) **(MIT, 11★)** —
   los **152 procedimientos de ensayo en YAML**. Se consume tal cual como la definición de *qué*
   se ensayó; es dato versionado, no código que haya que replicar.
3. [`bsgip/envoy`](https://github.com/bsgip/envoy) **(MIT, 29★)** — servidor CSIP-AUS de referencia.
   **Aquí se añade el campo que falta**: poblar `DeviceInformation.swVer` del equipo (IEEE 2030.5 ya
   define el recurso; `envoy` simplemente no lo implementa). **Es MIT y es del propio certificador
   acreditado: se puede extender sin pedir permiso a nadie.**
4. [`mcu-tools/mcuboot`](https://github.com/mcu-tools/mcuboot) **(Apache-2.0, 2.231★)** — del lado
   del equipo, el gestor de arranque que **firma y verifica** la imagen y permite revertirla.
5. `eclipse-hawkbit/hawkbit` **(⚠️ EPL-2.0)** o `fwupd` **(⚠️ LGPL-2.1)** — **sólo si el cliente ya
   los tiene**, y **siempre como servicio separado detrás de una API**, nunca enlazados.

**Cómo se cablea.** `mcuboot` reporta la versión instalada → `envoy` extendido la expone como
`swVer` en `DeviceInformation` → un servicio de constancia (nuevo, propietario del cliente) la
compara contra el metadato TUF firmado que lleva el `certificate_id` y su conjunto de versiones
cubiertas → emite un **veredicto con recibo**: *cubierto / no cubierto / certificado desconocido*.

**El entregable es el veredicto con recibo, no el dashboard.** ⚠️ **Y se vende como gestión de
riesgo de conformidad, NUNCA como «certificación automática»**: el certificado lo emite un organismo
acreditado y esto no lo sustituye.

## Receta 186 — **EMEA / Alemania: el vigilante del Einheitenzertifikat, donde el deber YA es operativo porque hay una BASE DE DATOS** *(nueva, pase 46 — EMEA)*

**Por qué aquí primero.** Es la única jurisdicción medida en este pase donde el deber tiene registro:
el Einheitenzertifikat de **VDE-AR-N 4105** se refiere a un *dokumentierter Softwarestand*, el
organismo comprueba la validez tras un cambio de software, y **la versión re-certificada debe
notificarse a la base de datos** (`T324`). Deber + sujeto + objeto + registro = producto.

**Montaje:** `Receta 185` como núcleo, más dos cosas específicas:
- **Mapa de *bundle* a certificado.** Fronius gestiona la conformidad por **número de bundle** que se
  incrementa al cambiar cualquier firmware relevante; SMA y SolarEdge publican **firmware mínimo por
  modelo**. El mapa `{modelo → bundle/versión mínima → certificado}` es la tabla maestra y **se
  construye leyendo las fichas de fabricante**, no la norma de pago.
- **Cola de notificación al registro.** Cuando el veredicto es «no cubierto» y el organismo
  re-certifica, la salida es **el expediente de notificación a la base de datos**.

⚠️ **Fuente secundaria (`§247`): ninguna página de VDE/FNN fue alcanzable desde la sesión. Antes de
comprometer alcance contractual, leer VDE-AR-N 4105:2026-03 y DIN VDE V 0124-100 en su texto
(`G46-1`).**

## Receta 187 — **EMEA: el seguidor de plazos que FLOTAN sobre una norma no publicada** *(nueva, pase 46 — EMEA)*

**El hecho explotable.** Para los certificados bajo la edición anterior de VDE-AR-N 4105 el plazo
**no es una fecha**: vence **12 meses después de que se publique DIN VDE V 0124-100** (la norma de
ensayo revisada, que previsiblemente no existirá en marzo de 2027), **con tope de 24 meses** tras la
entrada en vigor (`T325`). Un obligado **no puede planificar con un calendario**.

**Entregable:** un servicio que vigila la publicación de un conjunto corto de normas de ensayo y
**deriva la fecha límite de cada certificado de la cartera** en el momento en que la norma aparece,
con el histórico de por qué la fecha es esa. Pequeño, barato, y **no existe**.
**Piezas:** cualquier *scraper* programado + el mapa de certificados de `Receta 186`. **Sin IA en el
núcleo**; la IA sirve para clasificar si una publicación nueva es *la* norma esperada.
⚠️ **Depende de `G46-1`: hoy esta sesión no alcanza los registros de normas.** Se propone con esa
dependencia declarada, no como capacidad ya probada.

## Receta 188 — **APAC / Australia: la compuerta de versión ANTES del acuerdo de conexión** *(nueva, pase 46 — APAC)*

**El hecho explotable.** El régimen australiano opera por **lista de producto aprobado** y por
**acuerdo de conexión**, no por notificación a un registro. Medido (fuentes secundarias): AS/NZS
4777.2:2020 Amd 2:2024 en vigor desde el **23-08-2025**, con los modelos no conformes **retirados de
la lista**; los *updates* de firmware a esa enmienda deben completarse **antes de la venta**; y para
un sistema **ya instalado** hace falta **un nuevo acuerdo de conexión** con todo el sistema conforme
a la norma vigente. Victoria exige **CSIP-AUS 1.2 (SA TS 5573:2025) desde el 01-11-2026** y la guía
de distribuidora dice literalmente *«asegúrese de que el equipo tiene el último firmware»*.

**La tensión que es el producto:** la distribuidora pide **el firmware más nuevo** y el certificado
cubre **una versión nombrada**. Las dos instrucciones pueden no coincidir, y nadie lo comprueba.

**Montaje:** `Receta 185` + los **152 YAML de `cactus-test-definitions`** como definición de ensayo
+ `cactus-runner`/`cactus-client` (MIT) para ejecutarlo. Salida: un **recibo pre-conexión** que dice
qué versión se ensayó, con qué perfil CSIP-AUS y contra qué definición de ensayo, **fechado**.
⚠️ `SA TS 5573:2025` **no leído** (norma de pago, `G46-4`): la receta se apoya en la fecha y el
nombre del perfil, **no** en su contenido.

## Receta 189 — **LATAM / Brasil: el *differ* del registro INMETRO, y la ceguera de firmware se vende DECLARADA** *(nueva, pase 46 — LATAM)*

**El hecho explotable, que corrige la expectativa de esta KB.** Brasil **sí** tiene registro público
de producto (`registro.inmetro.gov.br`, Portaria **140/2022** + **515/2023**), con entradas fechadas
y **altas y bajas de modelos**. Lo que **no** registra es firmware: la granularidad es **el modelo**.

**Entregable en dos mitades, y la honestidad es parte del producto:**
1. **Lo que sí se puede hacer hoy:** vigilar el registro y detectar **cambios de modelo** —altas,
   bajas y re-concesiones— con sus fechas. Eso ya es inteligencia comercial y de riesgo real.
2. **Lo que NO se puede prometer:** cobertura de firmware. **No existe el dato en el registro.** Se
   entrega como **hueco nombrado con su prueba**, igual que en el resto de esta KB.

⚠️ **`G46-9`: no sé si el registro es consultable por máquina** — `registro.inmetro.gov.br` es
inalcanzable desde esta sesión (`§247`) y eso decide si la mitad 1 es un *scraper* o una gestión de
acceso. **Es la primera cosa que hay que medir antes de prometer esta receta.**

## Receta 190 — **North America: el comprobador de ALCANCE del certificado, por utility** *(nueva, pase 46 — North America)*

**El hecho explotable.** Aquí no hay registro nacional ni notificación: hay **listas por utility**
(p. ej. la lista de *advanced legacy equipment* de Hawaiian Electric), **UL 1741 SB** como vía de
ensayo de las funciones avanzadas de IEEE 1547-2018, y **re-confirmación escrita del fabricante**
cuando un *update* de campo cambia la curva volt-var o la tabla de disparo. Encima, **NERC PRC-029-1
entra en vigor el 01-10-2026** (Orden FERC 909), con requisitos de diseño para recursos no-BES hacia
**01-01-2027** — y la vía de arreglo de un fallo de *ride-through* es, en la práctica, **firmware**.

**Montaje:** `Receta 185` + un catálogo de **listas por utility** + el *tracker* de
`Receta 187` aplicado a revisiones de UL 1741. Salida: por cada activo, **qué utility, qué lista,
qué versión certificada y si el firmware desplegado sigue dentro del alcance**, con el expediente de
re-confirmación del fabricante como adjunto.
⚠️ **Lo más frágil de esta receta, y se dice:** que un *update* «anula la configuración ensayada
hasta que el fabricante lo re-confirme por escrito» proviene de **blogs de proveedor**, no de UL ni
de un regulador (`G46-1`). **Verificar con el NRTL emisor antes de ponerlo en un contrato.**

## 🧭 Qué **no** proponer en este plano (medido en el pase 46)

- 🔴 **No prometer «certificación automática» ni «re-certificación por IA».** El certificado lo emite
  un organismo acreditado. Todo lo de arriba es **gestión de riesgo de conformidad y preparación de
  expediente**, y así debe escribirse en la propuesta.
- 🔴 **No proponer un producto sobre SUIT.** `RFC 9019`/`RFC 9124` existen, pero **el formato del
  manifiesto sigue en borrador** (`draft-ietf-suit-manifest-37`, junio de 2026) y la única
  implementación abierta que aparece es la de **RIOT, LGPL-2.1** (`§243`). **Usar `python-tuf`
  (Apache-2.0).**
- 🔴 **No enlazar `fwupd` (LGPL-2.1) ni `hawkbit` (EPL-2.0) dentro de un entregable propietario.**
  Son justo las piezas que el plano necesita y justo las dos no permisivas (`§242`). Frontera de
  **proceso**, no de enlace.
- 🔴 **No citar ninguna cifra regulatoria de este pase como primaria.** Decimoséptimo pase sin fuente
  primaria; ocho hosts rechazados por la política de red y **el control inventado devolvió el mismo
  `000`** (`§247`). Todo lo normativo aquí es **secundario**.
- 🔴 **No afirmar que el certificador «no apunta el firmware».** Lo medido es que **no aparece en sus
  artefactos abiertos** (739 ficheros, control positivo por repo). Puede apuntarlo **fuera del
  repositorio**; `G46-5` dice cómo comprobarlo y **no se comprobó**.
- 🔴 **No usar el `total_count` de GitHub como censo en este plano:** `recertification` dice **128** y
  el dominio tiene **0** (serie **#57**); `5573` dice **336** y son routers Huawei (serie **#56**).
- ⚠️ **No usar la coincidencia byte a byte de una licencia como señal de calidad.** Este pase midió
  dos veces que **es evidencia de descuido** (`§245`, `§246`). Y **no** usar la invariante
  Apache-2.0 al revés: fallarla **no** prueba que el repo no sea Apache-2.0 — este pase la falla en
  **3 de 4 repos que SÍ son Apache-2.0**.

## Receta 191 — **EMEA / Alemania: el INSCRIPTOR, que es la única casilla vacía de un plano con cincuenta lectores** *(nueva, pase 47 — EMEA, y es la receta central del pase)*

**El hueco, medido:** de los **50** repositorios del `Marktstammdatenregister`, **0** inscriben un
equipo (`T332`). El deber es **alta en 1 mes** desde la puesta en servicio, con pérdida de
retribución **EEG/KWKG** y multa, y la BNetzA escribiendo a **~1.000 operadores no registrados al
mes**. El cliente es el **instalador o el gestor de cartera** que repite ese trámite cientos de veces.

**Cómo se cablea, con piezas medidas y sin tocar AGPL:**

1. **Lector del estado actual** — [`stevemeier/mastr2sql`](https://github.com/stevemeier/mastr2sql)
   (**MIT**, 1.068 B / `adc9268e361e`) vuelca el `Gesamtdatenexport` a **SQLite**. Es lo más barato
   que hay para tener el registro entero en local.
2. **Normalización y modelo** — [`FlorianK13/mastr-cim`](https://github.com/FlorianK13/mastr-cim)
   (**MIT**, 1.073 B / `7928fc1b2fc2`) expresa el registro en **CIM**, que es el idioma en el que el
   resto del stack de red ya habla.
3. **Conciliación «mi cartera vs el registro»** — ésta es **la pieza que se escribe**, y es poca:
   emparejar las instalaciones del cliente contra el volcado y **listar las que no constan o constan
   mal**. Precedente directo a imitar:
   [`FlorianK13/verify-marktstammdaten`](https://github.com/FlorianK13/verify-marktstammdaten)
   (⚠️ **LGPL-2.1** — leer, no enlazar) y `timpettenkofer/BEEva` (GPL-3.0), que ya hacen el
   *Abgleich* en otro contexto.
4. **Alta asistida** — la API es la **hoja con llave** de la puerta (clave + cupo diario,
   `§255`), así que esta mitad **es integración facturable, no producto**: tramitar la clave con la
   BNetzA es parte del encargo. Cliente de referencia para el canal:
   [`alexanderblinn/MaStR`](https://github.com/alexanderblinn/MaStR) (**MIT**, 1.072 B).
5. **Capa agéntica** — [`UliRCS/mastr-mcp-server`](https://github.com/UliRCS/mastr-mcp-server)
   (**MIT**, 1.073 B / `052ae1fa5108`) para que el operador pregunte en lenguaje natural.
   ⚠️ **Es un repo de 6★ de una persona: punto único de fallo, dilo en la propuesta.**

🔴 **Lo que NO se enlaza:** [`open-MaStR`](https://github.com/OpenEnergyPlatform/open-MaStR) (151★)
es **AGPL-3.0-or-later**; si el entregable es un servicio, **la AGPL alcanza a los usuarios por
red**. Y `bundesAPI/marktstammdaten-api` (**37★**, la mejor documentación de la API) **no tiene
licencia**: se lee como se lee una web, **no se copia**.

⚠️ **Obligación que no está en ningún repositorio:** el dato es `DL-DE-BY-2.0` ⇒ **mención de la
fuente y enlace al dataset (URI)** en todo entregable que lo incorpore.

## Receta 192 — **APAC / Australia: el PUENTE AL REGISTRO CERRADO, que se vende porque el corpus NO es público** *(nueva, pase 47 — APAC)*

**La situación, medida:** el deber existe (**alta en 20 días** tras la puesta en servicio, portal de
instalador de AEMO, **registro de dispositivo desplegándose durante el 2º semestre de 2026** en
paralelo al **CER Installer Portal** de NSW, y un **borrador de *DER data connection rules* de
Australia Occidental fechado en 2026-12**). Y el tier abierto es **1 repo, 0★, sin licencia, sin
tocar desde 2025-06-18**: [`alec-shirazi/aemo-derr-data-etl`](https://github.com/alec-shirazi/aemo-derr-data-etl).

**Por qué eso es una oportunidad y no un desierto:** la comunidad abierta australiana **existe y es
fuerte** — [`opennem/opennem`](https://github.com/opennem/opennem) (**138★ MIT**),
[`UNSW-CEEM/NEMOSIS`](https://github.com/UNSW-CEEM/NEMOSIS) (**113★**, ⚠️ **GPL-3.0-or-later** aunque
la API diga `NOASSERTION`),
[`aguinane/nem-reader`](https://github.com/aguinane/nem-reader) (**56★ MIT**). **Sabe hacer
ingeniería de datos de energía; simplemente no puede leer este registro.**

**Cómo se cablea:** el entregable es **el lado del instalador**, no el del analista.
`nem-reader` (MIT) para el dato de contador + una capa propia de **envío y acuse** contra el portal
de AEMO + conciliación con el *job number* y el NMI que el portal exige. **`opennem` (MIT) es la
referencia de arquitectura** a imitar; `NEMOSIS` se **lee**, no se enlaza.

⚠️ **Antes de proponer, cerrar `G47-2`**: no confirmé si un tercero puede consultar el registro por
instalación. **Si resulta que sí, esta receta cambia de forma** (pasaría a parecerse a la 191).

## Receta 193 — **LATAM / Brasil: el dato ya está abierto y lo que falta es LICENCIA Y OFICIO** *(nueva, pase 47 — LATAM)*

**Medido:** ANEEL publica datos abiertos de **MMGD**; `ANEEL geracao distribuida` = **9 repos**
reales (cuadros de mando, colectores, análisis) con **techo de 1★** y **licencias casi ausentes**.
El mejor licenciado es [`Quantilica/aneel-fetcher`](https://github.com/Quantilica/aneel-fetcher)
(**MIT**, 1.067 B / `81dfe0b57f47`, tocado **2026-12-10**); el más completo,
`RodrigoLuisRibeiro/dadosaneel`, **no tiene licencia**.

**Cómo se cablea:** tomar `aneel-fetcher` (MIT) como colector, añadir el corpus normativo de
[`Janderson-eng/seb-normas`](https://github.com/Janderson-eng/seb-normas) (**MIT** + apéndice de
171 B) para resolver **qué norma aplica a cada empreendimento**, y construir encima la pieza que
nadie tiene: **el expediente por instalación** que cruce registro ANEEL + certificación Inmetro del
inversor.

🥇 **Y el detalle de licencia que hay que leer antes de facturar:** el apéndice de `seb-normas` dice
que **los documentos normativos y los datasets referenciados NO están cubiertos por su licencia MIT**
(`T338`). ⇒ **El software es MIT; el corpus no lo es.** Es la distinción del pase entero escrita a
mano por el autor, y **es exactamente la diligencia que un cliente regulado va a pedir.**

⚠️ **Inmetro: lo que sé y lo que no.** El registro de producto existe y es obligatorio para
comercializar módulos (Portaria 140/2022) e inversores; hay portaria sobre **inversores híbridos**,
una regla **AFCI** en movimiento durante 2026 y un trámite vía sistema **Orquestra** con informe de
ensayo de **validez 12 meses**. **No confirmé ninguna fecha límite de 2026 en fuente oficial** y
`registro.inmetro.gov.br` sigue **inalcanzable** desde la sesión (`G46-9` abierto desde el pase 46).

## Receta 194 — **North America: el CENSO DE LO YA CONECTADO para quien no tiene registro, vendido por la cola de conexión** *(nueva, pase 47 — North America)*

**Medido:** no hay registro federal por equipo. La **FERC Order 2222** obliga a RTO/ISO y
distribuidoras a tener **procesos** de registro y revisión de DER; **Maryland** sigue redactando un
*DER Registry Roadmap* (y ha ordenado informes trimestrales **confidenciales** de registro de DER a
Exelon y Potomac Edison); **Indiana** propone registro de **agregadores** a nivel estatal. Y la
oferta abierta está **en el trámite ANTERIOR**: `interconnection queue` = **85 repos**, con
[`ranajahanzaib/interconnection-queue-triage`](https://github.com/ranajahanzaib/interconnection-queue-triage)
(**MIT**, 3★) y `grid-interconnection-economics` (**MIT**, 3★) **tocados el 2026-12-11**, y
`selormdzakpasu/gen_interconnection_queues` recopilando las colas de los **siete ISO**.

**Cómo se cablea, y el encuadre comercial es lo importante:** a una utility norteamericana **no se
le vende «cumplimiento del registro», porque no hay registro que cumplir**. Se le vende
**«inventario de lo que ya tienes conectado»**, que es deuda de datos reconocida por el propio
sector (Deloitte: utilities entrando en 2026 lastradas por **deuda técnica y de datos**). Piezas:
las MIT de cola de interconexión como esqueleto + EIA-860 (`EIA-860` = 26 repos, techo 1★) para la
generación grande + la capa de conciliación de la **Receta 191**, que es **la misma pieza** y por eso
es reutilizable entre regiones.

## Receta 195 — **Global: el RESOLUTOR DE LICENCIA, que es la receta que este pase EJECUTÓ** *(nueva, pase 47 — las cuatro regiones)*

**Está escrita, corre y pasa:** `compose/code/p47-licence-probe/`,
**PASS=82 / FAIL=0**, sólo biblioteca estándar, `python3 -I`, con **9 controles de mutación** y los
**bytes reales** de 10 ficheros de licencia dentro del repo.

**Qué resuelve que un filtro de un campo no resuelve:** en 22 repos sondeados, `license.spdx_id`
falló **4 veces (18 %) en las dos direcciones** (`T336`): escondió un **GPL-3.0 de 113★**, escondió
**la opción MIT** de un repo dual, y marcó `NOASSERTION` a una **MIT canónica** y a una
**concesión por aviso**. **Se vende como diligencia de licencias para adopción de open source**, y
el argumento de venta es que **el entregable viene con sus propios controles negativos**.

📌 **Dos reglas predecibles desde el árbol de ficheros, sin leer nada:** repo **Rust** (`Cargo.toml`)
⇒ sospechar `LICENSE-MIT` + `LICENSE-APACHE` y que el campo dé **uno** de los dos; raíz con
**`DESCRIPTION`** (regla importada de `automotive` pase 40, CRAN) ⇒ `spdx_id` no es fiable.

## Receta 196 — **Global: el VIGILANTE DE APERTURA DE REGISTROS, que convierte `T333` en producto** *(nueva, pase 47 — las cuatro regiones)*

**La tesis, medida:** el tamaño del tier abierto de un registro **no** lo predice el deber ni la
comunidad, sino **si el corpus se publica entero y bajo qué licencia de dato** (50 contra 1 entre
Alemania y Australia con comunidades comparables, `T333`).

**Qué se construye:** una ficha de una página por jurisdicción con **cuatro campos medibles** —
(1) ¿hay volcado masivo?, (2) ¿bajo qué licencia de **dato**?, (3) ¿la API pide llave o cupo?,
(4) ¿el registro es **por instalación** o **agregado**? — y el **tier abierto observado** al lado.
Rellenadas en este pase: **Alemania 🟢/`DL-DE-BY-2.0`/llave+cupo/por instalación → 50 repos** ·
**Australia 🔴/—/portal/por instalación no publicado → 1 repo** · **Brasil 🟢/abiertos/—/por
empreendimento → 9 repos** · **EE. UU. 🔴/—/—/no existe → 0**.

**Por qué se vende:** es la pregunta que un cliente global hace antes de presupuestar y que hoy
**nadie tiene escrita**: *«¿en qué países puedo construir esto con dato público y en cuáles tengo
que negociar acceso?»*. ⚠️ **Y la ficha debe declarar `G47-2`**: el campo (4) de Australia lo tengo
**por ausencia de evidencia de publicación**, no por una regla leída.

## 🧭 Qué **no** proponer en este plano (medido en el pase 47)

- ❌ **Un «cumplidor del registro» genérico y multi-país.** El deber existe en tres regiones y el
  **corpus** sólo en dos; el producto no es portable. **Lo portable es la pieza de conciliación**
  (`Receta 191` paso 3), y por eso aparece también en la 194.
- ❌ **Enlazar `open-MaStR`** si el entregable es un servicio: **AGPL-3.0-or-later** (`§254`).
- ❌ **Copiar `bundesAPI/marktstammdaten-api`** (37★) o **`jamct/mastr-mcp`** (6★) o
  **`kiezpower/Grid-Lookup-Service`**: los tres **sin licencia** = todos los derechos reservados.
- ❌ **Presentar un ERP abierto como base de utility.** Vigesimocuarta confirmación de que no existe;
  **opentaps** abandonó ERP/CRM en 2019 y **Odoo** figura con licencia *custom*, **no** MIT/Apache.
- ❌ **Censar este plano con `MaStR`, `asset register`, `device registration` o las siglas de un
  regulador.** `MaStR` da **4.588** con **1/5** útil; `ANEEL` lo encabeza **spam cripto citando a
  Aneel Bhusri** (`T334`, `T342`). **Usa el compuesto largo: `Marktstammdatenregister`, 50/50.**
- ❌ **Citar plazos regulatorios de este pase como primarios.** **19º pase sin fuente primaria**
  alcanzable (`G47-1`): todo —1 mes, 20 días, 3ª modificación de la MaStRV, ~1.000 cartas/mes— es
  **secundario**.

## Receta 197 — **EMEA / Alemania: el AUDITOR DE RETRASO del `Betreiberwechsel`, que es la ÚNICA casilla auditable del plano** *(nueva, pase 48 — EMEA, y es la receta central del pase)*

**Por qué existe.** De las dos transiciones del MaStR, sólo el cambio de operador guarda **el par**
`DatumDesBetreiberwechsels` (hecho) + `DatumRegistrierungDesBetreiberwechsels` (inscripción). Con
el par y el plazo de **1 mes** se puede emitir un veredicto de cumplimiento **desde el volcado
público, sin permiso de escritura y sin convenio con el regulador** (`T344`).

**Cómo se cablea, con nombres propios:**
1. **Ingesta** — `OpenEnergyPlatform/open-MaStR` (**151 ★, AGPL-3.0**) para bajar y normalizar el
   volcado. ⚠️ **Herramienta interna, NO vendorizable**: se ejecuta del lado del estudio y se
   entrega el **resultado**, no el binario (`vendorable()` devuelve `False`).
2. **Conciliación de activos** — `PyPSA/powerplantmatching` (**238 ★, MIT real vía
   `LICENSES/MIT.txt`**, `T350`) para casar la unidad del registro con el inventario del cliente.
   **Esta sí se embarca.**
3. **Veredicto de plazo** — `compose/code/p48-registry-lateness/`: `auditable()` filtra la
   transición, `due_date(evento, 1, "month")` construye el vencimiento y `deadline_met()` decide.
   🔴 **No usar un conteo truncado de meses: deja pasar hasta dos meses menos un día** (`T348`).
4. **Entrega** — lista de unidades con `retraso_dias`, `vencimiento`, `veredicto`, y la cláusula de
   procedencia: **el plazo es fuente SECUNDARIA** (`G48-1`).

**Lo que NO puede prometer:** nada sobre `Stilllegung`. Ahí no hay fecha de inscripción y el
producto sería una invención (`Receta 198`).
**Tamaño:** el arnés ya está escrito y verde; el trabajo real es la ingesta y la conciliación.

## Receta 198 — **EMEA / Alemania: el detector de BAJA NO INSCRITA, vendido con su sucedáneo DECLARADO** *(nueva, pase 48 — EMEA)*

**El problema honesto.** La `Stilllegung` tiene **cuatro** fechas de hecho y **cero** de
inscripción. No se puede medir el retraso. Lo que **sí** se puede:

1. **Detectar la contradicción de estado**: unidades con `EinheitBetriebsstatus` operativo y
   `DatumEndgueltigeStilllegung` relleno, o al revés. Es una **inconsistencia del registro**, no un
   retraso, y se vende como tal.
2. **Usar `DatumLetzteAktualisierung` como sucedáneo** de la fecha de inscripción —
   ⚠️ **`proxy_is_decaying()` devuelve `True`: cualquier edición posterior lo sobrescribe y el
   retraso original se pierde para siempre.** Es una medida **de un solo uso** y hay que escribirlo
   en el entregable, no en una nota al pie.
3. **Cruzar con el `post-EEG`**: las instalaciones que pierden tarifa son **transiciones de estado
   masivas** y es donde la desactualización se concentra (`post-eeg-solar-germany`, ya en esta KB).

**Dónde está el límite:** con el esquema actual, un auditor de baja **no puede** emitir veredicto
de plazo. Si el cliente lo pide, la respuesta correcta es que **el registro no lo permite** — y esa
frase, dicha con el campo delante, es credibilidad.

## Receta 199 — **APAC / Australia: el RESOLUTOR DE CANAL por código postal, con cortafuegos de unidad de plazo** *(nueva, pase 48 — APAC)*

**La ventana.** El **NSW CER Installer Portal** está sustituyendo la entrada directa al **AEMO DER
Register** **por tramos de código postal** (Ausgrid consigna 23-11-2026). Durante la transición
**coexisten dos canales obligatorios** según dónde esté la instalación (`T356`).

**El producto:** dado (código postal, fecha, tipo de equipo) → **a qué canal va esta anotación** y
**con qué plazo**. Dos piezas:
1. **Tabla de tramos** con fecha de obligatoriedad. ⚠️ **No está establecida** (`G48-4`): el
   entregable arranca con la tabla **declarada incompleta**, no con una inventada.
2. **Cortafuegos de plazo** — `comparable("calendar_day","business_day")` → **`False`**. Ausgrid
   dice **20 días**; AEMO FAQ y Essential Energy dicen **20 días HÁBILES**. Desde el 2-nov eso es
   **22-nov** o **30-nov**: **ocho días** sobre el mismo numeral (`T347`, eje 1). **Un sistema que
   los promedie incumple la mitad de las veces.**

**Por qué se vende:** el instalador no tiene cómo saberlo y la sanción es suya. Y la ventana se
cierra cuando acabe el despliegue: es trabajo **con fecha de caducidad conocida**, que es el mejor
argumento de urgencia que hay.

## Receta 200 — **APAC / Japón: el expediente de RESERVA y RETIRADA, que no es un producto de registro** *(nueva, pase 48 — APAC)*

**Por qué es distinta a las otras cuatro regiones.** Japón regula **el dinero y el residuo** de la
baja antes que su anotación (`T355`): reserva de desmantelamiento obligatoria desde **07-2022**
para FIT/FIP **≥ 10 kW**; plan de retirada **previo** propuesto para **≥ 50 t** de paneles **con
cláusula anti-fraccionamiento** (~1 año = un solo desecho); aviso **previo** a **OCCTO** para baja
de planta **≥ 100 MW**.

**El producto:** un **expediente de fin de vida** con tres comprobaciones independientes:
`¿reserva constituida (externa o plan interno aprobado)?`, `¿masa de paneles ≥ 50 t en ventana de
~1 año agregando retiradas de la misma planta?`, `¿capacidad ≥ 100 MW ⇒ aviso previo a OCCTO?`.
⚠️ **La tercera es PROSPECTIVA**: usa `due_date_signed(..., "prospectivo")`, que vence **antes**
del hecho (`T347`, eje 2).
🔴 **Todo secundario** y el estado de la ley de reciclaje es **contradictorio entre fuentes**
(promulgada en 2026 vs presentada a la Dieta): **no se publica cuál** (`G48-1`).

## Receta 201 — **LATAM / Brasil: el GUARDIÁN del estado `desativada`, que es un deber de PERMANENCIA y no de plazo** *(nueva, pase 48 — LATAM)*

**El deber, y tiene una forma que ninguna otra región comparte.** La **REN 1.000/2021 § 9º**
establece que *la condición de instalación desactivada debe constar en el catastro de la
distribuidora **hasta que haya reactivación** por un nuevo pedido de conexión*. ⇒ **No es «avisa en
N días»: es «este estado NO se borra».** El `pase 48` no encontró plazo (`unidad = none` en la
fixture, declarado, **no inventado**).

**El producto:** un **validador de permanencia** para la distribuidora — detecta filas donde el
estado `desativada` **desapareció sin un nuevo pedido de conexión**, que es exactamente la
operación que un CRUD ingenuo hace con un `DELETE`.
📌 **Y la convergencia que lo justifica, medida en dos continentes: Alemania MARCA como
`stillgelegt` y NO borra (el histórico se conserva); Brasil exige que el estado PERMANEZCA.
Dos instrumentos legales distintos, la misma regla de modelo de datos: el registro NUNCA borra,
TRANSICIONA.** Es la primera regla de ingeniería de este plano que vale en más de una región.

🔴 **Y el dato comercial incómodo: LATAM da CERO en este sub-plano.** `baixa de empreendimento` →
**0 hits** en GitHub. Tras dos pases suministrando (46 y 47), **la racha de LATAM se rompe aquí**
(`P10`). Lo que falta en Brasil **no es el dato: es el oficio encima**.

## Receta 202 — **North America: el RASTREADOR DE AVISOS por utility y por estado, porque no hay registro que sincronizar** *(nueva, pase 48 — North America)*

**El encuadre correcto, y es un cambio de producto.** No hay registro federal ni deber federal
(`T354`). Hay **obligaciones de aviso** repartidas entre estado y **contrato de interconexión**,
que no comparten plazo, ni dirección, ni destinatario:

| Jurisdicción | Plazo | Dirección | Destinatario |
|---|---|---|---|
| Luisiana | **30 días** tras último día de generación (+ desmantelar en 18 meses) | retrospectivo | departamento estatal |
| Maryland (borrador) | **30 días** | **prospectivo** | PSC + condado |
| RCMU (contrato) | **30 días** | **prospectivo** | la utility |
| California (borrador) | sin plazo leído | — | la utility; deber **del cliente** |

**El producto:** matriz `(estado × utility) → (plazo, unidad, dirección, hecho generador,
destinatario)`, con `sign_collision()` ejecutándose **sobre la matriz del cliente** como control de
calidad. **Las dos colisiones medidas son de signo y valen 60 días de horquilla** (`T347`).
🔴 **El argumento de venta no es velocidad: es legitimidad.** En el borrador de California la
**propia Comisión duda de su competencia** para exigir parte del reporte; y FERC acelera **altas**
de gran carga (órdenes § 206 del **18-06-2026**) sin tocar **bajas**, lo que **degrada el censo de
activos** sobre el que se decide la cola de conexión (`T357`).

## Receta 203 — **Global: el CORTAFUEGOS DE PLAZOS DE TRES EJES, que es la pieza reutilizable del pase** *(nueva, pase 48 — las cinco regiones)*

**Qué es.** La única pieza de este pase que vale en las cinco regiones sin cambios, ya ejecutable
en `compose/code/p48-registry-lateness/` (**`PASS=67 FAIL=0`**, exit `0`, offline):

| Eje | Función | Qué rechaza |
|---|---|---|
| **Magnitud** | `comparable()` | `20 calendar_day` vs `20 business_day` (**8 días**) |
| **Signo** | `due_date_signed()` | `30 días` antes vs después (**60 días**) |
| **Hecho generador** | `trigger_census()` | **11 plazos → 11 hechos distintos**: ni uno se repite |

📌 **Regla de cabecera para cualquier ingesta regulatoria de esta KB: parsea a
`(número, unidad, dirección, hecho_generador)` y niégate a comparar dos plazos que no coincidan en
los tres últimos.** Es la generalización de la trampa de `automotive` (0,3 m/s vs 0,3 m) al eje del
tiempo, **y el eje del signo es nuevo para la flota entera**.

## Receta 204 — **Global: el RESOLUTOR DE LICENCIA REUSE-AWARE, de 11 nombres a 12** *(nueva, pase 48 — las cinco regiones)*

**Qué cambia.** La sonda de 11 nombres del `pase 47` **devuelve «sin licencia» para un repo MIT de
238 ★** (`PyPSA/powerplantmatching`), porque su licencia vive en **`LICENSES/MIT.txt`** según la
especificación **REUSE** y el detector de GitHub mira la raíz (`T350`).

**La receta, en orden de coste:**
1. **Predecir desde el árbol, gratis:** `REUSE.toml` o `.reuse/dep5` presentes ⇒ **`spdx_id` no
   fiable**. Misma familia que `Cargo.toml ⇒ licencia doble` (`pase 47`) y
   `DESCRIPTION ⇒ campo no fiable` (`automotive pase 40`).
2. **Sonda de 12 nombres**, con `LICENSES/<SPDX>.txt` añadido.
3. **Nombrar el fichero** con `gh api search/code -f q='repo:… filename:LICENSE'`, que es lo que
   cazó el caso dual del `pase 47` — y aquí delata **207 sidecars `*.license`** en `assume`.
4. **Decidir por HASH, nunca por longitud:** los dos `LICENSES/MIT.txt` del pase miden **1.078 B
   exactos** con **hashes distintos** (`T351`).
5. **Separar «qué licencia es» de «qué puedo hacer»:** `vendorable()` saca AGPL/GPL/LGPL/SSPL/OSL/
   EUPL del entregable de cliente. **El ancla de este plano es AGPL-3.0 y por eso este arnés no
   vendoriza un solo byte suyo.**

**Por qué se vende:** es diligencia de licencias con **números propios y mecanismo nombrado**, no
una opinión. Y corrige a las dos narrativas enfrentadas de la flota a la vez: el campo **no** es
aleatoriamente malo ni fiable sin más — **es fiable salvo contra un conjunto enumerable de
convenciones** (acuerdo **7 de 8** en este pase).

## 🧭 Qué **no** proponer en este plano (medido en el pase 48)

1. 🔴 **No prometer «mantenemos tu registro al día» por integración.** La capa de escritura es
   **0** en Alemania y **0** en Australia por tres vías, con controles inventados a 0 (`T345`). No
   existe plataforma de sincronización registral **ni abierta ni comercial encontrada** — y ⚠️ **no
   está establecido cuál de las dos cosas es** (`G48-7`).
2. 🔴 **No prometer auditoría de plazo de la `Stilllegung`.** No hay fecha de inscripción; el único
   sucedáneo **caduca al primer cambio posterior** (`T344`, `Receta 198`).
3. 🔴 **No vender un sincronizador de registro en North America.** No hay registro: hay avisos
   contractuales por utility y estado (`T354`).
4. 🔴 **No tratar «20 días» como un plazo ni «30 días» como una dirección.** Ocho días en el eje de
   magnitud, **sesenta** en el de signo (`T347`).
5. 🔴 **No embarcar `open-MaStR` en un entregable.** **AGPL-3.0-or-later**, 34.520 B leídos por
   bytes. Herramienta interna, resultado entregable.
6. 🔴 **No citar `license.spdx_id` como diligencia hecha.** Falló **1 de 8** en este pase, y el
   fallo es **sistemático contra REUSE**, justo la convención de la investigación energética
   europea (`T350`).
7. 🔴 **No describir a Japón como un plano de registro.** Su deber es de **reserva financiera y
   residuo** (`T355`).
8. ⚠️ **No generalizar `T344` a «los registros europeos»**: está medido **sólo** en el MaStR
   (`G48-9`).

## 🧩 Las recetas de la puerta nº 22 — conservar el histórico y rectificar el asiento (añadido en el pase 49, 2026-12-13)

**Regla de arquitectura del plano, y sale de `T361`:** el registro oficial sabe
**que una fila cambió** y **nunca que estaba mal**. Por tanto **la traza de
corrección se construye del lado del estudio, nunca se espera del registro** —
y como no hay API de escritura en ninguna de las cinco jurisdicciones
(`T362`), **el entregable es siempre un expediente, no una integración.**

### Receta 205 — Auditor de calidad registral con dimensionamiento publicado (APAC, Australia primero)

**Por qué aquí primero:** es la única jurisdicción donde **el regulador publicó
la tasa de error de su propio registro** (`T364`), así que la propuesta se
dimensiona con el número del cliente y no con una estimación nuestra.

1. **Ingesta del padrón.** `github.com/alec-shirazi/aemo-derr-data-etl` da la
   forma del ETL del DER Register. 🔴 **Sin licencia (comprobado en 10 nombres):
   se LEE como referencia, no se embarca.** El ETL propio es trabajo del estudio.
2. **Modelo bitemporal.** `compose/code/p49-rectification-trail/` — clases
   `BitemporalRegistry` + `duty_class()`. AU sale `STANDING`, 20 días, **con
   SLA firmable** (`sellable_sla()` → `True`).
3. **Persistencia del histórico.** `github.com/imsweb/django-history-triggers`
   (**BSD-2-Clause**, `LICENSE` 1.315 B): el histórico lo escribe un **trigger
   de base de datos**, no el ORM, así que una escritura que se salte la
   aplicación **también queda registrada**. Es la propiedad que un auditor pide.
4. **Dimensionamiento.** `addressable_errors(n, 0.75, 0.85)` ⇒ **150-250 malos
   por 1.000**. Con el padrón del cliente, eso es la cifra de la propuesta.
5. **El reparto, que es el argumento comercial.** NER 3.7E pone el deber en el
   **NSP** y el dato lo produce el **instalador** (`T364`): **quien responde no
   controla la fuente.** El entregable es el puente de conciliación entre ambos.

**Por qué se vende:** empieza con un número del regulador y acaba en un SLA que
la clase del deber permite firmar.

### Receta 206 — Expediente de rectificación para Alemania, vendido como lo que es: una guardia, no un SLA

🔴 **La trampa de este plano, y hay que decirla en la primera reunión:** el
§ 10 MaStRV deja la responsabilidad en el actor de mercado y faculta a la
**BNetzA** a **ordenar** la comprobación; el § 13 da **un mes** a los operadores
de red **tras el requerimiento**. ⇒ `duty_class(...needs_regulator_order=True)`
→ **`ORDER_ACTIVATED`**, y `sellable_sla()` → **`False`**.

1. **Padrón y campos.** `github.com/OpenEnergyPlatform/open-MaStR` — el mapa de
   390 campos y el **único** lector de `DatumLetzteAktualisierung`.
   🔴 **AGPL-3.0-or-later, 34.519 B leídos: herramienta INTERNA. El resultado se
   entrega; el código no.**
2. **El parche, que ya es práctica del sector.**
   `github.com/rl-institut/apipe` y `.../digipipe` publican
   `bnetza_mastr_correction_region/` — **un dataset de corrección con nombre
   propio** (`repos/foundations.md`). 🔴 **Los dos AGPL**: confirman el método y
   no se vendorizan. **La corrección vive fuera del registro: todos corrigen su
   copia.**
3. **Delta.** `github.com/wattbewerb/wattbewerb-mastr-db` →
   `04_upsert_mastr_delta.py`, la única capa de delta del plano.
   🔴 **Sin licencia: patrón a reimplementar.**
4. **Traza propia.** El arnés `p49` + `github.com/jazzband/django-auditlog`
   (**MIT**, 1.087 B) o `github.com/pyeventsourcing/eventsourcing`
   (**BSD-3**, 1.511 B).
5. **Lo que se promete.** Una **guardia de conformidad**: detectar la divergencia
   y tener el expediente listo **el día en que llegue el requerimiento**, con el
   mes del § 13 ya cubierto. ⚠️ **No prometer «mantenemos tu registro al día»:
   la capa de escritura sigue siendo 0** (`pase 48`, `T345`).

### Receta 207 — Rectificación como servicio en Brasil, el único plazo firmable de las cinco

**Por qué Brasil y no EMEA:** la **REN ANEEL 1.000/2021** da `STANDING` con
**5 días hábiles** (10 con visita técnica) y, para MMGD, **envío de los cambios
del mes anterior hasta el día 10** (`T362`). **Es el plazo más nítido del plano
en las cinco jurisdicciones.**

1. **Norma como contexto recuperable.** `github.com/lmgentil/ede-legal-plugin`
   ya tiene `rag/chunks_REN1000/` — **el único artefacto LATAM sobre la norma
   exacta de este plano**. ⚠️ **`NOASSERTION` con `LICENSE` de 3.986 B sin
   familia reconocida (`G49-6`): usar como fuente de estructura, pedir permiso
   antes de embarcar.**
2. **Padrón y capacidad.** `github.com/vitorsarilio/geracao-solar-brasil`
   (**MIT**, 1.074 B) y `github.com/CaioNepomuceno2/gd-hosting-capacity`
   (**MIT**, 1.087 B) — **las dos piezas LATAM permisivas verificadas por
   bytes.**
3. **Reloj de plazos.** `p49` con `unit='business_day'` ⚠️ **y el cuarto eje de
   `T369`: `día 10 del mes siguiente` es ABSOLUTO, no «N días después».** Un
   parser relativo lo calcula mal **todos los meses**.
4. **Traza.** `github.com/frappe/frappe` (**MIT**, 1.117 B) como base del
   expediente. 🔴 **No ERPNext: es GPL-3** (`verticals/solutions.md`).

**Por qué se vende:** es el único sitio donde el entregable puede llevar
**penalización por incumplimiento de plazo**, porque el plazo existe y es un
numeral.

### Receta 208 — Buzón de corrección para EE. UU.: automatizar un correo y una fotografía

🥇 **El hallazgo que define esta receta:** el deber federal del **Form EIA-860**
existe, tiene multa diaria asociada y su canal de cumplimiento es
**`EIA-860@eia.gov`**; la corrección de datos de placa de años anteriores exige
**enviar una imagen de la placa de características** (`T362`).

1. **Detección.** Reconciliación del padrón propio contra el volcado EIA; el
   arnés `p49` marca `as_soon_as_practical` ⚠️ **como `SIN NUMERAL`, que debe
   PROPAGARSE y no normalizarse a 0** (`T369`), o el panel dirá «vencido hoy».
2. **Expediente por hallazgo.** Un paquete con el valor anterior, el corregido,
   la fecha de transacción y **la fotografía de la placa**. `BitemporalRegistry`
   conserva el valor erróneo: es lo que hace defendible la corrección.
3. **Cola de salida humana.** 🔴 **Se detiene aquí a propósito.** El envío lo
   hace una persona del cliente: el canal es correo electrónico a un regulador y
   **nada en este plano autoriza a automatizar la salida.**
4. ⚠️ **No citar el umbral del 5 %** como disparador del 860: confirmado para
   **EIA-800/814** y **no** para el 860 (`G49-3`). **Ni la multa exacta sin
   reverificarla** (`G49-4`).

### Receta 209 — Puente dominio↔mecanismo sobre la única base de doble licencia del plano

**El hueco medido:** ningún repo une el dominio registral con la bitemporalidad
(`repos/foundations.md`). **La única base permisiva del plano que ya tiene las
dos mitades empezadas es `github.com/hupe1980/mako`** (10 ★, servidor MCP +
traza de auditoría en `services/einsd/`, **empujada hoy**).

1. **Base.** `mako` — 🟢 **doble licencia `Apache-2.0` **O** `MIT`**, leída por
   bytes (`LICENSE-APACHE` 11.343 B + `LICENSE-MIT`). ⚠️ **El campo de la API
   dice sólo `Apache-2.0`: está INCOMPLETO, no mal** (`T366`). **Tomar la rama
   MIT y declararla en la ficha**, que es más permisiva de lo que el campo deja
   ver.
2. **Motor temporal.** `github.com/xtdb/xtdb` (3.114 ★) si se quiere
   bitemporalidad nativa. ⚠️ **`MPL-2.0`, 16.724 B: copyleft débil POR FICHERO.
   Aísla, pero NO es MIT/Apache/BSD y hay que decirlo en la ficha**, no
   descubrirlo en la due diligence.
3. **Alternativa permisiva pura.** `pyeventsourcing/eventsourcing` (**BSD-3**)
   o `imsweb/django-history-triggers` (**BSD-2**) si el cliente rechaza MPL.
4. **Conciliación de identidades.** `github.com/PyPSA/powerplantmatching`
   (**MIT** por `LICENSES/MIT.txt`, 1.077 B) — y ⚠️ **su campo `spdx_id` es
   `NULL` por ceguera REUSE** (`T350`): **no es un repo sin licencia.**
5. **Verificación obligatoria antes de embarcar cualquiera de los cinco:**
   sonda de **14 nombres**, **insensible a mayúsculas**, con la **rama por
   defecto resuelta por `git ls-remote --symref`** (`T366`).

## 🧭 Qué **no** proponer en este plano (medido en el pase 49)

1. 🔴 **No firmar un SLA de rectificación en Alemania.** El deber es
   `ORDER_ACTIVATED`: duerme hasta la orden de la BNetzA (`T362`, `G49-5`).
2. 🔴 **No prometer continuidad histórica en Países Bajos.** Un cambio de titular
   obliga a **dar de baja e inscribir de nuevo**: el registro **rompe la
   identidad a propósito** (`T363`).
3. 🔴 **No citar `T344` como «el patrón de los registros europeos».** Está
   medido **sólo** en el MaStR y Países Bajos es el contraejemplo (`T363`).
4. 🔴 **No derivar la tasa de error de un registro desde su propio volcado.** No
   hay campo que distinga corrección de actualización (`T361`). Sólo Australia
   la publica (`T364`).
5. 🔴 **No tratar «as soon as practical» como un plazo de 0 días** ni «día 10»
   como un plazo relativo (`T369`).
6. 🔴 **No embarcar `open-MaStR`, `apipe` ni `digipipe`: AGPL los tres**, leídos
   por bytes (34.519 / 34.522 / 34.522 B).
7. 🔴 **No embarcar `wattbewerb-mastr-db`, `bundesAPI/marktstammdaten-api`,
   `jamct/mastr-mcp` ni `aemo-derr-data-etl`: SIN LICENCIA de verdad**,
   comprobado en 10 nombres y re-medido tras un falso positivo propio (`T367`).
8. 🔴 **No citar `license.spdx_id` como diligencia hecha**, ni la sonda de 12
   nombres: falla por doble nombre, por minúsculas y por rama (`T366`).
9. ⚠️ **No automatizar la salida hacia un regulador.** En EE. UU. el canal es un
   correo a una persona (`Receta 208`).

---

## Recetas del pase 50 (2026-12-15) — la puerta nº 23: retención, supresión y custodia

### Regla de arquitectura nueva que este plano impone a todas las recetas

**La supresión registral no destruye: entrega.** (§ 9(5) MaStRV → Bundesarchiv,
§ 5 Abs. 3 S. 5 BArchG.) Por tanto **ninguna receta de este plano puede modelar
el borrado como un `DELETE`**:

```
[Asiento registral vivo]
        │  vence el plazo (3 / 24 / 6 meses, o NUNCA si § 9(3) aplica)
        ▼
[OFERTA DE ENTREGA al archivo]  ←── obligatoria, PREVIA, y es un ACTO
        │
        ├─ aceptada → [custodia del Bundesarchiv, permanente por ley]
        └─ rechazada → [supresión efectiva]
```

🔴 **Una receta que implemente `DELETE` directo es incorrecta en derecho alemán,
y el error es invisible en pruebas** porque el resultado observable (el dato ya
no está en el registro) es idéntico.

---

### Receta 210 — Apuntar `databunker` al registro: la intervención mínima de la puerta nº 23

**El problema, medido:** la capa de supresión existe, es MIT, tiene 1.501 ★ y
**cero de su código sabe qué es un contador**
(`repo:securitybunker/databunker "smart meter"` → **0**).

**Componentes, todos verificados en este pase:**

| Pieza | Repo | Licencia | Papel |
|---|---|---|---|
| Almacén con caducidad | [securitybunker/databunker](https://github.com/securitybunker/databunker) | **MIT** (1.078 B `e0a47de1312e`) | Guarda el sujeto, caduca, borra con traza |
| Texto del deber | [Gesetze-fuer-KI/bundesrecht](https://github.com/Gesetze-fuer-KI/bundesrecht) | 🆕 **no licenciable** (§ 5 UrhG) | **El § 9 MaStRV como DATO versionado** |
| Gate de procedencia | `compose/code/p50-provenance-gate/` | propio | Decide si el texto citado es CITABLE |
| Consulta al registro | [supernova1963/eedc-homeassistant](https://github.com/supernova1963/eedc-homeassistant) | **MIT** (1.070 B `d4885554b39c`) | Ya sabe leer el MaStR |

**Cableado:**

```
raw.githubusercontent.com/Gesetze-fuer-KI/bundesrecht/main/ma/mastrv.md
        │  (una descarga, versionada, SIN red en runtime)
        ▼
  p50-provenance-gate.MirrorGate        ← ¿quelle? ¿doknr? ¿stand == vigente?
        │  CITABLE
        ▼
  p50-provenance-gate.RetentionRegime   ← 3 relojes + 1 limbo abierto
        │  slo_months() == None  ⇒  NO prometer SLA
        ▼
  databunker  (retención por sujeto)    ← plazo POR LIMBO, no global
        │
        ▼
  hook de ENTREGA al archivo            ← obligatorio ANTES del borrado
```

🔧 **Lo que hay que escribir de verdad son dos cosas pequeñas:** el mapeo
`limbo → plazo` (cuatro filas) y el **hook de entrega**. Todo lo demás existe.
📌 **Semanas, no meses** — y es la intervención «más pequeña de valor más alto»
que el `pase 49` describió, ahora con las piezas nombradas.

⚠️ **Lo que esta receta NO puede prometer: un SLA.** `§ 9(3)` liga la
conservación a la *necesidad* de vigilancia y estadística, sin plazo. **Toda
propuesta que ponga un número de meses en el contrato para ese limbo está
inventando.**

---

### Receta 211 — Gate de citabilidad para cualquier material normativo

**Para quien reutilice esto fuera de energía.** El patrón vale para todo texto
oficial espejado en GitHub, no sólo el alemán.

```
1. localiza espejos        gh api -X GET search/code -f q='"<término de la norma>" "<nombre de la norma>"'
2. resuelve la rama        git ls-remote --symref https://github.com/<owner>/<repo> HEAD
3. trae el precepto        curl -s https://raw.githubusercontent.com/<owner>/<repo>/<rama>/<ruta>
4. NORMALIZA               quitar <!-- -->, desescapar \. , colapsar espacio
5. compara digests         ¿convergen?  -> detecta DIVERGENCIA, nada más
6. LEE EL SELLO            quelle / doknr / stand   -> esto es lo que decide
7. veredicto               CITABLE | STALE | UNDATED | NO_PROVENANCE
```

🔴 **El paso 5 NO autoriza a citar. El paso 6 sí.** Saltarse el 6 porque el 5
salió limpio es el error exacto que este pase estuvo a un párrafo de publicar:
cuatro espejos idénticos, uno de ellos **cinco años caducado**.

⇒ 📌 **Y la regla de reporte: un espejo `UNDATED` se reporta APARTE de los
caducados.** `bundestag/gesetze` está obsoleto y lo dice; `kmein/gesetze` no
tiene con qué decirlo. Mezclarlos en un cubo «dudosos» pierde justo la
distinción que importa.

Implementado y probado: `compose/code/p50-provenance-gate/` — **48 aserciones,
`exit 0`, sin red**, con el § 9 real de cuatro espejos como `fixtures/`.

---

### Receta 212 — Sonda de licencias de 14 nombres con TERCER estado

**Corrección obligatoria a las recetas de los pases 47-49.** La sonda devolvía
`con licencia` / `sin licencia` y metía en el segundo cubo dos cosas opuestas:

```python
def licence_state(repo, branch):
    hit = probe_14_names(repo, branch)          # case-insensitive
    if hit:
        return "con licencia", read_bytes(hit)
    if is_official_work(repo):                  # <-- EL PASO NUEVO
        return "no licenciable", "§ 5 UrhG / dominio público por ley"
    return "sin licencia", None
```

**`is_official_work` se decide por CONTENIDO, no por nombre de repo:** ley,
jurisprudencia, boletín oficial o norma publicada por un Estado. Señal barata y
medida en este pase: `"amtliche Werke"` ×2 en `bundestag/gesetze`, `UrhG` ×8 en
`Gesetze-fuer-KI/bundesrecht` — **los propios espejos lo explican**.

🥇 **Por qué importa en una propuesta: el error va en dirección PESIMISTA.** Sin
el tercer estado, la sonda hace descartar el corpus normativo íntegro de un país
como «sin licencia», cuando es **el material más libre del repositorio**.

⚠️ **Límite declarado:** `§ 5 UrhG` cubre el **texto de la ley**, no
necesariamente el **aparato del espejo** (estructura, `doknr`, scripts de build).
Dos de los cinco espejos sí traen `LICENSE` (1.211 B y 677 B), presumiblemente
para su propio aparato. **Contenido no leído: `G50-1`.**

---

### Receta 213 — Obtener metadatos de repo cuando `repos/{owner}/{repo}` da 403

**Modo de fallo nuevo de este pase** (`REPO_FUERA_DE_ALCANCE`, `T382`): el
endpoint de recurso está limitado al ámbito `gmilano/*`.

```bash
# ROTO en esta sesión para repos de terceros:
gh api repos/OWNER/NAME                       # -> HTTP 403

# FUNCIONA y devuelve los mismos campos:
gh api -X GET search/repositories -f q="repo:OWNER/NAME" -f per_page=1 \
  --jq '.items[] | "\(.stargazers_count)★ \(.license.spdx_id // "none") \(.pushed_at[0:10])"'
```

📌 **Esta KB declara en la cabecera de cuatro ficheros haber verificado `★`,
`license.spdx_id` y `pushed_at` «contra la GitHub REST API». Durante este pase
ese endpoint concreto estuvo cerrado y la verificación se hizo por el canal de
búsqueda.** Queda dicho para que nadie lea esas cabeceras como si el canal
fuese el mismo. 🔧 **Prueba los dos canales y declara cuál respondió.**

### Receta 214 — Gestor del ciclo de vida de la Eichfrist (EMEA primero, Alemania)

**El hueco que llena.** Ninguna de las cinco plataformas verificadas en
`verticals/solutions.md` gestiona *qué aparato vence cuándo*. SteVe factura,
Chargy verifica una sesión, evcc carga, OFBiz lleva el cliente — **nadie lleva el
calendario legal del parque.**

**Cableado, todo permisivo salvo donde se dice:**

1. **Inventario y contratos** → `apache/ofbiz-framework` (**Apache-2.0**, rama
   🔴 `trunk`). Entidades: punto de medida, aparato, lote, operador.
2. **Reloj legal** → tabla propia sembrada con **Anlage 7 MessEV** leída del
   espejo (`Gesetze-fuer-KI/bundesrecht@main`, `me/messev.md`): Nr. 6.1 = 16 a,
   6.2 = 12 a, 6.3 = 8 a, 6.4 = 4 a, 6.5 = 8 a, **6.7 (punto de recarga) = 8 a**,
   6.6 = *nicht befristet*.
3. **Reloj de registros** → `retention_binds_before_expiry()` de
   `compose/code/p51-metrology-gate/licence_gate.py`, que cruza el tope de
   **5 años** del **§ 31(2) Nr. 4 MessEG** con la Eichfrist del aparato y marca
   los casos en que **el tope vence antes que el plazo que documenta**
   (8 a ⇒ 3 años de ventana; 16 a ⇒ 11).
4. **Procedencia de la norma** → `MirrorGate` de
   `compose/code/p50-provenance-gate/`: **sólo se cita un espejo con `stand`,
   `quelle` y `doknr`**. El de este pase los trae; `kmein/gesetze` no.
5. **Alertas y expediente** → capa propia.

**Por qué el agente no decide.** El agente calcula vencimientos, arma el lote y
redacta el expediente; **la solicitud a la autoridad la firma el responsable del
operador.** Frontera idéntica a la del `pase 26`.

⚠️ **`G51-2`: la aritmética del punto 3 es lectura literal del texto, no dictamen
jurídico. Se entrega como punto de revisión con el abogado del cliente.**

---

### Receta 215 — Muestreo estadístico del § 35 MessEV para prolongar la Eichfrist de un lote (EMEA)

**El deber que es un cálculo.** El **§ 35 MessEV** permite **prolongar la
Eichfrist de un lote** de contadores *«nach anerkannten statistischen
Grundsätzen»*, con **tamaño y selección aleatoria de muestra**. Para un operador
con un parque grande y Eichfrist de 8 años, **la alternativa es sustituir el
parque**: el incentivo económico es inmediato y cuantificable.

**Cableado:**

1. **Formación del lote** → `apache/ofbiz-framework` (**Apache-2.0**) como
   maestro de aparatos; criterio de homogeneidad del lote por tipo de Anlage 7.
2. **Dimensionado y selección** → `scipy`/`numpy` (**BSD-3**) con semilla
   **registrada y publicada en el expediente**: la aleatoriedad tiene que ser
   auditable, no sólo real.
3. **Captura del resultado de ensayo** → `BSVKey/ocmf-kit` (**Apache-2.0**), que
   es el único del plano con **contador de firma simulado**, para probar el
   circuito completo antes de tocar un aparato real.
4. **Verificación de las lecturas firmadas** → `road-labs/ocmf-js` (**MIT**) o
   `ChargePi/ocmf-go` (**MIT leído por bytes**, el campo de la API dice `NONE`).
5. **Dictamen final de conformidad** → 🔴 **llamada a proceso separado** contra
   `SAFE-eV/transparenzsoftware` (**Apache-2.0 por referencia**). **No se
   embebe ni se forkea el criterio.**
6. **Expediente** → plantilla propia. 🔴 **Sin citar literalmente la
   especificación OCMF: es CC BY-ND 4.0** (`G51-1`).

🥇 **El valor defendible no es el modelo: es el EXPEDIENTE.** Un muestreo que la
autoridad acepta requiere trazabilidad de lote, semilla, criterio y decisión.
**Eso es lo que el cliente no quiere construir.**

---

### Receta 216 — Lectura del RTM brasileño y portabilidad del paquete europeo (LATAM, Brasil)

**Por qué ahora.** El **INMETRO** tiene abierta la **Consulta Pública nº 19**
(*Diário Oficial* del **2026-10-22**, ventana de 60 días) sobre el **RTM de
sistemas de recarga de VE que venden energía**. ⚠️ **Cierre citado el
2026-12-21 por fuente secundaria y NO confirmado en primaria** (`www.gov.br`
fuera de la política de red, `G51-5`): **lo primero del encargo es confirmar el
plazo en el portal del INMETRO.**

**Fase 1 — mientras la consulta sigue abierta (semanas, no meses):**

1. Lectura del RTM propuesto contra el parque instalado del cliente.
2. Cuantificación del impacto: cuántos equipos quedan fuera, con qué coste.
3. **Contribución formal a la consulta.** Es la única de las cuatro regiones
   donde el texto del deber **todavía se puede influir**.

**Fase 2 — cuando haya texto final:** el sustrato europeo **sí aplica**, porque
el RTM regula la misma magnitud (kWh vendido en punto de recarga) que la
**Anlage 7 Nr. 6.7** alemana:

- parsers **MIT/Apache** (`ocmf-js`, `ocmf-kit`, `ocmf-go`) para el registro;
- `apache/ofbiz-framework` (**Apache-2.0**) para parque y contrato;
- `openmeterio/openmeter` (**Apache-2.0**) para consumo facturable;
- y **la capa de medida legal, propia**, porque ninguna base la trae.

🔴 **Lo que NO se puede portar: el supuesto de que existe un verificador
público.** Brasil no ha decidido todavía si la prueba será un registro
verificable (modelo EMEA) o un certificado de laboratorio (modelo North America).
**La arquitectura del entregable depende de esa decisión y la decisión aún no
está tomada** — razón de más para estar en la consulta.

🥇 **Ancla abierta de la región, re-verificada hoy:**
`EquipoAnaliticaXM/API_XM` — **MIT** (1.071 B `b91dc1e718a0`, *XM S.A. E.S.P.*),
78 ★. **En LATAM el sustrato abierto lo publica la institución**, no la
comunidad: úsese como prueba de que el canal institucional existe y responde.
