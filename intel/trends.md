---
industry: energy
region: Global
updated: 2026-12-24
---

# 📡 Tendencias — energy

> Estado del sector al **2026-11-20**.

## T482 — **CANADÁ APARECE TRAS NUEVE AUSENCIAS, Y MÉXICO NO: LA RACHA SE ROMPE POR LA MITAD**

Durante nueve pases consecutivos esta KB registró *«Canadá y México ausentes de todas las
fuentes»* y lo publicó para que no se leyera como cobertura. **En el décimo, la mitad cae.**

**Ontario (OEB) aparece con DOS instrumentos**, y los dos son de verificación:

1. El proveedor **debe hacer un esfuerzo razonable de contactar al cliente una última vez al menos
   48 horas antes de la desconexión** — deber de contacto con reloj.
2. Los **guiones de llamada de verificación** (*Verification Call Script*, expediente
   `EB-2015-0268`) — el regulador **redacta literalmente el texto** con el que hay que verificar al
   cliente de un contrato minorista.

🥇 **El segundo es único en los cuarenta y dos planos: es el único caso en que un regulador
energético no describe el deber de verificar sino que ESCRIBE EL GUION.** La verificación deja de
ser un requisito y pasa a ser un **artefacto normativo ejecutable** — lo más cercano a
«cumplimiento como código» que esta KB ha encontrado en una norma.

🔴 **México sigue sin aparecer.** La CRE no devuelve ninguna obligación de verificación del dato de
contacto en las consultas corridas. 📌 **`69-L8`: la ausencia de «North America ≠ EE.UU.» no era
una ausencia regional, eran DOS ausencias distintas apiladas bajo una etiqueta.** Canadá estaba
ausente del *corpus consultado*; México sigue ausente de la *medición*. **Agregarlas nueve pases
costó nueve pases de no mirar a Ontario.**

## T481 — **TODA AFIRMACIÓN DE AUSENCIA DE ESTA FLOTA ES UN SUELO, Y AHORA ESTÁ PROBADO CON CONTROL NEGATIVO**

La deuda nº 1 de `automotive` y la nº 2 de `energy` eran la misma: **`search/repositories` indexa
la AUTODESCRIPCIÓN, no el contenido.** Este pase la liquida.

| Identificador | `search/repositories` | `search/code` | Veredicto |
|---|---|---|---|
| `IsBelted` | **0** | **629** | 🔴 `RECOVERED_BY_CODE` |
| `OccupancyStatus` | 2 | 18.496 | presente por nombre (ratio **9.248×**) |
| `Marktstammdatenregister` | 52 | 2.736 | presente por nombre (ratio **53×**) |
| `last_verified_at` | 22 | 266.752 | presente por nombre |
| `contact_verified_at` | 68 | 1.210 | presente por nombre |
| **`zzqq_identificador_inventado_69`** | **0** | **0** | 🟢 **control negativo: discrimina** |

**El umbral de falsación estaba escrito en la nominación: *«si aparece un solo
`RECOVERED_BY_CODE`, la fórmula de ausencia de la flota entera hay que reescribirla como
SUELO»*. Apareció.**

📌 **`69-L9`, y es la lección más transferible del pase:** todo *«no existe en abierto»* publicado
por las doce KBs que se midió con `search/repositories` midió **NOMBRES, NO PRESENCIA**. No hay que
borrar esas afirmaciones: hay que **reemitirlas como suelos**. Un suelo es información; un hecho
falso no.
🔑 **Y el control negativo es lo que convierte esto en medición:** sin él, «629 hits» sería
indistinguible de un canal que devuelve ruido para cualquier cosa.

## T480 — **EL REBOTE SÍ ESTÁ REGULADO, Y ES LA PREDICCIÓN DE LA QUE ESTE SOBRE ESTABA MÁS SEGURO**

`69-P8` afirmaba: *«el rebote no está regulado en ninguna región; habrá deber de notificar y
ningún deber de constatar la entrega»*. **Falsa, y en la región que el sobre daba por más
indiferente.**

| Jurisdicción | Qué obliga cuando el aviso NO llega |
|---|---|
| **Pensilvania** (propuesta, exp. `3487`) | *«esfuerzo de buena fe para contactar usando MÁS DE UNA MODALIDAD»* antes de cortar, si la factura o el aviso volvió como no entregable; y regulación separada que obliga a intentar contacto **en persona o por teléfono** al saber del fallo postal |
| **Colorado** (`4 CCR 723-4-4408`) | **Al menos un intento adicional** por teléfono o en persona **≥72 h** antes de un corte remoto; si falla, dejar aviso escrito o grabado del intento |
| **Oklahoma** (`OAC 165:65-11-13`) | Si el correo vuelve no entregable, **entregar el aviso en el domicilio** |
| **Wisconsin** (`PSC 185.37`) | Aviso **posterior** dejado en el domicilio 24–48 h antes del corte |
| **Maine** (`65-407 CMR 815`) | El aviso caduca a los 10 días hábiles: **hay que repetir el procedimiento** |

🥇 **La forma del deber es la inversa de la esperada: la no-entregabilidad no es un fallo
administrativo, es un DISPARADOR que crea una obligación nueva y más cara.**
📌 **`69-L10`: North America no verifica el dato por adelantado — verifica la ENTREGA, y sólo en el
momento en que importa.** Es una arquitectura distinta, no una ausencia: **verificación perezosa
disparada por el fallo**, frente a la **verificación proactiva por calendario** de APAC. Las dos
resuelven el mismo riesgo y **ninguna fuente de esta KB las había comparado**.

## T479 — **EL PORTADOR DEL DEBER CAMBIA DE SUJETO EN LAS CUATRO REGIONES, Y ES LA MAYOR DISPERSIÓN DE LOS CUARENTA Y DOS PLANOS**

| Región | Quién debe actuar | Qué se verifica | Cuándo |
|---|---|---|---|
| **APAC** (Australia) | 🥇 **el COMERCIALIZADOR** | los datos de registro del cliente de soporte vital | **por calendario** (anual, en borrador) |
| **LATAM** (Brasil) | 🔴 **el CLIENTE** | sus propios datos cadastrales | cuando cambian (reactivo) |
| **EMEA** (Reino Unido) | el **SUMINISTRADOR**, pero como titular de un REGISTRO | que el registro exista y comparta los *Minimum Details* | sin reloj |
| **North America** | el **SUMINISTRADOR** | **la ENTREGA**, no el dato | al fallar (`T480`) |

📌 **`69-L11`: en los cuarenta y un planos anteriores el obligado variaba entre dos o tres
sujetos; aquí son CUATRO sujetos y CUATRO relojes distintos, y uno de los sujetos es el
beneficiario del propio deber.** Brasil pone sobre el **cliente** la carga de mantener el canal por
el que el cliente debe ser protegido — **la única región que resuelve el deber trasladándolo a
quien iba a ser avisado.**

🥇🥇 **Y la distinción que ninguna de las cuatro escribe, que es la que importa:**
**verificar ENTREGABILIDAD no es verificar TITULARIDAD.** Un verificador confirma que una
dirección puede recibir; ninguna norma de las cuatro obliga a confirmar que **pertenece al
cliente**. Sobre el padrón que `68-L4` describió —direcciones aportadas por el agente que está
siendo desligado— la entregabilidad es exactamente la propiedad que **no** resuelve el riesgo.

## T478 — **UN QUINTO ESTADO DEL DEBER: PROMULGADO Y DORMIDO**

Esta flota registraba cuatro estados de un deber: **construido**, **ausente**, **pedagógico**
(`automotive/§664`) y **pre-instrumento** (`68-L7`, aguas abajo de una precondición inexistente).
**Australia añade el quinto.**

El AEMC cerró la determinación final de `RRC0064` («*Improving life support processes*») el
**25 de junio de 2026**, y la obligación **entra en vigor el 1 de diciembre de 2027**
(*Schedule 1*; el *Schedule 2* rigió desde la propia determinación). El cambio traslada al
**comercializador** la responsabilidad del alta y la baja del cliente de soporte vital.

📌 **`69-L12`: PROMULGADO Y DORMIDO no es ni «existe» ni «no existe».** El texto es final, no es
una propuesta, no se va a negociar — **y no obliga a nadie todavía.** Es el único de los cinco
estados que trae **fecha de caducidad de la ventana comercial**: hay **23 meses** para que el
obligado se prepare, y después deja de ser un proyecto de preparación para ser uno de remediación.

⚠️ **Y el estado se publica con su incertidumbre intacta, no limpio:** el **chequeo anual** de los
datos de registro está en el **borrador** de marzo de 2026 y **no se ha podido confirmar en el
texto final** (`#476`); una misma fuente fecha la determinación el **25 de junio** y el **29 de
octubre** de 2026 (`#475`); y la **fuente primaria (`aemc.gov.au`) no resuelve en esta sesión**,
así que el texto operativo **no se ha leído**. **Lo que está confirmado es el traslado de
responsabilidad y la fecha de entrada en vigor; la periodicidad NO.**

## T477 — **LA DIRECCIÓN DEL AVISO SE INVIERTE CON EL SUJETO, Y ES LA LEY MÁS TRANSFERIBLE DE LAS CUARENTA Y UNA PUERTAS**

Dos planos consecutivos, el mismo verbo, sujetos distintos, **direcciones opuestas**:

| | `pase 67` — cae el **COMERCIALIZADOR** | **`pase 68` — cae el CORREDOR** |
|---|---|---|
| Dirección del aviso | **HACIA ABAJO**, al cliente | 🔄 **HACIA ARRIBA**, al regulador |
| Regiones que lo escriben | **3 de 4** | **1 de 4** |
| Ejemplo | Nueva York: la distribuidora avisa a los clientes del ESCO | Delaware: el suministrador avisa **a la Comisión y al Public Advocate en 10 días hábiles** |
| Dónde muere | en el buzón del cliente | **en el expediente del regulador** |

🔑 **Y el mecanismo no es un descuido, es racional: la caída del corredor NO AMENAZA EL
SUMINISTRO.** El contrato de suministro es con el comercializador; el corredor sólo lo gestionó.
Nadie se queda sin luz, así que **ninguna región construye el canal de aviso**.

📌 **`68-L1` — LA REGLA: el deber de avisar al cliente aparece exactamente donde el intermediario
está SOBRE la vía de suministro, y falta exactamente donde está AL LADO.** Brasil es la
excepción que la confirma: allí el *agente representante* **no gestiona, REPRESENTA a la unidad
consumidora dentro de la cámara**, así que su desligamiento **sí corta el acceso al mercado** —
y es la única región de las cuatro que escribe el deber.

## T476 — **UN DEBER PUEDE FALTAR PORQUE FALTA SU PRECONDICIÓN, Y ESO ES UN CUARTO ESTADO**

El Reino Unido **no tiene registro de corredores de energía**. A noviembre de 2026 Ofgem **no
licencia, no autoriza y no supervisa** a los *third-party intermediaries*: **no hay registro, no
hay cualificación y no hay licencia que revocar.** El **Energy Independence Bill**, presentado en
el Parlamento el **4 de noviembre de 2026**, le daría los poderes; la revisión de mercado de TPI
cerró su *call for input* el **16 de julio de 2026** y el informe final se espera en **invierno
2026/27**; después vendría una transición de **12 a 18 meses**.

📌 **`68-L7` — EL CUARTO ESTADO.** Esta flota venía registrando tres: deber **construido**,
deber **ausente**, y (desde `automotive §664`) deber **pedagógico**. Éste es el cuarto:
**PRE-INSTRUMENTO** — el deber no está ausente, está **aguas abajo de una precondición que aún
no existe**. ⚠️ **No se puede medir el cumplimiento de una obligación de notificar la baja de un
registro que no se ha creado**, y tratarlo como «ausencia» confunde *todavía no* con *no*.

⚠️ **Conflicto de fuentes que se publica sin resolver:** varios blogs de corredores afirman que
el registro **ya es obligatorio** y que operar sin autorización de Ofgem **ya es ilegal**. Eso
**contradice** el estado oficial descrito por las demás fuentes. Ninguna fuente primaria de
`ofgem.gov.uk` pudo descargarse (ver `T472`).

## T475 — **EL TERCER ERROR REGIONAL SEGUIDO VA EN LA MISMA DIRECCIÓN, Y ESO YA NO ES RUIDO**

- `pase 66`: se predijo que ganaría otra región; **ganó LATAM**.
- `pase 67`: se predijo **APAC (India/RBI)**; **ganó LATAM** (Nueva York compartió titular).
- `pase 68`: se predijo **EMEA (Ofgem)**; **ganó LATAM**, y EMEA resultó **no tener ni registro**.

📌 **`68-L6`: esta KB apuesta sistemáticamente CONTRA Brasil en los planos de intermediación, y
lleva tres pases perdiendo.** El motivo medido: **ANEEL + CCEE son el único par regulador–cámara
del mundo que codifica la relación de REPRESENTACIÓN como objeto de mercado con padrón, plazos y
procedimiento de desligamiento.** 🔑 **Para la flota: en cualquier plano cuyo sujeto sea un
intermediario, LATAM es el prior, no la sorpresa.**

## T474 — **LA CONSECUENCIA DE LA BAJA SE ENRUTA AL DESPACHO, NO AL CLIENTE (APAC)**

En India, cuando la CERC inhabilita o revoca una licencia de comercialización, las
*Trading Licence Regulations* y las *Power Market Regulations 2021* mandan que **el NLDC / RLDC /
SLDC** tome las medidas que correspondan sobre **programación y despacho** de las transacciones
del licenciatario; y que la Comisión pueda ordenar a la bolsa **inhabilitar o revocar la
membresía** del miembro tras oírlo. Hay suspensión **automática** a los **15 días** del impago de
tasas. **Nada obliga al licenciatario a avisar a sus clientes.**

🔑 **El aviso existe, es inmediato y va al SISTEMA OPERATIVO del mercado.** 📌 La asimetría del
plano en su forma más limpia: **se protege la integridad del despacho, no la posición del
cliente.** ⚠️ Un orden de la CERC de 2017 (Pet. 200/MP/2017) registra la posición de que la
Comisión **no tiene** poder de suspender licencias, mientras la Reg. 14C **sí** lo prevé: **se
publica el conflicto, no se resuelve.**

## T473 — **CUARTO CERO CONSECUTIVO DE OFERTA, Y EL PRIMERO CON EL INSTRUMENTO REBAJADO**

0 artefactos on-function por cuarto pase seguido. **La novedad no es el cero: es que al medirlo
se rompió la regla con la que el `pase 67` certificaba ausencias.** `search/code` devuelve **0**
sobre repos **vivos** que `search/repositories` **sí** encuentra (`desligamento_agente` 1/0,
`intermediary_withdrawal` 5/0). ⇒ **`68-L2`: los dos canales son independientes; el cero doble es
un suelo, no un censo.** Tasa de recuperación auditable de este plano: **3 de 7 = 42,9 %**,
frente al **72,7 %** del `pase 67` ⇒ **`68-L5`: la tasa es propia del plano.**

## T472 — **LA DENEGACIÓN DE FUENTE PRIMARIA LLEGA A CINCO HOSTS Y SIGUE SIENDO INDEPENDIENTE DEL CANAL**

Probados en este pase por **los dos canales**: `aer.gov.au`, `gov.br`, `www2.aneel.gov.br`,
🆕 `ccee.org.br` y 🆕 `ofgem.gov.uk`. **`curl` devuelve `000` con
`connect_rejected, HTTP 403 (this session's network settings don't allow this host)`; `WebFetch`
devuelve `ENOTFOUND`.** 🔑 **El canal NOMBRA la causa, así que la flota puede dejar de
inferirla: el remedio es la lista de permitidos de la sesión, y reintentar es gasto.**

🔴 **Coste concreto y declarado de este pase:** el texto de la **REN ANEEL 1.011/2022** —la norma
que contiene el único instrumento del plano— **se cita por fuentes secundarias, no por su
gaceta.** Los artículos y plazos (5 días + 5 días) **están sin verificar contra el original**.
`G66-1` sigue **incobrable por esta sesión**, 14º pase.

## T471 — **EL DEBER DE AVISAR AL CLIENTE EXISTE, Y ESTÁ ESCRITO UNA CAPA POR ENCIMA DE DONDE ESTA KB LO BUSCABA**

Tres de las cuatro regiones obligan a avisar al cliente de que su vendedor dejó de serlo:
Nueva York (la **distribuidora** notifica la revocación del ESCO), Reino Unido (el **SoLR**
designado informa a los clientes del proveedor quebrado) y Australia (**25 días hábiles** por
el *RoLR plan*). 🔑 **Pero en las tres el sujeto que cae es el COMERCIALIZADOR, no el AGENTE.**
Para el agente —el intermediario que vende en nombre de un principal— **ninguna de las cuatro
regiones escribe el aviso.** El cliente está protegido cuando quiebra quien le vende y
desprotegido cuando se da de baja quien se lo vendió.

## T470 — **INVERSIÓN DE PERSPECTIVA: UNA CLASE NUEVA, QUE NO ES AUSENCIA NI HOMONIMIA**

`SUPPLIER_OF_LAST_RESORT` es un valor del enum de **canal de venta** de la API Kraken (Octopus
Energy), vecino de `PRICE_COMPARISON` y `TELESALES`. El hecho regulado **está** en el esquema,
bajo el encuadre del **actor contrario**: lo que el regulador escribe como protección debida al
cliente, el código lo archiva como **cómo se captó al cliente**. Sin campo de aviso, sin fecha,
sin referencia al proveedor anterior. 📌 **Tercer estado del censo de oferta: ni construido ni
ausente — PRESENTE BAJO OTRO DUEÑO DEL PUNTO DE VISTA.**

## T469 — **`search/code` RECUPERA EL 72,7 % DE LOS CEROS, Y ESO REESCRIBE 66 PASES DE ESTA KB**

De **11** tokens que `search/repositories` devolvió en `0`, **8** tenían presencia real en
ficheros. Control negativo limpio (`0`/`0`). 🔴 **Todo «no existe en abierto» publicado por
esta KB se midió con el canal que indexa la AUTODESCRIPCIÓN y no el CONTENIDO.** `G1153-4`,
la deuda que `automotive` llamó «la más barata y la más cara de la flota», queda **CERRADA**.

## T468 — **LA REGLA DE LOS DOS CANALES: RARO RECUPERA, COMÚN DESTRUYE**

`supplier_of_last_resort` → repos 0, code **14** (útil). `agent energy supplier` → repos 10,
code **378.880** (inservible, 10 de 10 filas ruido). Ratio **37.888×**. 🔑 **El discriminante
es el conteo, no la intuición: por encima de ~1.000 filas nadie las audita y el número deja de
ser evidencia.**

## T467 — **EL AVISO ESTÁ DECIDIDO Y NO ESTÁ ENVIADO, Y LO DICE EL PROPIO AUTOR**

`gridex-ops-platform` calcula a quién informar (`inform: 'producer' | 'user'`), con qué urgencia
(`as_soon_as_possible`), con qué borrador (`draft`, 4.000 car.) y para qué día (`dueOn`), y su
cabecera declara: «**Ingenting skickas härifrån**» — nada se envía desde aquí. **El hueco de
producto mejor delimitado de las 40 puertas, y su implementación no tiene licencia ni estrellas.**

## T466 — **LA URGENCIA CONTRA EL PLAZO: DOS REGIONES CODIFICAN EL MISMO DEBER EN UNIDADES INCONMENSURABLES**

Australia lo escribe en **días hábiles** (25 por el *RoLR plan*; 15 para el contacto del nuevo
comercializador, FAQ de julio de 2026). Suecia lo escribe como **estado cualitativo**
(`urgency: 'as_soon_as_possible'`). 📌 **No se pueden sumar ni comparar: una se audita con un
calendario y la otra con un criterio.** Replica el eje que `automotive` abrió en su `§671`
—deberes sobre partes inconmensurables— ahora sobre **unidades**, no sobre partes.

## T465 — **EL SUCESOR NO ES UN AGENTE: LA CARTERA NO SE MUEVE DE LADO, CAE HACIA ABAJO**

*Default service*, SoLR, RoLR y *sistahandsleverantör* devuelven al cliente **al suministro
regulado**, no a otro agente. 🔑 **Quien diseñe producto no está construyendo un mercado
secundario de carteras: está construyendo una VÍA DE CAÍDA**, y eso cambia el comprador, el
SLA y el modelo de datos.

## T464 — **EL NOTIFICADOR ES LA RED, PORQUE ES EL ÚNICO QUE SOBREVIVE AL AGENTE**

En Nueva York la obligación de avisar recae en la **distribuidora**, no en el comercializador
revocado ni en la Comisión. Es el único actor que sabe qué clientes había en la cartera **y**
sigue existiendo cuando el agente desaparece. **La plataforma de este deber es, por tanto, el
sistema de la red, no el CRM del vendedor.**

## T463 — **EL NOMBRE DEL FICHERO DE LICENCIA NO ES EL CASO: ES LA EXTENSIÓN**

`openremote/openremote` (AGPL-3.0, 172.958 B) y `fork-ha-octopus-spain` (MIT, 1.066 B) sólo
entregan su concesión en **`LICENSE.txt`**. **2 de 7 ficheros leídos este pase.** `65-L3`
prescribió variar mayúsculas y ortografía; **no basta: hay que recorrer la extensión.**

## T462 — **TRES CEROS CONSECUTIVOS CON TRES CAUSAS DISTINTAS NO SON UN CERO CONFIRMADO**

Pases 65 (cero **de sonda**), 66 (cero **de oferta**) y 67 (cero **de capa**). 📌 **Si la cifra
se repite y la causa cambia, lo medido no es la oferta sino la distancia entre el deber y el
vocabulario con que se busca.** Colapsar los tres habría borrado los dos primeros hallazgos.

## T461 — **EL DEBER DE VERIFICAR SE TRASLADA AL CLIENTE Y LA SUPERFICIE PARA VERIFICAR NO SE CONSTRUYE**

Dos reguladores de energía, en dos continentes, le dicen al consumidor que compruebe al
agente contra una lista: **ZESA/ZERA** (compre sólo a proveedores CSPMS aprobados) y la
**PUC de Pensilvania** (pida identificación, denuncie al 1-800-692-7380). **En ninguno de los
dos casos se halló padrón consultable.** El deber, tal y como está escrito, **no se puede
cumplir**. Es el hueco de producto mejor definido de las 39 puertas.

## T460 — **EL SEXTO MECANISMO DE RUIDO: PORTADOR POR CONVENCIÓN DE FICHERO (`AGENTS.md`)**

`1.468.416` ficheros `AGENTS.md` en GitHub, y **2 de las 4 plataformas sectoriales medidas lo
han adoptado**. En `apache/fineract`, `agent` da 21 coincidencias y la cabeza es `AGENTS.md`
y `.claude/skills/`. **Test separador frente a la captura de ecosistema (`pase 54`): allí los
rivales descienden de UN proyecto; aquí son repos sin relación que comparten un NOMBRE DE
FICHERO, y el portador está DENTRO del repositorio objetivo.** Crece monótonamente y es
invisible a la sonda de repositorio.

## T459 — **«KNOW YOUR AGENT» FUE RE-ACUÑADO POR LA INDUSTRIA DE LA IA, Y EL SENTIDO NUEVO CRECE**

KYA es el término del supervisor nigeriano. En GitHub, `"know your agent"` = **102** repos y
la cabeza entera es **identidad y atestación de agentes autónomos de IA**. **No es polisemia
ni colisión de siglas: es re-acuñación de un término regulatorio con las mismas tres palabras
y el mismo sentido literal** (`66-L2`).

## T458 — **LA COLISIÓN CONTENÍA LA PIEZA: PKI LLEVA TREINTA AÑOS RESOLVIENDO ESTE DEBER**

`revocation list` se clasificó como ruido (devuelve X.509). **Pero el instrumento de North
America es una credencial física, y lo que una credencial necesita para darse de baja es
precisamente una lista de revocación.** Primera vez en 39 puertas que el sentido INTRUSO
aporta el componente en vez de estorbarlo (`66-L6`). Regla: **antes de descartar una colisión,
preguntar si el dominio intruso resolvió el MISMO problema abstracto.**

## T457 — **EL HUECO NO ES EL ESTADO, ES LA PROYECCIÓN DEL ESTADO**

`apache/fineract`: `staff` 378, `isActive` 307, `suspend` 23, `m_staff` 28. **La máquina de
estados de alta/baja/suspensión está completa, madura y bajo Apache-2.0.** Lo que falta es un
endpoint que la PUBLIQUE y un campo con FECHA de inactivación. **El deber no pide una máquina
nueva: pide exponer la escrita** (`66-L4`). Y el sujeto está desplazado: modela `staff`
(empleado), no el agente tercero regulado.

## T456 — **LA TASA DE DISCREPANCIA API↔FICHERO MIDE EL INSTRUMENTO TANTO COMO EL CORPUS**

13 ficheros de licencia leídos byte a byte. **Tras reparar la escalera: 13 de 13 concuerdan
con la API (0 %).** **Antes de repararla: 3 de 13 discrepaban (23 %)** — y las tres
discrepancias eran defectos MÍOS, no de los repositorios. 📌 **La flota viene publicando esa
tasa como propiedad de los repositorios (`automotive` 21,4 %, `energy` 6,9 %); una parte
indeterminada es propiedad de la ESCALERA. No es una tasa del corpus mientras la escalera no
esté probada sobre todas las familias presentes en la muestra.**

## T455 — **UNA ESCALERA DE LICENCIAS MIS-DECLARA TODA FAMILIA A LA QUE LE FALTE EL PELDAÑO, Y FALLA EN SILENCIO**

La nominación nº 4 del `pase 65` lo dijo del dominio público (sin peldaño de renuncia, CC0 se
declara «sin concesión»). **Este pase lo reproduce con MPL-2.0**: sin peldaño de Mozilla,
`openMF/web-app` y `mifos-x-field-officer-app` dieron `grant=0`, **indistinguible de «no hay
licencia»**. 📌 **Generalización: el fallo es SILENCIOSO porque 0 significa dos cosas. La
escalera debe enumerar familias y devolver `UNKNOWN-FAMILY`, nunca un 0 desnudo.**

## T454 — **EL ORDEN DE LOS PELDAÑOS ES UNA PROPIEDAD DE CORRECCIÓN, PORQUE LAS LICENCIAS SE NOMBRAN UNAS A OTRAS**

`openMF/web-app` se declaró **GPL** teniendo por primera línea *«Mozilla Public License
Version 2.0»*: el texto íntegro de la MPL **cita a la GPL** en su cláusula de licencia
secundaria, y una escalera de último-match-gana la sobrescribe. **El mismo repositorio, con
su notice corto (4.886 B), se declaraba MPL correctamente.** 📌 **Misma licencia, dos formas
de fichero, dos veredictos. Primer-match-gana y lo más específico primero.**

## T453 — **VARIAR EL CASO NO BASTA: HAY QUE VARIAR LA ORTOGRAFÍA**

`65-L3` mandó variar MAYÚSCULAS/minúsculas. **`openMF/mifos-x-field-officer-app` tiene el
fichero en `LICENCE` — grafía británica.** `LICENSE`, `LICENSE.md`, `LICENSE.txt`, `license`,
`license.txt` y `COPYING`: **404 las seis.** 📌 **El peldaño del caso se amplía a peldaño de
ORTOGRAFÍA (`LICENCE`/`LICENSE`), y el de la ASF (`APACHE_LICENSETEXT.md`) ya está dentro.**

## T452 — **LA FRECUENCIA DEL PADRÓN: UNA REGIÓN DE CUATRO LA FIJA, Y NO ES LA QUE ESCRIBE EL REGULADOR ENERGÉTICO**

| Región | ¿Frecuencia de actualización? | Instrumento |
|---|---|---|
| **APAC (India)** | 🟢 **SÍ, y es la más rica**: inactivo a los **60 días** sin login ni transacción; alta, inactivación, reactivación y baja **con fecha** y en **«near real-time»** | Directrices RBI de **2026-12-15**, vigor **2027-04-01**; *BC registry Portal* |
| **EMEA (Nigeria)** | 🔴 No: «*an updated list*», **sin plazo**. La única cadencia es por EVENTO y sobre la UBICACIÓN («*whenever relocation is approved*»), con 30 días de aviso | CBN, guías de banca de agentes § 10.2 |
| **LATAM (Brasil)** | ⚠️ **SIN ESTABLECER** — contenido mínimo tasado, periodicidad no leída (`G66-1`, canal caído) | ANEEL REN 1174/2026, inciso VI |
| **North America** | 🔴 No hay padrón, luego no hay frecuencia | 52 Pa. Code cap. 111 |

🔑 **La asimetría del `pase 64` y `65` se reproduce por TERCERA vez y ahora en el eje del
TIEMPO: la única región donde escribe el regulador ENERGÉTICO (LATAM) tasa el CONTENIDO y
calla la CADENCIA; la de instrumento puramente bancario (APAC) tasa la CADENCIA al segundo.**
📌 **Tres puertas, mismo sentido: el regulador energético especifica QUÉ se publica; el
bancario especifica CUÁNDO. Son dos mitades del mismo deber y ninguna región tiene las dos.**

## T451 — **LA NOMINACIÓN HEREDADA AFIRMABA UN HUECO QUE NO EXISTE, Y SE MIDIÓ ANTES DE USARLA**

La nominación nº 1 del `pase 64` sostenía que «**ninguna de las cuatro** obliga al principal
a publicar una lista consultable» por el cliente. **Son dos de cuatro, y una de ellas la
escribe el regulador ENERGÉTICO.** Nigeria: *«Principals **shall** publish an updated list of
all their Agents on their websites»* (§ 10.2, titulado literalmente *PUBLICATION OF LIST OF
AGENTS AND LOCATIONS*). Brasil: *«divulgação da relação dos agentes de comercialização
autorizados»* con contenido mínimo tasado (REN nº 1174 de 27/10/2026).

📌 **Tercera vez en la historia de esta KB que una nominación propia se hereda como
hipótesis y cae: `pase 61` (hueco inexistente una capa más abajo), `pase 62` (nominación
medida y sobrevive), y ahora `pase 65` (hueco inexistente, al revés).** Lo que sostiene el
método no es que la nominación acierte, es que **se mide antes de citarse como hecho**.

## T450 — **EL MISMO DEBER TIENE TRES ARQUITECTURAS, Y LA ELECCIÓN DECIDE QUIÉN ES EL CLIENTE DE LA INTERVENCIÓN**

No hay una forma del deber, hay tres, y son incompatibles:

1. **Publica el PRINCIPAL, en su propia web** — Nigeria, CBN § 10.2, más exhibición en cada
   sucursal de los agentes de su localidad.
2. **Publica la DISTRIBUIDORA, con contenido mínimo tasado** — Brasil, ANEEL REN 1174/2026:
   contacto; clasificación; nº de consumidores.
3. **Publica el REGULADOR, dentro de su propia herramienta de comparación** — Portugal, cuyo
   comparador gratuito muestra «*an updated list of all registered aggregators*».

🔑 **Para Globant no es un matiz: en (1) el comprador es cada principal, en (2) la
distribuidora, y en (3) el regulador. El mismo producto tiene tres compradores distintos
según la región, y ninguno de los tres es el mismo actor.**

## T449 — **EL DEBER VINCULANTE NO PRODUJO EL ARTEFACTO; EL POTESTATIVO SÍ**

Nigeria **ordena** publicar (`shall`) y el regulador ni siquiera publica un padrón
descargable propio (revisión de oct. 2026: sin lista descargable de super-agentes en la web
del CBN). India sólo **permite** publicar (`may be placed on the bank's website`) y **Bank of
Baroda construyó el buscador igualmente**, con `BC Agent ID`, sucursal de enlace y distrito.
📌 **`65-L6`: lo que predice el artefacto no es la fuerza del deber, sino si el obligado ya
tiene un CANAL DE CARA AL CLIENTE donde encaje.** Contrapunto de `64-L10`: allí decidía si el
obligado escribe software; aquí **los dos lo escriben**, y decidió el canal.

## T448 — **CUANDO EL OBJETO DEL PLANO SE LLAMA COMO LA TECNOLOGÍA DEL CATÁLOGO, LA SONDA POR NOMBRE NO DEGRADA: SE ANULA**

Siete sondas, `0` aciertos on-function, y **seis de las diez colisiones del censo comparten
una sola causa**: «agente» nombra a la vez al sujeto regulado y al artefacto que esta KB
cataloga. `agent directory` devuelve en cabeza el convenio de carpeta `.agents/`
(**355.779 ★**); `agent banking` devuelve asistentes LLM.
🔑 **`65-L2`: la única sonda que discrimina es el VERBO del deber (`publicar`, `divulgar`,
`shall publish`) o el nombre del INSTRUMENTO (`REN 1174`, `§ 10.2`), nunca el sustantivo del
sujeto.** Es `64-L6` llevada al límite: allí el solape era parcial y medible, aquí es total.

## T447 — **UNA COLISIÓN DE DOS TOKENS DEL MISMO PLANO NO SUMA: MULTIPLICA**

`branch locator` falla dos veces en el mismo resultado: `branch` (sucursal → rama de `git`) y
`agent` (agente regulado → agente de código). `SuperMarioYL/bisectrun` se describe como
«*git-bisect for coding agents — locate the first divergent span*». 📌 **No hay reformulación
del par que lo esquive, porque las dos palabras están tomadas por el mismo vecindario.**

## T446 — **`LIMITED` DERROTA LA ADJUDICACIÓN POR NOMBRE EN LAS DOS DIRECCIONES, Y EL CUERPO CANÓNICO DE LA MIT NO SE NOMBRA A SÍ MISMO**

Medido sobre ficheros leídos byte a byte:

| Fichero | `grep -c MIT` | `grep -cw MIT` | concesión | Verdad |
|---|---|---|---|---|
| `bjorn2404/jQuery-Store-Locator-Plugin` | 1 | **0** | **1** | **ES MIT** |
| `diegonerii/Dados-Abertos-...` | 1 | **0** | **1** | **ES MIT** |
| control negativo plantado | 1 | **1** | **0** | **NO es MIT** |
| `OlimpiadaAI` (`education`, `pase 109`) | 4 | 0 | 0 | CC BY-NC-SA |

En las dos primeras, **el único acierto de `MIT` está dentro de `LIMITED`** (`LI-MIT-ED`), y
el cuerpo canónico de la licencia MIT **no contiene «MIT» como palabra en ninguna parte**.
🔑 **`65-L4`: `-w` es NECESARIO pero NO SUFICIENTE — elimina el falso positivo sin aportar un
verdadero positivo, porque el token que busca no está en el instrumento.** El control
negativo lo remata: tiene `MIT` **como palabra** y no concede nada.
✅ **`G1147-3` (deuda de `education`) queda CERRADA en forma más fuerte que la que la dejó:
no es que el nombre deba buscarse con `-w`; es que EL NOMBRE NO SIRVE, y la frase de
concesión es el único ancla.**

## T445 — **OCTAVO ESTADO DE LICENCIA: UN INSTRUMENTO COMPLETO Y VÁLIDO QUE NO CONCEDE NADA PORQUE RENUNCIA**

`open-energy-transition/Awesome-Electrical-Grid-Mapping` (174 ★, 7.048 B, `sha256
a2010f343487`): concesión `0`, Apache `0`, MIT con frontera `0`, **`waive|public domain` `8`**.
Es el CC0 1.0 Universal íntegro. **Mi escalera lo declaró «SIN CONCESIÓN», veredicto
equivocado, hasta que se le añadió el peldaño de RENUNCIA.**
📌 **CC0 no concede: renuncia — y eso es permisivo, no restrictivo.** Distinto del séptimo
estado de `education` (un `LICENSE` íntegro que es un VERSO y no concede nada): allí el
fichero no concedía porque no decía nada jurídico; **aquí no concede porque YA HA RENUNCIADO.**

## T444 — **UNA ENUMERACIÓN DE RUTAS PUEDE AGOTAR POR MAYÚSCULAS, Y EL REMEDIO PRESCRITO FALLA POR LA MISMA CAUSA**

`LICENSE`, `LICENSE.md`, `LICENSE.txt`, `COPYING`: **404 las cuatro** en un repo de 486 ★ que
la API declara MIT. El fichero es **`license.txt`, en minúsculas**, y
`raw.githubusercontent.com` distingue el caso. 🥇 **`64-L3` manda leer el README cuando el
glob agote, «porque NOMBRA la ruta» — pero aquí el README TAMBIÉN daba 404, por estar también
en minúsculas (`readme.md`, 200, 39.703 B).**
🔑 **`65-L3`: el remedio heredado habría fallado por exactamente la misma causa que el defecto
que venía a reparar. El orden correcto es (1) variar el CASO, (2) README, (3) manifiesto.**

## T443 — **EL PADRÓN EXISTE COMO DEBER EN DOS REGIONES Y COMO SOFTWARE ABIERTO EN NINGUNA**

`0` repos publican un directorio de agentes REGULADOS consultable por el cliente con licencia
permisiva y `≥1 ★`. Lo que sí abunda es el **localizador genérico**:
`bjorn2404/jQuery-Store-Locator-Plugin` (486 ★, MIT), `googlearchive/js-store-locator`
(373 ★, Apache-2.0, **archivado**), `mapbox/store-locator-*`, y ocho repos `branch-locator`
**todos con `≤1 ★` y sin licencia**. 📌 **La pieza que falta no es el mapa: es el ESQUEMA del
padrón. Y Brasil ya lo ha tasado —contacto, clasificación, nº de consumidores—, así que es la
única región donde se puede escribir el modelo de datos antes de tener el dato.**

## T442 — **NORTH AMERICA RESUELVE ESTE DEBER SIN LISTA: LO RESUELVE CON UNA CREDENCIAL EN LA PUERTA**

52 Pa. Code cap. 111 no obliga a publicar lista alguna. § 111.9 obliga al agente a **exhibir
la credencial** emitida por el proveedor en la venta puerta a puerta, al proveedor a **avisar
al Bureau of Consumer Services** no más tarde de la mañana del día en que empieza la
actividad, y a hacer verificación de antecedentes penales (incluido el registro de la Megan's
Law) antes de contratar — esto último procede de un proyecto normativo de 2011 y **no se ha
confirmado contra el texto final**. Horario acotado (9:00–19:00 del 1 oct al 31 mar).
🔑 **Es la misma inversión que `pase 64` midió en el plano de la PRUEBA: la región donde
escribe el regulador energético resuelve con el objeto MENOS comprobable por máquina —una
credencial física que sólo ve quien está delante— mientras las de instrumento bancario
escriben una lista consultable.** Segunda reproducción consecutiva de esa asimetría.

## T441 — **UN PASE PUEDE VOLVER AMBIGUA, RETROACTIVAMENTE, LA PROSA CORRECTA DE LOS PASES ANTERIORES**

`C23` dispara **8 veces sobre el corpus histórico**. Las ocho son líneas que escriben
`liveness`, token de registro ambiguo, en contexto de medida y sin calificarlo — y las ocho **eran correctas
cuando se escribieron**, porque hasta este pase `liveness` tenía un solo registro en esta
casa. **Las volvió ambiguas este pase, al introducir el segundo.**

📌 **`64-L11`: una deuda de control puede CREARLA el pase que escribe el control, sin que
nadie cometiera un error.** Paga la nominación nº 12 del `pase 63` por el lado contrario:
aquélla decía «corre el control nuevo contra el texto que acabas de escribir, no sólo
contra el corpus histórico»; ésta añade que **el texto nuevo puede DESCALIFICAR el corpus
histórico**, y que entonces lo que hay que publicar no es una corrección sino **la fecha
desde la cual el token tiene dos sentidos**.


## T440 — **EL RIESGO DE COLISIÓN DE REGISTRO NO ES UNIFORME: CRECE CUANDO EL DOMINIO DEL PLANO SE SOLAPA CON EL METALENGUAJE DEL INSTRUMENTO**

Cinco instancias de la especie **en un solo pase**, frente a dos en toda la historia
previa de esta KB (`matriz`, `float`):

| # | Token | Registro de esta casa | Registro del plano |
|---|---|---|---|
| `#413` | `liveness` | «el nombre resuelve por `ls-remote`» (41 líneas) | prueba de vida biométrica |
| `#414` | `licen[cs]e` | la concesión del artefacto | **permiso de conducir** (lo que el artefacto lee) |
| `#415` | `badge` / `insignia` | distintivo de shields.io en un README | **la insignia de identificación de North America** |
| `#408` | `agent` | el nombre del fichero `agents/top.md` | agente bancario / agente de IA |
| `#407` | `attestation` | — | atestación(suministro) / atestación(TPM) / atestación(IA) |

📌 **`64-L6`: no es mala suerte. Un plano de IDENTIDAD Y PRUEBA habla, por fuerza, el
mismo idioma con el que un instrumento describe cómo prueba sus propias afirmaciones.**
Las dos instancias peores (`licen[cs]e` y `badge`) **no afectan al corpus: afectan a la
SONDA y a la FILA que la sonda escribe.** ⇒ Antes de abrir un plano, medir qué parte de su
vocabulario es también vocabulario del método. Es el control `C23`.

## T439 — **EL ÚNICO TOKEN DEL PLANO CON IMPLEMENTACIÓN PROPIA ES UN IDENTIFICADOR NACIONAL, Y TIENE UN SOLO REPOSITORIO DE UNA ESTRELLA**

De los identificadores de los cuatro instrumentos —insignia, BVN/NIN, fila de registro
IBA, certificado AUDI— **sólo el BVN nigeriano tiene código abierto propio**:
`fsi-sandbox/bvn-verifier-client-app-js`, **MIT** (1.085 B · `578eeb969030`), **1★**,
`refs=2`. 📌 **La proporción del plano: un deber escrito en cuatro continentes y un cliente
de verificación de 1★.**

## T438 — **UN GREMIO PUEDE ESTAR REGULADO HASTA EL DÍA DE INACTIVIDAD Y NO TENER UN SOLO REPOSITORIO**

El *business correspondent* indio tiene, desde el **15 dic 2026**, un régimen de dos
formatos (BC-BO y BC-BT), una definición legal de sub-agente (*persona física contratada
por un BC jurídico y autorizada por el banco*), un umbral de inactividad de **60 días
consecutivos sin login ni transacción**, un **portal de registro del gremio (IBA)** y una
**diligencia debida obligatoria antes de reactivar**.

`business correspondent in:name,description` → **9 repositorios**, los cuatro de cabeza
con **0★ y sin licencia**, todos cuadros de mando de estudiantes. **0 / 4 on-function.**

📌 **`64-L5`: el nombre de gremio sólo sirve como token de búsqueda cuando el gremio
escribe código.** La ley de la nominación nº 11 del `pase 63` («buscar el nombre de gremio
junto a la función») se sostiene en 10 de 11 consultas de este pase **y ésta es su
excepción, con causa nombrada.**

## T437 — **EL INSTRUMENTO MÁS AUTOMATIZABLE DE LOS CUATRO ES TAMBIÉN EL MÁS ANTIGUO, Y NADIE LO HA IMPLEMENTADO EN ABIERTO**

La Circular 3/2025 de Banxico pide **certificados vigentes** del personal del corresponsal
registrados en AUDI. Es un requisito de PKI, declarativo, verificable por máquina y con
plazo fijo (**10 días hábiles**). **Oferta abierta medida que lo implemente: CERO.**
`AUDI`, `corresponsal bancario` y `Circular 3/2025` no devuelven artefacto alguno.

📌 **Confirma `51-L1` de `automotive` desde el lado contrario y la generaliza:** allí la
oferta seguía al **formato de cable publicado** y no a la severidad del deber. Aquí el
deber es **el más mecanizable de los cuatro** y la oferta sigue siendo cero, porque **lo
que falta no es el formato: es que el obligado sea un desarrollador.** El obligado de
Banxico es un banco que rellena un formulario, no un equipo que publica un SDK.
⇒ **`64-L10`: la mecanizabilidad del deber NO predice la oferta abierta. Lo que la
predice es si el obligado escribe software como parte de su oficio.**

## T436 — **LAS CUATRO REGIONES EXIGEN LA MISMA PRUEBA SOBRE CUATRO OBJETOS DISTINTOS, Y EL ÚNICO QUE ESCRIBE UN REGULADOR ENERGÉTICO ES EL MENOS COMPROBABLE POR MÁQUINA**

El deber de probar que el sub-agente existe y es quien dice ser se cumple, en las cuatro
regiones, **presentando cosas de naturaleza incompatible**:

| Región | Objeto de la prueba | Instrumento | Quién la comprueba |
|---|---|---|---|
| **North America** | 🪪 **UNA INSIGNIA FÍSICA EN EL CUERPO**, con fotografía y nombre completo | 52 Pa. Code § 111.9; COMAR 20.59.10.06 (gas); **COMAR 20.62.05.19 (solar comunitaria)**; guía de la NY PSC | 🔴 **El cliente, en la puerta de su casa** |
| **EMEA** | 🔢 **UN IDENTIFICADOR NACIONAL + UNA COMPROBACIÓN NEGATIVA** (BVN y NIN; BVN no señalada; sin préstamo moroso 12 meses; sin felonía) | Guías CBN de 2025 para la operación de banca de agentes; exclusividad desde **1 abr 2026** | El principal, por *Know Your Agent* |
| **APAC** | 🗂️ **UNA FILA EN UN REGISTRO CENTRAL** + autorización del banco | Directrices RBI de BC, **emitidas el 15 dic 2026**, vigentes **1 abr 2027**; portal **IBA BC registry**; portal **CISBI** | El banco, y el registro del gremio |
| **LATAM** | 🔐 **UN PADRÓN DE PERSONAL CON CERTIFICADOS VIGENTES, PRESENTADO POR ADELANTADO** | **Circular 3/2025 de Banxico**, sistema **AUDI**: nombres, claves, RFC, firmas autógrafas y **certificados vigentes**, con **≥ 10 días hábiles** de antelación | El banco central, antes del hecho |

🥇🥇🥇 **La relación es INVERSA y es el hallazgo del pase: la única región donde escribe el
regulador ENERGÉTICO (North America, derecho de marketing minorista de electricidad y gas)
exige el objeto MENOS comprobable por máquina —un trozo de plástico mirado por un
particular—, mientras la región cuyo instrumento es puramente bancario (LATAM) exige el
MÁS comprobable: certificados criptográficos vigentes, depositados diez días antes.**

📌 Es el `T435` del `pase 63` subido un escalón: allí las cuatro regiones usaban **cuatro
verbos** sobre el mismo objeto; aquí usan **el mismo verbo sobre cuatro objetos**. ⇒ Un
`AgentCredential` con campo `photo` es correcto en Pensilvania e **inútil** en México,
donde lo que se presenta es una cadena de certificación; y un `x509` vigente es la prueba
en México e **irrelevante** en la puerta de una casa de Pittsburgh.

## T435 — **LAS CUATRO REGIONES ESCRIBEN SOBRE EL MISMO OBJETO CON CUATRO VERBOS DISTINTOS, Y NINGUNA ESCRIBE UN NÚMERO**

**Puerta nº 36, pase 63.** El `T430` midió **a quién obliga** el deber; el `T431`,
**quién lo escribe**; el `T432`, **de qué depende que exista**. Éste mide **QUÉ HACE CON
ÉL CADA REGIÓN** — y es la primera de las 36 puertas en que **las cuatro regiones tienen
instrumento y ninguna queda vacía**.

⚠️ **`source_completeness: degraded` (M8 / AP-4).** `www.moneyweb.co.za` fue **rehusado
por la política de red** (`ENOTFOUND`, sin reintento). Las cláusulas de abajo se leen
**a través de extractos de resultados de búsqueda y de análisis secundario, NO del
documento primario**. **No se parafrasea nada de memoria.** Es *deber documentado por
extracto*, no *texto primario leído*.

| Región | VERBO | Quién lo escribe | Instrumento | ¿Hay aritmética? | Deliverable |
|---|---|---|---|---|---|
| **EMEA** (Nigeria) | 🥇 **CONSTITUIR el árbol** | **EL BANCO CENTRAL (CBN)** | *Guidelines for the Operations of Agent Banking*, 6 oct 2025, **en vigor 1 abr 2026** | 🔴 **No sobre el reparto.** Sí sobre la FORMA: súper-agente con **≥50 agentes** por zonas geopolíticas; agente **exclusivo de UN principal y UN súper-agente**; súper-agente **prohibido** de operar como agente; un súper-agente puede servir a varios principales | **Árbol con invariantes de forma, profundidad 1** |
| **EMEA** (Sudáfrica) | ⚠️ **ENCARGAR que se escriba el deber** | 🥇 **EL REGULADOR ENERGÉTICO**, por mandato de política | *Revised Electricity Pricing Policy*, **Gazette 55257, Notice 7852, 28 ago 2026**, **Posición de Política 45** | ⚠️ **Todavía no**: NERSA tiene **12 meses** para fijar un marco estandarizado de comisiones de *vending* que *«defina las tarifas de servicio y las estructuras de comisión admisibles»* | **Tope de tasa configurable, sin valor aún** |
| **APAC** (India) | 🥇 **ORDENAR QUE EL REPARTO SE REVISE** | **EL BANCO CENTRAL (RBI)** | Circulares **RBI/2026-27/332** y **/333**, dic 2026, **en vigor 1 abr 2027** | ⚠️ **Nombrado, no numerado**: un comité permanente con representación de los BC revisará periódicamente *«the sharing of remuneration between BCs and their sub-agents»*; la parte fija la fija el **IBA** contra referencia externa y la variable responde a **satisfacción del cliente, NO a volumen de transacción** | **Reparto versionado y auditable, sin fórmula fija** |
| **LATAM** (México; Rep. Dominicana) | **NOMBRAR al intermediario** | **EL SUPERVISOR BANCARIO (CNBV; SB)** | **Administrador de corresponsales** por *contrato de comisión mercantil*; en Rep. Dominicana existe un ***Reglamento de Subagente Bancario*** (Res. JM 230209-03) | 🔴 **Ninguna**: el reparto queda al contrato mercantil. **La responsabilidad de contratar a los corresponsales finales sigue siendo DEL BANCO** | **Registro de mandato, no libro de comisión** |
| **North America** (EE. UU., estados) | 🔴 **APLANAR el árbol y ABOLIR la comisión** | 🥇 **EL REGULADOR ENERGÉTICO ESTATAL** | **52 Pa. Code Cap. 111** (vigente); Delaware tít. 26 §3001 (vigente); Illinois 2026 e **NY S.3143** (pendientes); Maine **L.D. 508** y Maryland **HB 974** (pendientes) | 🟢 **Sí, y es un CERO**: Pensilvania define «agente» como *«an employee, a representative, an independent contractor or a vendor»* — **todos son el agente del proveedor**; NY S.3143 prohibiría *«pay a commission or other incentive-based compensation … for residential service»* | **Perfil de profundidad 0 con comisión apagada** |

### 🥇🥇🥇 Las dos mitades se encuentran exactamente

**Ningún regulador de las cuatro regiones escribe la ARITMÉTICA del reparto.** Y en el
código, `[0-9]+ (level|tier|nivel)` vale **0 en 19 de 19 READMEs** y **4 de los 5
artefactos que nombran la FORMA no tienen licencia**.

🥇 **Nadie escribe la aritmética en la ley y nadie la licencia en el código.** No es
casualidad: **la ley regula a la PERSONA (quién puede ser súper-agente, de quién depende,
a quién responde) y el código modela el ÁRBOL (anchura y profundidad).** Son objetos
distintos, y por eso **16 de 19 artefactos pueden no llevar ninguna marca de región y
aun así ser correctos**: el árbol es universal, la contraparte es local.

### 📌 El contraste con el `pase 62`, que es el que da la regla

| | `pase 62` (puerta nº 35) | `pase 63` (puerta nº 36) |
|---|---|---|
| Qué varía entre regiones | **El SIGNIFICADO**: «cuenta del proveedor» nombra la cuenta del COMERCIO en Lagos y la del CLIENTE en Indiana | **Un NÚMERO**: profundidad 0 en Pensilvania, 1 en Nigeria y en la India, tasa topada en Sudáfrica |
| ¿Sirve un solo modelo? | 🔴 **No.** Un `MerchantAccount` con campo `balance` es inaplicable en Indiana | 🟢 **Sí.** `Matrix(anchura, profundidad)` expresa las cuatro |

🥇 **La regla, por fin enunciable: cuando el regulador varía un NÚMERO, un modelo
parametrizado sirve a todas las jurisdicciones; cuando varía un SIGNIFICADO, ningún
modelo único sirve a ninguna. Antes de diseñar, preguntar cuál de las dos cosas varía.**

## T434 — **EL ACRÓNIMO DEL SECTOR DE OFERTA COLISIONA CON EL ACRÓNIMO DE LA INDUSTRIA QUE ESTA KB ESTUDIA**

**Puerta nº 36, pase 63.** `MLM` significa *multi-level marketing* en la cuenca de oferta
de este plano y ***masked language model*** en el campo del que trata cada pata genérica
del encargo. Es el **decimotercer modo de fallo del canal** de esta casa, y el peor
posible para una KB de IA.

| Consulta | `total_count` | Filas on-function en los 10-12 primeros |
|---|---|---|
| `mlm commission engine in:name,description` | **5** | 🥇 **5 de 5 — el 100 %** |
| `tiered commission in:name,description` | 137 | 4 de 12 |
| `downline in:name,description` | 117 | 9 de 10, **pero la cabecera no** |
| `multi-level commission in:name,description,readme` | **1.983** | 🔴 **0 de 12** |
| `cascade commission in:name,description,readme` | **5.283** | 🔴 **0 de 10** |
| `mlm in:name,description license:mit` | **888** | 🔴 **0 de 10** — `MLModelCamera` 388★, `mlm-pytorch` 182★, `mlmorph` 69★ |

🥇🥇 **La consulta que devuelve 5 resultados acierta el 100 %; la que devuelve 5.283
acierta el 0 %. El token que discrimina es el ACRÓNIMO DE GREMIO, no la descripción
funcional en inglés llano** — pero **sólo cuando va CONJUNTO con la palabra de función**:
`mlm` a secas devuelve modelos de lenguaje enmascarado.

📌 **Regla: si la función tiene nombre de gremio, buscar el nombre de gremio junto a la
función. Una descripción funcional en inglés corriente es INBUSCABLE, y un acrónimo
desnudo pertenece a quien más publique con él.**

## T433 — **EL CENTRO DE GRAVEDAD REGULATORIO DEL REPARTO ESTÁ EN 2027, NO EN 2026**

**Puerta nº 36, pase 63.** Fechas, tal como las dan las fuentes alcanzables:

| Instrumento | Fecha | Estado al 18 dic 2026 |
|---|---|---|
| CBN Nigeria, *Agent Banking Guidelines* | firmadas **6 oct 2025**, en vigor **1 abr 2026** | 🟢 **En vigor.** ⚠️ No se halló reporte de implementación, enmienda ni ejecución posterior a oct 2025 (`G63-4`) |
| Sudáfrica, *Revised Electricity Pricing Policy* | gazetada **28 ago 2026** | ⚠️ **BORRADOR.** NERSA aún no publica el marco de *vending* |
| RBI India, circulares 332 / 333 | **dic 2026** | ⚠️ **En vigor el 1 abr 2027** |
| NY S.3143 · Illinois 2026 · Maine L.D. 508 · Maryland HB 974 | 2026 | ⚠️ **Pendientes, ninguno confirmado como promulgado** |

🔴 **CONFLICTO PUBLICADO, NO RESUELTO (`G63-2`): el plazo de comentarios del borrador
sudafricano.** Una fuente lo cierra el **20 sep 2026**; otra dice que un aviso posterior
lo extendió al **28 oct 2026**. **Ambas fechas ya pasaron y no se estableció si la
política fue finalizada.** No se promedia y no se elige.

🥇 **Consecuencia comercial: la única obligación EN VIGOR del plano es la que NO regula
el reparto (Nigeria). Las dos que sí lo tocan — Sudáfrica y la India — vencen DESPUÉS de
este pase. Un compromiso que arranque hoy construye contra un deber futuro, y por eso la
parametrización no es elegancia: es la única forma de no reescribir en abril.**

## T432 — **LA CUENTA DEL COMERCIO ES FUNCIÓN DEL RAÍL DE PAGO, NO DEL SECTOR NI DE LA REGIÓN** — y por eso el deber aparece y desaparece por región sin que ningún regulador energético lo escriba

**Puerta nº 35, pase 62.** El `T430` midió **a quién obliga** el deber; el `T431`, **quién
lo escribe**. Éste mide **de qué depende que exista**, y la respuesta no es jurídica:
es de INFRAESTRUCTURA DE PAGO.

⚠️ **`source_completeness: degraded` (M8 / AP-4).** El host `gov.br` fue **rehusado por
la política de red** (`ENOTFOUND`, sin reintento) y `cbn.gov.ng` no se abrió. Las
cláusulas de abajo se leen **a través de extractos de resultados de búsqueda y de
análisis jurídico secundario, NO del documento primario**. **No se parafrasea nada de
memoria.** Lo que sigue es *deber documentado por extracto*, no *texto primario leído*.

### Las tres fuentes independientes que convergen

1. **La plataforma** ([`EnAccess/micropowermanager`](https://github.com/EnAccess/micropowermanager),
   **MIT**, 1.076 B, **sin reserva leída**): *«A payment the customer makes from their own
   phone … goes straight to the company. The agent never holds that money, so it does not
   add to their balance.»*
2. **El regulador energético de APAC**: la **CEA de India** eliminó el **prepago
   obligatorio** para contadores inteligentes en la reforma de **1 de abril de 2026**,
   dejándolo como función opcional; y **Kerala (KSERC)** aprobó facturación prepago para
   consumidores públicos con **recarga por monedero en la app de KSEBL** — raíl digital,
   sin agente.
3. **Los reguladores de PAGOS**, que regulan el raíl y no la energía (abajo).

🥇🥇🥇 **Donde el cliente paga desde su propio teléfono no hay comercio redentor que
modelar. El deber no se debilita: se EXTINGUE junto con la contraparte.**

| Región | ¿Existe deber de llevar al comercio una cuenta con saldo propio? | **QUIÉN LO ESCRIBE** | Instrumento | ¿Hay algoritmo? | Deliverable de software |
|---|---|---|---|---|---|
| **EMEA** (Nigeria; Sudáfrica) | 🟢🟢 **Sí, el más mecánico y EN VIGOR** | 🥇 **EL BANCO CENTRAL (CBN)** — ningún regulador energético | *Guidelines for the Operations of Agent Banking* (6 oct 2025), **en vigor 1 abr 2026** | 🟢 **Sí**: tope diario acumulado de **₦1,2 M por agente**; operaciones por **cuentas o monederos DEDICADOS del principal**; exclusividad a un principal | **Libro de float con techo que BLOQUEA la operación** |
| **LATAM** (Trinidad y Tobago; Colombia, Brasil) | ⚠️ **Sí, pero en BORRADOR** | 🥇 **EL BANCO CENTRAL** | Borrador de *Payment Systems and Services (E-Money) Regulations*, **marzo 2026** | 🟢 **Sí**: capital = **mayor de 500.000 $ o 3 % del e-float**; **conciliación DIARIA** del fideicomiso contra el e-float | **Conciliador diario fideicomiso↔float** |
| **APAC** (Filipinas; India) | ⚠️ **Borrador en pagos; y el sector energético ELIMINA la figura** | **EL BANCO CENTRAL (BSP)** / la **CEA** en sentido contrario | Enmiendas propuestas del BSP; **CEA, reforma de 1 abr 2026** | ⚠️ **Parcial**: activos líquidos no gravados = saldo de dinero electrónico, **≥50 % en fideicomiso** | 🔴 **Ninguno para el sector: el raíl va a la app** |
| **North America** (EE. UU., LIHEAP) | ⚠️ **Deber de CONCILIAR y DEVOLVER, no de mantener saldo** | **LA AGENCIA DE BIENESTAR**, en contrato bilateral | Acuerdos de proveedor estatales de LIHEAP | 🟢 **Sí, con plazos**: conciliación en **30 días** al cambiar de proveedor; saldo acreedor devuelto en **30 días**; Indiana exige MOA previa y **todos los proveedores conciliados antes del 1 jun 2026** | **Conciliador de crédito del cliente, NO libro de float** |

### 🥇 La asimetría que decide el producto

**En EMEA la cuenta es del COMERCIO y vive en los libros del principal. En Norteamérica
la cuenta es del CLIENTE y vive en los libros de la ELÉCTRICA; el proveedor sólo tiene el
deber de conciliarla y devolver el remanente.** 📌 **El mismo sustantivo —«cuenta del
proveedor»— nombra dos objetos incompatibles, y un `MerchantAccount` con campo `balance`
es correcto en Lagos e inaplicable en Indiana.** Es la tercera vez en tres puertas que
esta casa encuentra **un verbo o un sustantivo único con dos objetos regionales
incompatibles** (`pase 60`: reemitir; `pase 61`: impedir el doble cobro; ahora: la cuenta).

### 🔴 Donde el regulador energético SÍ se acerca, regula el PRECIO y no la CUENTA

Sudáfrica: **Eskom vende sólo a través de *Vending Agents* externos**, que deben concurrir
a un **RFP**; y la **política revisada de precios de la electricidad, publicada a consulta
el 28 de agosto de 2026**, encarga a **NERSA estandarizar las tarifas de vending
prepago en 12 meses**. 📌 **El único regulador energético de las cuatro regiones que toca
al comercio redentor le fija la TARIFA, no la CUENTA. `P4` acierta: CERO de cuatro
regiones impone el deber de cuenta por derecho energético.**

## T431 — **QUIÉN ESCRIBE EL DEBER**: el único deber vinculante y mecánico de impedir el doble cobro no lo escribe ningún regulador energético, sino una AGENCIA DE BIENESTAR en un CONTRATO BILATERAL — y por eso es el único con algoritmo

**Puerta nº 34, pase 61.** El `T430` midió **a quién obliga** el deber de reemitir. Esta
puerta mide **quién lo escribe**, y resulta ser la variable que decide si existe un
algoritmo que implementar o sólo un riesgo que litigar.

⚠️ **`source_completeness: degraded` (M8 / AP-4).** Los hosts `pa.gov` y
`liheapch.acf.hhs.gov` fueron **rehusados por la política de red** (`ENOTFOUND`, sin
reintento). Las cláusulas de abajo se leen **a través de extractos de resultados de
búsqueda, NO del documento obtenido**. **No se parafrasea nada de memoria** y la
confianza baja en consecuencia: lo que sigue es *deber documentado por extracto*, no
*texto primario leído*.

| Región | ¿Existe deber de impedir / corregir el doble cobro? | **QUIÉN LO ESCRIBE** | Instrumento | ¿Hay algoritmo? | Deliverable de software |
|---|---|---|---|---|---|
| **North America** (EE. UU., Pensilvania) | 🟢 **Sí, el único vinculante y mecánico** | 🥇🥇 **LA AGENCIA DE BIENESTAR (DHS), en un CONTRATO BILATERAL de proveedor** — ningún regulador energético | *Vendor Agreement* de LIHEAP + guía federal de la ACF | 🟢🟢 **Sí, completo y numerado** (ver abajo) | **Libro de recobro que NETEA contra el siguiente pago** |
| **EMEA** (Reino Unido) | ⚠️ **No publicado como deber** | 🔴 **NADIE lo escribe: se LITIGA** entre obligado y canal | Demanda ante el **CAT** bajo s.47A de la Competition Act 1998 | 🔴 **No**: hay cuantía, no hay procedimiento | **Conciliación a tres bandas, sin norma que la especifique** |
| **APAC** (Corea del Sur) | ⚠️ **Sólo donde hay comercio; y el hogar puede elegir que no lo haya** | **LA RED DE PAGOS** (가맹점 de la 국민행복카드) | Tarjeta de vale electrónico integrada | ⚠️ **No establecido** (`G61-4`) | 🔴 **Ninguno para el sector** |
| **LATAM** (Brasil) | 🔴 **Estructuralmente INAPLICABLE** | ⚠️ **Nadie, porque no hay a quién** | **No hay instrumento**: la Tarifa Social es una banda tarifaria | 🔴 n/a | 🔴 **Ninguno: no existe el comercio redentor** |

### 🥇🥇🥇 El hallazgo: la única región con algoritmo es aquélla en que el deber NO es energético

Pensilvania publica el procedimiento completo, y es directamente implementable:

1. **El disparador está enumerado**, y el doble cobro es uno de la lista: *«The vendor
   receives a duplicate payment»*, junto a *«The vendor is deactivated…»* y *«LIHEAP Cash
   grants received in error»*.
2. **El reloj arranca en el DESCUBRIMIENTO, no en el pago**: refundir *«within 30 days
   from the date of discovery»*.
3. **El acto lleva formulario**: *«A LIHEAP Refund Form (HSEA 37) must accompany
   payment»*.
4. **El escalado está numerado**: *«DHS will send the vendor up to three dunning letters
   requesting payment of the funds»*.
5. **Y el remedio final es NETEO, no cobro**: los importes impagados se *«deducted from
   the vendor's next payment(s) until the funds are repaid»* — el *expedited recoupment*
   reduce el siguiente pago en lugar de exigir un cheque.
6. **El beneficiario está blindado**: *«LIHEAP recipients cannot be billed for services
   or late payment fees as a result of a vendor's failure to comply»*.
7. **Y la guía federal de la ACF añade el paso previo que ninguna otra región tiene**:
   separar primero los pagos de crisis de los duplicados verdaderos; *«If a true
   duplicate payment has been made, the partnering agency shall request a refund from the
   utility or bulk fuel supplier»*.

📌 **Siete pasos, un formulario, dos relojes y una exclusión. Es el deber más
implementable de las 34 puertas, y lo escribe un departamento de servicios sociales en
un contrato que el proveedor firma voluntariamente.** 🥇 **La deuda nº 1 de `automotive`
decía «pregunta a QUIÉN obliga antes de cuán fuerte es». Esta puerta añade el escalón
siguiente: pregunta QUIÉN LO ESCRIBE. Un regulador escribe principios; un CONTRATO
escribe procedimientos, porque tiene que ser ejecutable entre dos partes.**

### 🥇🥇🥇 Y el Reino Unido demuestra la inversión: la concentración que te lleva a juicio es la misma que suprime el doble cobro

El único litigio cuantificado en libras entre un proveedor energético británico y el
canal de vales **no trata del doble cobro**: es una demanda de **abuso de posición
dominante**. Utilita Energy demandó a PayPoint ante el **Competition Appeal Tribunal**
bajo la s.47A de la Competition Act 1998, alegando dominancia en el *«OTC Pre-payment
Market»* y atacando restricciones de no competencia ligadas al desarrollo de su propia
app *«My Utilita»*; reclamó **≈ £46,12 M** con interés compuesto (**≈ £41,97 M** por el
abuso exclusionario). **Se zanjó el 13 de mayo de 2025 por £14,2 M**, contabilizados por
PayPoint como **deducción excepcional de ingresos y provisión**, junto a un nuevo
contrato de 5 años de servicios OTC de prepago. Una demanda paralela de **Global-365**
(presentada el 18 de julio de 2023) fue ordenada ver conjuntamente; las dos juntas
pedían **más de £200 M**.

🥇 **El resultado estructural, y es contraintuitivo: el doble cobro entre dos canales
exige DOS canales. Con un canal dominante en el mostrador, el riesgo de que el original
se canjee en un sitio y el sustituto en otro está suprimido POR LA MISMA
CONCENTRACIÓN que genera la demanda antimonopolio.** 📌 **Resolver el problema de
competencia CREA el problema de conciliación. Cualquier *roadmap* que proponga abrir el
canal de canje británico a varios operadores está proponiendo, sin decirlo, construir
antes el libro mayor anti-doble-canje — y ése es el argumento comercial más fuerte que
esta puerta produce.**

### 🥇🥇 Corea: el deber desaparece porque el hogar puede elegir que no haya comercio

El vale energético coreano se paga con la **국민행복카드** en **가맹점** (comercios
adheridos) para **등유, LPG y 연탄** — pero para **electricidad** el hogar elige entre
**요금차감** (descuento directo en factura) y la tarjeta.

📌 **Donde el beneficio se entrega como descuento en factura NO HAY COMERCIO REDENTOR, y
el deber se queda sin sujeto.** 🥇 **Es la misma conclusión que Brasil alcanza por otro
camino —allí no hay instrumento, aquí el instrumento es opcional— y juntas dan la regla
de diseño: el riesgo de doble cobro es una función del CANAL DE ENTREGA, no del
beneficio. Un producto de conciliación de vales tiene mercado sólo donde el beneficio
viaja por un tercero, y en dos de las cuatro regiones el regulador ha elegido que no
viaje.**

### `P2` ACCURATE: el `T430` predijo al titular del riesgo, región por región

| Región | `T430` decía que el deber de REEMITIR obliga a… | …y el riesgo de DOBLE COBRO resulta ser de… | ¿Predicho? |
|---|---|---|---|
| EMEA (UK) | **al proveedor de energía** | **del obligado** — por eso es quien litiga | 🟢 sí |
| North America | **a la agencia estatal** | **de la agencia**, que lo netea contra el proveedor | 🟢 sí |
| APAC (KR) | **al emisor de la tarjeta** | **de la red de pagos**, no del sector | 🟢 sí |
| LATAM (BR) | **a nadie (no hay instrumento)** | **inexistente** | 🟢 sí, y literalmente |

## T430 — **A QUIÉN OBLIGA**: el mismo deber de reemitir se cuelga de cuatro sujetos distintos, y sólo en UNA región el obligado es la empresa energética

**Puerta nº 33, pase 60.** El `T424` midió el *gradiente de portadoridad* del
instrumento. Esta puerta baja un escalón y mide **el SUJETO del deber**, que resulta ser
la variable que decide si hay software que vender y a quién.

| Región | ¿Existe deber de reemitir? | **A QUIÉN OBLIGA** | Qué objeto se reemite | Deliverable de software |
|---|---|---|---|---|
| **EMEA** (Reino Unido) | 🟢 **Sí** — el vale perdido o caducado se sustituye, con tope en el fin del año de esquema (**2027-03-31**) | 🥇 **AL PROVEEDOR DE ENERGÍA** — es la única región donde el obligado es el obligado del `pase 59` | 🔴 **EL INSTRUMENTO**: un papel nuevo | **Libro mayor de vales con anti-doble-canje** |
| **North America** (EE. UU.) | 🟢 **Sí, y por partida doble dentro del mismo país** | 🔴 **A LA AGENCIA ESTATAL** (DHS / HEAP Bureau), nunca al proveedor | ⚠️ **EL BENEFICIO**, no el instrumento: el dinero vuelve del proveedor y se reencamina | **Motor de reencaminamiento de prestación entre proveedores** |
| **APAC** (Corea del Sur) | 🟢 **Sí** — baja y reemisión de la 국민행복카드 | 🥇🥇 **AL EMISOR DE LA TARJETA** (BC, KB, Samsung, Lotte); el organismo energético sólo atiende un teléfono (**1600-3190**) | **EL SOPORTE FÍSICO**: una tarjeta nueva | 🔴 **Ninguno para el sector**: la obligación es de una red de pagos |
| **LATAM** (Brasil) | 🔴 **No existe, porque no hay instrumento** | ⚠️ **A LA DISTRIBUIDORA**, pero por un deber distinto | 🥇 **EL CÁLCULO**: bloqueo temporal y **restitución RETROACTIVA** de los descuentos (consulta pública ANEEL **046/2026**, abierta) | **Recálculo retroactivo de facturación** |

### 🥇🥇🥇 El hallazgo: de cuatro regiones con el mismo fin social, **sólo UNA pone el deber sobre la empresa energética**

Y es la que tiene el instrumento más débil. 📌 **La deuda nº 1 heredada de `automotive`
decía «pregunta a QUIÉN obliga antes de preguntar cuán fuerte es». Aquí esa pregunta no
ordena las regiones por dificultad: las separa por MERCADO.** El Reino Unido compra
software de energía; Corea compra servicios bancarios; Estados Unidos compra software de
administración pública; Brasil compra motor de tarificación. **Un único producto
«gestión de vales de energía» no tiene comprador en tres de las cuatro.**

### 🥇🥇🥇 El mismo verbo, dos objetos distintos — y cualquier modelo de datos con un solo evento `reissue` está mal en una de las dos regiones

- **Reino Unido:** *reissue* = **reimprimir el instrumento**. El proveedor comprueba si
  el vale fue canjeado; si no lo fue, **lo cancela y emite uno nuevo**.
- **Pensilvania (EE. UU.):** *reissue* = **reencaminar la prestación**. El proveedor
  devuelve el remanente a la unidad de proveedores del DHS, y la reemisión la procesa la
  sede central **hacia OTRO proveedor**, condicionada a que el hogar siga localizable, en
  el estado y con responsabilidad de calefacción.

🔴 **Y el matiz que lo vuelve incompatible, no sólo distinto:** las guías de proveedores
de Pensilvania dicen que los fondos **NUNCA** deben entregarse ni devolverse al cliente,
a otro proveedor ni a la oficina local. 📌 **En el Reino Unido el beneficiario es el
destinatario de la corrección; en Pensilvania está EXPRESAMENTE EXCLUIDO de serlo.**
🥇 **Un `ReissueEvent` con campo `payee` es correcto en una región e ilegal en la otra.**
Esto enlaza con el `pase 57`, donde Texas devolvía el saldo a la AGENCIA y no al cliente:
**es la segunda puerta consecutiva en que el acreedor de la corrección no es el hogar.**

### 🥇🥇 La portadoridad opera DENTRO de una región, no sólo entre regiones

Bajo el mismo bloque federal LIHEAP conviven **dos instrumentos con dos regímenes**:

- El **cheque** al beneficiario (manual HEAP de Nueva York, ⚠️ edición 2020-2021, **5
  años de antigüedad, se marca STALE y no se da por vigente**): tiene procedimiento de
  pérdida o robo, formulario de *missing-check inquiry* al HEAP Bureau y un **código de
  pago de reemisión** propio.
- El **vendor voucher** ligado a cuenta (Pensilvania): **no tiene** procedimiento de
  pérdida, porque no se puede perder lo que nunca estuvo en la mano del hogar. Tiene
  reembolso y reencaminamiento.

📌 **Corrección al `T424`: el gradiente de portadoridad no es una propiedad de la REGIÓN
sino del INSTRUMENTO, y una región puede alojar varios grados a la vez.** El `T424`
asignó un instrumento por región porque midió un programa por región; con dos programas
en el mismo país el eje se revela interno. **La predicción `P2` del sobre acierta en su
dirección y se queda corta en su alcance.**

### 🥇 Y el corolario de ingeniería, que es la razón por la que esta puerta importa

Donde el instrumento es al portador, el deber exige **anulación sin titular**: hay que
invalidar un papel cuyo tenedor es desconocido por definición. **No hay cuenta que
desactivar.** Esa primitiva no existe en ninguna plataforma vertical medida en 33 puertas
(`verticals/solutions.md`: `voided` 0 en la plataforma del sector) y sí existe, completa,
en un protocolo criptográfico de encuestas anónimas
([`jaykrishna316/PAAP`](https://github.com/jaykrishna316/PAAP), MIT, 1.057 B,
`75054b6a08e1`): *nullifiers* con ámbito, que marcan el gasto sin identificar al gastador.

### 🔴 Nota de numeración, escrita porque este pase ESTUVO A PUNTO de reproducir el defecto que iba a medir

Esta sección iba a numerarse `T425`. **La regla de recuento, aplicada ANTES de
escribir, lo impidió:**

```sh
grep -oE '^## T[0-9]+' intel/trends.md | grep -oE '[0-9]+' | sort -n | uniq   # 407 distintos, max 429
grep -oE '^## T[0-9]+' intel/trends.md | sort | uniq -d                        # los repetidos
```

**407 identificadores distintos y máximo `T429`** — no `T424`, que es donde la lectura
de la sección superior lo situaba. 🔴 **Y hay COLISIONES ya en `HEAD` (`9df7636`), antes
de tocar nada: `## T424` aparece 2 veces y `## T425` aparece 2 veces**, porque el
`pase 59` asignó `T424`–`T429` sobre identificadores que un pase anterior ya había
usado (líneas 330 y 349). Esta sección se numera **`T430`**, por encima del máximo real.

📌 **La serie de recetas de `compose/patterns.md`, medida con la regla equivalente, da
170 distintas, máximo 240 y CERO duplicados.** 🥇 **Luego el defecto no es de la casa:
es de UNA serie. Un asignador monótono funciona en `patterns.md` y está roto en
`trends.md`, y la diferencia es que las recetas se leen de la línea superior del fichero
y las tendencias se venían leyendo de la sección más reciente, que no es lo mismo que el
máximo.** Se registra como `G60-9`.

## T424 — El GRADIENTE DE PORTADORIDAD: el mismo objetivo social se implementa con cuatro grados distintos de «vale», y el grado decide si existe problema de conciliación

**Puerta nº 32, pase 59.** Las cuatro regiones persiguen el mismo fin —que un hogar
pobre pueda pagar la energía— y **el instrumento con que lo hacen es distinto en
cada una, en un eje que no es la fuerza jurídica sino la PORTADORIDAD**:

| Región | Instrumento | ¿Al portador? | Dónde se canjea | Quién VE el canje |
|---|---|---|---|---|
| **EMEA** (Reino Unido) | *Warm Home Discount*, vale de **150 £** al cliente de prepago tradicional | ✅ **SÍ, al portador** (varias fuentes citan ID al canjear) | 🔴 **Mostrador de una oficina de Correos o un comercio PayPoint** (alguna fuente añade Payzone) | 🔴 **UN TERCERO, no el obligado** |
| **North America** (EE. UU.) | *Vendor voucher* del **LIHEAP** | 🔴 **NO: va ligado a una CUENTA**, viaja agencia→proveedor | El libro mayor del propio proveedor | El proveedor **y** la agencia |
| **APAC** (Corea del Sur) | **에너지바우처** (*energy voucher*) | ⚠️ **MITAD Y MITAD, dentro del MISMO programa** | **요금차감** = descuento en la factura · **국민행복카드** = tarjeta, **sólo queroseno, GLP y briquetas** | **Partido**: la eléctrica en la factura, el comerciante en la tarjeta |
| **LATAM** (Brasil) | **Tarifa Social de Energia Elétrica** | 🔴 **NO ES UN VALE EN ABSOLUTO**: es una banda tarifaria | 🔴 **En ningún sitio: no hay canje** | La distribuidora, automáticamente, por cruce de CadÚnico/BPC |

🥇🥇🥇 **El hallazgo: el grado de portadoridad decide si hay software de
conciliación que construir, y corre al revés de la fuerza del deber.** Brasil —que
el `pase 58` coronó como **la única región que escribe el deber en norma sectorial**
(REN ANEEL 1.000/2021)— **aquí no tiene problema de conciliación porque ELIMINÓ el
instrumento**: una banda tarifaria no se canjea. El Reino Unido, con el instrumento
más débil que existe —un papel al portador—, tiene el problema más duro.

📌 **Nueva primera pregunta, que sustituye a la del `pase 58` sin anularla.** Aquélla
era *«¿a quién obliga el deber?»*. La de hoy es **«¿QUÉ GRADO DE PORTADORIDAD TIENE
EL INSTRUMENTO?»**, porque es la que dice si hay un evento que conciliar:
**instrumento al portador ⇒ mercado de conciliación · entrada contable ⇒ ningún
mercado.**

## T425 — Un instrumento se vuelve AL PORTADOR exactamente cuando el obligado NO PUEDE OBSERVAR EL CONSUMO, y Corea lo demuestra dentro de un solo programa

El caso coreano es el control experimental del T424, porque **un mismo programa usa
los dos mecanismos y los reparte por el tipo de energía**:

- **Electricidad, gas y calefacción urbana** → **descuento en factura**
  (`요금차감`). El obligado tiene cuenta, contador y ciclo de lectura: **puede ver el
  consumo**, así que no hace falta instrumento.
- **Queroseno, GLP y briquetas** → **tarjeta al portador** (`국민행복카드`), y las
  fuentes coinciden en que esos tres **sólo** pueden comprarse con la tarjeta. Son
  combustibles que se compran en un comercio y se queman fuera de toda red: **nadie
  del lado del obligado puede ver el consumo**.

🥇 **La portadoridad no es una decisión de diseño de política: es una CONSECUENCIA
DE LA OBSERVABILIDAD.** Donde hay contador, hay asiento; donde no hay contador, hay
papel o plástico. 📌 **Y explica el caso británico sin recurrir a la cultura
administrativa: el cliente de prepago tradicional con llave o tarjeta es
precisamente aquel cuyo consumo el obligado NO observa en tiempo útil.**

**Fechas medidas del programa coreano (fuentes secundarias, ver `G59-4`):**
descuento de verano 2026-07-01 → 2026-09-30; descuento de invierno 2026-10-01 →
2027-05-31; tarjeta de invierno desde 2026-10-03. Presupuesto **494.000 millones de
wones, +2,6 %**. **Los saldos no consumidos NO se arrastran.** ⚠️ **Conflicto
publicado, no resuelto** (deuda 16): una guía da **2027-05-25** como fin del
descuento de invierno frente al **2027-05-31** de la mayoría.

## T426 — La puerta nº 32 es la primera de 32 cuyo LIBRO DE REGLAS está ANUNCIADO Y AUSENTE

Ofgem, en la llamada a comentarios sobre la guía del *Warm Home Discount*, declara
que **no ha incluido guía de conciliación para los años de esquema 16 a 20** y que
*«a separate guidance will be published for this in due course»*.

Mientras tanto, lo que **sí** está vigente y medido:

- **Año de esquema 16: 2026-04-01 → 2027-03-31**; el esquema, hasta **2031-03-31**.
- Guía en borrador **versión 3.0**, bajo las ***Warm Home Discount (England and
  Wales) Regulations 2026***, cubriendo los años 16 a 20.
- El obligado **debe aplicar la devolución a la cuenta del cliente antes del fin del
  año de esquema** e **informar de las devoluciones entregadas entre el 1 de abril y
  el 31 de agosto** de cada año.
- Cifra del programa: **348 millones de libras**, récord según Ofgem.

🥇 **Trigésimo segundo tipo de puerta: el deber EXIGIBLE cuyo procedimiento está
diferido por el propio regulador.** Las 31 anteriores tenían regla en algún sitio
—norma sectorial, contrato bilateral, instrucción municipal, estándar técnico—,
aunque costara leerla. **Ésta tiene una referencia adelantada.**

📌 **Y eso convierte el riesgo de entrega en riesgo de CALENDARIO, no de alcance:**
quien construya hoy la conciliación del vale británico está construyendo contra una
especificación que el regulador publicará después. **La respuesta de ingeniería a
una regla diferida no es esperar: es aislar la regla** — exactamente lo que hace la
Receta 239.

## T427 — El objeto de la puerta tiene comunidad de desarrolladores, y está en Singapur sin un solo kWh

`CDC voucher` devuelve **28** repositorios; `energy voucher`, **11**. Los vales CDC
de Singapur son **vales públicos al portador canjeados en el mostrador de comercios
*heartland***, es decir, **el mismo objeto jurídico de la puerta nº 32**, con
aplicaciones de terceros alrededor: `cheeaun/sg60-cdc-vouchers-locations-changelog`
(10★, sin licencia, **rastrea los cambios de la lista de sitios donde se puede
canjear**) y `ojassurana/cdc-voucher-bot` (**MIT**, 1.068 B `cb0f79131fb5`, 7★,
genera el QR del importe exacto).

🥇 **La ausencia del plano no está en el MECANISMO: está en que nadie ha cruzado el
mecanismo con la energía.** 📌 **Y nótese qué resuelve la comunidad singapurense:
`cheeaun` resuelve *dónde se puede canjear*, no *si se canjeó*. La mitad del
problema que le toca al ciudadano tiene software; la mitad que le toca al obligado,
ninguno.**

## T428 — La API de GitHub se equivoca en LAS DOS DIRECCIONES sobre la misma pregunta, y sólo los bytes dicen hacia cuál

Dos filas del plano, leídas byte a byte el mismo día:

| Repo | Qué dice la API | Qué dicen los bytes | Dirección del error |
|---|---|---|---|
| [`Benkhelifafarouk/TADAMOUN-FAWTIR`](https://github.com/Benkhelifafarouk/TADAMOUN-FAWTIR) | `NOASSERTION` | **MIT canónico** 1.386 B `708ebc8fe476` **+ recorte** | 🔴 **SUB-reporta**: la trata de ambigua y concede |
| [`ITMOSOFT/laravel-gift-cards`](https://github.com/ITMOSOFT/laravel-gift-cards) | **`MIT`** | 668 B `08baf9e5a763`: MIT con la **cláusula de garantía truncada a UNA frase** | 🔴 **SOBRE-reporta**: la trata de MIT estándar y **no es el texto de la MIT** |

🥇 **El error no tiene un sentido fijo, así que no se puede corregir con una regla
de signo: sólo con los bytes.** Y el detalle que importa para un estudio: en el caso
truncado **lo que falta no es la CONCESIÓN sino el DESCARGO** (desaparecen
*MERCHANTABILITY*, *FITNESS*, *NONINFRINGEMENT* y toda la limitación de
responsabilidad). 📌 **Por debajo de la banda de 1.024-1.086 B el riesgo no está en
lo que te dejan hacer: está en lo que no te protegen.** Complementa exactamente la
corrección de `automotive` (*«una licencia demasiado larga no es sospechosa»*): **la
demasiado CORTA sí lo es, y por otro motivo.**

## T429 — El recorte de una licencia puede ser REGULATORIO, y en este plano es la lectura más pertinente de todas

El apéndice de `TADAMOUN-FAWTIR`, tras una línea horizontal, dice:

> *«This licence covers source code only. It does not grant any authorisation to
> operate a donation platform, to collect funds, to process personal data, or to
> provide payment services in Algeria or elsewhere.»*

🥇 **Quinta causa catalogada de `NOASSERTION`, y la primera REGULATORIA en vez de
sobre datos.** `automotive` encontró un recorte que excluía un *dataset*; éste
excluye **el derecho a OPERAR**. 📌 **Y es la frase más pertinente del plano entero,
porque la puerta nº 32 va de mover dinero ajeno: el código se licencia, la
operación se AUTORIZA, y son dos trámites distintos.** Para un entregable de
Globant: el repositorio se puede usar; **el permiso para liquidar vales no sale de
un `LICENSE`, sale de un regulador financiero.**

🔧 **Y una corrección al método heredado:** la deuda 3 de `automotive` decía
*«pártelo por la primera línea horizontal y lee la mitad del alcance»*. Hoy esa
mitad contuvo **un recorte regulatorio** (TADAMOUN) **y un aviso de terceros**
(`Sammy949/reliefvault`, 1.427 B: CSS adaptado de Microsoft PowerToys). **La línea
horizontal ordena LEER; no anuncia qué se va a encontrar.**

## T419 — El deber de identificar la procedencia existe en TRES regiones y en ninguna lo escribe el regulador de energía salvo en una

**Puerta nº 31, pase 58.** El deber de que el obligado sepa **de quién era cada
unidad monetaria** que entró en la cuenta de un cliente aparece en tres de las
cuatro regiones, **y el instrumento que lo escribe es distinto en cada una**:

| Región | Instrumento que escribe el deber | Naturaleza |
|---|---|---|
| **North America** | **Acuerdos de proveedor (*vendor agreements*) del LIHEAP**, firmados Estado a Estado | 🔴 **Un CONTRATO BILATERAL**, no una norma del sector |
| **EMEA** (Alemania) | **§ 22 Abs. 7 SGB II** y las *Fachliche Weisungen* internas de cada Jobcenter | 🔴 Una **instrucción administrativa municipal** |
| **LATAM** (Brasil) | **REN ANEEL 1.000/2021** + **PRORET Submódulo 5.2** | ✅ **La norma sectorial propiamente dicha — la única** |
| **APAC** | 🔴 **NO ESTABLECIDO** (ver `G58-5`) | — |

🥇 **Primera de las 31 puertas en que el deber está escrito mayoritariamente
FUERA del derecho sectorial.** 📌 **Consecuencia directa para un estudio: el
mapa normativo del sector energético NO contiene este deber, y buscarlo donde se
buscaron las treinta puertas anteriores da cero.**

🔴 **`P1` REFUTADA.** Se selló *«≤2 regiones lo tienen escrito de forma
vinculante»* y son **3**. Y la refutación es por ARRIBA, como la del `pase 57`.
📌 **Segundo pase consecutivo en que esta casa subestima la extensión de un
deber. El sesgo retirado en el sobre de hoy debería haberse retirado hacia
ARRIBA, no a cero.**

## T420 — 🥇🥇🥇 La clase nueva de la puerta nº 31: el deber que vive en un CONTRATO y por tanto tiene cincuenta versiones

**Estados Unidos no regula esto: lo CONTRATA.** Cada Estado firma con cada
suministrador un *LIHEAP vendor agreement*, y es ahí —y sólo ahí— donde aparece
el deber de tratar el dinero de la agencia como dinero de la agencia:

- **Iowa (FY26/FY27):** la ayuda *«shall remain as credit on the customer's
  account until the benefit amount is expended or the account is terminated»*, y
  🔴 **el saldo restante *«cannot be written-off by the Vendor»***. El proveedor
  **no puede rechazar** el pago ni ponerle condiciones. Un pago hecho a un
  proveedor **sin acuerdo documentado es un *«disallowed cost»***.
- **Misisipi:** los pagos van **ÚNICAMENTE** a las cuentas de electricidad o gas
  **de las personas listadas**, nunca a cuentas de empresa ni a saldos ya
  cancelados contablemente, y **el sobrante se devuelve en 60 días**.
- **Misuri:** el suministrador debe abonar *«the full pledged amount»* por su
  facturación normal, y 🔴 **tiene prohibido mover parte del pago de un cliente a
  la cuenta de OTRO cliente**.
- **Pensilvania:** la ayuda va a la cuenta del cliente designado *«in the
  following manner only»*, y los registros LIHEAP se conservan **cuatro años**.

🥇🥇 **Primera de las 31 puertas cuyo cumplimiento no se demuestra ante un
regulador sino ante una CONTRAPARTE CONTRACTUAL, y cuyo texto cambia de
jurisdicción en jurisdicción sin armonización ninguna.** 📌 **Consecuencia de
producto: no hay «el requisito», hay cincuenta requisitos parecidos, y el
producto que los cubre necesita ser una MÁQUINA DE REGLAS CONFIGURABLE y no una
implementación. Es, literalmente, la forma de `ACCESS-NYC-Rules`.**

## T421 — 🥇 La segunda clase nueva: en EMEA la trazabilidad del dinero de un tercero es un CAMPO DE TEXTO DE UNA TRANSFERENCIA BANCARIA

**Alemania.** Cuando el Jobcenter paga directamente al suministrador bajo
**§ 22 Abs. 7 SGB II**, la *Fachliche Weisung* 03/2024 del **Jobcenter Region
Hannover** instruye que *«muss immer zuerst die Kundennummer im Verwendungszweck
angegeben werden»* — **el número de cliente debe ir SIEMPRE EL PRIMERO en el
concepto de la transferencia.** Sin eso, el pago puede no casarse con la cuenta
correcta.

🥇🥇🥇 **Todo el mecanismo de atribución de dinero de tercero en la mayor economía
de EMEA es una convención sobre dónde colocar un número dentro del campo de
concepto de una transferencia SEPA, publicada en la directriz interna de UNA
ciudad.** 📌 **No hay API, no hay esquema, no hay identificador de pagador: hay
una cadena de texto libre y una costumbre. Un estudio que quiera construir
conciliación aquí está construyendo un PARSER, no una integración.**

⚠️ **Y la toma de la decisión es discrecional:** en electricidad *«gibt es kein
„soll"»* — el Jobcenter decide por **Ermessen**, caso a caso, normalmente sólo
cuando el corte es inminente. **El deber de trazar nace sólo si antes se ejerce
una discrecionalidad.**

## T422 — 🥇 Brasil es la única región donde la procedencia se debe en AMBOS SENTIDOS, y está cifrada

**La Tarifa Social no la paga el distribuidor: la paga la CDE** (*Conta de
Desenvolvimento Energético*) y la distribuidora es resarcida *«na exata medida do
benefício concedido»*, vía la **Diferença Mensal de Receita (DMR)** que la **CCEE**
repasa mensualmente. Las dos direcciones del deber:

1. **Hacia arriba (reclamar):** las distribuidoras deben remitir a la ANEEL la
   información de los beneficiarios **hasta el 30 de marzo** de cada año (hasta
   que entre en vigor la nueva sistemática del **Submódulo 5.2 del PRORET**).
2. 🔴 **Hacia abajo (devolver):** la distribuidora *«deverá informar à ANEEL, até
   31 de janeiro de cada ano, os casos de cancelamento e os valores a serem
   ressarcidos à CDE»*.

**Escala medida:** **R$ 850,8 millones** correspondientes a los descuentos de
**septiembre de 2026**, con repase previsto a **94 distribuidoras**; **17,1
millones de familias**; **100 % de descuento sobre los primeros 80 kWh/mes** desde
la **MP 1.300/2025**, **sin que el cliente tenga que solicitarlo**; presupuesto
CDE **2027 aprobado en R$ 56,4 mil millones**.

🥇 **Única de las cuatro regiones con las dos direcciones, con plazo cifrado en
ambas, y con el dinero denominado en kWh y liquidado en reales.** 📌 **Es el
único sitio del mundo donde este producto tiene un comprador obligado por norma,
un formato de entrega y una fecha.**

## T423 — 🥇 La inversión que ninguna de las 30 puertas anteriores había mostrado: en Gran Bretaña el PAGADOR TERCERO ES EL PROPIO OBLIGADO

**El *Warm Home Discount* no es una ayuda del Estado: es una OBLIGACIÓN SOBRE EL
SUMINISTRADOR**, financiada por una exacción sobre los suministradores grandes
bajo reglamentos administrados por **DESNZ** y **Ofgem**, *«not from general
taxation»*. El suministrador obligado debe *«achieve its WHD obligations for each
scheme year»*.

Y para el cliente de prepago, **el dinero sale como VALE**: la página de
elegibilidad de Ofgem dice que los clientes con contador de prepago *«may receive
their discount via a voucher or cheque»*, canjeable **en una oficina de Correos o
en un comercio PayPoint**.

🥇🥇 **Aquí la procedencia del fondo no hay que rastrearla hacia una agencia
externa: el obligado ES la fuente.** 📌 **La consecuencia es que el objeto a
trazar cambia de naturaleza — no es «de quién vino este euro» sino «este vale de
150 £ que emití, ¿se canjeó, dónde y por quién?». Es un problema de
RECONCILIACIÓN DE INSTRUMENTOS AL PORTADOR, y el canal de canje es físico: el
mostrador de una tienda.**

## T424 — El vocabulario del regulador no existe en GitHub, y esta vez en cinco formulaciones

`third-party payer utility` **0** · `restricted funds ledger` **0** ·
`Sozialtarif Strom` **0** · `Buergergeld Strom` **0** ·
`bill payment assistance nonprofit` **0**. Frente a los controles del canal:
`donor management` **5.547**, `grant management` **1.189**.

🥇 **El deber central de la puerta nº 31 devuelve cero en todas las
formulaciones en que se buscó, en inglés y en alemán.** Y la oferta que sí existe
está en el eje equivocado: **16 filas localizadas, de las cuales 14 resuelven
ELEGIBILIDAD** (¿tengo derecho?) **y sólo 1 y media modelan PROCEDENCIA** (¿de
quién era el dinero?).

📌 **Esta es la distinción que el censo de virginidad del sobre anticipó y por la
que este pase NO declaró «plano virgen»: el eje de elegibilidad lleva medido
desde el `pase 55` (`LIHEAP` 12, `tarifa social` 8 en el árbol anterior) y el eje
de procedencia estaba a CERO en doce tokens. Las dos mitades de la misma frase
tienen ofertas de software separadas por dos órdenes de magnitud.**

## T425 — 🥇 Primera vez en la serie `energy` en que LAS CUATRO REGIONES tienen al menos una fila atribuible

**Atribuciones de hoy, todas leídas de CONTENIDO** —idioma del código,
documentación, institución o programa nombrado— **y nunca del nombre del autor**
(deuda 18):

- **North America:** `NYCOpportunity/ACCESS-NYC-Rules` (enlaza `access.nyc.gov`),
  `JayHasty/calclaim` (*«California financial aid»*).
- **EMEA:** `elke-space4good/Energy-Poverty-JRC` (*«European Commission JRC»*).
- **APAC:** `Mitul-Dial/Bill-Wakeel` (*«Pakistani electricity consumers»*),
  `kyufy-jp/kyufy-web` (japonés, `要綱`), `HamzaKhanBUIC/BISP-Benefits-Navigator`
  (BISP de Pakistán), `Neo-Trinity-Oracle/BenefitsNavigator` (Kerala).
- **LATAM:** `evandroUfpb/tarifa_social` y `dutracaue/descontonaenergia`
  (nombran el programa federal brasileño), `GabrielRoma0/GS2-SERS` (FIAP).

🔴 **`P6` HALF REFUTADA, y en su mitad buena.** Se selló *«≥1 región sin filas
atribuibles»* y **las cuatro tienen al menos una** — la primera vez en los siete
pases de `energy`. **La otra mitad, *«≥1 atribución REHUSADA»*, se cumple con
holgura: CINCO rehusadas** (`Kealu-Labs`, `covenant_runtime`, `FuelVoucher`,
`utility-aid-finder`, `Anonymized-Utility-Bill-Support-Platform`, esta última por
decir *«nationwide»* **sin decir qué nación**).

🥇 **Y la explicación es estructural, no accidental: este es un plano de
PRESTACIONES SOCIALES, y la tecnología cívica existe en todas partes, a diferencia
de los planos de metrología, registro y conformidad, donde la oferta se concentra
en dos o tres países ricos.** 📌 **Cuando un plano toca al ciudadano, la cobertura
regional de la oferta abierta sube; cuando toca al equipo, baja. Es la primera
regla de cobertura regional que esta casa puede enunciar con un contraste
medido.**


## T413 — El deber de DEVOLVER existe en las cuatro regiones y sólo DOS lo cifran en días

**Puerta nº 30, pase 57.** Gran Bretaña: **10 días hábiles** desde la factura final
(reglamento GSOP **6D**, según fuentes secundarias), más **6 semanas** para emitir
esa factura (**SLC 27.17**, citada en las propias decisiones de **Ofgem**).
Texas: **10 días hábiles** desde que el comercializador recibe del distribuidor la
factura final y la lectura final (**16 TAC § 25.498**). Australia: **ningún plazo**
—la regla **134** (*Credit retrieval*) del **NERR Parte 8** obliga a **EXPLICAR**
cómo recuperar el crédito—. Brasil: **ningún plazo localizado**; la **REN ANEEL
1.000/2021** obliga a actuar **según la elección del consumidor**.
🔴 **`P1` REFUTADA**: se selló *«≤1 región con plazo en días»* y hay **2**.
📌 **Tercera vez en la flota que un recuento sellado falla por exactamente uno —
pero hoy falla por ARRIBA, no por abajo, invirtiendo el sesgo que `automotive`
midió dos veces.**

## T414 — 🥇 La clase nueva de la puerta nº 30: el UMBRAL DE MINIMIS que apaga el deber y lo convierte en deber de informar

**Texas, 16 TAC § 25.498:** si el saldo no gastado es **inferior a 5 USD**, el
comercializador **no tiene que devolverlo de oficio**: basta con **decirle al
cliente que puede pedirlo**, y esa petición **arranca un plazo NUEVO** de 10 días
hábiles. 🥇🥇🥇 **Primera de las 30 puertas en que el deber SE APAGA por debajo de
una cifra y se transforma en otro deber distinto.** El sobre de este pase predijo
esta clase antes de buscar (*«una cantidad cuya devolución puede estar condicionada
a un MÍNIMO»*) y **apareció**. 📌 **Consecuencia de producto: el sistema necesita
DOS máquinas de estado, no una, y la frontera entre ellas es un umbral monetario
que el regulador puede mover.**

## T415 — 🥇 La segunda clase nueva: el ACREEDOR puede no ser el cliente

**Texas:** los fondos no gastados que procedían de una **agencia de ayuda
energética** se devuelven **a la agencia**, no al cliente, y el obligado debe
**identificar al cliente y su dirección en cada devolución**. 🥇 **Primera de las
30 puertas cuyo acreedor no es la persona a la que se le debe el servicio.**
📌 **Luego el obligado tiene que saber QUIÉN PAGÓ cada recarga para saber A QUIÉN
devolverla: la devolución exige PROCEDENCIA DEL FONDO, un dato que ninguna de las
seis plataformas verticales medidas guarda.**

## T416 — La región con el deber más fuerte es la única con MULTAS PAGADAS, y es la que el pase 56 midió SIN CIFRA

**Gran Bretaña.** El `pase 56` midió EMEA como la única región **sin número** para
el crédito de emergencia. En la puerta nº 30 es la región con **dos plazos** y
—sobre todo— **con ejecución consumada y cuantificada**, siempre por **no emitir
la factura final a antiguos clientes de PREPAGO**: **E.ON Next 14,5 M£**,
**Octopus Energy 1,5 M£**, **Good Energy 150.067 £** (decisiones de **Ofgem**).
🥇 **El deber de devolver no se incumple negándose a pagar: se incumple NO
CERRANDO LA CUENTA.** 📌 **El producto que vende no es un motor de devoluciones,
es un reloj de factura final — y es el único punto del plano con evidencia de que
alguien ya pagó por fallarlo.**

## T417 — Ofgem dice por escrito que el saldo visible en el contador NO sustituye a la factura final

Citado por **Ofgem**: es *«right that a final bill is produced in order to give
them a clear indication of their final debit or credit position»*, y reconoce que
los suministradores *«do not always benefit from credits left on a prepayment meter
account as these funds may be used by the new owner or tenant»*.
🥇🥇 **Aquí está la razón física por la que esta puerta existe: en un contador de
prepago el saldo residual se lo gasta EL SIGUIENTE OCUPANTE.** 📌 **La devolución
no es una transferencia de dinero sino una CARRERA contra la siguiente recarga de
otra persona, y por eso el plazo de la factura final es el deber que de verdad
muerde.**

## T418 — El vocabulario del regulador tiene CERO presencia en el software abierto

Nueve de los diez `total_count = 0` de este pase son **términos literales de la
norma**: `unexpended balance` (Texas), `credit retrieval` (regla 134 australiana),
`GSOP` (Gran Bretaña). Control positivo del mismo instrumento en el mismo minuto:
`prepaid energy` **155**, `energy billing` **1.807**. 🥇 **Y cuando el término
jurídico SÍ tiene presencia, es peor que el cero:** `credit retrieval` devuelve
**168** repos encabezados por redes neuronales, porque *retrieval* es la palabra
central del RAG. 📌 **Regla de búsqueda para la flota: NUNCA se busca un plano por
el nombre que le da la ley; se busca por el nombre que le da el que lo programa.**

## T410 — El deber hacia el cliente de prepago sin saldo existe en las CUATRO regiones, y la cantidad que lo satisface está escrita en **CUATRO UNIDADES DISTINTAS**, una de ellas vacía

**Signal strength: ★★★★★ · Timeline: ahora · Regiones: Global (las cuatro, con cifra en tres)**

En 28 puertas, la variable fue el deber: si existía, a quién obligaba, cuándo
arrancaba su reloj. 🥇 **En la puerta nº 29 el deber existe en todas partes y la
variable baja un escalón más: la UNIDAD en que está escrita la cantidad, y QUIÉN la
escribe.**

| Jurisdicción | Norma citada | Cantidad | Unidad | **Autor de la cifra** |
|---|---|---|---|---|
| **Gran Bretaña** | **SLC 27A** (licencia de suministro; decisión de Ofgem de 2020) | 🔴 **ninguna** | — | 🥇 **el propio obligado**: Ofgem *«declinó fijar importes de crédito y horas de crédito amistoso»* |
| **Texas** | **16 TAC § 25.498** | saldo de desconexión **≤ 10 USD**, saldo de conexión **≤ 75 USD** (residencial) | **moneda con tope** | el regulador |
| **Australia** | **NERR, Parte 8** (*Prepayment meter systems*) | crédito de emergencia ≈ **3 días de consumo medio**, redondeado a **1,00 AUD** | 🥇 **una FÓRMULA** | el regulador — y el minorista debe dar al **AER** su *metodología de cálculo* si se la pide |
| **Brasil** | **REN ANEEL 610/2014** | crédito emergencial de **20 kWh** a petición, descontado de la recarga siguiente | **energía** | el regulador |
| **India** | RDSS (nota del PIB) | *«emergency credit in meter to avoid disconnection on zero balance»* | **sin cifra publicada** | no establecido |

🥇🥇🥇 **La inversión que define el plano: la región con el deber MÁS FUERTE es la
única SIN NÚMERO.** Gran Bretaña obliga al suministrador a *«take all reasonable
steps to identify on an ongoing and continuous basis»* si un cliente de prepago se
está autodesconectando, y a ofrecer crédito de emergencia y de horas amistosas a
**todos** los clientes de prepago, más crédito de apoyo adicional a los
vulnerables. **Y no dice cuánto.** Las tres regiones que sí dicen cuánto imponen un
deber más estrecho.

🔴 **La consecuencia de ingeniería, dicha sin rodeos: un campo
`emergency_credit: Money` está equivocado en tres de las cuatro regiones.** Hace
falta dinero en una, kWh en otra, una función del consumo del propio cliente en la
tercera y **un documento de política del suministrador** en la cuarta. **Y esto es
lo que mide C15 del gate de este pase: una cantidad sin UNIDAD y sin AUTOR no es
comprobable, y `resolve()` FALLA en vez de estimar cuando el autor es el obligado.**

📌 **Simetría con las dos puertas anteriores, que ya es serie.** `Pase 54`: el
importe era un **precio regulado que sube por calendario**, y faltaba la *fecha de
vigencia*. `Pase 55`: el plazo era casi el mismo en todas partes y lo que decidía
era la *regla de calendario del arranque*. **`Pase 56`: la cantidad existe en cuatro
unidades y lo que decide es la UNIDAD y el AUTOR.** 🥇 **Tres puertas seguidas en que
el número NO era el problema y el metadato del número SÍ.**


## T411 — El deber de detectar la auto-desconexión **saltó de sector** (electricidad y gas → redes de calor) y sigue **sin método de observación obligatorio**

**Signal strength: ★★★★☆ · Timeline: en vigor desde 2025-10 · Regiones: EMEA (Gran Bretaña), con contraste medido en APAC**

**El hecho nuevo, fechado:** las *general authorisation conditions* determinadas
bajo **The Heat Networks (Market Framework) (Great Britain) Regulations 2025**
—publicadas por Ofgem en **octubre-noviembre de 2025**— replican el deber en su
condición **11.1.1**: el operador autorizado debe *«take all reasonable steps … to
identify on an ongoing basis»* si un consumidor doméstico de prepago se está
autodesconectando.

🥇 **Luego el deber ya no es una condición de licencia de suministro eléctrico: es
un PATRÓN REGULATORIO que se está copiando a sectores nuevos a medida que se
regulan.** Para un estudio esto cambia el tamaño del mercado direccionable sin
cambiar una línea de la solución.

🔴 **Y en los dos sitios dice lo mismo: NINGÚN método.** *«All reasonable steps»* no
nombra umbral de consumo, ventana, frecuencia de lectura ni modelo. **El gate type
nº 29 de esta casa queda así: un deber cuyo DISPARADOR no tiene método de
observación obligatorio.**

⚠️ **Pero el contraste de APAC obliga a matizar la tesis, y se matiza.** La Parte 8
de las *National Energy Retail Rules* australianas **resuelve la observación por
diseño del aparato**: por la **NERR** el contador muestra el saldo con 1,00 AUD de precisión
y **si está en modo normal o en modo de crédito de emergencia**, y el suministro
debe reanudarse en cuanto se registre un pago superior al crédito de emergencia.
📌 **Donde el regulador especificó el DISPOSITIVO, el disparador es observable sin
inferencia; donde especificó la CONDUCTA («all reasonable steps»), hay que
inferirlo de datos de consumo.** 🥇 **La misma puerta, dos filosofías regulatorias, y
sólo una de ellas crea un problema de ciencia de datos.**


## T412 — La CIFRA y el CÓDIGO están en distribución **inversa** por región: donde el regulador puso el número, el mercado abierto no puso nada

**Signal strength: ★★★★★ · Timeline: ahora · Regiones: las cuatro, con cero en dos**

Medición de este pase, 12 filas de oferta y 40 direcciones re-auditadas:

| Región | ¿Cifra vinculante? | Filas de oferta medidas | Qué hay de verdad |
|---|---|---|---|
| **North America** | 🥇 **sí, la más dura** (10 / 75 USD, 16 TAC § 25.498) | 🔴 **0** | Texas tiene prepago residencial regulado al detalle **y ni un repositorio** |
| **LATAM** | **sí** (20 kWh, REN 610/2014, desde 2014) | 🔴 **0** | Doce años de regla, un *sandbox* tarifario vivo en 2026, **ningún artefacto abierto** |
| **APAC** | **sí, como fórmula + ventana horaria** (NERR Parte 8) | **2** | Y **ninguna es australiana**: son lectores de saldo de **Bangladés** e **Indonesia** |
| **EMEA** | 🔴 **no, ninguna** | **7 de 12** | La oferta más rica del plano, y mayoritariamente **del lado del CLIENTE** |

🥇🥇🥇 **El patrón se repite por tercera puerta consecutiva y ya se puede enunciar:
el código abierto no aparece donde el deber es más preciso, sino donde el CLIENTE
tiene un aparato en casa del que quiere leer datos.** Dos repos independientes
—`ha-powerni-ble` y `powerni-keypad-plus-mqtt`— leen **el mismo contador de teclado
de Irlanda del Norte** por dos transportes distintos (BLE y RFCOMM→MQTT), **y
ninguno de los dos sabe nada del deber del suministrador.**

📌 **Para un estudio esto es una regla de prospección, no una curiosidad: la
pregunta «¿dónde está el código?» no se contesta con «¿dónde está el deber?», sino
con «¿dónde hay un dispositivo doméstico con un puerto».** Y la consecuencia
comercial es que **Norteamérica y LATAM son, en esta puerta, mercados de
construcción pura: no hay nada que adoptar.**


## T406 — El plazo de reconexión es el mismo en casi todas partes (24 h); lo que cambia —y lo que rompe los motores— es **QUIÉN ARRANCA EL RELOJ Y CUÁNDO SE LE RECONOCE EL ACTO**

**Signal strength: ★★★★★ · Timeline: ahora · Regiones: Global (las cuatro, con cifra en tres)**

En 27 puertas el reloj lo disparó el obligado (su propio fallo), un evento físico,
un período de calendario o una petición del cliente. **La puerta nº 28 es la
primera en que lo dispara el PAGO de la contraparte**, y el obligado **no controla
el inicio de su propio plazo**: se entera por una conciliación de cobros, no por un
sensor.

| Jurisdicción | Plazo | **Arranque del reloj** |
|---|---|---|
| UK | **24 h** | pago / plan / aceptar prepago — **si es fuera de horario, empieza al abrir la oficina** |
| Brasil | **4 h** indebida · **4/8 h** urgente · **24/48 h** normal | pago **comunicado o compensado en sistema**, día hábil **08:00–18:00**; si no, **08:00 del siguiente hábil** |
| California | **24 h** remota · **1 día hábil** campo | **lo primero** entre la orden de reconexión y el cobro |
| Washington | **24 h** · **4 h** si fue remota | el pago, o una hora pactada |
| Pensilvania | **24 h** | el pago (ídem cortes erróneos y 1-dic a 31-mar) |
| Texas | 🔴 **el plazo es de la PETICIÓN** | pago < 12:00 → petición **antes de 14:00 del mismo día** |
| Alemania | **«unverzüglich»**, sin cifra | **DOS actos**: decae el motivo **y** se reembolsan los costes del corte |
| Australia | 🔴 **ventana de 10 días hábiles sobre el CLIENTE** | el acto del cliente; vencida, **se resuelve el contrato** |

🥇🥇🥇 **La consecuencia de ingeniería está medida en código real, no supuesta.**
`madhuragamage/leco-performance-standards` tuvo que **sobrecargar un campo de su
API** por esta sola razón: *«For `RECONNECTION`, `submittedAt` is the payment time,
because that is when the clock starts»* — el mismo campo significa otra cosa para
uno de sus ocho tipos de servicio.

🔴 **Un motor que codifique «plazo = 24 h» acierta el número y falla el deber en
cinco de ocho jurisdicciones.** 📌 **Y hay simetría con el `pase 54`: allí el dato
que faltaba era la FECHA DE VIGENCIA del importe; aquí es la REGLA DE CALENDARIO
LABORAL del arranque. Dos puertas seguidas donde la aritmética es trivial y toda la
dificultad vive en un dato de referencia que nadie publica como dato.**

---

## T407 — El deber puede estar PARTIDO ENTRE DOS EMPRESAS: en Texas quien debe el plazo no toca el interruptor, y quien lo toca no debe el plazo

**Signal strength: ★★★★☆ · Timeline: ahora · Regiones: North America (Texas) + APAC (Australia, rr. 121/122)**

**16 TAC § 25.483** no pone plazo a la reconexión: pone plazo a la **petición** que
el comercializador minorista (REP) debe cursar a la distribuidora (TDU). Pago antes
de las 12:00 de un día hábil → petición **antes de las 14:00 del mismo día**; pago
tras las 19:00 → **14:00 del siguiente día hábil**; fin de semana o festivo →
**14:00 del primer día hábil**.

🥇 **Ninguna de las 27 puertas anteriores tenía un obligado incapaz de cumplir por
sí mismo su obligación.** Australia muestra la misma forma con otro reparto: la
**regla 121** obliga al comercializador a *gestionar* la energización y la **122**
obliga a la distribuidora a *ejecutarla*.

📌 **Consecuencia de modelado, directa: la unidad del deber no es la empresa, es el
PAR (deber, capacidad de ejecución). Un motor de SLA con una sola entidad
«obligado» es estructuralmente incapaz de representar un mercado desagregado** — y
el mercado desagregado es justamente el modelo de Texas, Australia y buena parte de
EMEA.

🔴 **Y hay un efecto de medición colateral:** en estos mercados *«la distribuidora
incumplió»* y *«el comercializador incumplió»* son hechos distintos que se agregan
al mismo indicador. **Cualquier estadística de cumplimiento que no diga cuál de los
dos midió es ambigua por construcción.**

---

## T408 — Una sonda de ausencia mide su propia lista de rutas: tres instrumentos de esta casa dijeron «no hay» y los tres se equivocaron en el mismo pase

**Signal strength: ★★★★★ · Timeline: ahora · Regiones: Global (defecto de método, no de mercado)**

| Sonda | Veredicto | Realidad | Ruta ausente |
|---|---|---|---|
| Licencia | `tinguar/cnel-ficha` sin conceder | **MIT 1.064 B** `dd97a8a9b89f` | 🥇 **`LICENCE`**, grafía británica |
| Existencia de código | 14/23 = **60,9 %** | 23/24 = **95,8 %** | `Project.toml`, `build.gradle`, `pom.xml`, `setup.py`, `.gitignore` |
| README | `open-MaStR` sin README (**14 B**) | **`README.rst` 9.384 B** `1f9c72b38f1d` | **`.rst`** |

🥇🥇🥇 **La misma muestra de 24 direcciones dio TRES cifras —60,9 %, 79,2 % y
95,8 %— según la lista de rutas. «¿Cuántos repos tienen código?» no es una pregunta
bien planteada sin lista declarada: el número es propiedad de la SONDA.** Es la ley
de la regla de recuento que la flota aprendió para las series de identificadores,
reproducida ahora en una sonda de existencia.

🔴 **El sesgo tiene dirección nombrable y no es aleatorio: la lista de 10 rutas era
de pila web y `energy` es un sector de Julia, CMake, Gradle y Fortran.** Una sonda
diseñada sobre supuestos de desarrollo web **lee de menos un KB de energía de forma
sistemática**.

**Instrumento barato que sale de aquí, ya medido:** `.gitignore` responde en **22 de
24** (**91,7 %**); combinado con un manifiesto cualquiera, **23 de 24**. **Una sola
petición decide lo que seis sondas de manifiesto no decidieron.** Y discrimina lo
que importa: las dos filas *repositorio-backlink* del `pase 54` **no sirven
`.gitignore`**, lo que **confirma** aquel hallazgo en vez de refutarlo.

📌 **Corolario para la flota, escrito como regla: publicar «no hay X» obliga a
publicar la lista con la que se buscó X. Sin ella, la afirmación no es falsable.**

---

## T409 — `pushed_at` no detecta cambios de contenido: la primera procedencia de esta KB que no reproduce lo hace con la fecha de empuje congelada

**Signal strength: ★★★★☆ · Timeline: ahora · Regiones: Global (metodología)**

`madhuragamage/leco-performance-standards/README.md`, misma ruta y misma rama:

| Pase | Bytes | `sha256₁₂` | `pushed_at` |
|---|---|---|---|
| 54 | 19.092 | `03e142b78751` | 2026-11-23 |
| **55** | **19.093** | **`81ff0a079697`** | **2026-11-23** |

Estable en **tres descargas** consecutivas hoy. **La causa no es determinable desde
aquí** —no hay historia del repositorio de un tercero y no se clonó— así que **se
publica el conflicto y no se resuelve**.

🥇 **Lo que sí queda firme: `pushed_at` NO es un detector de cambio de contenido.
Sólo el digesto lo es.** Esta KB usa `pushed_at` como señal de frescura en cientos
de filas, y acaba de quedar medido que una ruta puede cambiar de bytes **y** de
digesto con la fecha de empuje inmóvil.

🔴 **Y la lectura fuerte, que es la que importa para la nominación nº 1 del
`pase 54`:** la primera vez que esta casa re-lee una terna de procedencia *(ruta,
bytes, digesto)* un pase después, **no reproduce**. Si eso se repite al re-auditar
el catálogo, **el corpus estaría sosteniendo veredictos que ya no puede defender**.
**Una no-reproducción no es una tasa; hace falta la auditoría con cuota para
saberlo.**


## T403 — El deber de compensar se cumple pagando un número que SUBE CADA AÑO POR CALENDARIO, y ningún obligado publica la fecha de la tabla que aplicó

**Signal strength: ★★★★★ · Timeline: ahora · Regiones: EMEA (CPIH, 1 de abril) + North America (Michigan, 1 de octubre)**

La puerta nº 27 es automática en las cuatro regiones, así que el deber no
discrimina. Lo que discrimina es el **importe**, y el importe es un **precio
regulado con fecha de vigencia**:

| Jurisdicción | Reloj del disparo | Reloj del **importe** |
|---|---|---|
| UK (DNO) | evento, 12 h | **1 de abril, indexado a CPIH** (3,2 % en 2026, aplicación obligatoria 1-4-2026) |
| UK (supplier GSOP) | evento | £40, con revisión de marco comprometida para principios de 2027 |
| Michigan | evento, 48 h / 96 h | **1 de octubre: 42 $ → 44 $/día en 2026** |
| Brasil | derivado del período de apuración | fórmula sobre indicador y límite |

🔴 **Y la indexación no es uniforme dentro de la propia tabla:** por redondeo, los
tramos de £45 **no cambiaron** en el ajuste de 2026.

🥇 **El mecanismo, nombrable: un deber de PAGAR cuyo importe se revaloriza por
calendario, sin un deber paralelo de PUBLICAR LA FECHA DE LA TABLA APLICADA,
produce pagos que no son auditables ni comparables entre años.** Es el `T396` del
`pase 53` —publicar sin la regla de recuento— **una vuelta más abajo: pagar sin la
fecha de vigencia.**

**Consecuencia de ingeniería, sin rodeos:** todo motor de compensación que lleve el
importe como constante **está equivocado dentro de doce meses, y falla en
silencio: paga de menos**. El caso vivo está medido —
`ukoutage/uk-outage-status-widget` anuncia una *«Ofgem £95 Power Cut Compensation
Calculator»* mientras tres fuentes alcanzables dan £95, £100 y £75 para 2026/27.


## T404 — El repositorio como BACKLINK: cuatro campos de metadata en verde y cero bytes de código

**Signal strength: ★★★★☆ · Timeline: ahora · Regiones: APAC (AU/NZ) + EMEA (UK)**

`outageaustralia/au-nz-utility-outage-observatory` y
`ukoutage/uk-outage-status-widget`: vivos (`ls-remote` rc=0), empujados el
**2026-12-01**, descripción exactamente en plano, README que promete *«embeddable
widget suite»*. **Medido: `index.html`, `package.json`, `widget.js`,
`src/index.js`, `llms.txt` y `.gitignore` → 404 los seis, en los dos repos.**
El artefacto es un **soporte de enlaces** a un sitio web, con `llms.txt`
anunciado en el README para que lo lea una máquina.

🥇 **La ley es contable, no estética: UNA CUENTA DE FILAS NO ES UNA CUENTA DE
OFERTA.** Licencia, estrellas, fecha de empuje y descripción **dan verde los
cuatro**; la única sonda que lo detecta es pedir **un fichero ejecutable
cualquiera**. En este plano **2 de 6 filas (33 %)** no sobreviven a esa pregunta.

🔴 **Agravante medido:** la misma operadora publica `outageaustralia.com`, cuya
guía de importes GSL este pase **descartó por contradecir al regulador**
($140–$365 y umbral de 20 h frente a las 18 h reportadas sobre la red de
Powercor). **La fila de oferta y la fuente desacreditada son el mismo operador, y
llegaron por dos canales distintos.**

📌 **El descenso de granularidad de los pases 51-53 (repo → directorio → fichero →
fragmento) se detiene aquí y gira: el eje nuevo no es QUÉ PARTE está concedida,
es SI HAY ALGO.**


## T405 — Publicar una medición contamina lo medido: el censo de virginidad se auto-invalida

**Signal strength: ★★★★☆ · Timeline: estructural · Regiones: Global (defecto de método, no de mercado)**

Dos reproducciones en un solo pase, sobre dos objetos distintos:

1. El `pase 53` nominó la puerta nº 27 declarando su vocabulario *«ya censado como
   virgen: `Guaranteed Standards` 0, `Standards of Performance` 0, `DMIC` 0»*.
   Medido hoy con `grep -ow`: **4 · 3 · 5**, y **las doce ocurrencias son esa misma
   declaración** (`agents/top.md:35-37,132`,
   `compose/predictions_pase53.md:44,52-53`, `intel/market.md:907,910-911`).
   Ninguna es un hallazgo.
2. La predicción `P8` de este pase —cuántos `LICENSE` de la flota contienen
   `portions`/`parts of`/`contains`— **mide sobre todo su propio enunciado: 5 de 6
   hits son esta casa discutiendo la regla**, y sólo `ckan/ckan` es un fichero de
   licencia real. Refutada por defecto: **1, no ≥3**.

🥇 **Corolario operativo: UN CENSO SÓLO ES INTERPRETABLE CONTRA EL ÁRBOL ANTERIOR A
SU PROPIA DECLARACIÓN.** Decir «X = 0» deja X en ≥1 para todo pase posterior, así
que todo pase que cite el censo de un pase anterior **está citando en parte el eco
de ese censo**.

⚠️ **Y la medición correcta no se pudo hacer en este pase: el clon es `--depth 1` y
no hay árbol padre** (`G54-1`). El `pase 55` clona con `--depth 50` o declara que
no puede.

📌 **Relación con `T401`** (probar el compuesto antes de declarar un cero): aquélla
decía que un cero medido sobre un acrónimo no es un cero; **ésta dice que un cero
PUBLICADO deja de ser cero.** La primera es un defecto de consulta; la segunda, de
reflexividad.


## T396 — El deber de publicar se cumple publicando un número cuya regla de recuento es discrecional del obligado, y ya hay código que mide cuánto vale esa discreción

**Signal strength: ★★★★★ · Timeline: ahora · Regiones: NA (medido en código) + APAC (admitido por el regulador)**

`ASM-21/blinkrate` (Apache-2.0, empujado 2026-12-15) mide sobre EIA Form 861 que
**el espacio de valores nacionales defendibles del SAIDI estadounidense de UN
año abarca 14,32x** combinando dos elecciones que nunca acompañan a la cifra
publicada: el umbral de *major event day* de IEEE 1366 y la regla de promediado.
Cuál de **las dos series que publica la EIA** se use para rankear **mueve la
mitad del campo de grandes utilities entre cuartiles**.

En la misma ventana temporal y sin relación entre ambos, el **AER** australiano
explica una caída de reclamaciones como *«a correction in Origin Energy's
recording and reporting of complaints»*.

🥇 **El mecanismo, ya nombrable: un deber de PUBLICAR sin un deber paralelo de
PUBLICAR EL CRITERIO produce una serie que no es comparable ni entre obligados
ni consigo misma en el tiempo.** El deber se cumple al 100 % y el dato no
sostiene ninguna decisión.

**Acción:** en toda propuesta de reporting regulatorio, el entregable que se
vende no es el panel sino **el libro de reglas de recuento versionado**. El panel
lo tiene ya cualquiera; el criterio no lo tiene nadie, y un regulador acaba de
escribir que lo echa en falta.

---

## T397 — En un deber de PUBLICACIÓN el software abierto vive del lado del LECTOR, no del obligado

**Signal strength: ★★★★★ · Timeline: ahora · Regiones: LATAM (6 de 7 bases) + EMEA (1)**

Medido en la puerta nº 26 con el canal atestado: **14 de 14 filas reales son del
lado lector** (raspadores, ETL, normalizadores, paneles, un servidor MCP y un
auditor del criterio). Las tres consultas del lado publicador
—`utility complaints register regulatory reporting`,
`electricity complaints quarterly report generator`,
`regulatory reporting utility complaints submission`— devuelven **0, 0 y 0**.

🥇 **Es la primera de 26 puertas en que el mercado abierto está en el ACREEDOR
del deber y no en el deudor.** La razón es económica y no técnica: el obligado
cumple remitiendo un fichero y no tiene incentivo a publicar la herramienta; el
lector necesita comparar y no tiene el dato normalizado, así que lo construye.

**Acción:** al entrar en un plano nuevo, **buscar primero del lado de quien
consume el deber**. Si el deber produce un artefacto público, la oferta abierta
estará ahí, y las consultas del lado del obligado devolverán cero aunque el
mercado exista.

---

## T398 — La unidad de licenciamiento desciende un nivel por pase, y el descenso termina en el FRAGMENTO

**Signal strength: ★★★★☆ · Timeline: ahora · Región: Global**

Tres pases consecutivos han encontrado la granularidad anterior demasiado gruesa
por exactamente un nivel: `pase 51` el par *(repo, uso)*; `pase 52` el par
*(directorio, uso)* con `chatwoot`; `pase 53` **el fichero**, con `ckan/ckan`
nombrando `ckan/lib/pagination.py` como BSD-3 dentro de una concesión AGPL.

🥇 **Y el propio CKAN enseña el escalón siguiente y último: la frase es
«contains PARTS of» y «PORTIONS of WebHelpers».** No es que el fichero sea BSD:
es que **parte del fichero** lo es. El descenso termina cuando la concesión
nombra bytes.

**Acción:** regla operativa, sin excepciones — **ningún veredicto escalar
describe un repo cuyo fichero de licencia contenga `portions`, `parts of` o
`contains`.** Y toda fila de esta flota cita `licencia | ruta | bytes | sha256₁₂`.

---

## T399 — La concesión puede recaer sobre el DERECHO DE BASE DE DATOS, y entonces la frontera copyleft va por el DATASET DE SALIDA

**Signal strength: ★★★★☆ · Timeline: ahora · Región: LATAM (medido) / EMEA (jurisdicción)**

Causa nº 8 de la sonda de licencias: **`DATABASE_RIGHT`**.
`victorfreiredeveloper/tarifas-aneel-odbl` sirve 25.278 B de **ODbL-1.0**, cuyo
preámbulo distingue expresamente el copyright de los *«specific rights that
cover databases»* del derecho europeo.

🥇 **El share-alike de la ODbL no contamina el código: contamina la BASE
DERIVADA.** En 26 puertas esta KB había aprendido a dibujar la frontera copyleft
por el binario y por el proceso. **Ninguna de las dos sirve aquí**, y es
precisamente el plano donde el entregable *es* un dataset.

**Acción:** en cualquier ingesta de dato abierto, publicar **dos veredictos por
fila**: `code_licence` y `data_terms`. Son cosas distintas y en este plano
divergen.

---

## T400 — La suciedad de un token no se transfiere entre canales, pero su NIVEL puede coincidir por causas distintas

**Signal strength: ★★★★☆ · Timeline: ahora · Región: Global**

El `pase 53` selló que `DEC` y `FEC` serían los tokens más sucios del plano y
acertó —**0/10 de precisión los dos**, con `total_count` de **566.102** y
**17.525**— pero **el mecanismo predicho era falso**. La colisión medida antes de
sellar era de **prosa castellana** (*DEClara*, *especíFICo*); la colisión real
del canal es de **inglés de software**: *deck*, *decimal*, *decompile*, y sobre
todo **Forward Error Correction**.

🥇 **Acertar el nivel sin acertar la causa es indistinguible del azar si no se
leen las filas.** La deuda 5 de `automotive` —*leer la fila de cabecera de toda
búsqueda ordenada por estrellas*— deja de ser higiene y pasa a ser **criterio de
validez de la predicción**.

**Acción:** ninguna afirmación de suciedad se publica sin la tabla de precisión
fila a fila que la sostiene.

---

## T401 — El compuesto «acrónimo + sustantivo llano» es el canal más limpio medido en esta casa; el acrónimo solo, el más sucio

**Signal strength: ★★★★★ · Timeline: ahora · Región: Global**

Medido en el mismo barrido, sin predecirlo:

| Consulta | `total_count` | Precisión |
|---|---|---|
| `DEC` | **566.102** | **0/10** |
| `SAIDI report` | **2** | 🥇 **2/2 = 100 %** |

El compuesto **no diluye** la colisión del acrónimo: **la elimina**, porque
*deck*, *decimal* y *forward error correction* no van seguidos de *report*. Y las
dos filas que devolvió son las dos mejores del plano en sus regiones
(`ASM-21/blinkrate` en NA, `madhuragamage/leco-performance-standards` en APAC),
ninguna de las cuales apareció en ninguna otra consulta.

**Acción:** para todo acrónimo sectorial, **probar siempre el compuesto con el
sustantivo del deber** (`report`, `register`, `statement`, `filing`) antes de
declarar un cero. Un cero medido sólo sobre el acrónimo no es un cero.

---

## T402 — «Modificado por X» no es sólo un escalar sobre una derogación parcial: es una INSTANTÁNEA

**Signal strength: ★★★★☆ · Timeline: ahora · Región: LATAM**

El `pase 52` descubrió que la **REN 1.174** (2026-10-27) modificó la **REN
1.000/2021** sin que ningún pase lo viera, y lo dejó como deuda publicada
(`G52-9`). Medido ahora: la 1.174 altera los **arts. 142, 166, 166-A, 167 a
167-C, 170 y el Anexo IV**, sobre apertura del mercado libre al Grupo A —
**ninguno de los artículos que este KB cita** (67, § 9º, rectificación de datos).
**Cero citas tocadas.**

🔴 Pero **dieciséis días después de la 1.174 llegó la Resolução 1.181
(2026-12-02)**, que también modifica la REN 1.000. 🥇 **La modificación más
reciente en el momento de medir no es la modificación más reciente.** Y la alarma
del `pase 52` era **de ámbito NORMA** mientras su objeto es **de ámbito
ARTÍCULO**: una alarma más gruesa que lo que vigila sólo puede dar falsos
positivos. **Cuarta aparición del mismo defecto de tipo —un escalar sobre una
realidad particionada— ahora en el instrumento y no en el dato.**

**Acción:** toda cita normativa viva de esta KB pasa a ser el triple
**(norma, artículo, fecha de consulta)**. Hoy ninguna fila lo cumple.

---

## T390 — Cuando el deber es de PROTECCIÓN AL CONSUMIDOR, la frase entrecomillada devuelve el corpus administrativo indio, no el del sector

**Segunda reproducción consecutiva, y una reproducción vale más que el hallazgo.**

El `pase 51` (`T385`) selló *«la capa agéntica de metrología legal es 0»*, acertó
en el sujeto y falló en el token: `"legal metrology"` devolvió **6 repos** del
deber **indio** de productos envasados, mientras la metrología **eléctrica** era
cero verdadero.

Este pase selló *«la capa agéntica de reclamaciones energéticas es 0»* y le pasó
lo mismo, más grande: `"grievance redressal" agent` devuelve **25 repos**, las
25 agénticas, las 25 sobre el deber, **0 de energía**, techo **1 ★**, **22 sin
licencia**.

🥇 **El mecanismo, ya nombrable:** un deber de protección al consumidor se
escribe en inglés administrativo, y **el mayor corpus del mundo de software en
inglés administrativo sobre deberes públicos es indio** —hackathons,
proyectos de fin de carrera y pilotos de distrito. Así que **cualquier consulta
de frase sobre un deber de consumidor cae en ese corpus antes que en el del
sector.** No es ruido: es un corpus real, de otro dominio, que responde a la
pregunta que se hizo y no a la que se quería hacer.

**Consecuencia operativa:** sobre un deber de consumidor, el eje de frase
necesita **siempre** un segundo término de sector (`energy`, `electricity`,
`utility`) **en la misma consulta**, y si con él devuelve 0, **ése es el cero
que se publica** — no el de la frase sola.

---

## T391 — La suciedad de un acrónimo no va con su rareza en prosa: va con su forma de cadena corta plausible como nombre de fichero

El `pase 51` midió (`T386`) que *el riesgo de colisión va con la POPULARIDAD DEL
TOKEN COMO CONCEPTO DE SOFTWARE y no con su longitud*: `grid`, `power` y `red`
salieron 0/10 siendo palabras enteras, y `pv` —dos letras— salió 1/10.

Este pase selló `CGRF` como **el token más limpio del plano** precisamente por
esa ley: `CGRF` (*Consumer Grievance Redressal Forum*) **no es un concepto de
software** y es rarísimo en prosa inglesa. Medido: **0 de 10**, y las diez filas
son computación gráfica (`CODESOLE/cgrf`, *«a very simple C graph visualization
program»*), un recomendador generativo (`minionerec-single-gpu`), carteras
personales y trabajos de asignatura.

🥇 **Luego la ley del `pase 51` es verdadera y NO ES SUFICIENTE.** Falta un
tercer predictor, que es el que gobierna aquí:

> **Una cadena de 3–5 caracteres alfanuméricos es un nombre de fichero, un prefijo
> de proyecto o unas iniciales plausibles para cualquiera, en cualquier dominio.
> Su rareza en prosa no la protege: la hace invisible al autor que la eligió.**

Es la **primera reproducción fuera de `automotive`** de su cuarto modo de fallo
de canal (`DADSS` → 48 repos de *Domain Alignment Dynamic Spectral and Spatial
Feature Fusion*; `EN 50436` → exactamente 1 y no implementa la norma).

**Regla:** un acrónimo de ≤5 caracteres **no se mide solo, nunca**. Se mide
pegado a su dominio (`CGRF electricity` → **1**) y se publica esa cifra.

---

## T392 — El sesgo «bajo por uno» en las cuentas selladas es de `automotive`, no de la flota

`automotive` p1091 registró: *«mis cuentas selladas en este plano salen BAJAS
POR UNO. Dos veces no es una ley y se anota para que una tercera se reconozca.»*
Y lo dejó como nominación abierta a la flota.

Este pase selló una cuenta —`P6`, *«la sonda gana una SÉPTIMA causa»*— y
encontró **exactamente una** causa nueva (`GRANT_BY_DELEGATION`), **con la
tentación de contar dos** (la variante circular de `peppermint`) y **con el
criterio publicado por adelantado para no hacerlo**: una causa nueva exige un
**mecanismo** nuevo de fallo; aquí el mecanismo es el mismo (la concesión vive
detrás de un puntero) y lo que cambia es si el puntero resuelve.

🥇 **La conclusión no es que la cuenta saliera bien: es que la cuenta salió bien
PORQUE EL CRITERIO DE RECUENTO ESTABA ESCRITO ANTES.** El `pase 51` selló una
causa y encontró dos; la diferencia entre aquel pase y éste **no es la
naturaleza del plano, es que esta vez el criterio precedió a la medición.**

⇒ **El sesgo se declara LOCAL de `automotive` y se cierra la nominación.** Y la
regla que queda es transversal: **toda predicción que sea una CUENTA tiene que
venir con su criterio de individuación en el mismo sobre.**

---

## T393 — En un corpus de PRODUCTO, `main` es la suposición equivocada por defecto

El `pase 50` registró la rama no estándar como una **causa** de fallo de la sonda
de licencias, ilustrada con `odoo/odoo` → `20.0`. Se leyó como una excepción.

Medido sobre los cinco mayores helpdesks abiertos, `default_branch` pedido a
`search/repositories` **antes del primer byte**:

| Repo | ★ | Rama por defecto |
|---|---|---|
| `chatwoot/chatwoot` | 41.627 | `develop` |
| `zammad/zammad` | 6.215 | `develop` |
| `freescout-help-desk/freescout` | 4.732 | **`dist`** |
| `osTicket/osTicket` | 4.031 | `develop` |
| `Peppermint-Lab/peppermint` | 3.154 | `main` |

🥇 **4 de 5.** Y en el mismo pase, `upperwal/OpenComplaintNetwork` → `master`
(su `LICENSE` da **404 en `main` y 200 en `master`**).

**La razón es estructural, no estadística:** estos repos son **productos con
disciplina de release**, y un producto publica desde una rama de integración.
Los corpus donde `main` sí es la suposición correcta son los de **investigación
y de curso** — y, en efecto, las 25 filas del eje agéntico de este plano están
**todas en `main`**.

> **Regla: antes de leer bytes, preguntá la rama. Y si el corpus es de producto,
> esperá que NO sea `main`.**

---

## T394 — Un conjunto de espejos tiene una dimensión de COBERTURA que el test de convergencia no puede ver

El `pase 51` tabuló cuatro espejos markdown del derecho federal alemán y midió
que **convergían byte a byte** en el § 9 MaStRV (1.744 B, `9ded8835b96f`),
separados por cinco años de versión. De ahí salió `T373`: *la convergencia mide
acuerdo, no vigencia*.

Este pase les pidió **otra** norma —el EnWG, misma forma de ruta— y midió:

| Espejo | `e/enwg_2005/index.md` |
|---|---|
| `bundestag/gesetze` | 🟢 **200 · 713.626 B · `2309e4241494`** |
| `Gesetze-fuer-KI/bundesrecht` | 🔴 404 |
| `legalize-dev/legalize-de` | 🔴 404 |
| `FlorianKirmaier/deutsche-gesetze` | 🔴 404 |

🥇 **Uno de cuatro.** ⇒ **Cuatro fuentes que coinciden al byte en una norma no
son cuatro fuentes: son una fuente y tres coincidencias, y para la norma
siguiente puede que ni siquiera sean una.**

🔴 **Y el agravante:** el único espejo que sirve el EnWG es **el mismo que el
`pase 51` midió con una versión cinco años vieja**, y su frontmatter **no trae
`stand`, ni `quelle`, ni `doknr`** ⇒ es de la clase **INDATADA** que `T374`
definió como la peligrosa *porque su caducidad es indetectable*.

⇒ **El § 111a se da por LEÍDO y su VERSIÓN por NO ESTABLECIDA** (`G52-1`).
El contenido está corroborado de forma independiente por búsqueda; **la
corroboración es del CONTENIDO y jamás de la VIGENCIA.**

---

## T395 — En un barrido de bytes, el nombre del fichero de salida es parte del instrumento

`raw.githubusercontent.com` devuelve, con código **404**, un cuerpo de **14
bytes** que dice `404: Not Found` (`sha256₁₂ d5558cd419c8`).

**Dos veces en este mismo pase** un bucle de `curl` reutilizó el fichero de
salida y dejó ese cuerpo donde debía ir una licencia. La primera estuvo a punto
de publicarse como *«`chatwoot/enterprise/LICENSE` son 14 B»* — que habría sido
una conclusión espectacular y falsa, porque el fichero real son **2.207 B de
licencia propietaria**.

🥇 **Las dos veces lo cazó el CONTEO DE BYTES, no el código HTTP**, porque el
código iba bien y el fichero iba mal.

📌 **Y es la otra mitad exacta de lo que midió `automotive` p1091:** allí GitHub
servía **200** desde una página blanda para un repo inexistente, y se concluyó
que la existencia no se decide con `curl -sI`. Aquí el 404 **sí** llega como 404
y aun así contamina, porque **el cuerpo se guarda igual que un acierto.**

> **Juntas, las dos mitades: ni el código de estado ni el cuerpo bastan por
> separado. La unidad mínima de evidencia es el PAR (código, digesto), y el
> digesto hay que compararlo contra el 404 conocido.**

Fijado en `compose/code/p52-complaint-clock/` con `is_raw_404_body()`, que
compara **digesto y no longitud**, más un control negativo (`b"Copyright 2026"`,
también 14 B) para que la comprobación no degenere en *«14 B ⇒ 404»*.

🔴 **Corolario con nombre propio:** un tercer `rc=128` de `git ls-remote` en este
pase **no era un control negativo**: era un nombre de repo que construí copiando
de **mi propia tabla truncada a 44 columnas**. ⇒ **Un ancho de columna es una
decisión de presentación hasta que alguien copia de la pantalla; entonces es una
fuente de datos.**

---

## 📏 Regla de recuento de esta serie, escrita (deuda 10 de `automotive` p1091)

`automotive` pagó once veces el recuento de su serie de tendencias antes de
escribir la regla. Esta casa la escribe **antes** de que haga falta:

> **Un identificador de tendencia de `energy` es una ocurrencia de `^## T<n>`
> al principio de línea en `intel/trends.md`. Nada más cuenta: ni las citas en
> prosa (`T373`, `T385`), ni los encabezados `###`, ni las menciones en otros
> ficheros.**

```sh
grep -o '^## T[0-9]\+' intel/trends.md | sort -u | wc -l     # identificadores distintos
grep -o '^## T[0-9]\+' intel/trends.md | grep -o '[0-9]\+' | sort -n | tail -1   # máximo
```

Medido contra `HEAD:intel/trends.md` **antes** de este pase: **367
identificadores distintos** en **376 encabezados** (⇒ **9 encabezados repiten un
identificador ya usado**, defecto preexistente, `G52-8`), máximo **`T389`**.
Este pase añade **`T390`–`T395`**, seis, y deja el máximo en **`T395`**.

⚠️ **La discrepancia 376 vs 367 se publica sin resolver**: corregirla exige
renumerar encabezados históricos, que es reescribir un fichero append-only.
**Se nomina, no se hace al vuelo.**

## T384 — La frase entrecomillada y la AND-de-palabras no son una jerarquía: son preguntas distintas

`automotive` pase 45 (`N404`) encontró que `repo:esmini/esmini "minimum risk"` daba
**0** y `repo:esmini/esmini minimum risk` daba **6**, y concluyó: *«el regulador
escribe PROSA y el programador escribe SÍMBOLOS, así que la frase entrecomillada
es la forma débil»*.

**Este pase lo midió al revés y en otro plano.** El `pase 26` declaró **cero
agéntico** en continuidad de suministro con **cinco consultas AND-de-palabras**.
Re-medido:

| Eje | Consulta | `total_count` | Agénticos del plano |
|---|---|---|---|
| **frase entrecomillada** | `"outage management" agent` | **3** | 🥇 **3** |
| AND-de-palabras | `grid operator copilot LLM` | 0 | 0 |
| AND-de-palabras | `utility outage chatbot agent` | 0 | 0 |
| fragmento de símbolo | `OutageManagementSystem` | 1 | 0 (no es agéntico) |
| fragmento de símbolo | `SAIDI` | **1.154** | 0 (`SaiDict` 1.219 ★, `saidit`, `Saidia`) |
| fragmento de símbolo | `outage_management` | 283 | 0 nuevos (re-encuentra el ya conocido) |

📌 **Aquí la frase es la forma FUERTE.** ⇒ **`N404` se lee como una jerarquía y
es una INDEPENDENCIA**: cada forma indexa algo distinto —la frase exige
adyacencia, la AND exige co-ocurrencia en cualquier campo, el símbolo exige una
subcadena— y **ninguna domina a las otras.** La regla operativa no es *«usa
símbolos»*: es **«corre las tres y declara cuál ganó»**.

🔴 **Y la razón por la que esto importa más que un detalle de método:** esta KB
ha cerrado planos enteros como «cero suministro abierto» midiéndolos con **una
sola forma**. Cada uno de esos ceros es ahora **sospechoso**, y el `pase 26` es
el primero que cayó.

## T385 — Un mismo término legal inglés nombra dos deberes sin relación en dos regiones, y cada corpus es invisible al vocabulario del otro

*«Legal metrology»* en la India nombra las **Packaged Commodities Rules**
(etiquetado de envases y fichas de e-commerce); en Alemania nombra la
**calibración del contador**. Medido: `"legal metrology"` → **6 repos agénticos,
los 6 de la lectura india**; `eichrecht` → **14 repos, 10/10 del plano
eléctrico**, y **cero solapamiento**.

📌 La KB ya tenía `T10` (*«los gaps eran gaps de vocabulario»*), pero aquello era
**dentro de un idioma** (sinónimos de dominio). Esto es otra cosa: **dos sistemas
jurídicos usando el MISMO término inglés para deberes distintos.** ⇒ Una consulta
en el idioma «correcto» no sólo deja fuera un corpus: **devuelve un corpus lleno,
plausible y equivocado**, que es mucho peor que devolver cero.

## T386 — El riesgo de colisión de un token va con su popularidad como CONCEPTO DE SOFTWARE, no con su longitud

Sellé en el sobre que `pv` sería el token más sucio del censo *porque dos letras
colisionan por construcción*. **Medido: `pv` 1/10; `grid`, `power` y `red`
0/10 — las tres, palabras inglesas enteras.**

| Token | Largo | Precisión | Por qué |
|---|---|---|---|
| `grid` | 4 | **0/10** | Primitiva de UI de primera clase (`ag-grid`, `handsontable`, `react-grid-layout`) |
| `power` | 5 | **0/10** | Adjetivo (*powerful*, *powered by*) |
| `red` | 3 | **0/10** | Prefijo de producto (`redis`, `redux`, `redash`) |
| `pv` | **2** | **1/10** | Homónimos **nicho**: Proxmox, *page views*, *persistent volume*, 「PV」 japonés |
| `smart meter` | 11 | 🥇 **9/10** | Dos palabras ⇒ exige adyacencia |
| `eichrecht` | 9 | 🥇 **10/10** | Término jurídico de un solo sistema |

⇒ **«Corto ⇒ sucio» queda refutado; «palabra común del software ⇒ sucio»
sobrevive.** Y el corolario operativo: **añadir una palabra al token vale más que
buscar un token raro** (`smart meter` 9/10 contra `grid` 0/10).

🥇 **Esto afina `T383` y la clase `brand` del `pase 49` de `automotive`**, que ya
había descubierto que la acuñación de marca no predice nada y que lo que predecía
era **la rareza de la cadena**. **La rareza no es la longitud: es la ausencia de
un homónimo POPULAR.**

## T387 — Un veredicto de licencia no es un escalar: es una función de (repo, uso pretendido)

La especificación OCMF está bajo **CC BY-ND 4.0**. Para la pregunta *«¿puedo
implementar el formato?»* el veredicto es **verde**; para *«¿puedo publicar una
variante de la especificación?»* es **rojo**. **El mismo byte, dos respuestas.**

⇒ La sonda de dos estados de esta KB (*hay concesión / no hay concesión*) **no
puede expresar ninguna de las dos**. El `pase 50` ya había añadido un tercer
estado (`NOT_LICENSABLE`); éste añade el cuarto (`NO_DERIVATIVES`) **y un eje
nuevo que no es el veredicto sino el CÓMO**: `AS_FULL_TEXT`, `BY_REFERENCE`
(el fichero cita la licencia), `IN_ARTEFACT` (vive dentro del documento),
`ABSENT`.

📌 **Es la misma forma que `T379`** (*un control negativo es propiedad del par
(token, canal)*): **dos pases seguidos descubriendo que algo que esta casa
trataba como propiedad de un objeto es en realidad una relación entre dos.**
Implementado y probado: `compose/code/p51-metrology-gate/`, `PASS=32 FAIL=0`.

## T388 — Donde la ley exige un registro verificable nace software abierto; donde exige un certificado, no

Contraste medido en el mismo plano y el mismo día:

| Región | Cómo se prueba la medida | Software abierto del deber |
|---|---|---|
| **EMEA** (DE) | **Registro firmado que el cliente verifica** (MessEG/MessEV + OCMF) | **11 repos**: verificador de referencia, 6 de Chargy, 5 parsers |
| **North America** | **Certificado de laboratorio** (NIST HB 44 § 3.40 + NTEP/CTEP) | **Ninguno del deber.** `C12.19` tenía 2 repos (`pase 39`) |

📌 **Generaliza `T375`/`pase 40`** (*«donde el deber es una etiqueta, no nace
software abierto, porque no hay infraestructura que operar»*). La forma general:
**el software abierto de cumplimiento nace cuando el deber obliga a PRODUCIR UN
ARTEFACTO COMPROBABLE POR UN TERCERO.** Un certificado lo emite un laboratorio
acreditado y no hay nada que verificar en casa; un registro firmado hay que
poder comprobarlo, y eso **requiere un verificador que alguien tiene que
escribir**.

⇒ **Consecuencia de dimensionado, y es la que evita el error más caro del plano:**
el mismo deber nominal pide **producto de software** en EMEA y **producto de
servicios con expediente** en North America. **Trasladar la propuesta europea a
una cuenta norteamericana es sobredimensionamiento**, igual que concluyó el
`pase 40` con el sustrato Tractus-X.

## T389 — Hay un deber en este plano que el texto plantea como un cálculo estadístico, y es el único en 24 puertas

**§ 35 MessEV**: la autoridad prolonga la Eichfrist de un **lote** de contadores
*«nach anerkannten statistischen Grundsätzen»*, determinando **tamaño y
selección aleatoria de la muestra**. Un operador con cientos de miles de
contadores de 8 años de Eichfrist (Anlage 7 Nr. 6.3 y 6.7) **no los sustituye:
muestrea**.

📌 **Las 23 puertas anteriores pedían operar un registro, conectar, ensayar,
reportar o conservar. Ésta pide RESOLVER UN PROBLEMA**, y el entregable —lote,
dimensionado, muestreo, decisión, expediente defendible— es exactamente lo que un
estudio sabe construir y un operador no quiere construir. **`Receta 215`.**

## T1 — La red es el cuello de botella de la IA, no su beneficiaria

La inversión no viene de "digitalizar la energía" sino de que los datacenters de IA rompieron la
planificación eléctrica. Un datacenter tarda **1–2 años** en construirse; una ampliación de red
**5–10** (IBM). Gartner proyecta el consumo eléctrico de datacenters creciendo **~26-27 % en 2026**
hasta **132 GW**. BofA calcula que la demanda **excede en +100 GW** las adiciones planificadas hasta
2030. Consecuencia medible: la **confiabilidad desplazó al net zero** como principal preocupación
del sector (encuesta National Grid Partners), y la capacidad de gas planificada subió de **11,1 % a
18,1 %** del mix entre 2024 y 2026.

## T2 — Los operadores de red se volvieron proveedores de open source

El cambio estructural más útil para Globant: **RTE (Francia) y Alliander (Países Bajos) publican su
software de producción**. `Grid2Op` y `powsybl` (RTE), `power-grid-model` (Alliander), `openSTEF`
(LF Energy) son todos **MPL-2.0** — copyleft por archivo, enlazable sin contaminar el producto.
El núcleo técnico de red dejó de ser el activo diferencial de los vendors; el diferencial pasó a la
integración y a la capa agéntica.

## T3 — MCP se volvió el protocolo de integración de la ingeniería energética

En los últimos meses apareció una capa de servidores MCP que exponen herramientas de ingeniería
reales a los agentes, no demos:

- `Power-Agent/PowerMCP` (MIT, 238 ★) — software de sistemas de potencia (PowerWorld y otros).
- `LBNL-ETA/EnergyPlus-MCP` (BSD modificada, 130 ★) — **35 tools** sobre modelos EnergyPlus:
  cargar/validar IDF, inspeccionar zonas y schedules, modificar cargas, correr simulación, graficar.
- `open-energy-transition/pypsa-mcp` (MIT, 74 ★) — PyPSA para LLMs.

El patrón es consistente: **el agente no reimplementa el solver, lo conduce**. Es la misma lección
que esta KB registró en automotive (el `reason` del agente se loguea para el operador y nunca llega
al actuador).

## T4 — Existe un stack agéntico energético completo y es todo MIT

`Power-Agent` (Harvard SEAS) publicó en pocos meses cinco piezas coordinadas: **PowerMCP** (238 ★),
**PowerSkills** (81 ★), **PowerFM** (59 ★, foundation models), **PowerAgentBench** (50 ★) y
**PowerWF** (44 ★, workflows). Que exista un **benchmark** (`PowerAgentBench`) junto a las
herramientas es la señal de madurez: la categoría pasó de demo a evaluable. Precedente directo de la
categoría "assurance-as-code" que esta KB detectó en automotive.

## T5 — Regulación: tres regímenes divergentes, tres servicios distintos

- **EMEA**: hoja de ruta **COM(2026) 501** (junio 2026) con foundation models de red y ~**EUR 75 M**
  para 2026-2027; obligaciones de alto riesgo del AI Act desde el **2 de diciembre de 2027**
  (Reglamento (UE) 2026/1744); **BNetzA** supervisa IA en Alemania desde el **29 de julio de 2026**.
  Gestión de red y load forecasting se tratan como alto riesgo → **cumplimiento es el producto**.
- **North America**: FERC emitió el **18 de junio de 2026** *show-cause orders* a **PJM, MISO, SPP,
  CAISO, ISO-NE y NYISO** con **60 días** para reformar interconexión de cargas grandes. **Sin regla
  nacional única** → **seis marcos divergiendo** = consultoría por jurisdicción.
- **APAC**: **NDRC + NEA de China** emitieron en **diciembre de 2025** guía sobre IA en planificación,
  equipamiento, operación y seguridad de red — la política pública más explícita del mundo en el tema.
  El resto de APAC regula al *deployer*, con aplicación desigual.

## T6 — El datacenter como activo de red (y como objeto simulable)

La flexibilidad de carga pasó de concepto a línea de negocio: un estudio comisionado por Duke indica
que cargas flexibles de datacenter evitarían decenas de miles de millones en plantas nuevas. Ya hay
herramienta open source específica: **`dos-group/vessim`** (MIT, 103 ★) simula sistemas energéticos
de datacenter —carbono, batería, PV on-site— y **`hubblo-org/scaphandre`** (Apache-2.0, 2019 ★) mide
consumo de cómputo real. Combinados permiten cuantificar una oferta de flexibilidad con datos
propios en lugar de supuestos.

## T7 — Movilidad eléctrica es donde está la masa crítica real de la comunidad

`evcc` tiene **7638 ★ y 1649 forks** — más tracción que todo el resto del ecosistema energético
open source de esta KB junto. `SteVe` (1151 ★) y `mobilityhouse/ocpp` (1052 ★) lo acompañan. Si un
engagement necesita demostrar velocidad con comunidad detrás, el vertical de carga de EV es el que
tiene base probada.

## T8 — Advertencia de método: el dato de mercado de este sector no es confiable, el de adopción sí

Las estimaciones de "AI in energy" para 2026 van de **USD 7,86 B** a **USD 12,53 B** según
consultora (~1,6× de spread). En cambio son verificables: **78 %** de líderes de innovación de
utilities estadounidenses usando IA para gestionar demanda, **>200 M** de medidores aprobados en
India, **19,5 GW** subastados en Brasil, **6** operadores bajo orden de FERC. **Citar adopción, no
tamaño de mercado.**

## T9 — El perfil de licencia cambia por subsector, no por tecnología

Es el hallazgo más accionable del segundo pase del 2026-11-20. No existe "la licencia del sector
energético": hay cuatro regímenes, y cada uno impone una arquitectura distinta.

| Capa / subsector | Licencia dominante | Ejemplos verificados | Qué obliga |
|------------------|--------------------|----------------------|------------|
| Agentes y servidores MCP eléctricos | **MIT** | `Power-Agent/*`, `pypsa-mcp`, `idfkit-mcp` | Nada: empotrable en producto de cliente |
| Modelado y análisis eléctrico | **MIT / BSD-3 / Apache-2.0** | `PyPSA`, `pandapower`, `pandapipes`, `pvlib`, `calliope`, `oemof-solph`, `OpenOA`, `rdtools` | Atribución |
| Plataformas EMS / SCADA / IoT | **AGPL / GPL** | `openremote`, `json-scada`, `SteVe` | Aislar detrás de API; cláusula de red en AGPL |
| **EMS con licencia partida** | **EPL-2.0 (Edge/Backend) + AGPL-3.0 (UI)** | `OpenEMS` — ver pase 14 | **Lo que se empotra es EPL-2.0: sin cláusula de red.** Sustituir o aislar sólo la UI |
| **Upstream de petróleo y gas** | **GPL-3.0, sin excepción encontrada** | `OPM/opm-simulators`, `equinor/ert`, `equinor/webviz-subsurface` | **Mismo tratamiento que SCADA: proceso aparte** |

Y dos casos que no entran en ninguna casilla y por eso son los peligrosos:

- **`gridlab-d`** (221 ★): licencia **escrita a medida por Battelle** ("GridLAB-D License v5.3"),
  permisiva en el permiso pero con cláusula de nombre más amplia que BSD, derechos del gobierno de
  EE. UU. cuyo término "se identifica consultando a Battelle o al DOE", y **ausente de OSI y SPDX**.
  Un gate de compliance la marcará como desconocida.
- **`pypsa-earth`** (384 ★): **AGPL-3.0-or-later** declarada sólo en una línea SPDX del `README`.
  Es el único modelo energético con cobertura LATAM/APAC de fábrica, y es copyleft de red.

**Implicación para una propuesta**: la pregunta "¿qué licencia tiene el open source de energía?" no
tiene respuesta. La pregunta correcta es **"¿en qué capa vamos a tocar código?"**, y se responde
antes de estimar.

---

## T10 — Los gaps de esta KB eran, en parte, gaps de vocabulario

El pase anterior declaró vacías tres categorías. El segundo pase las encontró llenas **cambiando los
términos de búsqueda**, no esperando que apareciera software nuevo:

| Categoría | Consulta que fallaba | Consulta que funcionó | Resultado |
|-----------|----------------------|-----------------------|-----------|
| Mercados eléctricos | `energy trading agents` | `topic:electricity-market`, nombre del proyecto (`ASSUME`) | `assume` (MIT, 128 ★), `elecsim` (MIT, 61 ★), `hass-entso-e` (Apache-2.0, 280 ★) |
| O&M renovable | `wind turbine SCADA machine learning`, "mantenimiento predictivo" | **`operational assessment`**, `degradation`, y por organización (`NatLabRockies`, `pvlib`) | `OpenOA` (BSD-3, 259 ★), `rdtools` (MIT, 190 ★), `pvanalytics` (MIT, 145 ★) |
| Gemelo digital de distribución | `distribution digital twin` | `topic:opendss`, `GridLAB-D`, `VOLTTRON` por nombre | 5 repos reales, uno con licencia no OSI |

**La lección, y es de método, no de energía**: cuando una categoría aparece vacía, el primer sospechoso
es el vocabulario propio, no la ausencia del software. "Mantenimiento predictivo" es término de
*vendor*; el dominio lo llama *operational assessment*. Buscar con la palabra del folleto devuelve
cero y parece un hallazgo.

**Lo que sí sigue vacío, ahora delimitado con precisión**: no falta el *modelado* de mercados —falta
la **ejecución**. Ningún repo open source coloca ofertas en un mercado mayorista real. El límite está
entre simular y operar, no en el dominio entero.

---

## T11 — En LATAM apareció evidencia institucional, no sólo individual

Hasta este pase, la credencial LATAM de esta KB era `json-scada` + `OSHMI`: ~1.000 ★ combinadas,
**de un solo desarrollador** brasileño. Sigue siendo un hallazgo real, y sigue siendo un solo autor.

Lo nuevo es de otra naturaleza: **XM S.A. E.S.P.**, operador del Sistema Interconectado Nacional de
Colombia y administrador del mercado, publica
[`API_XM`](https://github.com/EquipoAnaliticaXM/API_XM) bajo **MIT**, con el copyright corporativo en
el `LICENSE` (75 ★, push 2026-11-10), y mantiene un org con histórico de datos actualizado al
**2026-11-19**.

**Por qué es una categoría distinta y no "un repo más"**: ante un comité de compras de una utility,
"el operador del sistema publica esto bajo MIT" es un argumento de procedencia que un repo de autor
individual no puede dar, por bueno que sea el código. Y hay demanda visible aguas abajo: ya existen
proyectos personales de agentes sobre esa API (`energyagent-colombia`, **sin licencia**;
`tablero-xm`, push 2026-11-20). Demanda sin oferta profesional es exactamente el hueco donde entra
un studio.

**Precisión que evita sobrevender**: el gap LATAM se cierra para **Brasil** y **Colombia**. Para
**Argentina, Chile y México** se buscó por institución (CAMMESA, Coordinador Eléctrico Nacional,
CENACE) y por término de dominio en español y portugués: **cero repos institucionales con tracción**.

---

## T12 — El techo de verificación ya no es la API: es la red

Tres pases consecutivos registraron "no se pudo verificar X". Este pase midió **por qué**, y el
resultado cambia lo que la KB debe prometer:

| Canal | Estado hoy | Consecuencia |
|-------|-----------|--------------|
| `gh api search/repositories` (`q=repo:owner/name`) | ✅ funciona | Única vía fiable a licencia/stars/forks/push |
| `raw.githubusercontent.com` | ✅ 200 | Licencias resolubles leyendo el archivo |
| `github.com` / `api.github.com` vía curl | ✅ **200** (el pase anterior registró 403) | La restricción anterior era de la sesión, no del sitio |
| `gh api repos/{owner}/{repo}` | ❌ 403 | La sesión sólo alcanza sus repos configurados |
| `huggingface.co`, `gitee.com`, `eur-lex.europa.eu`, `utilitydive.com` | ❌ **403 del proxy** | Política de red, **no** "no resuelve" |
| Fetch directo de páginas (`arxiv.org`, `oati.com`, `twobirds.com`) | ❌ fallo DNS/allowlist | Prensa y papers sólo llegan como *snippet* |

**Lo que esto obliga a decir en voz alta:**

1. **Las licencias de pesos de modelos no son verificables desde aquí.** Séptimo pase consecutivo.
   No es "todavía no se encontró": es **inalcanzable** por política de red. No afirmar nada sobre
   modelos descargables.
2. **La hipótesis "los repos energéticos chinos están en Gitee" no es testeable.** Dejar de
   repetirla como explicación del gap APAC: es una conjetura, no un hallazgo.
3. **Las fechas del AI Act no se pueden verificar contra el Diario Oficial.** El pase anterior pidió
   esa verificación; es imposible en este entorno. Lo honesto es "concordancia de nueve fuentes
   secundarias", y así queda registrado.
4. **Lo verificado de primera mano en esta KB es, sin excepción, lo que vive en GitHub.** Todo lo
   demás es secundario y está marcado como tal.

---

## T13 — La capa agéntica energética tiene dos geografías y dos licencias

El hallazgo estructural del tercer pase. No hay *un* stack agéntico energético open source: hay dos,
y la diferencia no es técnica sino de origen y de licencia.

| | North America | EMEA |
|---|---|---|
| **Quién lo construye** | Universidad (Harvard SEAS, Power & AI Initiative) | Operadores de red (RTE, Alliander) bajo LF Energy |
| **Licencia** | **MIT**, sin excepción | **MPL-2.0**, sin excepción |
| **Piezas** | `PowerMCP`, `PowerSkills`, `PowerWF`, `PowerFM`, `PowerAgentBench` | `Grid2Op`, `ExpertOp4Grid`, `power-grid-model-ai`, `operatorfabric-core`, `PowSyBl`, `openSTEF` |
| **Tracción** | 44–238 ★ | 1–494 ★ |
| **Qué asume** | El agente razona sobre herramientas de ingeniería | El agente **propone a un operador humano** que acepta |

La segunda fila es la que cambia un presupuesto. MPL-2.0 es copyleft **por archivo**: se enlaza
desde código propietario sin contaminar el producto, pero las modificaciones a los archivos MPL que
se distribuyan hay que publicarlas. Entregable de integración, sin problema; entregable de marca
blanca con el motor modificado y cerrado, no.

La cuarta fila es la que cambia una arquitectura. El stack europeo trae `operatorfabric-core`: una
sala de control donde la recomendación del agente espera aceptación humana trazable. El americano no
tiene equivalente. Para un TSO —que nunca permite ejecución automática de maniobras— esa pieza no es
opcional, y su ausencia es la razón por la que muchas demos agénticas de red no llegan a piloto.

## T14 — La KB sabía modelar la red y no sabía modelar el activo

Durante dos pases esta KB barrió agentes, mercados, O&M, planificación y gemelo digital. Todas son
capas de **sistema eléctrico**. Ninguna preguntaba qué ocurre dentro de una batería, una turbina o
un reactor. No era un gap declarado: era un gap invisible, que es peor, porque el silencio parece
cobertura.

Doce repos permisivos lo cubren (ver `repos/foundations.md`), y el mayor —**`PyBaMM`, BSD-3,
1.737 ★ y 845 forks**— tiene más derivación que cualquier repo que la KB tuviera en su núcleo.

Por qué importa comercialmente: las preguntas que hoy traen los clientes —dimensionar un BESS,
garantizar capacidad a 10 años, evaluar second-life, optimizar wake steering de un parque, decir si
un proyecto cierra— **no se responden con un modelo de flujo de potencia**. Se responden con
`PyBaMM`, `OpenFAST`, `floris` y `SAM`. Tener sólo la capa de red significaba poder conversar sobre
la red y no sobre el activo que el cliente compró.

Corolario regulatorio con efecto inmediato en APAC: si Singapur, Malasia y Corea exigen plan de
baterías y vertido para aprobar un datacenter, el dimensionamiento de BESS deja de ser ingeniería de
detalle y pasa a ser **requisito de permiso**. Esa es una puerta de entrada, no un entregable menor.

## T15 — El open source energético se está institucionalizando, y todavía no es código

Tres movimientos en un trimestre, todos de instituciones y ninguno con base de código utilizable
hoy desde este entorno:

- **OpenGrid** (Linux Foundation, oct-2026): infraestructura abierta para planificación de red, con
  Breakthrough Energy GRIDS y Google.org. Buscado en GitHub: **no localizado un repo con código**.
- **CommonGrid** (Texture, 25-sep-2026): registro abierto y editable de la infraestructura eléctrica
  de EE. UU., bajo **Open Database License** — licencia de **datos**, no de software. La distinción
  importa: ODbL impone obligaciones de *share-alike sobre la base de datos derivada*, que es un
  análisis legal distinto al de una licencia de código.
- **AINETUS** (LF Energy / AI4REALNET, ~jun-2026): éste **sí** tiene código, y este pase lo localizó
  en la organización `ainetus` (MPL-2.0, activa esta semana). El pase anterior lo conocía sólo por
  prensa.

Lectura para una propuesta: anunciar que "existe OpenGrid" no es lo mismo que poder construir sobre
él. De los tres, sólo AINETUS es hoy una dependencia real. Conviene seguir los otros dos sin
comprometerlos en alcance.

## T16 — Lo que la IA consume ya es parte del alcance de un proyecto de IA energética

`mlco2/ecologits` (MPL-2.0, 363 ★) mide el consumo y la huella de las llamadas a LLM por API. Se
registra porque cierra un círculo incómodo y cada vez más auditado: un agente que optimiza una red
tiene a su vez un coste energético, y en un encargo de sostenibilidad el cliente va a preguntar por
él. Tenerlo instrumentado desde el inicio es más barato que justificarlo al final.

## T17 — Apareció la capa de modelo: foundation models de red, permisivos y corporativos

Los pases 1–3 describieron una arquitectura agéntica con un hueco en el medio: servidores MCP para
razonar sobre herramientas, entornos RL para entrenar, sala de control para aceptar — pero ningún
**modelo preentrenado del dominio**. En este pase aparece, con tres señales que no se habían dado
antes juntas:

1. **Respaldo corporativo**: `microsoft/GridSFM` (MIT, 177 ★) — *Small Foundation Models for the
   Power Grid*, publicado por Microsoft en abril de 2026.
2. **Herramientas de entrenamiento, no sólo pesos**: `gridfm/gridfm-datakit` (Apache-2.0, 170 ★)
   genera los datos de flujo de potencia y `gridfm/gridfm-graphkit` (Apache-2.0, 113 ★) entrena y
   hace fine-tuning del GNN fundacional. Son un par, diseñado para usarse en secuencia.
3. **Una vara de medir**: `emarche/RL2Grid` (MIT, 58 ★), benchmark estandarizado de agentes RL en
   entornos de red realistas.

**Por qué es un cambio de fase y no un repo más**: hasta ahora, proponer IA de red significaba
entrenar desde cero con datos del cliente — meses, y riesgo de que no converja. Con esta capa, el
punto de partida es *fine-tuning*. Cambia la forma de la propuesta: fase de evaluación corta sobre un
modelo existente, en lugar de un proyecto de investigación.

⚠️ **Y el límite, dicho con la misma claridad**: 58–177 ★. `GridSFM` no tiene push desde julio de
2026. Es una categoría **naciente**: vía de evaluación técnica, no base de producción. La relación
fork/star de `gridfm-graphkit` (0,36, la más alta de la capa agéntica de esta KB) indica que se está
usando de verdad, pero por decenas de equipos, no por cientos.

## T18 — La verificación del ahorro es la pieza comercial, y estaba ausente de esta KB

De todo lo encontrado en cuatro pases, la combinación con el camino más corto a factura **no es
agéntica**:

- `opendsm/opendsm` (**Apache-2.0**, 244 ★, 76 forks, creado en 2016, linaje OpenEEmeter/CalTRACK)
  implementa los **métodos estándar** de consumo normalizado (NMEC) y ahorro medido.
- `FlexMeasures/flexmeasures` (**Apache-2.0**, 217 ★, LF Energy) decide **cuándo** mover la carga.

El patrón habitual —"ponemos IA a optimizar y el cliente ahorra"— se cae en la primera auditoría,
porque el ahorro no es demostrable con un método que el regulador o el CFO acepten. `FlexMeasures`
decide, `opendsm` certifica. Ambas permisivas y empotrables en entregable cerrado.

**La lección de método**: esta KB pasó tres pases buscando *agentes* y se le escapó la capa que hace
cobrable lo que los agentes optimizan. Un gap de vocabulario otra vez (T10), pero de vocabulario
**comercial**: `NMEC`, `measurement and verification`, `CalTRACK` — no `AI` ni `agent`.

## T19 — Las estrellas de GitHub ya se compran en este sector

Hallazgo nuevo y directamente accionable. Dos repos de forecasting de carga eléctrica, misma cuenta:

| Repo | ★ | Forks | Issues |
|------|---|-------|--------|
| `KEV0143/Comparative-analysis-of-hourly-load-forecasting-...` | 1764 | **0** | 0 |
| `KEV0143/Adaptive-forecasting-of-electricity-consumption-...` | 1627 | **0** | 0 |

Habrían encabezado la tabla de forecasting de esta KB por un factor de 7 sobre el siguiente. La
relación fork/star del resto de la KB va de **0,10 a 0,75**; una de **0,00** con cuatro cifras de
estrellas no describe adopción.

**Regla operativa**: ante >1000 ★, comprobar `forks_count` y `open_issues_count` **antes** de escribir
la fila. `stars` es el único campo de la API que se puede comprar — `forks` e `issues` exigen que
alguien use el código. Este es el primer pase de esta KB que documenta el problema en el sector
energético, y conviene asumir que no son los dos únicos.

## T20 — "Sin licencia" es una categoría bloqueada, distinta de una categoría ausente

El tercer pase estableció que `NOASSERTION` se resuelve leyendo el `LICENSE` crudo. Este pase
encuentra el caso peor: repos **sin archivo de licencia en ninguna rama**. Sin concesión expresa, el
código está bajo copyright exclusivo del autor y **no es utilizable**, por público que sea el repo.

El caso que más cuesta: **`douyimin/GEM`** — *Geological Everything Model 3D*, foundation model
promptable de subsuelo, zero-shot. Es el único foundation model de subsuelo encontrado en cuatro
pases, resuelve exactamente lo que pediría un cliente de O&G, y es intocable. Igual
`xingyuz-phd/Generic-EMT-Modeling-of-Data-Center-Load` (modelo EMT de carga de datacenter, el objeto
central de T1/T6) y `ames-market/AMES-V5.0` (test bed de mercado mayorista RTO/ISO).

**Acción barata y concreta para el próximo pase**: abrir issue pidiendo licencia explícita en los
tres. Son repos académicos de decenas de estrellas; sus autores suelen responder. Es la diferencia
entre tres categorías bloqueadas y tres disponibles, por el coste de tres issues.

Caso aparte: **`pnoker/iot-dc3`** (1273 ★, runtime IIoT con 36 protocolos) usa una **licencia propia**,
*"IoT DC3 License Notice, Version 2026.5"* — ni OSI ni SPDX. Un gate automático de compliance la
marcará como desconocida, igual que `GridLAB-D` (T9).

## T21 — El subsector de O&G no es "todo GPL": era un artefacto de la muestra

El tercer pase concluyó que el upstream de petróleo y gas open source es **100 % GPL-3.0** y que por
tanto hay que tratar el simulador como sistema de registro aislado. **La conclusión de licencia era
falsa**, aunque el consejo arquitectónico siga siendo prudente:

- `sintefmath/JutulDarcy.jl` — **MIT**, 170 ★, 46 forks: simulación de yacimiento (Darcy multifásico,
  multicomponente) en Julia, de SINTEF. **La alternativa permisiva a OPM Flow.**
- `GeoBrain-Project/GeoBrain` — **Apache-2.0**, 88 ★: plataforma **diferenciable de extremo a extremo**
  para modelado integrado de subsuelo. Diferenciable significa que el modelo aprendido se acopla
  *dentro* del lazo físico, no al lado.
- `douyimin/CIG-bench` — **MIT**, 66 ★: benchmark de interpretación de imagen de subsuelo con IA.

**La lección de método, que es la misma de T19 y T10**: una conclusión de *categoría* ("este
subsector es copyleft") sacada de 3–4 repos es una conclusión sobre la muestra, no sobre el mundo. Si
un pase declara una propiedad de un subsector entero, el siguiente debe intentar refutarla
explícitamente. Este pase lo hizo y la refutó.

## T22 — La KB sabía simular los mercados y no sabía leerlos

Cuatro pases catalogaron 147 repos: modelado de red, optimización, expansión de capacidad,
simulación de mercados, entornos RL, servidores MCP, *foundation models*. Faltaba la capa que un
encargo necesita el **primer día**: bajar precio, carga y generación reales del operador.

Lo que faltaba no era marginal ni oscuro:

- [`fboerman/entsoe-py`](https://github.com/fboerman/entsoe-py) — **MIT**, **745 ★**, 270 forks,
  creado en 2017, 11 issues abiertas. **El repo con más estrellas que esta KB ha añadido en cinco
  pases.**
- [`gridstatus/gridstatus`](https://github.com/gridstatus/gridstatus) — **BSD-3-Clause**, 456 ★,
  los siete ISO/RTO de EE. UU. con una sola interfaz.

**Diagnóstico:** los pases anteriores buscaron por **función** (`forecasting`, `optimization`,
`DERMS`, `agent`) y nunca por **fuente de datos**. Es la confirmación más cara de T10 ("los gaps eran
gaps de vocabulario"), porque el hueco estaba en la categoría más elemental de todas y llevaba nueve
años tapado a la vista.

**Regla operativa para el próximo pase:** antes de buscar por capacidad, buscar por **el nombre del
operador y del dato** — `ENTSO-E`, `ISO`, `RTO`, `SCADA`, `AMI`, `CGMES`, `settlement`, `tariff`.

## T23 — MPL-2.0 nombra la AGPL dentro de su propio texto, y eso rompe la verificación por `grep`

Hallazgo de método, con consecuencia directa sobre el valor de esta KB.

Un detector de licencias por lectura del archivo crudo marcó `energnn/energnn` como **AGPL-3.0**. La
API de GitHub decía **MPL-2.0**, y la API tenía razón: la cláusula **1.12** de la MPL-2.0 define
"Secondary Licenses" **nombrando** GPL-2.0, LGPL-2.1 y **AGPL-3.0**. Cualquier `grep` de *"GNU
Affero"* sobre un archivo MPL devuelve un falso positivo.

**Por qué es grave en esta KB en particular:** T9 y la nota del tercer pase establecieron que
**MPL-2.0 es la licencia por defecto del sector eléctrico europeo** — `Grid2Op`, `PowSyBl`,
`operatorfabric-core`, `ExpertOp4Grid`, `power-grid-model`, `power-grid-model-ai`, `openstef`,
`VeraGrid`, `dpsim` y ahora toda la familia `energnn`. Un pase que "rescate licencias leyendo el
crudo" sin esta precaución **reclasificaría a AGPL buena parte de la KB** e inventaría una obligación
de liberar el servicio del cliente que no existe.

**Jerarquía de verificación, corregida:**

1. Si la API da un SPDX concreto → **ese es el dato**.
2. Si la API da `null` o `NOASSERTION` → leer el archivo crudo.
3. Al leer el crudo, identificar la licencia por su **título** (primera línea), nunca por la mención
   de otras licencias en el cuerpo.
4. Ante conflicto entre API y texto en la familia MPL → **gana la API**.

## T24 — `NOASSERTION` en un laboratorio nacional no es un defecto de la API: es el dato correcto

El cuarto pase trató `NOASSERTION` como ruido a corregir. En los repos de laboratorio nacional es
**exacto**: esas licencias **no son OSI**. Leídas en crudo, tres patrones distintos:

| Patrón | Repo | Qué añade sobre BSD-3 |
|--------|------|------------------------|
| **Copyleft condicionado al tipo de redistribuidor** | `NatLabRockies/resstock` (147 ★) | Si redistribuye una **universidad, laboratorio nacional u ONG**, todo el código correspondiente debe publicarse bajo la misma licencia |
| **Cláusula de designación de marca** | `NatLabRockies/REopt_API` (128 ★), `OpenStudio` (660 ★), `EnergyPlus` (ya registrado) | La versión modificada no puede usar el nombre, y debe citar el original con su marca |
| **No-endoso gubernamental** | `REopt_API`, `resstock` | Prohibido invocar DOE o el gobierno de EE. UU. para promocionar el derivado |

**El caso `resstock` es de un tipo nuevo para esta KB.** Todas las trampas catalogadas hasta ahora se
activaban por **lo que haces** con el código: servirlo en SaaS (AGPL), modificar el motor (MPL),
enlazarlo (LGPL). Esta se activa por **quién es tu cliente**. Un encargo de modelado de parque
residencial con una universidad o una fundación —perfiles de cliente habituales en proyectos de
eficiencia financiados— **obliga a publicar el entregable**. No se detecta leyendo la etiqueta: hay
que leer la cláusula.

**Implicación de proceso:** el *gate* de compliance no puede basarse en el campo `license` de la API.
Para cualquier repo de `NatLabRockies` o de laboratorio equivalente, **leer el archivo completo**.

## T25 — Leer el mercado es maduro y permisivo; pujar en él no tiene base en ninguna región

El tercer pase declaró el gap de *trading* y el cuarto lo mantuvo. Este pase lo **delimita por
completo**, y la frontera resulta ser nítida:

| Capa | Estado | Evidencia |
|------|--------|-----------|
| **Leer** precio/carga/generación | ✅ **Maduro y permisivo** | `entsoe-py` MIT 745 ★ · `gridstatus` BSD-3 456 ★ · `API_XM` (Colombia) · `Obsyd` AGPL 12 ★ (EU, 37 zonas) |
| **Simular** el mercado | 🟡 **Hay base** | `assume` MIT 128 ★ · `elecsim` MIT 61 ★ · `pomato` **LGPL-3.0** 101 ★ (sin push desde 2025-08) · `gridpath` Apache-2.0 138 ★ |
| **Optimizar** una cartera contra precios | 🟡 **Ejemplos, no bases** | `battery-storage-optimization-energy-ancillary` Apache-2.0 **11 ★** (co-optimiza energía + servicios auxiliares leyendo `gridstatus`) |
| **Pujar** de verdad | ❌ **Cero** | 15 resultados de `day-ahead bidding`: ninguno pasa de 12 ★, casi todos **sin licencia** (`capstone-optimal-bidding`, `elbud`, `powerbid`) |

**Conclusión estable a cinco pases: no proponer un bot de pujas mayoristas.** Lo nuevo es que ya no
es una ausencia difusa, sino una frontera medida: el salto de *simular* a *ejecutar* no lo ha dado
nadie en open source, en ninguna de las cuatro regiones. Un cliente que lo pida está pidiendo
desarrollo desde cero más integración con el operador de mercado, y conviene presupuestarlo así.

## T26 — Dos categorías enteras resultaron delgadas pero permisivas: hidrógeno y geotermia

Buscadas explícitamente en este pase, con resultado medido en lugar de silencio:

- **Geotermia: un solo repo usable.** `GEOPHIRES-X` (**MIT**, 67 ★, 49 forks, push 2026-11-19, 83
  issues). Su predecesor `GEOPHIRES-v2` es **GPL-3.0** y está congelado desde 2023 — *mismo
  simulador, licencia distinta según versión*, patrón que conviene comprobar siempre. El resto:
  `geothermal-cookbook` (Apache-2.0, 27 ★, muerto desde 2022) y `GeoThermalCloud.jl` (GPL-3.0, 36 ★).
- **Hidrógeno: existe, y el término de búsqueda no sirve.** `hydrogen in:name stars:>50` devuelve un
  framework de comercio electrónico (`Shopify/hydrogen`, 2.183 ★), un plugin de Jupyter (4.018 ★) y
  una caja de ritmos (1.357 ★): **ni un resultado energético en quince**. Buscando por
  `electrolyzer`, `PEMFC` y por organización aparece lo real y es permisivo:
  `NatLabRockies/electrolyzer` (**Apache-2.0**, 35 ★), `HOPP` (BSD-3, 41 ★, **66 forks**),
  `AlphaPEM` (**BSD-3**, 49 ★), más `pandapipes` para la red de gas/H₂.

**Veredicto para ambas:** hay base para un **estudio técnico-económico**, no hay ecosistema para una
plataforma. Presupuestar como ingeniería de modelo, no como integración de producto.

**Añadido a la lista de términos inutilizables en GitHub** (que ya incluía los genéricos del cuarto
pase): **`hydrogen`** y **`eléctrico`/`electrico`**. El segundo es el que ha estado ocultando
LATAM: buscar `CENACE` o `coordinador electrico` devuelve contenedores de Electron, patinetes y
cargadores. Lo que funcionó para encontrar Argentina fue buscar por **nombre de modelo**
(`pypsa`), no por institución.

## T27 — Los gaps regionales de esta KB eran gaps de vocabulario, y ahora hay una receta que los cierra

Es la generalización del hallazgo más importante del sexto pase, y vale para cualquier industria de
esta rotación, no sólo para energy.

Cinco pases midieron **cero repos de origen LATAM** en energía buscando por **dominio**
(`eléctrico`, `energia`), por **institución** (`CENACE`, `coordinador electrico`, `XM`) y por
**país**. Todas esas consultas devuelven ruido: `electrico` resuelve a un contenedor de apps Electron
de 809 ★, a patinetes y a cargadores. El pase 5 sospechó el patrón y dejó escrita la consulta
correcta. El pase 6 la ejecutó y encontró **cuatro modelos nacionales, tres MIT**.

**La receta, en una línea: buscar el nombre del *framework* más el sufijo de país.** No el dominio, no
la institución, no el idioma. `pypsa-cl`, `pypsa-chile`, `pypsa-mexico`, `pypsa-brazil`.

Por qué funciona: quien publica un modelo de red nacional no nombra el repo con el dominio ni con el
regulador — lo nombra con **la herramienta que usó**, porque su público son los demás usuarios de esa
herramienta. El vocabulario del autor es el del framework, no el del sector.

**Consecuencia inmediata y comprobable**: el gap APAC sigue abierto y el próximo pase tiene la
consulta exacta que hay que probar — `pypsa-india`, `pypsa-vietnam`, `pypsa-indonesia`,
`pypsa-korea`, y lo mismo con `calliope-` y `osemosys-`. Si T27 es correcto, ese gap se cierra igual.
Si no se cierra con esa consulta, entonces **sí** es un gap de oferta y puede afirmarse como tal.

Esto acota T10 ("los gaps eran gaps de vocabulario") con algo accionable: ya no es sólo "buscar el
estándar o el protocolo, nunca el sustantivo del dominio" — para repos **de origen regional**, la
clave es el **nombre del framework**.

## T28 — Las tres regiones convergieron en la misma frase: la IA asiste, no decide

Durante cinco pases esta KB sostuvo que `operatorfabric-core` —la capa de aceptación humana— era la
pieza sin la cual una demo agéntica de red no es desplegable. Era un argumento de ingeniería. En este
pase pasó a tener respaldo normativo **en las tres regiones a la vez y por tres vías distintas**:

| Región | De dónde viene la obligación | Qué dice |
|--------|------------------------------|----------|
| North America | **Guía de la NERC** | La IA debe **apoyar la decisión**, no actuar de forma autónoma |
| EMEA | **Guías de la Comisión sobre el artículo 6 del AI Act** (redactadas) | Clasificación de alto riesgo; si un copiloto de red entra, la supervisión humana es exigible |
| APAC | **IEA**, recogido por el ADB | La adopción sigue **limitada en la operación de red crítica para el sistema** |
| LATAM | **Stimson Center / CAF con Microsoft** | Exige **gobernanza transparente** y planificación a largo plazo |

**Lo que esto cambia en la práctica comercial**: la capa *human-in-the-loop* deja de ser una decisión
de arquitectura que un cliente puede recortar del alcance para ahorrar, y pasa a ser la parte del
alcance que **justifica** el resto. Un copiloto de operación sin trazabilidad de aceptación no es una
versión más barata del producto: es un producto que no se puede poner en una sala de control.

Corolario de posicionamiento: esto favorece a un integrador frente a un proveedor de modelo. El valor
no está en el agente, está en el **circuito de aceptación auditable** alrededor del agente — que es
trabajo de integración, es facturable, y tiene ahora cuatro fuentes regulatorias que lo exigen.

## T29 — El techo de verificación ya no es la red: es que el comando de verificación devuelve éxito

T12 estableció que el límite de esta KB había pasado de la API a la red. Este pase lo corrige hacia
algo peor y más específico: **la comprobación prescrita para validar URLs pasa siempre, incluso sobre
archivos que no existen.**

`curl -sI` a través del proxy de este entorno imprime `HTTP/1.1 200 Connection Established` —la
respuesta del `CONNECT`, no la del recurso— para cualquier URL. Comprobado contra un path inventado:
`curl -sI` dice 200; el código real es **404**. Y `github.com` responde **403** a todo desde aquí,
para repos que existen.

**Un fallo silencioso que devuelve éxito es peor que un bloqueo.** Un 403 limpio (como el de
`eur-lex.europa.eu`) se registra como gap y se dice al cliente. Un 200 falso **se escribe como dato
verificado**. La diferencia entre T12 y T29 es la diferencia entre saber que no se sabe y creer que se
sabe.

**Las tres recetas que sí verifican, y hay que usar la correcta según el host:**

1. **Archivos** (`raw.githubusercontent.com`): `curl -s -o /dev/null -w "%{http_code}"`.
2. **Repos y metadatos** (`github.com` bloqueado): `gh api -X GET search/repositories -f q="repo:owner/name"`
   — es la API REST, y `license.spdx_id`, `stargazers_count`, `forks_count` y `pushed_at` son de
   primera mano.
3. **Antes de declarar "sin licencia"**: probar `main` **y** `master`.
   `BrandolRuizOlmeda/pypsa-mexico_base` da 404 en `main` y MIT en `master`; un verificador de una
   sola rama lo habría descartado por error.

Y el corolario sobre repos multi-licencia: si hay un directorio `LICENSES/` o un `REUSE.toml`, el
proyecto es multi-licencia **por tipo de archivo** y ningún `grep` de un solo archivo acierta. En
`pypsa-eur`, el SPDX del `README` dice `CC-BY-4.0` —que es la licencia *del README*— mientras el
código es **MIT**. Dos pases distintos de esta KB han escrito ya tres lecturas diferentes de la
licencia de ese repo; la correcta está en `doc/licenses.md`.

## T30 — La IEA le puso número al hueco agéntico, y coincide con lo que esta KB medía contando repos

Durante cuatro pases esta KB sostuvo, contando repositorios, que **no existe un agente de operación de
red open source proponible**, mientras sí existe una capa madura de forecasting, mantenimiento y
planificación. Ese era un argumento de inventario, y un cliente podía descartarlo como sesgo de
muestra. Ya no: una **encuesta de la IEA a operadores de red de 13 países** (China y Japón incluidos)
encuentra que **23 % usa IA para operación en tiempo real** y **~70 % para mantenimiento de activos y
planificación de la operación**.

Dos métodos independientes —conteo de repos permisivos y encuesta a operadores— miden el mismo hueco
en el mismo lugar. Eso deja de ser una observación y pasa a ser **una tesis de posicionamiento**: el
trabajo vendible hoy vive en el 70 %. Cuando un cliente pide autonomía en el lazo de control, la
respuesta no es "no se puede", es **"la industria entera está en el otro lado, y aquí está el número"**.

## T31 — La categoría más grande del open source energético es la carga de vehículo eléctrico, y es permisiva

El trend T7 afirmaba desde el pase 2 que la movilidad eléctrica concentra la masa crítica real de la
comunidad. El séptimo pase cuantifica cuánto se subestimaba: la KB tenía **cuatro** repos de la
categoría, y buscando por protocolo (`OCPP`, `OCPI`) aparecen **once más**, de 48 a 602 ★, **nueve de
ellos permisivos** y todos con push de noviembre de 2026.

Lo relevante no es el conteo sino la **completitud**: CSMS (`citrineos-core`, Apache-2.0), stack
integral (`EVerest`, Apache-2.0, LF Energy), protocolo incluyendo **OCPP 2.1** (`rust-ocpp`,
Apache-2.0), firmware embarcado (`ChargeLab/OpenOCPP`), simulación a escala (`SAP/...simulator`),
emulación de escritorio (`monta-app/ocpp-emulator`) y un simulador que se declara **para pruebas de
agentes** (`shiv3/ocpp-cp-simulator`). Es el **único subsector energético donde existe de verdad algo
equivalente a "el Odoo de", y existe dos veces**.

Consecuencia práctica: es el vertical donde una demo se construye sin hardware, en días, con licencia
limpia. Es el camino de menor resistencia para entrar en una cuenta de utility o de operador de
movilidad.

## T32 — El término que abre una región es el nombre de su norma de conexión, no el nombre de la región

El pase 6 cerró el gap de LATAM buscando modelos nacionales por país. El séptimo lo generaliza y lo
convierte en método: **APAC no carecía de repos, esta KB carecía del vocabulario regulatorio local.**
Buscar `CSIP-AUS`, `IEEE 2030.5` y `NEM` devuelve cuatro repos australianos verificados
(`open-dynamic-export` MIT, `sep2_client` Apache-2.0, `NEMSEER` y `NEMO` GPL-3.0) donde buscar "APAC"
devolvía nada.

Es la misma lección que el automotive-KB aprendió en otro dominio: **buscar el estándar, no el
buzzword** — aquí especializada a geografía. Candidatos sin explorar para el próximo pase, uno por
mercado: **CEI 0-21** (Italia), **VDE-AR-N 4105** (Alemania), **G99** (Reino Unido), **PRODIST**
(Brasil), **NOM-001-SEDE** (México), **GB/T 19964** (China).

El corolario incómodo: cada vez que esta KB declaró un "gap regional" en siete pases, al menos dos
veces era un gap de vocabulario. Un gap regional no debe declararse sin haber buscado primero el
nombre de la norma de conexión del mercado.

## T33 — La UE financia foundation models de red, y su formato de entrada es CGMES

La hoja de ruta **COM/2026/501** (3 de junio de 2026) asigna **30 M€ en 2026 y 20 M€ en 2027**
específicamente a **foundation models para gestión y planificación de red**, dentro de ~75 M€ para
aplicaciones de IA en energía y ~100 M€ para red inteligente, con prueba de concepto en **Q1 2027** y
primeros modelos operativos a **fin de 2027**.

El eslabón que esto ilumina es de ingeniería, no de política: esos modelos consumirán **CGMES**, el
modelo de datos de la red europea. El séptimo pase añadió once repos de esa tubería —`pypowsybl`,
`powsybl-diagram`, `ToOp`, `libcimpp`, `cimgen`, `pycgmes`, `CIM-Graph`, `OpenCGMES`, `RDFArchitect`,
`powerio`, `Sparlectra.jl`— y **nueve son Apache-2.0, BSD-3 o MPL-2.0**.

La tesis: **en EMEA el activo diferencial no es el modelo, es la tubería de datos que lo alimenta.**
Hay muchos equipos capaces de entrenar un GNN de red; hay pocos que sepan ingerir, validar con SHACL y
versionar CGMES de un TSO. Ese es el cuello por el que se entra a los 50 M€.

Nótese además la autoría del bloque: **Elia Group, Alliander, Statnett, PNNL, SOPTIM**. El trend T2
("los operadores de red se volvieron proveedores de open source") suma cinco autores institucionales
nuevos y queda confirmado por séptimo pase consecutivo.

## T34 — El proyecto energético de IA ya no muere en el piloto: muere después de aprobar el piloto

El dato más accionable de la encuesta sectorial de **Grant Thornton 2026**: **38 %** está en piloto o
prueba de valor, y **32 % se estanca después de haber sido declarado listo para escalar**. Ese segundo
número es distinto del primero y más importante. Un piloto que fracasa es un problema de modelo; un
piloto aprobado que no escala es un problema de **operacionalización, integración y gobernanza** — y
eso es exactamente el servicio de un integrador, no de un proveedor de modelos.

En la misma encuesta, **54 %** señala la **incertidumbre regulatoria y de cumplimiento** como su
principal preocupación al desplegar IA agéntica. Súmese la guía **CISA/NSA de mayo de 2026** (zero
trust, defensa en profundidad, **mínimo privilegio** para infraestructura crítica) y la posición
escrita de la NERC de que la IA debe **asistir** la decisión, no actuar de forma autónoma.

Las tres cosas apuntan al mismo entregable: la capa de **aceptación humana trazable**
([`opfab/operatorfabric-core`](https://github.com/opfab/operatorfabric-core), MPL-2.0) no es un extra
de arquitectura, es el requisito que desbloquea el 32 %. Vender gobernanza no es vender menos: es
vender lo que está bloqueando el gasto.

## T35 — Un cero de la API de GitHub no es un gap del sector hasta haber reescrito la consulta

Hallazgo de método del séptimo pase, con consecuencia retroactiva. La consulta
`(electrolyzer OR hydrogen OR geothermal OR "small modular reactor") in:name,description` devolvió
**cero filas, sin mensaje de error**. La misma búsqueda sin paréntesis devolvió **dieciséis**
resultados, entre ellos `openFuelCell2`, `BattMo`, `MacroEnergy.jl`, `openTEPES` y `FINE`.

Los paréntesis agrupando `OR` dentro de un calificador `in:` hacen que la búsqueda **falle en
silencio**, lo que es peor que fallar con error: produce un cero que parece un dato.

Consecuencia retroactiva: los gaps de **hidrógeno, geotermia y nuclear** registrados en pases
anteriores deben considerarse **sospechosos de ser artefactos de sintaxis** hasta reconsultarlos sin
paréntesis. El séptimo pase ya recuperó hidrógeno y electroquímica por esta vía. Esto se suma a T29
("el techo de verificación es que el comando de verificación devuelve éxito"): aquí el comando devolvió
éxito **y cero filas**, que es la variante más engañosa.

Canal de verificación que sí funciona en este entorno, para que el próximo pase no lo re-descubra:
`gh api -X GET search/repositories -f q='repo:owner/name'` (✅, es la REST API y sus campos son de
primera mano) — mientras `gh api repos/{owner}/{repo}` devuelve **403** por alcance de sesión y
`curl github.com` / `api.github.com` devuelven **403** por política del host. **51 de 51** repos nuevos
de este pase resolvieron por el primer canal.

## T36 — Refinamiento de T32: lo que abre una región es el **protocolo**, no la norma

T32 (séptimo pase) afirmó que el término que abre una región es el nombre de su norma de conexión.
El octavo pase lo puso a prueba con los cinco candidatos que T32 dejó listados y **la afirmación hay
que corregirla**: de `VDE-AR-N 4105` (Alemania), `CEI 0-21` (Italia), `G99` (Reino Unido),
`NOM-001-SEDE` (México) y `PRODIST` (Brasil), **ninguno devolvió un repo institucional con tracción**.

La versión corregida distingue dos clases de instrumento:

| Clase de instrumento | Ejemplos | Qué produce en GitHub |
|---------------------|----------|----------------------|
| **Protocolo máquina-a-máquina con implementación obligatoria** | `IEEE 2030.5`, `CSIP-AUS`, `OpenADR`, `IEC 61850`, `DLMS/COSEM`, CIM/CGMES | Librerías, clientes, servidores, suites de conformidad |
| **Norma documental de cumplimiento** | `VDE-AR-N 4105`, `CEI 0-21`, `G99`, `NOM-001-SEDE`, `PRODIST` | Hojas de cálculo y calculadoras de 0 ★, de autor individual |

**La diferencia no es la madurez eléctrica del país.** Alemania e Italia no están detrás de
Australia; lo que ocurre es que Australia **obliga a que dos máquinas se hablen** y Alemania obliga a
entregar un expediente. Donde la norma impone interoperabilidad, el open source aparece; donde impone
documentación, aparece el PDF.

**Consecuencia para el método de esta KB:** antes de declarar que una región tiene o no tiene oferta,
preguntar **qué clase de instrumento rige**. Si es documental, el gap de repos es esperable y **no
mide la madurez del mercado** — mide la naturaleza de la norma. Y esa asimetría es, en sí, una
oportunidad: el expediente de cumplimiento documental es trabajo que nadie ha automatizado.

## T37 — Las cuatro regiones convergieron en el mismo instrumento regulatorio: acceso condicional

T28 registró que las regiones convergieron en la frase *"la IA asiste, no decide"*. El octavo pase
registra una segunda convergencia, y es más accionable porque crea entregables:

| Región | Instrumento de 2026 | Qué condiciona el acceso a la red |
|--------|--------------------|-----------------------------------|
| **North America** | Órdenes de la FERC del 18-jun-2026 a los seis operadores + tarifas estatales de carga grande | Reforma de la tarifa de conexión; los datacenters pagarían las mejoras que causan |
| **EMEA** | Esquema de calificación de datacenters ≥500 kW TI (propuesto 21-sep-2026) | Califica eficiencia energética e hídrica, calor residual **e interacción con la red** |
| **APAC** | Marcos de *acceso condicional, diversificación geográfica, soporte a la red y controles de capacidad* | La conexión se concede contra compromisos de fiabilidad y flexibilidad |
| **LATAM** | REDATA (Lei 15.504, 15-sep-2026) y acceso directo a AT autorizado por ANEEL | Habilita el acceso y lo ordena; 38 GW de solicitudes contra ~12 GW disponibles |

**La tendencia, dicha en una frase:** en las cuatro regiones el permiso de conectarse dejó de ser un
trámite de capacidad y pasó a ser **un expediente que hay que argumentar**. Eso traslada el gasto
desde el equipamiento hacia el **análisis**, que es exactamente lo que esta KB puede equipar.

⚠️ **Y el contrapeso que hay que decir antes de que lo diga el cliente**: según IDC (Gaia Gallotti),
la barrera para escalar IA agéntica en operaciones centrales de energía **no es la tecnología sino el
entorno de datos**, más escasez de perfiles y una cultura cautelosa. Converge con T34 (el proyecto
muere después del piloto) y reordena la propuesta: **fase uno es ingeniería de datos.**

## T38 — Una organización confiable no es una licencia

El octavo pase catalogó alrededor de treinta repos de **Open Energy Transition**, la autora de
`pypsa-mcp`. MIT domina, **y dentro de la misma organización hay cuatro repos AGPL-3.0**
(`solver-benchmark`, `demandcast`, `geothermal-modelling`, `efuels-supply-potentials`) y al menos
tres **sin archivo de licencia**, uno de ellos con 80 ★ (`Awesome-Grid-Model-Data`).

El caso que más muerde es `demandcast`: es precisamente la pieza que uno querría para un producto de
forecasting de demanda, y su **AGPL-3.0 obliga a liberar el servicio derivado**. Un equipo que
apruebe "la organización" en lugar del repo se lleva esa cláusula sin verla.

**Regla:** la aprobación de licencia es **por repo**, siempre, incluso dentro de una organización ya
usada en producción. Y la heurística inversa también falla: `pudl` (MIT, 621 ★) viene de una
cooperativa pequeña y es más permisivo que repos de laboratorios nacionales.

## T39 — En modelos energéticos nacionales, `NOASSERTION` suele significar licencia dual, no ausencia

Esta KB ya tenía cuatro sitios donde buscar una licencia que la API de GitHub reporta como
`NOASSERTION` (`LICENSE*`, `COPYING`, el SPDX de `pyproject.toml`, un `legal.html` dentro del árbol).
`MAHTEP/TEMOA-Italy` añade un quinto caso, y es de una clase nueva: **un único `LICENSE` que se parte
por tipo de contenido**. El texto crudo dice *"released under two licenses, according to the type of
content"* — **CC-BY-4.0** para bases de datos (`*.sql`, `*.zip`), documentación y figuras, y **MIT**
para todo el código (`*.py`).

Tiene sentido estructural: un modelo energético nacional **es** dos cosas —un dataset del país y el
código que lo resuelve— y sus autores les ponen licencias distintas a propósito. Un gate automático
de licencias habría descartado un modelo nacional europeo completo del Politecnico di Torino.

**Regla:** ante `NOASSERTION` en un modelo energético nacional, leer el `LICENSE` crudo **entero**, no
sus primeras líneas: en TEMOA-Italy la parte MIT aparece *después* de la parte Creative Commons.

## T40 — La capa de autorización humana dejó de ser una frase de README y es código ejecutable

T28 registró que las tres regiones convergieron en la misma frase: *la IA asiste, no decide*. Este
pase encontró la **primera implementación** de esa frase en energía:
[`Ninemilo/OpenVigil`](https://github.com/Ninemilo/OpenVigil) (**Apache-2.0**, 180 ★, 37 forks)
separa **22 agentes en tres capas — decisión, revisión y ejecución** — y hace que la persona
autorice las acciones de alto riesgo, con orden de trabajo, evidencia de campo y traza auditable.

Lo que lo hace citable no es su precisión —no publica ninguna— sino que **marca UNVERIFIED** la
exactitud de campo, la calibración, la operación en sombra y la calificación de release, y admite
que la salida de su demo viene de **fixtures deterministas, no de modelos en vivo**.

**Tercera confirmación del patrón en esta rotación**: automotive encontró `LionDriver` publicando
**42 defeaters abiertos** y `wtfault-scanner` con su *"never makes anything up"*; energy encuentra
`OpenVigil`. **Publicar el propio límite se consolidó como movimiento de credibilidad en industrias
reguladas** — y es replicable: un entregable de Globant que publique su propia matriz de lo no
verificado compite mejor, no peor.

## T41 — El plazo regulatorio de EMEA se movió, y la noticia útil es que la prórroga no es firme

El *Digital Omnibus* (acuerdo político del **7 de mayo de 2026**) corre las obligaciones de **alto
riesgo del Anexo III** —donde cae la mayor parte de la IA operativa de energía— del **2 de agosto de
2026** al **2 de diciembre de 2027**. Pero **hasta la adopción y publicación formales rigen las
fechas originales**.

Las dos mitades de esa frase tienen que viajar juntas, y de ahí sale el servicio:

- **Mal asesoramiento**: "hay prórroga, tienen hasta diciembre de 2027".
- **Asesoramiento correcto**: preparar el expediente contra la **fecha original** y tratar la
  prórroga como **margen de ejecución**, no como plan.

Esto además **desactiva una confusión entre regiones**: varias fuentes latinoamericanas siguen
advirtiendo del alcance extraterritorial del AI Act con la fecha del 2 de agosto de 2026. No están
equivocadas sobre la vigencia; están incompletas sobre el Anexo III. Un exportador LATAM que sirve
usuarios en la UE necesita **las dos fechas y el estado de la prórroga**, no una.

## T42 — Tres gaps de esta KB ahora tienen número, y dos de ellos están debajo de recetas ya escritas

La diferencia entre "no encontramos nada" y "la oferta abierta es un repo" es presupuestable. Este
pase midió:

| Gap | Consulta | Resultado | Receta afectada |
|-----|----------|-----------|-----------------|
| **Optimización de BESS** | `"battery energy storage" in:name,description stars:>25` | **total = 1** (`DBESS-Arbitrage`, Apache-2.0, 26 ★). El término `BESS` lo ocupan un switch de Berkeley, un overclocker de GPU y funciones de Bessel | **Receta 13** se apoya en una base de un repo → presupuestar como **ingeniería de modelo**, no integración |
| **Cumplimiento NERC CIP** | `"NERC CIP" in:name,description,readme` | **573 resultados, ninguno del sector**. Único adyacente: `argonne-citadel/grid-stix` (GPL-3.0, **2 ★**, Argonne) | **Receta 29** corre contra el plazo de **diciembre de 2026** con oferta abierta **cero** → el expediente es el entregable |
| **MDM / meter-to-cash** | `"meter data management"` | 155 resultados; el mejor tiene **7 ★** y dos años sin push | Confirma (no reemplaza) la conclusión del octavo pase en `verticals/solutions.md` |

El único optimizador sectorial de baterías con tracción, `FlexPwr/bess-optimizer` (118 ★), tiene
además **licencia copyleft de familia GPL** (leída en `LICENSE` crudo; la API dice `NOASSERTION`) y
**trece meses sin push**. El gap no es de visibilidad: es de oferta.

## T43 — Refinamiento operativo de T36: una consulta con `OR` entre frases entrecomilladas no mide nada

T36 estableció que lo que abre una región es el **protocolo**, no la norma. Este pase encontró
**cómo se rompe la consulta** al aplicarlo, y es un error silencioso porque devuelve miles de
resultados en lugar de cero:

| Consulta | Resultados | Primeros hits |
|----------|-----------|---------------|
| `EEBus OR "EN 50491" OR "S2 protocol" flexibility` | **1.890.158** | `sindresorhus/awesome`, `tensorflow/tensorflow` |
| `"Green Button" OR "NERC CIP"` | **355.887** | `30-Days-Of-Python`, un toolkit de macOS |
| `EEBus` (término único) | **229** | `evcc`, `eebus-go`, `openeebus` — **la categoría real** |
| `"NERC CIP"` (término único) | **573** | listas de cumplimiento genéricas |

**Regla operativa, válida para cualquier industria de esta rotación: un término por consulta.** El
`OR` entre frases entrecomilladas diluye el filtro hasta volverlo ruido, y el resultado *parece*
exitoso porque hay miles de filas.

**Corolario distinto y también medido:** `"Green Button"` **a solas** sigue devolviendo 355.315
resultados, porque sus dos palabras son demasiado comunes. T35 decía que un cero de la API no es un
gap del sector hasta reescribir la consulta; T43 añade el caso contrario: **hay nombres de protocolo
real que GitHub no puede buscar de ninguna forma**. Para esos, la vía es la organización o el
proveedor, no el término.

## T44 — La frontera del canal de verificación está en el endpoint, no en el host

Precisión sobre lo que el pase de automotive dejó escrito ("`gh api search/repositories` ES la API
REST"). Verificado por error y corregido en este pase:

- **`gh api search/repositories` NO está limitado al alcance de la sesión**: resuelve cualquier repo
  público con el calificador `repo:owner/name`, y `license.spdx_id`, `stargazers_count`,
  `forks_count`, `pushed_at`, `created_at` y `open_issues_count` son campos de primera mano.
- **`gh api repos/{owner}/{repo}` SÍ está limitado**: devuelve un error JSON pidiendo `add_repo`.
- **Consecuencia práctica no obvia:** como no se puede leer `default_branch`, la verificación de un
  `LICENSE` crudo debe **probar `main`, luego `master`, luego `develop`**. `MyEMS/myems` se rescató
  como **MIT** sólo por el *fallback* a `master` — en `main` el archivo devuelve 404. Un pase que
  sólo pruebe `main` concluirá "sin licencia" sobre repos que sí la tienen.

## T45 — ~~"Sin licencia" ya bloquea la única implementación de un protocolo entero~~ **DEROGADA EN EL PASE 13**

> ❌ **T45 era falsa y se deroga.** Se conserva aquí porque su modo de fallo es la lección, y porque
> el dato equivocado se había propagado a `agents/top.md`, `compose/patterns.md` y este archivo.
> La sustituye **T46**.

**Lo que T45 afirmaba:** que [`OpenLEADR/openleadr-rs`](https://github.com/OpenLEADR/openleadr-rs)
—la implementación de OpenADR 3.0 (VTN + VEN en Rust, 107 ★, 30 forks)— **no tenía archivo de
licencia** en `main`, `master` ni `develop`, y que por tanto **"OpenADR 3.0 no tiene implementación
abierta licenciada"**.

**Lo que el pase 13 verificó, en tres canales independientes:**

| Canal | Resultado |
|-------|-----------|
| `Cargo.toml` (manifiesto del paquete) | `license = "Apache-2.0 OR MIT"` |
| `raw.githubusercontent.com/.../main/LICENSE-MIT` | **200** (texto MIT, "Copyright (c) 2024 Stichting ElaadNL and Contributors") |
| `raw.githubusercontent.com/.../main/LICENSE-APACHE` | **200** (texto Apache-2.0 canónico) |

Ambos archivos devuelven **200 también en `master`**. **`openleadr-rs` es doble Apache-2.0 / MIT y
es perfectamente usable en un entregable de cliente.**

**Por qué falló la medición, que es lo único que hay que recordar:** la lista de sondas de esta KB
era `LICENSE`, `LICENSE.md`, `LICENSE.txt`, `COPYING`, `LICENCE`. **Ninguna de ellas existe en este
repo** — `LICENSE` da 404 en las tres ramas, que es exactamente lo que el pase anterior midió y
reportó con honestidad. Lo que faltaba era saber que **el ecosistema Rust parte la licencia en dos
archivos** (`LICENSE-MIT` + `LICENSE-APACHE`), convención del propio Cargo para el dual-licensing
que casi todo el ecosistema usa. La sonda no estaba mal ejecutada: estaba **incompleta para el
lenguaje**.

**El coste de no haberlo visto, dicho sin rodeos:** la KB recomendaba durante dos pases entregar
sobre **OpenADR 2.0b**, o negociar licencia durante semanas, o **reimplementar 3.0 desde la
especificación como "trabajo facturable"**. Las tres eran innecesarias. Es el error más caro que
esta KB ha cometido y registrado: no un repo mal clasificado, sino **una decisión de arquitectura
regional tomada sobre un hecho falso**.

## T46 — La licencia la declara el gestor de paquetes, y hay que leerla ahí primero

Sustituye a T45 y generaliza T39 (`NOASSERTION` es una pregunta, no un dato) y T44 (probar varias
ramas).

**La regla:** antes de concluir cualquier cosa sobre la licencia de un repo, leer el **manifiesto
del gestor de paquetes**, porque contiene la licencia como **expresión SPDX declarada por el autor**
en una sola línea legible por máquina:

| Ecosistema | Archivo | Campo |
|-----------|---------|-------|
| Rust / Cargo | `Cargo.toml` | `license = "..."` (y la convención `LICENSE-MIT` + `LICENSE-APACHE`) |
| Python | `pyproject.toml`, `setup.py`, `setup.cfg` | `license`, `classifiers` |
| JS / Node | `package.json` | `"license"` |
| Java / Maven | `pom.xml` | `<licenses>` |
| Go | sin campo — hay que caer a los archivos | — |
| .NET | `*.csproj` | `<PackageLicenseExpression>` |

**Lista de sondas corregida y completa**, en este orden:
`Cargo.toml`/`pyproject.toml`/`package.json`/`pom.xml` → `LICENSE` → `LICENSE.md` → `LICENSE.txt`
→ `LICENSE-MIT` → `LICENSE-APACHE` → `COPYING` → `LICENCE`, cada uno contra las ramas
`main`, `master`, `develop`.

**Y la consecuencia transversal, que vale para todas las industrias de esta rotación, no sólo
energy:** cualquier KB de esta familia que haya clasificado un repo de **Rust** como "sin licencia"
leyendo sólo `LICENSE` tiene **un falso negativo con la misma firma** y debe re-verificarse. El
patrón diagnóstico es exacto y se puede buscar: **`LICENSE` da 404 en todas las ramas y el repo
sigue vivo y con tracción** ⇒ no es un repo sin licencia, es un repo cuyo archivo de licencia tiene
otro nombre.

Otras piezas que entran en la misma categoría bloqueada este pase: `runyao-yu/PriceFM` (158 ★,
foundation model de precio), `california-energy-commission/MIDAS` (dato tarifario **oficial** de un
organismo público de California, 9 ★) y `pnoker/iot-dc3`, que no está sin licencia sino con una
**propia** — `LICENSE.txt` abre con *"IoT DC3 License Notice, Version: 2026.5"*, lo que exige
revisión legal y no es asimilable a una licencia estándar.

## Gaps declarados (estado al cierre del tercer pase, 2026-11-20)

Buscado y **no** encontrado. Un gap declarado es información; el silencio parece cobertura. Esta
tabla registra también **los gaps que se cerraron**, porque un gap que se arrastra cuando ya no
existe es tan dañino como uno que no se declara.

### Cerrados en el segundo pase

| Gap declarado por la mañana | Estado | Qué lo cerró |
|-----------------------------|--------|--------------|
| "Agentes de trading / mercados mayoristas: **cero** repos en 11 consultas" | 🟡 **parcialmente cerrado** | `assume` (MIT, 128 ★), `elecsim` (MIT, 61 ★), `hass-entso-e` (Apache-2.0, 280 ★), `OMIEData` (MIT, 38 ★). **Sigue faltando la ejecución**: nadie coloca ofertas reales |
| "O&M de activos renovables: sólo `OpenWindSCADA`" | ✅ **cerrado** | `OpenOA` (BSD-3, 259 ★), `rdtools` (MIT, 190 ★), `pvanalytics` (MIT, 145 ★) — el motor de análisis que faltaba junto a los datasets |
| "Gemelo digital de distribución: sólo piezas" | 🟡 **más piezas, aún sin plataforma** | `OpenDSS` vía `dss-extensions` (BSD-3), `gridlab-d` (licencia propia), `VOLTTRON` (Apache-2.0, 504 ★). Sigue siendo integración, no configuración |
| "Repos LATAM más allá de Brasil: ninguno" | ✅ **cerrado para Colombia** | `EquipoAnaliticaXM/API_XM` (**MIT**, 75 ★), publicado por el operador del sistema. Argentina, Chile y México siguen en cero |
| "Acoplamiento sectorial gas/hidrógeno: no registrado" | ✅ **cerrado** | `pandapipes` (BSD-3, 247 ★): flujo en tuberías de gas, hidrógeno y calor |
| "Planificación y expansión de capacidad: categoría ausente" | ✅ **cerrado** | `oemof-solph` (MIT, 430 ★), `calliope` (Apache-2.0, 380 ★), `temoa` (MIT, 116 ★), `PowerGenome` (MIT, 235 ★), `TIMES` (GPL-3.0, 151 ★) |

### Cerrados o acotados en el tercer pase

| Gap | Estado | Qué lo cambió |
|-----|--------|---------------|
| "AINETUS: anunciado en prensa, **código no localizado**" | ✅ **cerrado** | Organización `ainetus` en GitHub: `ExpertOp4Grid` (MPL-2.0, 12 ★), `Expert_op4grid_recommender`, `soft_label_gnn`, `Grid2Op_MORL`. Activa 2026-11-18 |
| Modelado de **activos físicos** (no declarado antes: gap invisible) | ✅ **cerrado** | `PyBaMM` (BSD-3, 1737 ★), `liionpack` (MIT), `OpenFAST` (Apache-2.0, 991 ★), `floris` (BSD-3), `SAM`/`ssc`/`reV`/`sup3r` (BSD-3), `openmc` (MIT, 1147 ★) |
| **Respuesta de demanda**: faltaba el protocolo con la utility | ✅ **cerrado** | `OpenLEADR/openleadr-python` (Apache-2.0, 161 ★), implementación de OpenADR 2.0b |
| **Capa human-in-the-loop** para agentes de red (gap invisible) | ✅ **cerrado** | `opfab/operatorfabric-core` (MPL-2.0, 42 ★): sala de control con aceptación trazable |
| **Comercial de utility** (facturación, CIS, medición): categoría ausente | 🟡 **hay piezas, no hay plataforma** | `killbill` (Apache-2.0, 5858 ★), `openmeter` (Apache-2.0, 2457 ★), `micropowermanager` (MIT, 30 ★). **No existe un "Odoo de la energía"**: la lógica tarifaria regulatoria es desarrollo propio |
| **Nuclear / SMR**: subsector ausente | ✅ **cerrado como base abierta** | `openmc` (MIT verificada, 1147 ★), `moose` (LGPL-2.1, 2409 ★) |

### Abiertos, con el límite medido

- **Ejecución de mercado (no simulación)**: ningún repo open source **coloca ofertas** en un mercado
  mayorista real. El modelado existe; la ejecución es enteramente propietaria. El límite está entre
  simular y operar.
- **Repos de origen APAC**: lo verificado sigue siendo `MyEMS` (MIT, 763 ★) y
  `ronaldowzy/price_forecast` (MIT, 25 ★, precio spot de mercados chinos). La hipótesis "están en
  Gitee" **no es testeable**: `gitee.com` devuelve 403 del proxy. Dejar de repetirla como
  explicación.
- **Repos institucionales en Argentina, Chile y México**: buscado por institución (CAMMESA,
  Coordinador Eléctrico Nacional, CENACE) y por término de dominio en español y portugués. **Cero
  con tracción**; sólo tableros personales de 0 ★.
- **Upstream de O&G permisivo**: **no existe** en lo encontrado. `OPM Flow`, `equinor/ert` y
  `webviz-subsurface` son **GPL-3.0** sin alternativa permisiva con tracción. No es una elección: es
  la restricción del subsector.
- **Verificación de licencias de pesos de modelos**: `huggingface.co` devuelve **403 del proxy**
  (séptimo pase consecutivo registrándolo, primero en medir que es política de red y no DNS).
  **Ninguna** licencia de pesos verificada. No afirmar nada sobre modelos energéticos descargables.
- **Verificación primaria de fechas regulatorias**: `eur-lex.europa.eu` devuelve **403 del proxy**.
  La fecha del AI Act (2-dic-2027, Reglamento (UE) 2026/1744) tiene **concordancia de nueve fuentes
  secundarias** y ninguna confirmación primaria desde este entorno. Suficiente para orientar
  estrategia; **insuficiente para firmar un plan de cumplimiento**.
- **Plataforma integrada de gemelo digital de distribución**: las piezas aumentaron a cinco, pero
  sigue **sin existir** una plataforma end-to-end open source. Proponerlo es presupuesto de
  integración.


### Añadidos y precisiones del tercer pase sobre los gaps abiertos

- **Verificación primaria europea: no es un problema de EUR-Lex, es de dominio.** Pases anteriores
  registraban `eur-lex.europa.eu` → 403. Este pase midió **seis hosts distintos**:
  `eur-lex.europa.eu`, `ec.europa.eu`, `op.europa.eu`, `data.europa.eu`,
  `data.consilium.europa.eu` y `oeil.secure.europarl.europa.eu`. **Todos fallan en el CONNECT del
  proxy.** La conclusión correcta no es "EUR-Lex está caído" sino que **ninguna fuente primaria de
  la UE es alcanzable desde este entorno**. Dejar de intentarlo host por host; cualquier fecha
  regulatoria europea de esta KB es, y seguirá siendo, secundaria mientras no cambie la política de
  red. COM(2026) 501 y ST-10101-2026 entran con esa misma marca.
- **Huggingface: octavo pase, y ahora con el mecanismo identificado.** `huggingface.co` falla con
  `CONNECT tunnel failed, response 403`, tanto en la raíz como en `/api/models/...`. Es **rechazo
  del proxy**, no DNS ni bloqueo de la aplicación. Probar otra ruta de la misma API no va a
  funcionar. **Ninguna licencia de pesos verificada**; no afirmar nada sobre modelos descargables.
- **Límite de método nuevo, importante para el próximo pase**: `gh api repos/{owner}/{repo}`
  devuelve **403** para cualquier repo no adjuntado a la sesión. El **único** canal de verificación
  que funciona es `gh api -X GET search/repositories -f q='repo:owner/name'`, que sí es la REST API
  de GitHub y devuelve `license.spdx_id`, `stargazers_count`, `forks_count` y `pushed_at` de primera
  mano. `raw.githubusercontent.com` responde 200 y sigue siendo la vía para resolver `NOASSERTION`.
- **`OpenGrid` y `CommonGrid` no son todavía dependencias.** Buscados en GitHub por nombre y
  descripción: sin repo de código localizable. Son anuncios institucionales (ver T15).
- **Repos de origen APAC: sin cambio.** El tercer pase no añadió ninguno. Lo verificado sigue siendo
  `MyEMS` (MIT, 763 ★) y `price_forecast` (MIT, 25 ★). Nota: `frappe/erpnext` (GPL-3.0, 41.460 ★) es
  de origen APAC y de tracción enorme, pero es ERP generalista, no energía — no cuenta como
  credencial sectorial.
- **Argentina, Chile y México: sin cambio.** Cero repos institucionales con tracción. La credencial
  LATAM verificable sigue siendo Brasil y Colombia.

### Estado al cierre del cuarto pase (2026-11-20)

**Cerrados en este pase:**

- **Foundation models de red** (estaba implícito como hueco en T4): `GridSFM`, `gridfm-datakit`,
  `gridfm-graphkit`, `RL2Grid`. Naciente pero real.
- **Sincrofasores / PMU**: ausente por completo hasta hoy. `openPDC` + `gsf`, ambos **MIT**.
- **Medición y verificación de ahorro (NMEC)**: `opendsm` (Apache-2.0). Era el hueco comercial más
  caro de la KB.
- **Scheduling de flexibilidad como plataforma**: `FlexMeasures` (Apache-2.0, LF Energy).
- **Simulación de protocolo sin hardware**: `ProtoForge` (MIT, 28 protocolos), `iec104-python`,
  `Gurux` DLMS. Desbloquea pilotos sin acceso a subestación.
- **Seguridad OT de la capa agéntica**: `mitre/caldera-ot` (Apache-2.0).
- **O&G permisivo**: `JutulDarcy.jl` (MIT), `GeoBrain` (Apache-2.0) — refuta la tesis del pase 3.
- **ERP/CRM de utility**: cerrado **como respuesta negativa verificada**. No existe ERP/CRM open
  source específico de energía con licencia MIT/Apache. La ruta es `OFBiz` (Apache-2.0) + `killbill`
  + `openmeter`, con la lógica tarifaria como desarrollo propio.

**Abiertos, con el límite medido:**

- **Agente de ejecución de trading mayorista**: cuarto pase consecutivo sin encontrarlo. `assume` y
  `elecsim` son simuladores. Parece ser un hueco estructural, no de búsqueda.
- **Foundation model de subsuelo utilizable**: existe (`GEM`) y está **bloqueado por ausencia de
  licencia**, no ausente.
- **Oferta de origen LATAM**: sin crecimiento. Sigue siendo `json-scada` + `OSHMI` (Brasil, GPL-3.0)
  y `API_XM` (Colombia, MIT). Tres repos, dos autores.
- **Oferta de origen APAC**: escasa y medida — `MyEMS`, `hass-state-grid`, `GeoBrain`, `CIG-bench`.
  Hueco de **oferta**, no de demanda: APAC lidera adopción según fuentes secundarias.
- **DERMS open source**: no se encontró ninguna plataforma DERMS completa. Hay piezas
  (`FlexMeasures`, `OpenLEADR`, `power-grid-model`), no el sistema.
- **Pesos de modelo con licencia verificada**: `huggingface.co` sigue sin resolver desde este entorno
  (sexto pase consecutivo). Ninguna afirmación sobre licencia de pesos es verificable aquí.


### Estado al cierre del quinto pase (2026-11-20)

**Cerrados en este pase:**

- **Acceso a datos de mercado y de red** → `entsoe-py` (MIT, 745 ★) para EMEA, `gridstatus` (BSD-3,
  456 ★) para North America, `open-grid-emissions` (MIT, 96 ★) para emisiones horarias de EE. UU.
  Era el gap más básico y el que llevaba más tiempo sin verse.
- **Tecno-economía de generación y de activo** → `REopt_API`, `gridpath`, `ReEDS-2.0`, `Egret`,
  `pysam`, `ROSCO`, `HOPP`, `bifacial_radiance`, `GEOPHIRES-X`.
- **SDK de edificios bajo EnergyPlus** → `OpenStudio` (660 ★) y `resstock` (147 ★, con la cláusula
  que hay que leer).
- **Datos de entrenamiento sin problema de GDPR** → `OpenSynth` (Apache-2.0, 77 ★). Responde a la
  barrera que la propia Comisión Europea declara.
- **Geotermia** → acotado: un repo usable (`GEOPHIRES-X`, MIT).
- **Hidrógeno** → acotado: tres repos permisivos, ningún ecosistema.

**Abiertos, con el límite medido (actualizado):**

- **Ejecución de mercado (pujas reales)**: cero en las cuatro regiones. Ver T25. **Es la frontera
  mejor medida de esta KB.**
- **Emisiones horarias de red fuera de EE. UU.**: `open-grid-emissions` sólo cubre EE. UU. **Gap
  nuevo, declarado explícitamente en este pase.**
- **DERMS open source completo**: sin cambios. Piezas, no sistema.
- **Oferta de origen LATAM**: cambia de naturaleza. `PyPSA-AR` (Argentina) **existe** con 10 ★ y
  **sin archivo de licencia**: ya no es gap de oferta, es **gap de permiso**. Chile y México siguen en
  **cero** verificado, y ahora se sabe que el término `eléctrico` es la causa de que las búsquedas
  por institución no encuentren nada.
- **Oferta de origen APAC**: se mueve poco pero verificado. `PyPSA-China` tiene **MIT confirmada** por
  README y `LICENSES/MIT.txt`. Precisión obligada: vive bajo la organización `PyPSA`, de liderazgo
  europeo — es un modelo **de** China, no un repo **de origen** chino. `gitee.com` → 403, **octavo
  pase consecutivo**.
- **Pesos de modelo con licencia verificada**: `huggingface.co` sigue sin resolver, **séptimo pase
  consecutivo**.
- **Confirmación primaria regulatoria**: sin cambios y ahora con más superficie expuesta. Lo añadido
  en este pase (órdenes de la FERC de junio de 2026, alerta NERC de nivel 3, hoja de ruta de la CE,
  los 75 M€ de Horizon Europe, la autorización de ANEEL a Scala, el criterio del SEA chileno) es
  **todo secundario**. `eur-lex.europa.eu` sigue devolviendo 403. Sirve para planear; **no para
  firmar**.

### Estado al cierre del noveno pase (2026-11-20)

**Cerrados o acotados en este pase**

- **Protocolo vehículo↔cargador**: cerrado. `ecog-io/iso15118` (Apache-2.0, 250 ★, 142 forks) e
  `ecog-io/josev` (Apache-2.0, 164 ★) cubren ISO 15118 -2/-20/-8. Con la advertencia de que
  `RISE-V2G` y `MicroOcpp`, las piezas más citadas, llevan ~11 meses sin push.
- **Flexibilidad doméstica EMEA**: cerrado con `enbility/eebus-go` (MIT) y `NIBEGroup/openeebus`
  (Apache-2.0). Queda **acotado** el estándar **S2**: existe tooling (`flexmeasures-s2`,
  Apache-2.0) y tiene **2 estrellas**.
- **Ingeniería IEC 61850 (configuración SCL)**: cerrado con `openscd/open-scd` (Apache-2.0, 145 ★),
  acotado por mantenimiento: 10 meses sin push, 229 issues.
- **Benchmark de forecasting de precio**: cerrado con `jeslago/epftoolbox` (Apache-2.0, 417 ★).
- **Geotermia**: inventario corregido — tres repos usables, no uno (`pygfunction` BSD-3 75 ★,
  `waiwera` LGPL-3.0 62 ★, `GEOPHIRES-X` MIT 67 ★). La tesis de T26 no cambia.
- **Capa de datos de subsuelo (O&G)**: cerrado con `lasio` (MIT, 411 ★) y `welly` (Apache-2.0,
  381 ★, sin push desde 2025-07).
- **LATAM**: ya son **dos** repos institucionales, no uno. `batuenergy/atlas-sen` (**MIT**
  rescatada, México, push de hoy) se suma a `json-scada`/`OSHMI` (Brasil).

**Abiertos, ahora con el límite medido**

- **Optimización de BESS**: **un** repo abierto con >25 ★ en toda la categoría. Gap de oferta, no de
  búsqueda.
- **Cumplimiento NERC CIP**: **cero** herramientas del sector frente al plazo de diciembre de 2026.
- **MDM / meter-to-cash**: el mejor repo tiene **7 ★** y dos años sin push.
- ~~**OpenADR 3.0**: sin implementación abierta licenciada (T45)~~ → **GAP CERRADO, NUNCA EXISTIÓ**
  (pase 13). `openleadr-rs` es **Apache-2.0 OR MIT** por `Cargo.toml`; `ElaadNL/openadr3-client` es
  Apache-2.0. Ver T45 derogada y T46.
- **Foundation models de red descargables**: `gridfm-graphkit` (Apache-2.0) **no publica
  checkpoint preentrenado**. Hay framework de entrenamiento, no modelo listo.
- **Relación DOE "GridFM 2.0" ↔ organización GitHub `gridfm/*`**: **no verificada**. Adyacente por
  nombre y tema; no afirmarla en material de cliente.
- **`Mcp-Brasil/mcp-brasil` (MIT, 1.867 ★) ¿incluye APIs energéticas?**: no verificado. Tarea
  barata y de alto retorno para el próximo pase.
- **Protocolos que GitHub no puede buscar**: "Green Button" devuelve 355.315 resultados a solas.
  Para esos, la vía es la organización o el proveedor (T43).


## T46 — `NOASSERTION` en un laboratorio nacional depende **del laboratorio**: acotación de T24

T24 estableció que en los repos de `NatLabRockies` (ex-NREL) el `NOASSERTION` es **exacto**: esas
licencias no son OSI porque añaden cláusulas reales (copyleft según el tipo de redistribuidor en
`resstock`, designación de marca en `REopt_API` y `OpenStudio`, no-endoso gubernamental). Eso sigue
siendo verdad y el proceso que T24 impuso —leer el archivo completo— sigue siendo obligatorio.

**Lo que este pase descubre es que la conclusión no se traslada a otros laboratorios.** En
`sandialabs`, la API reporta `NOASSERTION` en **todo** el portafolio energético y es un **falso
negativo** en cuatro de cinco casos:

| Repo | API | `LICENSE` leído en crudo | Cláusula añadida |
|------|-----|--------------------------|------------------|
| `snl-quest` (162 ★) | NOASSERTION | **BSD-3-Clause** | ninguna |
| `snl-pstess` (40 ★) | NOASSERTION | **texto MIT íntegro** | ninguna |
| `snl-progress` (24 ★) | NOASSERTION | **BSD-3-Clause** | ninguna |
| `pvOps` (22 ★) | NOASSERTION | **BSD-3-Clause** | ninguna |
| `OpenCSP` (13 ★) | NOASSERTION | **no existe el archivo** | — (bloqueado de verdad) |

**La causa es mecánica y generalizable:** el archivo abre con *"Copyright … National Technology &
Engineering Solutions of Sandia, LLC (NTESS). Under the terms of Contract DE-NA0003525 with NTESS,
the U.S. Government retains certain rights in this software"* **antes** del otorgamiento. Ese
preámbulo de contrato DOE rompe el clasificador de GitHub; el otorgamiento que sigue es estándar.

**Las dos mitades juntas dan la regla utilizable:** en un repo de laboratorio nacional,
`NOASSERTION` significa *"el clasificador no pudo decidir"*, y hay **dos razones posibles con
consecuencias opuestas** — cláusula añadida real (NREL: bloquea o condiciona) o preámbulo de
contrato (Sandia: no cambia nada). **Nunca se puede inferir cuál sin leer el archivo**, y leer sólo
la etiqueta falla en las dos direcciones: descarta BSD-3 usable en Sandia y acepta como permisivo lo
que en NREL no lo es.

**Corolario de método que costó dos intentos en este pase:** EPRI y Sandia nombran el archivo
`LICENSE.txt`, no `LICENSE`. Pedir sólo `LICENSE` devuelve 404 y haría declarar "sin licencia" a
`StorageVET`, `DER-VET` y `OpenDER`, tres repos **BSD-3 perfectamente usables**. Antes de declarar
ausencia de licencia hay que pedir `LICENSE`, `LICENSE.txt` y `LICENSE.md`.

## T47 — Cuando la oferta esperable es de investigación aplicada, buscar **la institución**, no la cosa

Esta es la corrección de método más rentable de la rotación, medida en repos: **~125 encontrados en
un pase**, en organizaciones que nueve pases anteriores no vieron.

La cadena de lecciones de esta KB venía siendo:

| Pase | Lección | Alcance real |
|------|---------|--------------|
| 7 | Buscar **el nombre de la norma local** (`CSIP-AUS`), no la región | Abrió APAC |
| 8 | Esa regla **no generaliza**: la norma sin comunidad no devuelve nada | Acotó la anterior |
| 9 | Buscar **la norma**, no el buzzword (`ISO 15118`, `ISO 26262`) | Abrió la capa de protocolo |
| **10** | **Buscar la institución, no la categoría** | **~125 repos de EPRI, GPA y Sandia** |

**El mecanismo por el que la búsqueda por categoría falla es que las instituciones nombran sus
herramientas con el acrónimo interno del método, y ese acrónimo no contiene ningún término de
dominio:**

| Herramienta | Qué es | Término de categoría que **no** aparece en su nombre |
|-------------|--------|----------------------------------------------------|
| `StorageVET`, `DER-VET` | Valoración de almacenamiento y DER | *battery energy storage* |
| `QuESt` (`snl-quest`) | Análisis de almacenamiento | *storage*, *BESS* |
| `ProGRESS` (`snl-progress`) | Fiabilidad probabilística con almacenamiento | *reliability*, *storage* |
| `openMIC` | Recolección de datos de medidor | *meter data management* |
| `openXDA` | Analítica de perturbaciones | *power quality*, *disturbance analytics* |
| `SPI-Tool` | Entradas estocásticas de planificación | *planning* |

El pase 9 midió `"battery energy storage" in:name,description stars:>25` → **total = 1**. La
medición era correcta y la conclusión ("la oferta abierta es un repo") era **falsa**: hay cinco
herramientas permisivas de valoración de almacenamiento, y ninguna se llama así.

**Regla operativa para los próximos pases.** Antes de declarar un gap en una categoría donde cabe
esperar investigación aplicada —fiabilidad, protección, valoración regulada, conformidad de norma—
barrer por `org:` los institutos y laboratorios que ya aparecen en la KB: `epri-dev`,
`GridProtectionAlliance`, `sandialabs`, `pnnl`, `argonne-citadel`, `lbl-srg`, `NatLabRockies`,
`entsoe`, `statnett`, `alliander-opensource`, `equinor`. Un gap declarado sin ese barrido no está
medido.

## T48 — El lado del **activo de campo** está vacío, y es exactamente donde está el presupuesto

Nueve pases midieron huecos en mercados, medición, cumplimiento y modelado de red — el lado del
**sistema**. Ninguno buscó el lado del **activo**: lo que una utility compra primero. Este pase lo
midió con ocho consultas y encontró cuatro categorías vacías:

| Categoría | Mejor oferta abierta real | Veredicto |
|-----------|--------------------------|-----------|
| Riesgo de incendio / PSPS | **nada del sector** en tres ángulos de consulta distintos | ❌ cero |
| Salud de transformador (DGA) | `engineers-tools/xDGA` **MIT, 18 ★, push 2022-06-28** | ❌ sin base viva |
| Capacidad de alojamiento de DER | `PauloRadatz/HostingCapacity_OpenDSS` **MIT, 7 ★, 2022-11-30** | ❌ sin base viva |
| Inspección de línea por visión | YOLO académicos **MIT de 34-37 ★** (2024-2025); el de **145 ★ sin licencia** | ❌ sin base viva |
| Fuga de metano | `STARCOP` **GPL-3.0** 74 ★; `MethaneMapper` **sin licencia** 85 ★ | 🟡 existe, no permisivo |
| Inversor grid-forming | `GridFormingConverters` **sin licencia** 140 ★ (2020); modelos WECC de `pnnl` **sin licencia** | 🟡 existe, no permisivo |

**La asimetría es la tesis.** El open source energético es fuerte donde el publicador es un
**operador de red o un instituto** —que modela el sistema— y vacío donde el dueño del problema es
**el propietario del activo**, que no publica porque el modelo *es* su ventaja operativa. Eso explica
la forma del mapa mejor que cualquier argumento de madurez: no es que la categoría sea joven, es que
**nadie tiene incentivo para publicarla**.

**Consecuencia comercial directa, y es buena noticia:** estas categorías tienen presupuesto aprobado
y **no** tienen acelerador que un competidor pueda forkear. Son desarrollo a medida sobre bases
genéricas (`OpenDSS`/`pandapower` para red, visión por computador estándar para inspección) y hay que
presupuestarlas como desarrollo. Lo que **no** se puede hacer es prometer un acelerador reutilizable,
ni estimarlas como integración.

**Y una advertencia de medición que se repitió en serie:** **cuatro de las cinco consultas chocan
con herramientas de desarrollador que ocupan el término.** `wildfire` es un plugin de Vim de 605 ★ y
uno de Neovim de 270 ★; `hosting capacity` es un script de Oracle Cloud de 1.309 ★; `grid forming`
es un framework JavaScript de 492 ★; `SMR`/`nuclear` es un reproductor de música de 18.970 ★ y tres
mods de Minecraft; `PSPS` devuelve 32.500 resultados de listas genéricas. Es T35 en su forma más
peligrosa: **no devuelven cero, devuelven miles de resultados equivocados** — que es lo que hace que
el error pase inadvertido.

## T49 — El techo de verificación ya no es sólo técnico: los registros regulatorios primarios no resuelven

T12 estableció que el techo de verificación es la red, y T44 lo afinó al endpoint. Este pase lo
extiende al **dominio regulatorio**, que es el que más importa cuando el entregable es un expediente:

| Dominio | Resultado desde este entorno | Qué queda sin verificar |
|---------|------------------------------|-------------------------|
| `eur-lex.europa.eu` | **no resuelve** (séptimo pase consecutivo con fallo) | `COM(2026) 501`, fechas del AI Act, Reglamento (UE) 2026/1744 |
| `energy.ec.europa.eu` | **no resuelve** | Hoja de ruta de digitalización e IA en energía, acuerdo tripartito |
| `apec.org` | **no resuelve** | Declaración ministerial de energía de APEC 2026 |
| `huggingface.co` | no resuelve (sexto pase consecutivo) | Licencias de pesos de modelos |
| `raw.githubusercontent.com` | **200** | Licencias de repo: ✅ canal confirmado por décima vez |
| `search/repositories` (vía `gh api`) | **200** | Metadatos de repo: ✅ 56/56 resueltos este pase |

**La consecuencia práctica es una regla de redacción, no una queja de infraestructura:** esta KB
puede afirmar con primera mano **cualquier cosa sobre un repo** y **ninguna cosa sobre una norma**.
Toda fecha regulatoria de este documento es concordancia de fuentes secundarias. En un entregable de
cliente, las fechas de código se citan; las fechas de norma **se verifican en el registro oficial
antes de firmar**. La distinción tiene que viajar escrita, porque las dos parecen igual de duras en
una tabla.

## T50 — EMEA convirtió la regulación en un **contrato tripartito**, y ahí está el expediente facturable

T37 observó que las cuatro regiones convergieron en el mismo instrumento: **acceso condicional** a la
red. Este pase encuentra la forma contractual que EMEA le está dando, y es más específica y más
vendible que una obligación de cumplimiento.

La hoja de ruta europea prevé publicar en el **segundo semestre de 2026** un **acuerdo tripartito
modelo** entre **operador de datacenter + parte energética + autoridad pública** (fuente secundaria;
ver T49). Un contrato modelo con tres firmantes obliga a que **cada parte traiga un expediente
técnico**:

| Firmante | Lo que tiene que poder demostrar | Con qué se construye en esta KB |
|----------|----------------------------------|--------------------------------|
| Operador de datacenter | Perfil de carga, **flexibilidad comprometida y verificable**, plan de eficiencia | `vessim`, `dcgym`/`dchub`, `carbon-aware-sdk`, `FlexMeasures` |
| Parte energética (TSO/DSO/generador) | Estudio de conexión, impacto en red, escenarios | `pandapower`, `PyPSA`, `power-grid-model`, `plexos2duckdb` |
| Autoridad pública | Trazabilidad y auditoría de ambos expedientes | `openHistorian` + `openXDA` como registro, `opendsm` para M&V |

**Por qué esto es mejor negocio que "cumplimiento del AI Act":** el cumplimiento es un gasto que el
cliente intenta minimizar; un contrato de conexión es la **condición para que su datacenter exista**.
Y la flexibilidad que firme ahí tiene que ser **medida y verificada de forma continua**, no declarada
una vez — lo que convierte un proyecto de documentación en una plataforma operativa con mantenimiento
recurrente. Es la misma conversión que T18 identificó para la verificación del ahorro, aplicada al
mayor consumidor marginal de la década.

## T51 — El perfil de licencia también cambia con la **geografía de la institución que publica**, y favorece a Norteamérica

T9 estableció que el perfil de licencia cambia por **subsector**. Este pase añade un segundo eje, y
tiene consecuencia directa sobre qué se puede prometer en cada región:

| Origen | Quién publica | Licencia dominante | Qué permite en un entregable |
|--------|---------------|-------------------|------------------------------|
| **EMEA** | Operadores de red y TSOs (RTE, Alliander, Elia, Statnett) y la familia **LF Energy** | **MPL-2.0** de forma consistente | Integración sí; **marca blanca con motor modificado no** (copyleft por archivo) |
| **EMEA** | Consorcios académicos (`oemof`, `pypsa`, TU München) | **MIT** | Libre |
| **North America** | **EPRI** (59 repos), **Sandia** (30) | **BSD-3-Clause** | Libre, incluida marca blanca |
| **North America** | **Grid Protection Alliance** (66 repos) | **MIT** | Libre, incluida marca blanca |
| **North America** | **NatLabRockies** (ex-NREL) | BSD-3 **con cláusulas añadidas** | Condicionado: marca, no-endoso, y en `resstock` según **quién es el cliente** (T24) |
| **LATAM** | Instituciones de mercado (XM, Batu Energy) y académicos | **MIT** cuando hay licencia; **ausente** con frecuencia | Caso por caso (T20) |

**La lectura comercial, que invierte un supuesto de nueve pases de esta KB:** el stack abierto de la
energía *no* es predominantemente europeo y copyleft. Lo era en la muestra que esta KB había
construido. Con EPRI, GPA y Sandia catalogados, **la base institucional norteamericana es más
permisiva que la europea** — BSD-3 y MIT frente a MPL-2.0.

Para un cliente que quiere **producto propio** con motor modificado y sin obligación de publicar:
partir de `openHistorian`/`openXDA` (MIT), `StorageVET`/`DER-VET`/`snl-quest` (BSD-3) y
`DLMS-COSEM` (BSD-3) da mejores términos que la ruta LF Energy. La ruta europea sigue siendo la
correcta cuando lo que se necesita es **el modelo de red europeo** y su interoperabilidad
(CGMES, `pypowsybl`, `power-grid-model`), donde no hay equivalente norteamericano. **La elección de
base ya no es técnica ni regional por defecto: es una decisión de licencia, y hay que tomarla
explícitamente en la fase de propuesta.**

---
*Investigado 2026-11-20 en diez pases. Lo verificado de primera mano es, sin excepción, lo que vive
en GitHub; todo lo regulatorio y de mercado es secundario y está marcado como tal (ver T49).*

## T52 — Un 404 en `README.md` no es un repo vacío: AsciiDoc es el formato de la ingeniería industrial europea

El canal de verificación de esta KB sondea `raw.githubusercontent.com/{repo}/{branch}/README.md`. Es
barato y funciona —salvo en la familia de repos donde más importa. `statnett/Talk2PowerSystem`
devuelve **404 en cinco variantes** (`main/README.md`, `master/README.md`, `main/readme.md`,
`main/README.rst`, `main/docs/index.md`) y tiene documentación extensa: su README se llama
**`ReadMe.adoc`**.

**AsciiDoc es el formato habitual de documentación en ingeniería industrial europea** — Eclipse,
consorcios IEC, TSOs. Y es justamente la población de repos que esta KB más valora (origen EMEA,
autoría institucional, norma IEC). El sesgo es por tanto **sistemático y dirigido contra el material
de mayor valor**, no aleatorio.

**Regla operativa:** antes de concluir que un repo institucional europeo está indocumentado, probar
`ReadMe.adoc`, `README.adoc`, `README.asciidoc`. Y un 404 de README **nunca** justifica por sí solo
una conclusión sobre el contenido del repo: en este caso costó dos pases clasificar como "precedente"
lo que era una arquitectura de referencia con ontología y conector incluidos.

## T53 — La oferta europea de investigación vive en GitLab autoalojado, y GitHub indexa espejos que pierden la licencia

Hallazgo de primera mano, leído en el campo `description` de la propia API, no inferido:
`DTUWindEnergy/TopFarm2`, `OptiWindNet`, `WindEnergyToolbox` y `WindGym` **se describen como
"Mirror of https://gitlab.windenergy.dtu.dk/..."**. El repositorio canónico de la ingeniería eólica
europea está en un GitLab institucional; lo que GitHub indexa son réplicas.

Dos consecuencias, y la segunda es la que cuesta dinero:

1. **Toda medición de oferta que esta KB haya hecho con consultas de GitHub subestima a las
   instituciones europeas.** Varios de los "ceros" históricos de este KB pueden ser ceros de índice,
   no de oferta — el mismo error de categoría que T47 y el pase 10 ya corrigieron dos veces, ahora en
   su versión geográfica. No se sabe cuántos; se sabe que el sesgo existe y en qué dirección va.
2. **El espejo puede perder el archivo de licencia.** `PyWake` —85 ★, el modelo de estela más citado
   del clúster— **no tiene `LICENSE` en `main`, `master` ni `develop`** en GitHub. Antes de descartar
   una pieza europea como "no proponible por licencia", hay que ir al GitLab de origen: la licencia
   puede estar allí y el problema ser del espejo.

**Regla operativa:** para oferta de origen EMEA, GitHub es un índice incompleto. `gitlab.com`, los
GitLab institucionales (`gitlab.windenergy.dtu.dk`, `git.rwth-aachen.de`, los de Fraunhofer) y el
Eclipse Marketplace son fuentes de primer orden, no complementos.

## T54 — La licencia permisiva no estándar: un tercer estado entre "permisiva" y "sin licencia"

T46 estableció que `NOASSERTION` en un laboratorio nacional depende del laboratorio. Este pase añade
el caso que no es ni rescate ni descarte. `pnnl/neuromancer` (1399 ★) y `pnnl/ExaGO` reportan
`NOASSERTION`, y en crudo tienen la **licencia propia de Battelle Memorial Institute**: concede uso,
copia, modificación, fusión, publicación, distribución, sublicencia y venta, con retención de aviso y
cláusula de no-uso-del-nombre. Sustancialmente **es BSD-3**.

Pero **no es un identificador SPDX**. Y eso tiene tres efectos operativos concretos:

- **No pasa un escáner automático de licencias** (FOSSA, Black Duck, Snyk License): aparecerá como
  desconocida y bloqueará un *pipeline* de cumplimiento del cliente.
- **Requiere visto bueno legal explícito**, una vez, por texto — no por etiqueta.
- **No se debe anotar como "BSD-3" en un inventario.** Decir "BSD-3" es cómodo y es falso; lo correcto
  es "permisiva no estándar (Battelle), equivalente funcional a BSD-3, revisada en crudo el
  2026-11-20".

El mismo patrón aplica a `virtual_test_bed` por el otro extremo: **CC-BY-4.0 no es una licencia de
software**. De una licencia Creative Commons no se hereda permiso de software, aunque el contenido
sea técnicamente utilizable. Son modelos de reactor, no código, y conviene decirlo antes de meterlos
en un pipeline.

**Taxonomía de licencia que esta KB debería usar desde aquí:** (1) SPDX permisiva, (2) **permisiva no
estándar** (texto propio institucional — proponible con revisión legal), (3) copyleft, (4) licencia de
datos/documentación (CC), (5) no comercial (bloqueante), (6) sin archivo de licencia (no proponible).
Los pases anteriores colapsaban (1) y (2), y mezclaban (4) y (5) dentro de "rescatada".

## T31 — `NOASSERTION` no es un dato: es una pregunta sin responder, y la respuesta depende de la institución

El quinto pase estableció **T24**: "`NOASSERTION` en un laboratorio nacional no es un defecto de la
API: es el dato correcto". Era cierto en su muestra y **se ha estado generalizando mal**. Este pase
resolvió a mano cuatro repos `NOASSERTION` fuera de ese perfil (un TSO europeo, una universidad
australiana, un autor individual) y **tres de los cuatro tenían licencia OSI estándar**:

| Repo | API | Realidad | Causa del falso negativo |
|---|---|---|---|
| `Energinet-SimTools/IMTB` | `NOASSERTION` | **MPL-2.0** | MPL **reescrita en Markdown** (`# Mozilla Public License`, `### 1.1.`) |
| `UNSW-CEEM/NEMOSIS` | `NOASSERTION` | **GPL-3.0-or-later** | Cabecera GPL **indentada**, precedida del nombre del programa |
| `AlexanderHoogsteyn/ClariGrid` | `NOASSERTION` | **Apache-2.0** | Texto canónico íntegro; falso negativo sin causa aparente |
| `Energinet-SimTools/MTB` | `NOASSERTION` | **no-OSI, revocable** | Aquí sí era correcto (ver T33) |

**La regla correcta: `NOASSERTION` significa "el *matcher* de GitHub no reconoció el fichero", no
"no hay licencia".** En laboratorio nacional norteamericano suele resolverse en licencia propia (T24).
En TSO europeo y universidad, suele resolverse en **licencia OSI mal formateada**.

Lo que hace esto grave y no anecdótico es que **el coste del error es asimétrico en las dos
direcciones**:

- Descartar `NEMOSIS` (113 ★, la capa de acceso a datos del NEM) por "sin licencia" = **perder el
  acceso a una región entera** por un problema de indentación.
- Dar por permisivo el `MTB` de Energinet (83 ★) = **riesgo contractual** en el entregable.

Procedimiento obligatorio antes de concluir cualquier cosa sobre licencia: sondear `LICENSE`,
`LICENSE.md`, `LICENSE.txt`, `COPYING`, `LICENCE` contra las ramas `main` y `master`, y **leer las
primeras líneas**. Se añade a la lista de trampas de verificación de esta KB, junto con el `.adoc`
del pase 11, la rama por defecto del sexto y las cuatro licencias de `pypsa-eur`.

## T32 — El stack eléctrico australiano es copyleft en la capa de datos, y eso decide la arquitectura antes de escribir código

APAC pasó en este pase de ~2 a más de 30 repos, y el reparto de licencias **no es aleatorio: sigue la
capa**.

- **Copyleft (GPL-3.0): toda la capa de entrada de datos y de supuestos.** `NEMOSIS` (histórico),
  `NEMSEER` (pronósticos), `isp-workbook-parser` (IASR), `isp-trace-parser` (series), `ISPyPSA`
  (expansión de capacidad).
- **Permisivo (BSD-3 / MIT): toda la capa de modelo.** `nempy` (despacho), `NEMED` (emisiones),
  `DER_disturbance_analysis`, `nem-bidding-dashboard`, `market-control-room`.

El GPL cae justo donde **no se puede esquivar**: no existe producto analítico del NEM que no pase por
`NEMOSIS`. La consecuencia práctica no es que Australia esté cerrada, es que **la frontera de
licencia hay que dibujarla en el diagrama de arquitectura antes de la primera línea de código**:
servicio de datos GPL aislado (proceso o contenedor propio, interfaz de datos, sin enlazado) y lógica
propietaria del cliente al otro lado, embebiendo `nempy` y `NEMED` que sí lo permiten.

**Esto generaliza y es el valor del hallazgo:** T9 decía que "el perfil de licencia cambia por
subsector, no por tecnología". Australia añade un eje: **el perfil de licencia cambia por *capa de la
pila*.** La capa de ingesta tiende a copyleft (la escriben académicos y consorcios que quieren que
las mejoras vuelvan); la capa de modelo tiende a permisiva (la escriben para que se adopte). Vale la
pena comprobar si el patrón se repite en las otras tres regiones — sería una regla de selección
reutilizable, no una curiosidad australiana.

## T33 — En este sector existe la licencia **revocable**, y ningún verificador automático la detecta

[`Energinet-SimTools/MTB`](https://github.com/Energinet-SimTools/MTB) (83 ★, 24 forks, push
2026-11-19), el repo más estrellado del TSO danés, lleva un `LICENSE.md` que **no nombra ninguna
licencia**. Concede *"a worldwide, non-exclusive, non-payable right to use, modify and distribute the
MTB"* y a continuación:

> **"Energinet may withdraw or modify the right to use, modify and distribute."**
> **"All intellectual property rights, including copyright to the MTB remains at Energinet."**

Un permiso **revocable unilateralmente** no es open source bajo ninguna definición: no hay licencia
OSI que permita retirar el derecho ya concedido. Y la diferencia con "sin licencia" importa, porque
el riesgo es de otra naturaleza: no es que falte el permiso, es que **el permiso puede desaparecer
después de que el entregable esté en producción en el cliente**.

**Por qué ningún automatismo lo ve:** no hay cadena SPDX que *grepear*. No aparece `MIT`, ni
`Apache`, ni `GPL`, ni `MPL`. Un verificador de identificadores de licencia **no encuentra nada** y
clasifica el repo como "sin licencia" — que resulta ser la clasificación operativa correcta (T20,
"bloqueada, distinta de ausente") **por el motivo equivocado**, y por pura suerte. Si el mismo texto
hubiera incluido la palabra "MIT" en cualquier parte, el verificador lo habría aprobado.

La defensa es de procedimiento y no es automatizable: **cualquier repo institucional con muchas
estrellas y `NOASSERTION` se lee a mano antes de proponerlo.** Es poco trabajo (son pocos repos) y
cubre el caso de mayor impacto.

Uso legítimo del `MTB`, que lo tiene: como **especificación de los requisitos de prequalificación de
Energinet**. Un proyecto de cumplimiento de red en Dinamarca necesita saber qué comprueba el banco;
eso se lee sin incorporar el código. Lo que no se puede es empaquetarlo y vendérselo a un cliente.

## T34 — La capa agéntica de red no estaba ausente: estaba publicada en el vocabulario del motor, no del sector

Entre los pases 4 y 11, esta KB registró **siete u ocho veces** "cero agentes de operación de red", y
lo atribuyó a inmadurez del sector. Este pase encontró
[`powsybl/pypowsybl-mcp`](https://github.com/powsybl/pypowsybl-mcp) (MPL-2.0, `Copyright (c) 2026,
RTE`, arXiv 2607.14158), que expone load flow, seguridad N-1 y análisis de sensibilidad como
herramientas MCP.

**No era inmadurez: era vocabulario** — y es la cuarta confirmación consecutiva del mismo fallo
(pase 10: `StorageVET`; pase 11: `HELICS`; este pase: `Open-ISP` y `pypowsybl-mcp`). La capa agéntica
de red **no se publica como "grid agent"**: se publica *dentro de la organización del motor de red*,
por el equipo del operador, y se anuncia en un paper de posición en vez de en un README promocional.
Buscar "AI agent grid" nunca iba a encontrarla.

**La receta de búsqueda que esto deja, y que debería aplicarse a las demás industrias de esta
rotación:** no buscar la función (*"agente de X"*), buscar **el motor que la función necesita** y
mirar si su organización ha publicado una capa MCP o de herramientas encima. `powsybl` → `pypowsybl-mcp`.
`EnergyPlus` → `energyplus-mcp`. `OpenDSS` → `opendss-mcp-server`. `PyPSA` → `pypsa-mcp`. El patrón
es tan regular que **predice**: donde haya un motor de simulación con comunidad, buscar su servidor
MCP antes de declarar el gap.

Corolario sobre madurez, para no sobrevender: `pypowsybl-mcp` tiene **7 ★ y 2 forks**, transporte
HTTP (no stdio, el servidor debe estar ya corriendo) y **sesiones en memoria que se pierden al
reiniciar**. Es un cimiento institucional joven. Proponerlo honestamente significa decir que el
proyecto va a contribuir a él.

## T35 — En MCP energético la procedencia institucional pesa más que las estrellas

Medición completa de este pase, ocho servidores MCP energéticos de la cola larga, todos verificados
por API: **rango 0–4 ★, y sólo uno con forks > 0**. Licencias buenas (casi todo MIT/Apache-2.0),
actividad decente (cinco con push en 2026), **comunidad inexistente**.

Al lado: `pypowsybl-mcp` con 7 ★ es proponible, y `Power-Agent/PowerMCP` (MIT, **238 ★**, 67 forks)
es el centro real de la categoría. La variable que separa a los dos grupos no es la licencia ni la
actividad ni el número de estrellas en términos absolutos: es **si hay una institución detrás que
responda del código**.

Esto invierte, para esta categoría, la heurística habitual. Un repo de 7 ★ con un TSO detrás es mejor
apuesta que uno de 4 ★ sin nadie, aunque la diferencia de estrellas sea estrecha. Y liga con **T19**
("las estrellas de GitHub ya se compran en este sector"): cuando la métrica es manipulable y los
números son pequeños, **la procedencia es la señal de calidad más fiable que queda**.

Regla operativa: en MCP energético, **la cola larga es material de referencia y de copia de patrón,
nunca dependencia**. Para dependencia, exigir institución.

## T36 — El gap de LATAM dejó de ser de existencia y pasó a ser de licenciamiento

Durante varios pases, y en varias industrias de esta rotación, el hallazgo LATAM fue "cero repos de
origen regional". Este pase barrió los operadores de la región (CAMMESA, CENACE México, CENACE
Ecuador, Coordinador Eléctrico de Chile) y **encontró repos activos**: `cammesa-dashboard` (push
2026-11-20), `CENACE-CHALLENGE` (2026-11-17), `cenace-monitor` (2026-11-20), `cammesa-api` (MIT, pero
parado desde 2017).

**Tres de los cuatro no tienen licencia.** El muro se movió: **ya no es "no hay repos", es "los repos
están sin licencia"** (T20: bloqueada, distinta de ausente).

La diferencia es importante por dos razones:

1. **Es un diagnóstico distinto.** Un gap de existencia significa que el ecosistema no está; un gap
   de licenciamiento significa que **está y no se puede usar**. Lo segundo es un problema de práctica
   de la comunidad, no de capacidad técnica de la región.
2. **Es accionable a coste cero, y lo primero no lo era.** Son repos de autor individual. Un *issue*
   pidiendo que añadan una licencia es una contribución que cuesta minutos y que, si prospera,
   desbloquea la pieza. Es la primera vez en esta KB que un gap regional tiene una acción concreta
   asociada en vez de "seguir buscando".

El dato institucional LATAM sigue siendo escaso y vale recordarlo: el único usable de origen
institucional sigue siendo `equipoanaliticaxm/api_xm` (XM, Colombia). Y **Brasil sigue en cero**: el
mayor mercado de datacenter de la región no tiene presencia de código abierto de su operador (ONS)
tras doce pases — el gap de mayor valor potencial que queda en LATAM.

## T47 — La capa de medición es donde se concentran las licencias no-OSI, y la tracción engaña

Añadida en el decimotercer pase (2026-11-20). Generaliza T20 ("sin licencia" = bloqueada, distinta de
ausente) y T33 (existe la licencia revocable, indetectable por SPDX).

El pase 12 encontró **una** licencia revocable (Energinet `MTB`) y la registró como caso. El pase 13
barrió la capa de medición (`SunSpec`, `IEC 62056`, `SAREF`) y encontró que **no era un caso aislado
sino una familia con cuatro clases distintas**, todas informadas como `NOASSERTION` por la API:

| Clase | Ejemplo | ★ | Efecto en un entregable |
|-------|---------|---|------------------------|
| Permisiva **con tope de usuarios** | `UtilitechAS/amsreader-firmware` — *Fair Source License 0.9*, `Use Limitation: 5 users` | **471** | **Bloqueo duro.** Un tope de 5 usuarios no se resuelve con atribución |
| **No comercial** | `bolagnaise/PowerSync` — *PolyForm Noncommercial 1.0.0* | 96 | **Bloqueo total.** Un encargo es uso comercial por definición |
| **Revocable** (T33) | `Energinet-SimTools/MTB` | 83 | **Bloqueo de continuidad**, no de atribución |
| **Permisiva en sustancia, no OSI** | `universaldevices/oadr30` — *"Universal Devices Free/MIT License"* de redacción propia | 10 | **No bloquea**: requiere lectura legal, no descarte |

**La regla práctica, que es la parte nueva:** en esta capa **la tracción y la usabilidad legal están
descorreladas**, y es la única capa de esta KB donde eso ocurre de forma sistemática. Los sustitutos
limpios tienen **menos** estrellas que las piezas bloqueadas:

| Bloqueada | ★ | Sustituto limpio | ★ |
|-----------|---|------------------|---|
| `binsentsu/home-assistant-solaredge-modbus` (sin licencia) | 420 | `WillCodeForCats/solaredge-modbus-multi` (Apache-2.0) | 343 |
| `matthijskooijman/arduino-dsmr` (sin licencia, parado 2023) | 145 | `lvzon/dsmr-p1-parser` (Apache-2.0) | 60 |
| `UtilitechAS/amsreader-firmware` (Fair Source, 5 usuarios) | 471 | `pwitab/iec62056-21` (BSD-3) / `volkszaehler/mbmd` (BSD-3) | 89 / 281 |

**Consecuencia para el método de esta KB: en la capa de consumidor/*prosumer*, el filtro de licencia
va ANTES del filtro de popularidad.** En las capas de motor de red, entornos RL y laboratorio
nacional, ordenar por estrellas da una primera aproximación razonable. Aquí da sistemáticamente la
respuesta equivocada, porque el repo popular de esta capa nació como proyecto de aficionado con
licencia elegida para proteger al autor, no para habilitar reutilización comercial.

**Y la asimetría del coste, que explica por qué merece una entrada propia:** descartar una pieza
limpia por pereza cuesta una alternativa; meter `amsreader-firmware` en un diagrama de arquitectura y
descubrir el tope de 5 usuarios en la revisión legal del cliente cuesta **el rediseño de la capa de
adquisición a mitad de proyecto**.

## T48 — Un negativo nuevo no gana a un positivo verificado sólo por ser más reciente

Añadida en el decimotercer pase. Es una regla de **gobierno de la propia KB**, no una observación del
sector, y nace del error más caro que esta KB ha cometido y registrado (ver T45 derogada y T46).

**Lo que pasó:** un pase resolvió correctamente la licencia de `openleadr-rs` como doble MIT /
Apache-2.0 y lo escribió en una tabla titulada *"Licencias rescatadas leyendo el archivo crudo"*. Un
pase posterior volvió a medirla con una lista de sondas más corta, obtuvo 404 —correctamente, porque
`LICENSE` no existe con ese nombre en ese repo— y **escribió la conclusión contraria sin consultar el
registro propio**. El dato falso se propagó a tres archivos y sostuvo una receta entera que
recomendaba trabajo innecesario.

**La regla:**

> Antes de escribir un hallazgo **negativo** —"sin licencia", "cero repos", "no existe", "no hay
> implementación"— **buscar la entidad en la propia KB**. Si existe un registro positivo previo, el
> negativo nuevo **debe explicar la discrepancia**, no sobrescribirla.

**Por qué el sesgo correcto es asimétrico y no neutral.** Un positivo verificado es la salida de una
medición que **encontró algo**: alguien leyó un archivo y lo citó. Un negativo es la salida de una
medición que **no encontró nada**, y eso tiene dos causas posibles —no existe, o no se buscó bien— que
son indistinguibles desde dentro del resultado. Esta KB tiene **el registro acumulado de la segunda
causa**: `PRODIST`, `hydrogen` con paréntesis, `IEEE 1547`, `AMI`, `reservoir`, *forks* no indexados,
`NOASSERTION`, `master` frente a `main`, y ahora `LICENSE-MIT`. Nueve maneras documentadas de medir
cero sin que el cero sea real.

**Coste asimétrico, que es el argumento final:** un falso positivo mete un repo malo en una tabla y
se corrige en la siguiente revisión. Un falso negativo **borra una capacidad del catálogo y nadie la
vuelve a buscar, porque ya está "medida"** — el gap falso de OpenADR 3.0 sobrevivió dos pases por eso
exactamente, y lo que lo rompió no fue una búsqueda nueva sino **leer el registro propio**.

**Aplicación concreta para el próximo pase, en orden de coste creciente:**

1. `grep` de la entidad en los 8 archivos antes de escribir cualquier negativo. Coste: segundos.
2. Re-verificar los repos de **Rust** que esta KB o sus hermanas clasificaron "sin licencia" leyendo
   sólo `LICENSE`. Firma buscable: **`LICENSE` 404 en todas las ramas + repo vivo con tracción**.
3. Barrer los `NOASSERTION` pendientes leyendo el **manifiesto del gestor de paquetes** primero (T46).

## Decimocuarto pase (2026-11-21): "un repo, una licencia" es un supuesto, no un hecho — y el tamaño del archivo es el detector

**Titular del pase: tres repos de esta KB tienen una estructura de licencia que ningún instrumento
de SPDX único puede expresar, y uno de ellos cambia la arquitectura de un EMS de cliente.** La API
de GitHub, un badge de licencia y cualquier `grep` de identificador devuelven **un** valor por repo.
Este pase midió tres casos en los que **ese valor único es incompleto o engañoso**, y los tres se
detectaron por la misma señal barata: **el tamaño en bytes del archivo de licencia.**

### Las tres clases, con el caso medido

| Clase | Caso medido | Qué reporta el instrumento | Qué es en realidad |
|-------|-------------|----------------------------|--------------------|
| **1. Partida por componente** | `OpenEMS/openems` | `AGPL-3.0` (un solo valor) | **EPL-2.0** en Edge y Backend, **AGPL-3.0** sólo en la UI. Dos archivos: `LICENSE-EPL-2.0` (14.474 B) y `LICENSE-AGPL-3.0` (35.184 B) |
| **2. Obra colectiva con lista de materiales** | `openremote/core` | `AGPL-3.0` (correcto) | AGPL-3.0 **+ 2.697 líneas de inventario de licencias de dependencias**. `grep LESSER` → **35** aciertos, `grep "GNU GENERAL PUBLIC"` → **30**: un detector naíf la etiqueta LGPL o GPL |
| **3. Concesión en forma de "notice" corto** | `vodikus/ha_tarifas_energia_brasil` | `NOASSERTION` | **GPL-3.0-or-later válida**, expresada como el aviso corto de 715 B en vez del texto verbatim. La API no la reconoce porque **no es el texto canónico** |

A éstas se suma la clase que trajo el pase de automotive de la KB hermana —**concesión sólo en el
manifiesto** (`Apache-2.0` en `package.json`, sin ningún `LICENSE`)— con lo que van **cuatro formas
distintas en que la licencia real de un repo no coincide con el identificador que se publica.**

### El detector, y es de coste cero

**El tamaño del archivo de licencia es un discriminador de clase.** Medido repetidamente en este
pase y en los anteriores:

| Bytes | Lo que suele ser | Acción |
|-------|------------------|--------|
| **~1.000–1.100 B** | MIT o BSD-3 verbatim | Leer las 3 primeras líneas y listo |
| **~700 B** | **Aviso corto de GPL/LGPL**, no el texto completo | ⚠️ Leer entero: concesión válida que la API suele marcar `NOASSERTION` |
| **11.357 B** | Apache-2.0 verbatim | Constante delatora; aparece idéntica en repos sin relación |
| **14.474 B** | **EPL-2.0 verbatim** | Nuevo en este pase |
| **~35.000 B** | GPL-3.0 o **AGPL-3.0** verbatim | Distinguir con `grep -c affero` |
| **> 50.000 B** | **No es una licencia: es una lista de materiales** | Leer la cabecera para la concesión propia, y tratar el resto como inventario de dependencias |

> **Regla operativa nueva (T55), para toda la flota de KBs:**
> **Antes de escribir la licencia de un repo, mirar cuántos archivos de licencia tiene y cuánto pesan.**
> Un `LICENSE` de 1 KB y un `LICENSE` de 170 KB no son el mismo tipo de afirmación. Si hay **más de
> un** archivo `LICENSE-*`, **la licencia del repo no es un valor único** y hay que leer la sección
> *License* del `README` para saber **qué componente lleva cuál**.
> Corolario, que es el que duele: **el `LICENSE` 404 en todas las ramas no significa "sin licencia"**
> —regla que esta KB ya tenía— y aquí se refina: en `OpenEMS` el 404 ocurría porque **había dos
> archivos, ninguno llamado `LICENSE`.**

### Por qué esta clase de defecto es la más cara de todas

Las demás trampas de licencia de esta KB producen **falsos negativos**: un repo utilizable queda
fuera del catálogo. Ésta produce **las dos** a la vez y en la dirección peor:

- `OpenEMS` etiquetado `AGPL-3.0` **descartó de facto la plataforma EMS más desplegada de EMEA**
  (1.634 ★, utilities europeas) para cualquier producto propietario. Coste: una capability borrada.
- Si en cambio se hubiera creído la Receta 35 (`EPL-2.0` a secas), un equipo habría puesto la **UI
  AGPL** en un SaaS multi-tenant **sin ofrecer el código fuente**. Coste: un incumplimiento real.

**El mismo dato mal resumido produce o una oportunidad perdida o una infracción, según en qué
dirección se equivoque.** Por eso la licencia por componente se escribe por componente, con el byte-read
de cada archivo, y nunca como un identificador suelto en una celda.

## Los ceros re-medidos con consultas CORTAS: dos se rompen, uno se confirma

Aplicada la lección transferida del pase de automotive de la KB hermana —**`search/repositories`
indexa sólo nombre, descripción y topics, y hace AND de todos los términos, así que una frase larga
devuelve un cero literal**— se re-ejecutaron los ceros registrados de esta KB con consultas de una o
dos palabras. El resultado reproduce exactamente el patrón de la KB hermana.

| Cero registrado | Consulta corta | Resultado | Veredicto |
|-----------------|----------------|-----------|-----------|
| *"Optimización de BESS: **un** repo abierto con >25 ★ en toda la categoría. Gap de oferta, no de búsqueda"* | `bess stars:>25` / `topic:battery-energy-storage` | **3** repos >25 ★ utilizables, no uno | ❌ **era gap de búsqueda en parte** |
| *"Cumplimiento NERC CIP: **cero** herramientas del sector frente al plazo de diciembre de 2026"* | `topic:nerc-cip` | **21 repos**, ~8 energéticos MIT/Apache | ❌ **falso**; ver la forma del cero abajo |
| *"MDM / meter-to-cash: el mejor repo tiene 7 ★ y dos años sin push"* | `meter-to-cash` | 21 repos, **todos 0-1 ★ y sin licencia** | ✅ **confirmado, y ahora afirmable** |
| *"`gridfm-graphkit` no publica checkpoint preentrenado"* | lectura directa del `README` | Confirmado: todo `--model_path` es un artefacto **local de MLflow** | ✅ **confirmado por segunda vez** |
| *"CERO repos de origen LATAM en este barrido"* | `aneel` / `cammesa` / `cenace` | **Una capa entera** de acceso al dato del regulador | ❌ **falso**; ver `intel/market.md` |

**Tres de cinco ceros de esta KB eran artefactos del instrumento.** Es la misma proporción que midió
el pase de automotive, y confirma que el defecto **no era local a esa KB**: es una propiedad del
canal de búsqueda que afecta a toda la flota.

### La forma del cero de NERC CIP, que es lo que hay que decirle al cliente

El cero era falso, pero **la conclusión comercial apenas cambia**, y decirlo con precisión es más
valioso que el cero:

- `topic:nerc-cip` devuelve **21 repos**. Los energéticos relevantes van de **0 a 23 ★**.
- El de más tracción, [`ynotbhatc/rego_policy_libraries`](https://github.com/ynotbhatc/rego_policy_libraries)
  (**Apache-2.0** byte-read 11.357 B, 23 ★ / 2 forks / **17 issues abiertos**, push 2026-11-20), no
  es específico de energía: es una librería de **política de cumplimiento ejecutable en OPA Rego**
  (CIS Benchmarks, DISA STIGs, NIST) que **incluye** NERC.
- Los específicamente NERC CIP son **plantillas y checklists**, no herramientas: `nerc-cip-checklists`
  (MIT, 0 ★), `nerc-cip-readiness-evidence-bundle` (MIT, 1 ★), `energy-compliance-starter-kit`
  (MIT, 1 ★).

> **La frase correcta para una propuesta, que ya no es "no hay nada":** *"frente al plazo de
> diciembre de 2026 existen al menos ocho proyectos abiertos de cumplimiento NERC CIP con licencia
> permisiva; ninguno pasa de 23 estrellas y los específicos del estándar son plantillas, no
> herramientas ejecutables. **Hay material de arranque y no hay producto.**"*

Eso es exactamente la forma de cero que esta KB ya midió en agentes de operación de red: **el código
existe, la comunidad no.** Y es, otra vez, un hueco de producto —no de búsqueda— pero ahora
**cuantificado** en lugar de afirmado.

## T55 — La licencia de un repo no es necesariamente un valor único, y el tamaño del archivo lo delata

**Enunciado.** Un repositorio puede llevar **más de una licencia a la vez**, repartidas por
componente, y todo instrumento que reporte un único identificador SPDX (la API de GitHub, un badge,
cualquier `grep`) **es incapaz de expresarlo**. Antes de escribir la licencia de un repo en una
celda, comprobar **cuántos** archivos de licencia tiene y **cuánto pesan**.

**Procedimiento, en orden de coste creciente:**

1. `gh api search/repositories -f q="repo:OWNER/NAME"` → identificador de partida, **nunca la
   respuesta final** si el repo es una plataforma.
2. Listar archivos de licencia probando también los **nombres compuestos**: `LICENSE-EPL-2.0`,
   `LICENSE-AGPL-3.0`, `LICENSE-MIT`, `LICENSE-APACHE`. **Dos o más aciertos ⇒ licencia partida.**
3. Mirar el **tamaño**: ~1 KB = MIT/BSD; ~700 B = aviso corto de (L)GPL; 11.357 B = Apache-2.0;
   14.474 B = EPL-2.0; ~35 KB = GPL-3/AGPL-3; **> 50 KB = lista de materiales, no licencia.**
4. Si hay licencia partida, **leer la sección *License* del `README`**: es el único sitio donde se
   dice **qué componente lleva cuál**. Escribirlo por componente.
5. `grep -c affero` para separar AGPL-3.0 de GPL-3.0, y **buscar `LESSER` antes que
   `GNU GENERAL PUBLIC`** (el texto de LGPL contiene literalmente la cadena de GPL).

> ⚠️ **Defecto de numeración medido en este pase, y conviene arreglarlo antes de que crezca.**
> Contados los encabezados `## T<n>` de los ocho archivos: la serie llega a **T54** y **nueve
> identificadores están usados DOS VECES** para reglas distintas — **T31, T32, T33, T34, T35, T36,
> T46, T47 y T48**. Por ejemplo **T48** es a la vez *"el lado del activo de campo está vacío"* y
> *"un negativo nuevo no gana a un positivo verificado"*; **T47** es a la vez *"buscar la institución,
> no la cosa"* y *"la capa de medición concentra las licencias no-OSI"*.
>
> **Consecuencia inmediata: toda referencia cruzada a T31-T36 o T46-T48 en esta KB es ambigua hoy** — incluida la que aparece en las notas de rotación. Hasta reconciliar la serie, **citar
> siempre el número JUNTO AL ENUNCIADO abreviado**, nunca el número solo. Esta regla toma **T55**,
> el primer identificador libre, para no empeorar la colisión.
>
> *Tarea concreta y barata para un próximo pase:* renumerar los nueve duplicados por orden de
> aparición y dejar un índice de reglas al principio de `intel/trends.md`. Es mecánico y evita que la
> serie se vuelva inservible como sistema de referencia.

**Casos de referencia:** `OpenEMS/openems` (EPL-2.0 Edge+Backend / AGPL-3.0 UI),
`openremote/core` (AGPL-3.0 + 2.697 líneas de inventario de dependencias),
`vodikus/ha_tarifas_energia_brasil` (`NOASSERTION` que es GPL-3.0-or-later en 715 B).

**Coste de ignorarla, y es bidireccional —** la razón por la que esta regla es distinta de T46/T47:
resumir mal una licencia partida produce **o una capability borrada del catálogo** (`OpenEMS`
descartado como AGPL cuando su núcleo es EPL-2.0) **o un incumplimiento real** (la UI AGPL puesta en
un SaaS multi-tenant creyendo que todo el repo era EPL-2.0). Las demás trampas de licencia de esta
KB sólo producían falsos negativos; **ésta puede producir los dos, y el segundo llega con el cliente
dentro.**

---

## Pase 15 (2026-11-21) — la coordinación red–centro de datos se consolida como el frente de investigación, y el mercado publica su política de riesgo

### 1. El dato que ordena toda la conversación agéntica del sector

> **23% de los operadores de red de Asia Oriental usa IA en operación en tiempo real; 54% la usa en
> planificación del desarrollo de red.** La IEA atribuye la diferencia a **preocupaciones de
> fiabilidad**: el rechazo al tiempo real es **deliberado**, no un retraso de madurez.
> (IEA, *Energy and AI in East Asia*, abril 2026. ⚠️ Por snippet: `iea.blob.core.windows.net` **no
> resuelve** desde este entorno y el informe **sigue sin leerse byte a byte**.)

Es la **tercera confirmación independiente**, y la primera cuantificada, de la restricción de
arquitectura que esta KB impone desde sus primeras recetas:

| Canal | Pase | Qué dijo |
|-------|------|----------|
| Criterio propio de la KB | 1–13 | El agente es apoyo a la decisión; nunca controlador del lazo |
| **Regulador** (NERC, NA) | 14 | La IA en el sistema eléctrico debe ser apoyo a la decisión, no controlador autónomo |
| **Mercado** (IEA, Asia Oriental) + guía de práctica NA | **15** | **23% vs 54%**, por fiabilidad; y los agentes **sin credencial ni ruta de red** en la zona de control |

**Deja de ser una opinión de arquitectura y pasa a ser una descripción del mercado.** Para una
propuesta: el límite no se discute, se **cotiza** — y lo que se vende es la capa de planificación,
estudio y expediente, que es donde está el 54%.

### 2. El frente de investigación se desplazó a la coordinación red ↔ centro de datos

Nueve papers localizados en un solo barrido, todos de 2026, convergen en un problema que hace un año
no existía como categoría: **el centro de datos como recurso de red, no sólo como carga**.

> ⚠️ **Estado de verificación de estas nueve referencias: listadas por buscador, NO verificadas.**
> `arxiv.org` **está rechazado por la política de egreso de esta sesión** (403 del proxy, clase "host
> no permitido"), así que **ni un solo identificador de abajo pudo comprobarse** ni se leyó ningún
> resumen. Los títulos y los IDs vienen del listado del buscador. **Antes de citar cualquiera en
> material de cliente hay que resolverlo en un entorno con acceso a arXiv** — es el open item 15-R3.
> Se registran porque la *convergencia temática* de nueve resultados independientes es señal útil
> aunque cada identificador esté sin confirmar; no se registran como bibliografía.

| Referencia | Qué aporta |
|------------|------------|
| [arXiv 2607.28822](https://arxiv.org/pdf/2607.28822) | *Agentic AI for Power Systems*: estrategias para **identificar y cerrar brechas de capacidad** — el marco de madurez que faltaba |
| [arXiv 2609.40272](https://arxiv.org/pdf/2609.40272) | Agentes **basados en skills** para estudios de sistemas de potencia |
| [arXiv 2610.05502](https://arxiv.org/pdf/2610.05502) | Liberar capacidad de **interconexión** mediante flexibilidad **coordinada** red + centro de datos |
| [arXiv 2609.38020](https://arxiv.org/pdf/2609.38020) | Flexibilidad de demanda por **desplazamiento temporal de cargas batch** |
| [arXiv 2611.00462](https://arxiv.org/pdf/2611.00462) | **Localización y profundidad de recorte** como límites reales del margen de red disponible (nov-2026) |
| [arXiv 2609.03030](https://arxiv.org/pdf/2609.03030) | Capacidad de alojamiento con **voltage ride-through** del centro de datos |
| [arXiv 2610.09060](https://arxiv.org/pdf/2610.09060) | Revisión de desafíos de potencia y soluciones coordinadas |
| [arXiv 2609.11649](https://arxiv.org/pdf/2609.11649) | *From Grid to Chip*: arquitectura de potencia, estabilidad y flexibilidad |
| [arXiv 2606.09617](https://arxiv.org/pdf/2606.09617) | Compromisos para la transición energética **europea** y el net-zero |

**Lectura comercial:** la investigación ya trata la flexibilidad del centro de datos como
**producto**, y ENTSO-E (8-may-2026) publicó **quién puede venderlo**: los **hiperescala** están en
posición de prestar flexibilidad, los de **colocation** están **limitados por el control del
inquilino**. Ese límite es contractual y de software de coordinación, **no físico** — es un segmento
desatendido con causa nombrada.

### 3. Trampas de licencia: dos clases nuevas, y las dos nacen de leer mal un archivo que sí estaba

> **T56 — el incipit de MIT no identifica una licencia.** `Zara-Toorox/Solar-Forecast-ML` (**318 ★**)
> titula `PROPRIETARY AND NON-COMMERCIAL LICENSE` y **a continuación reproduce palabra por palabra**
> la frase de concesión de MIT. Un detector que busque esa frase lo marca MIT. Discriminadores de
> coste cero, en orden: **(1) primera línea no vacía; (2) tamaño** — MIT real mide ~1,05–1,09 kB, el
> impostor medía **2.646 B**.
>
> **T57 — cláusula de prohibición de entrenamiento de IA.** El mismo archivo prohíbe usar el código
> para **entrenar o afinar LLM** o sistemas de generación de código sin permiso escrito. Afecta al
> **uso interno de un estudio de IA**, no sólo a la redistribución, y **ningún campo SPDX la
> expresa**. Clase nueva, y previsiblemente creciente.
>
> **T59 — el EUPL enumera las licencias con las que es compatible.** `HVDC-Wise_lib` fue clasificado
> **LGPL** porque la cláusula de compatibilidad del EUPL nombra GPL, LGPL, AGPL y MPL. Es la misma
> familia que el defecto LGPL/GPL de la KB de automotive, pero el EUPL nombra **cinco o más**
> licencias ajenas.

**Y la quinta clase no-OSI de la capa de medición:** **Business Source License 1.1**
(`u9n/dlms-cosem`, 124 ★), detectada **sólo** por T46 (leer el manifiesto primero). Es la más
peligrosa de las cinco porque **se confunde con open source** y porque su conversión diferida hace
que "¿puedo usarlo?" tenga **respuestas distintas hoy y en cuatro años**. Las otras cuatro, del pase
13: fair-source con tope de usuarios, PolyForm no comercial, revocable, permisiva-bespoke no-OSI.

### 4. Lo que este pase aprende sobre su propio método

> **T58 — un inventario no es una cobertura.** 465 direcciones ya registradas no impidieron que **18
> consultas cortas** devolvieran **76 repos genuinamente nuevos**. El tamaño del inventario mide
> **esfuerzo acumulado**, no fracción del dominio cubierta. Y la proporción de nuevos **subió con el
> lote** (17 → 25 → 34) al pasar de términos descriptivos a **nombres de protocolo y de ontología**:
> **el vocabulario de la consulta pesa más que su número.** Toda KB de esta flota que informe un
> "techo de descubrimiento" debe re-sondearlo con **una palabra sobre un nombre propio** antes de
> creérselo.

**Instrumento:** `iea.blob.core.windows.net` se añade a los hosts primarios que **no resuelven**
desde este entorno. Y `gh api repos/<owner>/<repo>` **está denegado por el alcance de la sesión**
mientras `search/repositories` y `raw.githubusercontent.com` funcionan: **la rama por defecto no se
puede consultar**, hay que iterar `main`/`master`/`develop` a ciegas, y un `NO ARTEFACT` obtenido
por esa vía es **un fallo de permiso disfrazado de hallazgo**.

## Pase 16 (2026-11-24) — la restricción de arquitectura pasa de tesis a norma escrita y a producto embarcado

Este pase mueve la tendencia central de esta KB de «lo sostenemos nosotros y lo confirman terceros» a
**«está escrito en un borrador de norma de EE. UU. y está embarcado en el producto de un operador»**.

### T66 — La arquitectura «el agente propone, una compuerta determinista valida» dejó de ser una propuesta de esta KB

Dos confirmaciones nuevas, de naturalezas distintas, en un mismo pase:

**1. Embarcada en producto, por un operador de sistema (LATAM).**
[`ONSBR/TIAGO-Dados-Abertos`](https://github.com/ONSBR/TIAGO-Dados-Abertos) (Apache-2.0) implementa
exactamente la **receta 49** de esta KB con otro estándar: capa semántica **ODCS** en YAML que
declara schema, unidades y **aditividad por columna**; el servidor rutea, valida y ejecuta; el modelo
del cliente escribe el SQL; **ningún LLM corre en el servidor**; y cuando no puede probar un dato,
**declara desconocido en vez de deducir**. Séptima confirmación independiente de la restricción, y la
primera que está en un producto y no en un análisis.

**2. Escrita en un borrador de norma federal (NA).** El **NIST** está desarrollando un
**Trustworthy AI in Critical Infrastructure Profile** del AI RMF, y las necesidades que la cobertura
le atribuye son, literalmente, la restricción de esta KB: **comportamiento determinista,
explicabilidad, degradación elegante (*graceful degradation*) y operación a prueba de fallos
(*fail-safe*)**. NIST abrió una *community of interest* para comentarios. Es la primera vez que esta
KB puede citar un **organismo de normalización** y no un analista.
⚠️ **Estado del borrador no verificado**: la cobertura es secundaria (`industrialcyber.co`), no se
localizó texto publicado, y **ninguna fuente lo vincula a la Genesis Mission**. Ítem abierto 16-R1.

Cadena completa de confirmaciones de esta restricción, por orden y naturaleza — criterio propio
(pase 1) → NERC (pase 14) → mercado/IEA con número, 23 % vs 54 % (pase 15) → **NIST, borrador de
norma (pase 16)** → **ONS, producto embarcado (pase 16)** → PSR, consenso técnico regional (pase 16).
**La conclusión comercial no cambia, se endurece: no se vende control autónomo. Se vende la
compuerta.**

### T67 — Dos fuentes de distinta fecha dieron el estado legal opuesto del mismo reglamento, dentro de un solo pase

El caso más instructivo de método de este pase, y toca **el error más repetido de esta KB** (las
fechas del AI Act):

- Una fuente de bufete fechada **mayo de 2026** afirmaba que el acuerdo del **Digital Omnibus** sobre
  IA *«todavía requiere adopción formal, y hasta su publicación en el Diario Oficial siguen vigentes
  los plazos originales»*.
- Fuentes de **noviembre de 2026** establecen que **ya es derecho vigente**: **Reglamento (UE)
  2026/1744**, aprobado por el Parlamento el **16-jun-2026** y por el Consejo el **29-jun-2026**,
  publicado en el DOUE el **24-jul-2026** y en vigor desde el **27-jul-2026**.

Las dos eran correctas **en su fecha**. Una búsqueda que mezcla cosechas devuelve la respuesta
obsoleta con la misma confianza que la vigente.

> **REGLA: toda afirmación regulatoria de esta KB lleva la fecha de su fuente, y ante conflicto gana
> la más reciente verificada — no la más autorizada.** Un bufete de mayo no es menos fiable que un
> blog de noviembre: está desactualizado, que es otra cosa. Corolario para el AI Act, que esta KB ha
> escrito mal más veces que ninguna otra cosa: **2024/1689 es el AI Act; 2026/1744 es el Digital
> Omnibus que mueve sus fechas, y ya está en vigor.**

### T68 — El plazo que importa para IA energética operativa en la UE se movió 16 meses

Consecuencia comercial directa de lo anterior, y es el dato EMEA más vendible del pase:

| Obligación | Fecha anterior | Fecha vigente |
|------------|----------------|---------------|
| Alto riesgo **Anexo III** autónomo (incluye infraestructura crítica: electricidad, gas, calor, agua) | 2-ago-2026 | **2-dic-2027** |
| Alto riesgo **Anexo I** (IA embarcada en producto regulado) | — | **2-ago-2028** |
| **Artículo 50**, transparencia | 2-ago-2026 | **NO se aplazó** — vigente desde el 2-ago-2026 |
| Período de gracia de marcado de agua (sistemas ya en mercado) | — | 2-dic-2026 |

El aplazamiento cubre el **Capítulo III, secciones 1-3**, salvo el artículo 6(5).

**Lectura para un *engagement* EMEA:** la IA que gestiona u opera suministro eléctrico cae en el
Anexo III, así que **el expediente de alto riesgo vence el 2-dic-2027, no en agosto de 2026**. Hay
dieciséis meses más de los que esta KB tenía anotados. Pero **la transparencia del artículo 50 ya
rige**: si el sistema interactúa con personas o genera contenido, esa obligación es de hoy. Vender
«tiene tiempo» en bloque es un error; lo correcto es **«tiene tiempo para el expediente de alto
riesgo, no para la transparencia»**.

### T69 — La UE publicó la arquitectura de política de IA en energía, y una sola pieza es vinculante

**Strategic Roadmap for Digitalisation and AI in the Energy Sector**, **COM(2026) 501**, lanzada el
**3-jun-2026**. Tres pilares —*Energy for AI*, *Digitalisation and AI for the energy system*, *Data
for AI and the energy system*— y **siete acciones faro**. Inversión en I+i referida ~**265 M€**, más
~**75 M€** de Horizon Europe para IA en energía 2026-2027.

**Es una comunicación de política, NO legislación vinculante.** Lo vinculante va por separado y ya se
movió: el **21-sep-2026**, dentro del *Data Centre Energy Efficiency Package*, la Comisión propuso un
**reglamento delegado** que establece un **esquema común de calificación de centros de datos** con
potencia TI instalada **≥ 500 kW**, y abrió consulta sobre **estándares mínimos de rendimiento**. El
esquema califica eficiencia energética, eficiencia hídrica, uso de renovables, **reutilización de
calor residual y flexibilidad**.

Dos piezas más de las acciones faro, relevantes para esta KB:
- **Acuerdo tripartito modelo** para integrar centros de datos en la red — es decir, la UE reconoce
  que la integración es un problema **contractual y de coordinación**, lo mismo que ENTSO-E dijo del
  *colocation* en el pase 15 (receta 50).
- **AI.grids**: marco piloto para **modelos fundacionales de IA paneuropeos para gestión y
  planificación de red**. Conecta directamente con la capa de *grid foundation models* que esta KB
  inventaría (`gridfm`, `PowerFM`): **hay dinero público europeo detrás de esa capa**.

⚠️ **Procedencia, declarada.** `energy.ec.europa.eu`, `data.consilium.europa.eu` y `www.twobirds.com`
**no resuelven DNS desde el egress de esta sesión** (`ENOTFOUND`), de modo que **no se leyó el texto
primario**. Lo anterior está corroborado por **seis fuentes secundarias independientes** (Legal500,
Eversheds Sutherland, EUREC, Eurelectric, Conventus Law, FSR-EUI) que coinciden en fecha, número de
documento, pilares y umbral de 500 kW. Se registra como **secundario convergente**, no como
bibliografía primaria. Ítem abierto 16-R2.

### T70 — APAC pasa de un instrumento vinculante a dos, y uno nombra al sector energético

El pase 15 cerró el hueco regulatorio de APAC con un solo instrumento (Corea). Ahora hay dos:

- **Corea — AI Framework Act / AI Basic Act**, en vigor **22-ene-2026**. Novedad de este pase:
  **cubre a desarrolladores y a implementadores (*deployers*)**, y los sectores que enumera incluyen
  **energía**, agua potable, salud y nuclear. **Energía está nombrada en el texto.**
- **Vietnam — primera ley de IA, en vigor 1-mar-2026**, de enfoque basado en riesgo, con **decreto de
  implementación del 30-abr-2026**. Vietnam además aprobó la **Resolución 253/2025/QH15** con
  mecanismos especiales para el desarrollo energético nacional 2026-2030.

> **Matiz que hay que mantener, porque es el que se vende.** Sigue sin existir una norma de IA
> **específica del sector** energético en Japón o Corea: lo que existe es **ley transversal de IA que
> nombra la energía como sector cubierto**. No es lo mismo y la diferencia es facturable: la
> obligación llega por la vía horizontal, de modo que el expediente se construye contra la ley de IA
> del país, no contra el regulador eléctrico.

Capa blanda regional, nueva: **APEC AI Initiative (2026-2030)**, adoptada en la Cumbre de Líderes de
**Gyeongju (2025)**; los ministros de Energía reunidos en **Pekín** bajo presidencia china de 2026
respaldaron recomendaciones de cooperación IA-energía con **tres hojas de ruta de consenso hasta
2030** y encargaron al **Energy Working Group** crear un grupo específico de IA y energía. Metas
reafirmadas: **duplicar la cuota de renovables respecto de 2010 para 2030** y **-45 % de intensidad
energética respecto de 2005 para 2035**. En abril de 2026 el foro **EGNRET** reunió a siete economías
APEC con APERC, IEA e IRENA sobre IA en pronóstico, optimización de red y energía inteligente.
⚠️ El texto completo de las recomendaciones AI-energía **no se localizó**; fecha de la reunión de
Pekín y contenido de las hojas de ruta **sin confirmar**. Ítem abierto 16-R3.

### T71 — Fuentes que este pase descarta explícitamente (un negativo es información)

- ⛔ **`micro-ark.com`**: afirma que la FERC exige pistas de auditoría de IA *«100 % transparentes»*.
  **No verificable contra fuente regulatoria primaria** y contradice el hecho, sostenido por el resto
  de las fuentes, de que **la FERC no ha emitido guía sobre IA operativa de utility**. **No citar.**
- ⛔ **`nivelics.com`** (adopción empresarial LATAM): el texto publicado contiene **marcadores
  `[VERIFY]` sin rellenar** donde deberían ir sus estadísticas. **No citar sus cifras.**
- ⚠️ **Dispersión de tamaño de mercado, otra vez**: un comunicado sitúa el mercado de IA en energía en
  **22,82 B USD en 2025** y Coherent Market Insights en **6,04 B USD en 2026**. **3,8× de dispersión
  entre cifras del mismo fenómeno en años contiguos**, consistente con las mediciones de los pases
  4, 5, 7 y 9. La dispersión sigue siendo el dato; no se adopta ninguna de las dos.
- ⚠️ Claim sin verificar: una consultora afirma que las utilities polacas están **12-18 meses por
  detrás** de sus pares de Europa occidental en madurez de IA. Atribuible, no adoptable.

### T72 — Un slug recordado no es un slug verificado: este pase fabricó un nombre de organización

**Autocorrección, registrada porque el detector la cazó y porque el modo de fallo es nuevo.**

Al escribir la receta 56 se citó la cadena de distribución LATAM de la receta 48 como
`pablodiegoss/bdgd-tools` y `pablodiegoss/bdgd2opendss`. **Esa organización no existe.** Los repos
son reales y correctos, y **esta KB ya los tenía bien escritos** desde el pase que los incorporó:
[`eniocc/bdgd-tools`](https://github.com/eniocc/bdgd-tools) (**MIT**, 10 ★) y
[`PauloRadatz/bdgd2opendss`](https://github.com/PauloRadatz/bdgd2opendss) (**MIT**, 20 ★).

El nombre del propietario **se recordó, no se consultó**. El repo correcto estaba a un `grep` de
distancia en este mismo repositorio. No fue un dato obsoleto ni una fuente mala: fue una
**confabulación de un identificador** en una cita de segunda mano, y las dos URLs resultantes
devolvían 404.

> **REGLA: el nombre del propietario de un repo se copia del registro o de la API, nunca de la
> memoria — incluso cuando el repo ya está en esta KB, y sobre todo entonces.** El nombre del
> artefacto (`bdgd2opendss`) se recuerda bien porque es descriptivo; **el del propietario es
> arbitrario y es exactamente lo que se inventa sin notarlo.** Al citar una pieza de un pase
> anterior: `grep` en la KB antes de escribir, y `git ls-remote` después.

**Lo que funcionó, y por eso se deja escrito como instrumento.** La comprobación de liveness de este
pase no se hizo sobre la lista de repos *descubiertos* —esos estaban todos verificados— sino sobre
**todas las URLs del `git diff`**, incluidas las de relleno y las citadas de pases anteriores:

```
git diff -U0 | grep '^+' | grep -ohE 'github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+' \
  | sed 's#github\.com/##' | sort -u | while read r; do \
      git ls-remote --exit-code -h "https://github.com/$r" >/dev/null 2>&1 || echo "DEAD: $r"; done
```

**35 URLs nuevas, 33 vivas, 2 muertas — y las 2 muertas eran las únicas no descubiertas en este
pase.** Verificar sólo los hallazgos deja pasar precisamente las citas de memoria, que son las que
fallan. **El diff es el alcance correcto de la verificación, no la lista de hallazgos.**

## Pase 17 (2026-11-24) — `NOASSERTION` deja de ser sinónimo de falso negativo, y el sesgo del instrumento baja un nivel: del idioma al lenguaje de programación

### La tendencia de método: esta KB estaba a punto de institucionalizar un error

Tras seis falsos negativos documentados de `NOASSERTION` (T46, T55, T56, T61, T64), la regla que
esta KB venía acumulando —casi explícita— era *«`NOASSERTION` suele ser una licencia permisiva mal
detectada; leer y recuperar»*. Este pase leyó **trece licencias institucionales byte a byte** y el
resultado obliga a corregir la regla antes de que se convierta en doctrina:

| Resultado | Nº | Casos |
|-----------|----|-------|
| Permisiva mal detectada (**falso negativo**) | 11 | `csiro/ensys-*` (BSD-3 con título en ortografía británica), `NatLabRockies/PRAS` (MIT con descargo extendido), `csiro-energy-systems/PowerModelsACDCsecurityconstrained.jl` (acuerdo CSIRO permisivo), `lanl-ansi/{PowerModels,GasModels,MathOptAI}.jl` (permisivas con *riders* soportables), `lanl-ansi/Juniper.jl` (**MIT a secas, sin *riders***), `Sienna-Platform/PowerSystemsInvestments.jl`, `opennem/opennem-fe` y `opennem/openelectricity-typescript` |
| Obligación real que el emparejador **no podía** expresar (**verdadero positivo**) | 2 | `lanl-ansi/{PowerModelsDistribution,InfrastructureModels}.jl` — **indemnidad al Gobierno de EE. UU.** |

> **T75 — `NOASSERTION` significa «el emparejador no pudo decidir», y en una fracción material de
> los casos el que no puede decidir tiene razón.** La asimetría de coste cambia de signo respecto de
> T48: un falso negativo **borra una capacidad** (y nadie vuelve a buscar), pero un falso *positivo*
> aquí **mete una obligación contractual en un *engagement*** sin que nadie la vea. Por eso la
> lectura ya no puede detenerse en la primera línea: la clase ortográfica se resuelve con **la
> primera línea**, pero la indemnidad de `InfrastructureModels.jl` está **en el último párrafo**.

> **T76 — EL RIESGO DE LICENCIA PUEDE SER TRANSITIVO E INVISIBLE EN EL REPO CITADO.**
> `InfrastructureModels.jl` es la dependencia común de `PowerModels.jl`, `GasModels.jl` y
> `WaterModels.jl`. Revisar `PowerModels.jl` (sin indemnidad), aprobarlo y arrastrar la indemnidad
> por transitividad es el modo de fallo por defecto. **La revisión de licencia corre sobre el árbol
> de dependencias.** Primer caso de esta KB en que el riesgo no está donde se mira.

### La tendencia de instrumento: el sesgo bajó del idioma natural al lenguaje de programación

El pase 16 estableció que el «cero agéntico de LATAM» era del **idioma** (es/pt). Este pase
encuentra el mismo mecanismo un nivel más abajo y con un hueco mayor: **de 524 direcciones
inventariadas, 7 eran paquetes `.jl`**, y las organizaciones `lanl-ansi` (93 repos), `NLR-Sienna`
(32) y `csiro`+`csiro-energy-systems` (75) estaban al **0 %**. El sector hace su optimización seria
en **Julia/JuMP** y esta KB la tenía casi toda en Python, porque las consultas eran de **tema y de
protocolo** (`topic:power-systems`, `opendss`, `cim cgmes`) y ésas devuelven el ecosistema Python.

**La generalización, para cualquier KB de esta flota:** un inventario hereda el **vocabulario** con
que se construyó, y ese vocabulario tiene al menos tres ejes de sesgo medidos ya —**idioma natural**
(pase 16), **lenguaje de programación** (este pase) y **tipo de institución** (pases 8, 16 y 17)—.
Declarar saturación en uno de los ejes **no dice nada** de los otros dos.

### Correlación nueva: la licencia correlaciona con el tipo de institución

Medición en Australia, donde esta KB tiene ahora tres capas de origen distinto:

| Capa | Origen institucional | Licencia dominante |
|------|----------------------|--------------------|
| Modelado de mercado | universidad (`UNSW-CEEM`), proyecto ISP (`Open-ISP`) | **GPL-3.0** |
| Modelos de adecuación y despacho | **agencia científica nacional** (`csiro`) | **BSD-3-Clause** |
| Datos operativos de mercado | proyecto/plataforma cívica (`opennem`) | **MIT** |
| Optimización de red (EE. UU.) | **laboratorio nacional** (`lanl-ansi`) | BSD-3 **+ *riders* federales** |

Esto da una heurística de prospección utilizable: **si hace falta una pieza permisiva, buscar
primero la agencia nacional o la plataforma cívica; si la pieza viene de una universidad, esperar
copyleft; si viene de un laboratorio nacional de EE. UU., esperar *riders* contractuales.**

### Regulación: el estado legal de una norma y su fecha de acuerdo político son dos hechos distintos

Cierre parcial del **T67** del pase 16, que registró dos fuentes dando el estado legal opuesto del
mismo reglamento. Una fuente jurídica de este pase (**Baker Botts**, *AI Regulatory Update for
Energy: New Timelines in the EU, New Standards in the U.S.*, mayo de 2026) da el mecanismo:

- hubo **acuerdo político** sobre el *Digital Omnibus* en IA el **7 de mayo de 2026**;
- ese acuerdo mueve el plazo de los sistemas de alto riesgo del **Anexo III** —que captura la mayor
  parte de la IA operativa de energía e infraestructura crítica— de **2-ago-2026** a **2-dic-2027**;
- y, literalmente, **hasta su adopción y publicación en el Diario Oficial los plazos originales
  siguen en vigor**.

> **T77 — LAS DOS FUENTES CONTRADICTORIAS DEL PASE 16 ERAN AMBAS CORRECTAS, SOBRE HECHOS DISTINTOS.**
> «El plazo se movió a dic-2027» (acuerdo político) y «el plazo sigue siendo ago-2026» (derecho
> vigente) son compatibles. Para material de cliente esta KB debe dar **siempre los dos** con su
> naturaleza marcada, porque un cliente que planifique sobre la fecha de 2027 mientras la de 2026
> sigue vigente **planifica sobre una norma que todavía no existe**. Es la forma precisa del error
> más repetido de esta KB (las fechas del AI Act), y por fin con su mecanismo.
> ⚠️ Procedencia: `www.bakerbotts.com` **no resuelve DNS desde el egress de esta sesión**, de modo
> que esto es **de *snippet* de buscador**, no lectura del texto. Secundario de calidad jurídica,
> no bibliografía primaria.

### Estado de los open items heredados

| Ítem | Estado tras este pase |
|------|----------------------|
| **16-R1** — borrador del **NIST** *Trustworthy AI in Critical Infrastructure Profile* | **Parcialmente cerrado: segunda fuente independiente.** Dos fuentes jurídicas distintas (Baker Botts; NewGen) lo describen ahora, una de ellas esperando que se convierta en **estándar de facto** de la operación energética de EE. UU., y **nombran energía** como foco. Sigue **sin texto primario leído** |
| **16-R2** — *Strategic Roadmap for Digitalisation and AI in the Energy Sector* de la Comisión | **Sigue abierto, y ahora con el documento primario localizado y sin poder leerse**: `data.consilium.europa.eu/doc/document/ST-10101-2026-INIT/en/pdf` (Consejo de la UE, **4-jun-2026**). El host **no resuelve DNS** desde este entorno. Fecha de publicación de la hoja de ruta corroborada como **3-jun-2026**, tres pilares y **siete acciones emblemáticas** |
| **16-R3** — recomendaciones **APEC** IA-energía | **Mejorado, no cerrado.** El documento primario queda **identificado con título exacto**: *APEC Policy Recommendations on the Mutual Enhancement Between AI and Energy in the Asia-Pacific (2026–2030)*, de la **APEC Energy Ministerial Meeting de 2026**, y se confirma su carácter **voluntario**. `www.apec.org` **no resuelve DNS** desde este entorno |
| **15-R3** — referencias de arXiv | **Sigue abierto.** `arxiv.org` sigue rechazado por el proxy de egress |
| **15-R1** — NERC primario | **Sigue abierto.** Nueva fuente secundaria aporta una fecha accionable: estándares de **carga computacional** de la NERC con vencimiento en **diciembre de 2026** |

⛔ **Fuentes descartadas, reconfirmadas de forma independiente (T71 funciona).** Los dos dominios
que el pase 16 puso en la lista negra **volvieron a aparecer** en los barridos mandatados de este
pase, cada uno con el mismo defecto: `micro-ark.com` (afirmaciones sobre cumplimiento NERC CIP de IA
no verificables contra fuente regulatoria primaria) y `nivelics.com` (marcadores `[VERIFY]` sin
rellenar donde deberían ir sus estadísticas de adopción en LATAM). **Siguen sin citarse.** Que
reaparezcan en primera página confirma que la lista negra hay que mantenerla, no que el barrido
falle.

## T78 — Cuando el artefacto que se despliega es un modelo entrenado, la licencia que obliga está en el README y cubre los **pesos**, no el código

Hallazgo del pase 18 (2026-11-24), y **invalida parcialmente el método de licencias de esta KB para
toda una clase de artefacto**. Los cuatro modelos de IA meteorológica más conocidos pasan el
procedimiento afinado en diecisiete pases (T46 manifiesto-primero, T56 primera línea, T55/T77
tamaño canónico, T24 `NOASSERTION` en los dos sentidos) y **el procedimiento da la respuesta
equivocada**, porque responde sobre el código y lo que se despliega son los pesos.

| Modelo | Licencia del código (byte-read) | Licencia de los **pesos** | Dónde está escrita |
|--------|----------------------------------|---------------------------|--------------------|
| `google-deepmind/graphcast` | **Apache-2.0** (11.357 B) | **CC BY 4.0** | `README.md` 168–180 |
| `neuralgcm/neuralgcm` | **Apache-2.0** (11.357 B) | ⚠️ **CC BY-SA 4.0** | `README.md` línea 12 |
| `198808xc/Pangu-Weather` | **no hay fichero de licencia** | 🚫 **CC BY-NC-SA 4.0** | `README.md` 143–145 |
| `microsoft/aurora` | **MIT** (1.110 B) | **no declarada en el repo** | — |

**Por qué es una clase nueva y no una variante.** Los modos de fallo previos de esta KB eran el
fichero que *miente* (`sovity/edc-ce`: nombra Apache-2.0 y concede Elastic License), el que *empieza
con la frase de MIT* y es propietario (T56) y el que *enumera licencias ajenas* (EUPL, T59). Aquí el
fichero **no miente: es correcto y es irrelevante**. GitHub reporta `Apache-2.0` para `graphcast` y
es verdad —para el código. **Ningún campo SPDX existe para la licencia de un conjunto de pesos**, así
que ningún escáner SCA ve el *ShareAlike* de NeuralGCM ni la prohibición comercial de Pangu.

**Procedimiento añadido, obligatorio para todo repo que publique pesos:** leer la sección `## License`
del README **completa**, y clasificar por separado *código* y *pesos*. Las cuatro respuestas posibles
observadas: permisiva (CC BY), **copyleft sobre derivados de pesos** (CC BY-SA → afinar para un
cliente arrastra obligación), **no comercial** (exclusión dura) y **no declarada** (no se puede
afirmar nada). ⚠️ Aviso adicional: **CC BY y CC BY-SA no son licencias de software**: no conceden
patentes ni traen la cláusula de marcas de Apache-2.0.

## T79 — T56 detecta impostores y produce falsas alarmas sobre preámbulos corporativos; T46 es el desempate

`NVIDIA/physicsnemo` (3.475 ★) tiene un `LICENSE.txt` de **11.438 B** —dentro del rango canónico
Apache-2.0 (10.141–11.559 B)— cuya **primera línea no blanca** es `Copyright (c) 2023 - 2026 NVIDIA
CORPORATION & AFFILIATES. All rights reserved.`, no `Apache License`. Por T56 un detector lo marca
como sospechoso; es Apache-2.0 legítimo con preámbulo corporativo encima, confirmado por el
manifiesto (`license = "Apache-2.0"`, `license-files = ["LICENSE.txt", "THIRD_PARTY_NOTICES.md"]`).

**El orden correcto de los tres discriminadores queda fijado así:**

1. **Manifiesto** (T46): una expresión SPDX en `pyproject.toml` / `Cargo.toml` / `package.json` /
   `Project.toml` gana a todo lo demás.
2. **Tamaño** contra la longitud canónica de la licencia nombrada (T77): es el discriminador que
   resiste preámbulos, porque un preámbulo de 300 B no saca al fichero del rango.
3. **Primera línea** (T56): último, y **sólo como alarma a investigar**, nunca como veredicto.

Mirror case ya conocido en automotive (`aasx-package-explorer`, 75.733 B Apache-2.0 por agregación de
avisos de terceros). Corolario: **fichero corto que nombra Apache/GPL/LGPL/AGPL/MPL/EPL = puntero,
hay que leerlo como prosa; fichero largo = leer la cabecera y confiar en el tamaño.**

## T80 — Una licencia permisiva y una declaración de no-aptitud del fabricante son dos datos distintos, y el segundo decide

`microsoft/aurora` es **MIT**, verificado byte a byte. Y su propio README dice: *«This code has not
been developed nor tested for non-academic purposes and hence should only be used as such completely
at your own risk»*, *«Aurora is a research forecasting model and should not be treated as an
operational weather service»*, y nombra como riesgo primario *«downstream use in consequential
decision-making without domain validation (e.g., emergency response, **critical infrastructure
operations**, safety-of-life planning)»*.

**Operación de infraestructura crítica es, textualmente, la red eléctrica.** Esto **no es un término
de licencia** y no se puede tratar como tal: MIT concede el derecho. Es una **declaración del autor
de que el artefacto no es apto para el uso exacto que esta KB propondría**, y en una conversación
con una utility regulada el documento del fabricante pesa más que el fichero de licencia. La
clasificación honesta es *benchmark / investigación*, no componente de producto.

Esto cierra el círculo con las dieciséis confirmaciones externas que esta KB ya tenía de que el
sector **no compra control autónomo** (NERC, IEA, NIST, ONS, PSR): ahora hay un caso en el que **el
propio fabricante del modelo lo escribe primero**.

## T81 — `TOTAL=0` en la búsqueda de GitHub no es evidencia de ausencia para un repo concreto y conocido

Medido en el pase 18. `google-deepmind/graphcast`:

- `graphcast` → 205 resultados, **no está**.
- `graphcast in:name stars:>100` → **0**.
- `graphcast org:google-deepmind` → **0**.
- `org:google-deepmind` sin término → **422 repos**. La organización **sí** es buscable.
- `git ls-remote --symref` → `refs/heads/main`. `raw.githubusercontent.com` sirve su `LICENSE`
  (11.357 B) y su `README.md`. **El repo está vivo.**

**Los dos instrumentos no se sustituyen: la API de búsqueda mide el índice, `git ls-remote` mide el
repo.** Regla operativa: un cero de búsqueda sobre un **nombre específico ya conocido** se
contrasta siempre con `ls-remote` antes de escribirlo como gap. Un cero de búsqueda sobre una
**categoría** sigue siendo evidencia válida (con la corrección de consultas cortas, T27).

Consecuencia de publicación: de `graphcast` esta KB publica **licencia y liveness** (medidas) y
**no publica estrellas** (no medibles en esta sesión). Un dato que no se puede medir se declara no
medido, no se estima.

## T82 — Existe una señal de aptitud para producción **declarada por el productor** y legible por máquina, y es ortogonal a las estrellas

[ecmwf/codex](https://github.com/ecmwf/codex) (Apache-2.0, **12 ★**) define una taxonomía de madurez
de cinco niveles que **todo repo de ECMWF debe exhibir como *badge* al principio de su README**:
`graduated` (*«ready for operations»*) · `incubating` (*«strongly advised to use a released tag in
your system configuration»*) · `emerging` (*«not yet feature-complete and not stable»*) · `sandbox`
(*«experimental, proof-of-concept»*) · `archived` (*«should not be used for any active development or
operational purposes»*).

Es extraíble con un `grep`:
`grep -oE 'Project%20Maturity/[a-z]+_badge\.svg' README.md`.

**Matriz medida sobre los 17 repos de ECMWF del pase 18:** `graduated` 5 (`earthkit-data`,
`earthkit-meteo`, `earthkit-plots`, `earthkit-hydro`, `eccodes`) · `incubating` 5 (**toda** la
familia `anemoi`) · `emerging` 2 (`earthkit-regrid`, `earthkit-workflows`) · sin *badge* 5
(anteriores al convenio).

**Dos conclusiones, y la segunda es la que vale dinero:**

1. **El plano de datos de ECMWF está listo para operación y el plano de modelo hay que fijarlo a un
   *tag*** —dicho por quien lo escribe, no inferido. Es una decisión de arquitectura regalada.
2. **Es el antídoto a T19 y T47.** Esta KB estableció que las estrellas de este sector **se compran**
   (T19) y que la tracción está **decorrelacionada de la usabilidad** (T47); un *badge* de madurez no
   mide cuánta gente mira el repo, mide **si el autor lo pondría en operación**. La prueba está en
   la propia matriz: `cfgrib` tiene 465 ★ y ningún *badge*; `earthkit-data` tiene 124 ★ y es
   `graduated`. **La señal correcta y la señal popular apuntan en direcciones opuestas.**

Acción para los próximos pases: **buscar la taxonomía equivalente en los demás productores
institucionales ya inventariados** (LF Energy, NREL/`natlabrockies`, EPRI, Eclipse, `onsbr`). Un
nivel de madurez publicado es una columna nueva en todas las tablas de esta KB, y hoy sólo ECMWF la
tiene rellena.

## T83 — El sesgo del inventario era de *forja*, no de vocabulario (pase 19, 2026-11-24)

Dieciocho pases midieron este sector con un instrumento que interrogaba **una sola forja**. La
medida: `grep -o "gitlab.com/..."` sobre 15.932 renglones y 618 direcciones devolvía **0**.

Al abrir la segunda forja aparecieron **9 proyectos verificados, 7 permisivos** (Apache-2.0 ×5,
BSD-3-Clause, MIT) y 2 LGPL, todos de autoría institucional EMEA —**DLR**, **DIW Berlin**,
**OFFIS**— y **4 con *push* en los nueve días previos**. Entre ellos `mosaik`, el par europeo de
`HELICS`, que esta KB incorporó en el pase 11 sin notar que le faltaba el otro.

**Por qué este sesgo es de una clase distinta y más tratable que el de T10/pase 16.** El sesgo de
vocabulario se mide sobre **palabras**, así que depende del idioma del que mide y del que escribe.
El sesgo de forja se mide sobre **URLs**: es una consulta de una línea, reproducible, y su resultado
no cambia si el inventario está en español o en inglés. **Cualquier KB de esta flota debe correr su
propio `grep -o "gitlab.com/"` antes de declarar un techo de descubrimiento**, porque un cero ahí no
es evidencia de ausencia de suministro sino de ausencia de sonda.

**Forjas confirmadas como pobladas en este sector**: `gitlab.com` (DLR, DIW, OFFIS, mosaik),
`sourceforge.net` (OpenREiD, UNSJ-CONICET Argentina), y PyPI como oráculo de metadatos
independiente de ambas. Alcanzables desde esta sesión las tres.

## T84 — Un veredicto `other` / `NOASSERTION` de una API no informa en ninguna de las dos direcciones

Es el **espejo exacto de T56**, y juntos cierran la regla. T56: un *incipit* permisivo puede ocultar
una licencia propietaria (`Solar-Forecast-ML`, titulada *«PROPRIETARY AND NON-COMMERCIAL»*,
reproduciendo la frase de concesión de MIT). T84: una licencia **permisiva** puede quedar oculta por
una disposición **conforme**.

| Proyecto | API GitLab | Realidad | Cómo se resolvió |
|----------|------------|----------|------------------|
| `dlr-ve/esy/amiris/amiris-py` | `other` | **Apache-2.0** | `LICENSES/Apache-2.0.txt` (10.212 B, disposición **REUSE**) + `pyproject.toml` r3 `# SPDX-License-Identifier: Apache-2.0` y r12 `license = "Apache-2.0"` + encabezado SPDX del `README.md` |
| `midas-mosaik/midas` | `other` | **LGPL-3.0-only** | `LICENSE` (7.648 B, *«GNU LESSER GENERAL PUBLIC LICENSE»*) + `pyproject.toml` `license = "LGPL-3.0-only"` |

Dos casos `other` en un mismo barrido: uno resuelve a permisivo, el otro a copyleft. **Resolver un
`other` por defecto —en cualquiera de los dos sentidos— acierta la mitad de las veces.**

**Orden de desempate para este sector, confirmado contra cuatro oráculos:** (1) `SPDX-License-Identifier`
en el manifiesto (`pyproject.toml`, `README`) — es legible por máquina y es lo que el autor declara;
(2) directorio `LICENSES/<SPDX>.txt`, convención **REUSE**, frecuente en código institucional
europeo y **la causa directa del falso negativo**, porque la API no indexa esa ruta; (3) lectura
cruda del fichero de licencia con su tamaño (T56); (4) clasificadores de PyPI. **Ninguno de los
cuatro es completo por sí solo**: `remix-framework` declara `License :: OSI Approved :: BSD License`
en PyPI, pero `fameio` y `amirispy` —Apache-2.0 verificado— traen el campo `license` **vacío** en
PyPI. Un escáner de un solo oráculo produce datos falsos con la confianza de un dato medido.

## T85 — Las estrellas no son transferibles entre forjas

`AMIRIS` tiene **21 estrellas** en `gitlab.com`. Es el modelo insignia de mercados eléctricos del
Centro Aeroespacial Alemán, en desarrollo desde **2008**, abierto desde 2021, con DOI en **JOSS** y
*push* el 2026-11-20. Un umbral de estrellas calibrado en GitHub —donde esta KB maneja repos de
6.000 ★— lo descartaría como abandonado.

La población de usuarios de cada forja es distinta, así que **la estrella no mide lo mismo a los dos
lados** y no admite comparación ni ranking cruzado. Criterios que **sí** transfieren:
`last_activity_at`, **autoría institucional**, DOI (JOSS / Zenodo), y la razón **forks/estrellas** —
`fame-io` tiene 7 forks y 5 estrellas, perfil de uso real, no de vitrina.

⚠️ **Consecuencia operativa:** en material comercial, de las piezas de GitLab se citan **la
institución y la fecha de actividad**, nunca la estrella. Citar «21 ★» junto a repos de GitHub de
cuatro cifras invita a la comparación equivocada y desprestigia una pieza sólida.

## T86 — La rama por defecto no es `main`, y contra GitLab deja de ser una adivinanza

De los 9 proyectos del plano de forja: `dev` ×5, `develop` ×1, `development` ×1, `main` ×2. La
iteración ciega `main`/`master`/`develop` que esta KB usa contra GitHub —obligada por el alcance de
sesión, que deniega `gh api repos/<owner>/<repo>`— **habría fallado con MIDAS** (`development`) y
habría registrado «sin artefacto de licencia» donde hay LGPL-3.0.

`GET /api/v4/projects/<path-urlencoded>?license=true` devuelve `license.key`, `default_branch`,
`star_count`, `forks_count` y `last_activity_at` **en una sola llamada**. Contra esta forja, el fallo
de permisos disfrazado de hallazgo que el pase 15 documentó **no puede ocurrir**.

## T87 — En un consorcio financiado por la UE la licencia es por entregable, no por organización

`AI4REALNET` —origen de **AINETUS**, en la cartera de LF Energy desde junio de 2026— tiene **16
repositorios y 5 con licencia utilizable** (MPL-2.0 ×4, MIT ×1). Los otros **11 no llevan fichero de
licencia** o declaran `NOASSERTION`, incluidos entregables nombrados (`risk-sensitive-inverse-rl`
D3.2, `network-distributed-q-learning` D2.4, `T3.3-3.4-HMI`).

**«Está en LF Energy» es una afirmación sobre la gobernanza del proyecto paraguas, no sobre la
licencia del repositorio que se va a importar.** La fracción permisiva de una organización de
consorcio se mide **repo por repo**, siempre, y la pertenencia a una fundación no la sustituye. Los
11 sin licencia son **registro de investigación citable**; no entran en un árbol de dependencias.

## T88 — Las auditorías de hueco también tienen sesgo de idioma, y es más peligroso que el de los hallazgos

**T10** estableció que los huecos de esta KB eran en parte huecos de vocabulario. El pase 16 lo
confirmó sobre hallazgos (*«el cero agéntico de LATAM era del idioma»*). Este pase lo descubre
**sobre el instrumento de auditoría**, y se lo aplicó a sí mismo.

La sonda inicial de huecos de este pase corrió en **inglés** contra una KB escrita en **español**:

| Sonda (inglés) | Veredicto inicial | Realidad |
|----------------|-------------------|----------|
| `district heating` | 0 → «hueco» | Cubierto: `DHNx` (MIT) y `idiap/pydhn` en `repos/foundations.md`, como **«redes de calor de distrito»** |
| `carbon accounting` | 0 → «hueco» | Cubierto como **«intensidad de carbono»** (3 ficheros) y «factor de emisión» |
| `subsurface` | 0 → «hueco» | Cubierto: sección entera de **upstream** de O&G, «subsuelo» y «yacimiento» |
| `battery-degradation` | 0 → «hueco» | `PyBaMM` y `liionpack` ya inventariados |

**Cuatro falsos huecos de cuatro sondas.** Y la KB era **más precisa que el buscador**: ya
clasificaba `idiap/pydhn` como *«bloqueado por licencia, no por calidad»*, matiz que el resultado de
búsqueda no traía.

**Por qué esto es peor que el sesgo de hallazgo.** Un hallazgo perdido por idioma es una omisión:
cuesta un pase encontrarlo. Un **hueco falso** se publica como novedad, se compila como entidad y
contradice contenido correcto que ya está en la KB — **degrada datos buenos**. Regla: **una sonda de
hueco se corre en el idioma en que la KB está escrita, o se corre sobre URLs** (T83), que no tienen
idioma. El único hueco de este pase que sobrevivió a su propia auditoría fue el de forja,
precisamente porque se midió sobre URLs.

## T89 — `NOASSERTION` fue falso **3 de 3** en este plano, y la causa tiene nombre: un preámbulo institucional sobre el texto canónico (pase 20, 2026-11-28)

Los tres repos que la API reportó como `NOASSERTION` sirven licencias permisivas reales:

| Repo | API | Lectura en bytes | Tamaño / sha256_12 |
|---|---|---|---|
| [odow/SDDP.jl](https://github.com/odow/SDDP.jl) (362★) | `NOASSERTION` | **MPL-2.0** | 15.682 B / `41a786ff701a` |
| [psrenergy/IARA.jl](https://github.com/psrenergy/IARA.jl) | `NOASSERTION` | **MPL-2.0** | 16.874 B / `fa0df820fdbb` |
| [JuliaStochOpt/StructDualDynProg.jl](https://github.com/JuliaStochOpt/StructDualDynProg.jl) | `NOASSERTION` | **MIT** | 1.176 B / `077575d87260` |

**El mecanismo es el mismo en los tres y es una sola línea de texto.** `SDDP.jl` empieza con
*«SDDP.jl is licensed under the Mozilla Public License, Version 2.0.»*; `IARA.jl` con
*«Copyright (c) 2024: PSR, CCEE …, and contributors»*; `StructDualDynProg.jl` con
*«The StructDualDynProg.jl package is licensed under the MIT "Expat" License:»* y además envuelve
el texto en una cita de Markdown (`> `). **Una frase de preámbulo encima del texto canónico basta
para que el detector no emita SPDX.** Es exactamente la forma que el pase de education nombró
sobre `IQSS/dataverse` (Apache-2.0 + preámbulo institucional → `NOASSERTION`), ahora reproducida
en **otra familia de licencias (MPL), otra industria y tres repos independientes**. Deja de ser
una anécdota de un repo: es un **modo de falla reproducible del detector**.

Y el contraste con el historial de la flota es el dato: `NOASSERTION` fue **80 % erróneo** en
retail p8, **50 %** en education p965 y **100 % (3/3)** acá. **La tasa no converge, así que no hay
un prior utilizable.** Se mantiene la procedimiento completo, en sus dos mitades: *nunca descartes
un repo `NOASSERTION` que necesitás, **nunca adoptes uno** sin leerlo en bytes.*

## T90 — La longitud de un archivo de licencia se descompone en **tres causas** medibles, y por eso una «puerta de longitud» de dos lados genera falsos rechazos (pase 20, 2026-11-28)

MPL-2.0 apareció en este pase en **tres longitudes distintas**, y las tres tienen explicación:

| Longitud | sha256_12 | Causa | Repos |
|---|---|---|---|
| 15.682 B | `41a786ff701a` | **Reflujo de Markdown** (`LICENSE.md`) | `odow/SDDP.jl` |
| **16.724 B** | `4b89d4518bd1` | **Canónico desnudo** | `psrenergy/PSRClassesInterface.jl`, `psrenergy/LightBenders.jl`, `OpenSimHub/OpenHPL` |
| 16.874 B | `fa0df820fdbb` | Canónico **+ preámbulo de titular** | `psrenergy/IARA.jl` |

El valor de 16.724 B con sha `4b89d4518bd1` se midió en **tres repos de dos estados
institucionales no relacionados** (PSR en Brasil, OpenSimHub en Noruega): es el MPL-2.0 canónico.
Nótese que `SDDP.jl` es **más corto** que el canónico **a pesar de tener una línea extra**: el
Markdown reflúe los saltos de línea. Es el mismo fenómeno que el pase 19 midió en GPL-3.0
(35.149 B en texto plano vs 34.904 B en Markdown), confirmado ahora en la familia MPL.

**Esto refina —no repite— el T89 del pase de education** (que observó Apache-2.0 en nueve
longitudes y concluyó «la longitud es una huella del *publicador*, no una prueba de la licencia»).
Acá se añade **la descomposición causal**: formato de archivo, texto canónico y preámbulo de
titular. *(Nota de numeración: el T89 de education es una cita cruzada entre KBs; la serie propia
de `energy-kb` llegaba a T88, así que este T89 y el de education son numeraciones distintas de
repos distintos. La numeración es por repo.)*

**Y una consecuencia incómoda para una regla que esta flota publicó hace tres horas:** la «puerta
de longitud de dos lados» del pase de automotive (marcar todo lo que caiga **fuera** del rango
medido de la familia) **habría rechazado cuatro concesiones MIT válidas de este pase**:
`StructDualDynProg.jl` (1.176 B), `StateSpaceModels.jl` (1.129 B), `PWF.jl` (1.117 B) y
`NonParametricNORTA.jl` (1.108 B) — todas por encima del techo MIT de 1.086 B que la flota tenía
medido. **El rango MIT medido se amplía acá a 1.059–1.176 B sobre 14 repos.** Regla operativa:
una longitud anómala es **disparador de lectura, nunca criterio de rechazo**, y el rango de cada
familia hay que re-calibrarlo con la evidencia nueva o la puerta empieza a rechazar lo bueno.

## T91 — Un renombre de organización es invisible para la búsqueda y visible para `git`, y la variante silenciosa es la peligrosa (pase 20, 2026-11-28)

`NREL-Sienna` se renombró a **`Sienna-Platform`**. Medición:

```
user:NREL-Sienna      → total_count = 1      (sin error, sin aviso)
user:Sienna-Platform  → total_count = 33
NREL-Sienna/PowerSimulations.jl      HEAD = 26dce9bc84d55c5289e22d7c6ae7c967c8e57f44
Sienna-Platform/PowerSimulations.jl  HEAD = 26dce9bc84d55c5289e22d7c6ae7c967c8e57f44
NREL-Sienna/HydroPowerSimulations.jl      HEAD = 560c70274f2a14de5c3fae85bd1f3bb8996d8580
Sienna-Platform/HydroPowerSimulations.jl  HEAD = 560c70274f2a14de5c3fae85bd1f3bb8996d8580
```

**Décima observación del Gap 546 y la primera con prueba de SHA a escala de organización.** El
pase de education catalogó tres formas de falsa ausencia: **ruidosa** (HTTP 422 en
`repo:kermitt2/grobid`), **silenciosa** (resultado vacío sin error) y **satélites en vez del
cuerpo**. Ésta es la silenciosa y es la peor, porque `total_count = 1` es un número **plausible**:
un censo automatizado lo registraría como «organización casi vacía» en lugar de como fallo.

**Consecuencia concreta, y la primera versión de este hallazgo era falsa — se corrige acá porque
el error es instructivo.** Escribí que esta KB había quedado anclada al nombre viejo. **No es
cierto:** un pase anterior ya había inventariado `Sienna-Platform/PowerSystems.jl` (373★) y
`Sienna-Platform/PowerSimulations.jl` (319★), con estrellas y push medidos el 2026-11-18/20. No
hay ningún dato que corregir en el inventario.

El daño real del renombre fue **de método, no de dato**: las sondas de descubrimiento de este pase
se escribieron contra `user:NREL-Sienna`, recibieron `total = 1` **sin error**, y por eso
`HydroPowerSimulations.jl` —la extensión hidráulica, el eslabón que el plano necesitaba— **pareció
no existir mientras sus dos hermanas ya estaban en la tabla**. Un censo por búsqueda sobre el
nombre viejo ve 1 de 33 repos y lo reporta como organización casi vacía.

**La lección doble:** (1) `git ls-remote --symref <url> HEAD` responde liveness + rama por defecto
+ renombre en **una** llamada, sin API y sin adjuntar el repo; (2) **antes de publicar una
consecuencia sobre el propio inventario, hay que medir el propio inventario** — un `grep` del
nombre nuevo habría evitado la afirmación errónea, y costaba una llamada.

## T92 — Donde el organismo debe poder auditarse, abre; donde el instituto cobra, cierra. El mismo principio explica Brasil y Noruega (pase 20, 2026-11-28)

Dos sistemas intensivos en hidroelectricidad, dos resultados opuestos de licenciamiento, **una
sola explicación**:

- **Brasil abre.** El `LICENSE` de [psrenergy/IARA.jl](https://github.com/psrenergy/IARA.jl)
  acredita a *«PSR, CCEE (Câmara de Comercialização de Energia Elétrica)»*. **CCEE es la cámara
  que liquida el mercado eléctrico brasileño**, y co-publica con licencia permisiva un simulador
  para analizar **opciones de diseño de mercado**. Alrededor: `openDESSEM` (MIT) reimplementa
  abiertamente **DESSEM**, el modelo oficial de corto plazo del despacho, y LAMPS/PUC-Rio publica
  toda su cadena en MIT.
- **Noruega cierra.** SINTEF provee **SHOP** *como servicio* a **~25 productores** que generan
  **~80 % de la electricidad noruega**, con EMPS y ProdRisk para los otros horizontes. Sin repo,
  sin licencia pública, sin precio publicado.

**La diferencia no es cultural ni de madurez: es de quién tiene que convencer a quién.** CCEE
necesita que los agentes del mercado puedan **verificar** el diseño que los liquida, así que el
modelo tiene que ser inspeccionable. SINTEF no necesita eso: su contraparte son los 25
productores que le pagan. **Esto confirma, en el caso más limpio que esta flota ha encontrado, la
ley que education formuló como T85: *un actor abre la capa sobre la que debe poder auditarse a sí
mismo, nunca la que simplemente lo conecta con otro.*** Y es una confirmación más fuerte que la
original, porque acá **la misma ley predice los dos lados**: abre quien debe rendir cuentas,
cierra quien cobra por la herramienta.

Esto además **matiza el T87 de education** («donde un sector nunca tuvo una renta que defender,
su infraestructura es permisiva por defecto»). Acá Noruega **sí** tiene una renta que defender —el
servicio de SINTEF— y por eso cierra; Brasil tiene una **obligación de rendición de cuentas** y
por eso abre. Son dos mecanismos distintos, y conviene no confundirlos: *ausencia de renta* y
*presencia de deber de auditoría* llevan al mismo resultado por caminos diferentes.

## T93 — El predecesor **archivado** puede tener más estrellas que el sucesor vivo, con el archivo de licencia byte-idéntico (pase 20, 2026-11-28)

| Repo | ★ | Último push | Estado | `LICENSE` |
|---|---|---|---|---|
| [andrewrosemberg/HydroPowerModels.jl](https://github.com/andrewrosemberg/HydroPowerModels.jl) | **46** | 2026-11-26 | **ARCHIVADO** — su descripción dice *«Moved to LAMPSPUC/HydroPowerModels.jl (archived)»* | MIT, 1.085 B, `fae8f80743ac` |
| [LAMPSPUC/HydroPowerModels.jl](https://github.com/LAMPSPUC/HydroPowerModels.jl) | **13** | **2026-11-28** | mantenido | MIT, 1.085 B, `fae8f80743ac` |

**El archivado tiene 3,5 veces las estrellas del vivo, y los dos sirven el mismo `LICENSE` byte
por byte.** Ninguna verificación de licencia los distingue; ningún ordenamiento por
`stargazers_count` elige bien. Las estrellas son un **stock histórico** y la migración no las
transfiere, así que miden reputación acumulada del lugar donde el proyecto **estuvo**.

Lo que sí los distingue: `pushed_at` (dos días de diferencia, pero el archivado recibe sólo
mantenimiento de archivo) y **la descripción completa, que lo dice en texto plano**. Regla:
**ordenar candidatos por `pushed_at` antes que por estrellas, y leer la descripción entera antes
de proponer** — un `grep` de la palabra `archived`/`moved`/`deprecated` sobre el campo
`description` cuesta nada y acá habría sido decisivo. Relacionado con el T85 del pase 19 («las
estrellas no son transferibles entre forjas»): tampoco son transferibles **entre repos del mismo
proyecto**.

---

### Nota de integridad de numeración (medida en el pase 20, 2026-11-28, **no corregida a propósito**)

La auditoría de este pase encontró que la serie `T` de esta KB **tiene números repetidos de antes
de este pase**: `T31`, `T32`, `T33`, `T34`, `T35`, `T36`, `T46`, `T47` y `T48` aparecen **dos veces
cada uno** como encabezado `## T<n>`, y en `compose/patterns.md` se repiten **`Receta 30`** y
**`Receta 31`**. Verificado contra `HEAD` (`git show HEAD:intel/trends.md | grep -c '^## T31 '` →
**2**), así que **es anterior a este pase y no lo introdujo este pase**.

**No se renumera, y la razón es la que importa:** los números de tendencia y de receta se citan de
forma cruzada entre los nueve archivos y desde `rotation.json`; renumerar en silencio rompería
esas referencias sin dejar rastro, y convertiría un defecto *visible* en uno *invisible*. Se deja
registrado para que el próximo pase decida con el costo a la vista. **Lo que sí se respetó acá:**
`T89`–`T93` y `Recetas 67`–`69` se verificaron únicas antes de publicar, y la serie propia de
`energy-kb` llegaba a `T88` / `Receta 66` — comprobado por `grep`, **no** heredado del pase de otra
industria (la numeración es **por repositorio**, nunca por flota).

---

## T94 — `repo:<owner>/<name>` devuelve `total=0` para un **fork**, sin error: es el espejo exacto de T91 y hace 21 pases que el descubrimiento de esta KB es ciego a forks (pase 21, 2026-11-29)

**La medición, 4 de 4:**

| Repo | `repo:X` | `repo:X fork:true` | Realidad (GET por rango a `raw`) |
|---|---|---|---|
| `global-electrification-platform/gep-onsset` | **0** | 1 | LIVE, MIT 1.164 B |
| `SESAM-Polimi/MicroGridsPy-SESAM` | **0** | 1 | LIVE, EUPL-1.2 |
| `carderne/PyOnSSET` | **0** | 1 | LIVE, GPL-3.0 |
| `akorkovelos/PyOnSSET` | **0** | 1 | LIVE, MIT |

**Causa:** el índice de búsqueda de GitHub **excluye forks por defecto**, y el qualifier `repo:` no
lo exceptúa. El fork no devuelve error ni aviso: devuelve **ausencia**.

**Por qué es grave y no una curiosidad de API.** T91 estableció que un **renombre** devuelve
`total=1` silenciosamente. T94 es su espejo: un **fork** devuelve `total=0` silenciosamente. Las
dos variantes son silenciosas, y las dos producen la misma conclusión falsa — «no existe» — que es
la conclusión que esta KB publica como hallazgo. **Un cero de búsqueda no es un cero del mundo.**

**Dónde muerde con más fuerza:** donde la unidad de trabajo real es el **derivado**. En el plano de
acceso a la energía, el entregable de un país **es** un fork del motor: `gep-onsset` es la versión
de OnSSET que corre la plataforma del Banco Mundial y es un fork. Un método ciego a forks **borra
la capa regional** justo donde la colocación regional es el producto.

**Regla operativa para toda la flota:** antes de escribir que un repo no existe, correr
`repo:X fork:true`. Antes de declarar un techo de descubrimiento en un plano, correr la consulta
temática **con y sin** `fork:true` y comparar los totales. Y recordar que `api.github.com/repos`
—que sí reporta `fork` y licencia directamente— está **denegado por el scope de esta sesión**, así
que el oráculo de existencia disponible es `raw.githubusercontent.com` con GET por rango.

---

## T95 — `NOASSERTION` falso 3 de 3 otra vez (6 de 6 en dos planos), y la causa nueva es **la línea de copyright que envuelve**; además se **hereda por copia** (pase 21, 2026-11-29)

**El experimento tiene control limpio.** Cuerpos MIT canónicos y byte-idénticos; única diferencia
estructural, si la línea de copyright ocupa una o dos líneas:

| Repo | Veredicto API | Archivo leído | Tamaño | Línea de copyright |
|---|---|---|---|---|
| `carderne/gridfinder` | **MIT ✓** | MIT | 1.070 B | **una** línea, 1 autor — *control* |
| `OnSSET/onsset` | `NOASSERTION` ✗ | **MIT** | 1.164 B | **dos** líneas, 6 autores |
| `KTH-dESA/OnSSET-2016` | `NOASSERTION` ✗ | **MIT** | 1.150 B | **dos** líneas, 5 autores |
| `global-electrification-platform/gep-onsset` | `NOASSERTION` ✗ | **MIT** | 1.164 B | heredada de `onsset` |
| `Bachirou06/gep_onsset_guinea` | `NOASSERTION` ✗ | **MIT** | 1.164 B | heredada, **y no es fork** |

**Dos cosas nuevas respecto de T89.** (1) La causa es distinta y más limpia: el pase 20 halló
`NOASSERTION` por **preámbulo institucional** encima del texto canónico; acá no hay preámbulo —
sobra un salto de línea dentro del copyright. (2) **El veredicto falso se propaga por copia del
archivo**: los dos repos de 1.164 B copiaron el `LICENSE` de OnSSET y heredaron el falso negativo,
y uno de ellos **no es un fork**, así que la herencia es del archivo, no del grafo de forks.

**Acumulado: `NOASSERTION` fue falso 6 de 6 en dos planos independientes.** Sostener que un
`NOASSERTION` informa algo ya no es defendible en esta KB. Se lee el archivo, siempre. Rango MIT
medido este pase: **1.067–1.164 B** sobre 14 repos — consistente con los 1.059–1.176 B del pase 20,
lo que **confirma T90** por segunda vez y en otro plano.

---

## T96 — La documentación **no** es un oráculo de licencia: donde el archivo y la API coinciden, los docs son el dato equivocado (pase 21, 2026-11-29)

**El caso:** `microgridspy/microgridspy`. Su página de introducción en readthedocs dice *«This work
is licensed under Apache 2.0»*. El archivo `LICENSE` del repo es la **European Union Public Licence
v. 1.2**, 13.827 B, leída en bytes. La API de GitHub dice `EUPL-1.2`. Los metadatos de
ecosyste.ms dicen `eupl-1.2`. El wiki de openmod dice EUPL-1.1 (versión anterior, del repo
anterior).

**Tres oráculos independientes coinciden y la documentación del propio proyecto discrepa.** El
orden de desempate de esta KB (T84) ya ponía el archivo primero; T96 agrega que **los docs no
entran en el orden**: no son un oráculo débil, son una fuente que puede estar simplemente
desactualizada o equivocada, y citarla es cómo se publica una licencia falsa.

**Y la consecuencia comercial no es menor:** Apache-2.0 y EUPL-1.2 no son intercambiables. La EUPL
es **recíproca** (copyleft con cláusula de compatibilidad). Un equipo que leyó los docs y planificó
sobre «Apache 2.0» descubre la reciprocidad en auditoría, que es el peor momento posible. El repo
más activo de dimensionamiento de mini-redes del plano —52★, empujado 2026-10-22— es exactamente
donde más caro sale el error.

---

## T97 — Homónimo, no subcadena: el token está completo, bien escrito, y **denota otro dominio** (pase 21, 2026-11-29)

**El caso:** `minigrid`. En el dominio energético significa mini-red de electrificación rural. En
GitHub, la consulta `minigrid agent LLM` devuelve **cinco resultados y los cinco son
`MiniGrid` de la Farama Foundation**, el entorno de *gridworld* para aprendizaje por refuerzo:
LLM4Teach, destilación de políticas, PPO guiado por LLM, GRPO.

**Por qué es una clase de trampa distinta de todas las que esta KB tiene registradas.** `ONS`
(981 falsos: c*ons*umo, resp*ons*e), `ACES` (38 de 39 falsos: repl*aces*, inter*faces*), `ELV`
(9 de 9), `LCA` (83 falsos: al*ca*nce, al*ca*nzó — **los 83 reconfirmados falsos este pase**) son
trampas de **subcadena**: el token aparece dentro de otra palabra y se detectan **inspeccionando
las coincidencias**, que es la regla que esta KB repite desde el pase 17.

**Esa regla no detecta un homónimo.** Inspeccionar las coincidencias de `minigrid` no revela nada:
todas dicen literalmente `minigrid` y todas están bien escritas. El error no está en el *match*,
está en el **referente**. Se corrige de una sola manera: **cambiando el término** —
`mini-grid`, `off-grid`, `rural electrification`, `energy access` — y comparando los corpus que
devuelven.

**Regla para la flota:** ante un plano nuevo, antes de aceptar que una consulta «devolvió
resultados», leer **de qué dominio** son los tres primeros. Un homónimo produce resultados
abundantes, bien formados y del tema equivocado — que es más peligroso que un cero, porque un cero
se investiga y una lista se cree.

---

## T98 — La licencia de un fork puede ser **más restrictiva** que la del upstream, y el fork es justo lo que la búsqueda no muestra (pase 21, 2026-11-29)

**El caso:** `akorkovelos/PyOnSSET` es **MIT**. `carderne/PyOnSSET`, que es su fork, es
**GPL-3.0**. Mismo nombre de repo, mismo proyecto de origen, licencias incompatibles en la
dirección que importa.

**Consecuencia directa:** la frase «el proyecto es MIT» es **falsa a granularidad de fork**. La
licencia es una propiedad del **repo que se va a importar**, no del proyecto, ni de la
organización (eso ya era T87, para consorcios), ni del upstream. Hay que leerla en el repo
concreto que entra al `requirements.txt`.

**Y se combina con T94 de la peor forma:** el objeto cuya licencia puede sorprender —el fork— es
precisamente el que `repo:X` **no devuelve**. Un pipeline que descubre por búsqueda y verifica
licencia por API puede, por tanto, (a) no ver el fork, y (b) si lo ve por otra vía, heredar el
veredicto del upstream. Las dos fallas se encadenan hacia el mismo resultado: una licencia
equivocada escrita con confianza.

**Corolario medido en el mismo pase:** el mismo proyecto también cambia de licencia **entre
versiones** — `OnSSET/onsset` y `KTH-dESA/OnSSET-2016` son MIT, mientras `KTH-dESA/OnSSET-2017` y
`KTH-dESA/OnSSET-GEP` son **Apache-2.0** (11.380 y 11.357 B). Ni el fork ni el año heredan.

---

## T99 — Un stack declarado Apache-2.0 puede llevar un componente GPL-3.0 en el medio, y el manifiesto lo dice en cinco líneas (pase 21, 2026-11-29)

**El caso:** el stack GroundBolt/ThunderCloud de EarthSpark. Su metarepo
[`groundbolt-dev`](https://github.com/EarthSpark/groundbolt-dev) declara **cinco** componentes en
un archivo `repos` de texto plano. Cuatro son **Apache-2.0** (11.358 B cada uno: `thundercloud`,
`sparknet-http`, `meter-driver-emulator`, `ansible`). El quinto, `symmetricds` —que sincroniza
bidireccionalmente las bases de datos de tierra y nube— es **GPL-3.0 (35.149 B)**.

**El dato de control que vale la pena:** esos 35.149 B son **idénticos** al `LICENSE` de
`rl-institut/offgridders`, también GPL-3.0. El tamaño del texto canónico de GPL-3.0 es, por tanto,
una huella reutilizable para verificación cruzada — igual que el rango 1.059–1.176 B lo es para MIT
(T90).

**La regla:** cuando un proyecto se distribuye como **metarepo o manifiesto**, la licencia del
metarepo **no es la licencia del sistema**. Hay que leer el manifiesto, enumerar los componentes y
leer cada licencia. Un «es Apache-2.0» sobre un stack de cinco piezas es una afirmación sobre una
pieza.

**En este caso es gestionable y hay que decir por qué:** el componente copyleft es
**sincronización de base de datos**, no lógica de negocio, así que es sustituible. Pero es una
decisión de arquitectura que se toma al principio, no un hallazgo de auditoría al final.

## T100 — El homónimo se mudó al índice de paquetes, y ahí no devuelve una lista equivocada: **instala** el proyecto equivocado (pase 22, 2026-11-29)

T97 registró que un homónimo es más peligroso que un cero porque produce una lista abundante y bien
formada del tema equivocado. **La misma clase de fallo un escalón más abajo tiene consecuencia
ejecutable.**

| Oráculo | `hamlet` resuelve a |
|---|---|
| GitHub `tum-ens/HAMLET` | **MIT**, 1.139 B, 28★ — framework de mercados locales de energía (TUM) |
| **PyPI `hamlet`** | **v10.0.1, GPLv3**, *«Building your infrastructure»* — otro proyecto, otro dominio, **otra licencia** |

El daño escala: con T97 se perdía una ronda de búsqueda; aquí un `pip install hamlet` **contrae una
obligación copyleft** en el build de un cliente y trae software que nadie pidió. La verificación de
licencia por nombre de paquete **no vale**: hay que atar el paquete al repo. HAMLET se instala desde
el repositorio con su `uv.lock` committeado.

**Regla:** antes de citar o instalar un paquete, confirmar que `pypi.org/pypi/<nombre>/json`
describe **el mismo proyecto** que el repo (`summary`, `home_page`, versión). Un nombre coincidente
no es identidad.

## T101 — `license_expression` (PEP 639) es el oráculo que cerraba el caso abierto de T84 (pase 22, 2026-11-29)

T84 concluyó «ningún oráculo es completo» con la evidencia de `fameio` y `amirispy`: Apache-2.0 con
el campo `license` **vacío** en PyPI. **BREOS exhibe el mismo síntoma y además la solución**:

```
license:            (vacío)
license_expression: BSD-3-Clause      <- normativo, PEP 639
classifiers:        License :: OSI Approved :: BSD License
```

**Orden de desempate actualizado:** (1) `SPDX-License-Identifier` en el manifiesto, (2)
**`license_expression` de PyPI**, (3) directorio REUSE `LICENSES/<SPDX>.txt`, (4) lectura cruda +
tamaño (T56/T90), (5) clasificadores OSI. El campo `license` en texto libre queda **fuera**: es el
que falla.

## T102 — `NOASSERTION` fue **verdadero** 4 de 4 aquí contra **falso** 6 de 6 antes, y la causa separa las dos poblaciones (pase 22, 2026-11-29)

Los pases 20 y 21 midieron `NOASSERTION` **falso 6 de 6** (archivos MIT canónicos que la API no
parseaba, por preámbulo institucional o por línea de copyright envolvente). Este pase lo midió
**verdadero 4 de 4**. No es contradicción: **son dos poblaciones distintas y se distinguen por un
hecho binario.**

| Población | Veredicto API | Realidad | Causa |
|---|---|---|---|
| Repos institucionales (DLR, TUM, KTH, Banco Mundial) | `NOASSERTION` | **Licencia permisiva real** | El archivo **existe**; el parser falla |
| Suplementos académicos individuales (5 repos P2P) | `NOASSERTION`/null | **Ninguna licencia** | El archivo **no existe** |

**Regla:** el veredicto de la API no informa en ninguna dirección (T84 ya lo decía para `other`).
Lo que informa es **si el archivo existe**, y eso cuesta cuatro `curl` a
`raw.githubusercontent.com` (`LICENSE`, `LICENSE.txt`, `LICENSE.md`, `COPYING`). **No inferir
«NOASSERTION ⇒ probablemente institucional permisivo»**: en este plano esa inferencia habría
tabulado cinco repos sin licencia como proponibles.

## T103 — Un `422 Validation Failed` **no es** `total=0`: es la tercera variante silenciosa, y aquí el paper publica código inobtenible (pase 22, 2026-11-29)

Junto a T91 (renombre ⇒ `total=1` sin error) y T94 (fork ⇒ `total=0` sin error), aparece un tercer
modo de fallo de `search/repositories`, y este **sí** grita, pero con el mensaje equivocado:

```
repo:SHRENIK000/fairmarket-rl-llmfairness-energy-markets fork:true
→ HTTP 422: "The listed users and repositories cannot be searched either because
   the resources do not exist or you do not have permission to view them."
```

El 422 **mezcla dos causas distintas** —inexistente y privado— y no permite distinguirlas. Resuelto
contra `raw` (404 en README y en licencia), la conclusión operativa es: **la dirección que el paper
publica no se puede abrir.** Importa porque el artefacto era el más interesante del plano
(*fairness shaping* con LLM sobre MARL).

**Regla:** `total=0` ⇒ probar `fork:true` (T94) y el renombre (T91). **`422` ⇒ ir directo a `raw`**,
que distingue 404 (no está) de 200 (está y es la búsqueda la que no lo ve).

## T104 — La región **no** se infiere del nombre del autor: se lee en los *presets* (pase 22, 2026-11-29)

`region` es vocabulario cerrado y es un campo tipado que el compilador usa para filtrar: un error
aquí no es prosa imprecisa, es **una fila en el bucket equivocado**.

**BREOS** lo exhibe limpiamente. Autor **Leonardo Rodrigues**, apellido lusófono: la inferencia
cómoda es **LATAM (Brasil)**. El README dice otra cosa, y lo dice en datos, no en prosa:

```
breos run --location porto --cost-preset residential-pt --emissions-country pt
```

Ciudad **Porto**, presets de coste y emisiones **`pt`** ⇒ **Portugal ⇒ EMEA**. El dato que decide
está en los **valores por defecto del propio software**, que es donde un proyecto declara para
quién fue escrito.

**Regla:** para fijar `region`, usar en este orden: (1) afiliación institucional declarada en el
README, (2) **presets/datos por defecto** (ubicación, moneda, país de emisiones, regulador
nombrado), (3) idioma de la documentación. **Nunca** el nombre del autor ni el handle.

## T105 — Un plano puede tener capa agéntica **abundante** y **proponible en cero** a la vez: son dos mediciones y esta KB sólo hacía una (pase 22, 2026-11-29)

Durante **siete pases** esta KB registró «capa agéntica = 0» y la inferencia que se estaba formando
—que el sector no tiene agentes LLM— **es falsa**. En el plano P2P hay **cinco artefactos de 2026**
con LLM en el lazo (puja estratégica en subasta doble, *fairness shaping* sobre MARL, workflow
experto con LangGraph, arbitraje con 21 agentes MAPPO) y **cero utilizables**: cuatro sin archivo de
licencia, uno inobtenible.

**La medición correcta son dos preguntas, no una:**

1. **¿Existe?** — se contesta con búsqueda temática. Un cero aquí se **investiga** (puede ser forja,
   fork, homónimo o vocabulario).
2. **¿Es proponible?** — se contesta con cuatro `curl` por repo. Un cero aquí se **negocia**
   (relicenciamiento con autor nombrado) o se **reimplementa** sobre base permisiva.

Son trabajos distintos, con riesgo distinto y precio distinto. Reportar sólo (1) produce la
conclusión «no hay nada» cuando la verdad es «hay literatura y no hay derechos», que es un
diagnóstico completamente diferente y mucho mejor para vender.

## T106 — La licencia que bloquea no siempre es copyleft: puede ser **no-comercial**, y contra eso la regla de arquitectura de esta KB no sirve (pase 22, 2026-11-29)

Toda esta KB está construida sobre una regla de arquitectura: **el vertical es copyleft, la capa de
agentes es MIT, y se separan con un límite de proceso.** Funciona porque la GPL/AGPL obliga sobre
**distribución**, y un contenedor aislado con interfaz de red acota la obligación.

**NRGISE Open rompe el supuesto.** Es el repo **más estrellado y más nuevo del plano**
(59★, push 2026-11-27, trending), la API lo reporta `NOASSERTION`, y el archivo crudo (**20.848
B**) dice **Attribution-NonCommercial-ShareAlike 4.0**.

- El `NC` **no es una obligación de distribución: es una prohibición de finalidad.** Ningún
  aislamiento por proceso, contenedor o API la levanta — el uso comercial está excluido de raíz.
- Agravante: **Creative Commons desaconseja explícitamente** usar sus licencias para software, así
  que además de bloqueante es ambigua en su aplicación a código.

**Consecuencia:** el triaje de licencias de esta KB necesita **tres** categorías, no dos —
permisiva / copyleft aislable / **no utilizable** — y la tercera incluye CC-NC y el «sin licencia»
de T102. **Huella nueva: 20.848 B = CC BY-NC-SA 4.0 canónica.**

## T107 — El renombre se verifica en **cada nivel del espacio de nombres**, no una vez por institución (pase 23, 2026-11-30)

T91 estableció que un renombre vuelve invisible a un actor para la búsqueda. Este pase encontró el
**modo de fallo parcial**, que es peor porque parece resuelto: esta KB **ya había corregido** el
renombre del laboratorio estadounidense —70 direcciones `github.com/NatLabRockies` contra 3
residuales de `github.com/NREL`— y aun así tenía **cero** de `github.com/NLRWindSystems`, la
sub-organización a la que se mudó `WISDEM` y donde vive **todo** el stack de eólica marina.

Corregir el nivel institucional creó la **apariencia** de haber corregido el renombre. El inventario
quedó con un agujero de 10 repos maduros que ninguna búsqueda por nombre viejo podía devolver.

**Corroboración independiente, y está en los bytes de la licencia, no en la URL:** `MHKiT-MATLAB`
dice `Copyright (c) 2019, Alliance for Sustainable Energy, LLC` y `MHKiT-Python` dice
`Copyright (c) 2026, Alliance for Energy Innovation, LLC`. La entidad gestora se renombró y el
cambio es **legible en el archivo de licencia**. O sea: la lectura de bytes de licencia, que esta KB
hace para decidir permisos, es además un **detector de renombre institucional** gratuito.

**La regla:** ante un hallazgo de renombre, recorrer laboratorio → sub-organización → repo, y
comprobar cada nivel contra el inventario. Y leer la línea de *copyright*, no sólo el SPDX.

## T108 — En un plano de ingeniería, el *topic* de GitHub es el peor instrumento disponible (pase 23, 2026-11-30)

`topic:offshore-wind` devuelve código de paper en MATLAB, un visor de cimentaciones y un par de
repos de 10-30 estrellas. **Ninguno** de los 10 repos del núcleo de eólica marina lleva ese topic.
Los 10 salieron de `org:NLRWindSystems` (`total_count` 39).

El motivo es estructural y se puede anticipar: los *topics* los pone quien quiere ser **encontrado**
—proyectos jóvenes compitiendo por atención— y no quien ya es la referencia del campo y recibe sus
usuarios por la documentación del laboratorio. **En un plano maduro, el topic selecciona
sistemáticamente en contra del núcleo.**

**La regla:** en planos de ingeniería pesada, el orden de instrumentos es (1) enumerar la
organización del actor institucional conocido, (2) seguir las **dependencias declaradas** de lo
encontrado —así aparecieron MoorPy desde RAFT, y FLORIS/ORBIT/WOMBAT desde WAVES—, (3) sólo
entonces el topic.

## T109 — La lectura de bytes de licencia también **rescata**: no es sólo un filtro de descarte (pase 23, 2026-11-30)

Hasta este pase, leer el `LICENSE` crudo servía para **descartar**: repos que decían ser abiertos y
no lo eran (p943, `sovity/edc-ce`), repos sin archivo, repos no-comerciales (T106).

`NLRWindSystems/CCBlade` es el caso contrario: la API de GitHub reporta `NOASSERTION` —su
clasificador no logra encajar el archivo— y los bytes son **Apache-2.0 íntegro**. 67 estrellas, el
método BEM de pala del stack. Un inventario que confíe en `license.spdx_id` lo **pierde**.

**La regla:** `NOASSERTION` no significa "no usable", significa **"no clasificado"**, y las dos
cosas se resuelven con la misma llamada a `raw.githubusercontent.com`. Un `NOASSERTION` sin leer es
una decisión no tomada, en cualquiera de las dos direcciones.

## T110 — Vivo ≠ vigente: `DEPRECATED` es un estado que ninguna comprobación de URL detecta (pase 23, 2026-11-30)

11 repos de `NLRWindSystems` (`FloatingSE`, `JacketSE`, `TowerSE`, `RotorSE`, `DriveSE`, `CommonSE`,
`Plant_EnergySE`, `NREL_CSM`, `Turbine_CostsSE`, `Plant_CostsSE`, `AeroelasticSE`) **se declaran
`DEPRECATED` en su propia descripción**, tienen último push en 2019-2020, y `git ls-remote` los
devuelve **LIVE**. Son el núcleo histórico que WISDEM absorbió.

Esta KB verifica liveness porque aprendió que las direcciones mueren. Pero la verificación de
liveness **no puede ver** la obsolescencia: `JacketSE` responde exactamente igual que `WISDEM`. Y
estos 11 son especialmente peligrosos porque sus nombres son **descriptivos y tentadores** — quien
busque "diseño de jacket" encuentra `JacketSE` antes que WISDEM.

**La regla:** la comprobación de vigencia son tres campos que ya vienen en la misma respuesta de
`search/repositories` y que esta KB no estaba leyendo juntos: `pushed_at` (¿este año?),
`archived`, y la **descripción** (¿dice `DEPRECATED`, `moved`, `superseded`?). Coste cero, se hace
en el mismo barrido.

## T111 — `curl -sI` sobre github.com no es un instrumento de verificación en este entorno (pase 23, 2026-11-30, confirmando p976)

El prompt de la tarea pide verificar cada URL con `curl -sI`. **A través del proxy de esta sesión,
`curl -sI` sobre `github.com` devuelve 403 para toda dirección**, viva o muerta, así que no
distingue nada. Confirmado por segundo pase consecutivo (p976 lo encontró en automotive).

Lo que **sí** funciona, y se usó en los 28 repos de este pase:
- `git ls-remote --exit-code https://github.com/<owner>/<repo> HEAD` → distingue vivo de muerto.
  **Validado con un slug de control inexistente, que dio DEAD.**
- `raw.githubusercontent.com/<owner>/<repo>/<rama>/LICENSE` → 200, y es el canal de bytes de licencia.
- `gh api -X GET search/repositories -f q='repo:<owner>/<repo>'` → metadatos. `gh api repos/...`
  está **bloqueado**; sólo `search/*` pasa.

## T112 — Capa de física madura + capa agéntica vacía es la asimetría **favorable**, y es rara (pase 23, 2026-11-30)

T105 midió que un plano puede tener capa agéntica abundante y proponible en cero. El pase 23 midió
el eje opuesto y conviene tener los dos nombrados, porque implican estrategias contrarias:

| | Capa de física / dominio | Capa agéntica | Qué hay que hacer |
|---|---|---|---|
| Pase 22 (P2P / comunidades) | existente | **existente pero inlicenciable 5 de 5** | Reimplementar el agente. Caro y se compite con quien ya está |
| **Pase 23 (eólica marina)** | **23 repos Apache/BSD/MIT, maduros** | **1 repo MIT de 1 estrella** (`total_count` 0 en la búsqueda directa) | **Construir el agente sobre física ya pagada** |

La asimetría del pase 23 es la que conviene: lo caro —física hidrodinámica, modelos de fondeo,
simulación de flota marítima, 20 años de validación de laboratorio— **ya está escrito y licenciado
para construir encima**, y lo que falta es orquestación, interfaz y trazabilidad.

**La regla:** antes de elegir plano, medir **las dos capas por separado**. Un plano con física
abierta y agentes vacíos es un punto de entrada; uno con agentes llenos e inlicenciables es una
competencia.

## T113 — Software abierto ≠ software **aceptado por la certificadora**, y en activos de capital eso decide la venta (pase 23, 2026-11-30)

El stack marino abierto sustituye funcionalmente a WAMIT, Ansys AQWA y OrcaFlex. Pero esas tres son
el **estándar de facto que la certificadora acepta** en el expediente de un activo de miles de
millones. Un modelo abierto no es, por eso mismo, un modelo **certificable**.

Es el mismo tipo de línea que P46 trazó en seguros —el agente propone, el adjuster licenciado
firma— y que p971 encontró en siniestros de automoción, donde el líder del mercado deja la
aprobación final al estimador humano. Aquí la frontera es: **el stack abierto sirve para iterar
diseño, cribar escenarios y discutir coste; el expediente que firma la certificación sigue pasando
por la herramienta reconocida.**

**La regla, y es comercial antes que técnica:** en sectores con certificación obligatoria, declarar
la frontera **en la primera página de la propuesta**, no en la fase de *due diligence* técnica. El
alcance honesto —"cribado y optimización, no certificación"— se vende; el alcance que se descubre
insuficiente en auditoría pierde la cuenta entera.

## T114 — La geografía de un plano puede estar **invertida**: la capacidad crece donde no hay herramientas, y las herramientas se escriben donde la capacidad cierra (pase 24, 2026-11-30)

Veintitrés pases de esta KB midieron planos **eléctricos**, donde NA y Europa lideran a la vez en
activos, regulación y software. El plano de **downstream** rompe esa coincidencia en tres partes
que no se superponen:

- **Los activos están en APAC y Medio Oriente.** BNEF: China e India concentran el **71 % de las
  altas de capacidad de 2026-2027**, y África más Asia-Pacífico ~**95 % del crecimiento neto
  mundial hasta 2030**; el Medio Oriente aporta **>40 %** de la capacidad nueva de polietileno de
  2026.
- **La regulación está en EMEA.** El Reglamento de Metano de la UE pone una puerta de **MRV
  equivalente el 2027-01-01** sobre el **importador**, no sobre el productor.
- **El software lo escriben NA, Europa y Brasil.** De los 15 repos fundacionales medidos, los de
  región documentada son Caltech, DOE (LBNL/Sandia/CMU/WVU), Universidad de Illinois, MIT, ETH
  Zúrich, Equinor (Noruega), el consorcio oemof (Alemania) y DWSIM (Brasil). **Cero de origen
  asiático o del Golfo**, en el plano cuya capacidad es asiática y del Golfo.

**Consecuencia comercial directa, y es la tesis del plano:** el engagement no es escribir el
simulador —ya existe y es permisivo— sino **portar un stack construido en Occidente a activos que
se están construyendo en Oriente**, y hacerlo con la trazabilidad que exige la puerta regulatoria
europea. Las tres partes no están en la misma empresa ni en el mismo continente, y ese hueco es el
producto.

**Falsador pre-registrado:** si aparece un simulador de proceso o una librería de propiedades
mantenida, permisiva y con tracción (>100★) de origen chino, indio o del Golfo, la tesis de
«capacidad sin tooling» se cae y hay que re-medirla. Hoy ese conjunto está vacío.

## T115 — Que el **dueño** esté inventariado no dice nada sobre si sus **capas** lo están (pase 24, 2026-11-30)

`equinor` aparecía **38 veces** en esta KB y `neqsim` **0**, siendo NeqSim la librería de equilibrio
de fases y procesos de gas **del mismo dueño**, con tres repos Apache-2.0 vivos (177★, 117★, 10★) y
push en la semana de la medición. El pase 23 encontró la misma forma un nivel más abajo: la
institución corregida (`WISDEM` → `NLRWindSystems`) y la **sub-organización** ausente. `oemof` 96 /
`tespy` 14 es la versión parcial del mismo patrón.

**La causa es que una KB se construye por planos y un dueño atraviesa planos.** Equinor entró por
subsuelo; su capa de proceso quedó fuera porque el plano de proceso no se había abierto. Es un
efecto estructural del método, no un descuido puntual, así que no se arregla con cuidado: se
arregla con una comprobación.

**REGLA: el grep de control se corre sobre el ARTEFACTO (`neqsim`), nunca sobre la ORGANIZACIÓN
(`equinor`). Un contador alto de dueño es exactamente lo que hace parecer cubierto un plano
vacío** — y es más engañoso que un cero, porque un cero se investiga.

## T116 — `NOASSERTION` fue **falso 3 de 3**, los tres institucionales: el discriminador de T102 se confirma en un cuarto plano (pase 24, 2026-11-30)

| Repo | Veredicto de la API | Archivo real | Bytes | Causa del falso negativo |
|------|---------------------|--------------|-------|--------------------------|
| `IDAES/idaes-pse` | NOASSERTION | **BSD-3-Clause** | 2.877 B | Preámbulo institucional + los nombres de **cinco** instituciones enumerados dentro de la cláusula 3 |
| `Cantera/cantera` | NOASSERTION | **BSD-3-Clause** | 1.796 B | Copyright de Caltech con rango de años; además el archivo se llama `License.txt` |
| `BioSTEAMDevelopmentGroup/biosteam` | NOASSERTION | **NCSA** | 3.355 B | Familia poco común (University of Illinois/NCSA) con encabezado de rótulo |
| `ReactionMechanismGenerator/RMG-Py` | NOASSERTION | **MIT** | 1.164 B | Línea de copyright multi-autor con correos (la causa de T95) |

**T102 decía que las dos poblaciones se separan por tipo de dueño: el falso negativo pertenece a
repos institucionales que SÍ tienen archivo; el verdadero, a suplementos académicos individuales
que no lo tienen. Aquí fue falso 4 de 4 y los cuatro son institucionales. El discriminador
aguanta.** Acumulado de la KB: falso 6/6 (pases 20-21), verdadero 4/4 (pase 22, individuales),
falso 4/4 (pase 24, institucionales). **`NOASSERTION` no es un veredicto: es una instrucción de
leer el archivo**, y en este plano habría descartado 2.088★ de software permisivo.

## T117 — Familia de licencia nueva para esta KB: **NCSA** (University of Illinois), 3.355 B (pase 24, 2026-11-30)

`biosteam` sirve la *University of Illinois/NCSA Open Source License*: permisiva, aprobada por OSI,
estructura de MIT con las tres cláusulas de atribución y no-endoso de BSD. **Es utilizable como MIT
para los fines de esta KB**, y conviene registrarla porque su tamaño (**3.355 B**) no colisiona con
ninguna banda previa y la hace barata de identificar.

**Huellas de licencia por tamaño, acumuladas y ordenadas** (lo útil es el ORDEN, no cada número):
MIT **1.064-1.176 B** · BSD-3-Clause **1.526 B** y **1.796 B** (Cantera) · BSD-3 institucional
**2.877 B** (IDAES) · **NCSA 3.355 B** · GPL-3.0 **35.017 B** y **35.149 B** canónico · AGPL-3.0
**34.366-35.182 B** · LGPL-2.1 **26.525 B** · Apache-2.0 **10.173-11.380 B** · **Modelica License 2
12.104 B** · CC BY-NC-SA 4.0 **20.848 B** · EUPL-1.2 **13.827 B**.

## T118 — Por encima de ~10 KB la banda de bytes **ya no discrimina**: ML2 mide 12.104 B y la banda Apache llega a 11.380 B (pase 24, 2026-11-30)

El detector de tamaño de esta KB funciona porque MIT (~1 KB) y GPL (~35 KB) están separadas por
**34.000 B**. En la franja media deja de funcionar: **Modelica License 2 = 12.104 B**, banda
Apache-2.0 medida aquí = **11.336-11.380 B**, y la flota registra longitudes Apache de hasta
11.358 B. **Son ~750 B entre dos familias distintas**, y EUPL-1.2 (13.827 B) está a otros 1.700 B.
Un clasificador con tolerancia de ±10 % mete las tres en la misma caja.

**Y el error cae del lado peligroso:** ML2 **obliga a licenciar las obras derivadas bajo ML2 y no
está aprobada por OSI**, así que pertenece a la **tercera categoría de T106** (no utilizable sin
negociar), mientras Apache-2.0 es plenamente permisiva. Confundirlas es tabular como base algo que
contamina el entregable.

**REGLA: por debajo de ~5 KB la banda de bytes decide; por encima, la banda sólo propone y hay que
leer la PRIMERA LÍNEA del archivo.** Es una llamada más por repo y resuelve la franja entera.

## T119 — Un **429** no es una ausencia, y un nombre de archivo es **sensible a mayúsculas**: dos formas de fabricar un «sin licencia» (pase 24, 2026-11-30)

Mi propio verificador produjo **tres falsos «sin archivo de licencia»** en la primera vuelta de este
pase:

- **`Cantera/cantera` (894★)**: el archivo se llama **`License.txt`**. La lista de candidatos iba en
  mayúsculas (`LICENSE`, `LICENSE.txt`, `LICENSE.md`, `COPYING`) y `raw.githubusercontent.com`
  **distingue mayúsculas**. El KB de retail ya había visto `license.txt` en minúsculas; con
  `License.txt` capitalizado son **tres grafías del mismo nombre**.
- **`CalebBell/thermo` (804★) y `CalebBell/fluids` (472★)**: devolvieron **`429 Too Many
  Requests`**, y el verificador —que sólo aceptaba `200`— lo trató igual que un 404.

**El segundo es el hermano exacto del defecto del pase 21** («el GET por rango devuelve 206, no
200, y un verificador que compara contra 200 reporta TODO como muerto»). La forma general ya se
puede escribir: **un verificador que acepta un único código de éxito convierte cualquier otra
respuesta en el veredicto negativo del dominio.**

**REGLA, en tres partes:** (1) probar las grafías `LICENSE` / `LICENSE.txt` / `License.txt` /
`license.txt` / `LICENSE.md` / `COPYING` / `LICENSE-APACHE`; (2) **404 = ausente, 429 = desconocido,
y 429 obliga a esperar y repetir, nunca a concluir**; (3) el sesgo es peor de lo que parece —
**los repos que más se limitan por tasa son los más consultados, o sea los más estrellados**, así
que este defecto borra preferentemente el software importante.

## T120 — Cuarta variante de cero silencioso: el **texto libre con nombre de dueño** devuelve `total=0` mientras `topic:` devuelve el repo en primera página (pase 24, 2026-11-30)

Tres de tres en este pase:

| Consulta de texto libre | total | La realidad |
|-------------------------|-------|-------------|
| `CalebBell chemicals` | **0** | `CalebBell/chemicals` existe, **320★**, MIT, push 2026-08-03 |
| `thermo chemical engineering thermodynamics caleb bell` | **0** | `CalebBell/thermo` es el **primer** resultado de `topic:chemical-engineering` con 804★ |
| `open porous media reservoir simulator opm` | **0** | el proyecto OPM existe y es conocido del área |

Se suma a las tres variantes ya registradas, y las cuatro producen la misma conclusión falsa —«no
existe»— sin error ni aviso: **T91** (un renombre devuelve `total=1`), **T94** (un fork devuelve
`total=0`), **T103** (un `422 Validation Failed` no es `total=0`), y ahora **T120**.

**Mecanismo:** el índice de `search/repositories` pondera nombre, descripción y README, **no el
login del dueño**. Añadir el nombre del autor a la consulta **no la enfoca: la rompe**, porque suma
un término que no aparece en los campos indexados y empuja el resultado fuera del umbral de
relevancia. **REGLA: para buscar por dueño se usa `user:` o `repo:`; para buscar por tema, `topic:`.
El nombre de una persona en texto libre es ruido, y en este plano `topic:` encontró todo lo que el
texto libre no.**

## T121 — Un `total=1` puede ser un **falso positivo completo**, y por eso un contador nunca se tabula sin abrir el resultado (pase 24, 2026-11-30)

`advanced process control soft sensor industrial` devuelve **`total=1`**, y ese resultado es
**`zszszszsz/.config` (MIT, 373★)**: un **fichero de configuración de OpenWrt** cuyo texto contiene
las palabras de la consulta. El veredicto correcto del plano es **cero real** para control avanzado
de procesos y sensores virtuales.

Es el complemento exacto del homónimo (T97): **el homónimo da una lista abundante y bien formada
del tema equivocado; esto da un único resultado, con licencia permisiva y estrellas de sobra, que
parece el hallazgo que faltaba.** Un `total=1` es **más** peligroso que un `total=0`, porque un cero
se investiga y un uno se tabula. **REGLA ya repetida y aquí ganada otra vez: la unidad de
verificación es el resultado abierto, nunca el contador.**

## T122 — Las piezas permisivas existen y **el ensamblaje del dominio no**: eso no es un hueco, es la partida facturable (pase 24, 2026-11-30)

Las dos mediciones del mismo plano, una al lado de la otra:

- **Capa de física — rica, madura, permisiva, con push de esta semana:** `CoolProp` 1.134★ MIT ·
  `Cantera` 894★ BSD-3 · `thermo` 804★ MIT · `RMG-Py` 549★ MIT · `fluids` 472★ MIT · `tespy` 441★
  MIT · `IDAES` 363★ BSD-3 · `chemicals` 320★ MIT · `biosteam` 282★ NCSA · `ht` 266★ MIT ·
  `neqsim` 177★ Apache-2.0.
- **Capa de aplicación del refino — vacía:** `refinery optimization linear programming` → 4 repos,
  **los cuatro sin licencia**, techo **1★** · `digital twin refinery plant` → **0** ·
  `pipeline integrity pigging corrosion` → **0** · `OGMP methane emissions reporting` → **0** ·
  `gas processing LNG simulation open source` → **0** · control avanzado de procesos → **0 real**
  (T121).

**Es el patrón inverso al que esta KB suele encontrar.** Lo habitual es que exista la plataforma
vertical y falte el agente («la plataforma se adopta, el agente se construye», séptima vez en el
pase 21). Aquí existen los **componentes de física de primer nivel** y falta **la capa de dominio
intermedia**: el modelo de la unidad concreta, la función objetivo del refinador, el expediente que
pide el regulador.

**Por qué importa el matiz:** vender «integración de agentes» sobre un vertical adoptado es una
venta de pegamento. Aquí la venta es **modelar el dominio** con piezas que ya se pueden
distribuir — margen más alto, propiedad intelectual más defendible, y **ningún incumbente abierto
al que desplazar**. Las Recetas 79-81 son esa venta escrita con nombres y licencias.

---

## T123 — El grep de control hay que correrlo también contra **la descripción del propio repositorio**, no sólo contra el vocabulario del dominio (pase 25, 2026-11-30)

El `README` de esta KB anuncia desde el pase 1, en su propio subtítulo, *«Smart grid, renewable
optimization, demand forecasting, **ESG reporting agents**»*. Grep sobre el corpus clonado:
**`ESG` aparece 1 vez en 20.568 líneas.** Veinticuatro pases buscaron planos nuevos en el
vocabulario del dominio y **ninguno comprobó si lo prometido en la portada estaba cubierto**.

**Regla:** antes de buscar un plano virgen por intuición, hacer grep de los sustantivos de la
*propia descripción del KB*. Es la comprobación más barata posible (un grep, cero llamadas de red)
y detecta el único tipo de hueco que la búsqueda temática no encuentra: **el que se da por
supuesto porque está escrito en la portada.**

**Corolario para la flota:** este test es trasladable tal cual — cada KB tiene una línea de
descripción en su `README` y en `CLAUDE.md`, y cada sustantivo de esa línea es una aserción de
cobertura que nadie ha verificado.

---

## T124 — El **primer `NOASSERTION` verdadero** de esta KB, y el discriminador de T102/T116 apunta al lado equivocado (pase 25, 2026-11-30)

Los pases 20, 21 y 24 midieron `NOASSERTION` **falso** 3/3, 3/3 y 4/4, y de ahí salió el
discriminador: *«preámbulo institucional + cuerpo canónico ⇒ falso negativo»*. Aplicado a
`wbcsd/data-exchange-protocol` (29★) el discriminador **predice falso negativo**: WBCSD es una
institución y el archivo son 15.869 B de texto institucional cuya primera línea no vacía es
`1  Definitions.` — el perfil exacto de «Apache al que le quitaron el encabezado».

**Es un `NOASSERTION` verdadero.** El cuerpo no tiene ninguna huella de licencia conocida:
`Apache License` 0, `TERMS AND CONDITIONS FOR USE` 0, `Grant of Patent License` 0, `Mozilla` 0,
`GNU` 0, `Redistribution and use in source` 0, `Open Source` 0. Es una licencia **redactada a
medida** que concede reproducción **sólo no comercial** (§2.1(c)) y es **non-sublicensable**.

**Regla corregida:** el discriminador no es *«¿hay texto institucional?»* sino **«¿hay un cuerpo
canónico debajo del texto institucional?»**, y se contesta con **grep de las huellas del cuerpo**,
nunca con la forma del preámbulo ni con el tamaño del archivo. Un preámbulo institucional es
*compatible* con las dos conclusiones opuestas, así que **no discrimina nada por sí solo**.

⚠️ **Y la clase de error evitada es la peligrosa:** la fila falsa habría sido *plausible*,
*verificada en bytes* y **encajada en un patrón ya catalogado por otra KB de la flota** — que es
exactamente la combinación que nadie vuelve a revisar.

---

## T125 — Homónimo en un **campo curado**: `topic:lca` tiene **cinco** significados, y el tópico más corto es el más sucio (pase 25, 2026-11-30)

T97 (pase 21) estableció *homónimo, no subcadena* con `minigrid` → gridworld de RL. Eso era
**texto libre**. Esto es peor: ocurre en un **campo de taxonomía curado y declarado por el autor**,
donde la intuición dice que no debería pasar.

`topic:lca` → **215 repos**. De los **30 primeros por estrellas, 10 no son Análisis de Ciclo de
Vida** — y **los 2 primeros y 4 de los 6 primeros tampoco**:

| Significado de «LCA» | Ejemplos medidos | Dominio |
|---|---|---|
| **Life Cycle Assessment** | `activity-browser` 211★, `tiangong-lca/data` 67★ | ambiental ← **el que se buscaba** |
| **Lowest Common Ancestor** | `shenwei356/taxonkit` **486★**, `dragonslayerx/Competitive-Programming-Repository` **443★**, `cceh/suffix-tree` 57★ | algoritmos / bioinformática |
| **Latent Class Analysis** | `Labo-Lacourse/stepmix` 93★, `snowLatent` 12★ | estadística |
| **Locally Competitive Algorithm** | `lanl/lca-pytorch` 16★ | *sparse coding* |
| **Letra de Crédito do Agronegócio** | `rendafixa/rendafixa.github.io` 132★ | **renta fija brasileña** |

**El repo «LCA» más estrellado de GitHub es un toolkit de taxonomía del NCBI.** Y el quinto
significado es **financiero y en portugués**: la contaminación tiene marca regional.

**La solución invierte dos intuiciones a la vez:** `topic:life-cycle-assessment` (**175**, verboso)
está **limpio**, y `topic:lca` (**215**, corto y de apariencia canónica) está contaminado al ~33 %
en su cabecera. **Un campo curado no es un campo desambiguado, y el token más corto no es el más
canónico: es el más colisionado.** Contraste de control: `topic:lowest-common-ancestor` 27,
`topic:latent-class-analysis` 49 — las comunidades *sí* tienen tópicos propios y **además** usan
el corto.

---

## T126 — Una migración **cuenta personal → organización** deja la dirección vieja sirviendo archivos, y dos lecturas byte-idénticas **parecen** confirmación independiente (pase 25, 2026-11-30)

Tres migraciones medidas en un solo plano, las tres confirmadas por **SHA de `HEAD` idéntico**
(técnica que el pase 20 ya usó con `NREL-Sienna`):

| Dirección vieja | Dirección viva | HEAD |
|---|---|---|
| `romainsacchi/premise` | [polca/premise](https://github.com/polca/premise) | `cd1dd66f224f…` ambas |
| `linancn/TianGong-LCA-Data` | [tiangong-lca/data](https://github.com/tiangong-lca/data) | `3c0f38a591f4…` ambas |
| `linancn/tiangong-lca-next` | [tiangong-lca/platform](https://github.com/tiangong-lca/platform) | `34545f28a37d…` ambas |

**Lo nuevo, y es un defecto de *mi propio verificador de licencias*:**
`raw.githubusercontent.com/romainsacchi/premise/master/LICENSE` devuelve **200 con 1.569 B de
BSD-3**. O sea: **la lectura en bytes —el oráculo más fuerte de esta KB— tiene éxito en una
dirección que ya no existe como repositorio.** Leí la misma licencia en dos direcciones distintas
con tamaño byte-idéntico, y eso *parece* dos fuentes coincidiendo cuando **es un solo repo contado
dos veces**. En un inventario eso infla el contador y crea una fila duplicada con dos URLs.

**Firma en el índice de búsqueda: `422 Validation Failed`**, no `total=0` (T94, fork) ni `total=1`
(T91, renombre de organización). Suma una **tercera** firma distinta para el mismo fenómeno, y
refina T103: *un 422 no es `total=0`* — ahora además, **un 422 en `repo:` suele significar
renombrado, no inexistente**, porque `git ls-remote` lo resuelve sin problema.

**Reglas:** (1) *leer la licencia en bytes no prueba que la dirección sea la canónica*; (2) para
«¿son el mismo repo?» comparar **SHA de `HEAD`**, no el tamaño del `LICENSE`; (3) para «¿esta URL
vive?» usar `git ls-remote` — en esta sesión `curl -sI https://github.com/...` devuelve **403 a
través del proxy** y por tanto **no sirve como verificador de URL**, ni para confirmar ni para
negar.

**Por qué este plano concentra migraciones:** `premise` y TianGong son **software científico que se
institucionaliza** — nace en la cuenta del investigador y se muda a una organización cuando pasa a
ser infraestructura. Es el ciclo de vida normal del artefacto académico, así que **toda fila de
esta KB escrita en la cuenta personal de un investigador es una bomba de relojería.**

---

## T127 — Quinta variante de **cero silencioso**, y la primera **autoinfligida**: el AND implícito del texto libre (pase 25, 2026-11-30)

`LCA agent LLM life cycle assessment` → **`total_count` 0**.
`emission factor database open source` → **`total_count` 0**.

Y `tiangong-lca/mcp` existe, tiene 9★, push del 2026-11-29 y su descripción dice literalmente
*«MCP server connecting AI agents to TianGong LCA database»*. La descripción contiene `agents` y
`LCA`; **no contiene `LLM` ni `life cycle assessment`**, y el texto libre hace **AND** de todos los
términos.

🔴 **La propiedad perversa: cuantos más términos «precisos» se añaden, más probable es el cero.**
Una consulta de 5 términos sobre descripciones de ~100 caracteres es casi una garantía de
`total=0` aunque el artefacto exista y sea el mejor del plano.

Las cuatro variantes anteriores (T91 renombre → `total=1`, T94 fork → `total=0`, T103 un `422`,
T120 dueño en texto libre → `total=0`) son **defectos del índice**. Ésta es un **defecto de quien
redacta la consulta**, y por eso es la más fácil de repetir y la que ningún *workaround* del índice
corrige.

**La cadena que sí funcionó: `topic:` → un repo → `user:<dueño>` → el stack entero.** Ver
Receta 82.

---

## T128 — Un gradiente de licencia puede correr por **capa funcional**, y la pieza agéntica cae del lado cerrado (pase 25, 2026-11-30)

TianGong, 12 repos sondeados y leídos en bytes (banda MIT **1.063-1.077 B**, cuarta confirmación
de T90): **MIT todo lo que *declara* el dato** (`tidas-spec`, `tidas-toolkit`, `tidas-sdks`,
`data`, `pcr`, `docs`) **y todo lo que lo *usa*** (`platform`, `cli`, `mcp`, `foundry`,
`edge-functions`); **sin licencia todo lo que lo *calcula* y lo *gobierna***: `worker` (motor
LCIA + solver), `database` (esquema + RLS), `identity-center` (SSO), `release-workflows`,
`web-portal` — **y `agent-skills`**.

Ejes de gradiente que esta KB ya tenía: *instrumento vs. autoridad legal* (automotive p18),
*mitad del plano / para quién es el software* (energy p21), *tipo de artefacto* (openLCA, este
pase). **Éste es nuevo: declarar vs. calcular-y-gobernar.**

🔴 **Y la asimetría comercial es incómoda, no favorable:** el motor de cálculo **se reescribe**
(álgebra matricial que `brightway2-calc` BSD-3 ya resuelve), pero **`agent-skills` —7★, el más
estrellado de los cinco cerrados— es justo la pieza que convertiría esto en la respuesta agéntica
del plano, y no se puede tomar.** Cuando el gradiente corre por capa funcional hay que preguntar
**qué capa quedó cerrada**, porque «4 de 5 capas son MIT» no dice nada si la cerrada es la que se
vende.

**Las 5 ausencias se confirmaron con dos oráculos** (24 sondas de archivo: 3 ramas × 8 grafías;
más `search/repositories` devolviendo `NOLIC`), por la lección del pase 18 de automotive.

---

## T129 — En computación científica abierta **el copyleft está en la GUI y el motor es permisivo**: segunda confirmación independiente (pase 25, 2026-11-30)

| Plano | Motor | GUI |
|---|---|---|
| Refino / proceso (pase 24) | `CoolProp` MIT, `Cantera` BSD-3, `IDAES` BSD-3, `neqsim` Apache-2.0 | **DWSIM GPL-3.0** |
| ACV / huella (pase 25) | `brightway2-*` **BSD-3** | **activity-browser LGPL-3.0** |

Dos planos, dos comunidades sin relación, dos licencias copyleft distintas, **mismo reparto**. El
pase 24 lo escribió como propiedad del plano del refino; **con la segunda medición pasa a ser una
regla del tipo de software**: en computación científica abierta el núcleo numérico se publica
permisivo para que lo adopten otros proyectos, y la interfaz se protege con copyleft.

**Consecuencia directa, y es la que convierte la regla en dinero:** la capa copyleft es
**precisamente la que un producto no necesita redistribuir**. Se construye sobre el motor
permisivo y la GUI se usa como banco de validación humana, en proceso separado y sin enlazar —
la misma costura que la Receta 80 escribió para DWSIM, ahora reutilizable para `activity-browser`.

---

## T130 — La banda de bytes **no discrimina** para LGPL-3.0: mismo SPDX ID con factor **5,6×** (pase 25, 2026-11-30)

`LCA-ActivityBrowser/activity-browser` → `LICENSE.txt` **7.651 B**.
`merce-fra/PELCA` → `LICENSE` **42.802 B**.
**Ambos `LGPL-3.0`.** La LGPL-3.0 se distribuye o como el fichero corto de *additional
permissions* (que incorpora la GPL-3 **por referencia**) o como el texto concatenado completo.

T118 dijo *«por encima de ~10 KB la banda de bytes ya no discrimina»*; el pase 24 lo endureció a
*«por encima de ~5 KB la banda sólo propone»*. **Esto es el contraejemplo concreto y nominado**: no
es que la banda sea imprecisa, es que **para esta familia no existe una banda**, porque el mismo
identificador tiene dos distribuciones legítimas separadas por 35 KB.

**Bandas que sí se mantienen** (y en este pase se reconfirman): **MIT 1.059-1.176 B** (medidos
1.063-1.131), **Apache-2.0 11.336-11.380 B** (medidos 11.336 `cabestan`, 11.357 `volca`, 11.361
`EcoSphere`), **MPL-2.0 16.725-16.726 B** (nueva, 4 repos). **Regla: la banda sólo es válida para
licencias con un único texto canónico; antes de usarla hay que saber si la familia tiene variantes
de distribución.**

---

## T131 — **T114 revertido en un pase**: el artefacto asiático existe y es el stack más completo del plano (pase 25, 2026-11-30)

El pase 24 cerró con T114: *«los activos están en APAC y el Golfo, la regulación en EMEA, y el
software lo escriben NA, Europa y Brasil — **cero artefactos de origen asiático o del Golfo**»*,
con la reserva de instrumento *«medido sobre el índice de GitHub en inglés»*.

**La reserva era la parte importante.** `tiangong-lca` son **21 repos**, 17 con push en los últimos
6 días, que publican el stack ACV completo de la **Universidad de Tsinghua** —especificación
(TIDAS), base de inventario ILCD de procesos unitarios de China, plataforma, CLI, SDKs y
**servidor MCP**— con región establecida **por evidencia del artefacto (T104)**: página
institucional en `tsinghua.edu.cn`, docs en `docs.tiangong.earth`, servicio en
`lca.tiangong.earth`, y publicación en *Journal of Industrial Ecology* (2026).

**Por qué 24 pases no lo vieron:** no es un problema de idioma del índice —las descripciones de
`tiangong-lca` están **en inglés**— sino de **vocabulario de plano**. La KB nunca buscó ACV
(41 de 44 términos en cero, T123), y sin el término no hay consulta. **El sesgo regional medido en
el pase 24 era en realidad un sesgo de cobertura temática proyectado sobre el mapa**: al faltar un
plano entero, faltaba la región que lo lidera.

➡️ **Regla:** antes de publicar una conclusión *regional* hay que preguntar si el corpus cubre los
**planos** donde esa región es fuerte. Una afirmación del tipo «la región X no produce software»
es, casi siempre, «mi corpus no tiene el plano en el que X produce software».

## T132 — El `total_count` alto puede ser **homonimia con nombres de persona**, y `\b` no la filtra (pase 26, 2026-12-01)

`SAIDI` devuelve **2.194** repos y `SAIFI` **1.839** en la API de búsqueda de GitHub. **Ninguno
de los dos números mide oferta.** *Saidi* y *Saifi* son apellidos: diccionarios de pentesting,
forks de Reddit, conversores de imágenes, carpetas de deberes. Del top-8 por estrellas de ambas
consultas, **un** repo pertenece al plano
([`Top-Dog/SAIDI-SAIFI-Calculator`](https://github.com/Top-Dog/SAIDI-SAIFI-Calculator), 3 ★,
2018, **sin licencia**).

**Por qué es una clase nueva.** Las dos clases previas de falso positivo de la flota se filtran
mecánicamente o se detectan leyendo:

| Clase | Ejemplo | ¿Se filtra? |
|---|---|---|
| Subcadena | `ELD` en `fi**eld**`, `MES` en `ti**mes**` (automotive c19) | **Sí**, con `\b` |
| Apropiación de metáfora | `fleet`, `tachograph` → paneles de agentes de IA (automotive c19) | **No**, hay que leer la descripción |
| **Homonimia con nombre propio** | `SAIDI`, `SAIFI` → apellidos | **No**: el token es **idéntico**, `\b` lo confirma en vez de descartarlo |

⇒ **Un `total_count` nunca es una medida de campo.** La métrica honesta es *«cuántos de los
primeros N son del plano»*, y aquí fue **1 de 16**. El riesgo no es perder tiempo: es
**publicar «campo rico, 4.033 repos»** cuando el campo real tiene un repo abandonado.

## T133 — En una KB en castellano, `\b` **fabrica** coincidencias: el acento rompe el límite de palabra ASCII (pase 26, 2026-12-01)

El censo de anclas midió `\bDEC\b` = **39** menciones, lo que habría descartado el indicador
brasileño **DEC** como «ya cubierto». **Las 39 son la palabra `decía`.** `grep -E` trata la `í`
no-ASCII como separador, así que `dec|ía` y `\bDEC\b` matchea dentro de la palabra.

**El valor real de `DEC` como ancla era 0.** El plano era virgen y el instrumento decía que no.

⇒ **`\b` —la corrección que salvó a `ELD` y `MES` en automotive— es insegura en castellano,
y falla en la dirección peligrosa: infla.** Toda ancla de 2-4 letras en esta KB debe
contra-verificarse **leyendo el contexto** (`grep -oE '.{20}ANCLA.{25}'`), no sólo contando.
Anclas de riesgo conocido en castellano: `DEC` (decía/decidir), `FEC` (fecha/afecta),
`ENS` (ensayo/piensa), `AMI` (amigo), `RED` (red/reducir).

## T134 — Un patrón de licencia nuevo para la flota: **hojas licenciadas, tronco sin licencia** (pase 26, 2026-12-01)

`GRIDAPPSD` (DOE/Battelle, 69 repos) tiene **nueve** aplicaciones con concesión permisiva leída
por bytes (BSD-2, BSD-3, Apache-2.0, MIT, y una permisiva propia de Battelle) y **seis** repos
de plataforma **sin archivo de licencia** — entre ellos los de 61 ★, 34 ★ y 20 ★. Las seis sin
concesión son **exactamente las que hay que desplegar** para correr cualquiera de las nueve.

| Industria / ciclo | Sustrato | Capa de dominio | Forma |
|---|---|---|---|
| healthcare c16, travel c18, education c19 | **permisivo** | **sin licencia** | tronco bueno, hojas malas |
| automotive c19 | MIT (joven) | **AGPL-3.0** (la implementación madura) | gradiente por madurez |
| **energy c26** | **sin licencia** | **permisiva** | **hojas buenas, tronco malo** |

⇒ **Es la peor de las tres comercialmente**, porque en las otras dos el riesgo está en el
componente que **elegís** y aquí está en el que **no podés evitar**. Un repo BSD-2 que sólo
arranca sobre un núcleo sin concesión **no es entregable como stack**: es entregable como
*algoritmo a re-alojar*, y eso hay que presupuestarlo como reescritura de plataforma.

## T135 — «All rights reserved» encabeza tanto una permisiva entregable como una prohibición explícita (pase 26, 2026-12-01)

Dos licencias leídas por bytes en la misma ventana, **ambas con esa frase en la primera línea**:

- [`GRIDAPPSD/ieee-2030_5-server-go`](https://github.com/GRIDAPPSD/ieee-2030_5-server-go)
  (3.049 B `8f3be61e0a8f`): *«Copyright (c) 2026, Battelle Memorial Institute. All rights
  reserved.»* … y después **concede** redistribución, modificación, sublicencia y venta.
  ⇒ **ENTREGABLE** (BSD-2 + cláusula de marca).
- [`guddijon/MSc-Thesis-Veitur-FLISR-supplement`](https://github.com/guddijon/MSc-Thesis-Veitur-FLISR-supplement)
  (858 B `e46206f05b21`): *«© 2027 … All rights reserved»* … datos propiedad de **Veitur
  Utilities**, código *«may not be copied, modified, or used for commercial purposes»*.
  ⇒ **PROHIBIDO**.

El pase 19 de automotive estableció que **la presencia del archivo** no informa en ninguna de
las dos direcciones. Esto baja la lección un nivel: **la frase tampoco.** Un descarte por
`grep "All rights reserved"` tira una permisiva de un laboratorio nacional del DOE.

**Y `NOASSERTION` dio TRES respuestas dentro de una sola organización:** permisiva usable
(las dos Go), **indeterminada** (`CIMHub`: la API detectó un archivo que no se ubica en
4 nombres × 3 ramas, con `/license` → 403), y **prohibida** (la tesis). Sumado a automotive
(BSL-1.1, *all rights reserved* propietaria, propietaria de proveedor) y education (MIT, LGPL):
**la etiqueta acumula ~7 significados en 3 industrias y no sirve ni como *prior*.**

*(Nota menor pero real: la tesis declara **© 2027**, un año de copyright en el futuro a fecha
de este pase — está pre-fechada para su defensa.)*

## T136 — Lo que crea oferta open source no es que el regulador publique, es que publique un **esquema de intercambio obligatorio** (pase 26, 2026-12-01)

El pase 19 de automotive concluyó: *«el formato publicado es el foso, y sólo un formato invita
al open source»* (EMEA publica el fichero **.DDD** → 8 repos permisivos; EEUU publica un
**registro de dispositivos** → nada). **Este pase lo pone a prueba con un contraejemplo y la
tesis falla tal como estaba escrita.**

Cuatro regiones, **un** deber (medir y reportar la continuidad), **cuatro** artefactos
publicados — y **cero** repos en las cuatro:

| Región | Artefacto publicado | ¿Obligatorio? | Repos que lo nombran |
|---|---|---|---|
| North America | **IEEE 1366** (fórmula + umbral TMED), reporte a EIA y a comisiones estatales | sí | **0** |
| EMEA | **RIIO-ED2 Annex F** (CI/CML) + paquetes de reporte | sí, con dinero bidireccional | **0** |
| APAC (India) | **CEA Format 53 / Format 54** | **no — voluntario** | **0** |
| LATAM (Brasil) | **DEC/FEC/DGC** + límites por distribuidora | sí, con compensación | **0** |

**El mecanismo que distingue .DDD de SAIDI no es «publicado o no», es el tipo de artefacto:**

- Un **esquema de intercambio** (.DDD: binario, firmado) lo deben decodificar **idénticamente
  varias partes** —autoridad, operador, fabricante—. Una implementación compartida **le sirve a
  todos** ⇒ los voluntarios la escriben.
- Una **fórmula + un formulario de presentación** los rellena **cada obligado por separado**,
  el número es **adversarial y confidencial**, y las exclusiones son una **defensa**.
  Compartir implementación **no le sirve a nadie** ⇒ nadie la escribe.

**Y la tercera condición la aporta India:** un **formulario voluntario** no produce ni oferta
ni demanda. Format 53/54 existen y están fechados (2026-08-19) y sólo **17 de 72** DISCOM usan
los índices.

⇒ **Tesis refinada:** *la oferta abierta sigue a los artefactos que **varias partes están
obligadas a interpretar igual**, no a los que **cada parte presenta por separado**.*

**Consecuencia comercial directa, y es la más valiosa del pase:** esta capa **no va a ser
commoditizada por open source** —no porque sea difícil, sino porque la estructura del incentivo
lo impide—. Es **permanentemente facturable**, y simétricamente **no se puede arrancar desde un
repo**: hay que construirla. Las 20 implementaciones de FLISR existen porque la **física** de
la restauración es compartida; las 0 implementaciones del indicador faltan porque el **número**
es de cada uno.

## T137 — Un verificador de licencias que **se detiene en la primera coincidencia** falla aunque mire el sitio correcto (pase 27, 2026-12-01)

El pase 19 de automotive dejó dicho que un chequeo de **fichero-en-raíz** se equivoca en las dos
direcciones, y la corrección fue **mirar más nombres y más ramas**. **Este pase demuestra que eso
no basta:** el verificador de aquí miraba raíz, **9 nombres y 2 ramas**, y aun así dio dos
veredictos falsos, porque **cortocircuitaba al primer acierto**.

| Repo | Primera coincidencia | Lo que había detrás | Veredicto correcto |
|---|---|---|---|
| `sbudai/entsoeapi.mcp` | `LICENSE` **43 B** — sólo `YEAR:` y `COPYRIGHT HOLDER:`, **cero concesión** | `LICENSE.md` **1.070 B**, **MIT completo** | ✅ MIT |
| `krose/entsoeapi` | `LICENSE` **47 B** — idem | `LICENSE.md` **1.076 B**, **MIT completo** | ✅ MIT (26 ★) |

**Hay un mecanismo, así que volverá a pasar:** es la convención de **R**.
`usethis::use_mit_license()` escribe el `LICENSE` de dos campos y pone la concesión en
`LICENSE.md`. **Los dos son paquetes R.** Cualquier KB de esta flota que toque el ecosistema R
—estadística, actuarial, salud pública, mercados— va a chocar con esto.

**El fallo no es *dónde* busca el verificador sino *cuándo deja de buscar*.** Y es bidireccional
de una forma nueva: un chequeo por **existencia de fichero** aprueba estos dos (acierta por
suerte); un chequeo por **contenido del primero** los descarta (falla). **El fichero es el mismo
y las dos heurísticas son malas.**

⇒ **Regla:** si el primer fichero de licencia hallado pesa **< ~200 B** o **no contiene cláusula
de concesión** (`Permission is hereby granted` / `Licensed under` / `^GNU GENERAL PUBLIC`),
**no es el veredicto: seguir leyendo la lista completa.**

---

## T138 — T136 es **necesaria pero no suficiente**: la segunda compuerta es el **mecanismo de acceso**, y Brasil es su contraejemplo (pase 27, 2026-12-01)

**T136** (pase 26) concluyó: *«la oferta abierta sigue a los artefactos que varias partes están
obligadas a interpretar igual, no a los que cada parte presenta por separado»*.

**Este plano la confirma donde debía y la rompe donde importa.**

**Confirma:** UFTP es un esquema que **DSO y agregador deben interpretar idénticamente y firmar**
⇒ **tres** implementaciones independientes, **dos permisivas**, la más nueva de hace tres días.

**Rompe:** el **PLD horario brasileño** es, por definición, un número **multiparte** — la CCEE
liquida a **todos** los agentes contra él, nadie lo «presenta por separado» —. T136 predice
implementaciones compartidas. **Lo medido es `CCEE PLD` total=10, CERO licenciados, 0 ★ los diez.**

**La variable que faltaba es con QUÉ se interactúa, y gobierna la TASA DE LICENCIAMIENTO:**

| Interfaz publicada | Qué nace | ¿Se licencia? | Evidencia de este plano |
|---|---|---|---|
| **API consultable + esquema** | una **biblioteca** | **sí, casi siempre** | EMEA: 3 clientes de ENTSO-E, eSett, CEPS/OTE, UFTP ×3 — MIT/Apache |
| **Fichero descargable** | un **espejo** | **no** | Japón/JEPX: 70 repos, y `opendenki/jepx` son **~1,17 GB de volcado sin descripción ni licencia** |
| **Portal con protección de acceso** | un **raspador de circunvención** | **no** | Brasil: `ccee-pld-api-gateway` **dice en su descripción** que usa *«browser automatizado para contornar proteções de acesso»* |
| **Cuenta en PDF/XLS** | un **extractor de PDF** | **no** | India: `tejanshsachdeva/WRPC`, extractor de los PDF del WRPC, hecho en una práctica profesional |
| **Nada legible por máquina** | **nada** | — | Japón/EPRX: `total=0`, con el diseño de productos **más rico** de las cuatro regiones |

⇒ **Tesis de dos compuertas:** *para que exista oferta abierta licenciable, el artefacto tiene que
ser (1) de interpretación multiparte obligatoria **y** (2) accesible por una interfaz
consultable. La primera compuerta crea la DEMANDA de una implementación compartida; la segunda
decide si lo que nace es una biblioteca (reutilizable, y por eso licenciada) o un apaño
(desechable, y por eso nunca licenciado).* **Un espejo, un raspador y un extractor de PDF no son
el activo de nadie, y nadie licencia lo que no es un activo.**

**Consecuencia comercial directa:** en EMEA se **arranca desde un repo**; en Brasil, India y
Japón **hay que construir la capa de acceso** y eso es alcance facturable que no se puede
estimar mirando el conteo de repos. **Diez repos brasileños de PLD no son diez puntos de
partida: son diez pruebas de que el punto de partida no existe.**

---

## T139 — `imbalance` es un **homónimo entre disciplinas** y `\b` no lo filtra (pase 27, 2026-12-01)

Tres capas de falso positivo en una ventana, y **sólo las dos primeras son automatizables**:

1. **Subcadena (se mata con `\b`):** `MARI` daba **137** en esta KB y son `pri`**mari**`a`,
   `secu`**ndari**`a` y `MariaDB` — **con `\b`, 0**: la plataforma mFRR europea no estaba
   mencionada ni una vez. `AMI` **759 → 8** (`ca`**mi**`no`, `exa`**mi**`na`).
   `CIS` **291** es `de`**cis**`ión`.
2. **Autorreferencia:** `DSM` daba **70 → 1 estricto**, y **ese único hit es la propia nota de un
   pase anterior advirtiendo de esta misma trampa** (`repos/foundations.md:2037`). **Segunda KB
   de la flota donde el único hit real de una trampa es el aviso que la documentó** (en
   automotive fue `ELD`).
3. **Homonimia de sentido (NO automatizable):** `imbalance agent LLM` devuelve **16** y son
   **clases desbalanceadas** en *machine learning* — retinopatía diabética, SMOTE, AutoML.
   **`\b imbalance \b` los deja pasar todos.** Igual `balancing copilot` **73** (*load
   balancers*, tesorería) y `flexibility MCP server` **109** (la palabra «flexible»).

**En GitHub, `imbalance` significa por defecto *desbalance de clases*, no desvío de balance
eléctrico.** Es la misma clase de apropiación de vocabulario que el pase 19 de automotive cazó
con *fleet* y *tachograph* → observabilidad de agentes de IA. **No se filtra con expresiones
regulares: se filtra leyendo descripciones, una por una.**

---

## T140 — La capa agéntica de un plano puede **existir y ser una tesis de grado**, y eso cambia la propuesta, no la cancela (pase 27, 2026-12-01)

Esta KB ha medido ceros agénticos en casi todos sus planos. **Aquí no hay cero: hay exactamente
un repo**, [phomarkon/heimdall-src](https://github.com/phomarkon/heimdall-src), **Apache-2.0 con
el apéndice rellenado**, 1 ★, *«verifier-guarded LLM-agent society»* para el mFRR nórdico de 15
minutos — y es una **tesis de grado (BSc) de SDU Sønderborg con Danfoss A/S**.

**Las tres lecturas honestas, en orden:**

1. **No es un punto de partida de código.** 1 ★, 0 forks, un autor doble, sin usuarios. Adoptarlo
   como dependencia sería vender un artefacto académico como producto.
2. **Sí es un punto de partida de ARQUITECTURA, y es la correcta.** Un **verificador que custodia
   a los agentes** es la misma frontera a la que esta flota llegó por otros cuatro caminos
   (education pase 19, automotive pase 19, la regla NERC de *decision support, not autonomous
   controller* citada en el pase 26). **Que un trabajo independiente aterrice en la misma forma
   es evidencia convergente, y eso se puede citar en una propuesta.**
3. **Su existencia prueba que el hueco es de INGENIERÍA, no de viabilidad.** Antes de este pase se
   podía sospechar que nadie había intentado un agente de balance porque no se podía. Alguien lo
   intentó, en el mercado más exigente (15 min, cinco TSO), y produjo algo publicable. **Lo que
   falta no es la idea: es la industrialización.**

⇒ **Regla de propuesta:** cuando la capa agéntica de un plano existe pero es académica, **no se
cita como base ni se ignora: se cita como PRECEDENTE de arquitectura y se presupuesta la
construcción completa.** Es un argumento más fuerte que un cero medido —hay prueba de
concepto ajena— y más honesto que un *fork* —no hay nada que mantener detrás—.


## T141 — `NOASSERTION` puede ocultar una licencia que **no es open source**, y el caso real es BUSL-1.1 (pase 28, 2026-12-02)

La lectura habitual de `NOASSERTION` en la API de GitHub es «no se pudo clasificar, probablemente
una variante permisiva». **Es falsa y el contraejemplo es el repo más estrellado de su
protocolo.** `u9n/dlms-cosem` (124 ★) es **Business Source License 1.1** (5.274 B
`5fdee3ba1e8a`), leído del fichero:

- **Licensor**: Palmlund Wahlgren Innovative Technology AB.
- Concesión por defecto: **uso NO productivo**.
- *Additional Use Grant*: cualquier *Permitted Purpose* **salvo «Competing Use»**.
- *Change Date*: **4 años** desde la publicación → entonces **Apache-2.0**.

BUSL es *source-available*, no open source. Un inventario que agrupe `NOASSERTION` con
«pendiente de revisar» mete esto en la lista de candidatas permisivas. **Regla: `NOASSERTION`
obliga a leer bytes, y el resultado de la lectura puede ser «prohibido», no sólo «otra
permisiva».** Y es la primera licencia **con fecha de conversión** del inventario energético:
su veredicto **cambia con el calendario**, por lo que hay que almacenar la fecha, no sólo la
etiqueta.

## T142 — El campo `license` legible por máquina puede contener **prosa**, y el coste va en la dirección inversa a la habitual (pase 28, 2026-12-02)

`GSA-TTS/usagov-benefits-eligibility` (19 ★, federal de EE. UU.) tiene en `package.json`
línea 5: `"license": "See license in CONTRIBUTING.md"` — **una instrucción para humanos dentro
del campo SPDX**, con **ruta sin cualificar**. El destino existe y dice la verdad, pero está
**fuera de raíz** (`docs/CONTRIBUTING.md` § *Public domain*), igual que la concesión real
(`docs/LICENSE.md`, 1.369 B `832ba2061e56`): **dominio público de EE. UU. + CC0 1.0 mundial**.

Fallan **tres** instrumentos a la vez: la API dice sin licencia, la escalera de nombres en raíz
dice `-NONE-`, y el parser de metadatos obtiene una frase. Sólo el **glob a cualquier
profundidad** encuentra la concesión.

**Lo que lo hace distinto de los defectos ya registrados:** no es la referencia colgante (allí
el destino no existía) ni la plantilla sin titular. Y sobre todo, **el sentido del coste es el
inverso**: el defecto hace que la concesión **más permisiva posible** —dominio público— parezca
**ninguna concesión**. Los defectos de licencia que esta KB venía registrando hacían parecer
permisivo lo que no lo era; **este hace parecer prohibido lo que es libre**, y la clase de
activo que se pierde por falso negativo es la más valiosa: **código federal estadounidense en
dominio público**.

## T143 — El `license.txt` en minúsculas es **convención de ecosistema** (Frappe), no anomalía — confirmado en una segunda industria (pase 28, 2026-12-02)

El pase de educación registró en `frappe/education` una concesión alojada en `license.txt`
**en minúsculas** y lo trató como caso aislado, con la advertencia de que el sondeo por URL
cruda es *case-sensitive*. **Se reproduce ahora en energía, en otra app del mismo ecosistema**:
`navariltd/utility-billing` (75 ★) tiene toda su concesión en `license.txt` minúsculas
(34.523 B `8486a10c4393`, AGPL-3.0).

Dos apps, dos industrias, un ecosistema (Frappe/ERPNext) ⇒ **es convención**. Una escalera de
nombres **sólo en MAYÚSCULAS** declara «sin licencia» la app de facturación de utilities más
estrellada de GitHub. **La escalera debe probar ambas cajas para cada nombre**, y conviene
anotar la convención por ecosistema: en el mundo Frappe, minúsculas.

## T144 — Un `grep` de dominio dentro de un repo se contamina con **el texto de la propia licencia** (pase 28, 2026-12-02)

Midiendo si la app de facturación modela al cliente protegido, `grep -ri protect` devolvió 6
ficheros y **ninguno era del dominio**: **tres eran el texto de la AGPL-3.0** (que usa «protect»
en sus propias cláusulas: *«protect your rights»*, *«Protecting Users' Legal Rights»*,
*«warranty protection»*) y tres eran *route guards* de React (`ProtectedRoute`).

Es el defecto de «la licencia de la dependencia» en versión **intra-repo**: antes el ruido venía
de la licencia de un tercero citada en el README; ahora viene del **fichero de licencia del
propio repo**, que es un texto largo y lleno de vocabulario jurídico genérico —
«protect», «rights», «free», «conditions», «notice», «warranty». **Regla: un censo de dominio
debe excluir `LICENSE*`, `license*`, `COPYING*`, `NOTICE*` y `node_modules` ANTES de contar**, o
medirá la licencia creyendo medir el código. El riesgo es mayor cuanto más copyleft sea el
repo, porque GPL/AGPL son ~18–35 KB de prosa frente a ~1 KB de MIT.

## T145 — Un renombre de organización **mata el índice de búsqueda y no mata las URLs**, y el error es un 422, no un cero (pase 28, 2026-12-02)

El renombre `NREL → NatLabRockies` ya estaba catalogado en esta KB (128 menciones, y el `422`
documentado 35 veces). El incremento medido ahora son las **dos mitades asimétricas**:

- **Las URLs almacenadas sobreviven.** `git ls-remote` de `NREL/resstock` y de
  `NatLabRockies/resstock` devuelven **el mismo HEAD**
  (`33433157aa52d1a97f35b9640bdf7a2c46f5d908`): la ruta antigua resuelve por redirección del
  servidor. **Un enlace viejo no está roto.**
- **El índice de búsqueda no sobrevive, y falla ruidosamente.** `org:NREL` y `repo:NREL/resstock`
  devuelven **HTTP 422 `Validation Failed`** — *un error de validación, no «cero resultados»*.
  Un script que trate cualquier no-200 como «sin resultados» registra un **cero falso** sobre
  **795 repos** del mayor publicador permisivo del sector.
- **El identificador duradero es numérico**: `owner_id = 1906800`, creado 2016-04-11, **estable
  a través del renombre**. El `login` es mutable.

**Regla: indexar por `owner_id` + nombre de repo, verificar por `git ls-remote`, y tratar 422
como «consulta inválida, reintentar con otro nombre», nunca como ausencia.**

## T146 — Los sistemas incumbentes de energía registran **el dinero y el ticket**, nunca al sujeto protegido ni la obligación (pase 28, 2026-12-02)

Esta KB ya había enunciado, en los planos de educación, que los sistemas incumbentes **guardan
el atributo y nunca la obligación**. En energía el resultado es **más extremo: ni siquiera
guardan el atributo.** Medido por bytes sobre el clon de `navariltd/utility-billing` (75 ★, la
app de facturación de utilities open source más estrellada):

| Concepto | Ficheros |
|---|---|
| `vulnerab*`, `hardship`, `moratorium`, `welfare`, `prepaid`, `payment plan` | **0 cada uno** |
| `disconnect*` | 2 — un **valor de desplegable** (`Utility Request Type`) y un `issue_type.json` de demo |
| `arrears` | 2 — **columnas contables** de un informe (`opening_arrears`, `current_outstanding_arrears`) |
| `protect*` | 6 — **ninguno del dominio** (texto de la AGPL + `ProtectedRoute` de React) |

**La morosidad es un número, la desconexión es una opción de un tipo de ticket, y el cliente
protegido no existe como concepto.** Y mientras el lado del *deber* está vacío, el lado de la
*actuación* del mismo plano tiene 121 repos y cinco implementaciones maduras del protocolo que
ejecuta el corte. **El atributo es una columna; la obligación es un flujo con una firma; y aquí
falta hasta la columna.** Corolario regulatorio: el doc. del Consejo ST-8824-2026 (4-may-2026)
pide monitorizar **tasas de desconexión, causas y planes de pago** — es decir, exige reportar
exactamente lo que ningún sistema incumbente modela.

## T147 — El deber que **obliga a publicar un documento** produce código; el que sólo prohíbe, no (pase 29, 2026-12-03)

Retail p23 formuló la regla al revés y la confirmó: una PROHIBICIÓN no genera
artefacto, porque no hay nada que presentar. El almacenamiento geológico es el
caso positivo y lo confirma desde el otro lado: **toda su regulación consiste en
documentos obligatorios con titular nombrado** —solicitud Class VI, plan MRV de
la *Subpart RR*, Área de Revisión, informes anuales de monitoreo, expediente de
cierre y transferencia de responsabilidad—. Y aun así el código abierto que los
produce es **cero**. Conclusión que refina T147 respecto de p23: **el artefacto
obligatorio es condición NECESARIA pero NO SUFICIENTE.** Falta la segunda
condición, que es T148.

## T148 — Donde el regulador publica el RESULTADO y retiene el MODELO, el tooling abierto se vuelve forense, no productivo (pase 29, 2026-12-03)

Las solicitudes Class VI publican calendarios de inyección, ubicaciones de pozos,
rangos de propiedades, definición de pluma y resultados del Área de Revisión, y
**retienen el modelo geocelular y parte de los datos constitutivos**. El único
repo del plano que toca el expediente ([asw84/Permit2Plume](https://github.com/asw84/Permit2Plume),
MIT, 0★) no produce expedientes: **reconstruye** lo que se puede reproducir del
registro público y declara qué tuvo que suponer. Su caso *One Earth* reproduce
76,9 km2 frente a 83 km2 de pluma publicada y 436,4 km2 frente a 461 km2 de
huella de presión. Es decir: **cuando el insumo del deber es privado, el open
source se coloca del lado del escrutinio, no del cumplimiento** — y el
escrutinio no lo paga el obligado. Ésa es la razón económica de que el plano
tenga 0★ en su capa de artefacto.

## T149 — En este plano, madurez y permisividad están **anticorrelacionadas**, y ordenar por estrellas ordena por lo inusable (pase 29, 2026-12-03)

Medido: PorePy 327★ GPL-3.0, GEOS 301★ LGPL-2.1, OPM 184★ GPL-3.0 — los tres con
push el mismo día de la medición, es decir vivos y activos. El permisivo
institucional es **uno**: JutulDarcy.jl, 171★, MIT, también con push ese día. Por
debajo, lo permisivo es 0–2★ o está muerto (el MIT más estrellado del plano,
`yohanesnuwara/carbon-capture-and-storage`, 86★, lleva **5 años 9 meses** sin
push). **Para un estudio de ingeniería la consecuencia es operativa: el ranking
por estrellas de un plano de simulación científica es un ranking de lo que no se
puede incorporar a producto cerrado.** Hay que ordenar por licencia leída y
después por actividad.

## T150 — El acrónimo del plano puede pertenecer **al propio ecosistema de herramientas de IA**, y entonces la consulta se autocontamina (pase 29, 2026-12-03)

`CCS` en GitHub significa **Claude Code Stats**. La consulta `CCS LLM agent`
devuelve `total_count` = 8 y **ninguno de los ocho es captura de carbono**: el
primero es `majiayu000/ccstats` (14★, MIT), un contador de uso de Claude Code.
Tercera colisión catalogada en esta KB tras `imbalance` = clases desbalanceadas
(p27) y el «LCA» del NCBI (p25), pero **cualitativamente peor**: las dos
anteriores colisionaban con otro dominio científico; ésta colisiona con el
tooling de IA que el propio curador usa, de modo que **cuanto más crece el
ecosistema de agentes, más ruido mete en cualquier plano cuyo acrónimo tenga tres
letras**. Regla: ante un acrónimo de 2–3 letras, **leer los N resultados antes de
publicar el N**, y preferir la consulta en palabras completas
(`carbon capture agent LLM` → 0, que es el dato real).

## T151 — Un censo que sólo mira GitHub **subestima los planos financiados por laboratorios públicos** (pase 29, 2026-12-03)

`NRAP-Open-IAM`, el modelo de evaluación integrada de riesgo de almacenamiento
geológico del DOE/NETL, **no está en GitHub**: `github.com/NRAP/OpenIAM` da 404 en
`ls-remote`; vive en GitLab y se distribuye además por el EDX de NETL **bajo
petición por correo**. Es la herramienta de referencia del plano y un barrido de
GitHub la pierde entera. ⚠️ Y su metadato se contradice: la ficha del EDX lista a
la vez BSD-3-Clause y «License Not Specified», así que **no se puede declarar su
licencia sin leer sus bytes, y esos bytes no se leyeron en este pase** (hueco
declarado). Complemento de p26, que halló una organización entera del DOE con 69
repos ausente durante 25 pases: allí el censo no miró; aquí **el censo mira donde
el repo no está**. Para planos con financiación pública hay que barrer también
GitLab y los portales de datos de los laboratorios.

## T152 — El software incumbente modela el objeto físico-económico y **omite el objeto jurídico**, que es el que tiene fecha y titular (pase 29, 2026-12-03)

Pase 28: los sistemas de energía registran **el dinero y el ticket**, nunca al
sujeto protegido ni la obligación. Pase 29, mismo patrón en otro sustrato: los
sistemas de subsuelo modelan **la roca y el fluido**, nunca el expediente. La
lista curada del propio dominio
([Awesome-Carbon-Capture-Monitoring](https://github.com/ishandutta2007/Awesome-Carbon-Capture-Monitoring),
MIT) lo dice por escrito: la contabilidad con ingesta automática y flujos de
divulgación regulatoria «remains primarily commercial territory». **Dos planos
consecutivos, dos sustratos sin relación técnica, un mismo hueco: el objeto
jurídico.** Y el objeto jurídico es el que tiene fecha límite, titular nombrado y
sanción — por eso es el que se puede vender. **FALSADOR REGISTRADO:** encontrar
un repo permisivo y mantenido que genere un plan MRV presentable o una solicitud
Class VI completa. Si aparece, T147–T148 necesitan revisión.

## T153 — `pushed_at` reciente puede ser **un bot de dependencias tapando un repo abandonado**, y el diagnóstico es el censo de ramas (pase 30, 2026-12-04)

El pase 8 estableció que `pushed_at` diverge del último commit. T153 añade **la causa, el
instrumento y el límite del instrumento**.

**La causa:** `pushed_at` es un atributo de **todo el repositorio**, no de la rama por defecto. Un
bot tipo **Renovate o Dependabot** que empuja ramas `renovate/*` mantiene el repo «empujado hoy»
indefinidamente mientras el trabajo humano está parado. Caso medido: **`project-origin/registry`,
`pushed_at` 2026-12-04 (el día del pase) y `main` detenido en el commit `f3028369` del
**2025-09-22** — **14 meses** — cuyo mensaje es `Update project-origin/.github digest to ff0fbbb
(#728)`, es decir **un bump de bot, no trabajo humano**. De sus **17 ramas, 10 son `renovate/*`**.
Segundo caso: `energywebfoundation/origin`, **34 ramas de bot de 69**.

**El instrumento, barato y aplicable a las doce industrias:**

1. `git ls-remote --symref URL HEAD` → cuál es la rama por defecto (no asumir `main`).
2. `git clone --bare --depth 1 URL` (`--filter=blob:none` si es grande) → **fechar esa rama**.
3. `git ls-remote --heads URL | grep -cE 'renovate/|dependabot/'` contra el total → proporción de bot.

**El límite, y hay que decirlo porque si no el instrumento se usa mal:** el censo de ramas
**explica** la divergencia, no la **detecta**. `transition-zero/tza-google-cfe` tiene **12 meses de
divergencia y CERO ramas de bot**. Lo que detecta es siempre el paso 2 — **fechar la rama por
defecto**. El control positivo: `singularity-energy/open-grid-emissions`, 31 ramas, **0 de bot**,
commit de ayer. **Un repo con `pushed_at` de hoy, rama por defecto de hace un año y mayoría de
ramas de bot está abandonado con un robot encima.**

## T154 — El aviso de obsolescencia vive **donde renderiza la documentación, no donde lee la API** (pase 30, 2026-12-04)

`energywebfoundation/origin`: **MIT, 109★, 60 forks, `archived=false`**, descripción **en presente**
(«Origin **is** a set of toolkits…»), y un README en el que `deprecat`, `archiv`, `no longer`,
`sunset`, `discontinu` y `not maintained` dan **cero apariciones** (medido). Sin embargo
`docs/index.md`, línea 5, contiene una admonición de MkDocs:

> `!!! important "Origin has been replaced by Green Proofs"` — *«New implementations should use
> Green Proofs going forward; this documentation is retained for reference only.»*

y su último commit (2026-08-10) se titula `Update documentation to reflect Origin replacement`.

**Los cinco indicadores baratos —`archived`, descripción, README, estrellas y `pushed_at`— dicen
los cinco que el repo está vivo, y el repo está formalmente sustituido.** La admonición `!!!`
renderiza en el sitio de documentación y **es invisible para la API de GitHub**.

**REGLA: un barrido de ciclo de vida tiene que leer la página de aterrizaje de la documentación
(`docs/index.md`, `docs/README.md`, `index.rst`, la raíz de MkDocs/Sphinx), no sólo README +
`archived` + `pushed_at`.** Corolario comercial: **el sucesor puede no ser open source.** Aquí
Green Proofs es un producto, y su único SDK abierto (`energywebfoundation/worker-contract`, MIT)
lleva parado desde **2023-10-04**. Y nota de la casa: `origin` era **el único MIT** entre los diez
repos más estrellados de una organización que es **GPL-3.0 por defecto** — y es justo el que quedó
«sólo para referencia».

## T155 — ★★★ El primer plano de esta KB donde **el código llegó antes que la obligación y la obligación no llegó** (pase 30, 2026-12-04)

Esta es la tendencia central del pase y **corrige la regla que la flota traía de retail 23 y
enterprise 36**, en vez de confirmarla.

La regla heredada decía: *«el deber que obliga a publicar un artefacto produce código, y recluta a
la parte que debe PROCESARLO»*. El plano del certificado granular es el **caso de control que
faltaba**: aquí el artefacto es perfecto para la regla —legible por máquina, con titular, con hora,
con un acto de cancelación— **y la obligación de usarlo en forma horaria no ha llegado en ninguna
región salvo China**. El resultado es medible en el estado de los repos:

| Quién construyó | Artefacto | Estado medido hoy |
|---|---|---|
| **El comprador voluntario** (Google + Quinbrook financian a FEA) | `granular_certificate_registry` | **VIVO**, commit 2026-10-23, conforme a EnergyTag v2 |
| **El TSO** (Energinet) | `project-origin/*` | **`main` congelado 14 meses** bajo ramas de bot |
| **El consorcio de estándares** (OpenEAC Alliance) | `open-eac-alliance` | **ARCHIVADO** (2026-11) |
| **El ecosistema blockchain** | `blockchain-carbon-accounting` (220★) | **ARCHIVADO** |
| **La fundación sectorial** (Energy Web) | `origin` (109★, MIT) | **Sustituido por un producto** |

Y en el lado de la demanda regulatoria, **la señal se retiró o se aplazó en tres de las cuatro
regiones** (detalle y fuentes por región en `intel/market.md`): el **GHG Protocol** sometió a
consulta el *matching* horario y la *deliverability* y **ambas propuestas fueron rechazadas por
mayoría de los consultados**; el acto delegado **RFNBO** de la UE mantiene el horario para **2030**
pero con propuestas sobre la mesa para llevarlo a **2036, 2038 o 2040**; **EE. UU.** conserva el
horario de **45V en 2030** pero cerró la ventana de inicio de construcción a **2028**. **La
excepción es China, el único sitio donde el certificado pasó a ser obligatorio** (Orden nº 42,
desde el **1-ago-2026**, con el GEC como prueba única de cumplimiento).

**FORMULACIÓN NUEVA PARA LA FLOTA: CUANDO EL ARTEFACTO TODAVÍA NO ES OBLIGATORIO, QUIEN CONSTRUYE
NO ES EL REGULADOR NI EL OBLIGADO, SINO EL COMPRADOR VOLUNTARIO — Y ES LO ÚNICO QUE SOBREVIVE.**
El mecanismo es el mismo de siempre (incentivo operativo repetido), pero el titular cambia: el
comprador corporativo que quiere afirmar «consumo limpio por horas» tiene una razón **comercial**
recurrente, mientras el TSO y el consorcio de estándares construyeron **en previsión de una norma**
y, al no llegar, dejaron de pagar el mantenimiento. **Esto explica por qué en este plano la
madurez y la vitalidad están en el repo de 13★ y no en el de 220★.**

**FALSADOR REGISTRADO, y es comprobable con una sola consulta:** si el GHG Protocol adopta el
*matching* horario en su revisión (consulta referida a 2027 y norma ISO conjunta referida a 2028),
**`project-origin/registry` volverá a mover `main` y los dos repos archivados serán bifurcados de
vuelta a la vida**. Si eso ocurre, T155 cae y vuelve a regir la formulación de enterprise 36. **El
indicador a vigilar es la fecha del último commit de `main` de `project-origin/registry`, hoy
2025-09-22.**

## T156 — Un plano con **vocabulario de siglas** es un plano con el censo roto por defecto (pase 30, 2026-12-04)

Cuarto homónimo **del mismo plano**, algo que no había pasado antes en la flota: las siglas propias
del plano están **todas** tomadas por otros dominios.

| Sigla del plano | Total en GitHub | Qué es en realidad |
|---|---|---|
| `I-REC` | **44.034** | `IDCardRecognition`, `IndexableRecyclerView`, `InboxRecyclerView`, `IQAudioRecorderController` — **widgets Android y grabadoras de audio** |
| `EECS` | **37.858** | El **departamento** de Electrical Engineering and Computer Science (`eecs489`, `cs-video-courses` con 85.117★) |
| `energytag` | 29 | Casi limpio, pero incluye **el feed de actualizaciones de un software de DJ** (`energytaggerdj-updates`) |
| `green proofs` | 369 | `nanobrew` (gestor de paquetes de macOS, 1.169★), `redproof`, `ushell-skill` (Unreal Engine) |

Las sondas que **sí** funcionan son **frases de varias palabras**: `"granular certificate"` (52,
limpio), `"energy attribute certificate"` (58, limpio), `"guarantee of origin"` (116, limpio).

**REGLA, que generaliza la de enterprise 36 («usar el término no ambiguo como sonda de control»):
cuando el plano se nombra con siglas, NINGUNA sigla sirve como sonda. La sonda tiene que ser la
frase desarrollada, y los aciertos se MUESTREAN, nunca se cuentan.** En este pase la regla evitó un
error concreto y grave: el censo interno de la KB daba **`REC` = 22 apariciones**, y al muestrearlas
**las 22 eran homónimos** («reciben», «Reconfiguración», «recomendación», «forecasting»,
«precedente», «rectificada», «receipt»). **Contarlas habría declarado cubierto un plano que estaba
en cero.** Serie completa de la flota: retail 23 (`tenan`), enterprise 35 (`egress`), enterprise 36
(`GloBE`), energy 29 (`CCS` → *Claude Code Stats*), **energy 30 (cuatro siglas en un solo plano)**.

## T157 — ★★★ El software abierto de un deber probatorio aparece donde el verificador es **el cliente**, no donde es el regulador (pase 31, 2026-12-04)

Es el hallazgo de fondo del pase 31 y es reutilizable en las doce industrias de la flota.
Dos regímenes, mismo objeto físico —un cargador público—, resultado opuesto en software abierto:

| Régimen | Qué exige | ¿A quién se le debe la prueba? | Repos abiertos medidos |
|---|---|---|---|
| **23 CFR 680** (EEUU) | un **número**: >97 % de uptime por puerto | **al regulador** | **0** |
| **Eichrecht** (Alemania) | un **artefacto firmado que el conductor pueda verificar él mismo** | **al cliente final** | **14**, incluida una familia de 7 mantenida el mismo día |

**La diferencia no es tamaño de mercado, PIB ni madurez: es quién verifica.** Cuando el
verificador es el regulador, una hoja de cálculo interna satisface el deber y el software se queda
privado. Cuando el verificador es el cliente, **hace falta una herramienta distribuible** — y eso
es lo que se publica en abierto. **Regla de prospección: ante un plano regulatorio nuevo, antes de
censar GitHub, pregúntate a quién se le debe la prueba. Si es al regulador, espera cero y no lo
leas como inmadurez del sector.** Refina T37 (convergencia en «acceso condicional») añadiendo el
eje del destinatario de la prueba, y da la causa que T30 dejó sin explicar.

## T158 — Una constante de licencia sin su receta de normalización **no es comparable entre pases** (pase 31, 2026-12-04)

El pase 24 de automotive publicó un cuerpo MIT normalizado de **1.020 B / `fe2a9817987f`** y un
Apache de **9.129 B / `59d8f0ba87ad`**. En este pase:

- **El MIT replicó exactamente, 7 ficheros de 7**, con cinco tamaños crudos distintos
  (1.050-1.090 B) → **1.020 B / `fe2a9817987f`**. **Y la receta se recuperó**: hay que quitar la
  línea `Copyright`, **quitar también la línea de título `MIT License`** y colapsar el espacio en
  blanco. El paso del título vale **12 bytes** y era el que faltaba. Sin él sale
  **1.032 B / `7c9b48b52dec`**; borrando todo el espacio en blanco sale **859 B / `eaf9b7a559ea`**.
  **Tres recetas razonables, tres constantes, un solo texto.**
- **El Apache NO se pudo reproducir** con tres recetas, y **no porque el texto esté modificado**:
  con control positivo externo de `kubernetes/kubernetes` y `apache/kafka` —cuyo Apache nadie
  discute— el cuerpo normalizado sale **idéntico en 5 de 5** (**9.007 B / `f87b9863f290`**).
  El texto es canónico; **la discrepancia es 100 % de receta**.

**Formulación: la INVARIANCIA del cuerpo normalizado es real y ha replicado en siete industrias;
el VALOR de la constante es propiedad de la receta, no del texto.** Publicar la constante sin sus
pasos produce **falsos positivos de «cuerpo reescrito»** — exactamente el diagnóstico que el pase
24 usó para acusar a un repo de Apache alterado. **Desde este pase, toda constante de licencia de
esta KB se publica con sus tres pasos de normalización al lado.**

## T159 — El campo `size` de la respuesta de búsqueda detecta el **repositorio descrito y no commiteado**, gratis (pase 31, 2026-12-04)

Clase de artefacto nueva para esta KB, y distinta del «catálogo de agentes fabricado en serie» del
pase 30 (allí había código real con `tests/`): aquí **no hay nada**.
`laporte-0/EV_Charging_RAG_Assistant` se indexa con una descripción de **232 caracteres** que
nombra FastAPI, Elasticsearch, Azure AKS, Terraform, Helm y Argo CD, aparece en la misma página de
resultados que el código real, y **`git ls-remote` devuelve CERO REFS: el repositorio no tiene ni
un commit.** La descripción es el artefacto completo.

**El instrumento es barato y viaja dentro de la propia respuesta de `search/repositories`: el
campo `size` vale 0.** No hace falta una segunda llamada. Tasa medida de `size=0` por consulta en
este plano: `ocmf` 3/33 (9 %), `charger uptime` 2/32 (6 %), `afir charging` 1/6 (17 %),
`eichrecht` 0/12. **Filtrar `size==0` en el censo, siempre.**

Corolario de diagnóstico, con una autocorrección fechada detrás: **`git ls-remote --symref <repo>
HEAD` no emite línea `ref:` para un repo vacío**, y eso se confunde con un repo inexistente.
En este pase se anotó primero «repo muerto» y era falso — `git ls-remote` plano resuelve 3 de 3
reintentos. **Un `--symref` vacío diagnostica *repo sin commits*, no *repo ausente*; y un solo
fallo de `ls-remote` no prueba ausencia: hay que reintentar.**

## T160 — Tercer modo de fallo del descubrimiento: la **granja de nombres cortos**, que cae justo sobre el caso que la regla `topic:` daba por seguro (pase 31, 2026-12-04)

La regla del pase 24 de automotive decía: usa `topic:` cuando la etiqueta es un **acrónimo de
dominio**; desconfía cuando es una **palabra común con homónimo técnico**. Este pase encuentra un
tercer modo que **ataca el caso «acrónimo», el que la regla declaraba fiable**: un acrónimo
**corto (≤4 caracteres)** es terreno de **okupación de nombres**.

| Canal | total | Granja | % |
|---|---|---|---|
| `ocmf` (acrónimo desnudo, texto libre) | 33 | **14** | **42 %** |
| `open charge metering format` (desplegado) | 9 | 0 | **0 %** |
| `topic:ocmf` | 6 | 0 | **0 %** |
| `topic:eichrecht` | 12 | 0 | 0 % |
| `topic:ocpp` | 322 | 0 | 0 % |

La firma es un **triple** y ninguna de sus patas basta sola: nombre = acrónimo + 1-4 letras
aleatorias (`ocmfc`, `ocmfj`, `ocmfo`, `ocmft`, `ocmfh`, `ocmfqg`…), **propietario desechable**, y
descripción **exactamente `content`** en 6 de los 14. **No son repos vacíos: cargan 1,6-8,6 MB** —
GitHub como almacenamiento, indexado bajo el acrónimo del plano. **Las estrellas no los filtran
(todos 0★) y `size` tampoco (son grandes).**

**Y a esto se añade un cuarto modo, el más barato de todos y el que casi mató este plano antes de
empezar: el acrónimo como substring de una conjugación española.** El censo de ancla de esta KB
con `grep -ri afir` dio **91 aciertos** y habría declarado el plano «ya cubierto»; con `-w` dio
**0**. Los 91 eran `afirmación`, `afirmar`, `afirma`, `afirmaciones`… Igual `NEVI` (raw 1 /
word 0), y en GitHub `NEVI reporting` devuelve `sales-nevigator-dashborad` e
`IMF_St_Kitts_Nevis_Analysis`. **REGLA: el censo de ancla de una KB en castellano se corre SIEMPRE
con `-w`. Es la primera vez que el instrumento de autodefensa de esta KB falla, y falla hacia
descartar lo virgen, que es el peor sentido.**

## T161 — La prueba técnica de contratación como contaminante de corpus, y cae sobre la métrica central del plano (pase 31, 2026-12-04)

`charger uptime` devuelve **32 repos** y **18 (56 %) son la misma prueba técnica de empleo** —el
*coding challenge* «charger uptime» de Electric Era— subida por 18 candidatos distintos. Otros 2
son homónimo de dominio (`charger` = cargador de móvil) y 2 tienen `size=0`. **Señal real ≤10.**

Lo que lo hace más que anécdota: **el enunciado de esa prueba es literalmente el deber de
23 CFR 680** («calcula el uptime de una estación a partir de informes de disponibilidad»).
Es decir, **el único lugar donde el cálculo del plano está implementado dieciocho veces es una
entrevista de trabajo, y en el mundo regulado hay cero productores**. Un censo ordenado por
estrellas o por recencia leerá 18 copias de un ejercicio como «la comunidad del plano».

**Regla: cuando una consulta devuelve muchos repos con el mismo nombre canónico y 0★, mira si el
nombre es el de un enunciado de entrevista antes de contarlos como adopción.** Los marcadores
fueron `coding-challenge-*`, `*-main` (copia del zip descargado) y el nombre de la empresa dentro
del repo.

## T162 — **El software sigue al ESQUEMA, no al deber y tampoco al canal** (pase 32, 2026-12-05)

Hallazgo central del pase, y **adjudica entre dos reglas que la flota tenía en conflicto.**
Medido en el plano del certificado de eficiencia energética del edificio, en tres capas:

| | Deber legal | Canal de datos | Esquema publicado | Oferta abierta medida |
|---|---|---|---|---|
| **UE-27** | **sí**, con fecha vencida | no (las bases del art. 22 no existen) | no | **cero** |
| **Reino Unido** | **sí** | **sí, el mejor del mundo**: ~23-30 M certificados, volcado ~5,6 GB, API, OGL v3.0 | no | **10 repos, máximo 7 ★** |
| **Chile** | **sí**, obligatorio 05-10-2025 | no | no | **3 repos, 0 con ≥10 ★** |
| **Brasil** | **sí**, Res. CGIEE 4/2025 | no | no | **0 repos** |
| **Australia** | **sí** (CBD, oficinas ≥1.000 m²) | no | no | **0 del plano** |
| **Japón** | parcial (努力義務) | no | no | **0 repos** |
| **EEUU** | **NO hay deber nacional** | no hay registro nacional | **sí: `HPXML`** | **70 ★ / 44 ★ / 13 ★ / 9 ★ / 4 ★ + 134 ★ agénticos** |

**N144 del pase 25 de `automotive` concluyó que «la oferta sigue al CANAL, no al deber».
Aquí el canal existe, es abierto, es de treinta millones de registros, y NO PRODUJO OFERTA.**
Lo que produjo oferta fue un esquema de intercambio sin ninguna ley detrás.
==> **Se refina N144 y se promueve la regla de `technology` 22 («sin esquema no hay código») a
dominante: UN DEBER LEGAL CREA EXPEDIENTES; SÓLO UN ESQUEMA PUBLICADO CREA SOFTWARE.** Para un
regulador: **especificar el esquema vale más que ordenar el registro.** La EPBD ordenó 27
registros y **no ordenó ningún esquema**, y seis meses después del plazo no hay nada que comprar.

⚠️ **Cautela de atribución, declarada:** la oferta norteamericana del esquema **es
institucional, no de mercado** — sale de dos laboratorios nacionales (`NatLabRockies`, `LBNL`,
`hes-pnnl`) y de Recursos Naturales Canadá. **Es la regla T47 de esta KB otra vez** (cuando la
oferta esperable es investigación aplicada, buscar la institución). El esquema creó el software;
**el que lo escribió cobra de un presupuesto público, no de un cliente.**

## T163 — ***!!! Contaminación de corpus a escala industrial: una granja de 2.172 servidores MCP apuntada exactamente a la pregunta de esta KB !!!*** (pase 32, 2026-12-05)

`pipeworx-io/mcp-uk-epc` es **MIT** (1.070 B `42501667035e`) y se llama *«UK Energy Performance
Certificate (EPC) register MCP»*: el hallazgo perfecto. **Su propietario tiene 2.172
repositorios**, todos `mcp-*`, uno por fuente de datos pública, **20-22 KB** cada uno,
creados **en ráfagas de un día** (8 de los 10 últimos el 2026-12-04), autodescritos
`fleet #3270` / `#5149` / `#5150`. Vecinos: `mcp-sipri-arms-transfers`, `mcp-pt-law`,
`mcp-es-tc-case-law`, `mcp-be-justel`, `mcp-paraguay-dnit-ruc`.

**No es ruido de homónimo** (que es accidental y se reconoce por ser de otro dominio): **es un
generador de falsos positivos CONSTRUIDO sobre el patrón de búsqueda de esta KB** — «¿existe un
agente/MCP para este registro?». Emitirá el nombre perfecto en todos los planos futuros de todas
las industrias.

> **DETECTOR, tres campos que vienen gratis en la respuesta de `search/repositories`:
> (1) nº de repos del propietario, (2) `created_at` agrupado en un solo día, (3) `size` de
> 20-22 KB.** Es la extensión de **T159** (pase 31: `size` detecta el repo *descrito y no
> commiteado*) — el mismo campo detecta ahora el *generado en serie*. Y es un orden de magnitud
> peor que **T160** (la granja de nombres cortos, 42 % de un acrónimo): **esta no tiene techo.**
> **Segunda granja, micro:** `neoagentic-ship-it`, 6 repos creados en 48 h, 2-6 KB, 0 ★.
> ==> **La capa agéntica sobre el registro de certificados no es «uno»: es CERO, y sólo se ve
> tras desmontar dos granjas. UN 0 ★ CON EL NOMBRE PERFECTO ES HOY MÁS PROBABLEMENTE COSECHA
> QUE HALLAZGO.**

## T164 — ***!!! El renombrado de una organización puede llegar al TEXTO DE LA CONCESIÓN y llegar DESIGUAL: decimoséptima forma de defecto de licencia !!!*** (pase 32, 2026-12-05)

La migración `NREL` → `NatLabRockies` **estaba hecha en esta KB** (2 URLs `NREL/` en 26.722
líneas, ambas resuelven por redirección, comprobado con `git ls-remote` en los dos *slugs*).
**El defecto no estaba en las URLs: estaba en los bytes.** Cinco repos de la misma organización
dan cinco textos de licencia distintos y **dos titulares corporativos**:
`EnergyPlus` 3.169 B `6056c6243093` → *Board of Trustees of the University of Illinois*;
`OpenStudio` 2.624 B `25ae267f7da9`, `OpenStudio-HPXML` 2.000 B `3647cecee891` y
`hpxml_version_translator` 1.485 B `a130ef483006` → *Alliance for **Energy Innovation**, LLC*;
`OpenStudio-HPXML-Calibration` 1.986 B `722cc3f31a60` → *Alliance for **Sustainable** Energy,
LLC*. **Los dos últimos son del mismo stack, se componen en el mismo build, y no los concede la
misma persona jurídica.** Cola: el fork de 2017 `rubythonode/hescore-hpxml` dice
`Allliance for Sustainable Energy` — **tres `l`**, nueve años publicada.

**Distinta de las formas previas:** no es copyleft oculto (pases 28-30), ni ELv2 tras nombre
open-source (`automotive` 25), ni disyunción aplanada (pase 31). **Es no saber a quién se le pide
permiso.** ==> **Para componer dos repos de una misma organización, leer LOS DOS ficheros de
licencia, no la organización.** ⚠️ **No se afirma** si las dos Alliance son la misma entidad
renombrada: los bytes sólo prueban que los textos difieren. **Una consulta al registro
corporativo lo cierra y no se hizo.**

## T165 — **Una constante normalizada sólo vale junto al filtro que la produjo** (pase 32, 2026-12-05)

Catorce ficheros MIT independientes de este plano, normalizados con el filtro de esta KB
(quitar `>` de blockquote, las tres variantes de título y la línea de copyright, colapsar
espacios): **1.020 B `fe2a9817987f`, 14 de 14, sha idéntico, y las 14 contienen `in all
copies`.** El pase 31 ya había publicado ese mismo valor sobre repos OCMF: **17 avistamientos en
dos planos distintos de esta KB.** En bruto, las mismas 14 van de **1.065 a 1.101 B** — 36 B de
dispersión que es **enteramente** la línea de copyright más la variante de título.

El pase 25 de `automotive` publicó, con otro filtro, un cuerpo normalizado de **870 / 874 B** en
cuatro valores y **cuatro de quince omitiendo `all`**. ***No se declara refutado: se declara
INCOMPARABLE. 870 y 1.020 difieren en 146 B, lo que prueba que los dos filtros no quitan lo
mismo, y ninguno de los dos resultados es evidencia contra el otro.*** ==> **PUBLICAR EL FILTRO
CON LA CONSTANTE O NO PUBLICAR LA CONSTANTE.** Corolario que corrige el instrumento (6) de
`automotive` 25: **el sha de licencia es detector de clones SÓLO EN BRUTO** — normalizado vale
`fe2a9817987f` para los 14 y no distingue nada. **En bruto sí disparó:**
`centrefornetzero/epc-ppd-address-matching` y `epc-england-wales-parquet` comparten
1.076 B `62400e704230`, una concesión en dos repos, con los nombres `LICENSE` y `LICENCE`.

## T166 — **La hermana de un byte de Apache-2.0 es una constante replicada, y las dos variantes se midieron en la misma pasada** (pase 32, 2026-12-05)

`automotive` 25 encontró en `traccar/traccar` un `Apache-2.0` de **11.358 B `cfc7749b96f6`**
contra el canónico **11.357 B `c71d239df917`** (una línea en blanco inicial de diferencia).
`shahvatsalofficial/WattSutra-AI` da **exactamente 11.358 B `cfc7749b96f6`** — otro autor, otra
industria, otro continente — **y el control positivo de este mismo pase (`apache/.github`)
devolvió exactamente 11.357 B `c71d239df917`.** Las dos variantes, lado a lado, en una sola
pasada. **No es accidente: son dos ficheros Apache-2.0 en circulación.**
Y en copyleft el mismo fenómeno: **`AGPL-3.0` tiene ya TRES tamaños y dos están a UN BYTE** —
34.353 B `cf968c541adc` (`fleetbase`), 34.522 B `20b067f86de3` (`education` 25), **34.523 B
`8486a10c4393`** (este pase, dos avistamientos). ==> **El tamaño no identifica la licencia ni en
permisivo ni en copyleft. Comparar el sha.** (`GPL-3.0` **35.149 B `3972dc9744f6`**: sexto y
séptimo avistamiento, séptima industria — esa sí es sólida.)

## T167 — **Cuatro homónimos nuevos, y dos de ellos habrían hecho descartar el plano por «no virgen»** (pase 32, 2026-12-05)

1. ***`EPC` censado con `-i` da 49 apariciones en esta KB y con `-w` da UNA***, y esa única es
   *Engineering-Procurement-Construction* (`NLRWindSystems/ORBIT`). Las otras 48 estaban dentro
   de **nombres de usuario de GitHub** (`jessepcc`).
2. ***`ENCE` con `-i` da 115 y con `-w` da CERO***: todas dentro de `licencia`, `licence` y
   `evidencia`. **Es el caso más puro de la regla de `retail` 26** (lo que predice la colisión no
   es la longitud del acrónimo sino su contención como subcadena en una palabra común del idioma
   del corpus) — **y esta KB es en español, donde `ENCE` es inutilizable como término de censo.**
3. **`EPBD` en GitHub devuelve, en las dos primeras posiciones, física del ADN**: el modelo
   *Extended Peyrard-Bishop-Dauxois* (`lanl/EPBD-BERT` 8 ★, `lanl/pyDNA_EPBD` 4 ★,
   **de Los Álamos**). El acrónimo de la directiva europea de edificios colisiona con un modelo
   de dinámica del ADN.
4. **`NABERS` devuelve 718 repos y ninguno del plano**: NAB (National Australia Bank,
   `nab-export`, `omnipay-nabtransact`), **NAb-seq** (secuenciación nanopore de anticuerpos),
   el verbo inglés *to nab*, `ps4_ioctl_nabber` y el dataset NAB de detección de anomalías.
   **La consulta acotada `NABERS energy rating building` devuelve CERO.** El esquema insignia de
   calificación de edificios de Australia no tiene un solo repositorio.

5. ***!!! Y EL QUINTO MORDIÓ A MI PROPIA HERRAMIENTA DE CONTROL DE CALIDAD, QUE ES EL CASO MÁS
   INSTRUCTIVO DE LOS CINCO: el detector de *placeholders* con que verifiqué mis 1.238 líneas
   antes de publicar devolvió **19 falsos positivos**, y los 19 eran la palabra española
   **`todo` / `todos` / `todas`** capturada por el patrón `\bTODO\b` en modo insensible a
   mayúsculas. Pasarlo a sensible a mayúsculas **dejó UNO**, porque esta KB usa MAYÚSCULAS como
   énfasis y la línea decía `TIENE TODO EL SOFTWARE DEL PLANO`. ==> **EN UN CORPUS EN ESPAÑOL
   CON ÉNFASIS EN MAYÚSCULAS, EL TOKEN `TODO` ES INDETECTABLE COMO MARCADOR DE PENDIENTE EN LAS
   DOS DIRECCIONES. HAY QUE EXIGIR LA SINTAXIS DEL MARCADOR (`TODO:`, `TODO(`), NO LA PALABRA.**
   Y la lección general, que es la que la flota debe heredar: **la regla de homónimos no se
   aplica sólo a los términos que se buscan — SE APLICA A LOS PATRONES DE LAS HERRAMIENTAS DE
   VERIFICACIÓN. Un linter heredado de un corpus en inglés produce ruido o falsos negativos en
   uno en español, y el modo de fallo peligroso es el segundo.** !!!***

==> **REGLA DE MÉTODO QUE ESTE PASE CASI PAGA CARO: EL CENSO DE VIRGINIDAD DE UN PLANO HAY QUE
HACERLO CON `grep -w`, NO CON `grep -i`. Con `-i`, `EPC` (49) y `ENCE` (115) habrían declarado
este plano ocupado y se habría saltado un plano virgen entero.** Serie: `retail` 23, `enterprise`
35/36, `media` 72/74, `retail` 26, `travel` 39/40, `technology` 22/23/24, `education` 25,
`automotive` 25, **`energy` 32 (EPC / ENCE / EPBD=ADN / NABERS=banco NAB)**.

## T168 — **La UE ordenó 27 registros, no ordenó ningún esquema, y seis meses después del plazo está en infracción con los 27** (pase 32, 2026-12-05)

Cronología, toda de fuente secundaria nombrada ⚠️ (no se alcanzó texto primario — ver nota de
canal): la EPBD refundida **(UE) 2024/1275** fijó transposición el **29-05-2026**, y su
**art. 22** exige **bases de datos nacionales de prestación energética de edificios en pie para
esa misma fecha**, plazo que la guía de la Comisión describe como **no aplazable** para las
obligaciones de control independiente. El **15-07-2026 la Comisión envió cartas de
emplazamiento a los 27 Estados miembros** por no haber transpuesto plenamente; dos meses para
responder, y después dictámenes motivados. Antes, en **marzo de 2026**, 19 Estados habían
recibido emplazamiento por el borrador del Plan Nacional de Renovación de Edificios (plazo
31-12-2025). ⚠️ **Matiz que no se oculta:** la infracción es por transposición/notificación
**incompleta**, no por inacción total; varios Estados tienen transposición parcial.

**Oferta abierta medida para construir esas 27 bases de datos: CERO.** Y las otras dos piezas que
la directiva nombra: `building renovation passport` **3 repos / 0 con ≥10 ★**,
`smart readiness indicator` **5 / 0**. **Las tres piezas nombradas por la directiva suman ONCE
REPOSITORIOS EN EL MUNDO Y NINGUNO LLEGA A 10 ★.**
==> **Es el mayor hueco mandato-fechado-a-oferta que esta KB ha medido en el plano del edificio,
y es la confirmación de T162 por el lado negativo: se ordenó el registro sin ordenar el esquema.**

## T169 — **Segundo pase consecutivo en que la especificación normativa del plano es un repo muy estrellado y SIN LICENCIA** (pase 32, 2026-12-05)

[hpxmlwg/hpxml](https://github.com/hpxmlwg/hpxml) — **44 ★**, el esquema del que cuelga **toda**
la oferta del plano — **no tiene fichero de licencia: 0 de 17 nombres probados.** El pase 31
encontró exactamente lo mismo en la norma del punto de recarga. **Dos planos independientes, dos
veces el mismo patrón: el artefacto que genera el ecosistema es el que no se puede
redistribuir.** ==> **Promovido de anécdota a patrón: en un plano regulado, COMPROBAR LA LICENCIA
DEL ESQUEMA ANTES DE LA DE LAS IMPLEMENTACIONES.** Y el recordatorio de lista corta: la concesión
de `LBNL-ETA/EnergyPlus-MCP` (**134 ★**) vive en **`License.txt`** — con una lista de 7 nombres,
el artefacto agéntico más importante del plano se publica como *sin licencia*.

## T170 — 🔢 **Integridad de contadores de esta KB: 9 colisiones en `intel/trends.md` y 6 en `compose/patterns.md`, declaradas y NO renumeradas** (pase 32, 2026-12-05)

Auditoría hecha **antes** de escribir, contando **números distintos a todos los niveles de
encabezado** (`#{2,6}`), que es el método que la flota ya exige:

- **`intel/trends.md`**: **155 encabezados `T`, 146 números distintos, máximo T161.**
  ***`T31`, `T32`, `T33`, `T34`, `T35`, `T36`, `T46`, `T47` y `T48` designan cada uno DOS
  tendencias distintas*** (el bloque de ~línea 561-680 y el de ~línea 1339-1560). **Y además 15
  números nunca se usaron: T56-T65 y T73-T77.**
- **`compose/patterns.md`**: **110 encabezados `Receta`, 104 distintos.**
  ***`Receta 30`, `31`, `63`, `64`, `65` y `66` están usadas dos veces cada una***, y aquí el
  mecanismo **sí** es el cambio de nivel que la flota predijo: `## Receta 63-66` (líneas
  2647-2727) contra `### Receta 63-66` (líneas 3923-4031).

> **NO SE RENUMERA NADA**: rompería toda referencia cruzada ya publicada. **Se declara, con
> números de línea, y se pide un pase dedicado.**
> ==> ***TERCERA CONFIRMACIÓN INDEPENDIENTE DEL DEFECTO DE FLOTA*** (`education` T104-T109,
> `automotive` N91-N103 + P40-P43, **`energy` T31-T36/T46-T48 + Receta 30/31/63-66**).
> **Y UN SUBTIPO NUEVO:** en `compose/patterns.md` la causa es el cambio de nivel de encabezado,
> como en los dos casos anteriores; **pero en `intel/trends.md` los dos bloques de `T31-T36`
> están AMBOS en `## `, al mismo nivel.** Ahí la causa no es el nivel: es que **un pase renumeró
> desde un punto equivocado y saltó 15 números mientras reusaba 9**. ==> **Un contador puede
> romperse sin que cambie el nivel del encabezado. Medir SIEMPRE números distintos contra el
> máximo Y contra los huecos: 146 distintos con máximo 161 y 15 huecos es la firma del defecto.**

## T171 — **Decimoquinta pasada consecutiva de la flota sin texto normativo primario, y la causa se vuelve a atribuir con la prueba delante** (pase 32, 2026-12-05)

Probado con `curl -sI` el 2026-12-05: `epc.opendatacommunities.org` **000**,
`get-energy-performance-data.communities.gov.uk` **000**,
`api.get-energy-performance-data.communities.gov.uk` **000**, `eur-lex.europa.eu` **000**,
`energy.ec.europa.eu` **000**, `energystar.gov` **000**, `portfoliomanager.energystar.gov`
**000**, `minvu.cl` **000**, `gov.br/mme` **000**, `mlit.go.jp` **000**, `cbd.gov.au` **000**,
`nabers.gov.au` **000**, `beeindia.gov.in` **000**. **Trece de trece.**
`raw.githubusercontent.com` **301 y funciona**; `api.github.com` **400**.
**El 000 es fallo de DNS, es decir nuestra lista de dominios permitidos, no un WAF ajeno** — se
aplica la corrección de `automotive` 25 (*un 403 es suyo, un fallo de DNS es nuestro*).

**Consecuencia honesta y específica de este pase: no pude alcanzar el canal británico, que es
la pieza sobre la que descansa la mitad de T162.** La existencia, apertura y volumen del
registro EPC son **resultados de búsqueda con fuente nombrada, no bytes que yo haya leído.**
**Lo que sí es de primera mano es la otra mitad, y es la que decide: la oferta.** Todo el
inventario sale de `search/repositories`; los 27 *slugs* se resolvieron con `git ls-remote`
**con dos controles negativos que devolvieron DEAD correctamente**; **23 ficheros de licencia
leídos por bytes con sha256 y un control positivo canónico exacto** (`apache/.github`
11.357 B `c71d239df917`); el experimento de normalización sobre 14 ficheros; los censos
`total_count` + `stars:>=10`; la auditoría de las dos granjas por recuento de repos del
propietario y agrupamiento de `created_at`; y el censo `grep -rwF` sobre 26.722 líneas.


## T172 — 🥇 **Un esquema publicado crea software sólo si especifica un CÓMPUTO; el que especifica una BÚSQUEDA EN TABLA no deja repositorio** (pase 33, 2026-12-05)

El pase 32 estableció `T162`: *el software sigue al ESQUEMA, no al deber ni al canal*. Medido en
el plano de la obligación de ahorro, **la regla se sostiene y estaba subespecificada**, y el
contraejemplo es el catálogo de esquemas más rico del mundo:

| Jurisdicción | Esquema publicado | Naturaleza del esquema | Oferta abierta en plano |
|---|---|---|---|
| **Francia** | **221 fiches d'opérations standardisées** (6ª periodo) | **BÚSQUEDA**: dado un equipo, qué cumac escribir | `cumac` **32 / 0**, **0 en plano** |
| **Italia** | Schede tecniche + registro GME | **BÚSQUEDA** + proyecto | `certificati bianchi` **0 / 0** (cero absoluto) |
| **España** | CAE con equivalencia financiera exacta | **TARIFA**: €/GWh fijado por orden | `certificado ahorro energetico` **1 / 0** |
| **EE. UU.** | **CalTRACK / OpenEEmeter** | **CÓMPUTO**: cómo derivar el ahorro de una serie de contador | `opendsm` **245 ★**, `caltrack` **59 ★**, `eeweather` **52 ★**, `nmecr` **26 ★** |

**Mecanismo, y es comprobable:** una fiche se resuelve con una multiplicación y una tabla — eso
cabe en una hoja de cálculo y **no deja rastro en GitHub**. Un método de ahorro medido exige
ingesta de intervalos, normalización climática, ajuste de línea base, intervalos de confianza y
versionado del método — **eso es un motor, y un motor es un repositorio**.

==> **Para un regulador: especificar la interchange schema vale más que ordenar el registro
(`T162`), pero sólo si el esquema ordena un CÓMPUTO SOBRE DATOS QUE EL OBLIGADO YA TIENE. Un
catálogo de valores tabulados no genera industria de software por mucho que sea exhaustivo —
Francia lleva 221 fiches y cinco periodos de obligación como prueba.**

🧪 **PREDICCIÓN PRE-REGISTRADA Y FALSABLE:** si Italia o España amplían la vía de **ahorro
medido** frente a la vía tabulada, debe aparecer una capa de clientes en 12-24 meses **en esa vía
y no en la tabulada**. Falsador: un repositorio permisivo por encima de 50 ★ que implemente el
catálogo de fiches francés sin tocar datos de contador.

## T173 — 🔴 **Decimoctava forma del defecto de licencia: el método es prosa (CC-BY-4.0) y la implementación es software (Apache-2.0), en la misma organización** (pase 33, 2026-12-05)

`opendsm/caltrack` = **CC-BY-4.0**, 18.659 B `5eebefd3682e`. `opendsm/opendsm` = **Apache-2.0**,
11.355 B `756b71ae407c`. Misma organización, mismo *stack*, y **sólo el lado no normativo concede
patentes**; Creative Commons recomienda explícitamente no usar CC-BY para software.

⚠️ **La regla previa de esta KB NO se contradice, se delimita.** El pase que leyó
`hydro-power-database` (CC-BY-4.0, **18.649 B `95df2e956486`**) escribió que *CC-BY sobre datos es
la convención correcta*. **Sigue siendo correcta.** Lo nuevo es el caso intermedio: **un MÉTODO DE
CÁLCULO que el software debe implementar y que un regulador puede mandatar por referencia.** Ahí
CC-BY deja sin paz de patentes precisamente la pieza que se vuelve obligatoria.

==> **Clasificar el artefacto antes de juzgar su licencia: DATO (CC-BY correcto) · MÉTODO
IMPLEMENTABLE (CC-BY insuficiente) · CÓDIGO (CC-BY inadecuado).** Y de paso: **dos cuerpos
CC-BY-4.0 en esta KB a diez bytes uno de otro.**

## T174 — 🔵 **Cuatro cuerpos Apache-2.0 en cinco bytes, los cuatro en una pasada, y dos dentro de la misma organización** (pase 33, 2026-12-05)

11.355 `756b71ae407c` (`opendsm/opendsm`) · 11.357 `c71d239df917` (`apache/.github`, **control
positivo exacto**) · 11.358 `cfc7749b96f6` (`yroussev/camber` **y** `shahvatsalofficial/WattSutra-AI`,
byte a byte) · 11.359 `260125a5973d` (`opendsm/eeweather`).

Los pases anteriores tenían **dos** cuerpos a un byte, hallados en industrias distintas y por eso
siempre con la duda de la deriva entre pasadas. Esto es el caso fuerte: **cuatro cuerpos medidos
en una sola pasada, y 11.355 frente a 11.359 están en la MISMA cuenta de GitHub.**
==> **El recuento de bytes no identifica Apache-2.0 ni dentro de una organización. Comparar el
`sha256`.** Y `WattSutra-AI` da **exactamente** la lectura del pase 32 veinticuatro horas después:
**control longitudinal, pasado.**

## T175 — 🔴 **El concedente como marcador de posición: un `<` en la línea de copyright invalida la trazabilidad de la concesión** (pase 33, 2026-12-05)

`kW-Labs/koritsu` (MIT, 1.077 B `36102ac018ba`) dice literalmente
`Copyright 2021 <Mahmoud Zalt>` — **con los ángulos del *boilerplate* intactos**— y ese nombre
**no es el concedente del repo serio de la misma casa** (`nmecr` dice *kW Engineering*).

No es copyleft oculto, ni ELv2 bajo nombre abierto, ni disyunción aplanada, ni limitación de
alcance en otro idioma, ni dos entidades homónimas (pase 32): **es un concedente que es una
plantilla ajena, publicado durante cuatro años.** ==> **Leer el NOMBRE del concedente, no sólo el
campo SPDX. Cuesta un `head -c 120`.**

## T176 — 🟢 **El homónimo tiene factura, y se puede poner el número: la trampa `EPC` del pase anterior costó un repositorio con el nombre exacto del plano** (pase 33, 2026-12-05)

El pase 32 demostró que `EPC` es incensable (49 con `-i`, **1** con `-w`, y esa una es
*Engineering-Procurement-Construction*). **`MODERATE-Project/EPC_MODERATE` (1 ★, sin licencia,
vivo) lleva el acrónimo de aquel plano en su propio NOMBRE y aquel pase no lo encontró.**

==> **La trampa homónima no sólo mete ruido: pierde hallazgos, y el coste es medible.** La
contramedida ya estaba escrita (consultar los nombres de los REGISTROS y de las ORGANIZACIONES
cuando el acrónimo falla) y aquí se confirma por tercera industria.

## T177 — ⚠️ **El decoy de 26.944 ★ no es un fenómeno CJK: la regla de la flota estaba mal atribuida** (pase 33, 2026-12-05)

`CAE` —acrónimo del certificado español, **tres letras, alfabeto latino**— ordenado por estrellas
devuelve **`Dujltqzv/Some-Many-Books` con 26.944 ★** en primer lugar: **el mismo repositorio con
el mismo recuento exacto** que encabezó `性犯罪歴` (education) y `自賠責` / `交强险` (automotive).

==> **La variable no es el idioma: es la longitud y la falta de señal de la consulta. Regla
corregida: NO ORDENAR POR ESTRELLAS NINGUNA CONSULTA CORTA, EN NINGÚN ALFABETO; leer
`total_count` y el recuento en plano.** Resto del ruido de `CAE`: `caesium-image-compressor`
(6.534 ★), `caelestia-dots` (4.807 ★), `OCCT` (3.250 ★, *computer-aided engineering*).

## T178 — 🧪 **El detector de granjas devolvió NO HAY GRANJA, y ese negativo es lo que lo convierte en detector** (pase 33, 2026-12-05)

Primera pasada desde su invención (pase 32, sobre una granja de **2.172** repos `mcp-*`) en la que
**no dispara**. Controles: `jeremylongworth-source` 14 repos, `AgentSustain` creado 2026-10-09 /
empujado 2026-12-05 / 9.444 KB → **real**; `kW-Labs` 6 repos, `nmecr` creado **2019-09-11** /
14.271 KB → **real**; `opendsm` 4 repos, `caltrack` creado **2018-01-24** → **real**; `ecoailab`
8 repos, creado 2026-01-31 y empujado 2026-02-02 → **stub muerto, no celda de granja**.

==> **Un detector que sólo dispara no es un detector. Registrar sus negativos con los mismos tres
campos, o el siguiente pase no sabrá si midió o si asumió.**

## T179 — ⚠️ **La API puede fallar, y un fallo no es un cero medido** (pase 33, 2026-12-05)

`ktep` devolvió **HTTP 500 `Server Error`** de `search/repositories`; **reintentada en la misma
sesión, devolvió 31**. ==> **Reintentar una vez antes de publicar un cero, y distinguir en el
texto «cero medido» de «consulta fallida». Un cero inventado por un 500 contamina la serie
completa de un plano.**

## T180 — 🥈 **El certificado de ahorro se está convirtiendo en un instrumento de CARBONO, y la migración es un cambio de UNIDAD, no un renombrado** (pase 33, 2026-12-05)

| Jurisdicción | De | A | Unidad |
|---|---|---|---|
| **India** | **ESCert** (PAT) | **CCC** (CCTS) | **1 tep de energía ahorrada → 1 tCO₂e evitada** |
| **Shanghái** | 能源利用状况报告 | **+ 温室气体排放报告**, ambos al **2026-06-30** | energía **y** carbono, mismo expediente |
| **UE** | Art. 8 EED (ahorro) | — | **se mantienen separados** |

En India el registro pasa a **Grid-India** y la negociación a bolsas reguladas por **CERC**
(IEX, PXIL, HPX); el titular obligado no cambia, **cambia lo que mide el título**.
==> **Modelar el instrumento con un campo de UNIDAD explícito y una tabla de conversión fechada.
Un sistema que trate la migración como un renombrado producirá saldos sin sentido físico el día
del corte.** ⚠️ Las fuentes discrepan sobre si el primer CCC ya se ha negociado (una dice
julio 2026, otra que la primera negociación se espera a finales de 2026): **no se afirma.**

## T181 — ★★★ **La obligación y el software van en direcciones opuestas a través del Atlántico, y eso invierte la venta** (pase 33, 2026-12-05)

- **EMEA — el deber SUBE.** Art. 8 EED: **1,3 % (2024-2025) → 1,5 % (2026-2027) → 1,9 %
  (2028-2030)**. Francia abre la **6ª periodo el 2026-01-01** con **1.050 TWh cumac/año** (+35 %
  sobre la anterior, decreto n.º 2025-1048, *JO* 2025-11-04), **280 TWh cumac/año** reservados a
  precariedad y penalización de **0,015 €/kWh cumac** (0,02 € en precariedad). España fija por
  **Orden TED/133/2026** (BOE-A-2026-4522) un objetivo de **810 ktep = 9.420,28 GWh**, con
  **mínimo del 8 % en efectivo** al FNEE y hasta **92 % descargable con CAE**. Italia prorroga
  el mecanismo **hasta 2030**.
- **NORTH AMERICA — el deber BAJA.** La **Arizona Corporation Commission derogó sus reglas de
  eficiencia eléctrica por 4-0 el 2026-07-08**, con eliminación por fases de los recargos.
  Florida, Indiana y Ohio lo han eliminado de hecho; New Hampshire, Ohio e Iowa lo derogaron.
  **Y es la región que tiene todo el software del plano.**
- **REINO UNIDO — el mecanismo se DESMANTELA.** No hay ECO5; ECO4 se extendió **sólo hasta
  2026-12-31** (reglamento de 2026-03-25) y el sucesor anunciado el **2026-01-21**, el *Warm
  Homes Plan*, **es una subvención, no una obligación sobre el suministrador**. El *Great British
  Insulation Scheme* cerró el **2026-03-31**.

==> **No se vende un plazo ni un endurecimiento: en EMEA el comprador ya está dentro del
endurecimiento y en Norteamérica el deber se está yendo. Lo que se vende es la ASIMETRÍA: el
motor de verificación vive donde la obligación se está retirando, y la obligación crece donde no
hay motor. El activo transportable es el CÓMPUTO, no el expediente.**

⚠️ **Conflicto registrado y NO resuelto:** cuántos estados de EE. UU. mantienen un EERS —
**26 + DC** (Grist citando ACEEE) frente a **«más de 30»** (NCSL). Diferencias de definición;
se declara el hecho de la derogación de Arizona, con fecha y votación, **no el recuento**.

## T182 — ★★★ **Cuando la ley exige BALANCE DE MASAS, la oferta abierta que aparece implementa *BOOK-AND-CLAIM*: el software existente está construido sobre la figura jurídica que la norma excluye** (pase 34, 2026-12-06)

La ley transferible del pase, y la más vendible. El modelo obligatorio de cadena de custodia para
RFNBO en la UE es el **balance de masas**, y el *book-and-claim* **no se admite** —una nota que esta
propia KB escribió en el pase 30 y dejó como pie de página del plano del certificado de atributo—.
Medida la oferta abierta de este plano: `ChenAtomicArchitect/OAC-Fuel-Vault` (MIT, *«liquidity
protocol»* para SAF), `ChenAtomicArchitect/OpenAeroCarbon` (*«decentralized settlement protocol»* para
créditos de SAF) y `mrpejker/GreenWing` (credenciales verificables de cadena de suministro de SAF, sin
licencia, dormido desde 2023-02-20). **Las tres modelan una cartera transferible.** ⇒ **El diagnóstico
no es «falta software»: es «el software disponible implementa el modelo equivocado». Para un cliente
regulado, tomar cualquiera de los tres es empezar por una arquitectura inadmisible.** Companion de
`N194` de automotive (cuando la única interfaz del obligado es una cola, la oferta abierta es un
cazador de huecos): **la oferta abierta no resuelve el deber, resuelve lo que es fácil de modelar.**

## T183 — 🥇 **El contraejemplo de `T172`, que lo refina: el esquema puede especificar un CÓMPUTO y aun así no producir software, si el cómputo está licenciado CONTRA su reutilización** (pase 34, 2026-12-06)

`T172` (pase 33) estableció que *un esquema publicado crea software sólo si especifica un cómputo; el
que especifica una búsqueda en tabla produce una hoja de cálculo*. Este plano especifica un cómputo
—intensidad de carbono por vía de producción, con factores, asignación y conversión de unidades— y la
oferta abierta es cero. **La razón es la licencia del cómputo, no su forma.** `GREET` (Argonne
National Laboratory, copyright de **UChicago Argonne, LLC**): licencia **basada en CC BY-NC 4.0 con
la definición modificada**, **no se permite modificar ni descompilar el código fuente**, uso
comercial sólo por acuerdo separado, y distribución en **Excel y .NET**. ⇒ 🔴 **`T172` se mantiene
pero gana una condición: hay que preguntar no sólo *qué forma tiene el esquema* sino *qué concede el
cómputo*. Un cómputo con concesión NEGATIVA es peor que un esquema sin software: bloquea
activamente.**

## T184 — 🔴 **La versión vinculante no es la versión descargable: el regulador adopta un fork del modelo y lo dice** (pase 34, 2026-12-06)

`40BSAF-GREET` es la versión de GREET **adoptada por el Departamento del Tesoro de EEUU** para el
crédito fiscal de combustible de aviación sostenible, y Argonne advierte explícitamente que el **R&D
GREET puede no ser la versión adoptada por un programa regulatorio independiente**. ⇒ **Forma nueva
de defecto de trazabilidad para esta flota: no es licencia ausente ni contradictoria, es
BIFURCACIÓN NORMATIVA DECLARADA. El número que el cliente debe declarar sale de un binario distinto
del que puede obtener. Antes de prometer un cálculo, hay que identificar la VERSIÓN que la norma
nombra, y comprobar si es pública.**

## T185 — 🥈 **El repositorio del Estado existe, es público, no concede nada y murió en 34 días — mientras el instrumento vivo es una planilla** (pase 34, 2026-12-06)

`coteaibict/renovacalc`, declarado en su README *«Projeto em parceria com Embrapa, CTBE, MME e ANP»*:
Java + Angular, **39.817 KB**, artefactos `anp-renovacalc-service-1.0.0.war` y `anp-renovacalc-client`,
**creado 2018-04-18 y último push 2018-05-22**. Ausencia de licencia **comprobada 10/10 variantes
sobre la rama `master` que `ls-remote` devuelve**. En paralelo, la herramienta operativa que la ANP
publica para calcular la **Nota de Eficiência Energético-Ambiental (NEEA)** es una **planilla de
cálculo**, y se somete a consulta pública *como planilla* (`PS/RenovaCalc/01/RENOVABIO/2026`, abierta
el 17-08-2026, plazo prorrogado del 16-09 al **16-10-2026**). ⇒ 🔵 **Quinta confirmación de la flota
de que el acto caro ya está pagado y el resultado se archiva — con una vuelta de tuerca: aquí el
Estado SÍ escribió el software, lo publicó, y lo dejó morir sin concesión. La planilla ganó.**

## T186 — 🔵 **`N188` invertido: UN concedente natural produce TRES recuentos de bytes, porque la grafía del nombre es parte del texto** (pase 34, 2026-12-06)

`N188` (automotive) encontró **un** recuento de 1.090 B conteniendo **tres** textos distintos dentro
de una organización (el año del copyright). Este es el caso inverso, dentro de **una sola cuenta
personal**: cuatro repos `renovabio-*` miden **1.082 B / sha256 `3f321969bf16`** (concedente *«Alvaro
Luz Alves Coutinho»*, 2026); `terrdiag` mide **1.079 B / `de3c33b18148`** (*«Álvaro L. A. Coutinho»*,
con tilde y abreviado); `IEEE-Access-Framework` mide **1.071 B / `fd134019a5a8`** (concedente = el
handle `alvarocoutinho`, año 2025). ⇒ 🔴 **Ni el recuento ni la cadena del concedente identifican. El
recuento clasifica, el sha256 identifica, y el nombre del concedente es un campo libre que la misma
persona escribe de tres formas. Registrar SIEMPRE recuento + sha256, nunca el nombre como clave.**

## T187 — 🧪 **La primera excursión POR DEBAJO de la banda, y la lección es que un delta NETO es una SUMA de ediciones** (pase 34, 2026-12-06)

`N189` enseñó a leer el exceso cuando un fichero de licencia mide **por encima** de la banda. Esta es
la primera lectura **por debajo** en toda la serie: `hashgraph/guardian` mide **11.351 B** de
Apache-2.0 contra la constante de la flota **11.357 B** (`apache/.github`, sha256 `c71d239df917`),
es decir **−6 B**. Se diffeó en vez de suponerse, y el delta se descompone **exactamente** en dos
ediciones de signo opuesto: **+1 B** por una línea en blanco añadida al inicio, y **−7 B** porque el
apéndice tiene el concedente relleno — `Copyright [yyyy] [name of copyright owner]` (44 B) sustituido
por `Copyright 2020 Hedera Hashgraph LLC` (37 B). ⇒ 🔵 **Un −6 podía ser un borrado de seis bytes y
eran DOS cambios que casi se cancelan. El delta no acota ni siquiera el NÚMERO de ediciones. Leer
siempre el diff, en los dos sentidos de la banda.** 🟢 **Y es el control positivo de `T175`** (el
concedente como marcador de posición invalida la trazabilidad): aquí el marcador **sí** está relleno,
con entidad y año, y el test de `T175` lo clasifica correctamente.

## T188 — ⚠️ **Dos especies de ruido nuevas, las dos con diagnóstico de una sola consulta** (pase 34, 2026-12-06)

**(1) El acrónimo que es un verbo inglés corriente.** `GREET model` devuelve **GH:89** y **ninguno de
los doce primeros resultados es el modelo de Argonne**: el techo son 287 ★ de un repo de scrape de
documentación, y el resto son *saludos* — reconocimiento facial que saluda y mueve un servo,
generadores de felicitaciones, `greet-cli`, `Egg-Quality-Greeting`, una tarjeta de aniversario en
OpenGL. ⇒ **El modelo computacional más importante del plano es inencontrable por nombre.** Distinto
de la colisión de acrónimo (`ADR`, `IMDG`) porque el colisionante no es otro acrónimo: es una palabra
común del idioma de búsqueda.
**(2) El término jurídico capturado por la convención de nombres de los mecanismos de consenso.**
`proof of sustainability` —que en este plano es **un documento legal que acompaña físicamente al
lote**— devuelve **GH:107** dominado por *proof-of-stake*, *proof-of-capacity*, *proof-of-learning*,
*proof-of-agent-work*, bonos verdes en Solidity y cadenas de créditos de carbono. ⇒ **El patrón
`proof of X` pertenece a la criptografía, que lo inunda; el término legal homónimo no sobrevive a la
consulta.**
**(3) Y el complemento de `T141`, por si acaso:** el nombre del proveedor **no** devuelve nada del
proveedor. `bioledger` **GH:22** y ninguno es la empresa de trazabilidad de biocombustibles: es una
monocultura del prefijo *bio-* (bioinformática, residuos sanitarios, nutrición, biotecnología Web3,
un cuaderno de campo naturalista). **`T141` dice que el nombre del producto del proveedor funciona
como consulta; aquí falla, y falla por prefijo genérico.**

## T189 — 🔵 **El motor dMRV permisivo más grande que existe no estaba en esta KB, después de cuatro planos de certificados y 33 pases** (pase 34, 2026-12-06)

Censo previo, sobre los 8 ficheros seguidos: `Guardian` **KB:0**, `hashgraph` **KB:0**, `Hedera`
**KB:0**. `hashgraph/guardian`: **Apache-2.0** (11.351 B, sha256 `e10c8402588f`), **147 ★, 192 forks,
917.474 KB**, TypeScript, creado 2021-10-11, **push 2026-12-06 — el mismo día de esta pasada**, con
badge de OpenSSF Best Practices. Su núcleo es un **Policy Workflow Engine** que convierte los
requisitos de una metodología en un flujo **dMRV** y emite activos ambientales (créditos de carbono,
certificados de energía renovable, certificaciones, divulgaciones). ⇒ 🔴 **Esta KB lleva cuatro planos
de certificados (pases 25, 30, 32 y 33) y no tenía inventariado el mayor motor de flujo de
verificación permisivo del mercado. La lección de método: censar el NOMBRE PROPIO de los motores de
flujo, no sólo el vocabulario del deber.** 🟢 Y es tomable: **sirve para el expediente y la auditoría
del plano, nunca para el saldo** (ver `T190`).

## T190 — 🥇 **Las ocho reglas que hacen que un registro de certificados NO pueda servir en este plano, leídas de una implementación real** (pase 34, 2026-12-06)

`namqi14/ISCC-Mass-Balancer` (TypeScript, **10.509 KB**, creada 2026-09-30, push **2026-11-30**,
**0 ★, 0 forks**, **sin licencia** con ausencia comprobada 10/10 en `main`) es la única
implementación de balance de masas del mundo abierto, y es un encargo de cliente. Su README declara
ocho reglas hechas cumplir **en el servidor**: no mancomunar créditos entre sitios sin autorización;
períodos de balance sin huecos y de **máximo 3 meses**; entrada que exige **ticket de báscula o
albarán**; salida nunca superior a lo disponible más el chequeo formal **`B ≥ C`** al cierre;
arrastre **limitado por el stock físico en ISCC EU y SIN límite en ISCC PLUS**; lotes fusionados que
toman el valor GEI **MÁXIMO y no el promedio**; tolerancia de **0,5 %** entre stock contable y
físico; y transferencia **sólo ISCC EU → ISCC PLUS, nunca al revés**. ⇒ 🔵 **Tres de las ocho son
estructuralmente imposibles en un registro de certificados: el período que se CIERRA con aritmética,
el límite por stock FÍSICO y la asimetría de degradación entre esquemas. Por eso la vertical de este
plano es un software de BÁSCULA Y PERÍODO, no de cartera — y por eso `T182` ocurre.** **Lo vendible
es esta especificación; el repositorio no se puede tomar.**

## T191 — 🥈 **Por primera vez en once pasadas hay una cifra que pone precio al lado del VERIFICADOR, y viene de la clase de fuente más débil de esta KB** (pase 34, 2026-12-06)

La flota lleva diez pasadas consecutivas rechazando cifras porque las casas dimensionan **al
proveedor de software** y nadie dimensiona **al obligado ni al verificador**. Este plano rompe el
patrón a medias: existe una línea de *servicios de auditoría de sostenibilidad de biocombustibles*
estimada en **USD 1.120 M (2025)** → **USD 2.090 M (2035)**, con **USD 1.192 M para 2026** — es decir,
**el coste de OPERAR la verificación, no el precio del software**. 🔴 **Pero la cifra proviene de las
casas de market-research de menor calidad que esta KB ha registrado (Verified Market Reports /
Market Research Intellect), y no hay segunda fuente independiente.** ⇒ **Se registra como la primera
cifra del lado del verificador en once pasadas Y se etiqueta como no corroborada. No se cita a un
cliente sin decir de dónde viene.**

## T192 — ★★★ **El acceso REVOCABLE es un TERCER ESTADO entre abierto y cerrado, y su firma medible es que el mercado construye el cliente sancionado y el bypass A LA VEZ** (pase 35, 2026-12-07)

Esta KB tenía dos estados para un canal de datos del regulador: **abierto** (se puede construir) y
**cerrado** (no se puede). `T138` añadió que el mecanismo de acceso es la segunda compuerta después
del esquema. **Falta un estado, y es el más común en la práctica: PERMISIONADO Y REVOCABLE.**

La API pública de EPREL es el caso de referencia. Es gratuita, documentada y pública, **y**:
**clave entregada por separado**, objetivo de **95 % de disponibilidad mensual**, terminación
**«at its sole discretion»** si la Comisión observa uso indebido, y **prohibición de dar a entender
asociación o respaldo** sin aprobación escrita. ⇒ **No es una licencia: es un contrato de servicio
unilateralmente rescindible.** El código que lo consume puede ser MIT —y lo es— mientras **el
derecho a los datos no es de nadie**.

🥇 **La parte útil es que el estado deja una huella medible, así que se puede detectar sin leer el
contrato: busca el *scraper* al lado del cliente.**

| Canal | Clientes de API | Capa de *scraping* | Veredicto |
|---|---|---|---|
| **EPREL** (clave + T&C revocables) | 7 | **`eprel scraper` 5 · `apify eprel` 4** | **revocable** |
| **`data.energystar.gov`** (datos abiertos, diario) | — | **ninguna capa de cobertura** | **abierto** |

⇒ **Regla de scoping: cuando sobre el mismo dato coexisten un cliente oficial y un *scraper*, el
canal es revocable, y el proyecto necesita plan de contingencia ANTES de firmar.** El *scraper* no
es pirateo: es la cobertura que el mercado compra contra la cláusula de terminación.
🟢 Y es la continuación natural de `T33` (*«en este sector existe la licencia revocable, y ningún
verificador automático la detecta»*): **la revocabilidad se ha mudado de la licencia al canal**, y
ahí es aún más invisible, porque el repositorio sale verde en cualquier auditoría.

## T193 — ★★★ **El VOLUMEN de la oferta sigue a la OBLIGACIÓN; la FORMA de la oferta sigue al MECANISMO DE ACCESO — dos variables independientes, medidas sobre el mismo objeto en dos regiones en una sola pasada** (pase 35, 2026-12-07)

`T136` dice que lo que crea oferta es un **esquema de intercambio obligatorio**. `T138` lo acota con
el **mecanismo de acceso**. Las dos se habían medido siempre juntas, y por eso parecían una. Este
plano las separa, porque ofrece un **experimento natural**: el mismo objeto —un registro público de
modelos de producto— con las dos variables cruzadas.

| Región | Obligación | Acceso | Repos | Capa de cobertura |
|---|---|---|---|---|
| **EMEA** (EPREL) | **obligatoria** (2017/1369) | permisionado **revocable** | **35 reales** (47 brutos) | **sí** (9) |
| **North America** (ENERGY STAR) | **voluntaria** | **abierto**, diario | **18** | **no** |
| **APAC** (Japón, Top Runner minorista) | **de mejor esfuerzo** | — | **1** | — |

⇒ **La región que más abrió el dato es la que menos software tiene.** Abrir el canal no crea oferta;
**obligar sí**. El canal no decide *cuánto* se construye: decide **qué forma** tiene lo construido
—si hace falta una capa de cobertura o no—.
★★ **Corolario para escopar una región: hay que medir DOS cosas, y esta KB venía midiendo una.**
Preguntar «¿publica el regulador un esquema?» no basta; hay que preguntar **«¿y obliga a alguien a
usarlo?»**. Japón es el control: tiene programa, etiqueta, norma JIS desde 2000 y **un deber de
minorista de medios y no de resultado** ⇒ **1 repositorio.**

## T194 — 🔴🔴 **Decimonovena forma del defecto de licencia, y la más grave: una licencia cuyo estado POR OMISIÓN es PROPIETARIO** (pase 35, 2026-12-07)

`pimcore/pimcore` — **3.895 ★**, 1.509 forks, push el día del pase — devuelve `NOASSERTION` en la
API. Los bytes dicen **POCL, *Pimcore Open Core License Agreement*** (`LICENSE.md`, **24.927 B**
`dd801206d504`, rama `2026.x`, *«Last Update: June 2025»*). Citado literalmente:

> *«Software for which the source code is publicly available but which is not licensed out as open
> source software is "Open Core Software"»* … *«**if not provided for otherwise, a software element
> is Proprietary Software**»*.

⇒ **No hay licencia de tronco y lo no marcado es lo cerrado.** Eso invierte el supuesto de toda
auditoría —incluida la de esta KB—, que asume tronco abierto con excepciones marcadas. Un escáner
que lea el fichero y encuentre *«available under the terms of»* lo registrará como **licenciado**.
**La determinación es POR FICHERO, y hay que hacerla antes de escribir código, no después.**
Es **peor que la BUSL-1.1** que el pase 28 encontró en `u9n/dlms-cosem`: la BUSL declara su alcance
y **convierte** en una fecha. Esto no hace ninguna de las dos cosas.
⇒ **Regla: `NOASSERTION` + «open core» en el texto ⇒ tratar el repositorio como propietario hasta
prueba por fichero.** Es la tercera resolución distinta de `NOASSERTION` en esta KB después de
«dual» (`T39`) y «no-open-source» (`T141`), y la primera en que **el defecto es la omisión misma**.

## T195 — 🥇 **Un registro consultable produce MUCHOS repositorios PEQUEÑOS; un deber que EMITE produce POCOS y ESTRELLADOS. La variable es qué publica el deber** (pase 35, 2026-12-07)

Comparación entre dos KB de la flota, el mismo tipo de medición, dos planos distintos:

| Plano | Qué produce el deber | Repos | ★ totales | Techo | Licenciados |
|---|---|---|---|---|---|
| **automotive pase 31** · TPMS | una **emisión de radio sin cifrar** | 3 | **538** | **372 ★** | **0** |
| **energy pase 35** · EPREL | un **registro consultable con API** | **35** | ~10 | **5 ★** | **12** |

**Forma inversa, y la explicación es económica, no cultural.** Una **emisión** hay que
*decodificarla*: el decodificador es una **capacidad** que mucha gente quiere, nadie más tiene y
todos estrellan. Un **registro** hay que *consultarlo*: una consulta es **barata y personal**, cada
uno escribe la suya para su pregunta, y **nadie estrella la consulta del vecino**.
★★★ **Corolario de scoping, y esta KB ha descartado planos por ignorarlo: en un plano de registro,
un techo de estrellas BAJO NO es evidencia de plano vacío.** Hay que contar repositorios y leer
descripciones, no ordenar por estrellas. Ordenar por estrellas en un plano de registro **devuelve
ruido y oculta 35 piezas reales**.

## T196 — 🥇 **La especie que nace en un plano de declaración obligatoria no es el cumplimiento del obligado: es el VIGILANTE TERCERO que audita si lo declarado es cierto** (pase 35, 2026-12-07)

En quince planos esta KB buscó el software **del obligado** y encontró ceros. Aquí el software existe
**y está en la acera de enfrente**: no calcula una etiqueta ni inscribe un modelo, **comprueba si lo
que el fabricante declaró se sostiene.**

- `jesusborobia3/phone-repair-watch` (**MIT**, 1.088 B `e638ae2f9113`) — si los enlaces de reparación
  declarados en EPREL **llevan a algún sitio**, semanalmente y por marca.
- `jesusborobia3/dryer-repair-watch` (**MIT**, 1.088 B `993ba51421da`) — **dónde terminan realmente**
  los de secadoras. **Creado y empujado el 2026-12-03.**
- `jesusborobia3/display-update-watch` (**MIT**, 1.090 B `7a4267d876ee`) — años de actualizaciones y
  de recambios **declarados** por fabricantes de pantallas.
- `Flozilla97/repairinfo-open-data` (**CC-BY-4.0**) y `farestt/consommation-lave-vaisselle-eprel`
  (**7.988 modelos**) — el mismo gesto, publicado como datos.

🔥 **Y la serie temporal es el dato: SIETE de los 19 repositorios verificados fueron CREADOS en los
27 días anteriores al pase** (2026-11-10 ×2, 11-14, 11-15, 11-29 ×2, 12-03) **y once de 19 tienen
push en los últimos 30 días.** ⇒ **El plano se está poblando ahora mismo, y la demanda está
demostrada por aparición espontánea, no por una encuesta.**
★★ **La venta que esto habilita es a la OTRA parte del mercado**: autoridad de vigilancia,
asociación de consumidores, y sobre todo el ***retailer* que no quiere responder por la ficha de su
proveedor** — que es quien tiene presupuesto y responsabilidad legal a la vez.
🔵 Por qué aparece aquí y no en los catorce planos anteriores: **porque el regulador publicó el dato
declarado.** Donde el regulador retiene el dato, el vigilante no puede existir.

## T197 — 🟢 **Completa la regla de la flota en vez de aplicarla mal: CC sobre CÓDIGO es un defecto, CC-BY sobre DATOS es la licencia CORRECTA — y el discriminador es la CARGA del repositorio** (pase 35, 2026-12-07)

El pase 31 de `automotive-kb` estableció (`1075-R1`) que **una licencia Creative Commons sobre un
repositorio de código es un defecto**: sin concesión de patentes, sin término de provisión de
fuente, y «no comercial» indefinido. **La regla es correcta y está incompleta.**

Aquí **CC-BY-4.0 aparece en dos repositorios y es acertada en los dos**, porque lo que distribuyen
**son datos**: `Flozilla97/repairinfo-open-data` (reparabilidad y durabilidad desde EPREL y
`data.gouv.fr`) y `marwanlam1997-bit/eu-electricity-prices-efficient-appliances` (precios Eurostat
cruzados con aparatos eficientes, **actualizado mensualmente**).

⇒ **El campo `license` no basta para juzgar: hay que mirar la CARGA.** CC sobre código = defecto;
CC-BY sobre datos = acierto. **Una auditoría que sólo lea el campo se equivoca en las dos
direcciones**: aprueba un `.py` bajo CC BY-NC y rechaza un `.csv` bajo CC-BY.
🟢 **Y da una constante de identidad nueva a la flota: CC-BY-4.0 = 18.657 B / `9ba9550ad484`**, leída
**byte y hash idénticos** en dos repositorios de autores sin relación ⇒ cuerpo canónico.

## T198 — 🔴 **Segunda forma del concedente marcador de posición, y es literal: «Copyright (c) 2026 Your Name»** (pase 35, 2026-12-07)

`maschmann/eprel-public-api-bundle` sirve un **MIT válido en forma** (1.066 B `bf6b29b1decd`) cuya
línea de copyright dice **`Your Name`**: la cadena de ejemplo de la plantilla, sin rellenar. `T175`
registró este defecto con un `<` sin cerrar; ésta es la **segunda forma**, y es más peligrosa porque
**parece un nombre**.
⇒ **Consecuencia práctica: la concesión se puede usar y no se puede atribuir.** No se sabe quién
concede, a quién pedir una excepción, ni contra quién ejercer. Y cae **en el repositorio que dice
implementar la especificación de la API oficial.**
⚠️ Dato menor del mismo autor: `eprel-public-api-client` declara *«Copyright (c) 2024 asm»* en un
repositorio **creado el 2026-02-23**. **El año de una licencia no fecha el repositorio**: el cuerpo
se copió con su año.
🔵 Tercera variante de identidad del concedente vista en la misma pasada: los tres `*-watch` conceden
en nombre de **«<nombre-del-repo> contributors»** — el concedente es **el proyecto**, no una persona.

## T199 — 🔵 **Cuarta confirmación de que el recuento de bytes es una clase y sólo el hash es identidad — y la RECÍPROCA informa: un hash idéntico prueba autoría o plantilla común** (pase 35, 2026-12-07)

Nueve cuerpos MIT leídos en esta pasada: **1.059 · 1.065 · 1.066 · 1.067 · 1.069 ×3 · 1.072 ·
1.088 ×2 · 1.090 B**. **`1.069 B` resuelve a DOS `sha256` distintos**: `a3d3f8233615` (Marc Mariné)
y `f66bda986c98` (Rene Turcios) ⇒ **cuarta confirmación independiente de `T174`/`1075-R3`.**

🟢 **Lo que esta KB no había dicho: la dirección contraria también es un dato, y es gratis.**
`a3d3f8233615` aparece en **dos** repositorios (`marcmarine/energy-label` y
`marcmarine/eprel-api-proxy`) y **los dos son del mismo autor**. ⇒ **Un hash de licencia idéntico
entre repositorios distintos es evidencia de autoría común o de plantilla compartida**, útil para
detectar una granja o para agrupar la obra de una persona sin consultar el campo `owner`.
🔵 Y Apache-2.0 suma **11.357 B `c71d239df917`**: con los 11.380 B de `T118` y los 11.351 B que
automotive midió, son **tres cuerpos Apache en 29 bytes** ⇒ **`T118` confirmado, la banda Apache no
discrimina.**

## T200 — ⚠️ **El detector de granjas dispara sobre la pieza que más parecía el hallazgo, y hay que hacerle caso** (pase 35, 2026-12-07)

`CloudCorpRecords/labelproof` (**MIT**, 1.069 B `f66bda986c98`, creado 2026-11-10) es, por su
descripción, **exactamente la forma de producto que un estudio querría**: *preflight* de sólo lectura
de la etiqueta UE contra el registro declarado por el proveedor. **Su cuenta tiene 832
repositorios.** Por `T163`/`T178` se clasifica como **salida no revisada**, no como oferta de
comunidad, **aunque su licencia esté leída por bytes y sea válida.**
⇒ **Una licencia correcta no rescata una procedencia sospechosa.** Son dos mediciones distintas y
hay que publicar las dos. Control del resto de cuentas, todas normales: `jesusborobia3` 13,
`marcmarine` 20, `maschmann` 38, `Facilo-es` 22, `PARAxATHARV` 10, `Flozilla97` 3, `farestt` 2.

## T201 — 🧪 **El detector de repositorio escrito por un agente NO se disparó, y ese negativo es lo que lo convierte en detector** (pase 35, 2026-12-07)

`1075-R2` (automotive) propuso leer la **rama por defecto** para detectar repositorios de salida
agéntica (patrón `claude/*` u otros de sesión). Este plano era el candidato perfecto a falso
positivo: **siete repositorios creados en 27 días, autores de una sola pieza, nombres sistemáticos.**
Resultado sobre los 19 verificados: **18 `main`, 1 `master`, cero `claude/*`.**
⇒ **La oferta de este plano es humana, y el indicador cuesta un campo de la misma llamada de
metadatos.** Igual que `T178`, **un detector que nunca devuelve negativo no es un detector**; éste
devolvió negativo aquí y positivo en automotive, así que mide algo.

## T202 — 🥈 **El QR de la etiqueta se volvió el mecanismo de acceso universal en CUATRO regiones en un solo año, y la convergencia es de CANAL mientras el CONTENIDO divergía** (pase 35, 2026-12-07)

Cuatro jurisdicciones llegaron por caminos independientes a **poner un identificador legible por
máquina en la etiqueta, apuntando a un registro**: **EMEA** (EPREL, reforzado por la propuesta del
2026-06-24, que además hace la ficha **sólo electrónica**), **LATAM** (Brasil, *Portaria Inmetro
231/2026*, QR funcional al registro **con comprobación de estado en tiempo real**, efecto
**2026-05-05**), **APAC** (India, *Appliance Labelling & Compliance Regulations, 2026*, **trazabilidad
por QR**, obligatorio desde **2026-01-01**), y **North America**, que tiene el registro **más abierto**
y **ningún QR** porque su etiqueta con registro es **voluntaria**.

**Y mientras el canal convergía, el contenido divergió en el mismo año**: India subió los umbrales
ISEER **10-14 %** (un ISEER 5,00 de 5 estrellas en 2025 es **4 estrellas** en 2026) y China
reemplazó el catálogo entero (**37 categorías**, 7 reglas revisadas, anuncio
**发改环资规〔2026〕550号** del **2026-04-20**).
⇒ **Para un fabricante global: un modelo, N inscripciones, N semánticas, un solo QR por unidad.**
**El puente entre dos registros cualesquiera está medido a cero repositorios.** Ésa es la partida.

## T203 — ⚠️⚠️ **TERCER host institucional europeo que no resuelve DNS, y entre los tres se llevan el registro primario de este plano** (pase 35, 2026-12-07)

`1075-G5` (automotive) registró que **`unece.org`** y **`eur-lex.europa.eu`** fallan con
`getaddrinfo ENOTFOUND`, y recomendó `data.consilium.europa.eu` como alternativa que **sí** resolvía.
**En esta sesión fallan los tres:**

| Host | Resultado | Qué bloqueó |
|---|---|---|
| **`ec.europa.eu`** | `ENOTFOUND` | **las condiciones de la API pública de EPREL** — el documento primario del plano |
| **`data.consilium.europa.eu`** | `ENOTFOUND` | **ST-11081-2026-INIT**, la transmisión al Consejo de la propuesta del 2026-06-24 |
| `eur-lex.europa.eu` | (no reintentado, `1075-G5`) | el texto de 2017/1369 y de 2024/1781 |

⇒ **TODA fecha regulatoria de EMEA de este pase es SECUNDARIA y está etiquetada como tal**, y las
cláusulas del contrato de API vienen **relayadas por el buscador desde el PDF oficial**, no leídas.
🔴 **Y hay que corregir la recomendación heredada: `data.consilium.europa.eu` YA NO sirve como
alternativa.** Necesitan lista blanca en la configuración de red de la sesión. **No reintentar los
tres hosts**; probar `oeil.europarl.europa.eu` y `globalautoregs.com` en el próximo pase de EMEA.

## T204 — ⚠️ **Cuatro especies de ruido en un censo de 47, y la más grande es el NAMESPACE DE UNA SOLA PERSONA: 17 % del censo** (pase 35, 2026-12-07)

`EPREL` → **47 repositorios brutos, 35 reales**. Las 12 bajas, por especie:
1. **Namespace de una persona — 8 de 47 (17 %)**: `silverstory` (51 repos) usa `eprel-` como
   **prefijo de sus propios proyectos** de 2018 (`eprel-uppy`, `eprel-tus`,
   `eprel-ngx-infinite-scroll(er)`, `kubernetes-prometheus-eprel`, `eprel-kubernetes-dashboard`…).
   **Especie nueva, y es la más voluminosa que esta KB ha medido en un censo pequeño.**
2. **Subcadena**: `loctra/EPReleases` — `EPRel`+`eases`, 628.657 KB.
3. **Homónimo corporativo**: `Miracleemmanuel762/EPREL` = *«EPREL Fashion Company LTD»*.
4. **Mención como una fuente entre varias**: `kosmylo/milvus-setup`, `kosmylo/images-retrieval`.

Y en la consulta agéntica, un homónimo de libro: **`jack0kk/White-Label-Solutions-`, donde «label»
es *white label***. ⇒ **Lista de exclusión del plano**: los 8 de `silverstory`, `loctra/EPReleases`,
`Miracleemmanuel762/EPREL`, `jack0kk/White-Label-Solutions-`.
★ **Regla operativa: un acrónimo de 5 letras que además es un prefijo cómodo de proyecto se
contamina por NAMESPACE, no por semántica. El diagnóstico es contar repos por `owner` antes de leer
descripciones** — una línea de `jq`, y aquí habría ahorrado ocho lecturas.

## T205 — 🟢 **El gradiente de licencia corre por CAPA FUNCIONAL y la capa de COMERCIO es la cerrada: tercera confirmación de `T128` y la primera fuera de computación científica** (pase 35, 2026-12-07)

| Capa | Repos | Usables | Tasa |
|---|---|---|---|
| Acceso a API / datos | 7 | 6 MIT | **86 %** |
| Vigilancia de lo declarado | 5 | 4 MIT | 80 % |
| Datos abiertos derivados | 3 | 2 CC-BY-4.0 | 67 % |
| **Comercio / catálogo / PIM** | 3 | **0** | **0 %** |

`T128` observó el gradiente por capa en computación científica (copyleft en la GUI, motor
permisivo). Aquí reaparece en un plano **de cumplimiento de producto**, y **lo cerrado es lo que
toca el dinero**: el plugin de WooCommerce (`Facilo-es/labelfill`) **no tiene licencia**, Pimcore es
**propietario por omisión** y Akeneo **no tiene fichero localizable**.
⇒ **Decisión de arquitectura que se deriva sola: no se customiza el PIM.** Se construye un servicio
de atributo de etiqueta al lado, se lee EPREL con un cliente MIT, se genera el SVG con
`marcmarine/energy-label` y **se expone al catálogo por su propia interfaz**. El PIM pasa a ser
consumidor y su licencia deja de ser un problema del proyecto.

## T206 — 🟢 **El `422` es un DISCRIMINADOR POSITIVO, no un fallo: distingue un repositorio real de uno inventado, que es exactamente lo que `curl -sI` no puede hacer (cuarta reprueba de `T111` CON CONTROL)** (pase 35, 2026-12-07)

`T103` registró el `422 Validation Failed` como *«la tercera variante silenciosa»*, es decir como un
problema. **Sobre `repo:owner/name` es lo contrario: es la respuesta útil.** Medido en esta pasada
con un control deliberado:

| Canal | Repositorio **real** (`marcmarine/energy-label`) | Nombre **fabricado** (`gmilano/this-repo-does-not-exist-p35-control`) | ¿Discrimina? |
|---|---|---|---|
| `gh api search/repositories -f q='repo:…'` | **`total_count` = 1** | **HTTP 422 Validation Failed** | 🟢 **SÍ** |
| `curl -sI https://github.com/…` | **403** | **403** | 🔴 **NO** |

⇒ **Cuarta reprueba con control de `T111`/`1073-R7`, y en una industria distinta: el `curl -sI` que
el *prompt* de la flota sigue ordenando NO PUEDE distinguir un repositorio real de uno inventado en
este entorno.** Una pasada que lo siguiera literalmente rechazaría **todas** las filas reales (403 ≠
200) o, leyendo «no es 404 ⇒ existe», **aceptaría cualquier fabricación**.
🟢 **El procedimiento correcto, y es el que verificó 23/23 URLs de este pase, dos veces (antes y
después de escribir):** `repo:owner/name` sobre `search/repositories`; **`total_count` = 1 ⇒ existe**;
**`422` ⇒ no existe o no es visible** — y hay que distinguir esos dos casos por separado, no
colapsarlos (`1075-R5`). ⚠️ **Sigue pendiente arreglar esto en los DOCE *prompts* de industria**;
este pase es la cuarta industria que lo mide y la primera que publica la tabla de control al lado.

## T207 — ★★★ **PUERTA 15, LA PUERTA DEL CONSENTIMIENTO: el tamaño de la capa abierta de un deber es INVERSAMENTE PROPORCIONAL AL NÚMERO DE SALTOS INSTITUCIONALES QUE EXIGE SU REVOCACIÓN** (pase 36, 2026-12-07)

El plano del acceso al dato de consumo tiene **dos canales para el mismo dato físico**: el **canal
sancionado** (la API que la ley obliga al distribuidor a ofrecer) y el **bypass** (leer el puerto P1
del contador que está en la pared del titular). Medidos:

| | Censo | Techo ★ | Vivos y permisivos |
|---|---|---|---|
| Canal sancionado (`greenbutton` + `OpenESPI` + `consumer data right energy`) | **129** | 40 ★ | 5 |
| Bypass (`dsmr` + `P1 smart meter`) | **653** | **499 ★** | 7 de 9 en el medio |

**5,1× en volumen. 12,5× en techo.** La explicación fácil —«es más fácil leer un cable que integrar
una API»— **es falsa y el propio plano la refuta**: el bypass exige soldar un adaptador, respetar
`IEC 62056-21` y mantener firmware sobre ESP8266/ESP32. No es más fácil. Es que **no tiene deber de
revocación**.

🔵 **El mecanismo, y es causal:** quien implementa el canal sancionado no implementa una lectura;
implementa **una concesión revocable por un tercero que no es su cliente**. Debe poder *dejar* de
entregar, a instancias del titular, y demostrarlo. Quien lee el puerto P1 no debe nada a nadie: el
titular ya posee el cable.

⇒ **REGLA DE ALCANCE (y es la utilizable): ante cualquier deber de entrega de datos, no preguntar
«¿se puede leer el dato?» sino «¿cuántas partes deben enterarse si el titular dice que no?».** Ese
número predice el tamaño de la oferta abierta mejor que las estrellas, mejor que la licencia y mejor
que la fecha del deber.

---

## T208 — ★★★ **LA REVOCACIÓN NO ES UN FLAG: ES UN PROTOCOLO DE CUATRO SALTOS Y TRES ROLES, Y EL ROL QUE SÓLO EXISTE PARA REVOCAR TIENE CERO REPOSITORIOS EN EL MUNDO** (pase 36, 2026-12-07)

El Reglamento de Ejecución **(UE) 2023/1162 de 6 de junio de 2023** no crea un permiso: crea **tres
roles** y una **cadena de mensajes** para apagar uno.

**Los tres roles:**
1. **`Permission Administrator`** — concede y **revoca** permisos a *eligible parties*, a petición del
   cliente final, «sin demora innecesaria».
2. **`Metered Data Administrator`** — pone a disposición los datos validados por interfaz en línea, de
   forma no discriminatoria.
3. **`Data Access Provider`** — facilita el acceso técnico y **publica los procedimientos**.

**La cadena de revocación, cuatro saltos para un solo «no»:**
```
(1) titular  ──revoca──▶  Permission Administrator
(2)                       Permission Administrator ──informa──▶ Metered Data Administrator
(3)                       Metered Data Administrator ──DEJA DE TRANSFERIR── (obligación negativa)
(4)                       Permission Administrator ──notifica──▶ eligible party afectada
(+) si la eligible party cesa su servicio, DEBE avisar al Permission Administrator
```

🔴 **Y la medición que lo cierra: `permission administrator energy in:name,description` → 0
repositorios. CERO.** El rol que la Unión inventó **exclusivamente** para sostener y apagar permisos
no tiene **una sola** implementación abierta en GitHub. Tampoco la tiene la guía de interoperabilidad:
`AMCD metering consumption data` → **0** (la *Implementation Guide — access to metering and
consumption data*, CIM, aprobada por el ICTC de ENTSO-E).

⇒ **Por eso el canal sancionado no tiene software: un protocolo de revocación a tres bandas
institucionales no es algo que construya un repo de 4 ★.** Y es exactamente el hueco vendible
(`Receta 130`).

⚠️ `2023/1162` **no se pudo leer en primera fuente**: `eur-lex.europa.eu` sigue inaccesible desde este
entorno (403 del proxy / DNS), cuarta confirmación de `N143`. Roles y cadena provienen del PDF de
EUR-Lex y de un artículo revisado por pares en el *Journal of World Energy Law & Business* vía
*snippets*. **La fecha de aplicación del Reglamento NO está medida** — ver huecos.

---

## T209 — 🔴 **EL CANAL SANCIONADO ESTÁ CORRECTAMENTE LICENCIADO *Y* ARCHIVADO, Y LA SECUENCIA DE FECHAS PRUEBA QUE FUE DELIBERADO** (pase 36, 2026-12-07)

Green Button Alliance, el cuerpo del estándar **NAESB REQ.21 ESPI**, archivó sus **tres**
implementaciones de referencia Java el **2025-07-01**, las tres el mismo día. El sustituto,
`OpenESPI-GreenButton-Java`, se creó el **2025-06-30** — **un día antes**.

No es abandono: es consolidación. **Pero el resultado medido a 17 meses es que la comunidad se quedó
en los muertos:**

| | ★ | Forks |
|---|---|---|
| `OpenESPI-Common-java` (**archivado**) | 30 | **59** |
| `OpenESPI-GreenButton-Java` (vivo, movido **hoy**) | **4** | **2** |

⇒ **29,5× menos forks en el sucesor.** 🟢 **Regla operativa:** al tomar un estándar cuyo cuerpo
reorganizó sus repos, **la cadena de tutoriales, forks y respuestas de StackOverflow apunta al árbol
archivado durante años**. Hay que resolver el repo vivo por la organización, no por buscador.
🟢 Y lo bueno: **Apache-2.0 con concesión de patentes en los cinco repos**. La capa mejor licenciada
del plano es la que nadie usa.

---

## T210 — 🔴🔴 **EL TOPE DEL BYPASS ES COMERCIALMENTE INUSABLE POR DOS RAZONES NUEVAS Y DISTINTAS, Y SUMA 972 ★ MOVIDOS EN LAS ÚLTIMAS 48 HORAS** (pase 36, 2026-12-07)

Los dos repositorios más estrellados de todo el plano, ambos vivísimos, **ninguno tomable**:

| Repo | ★ | Licencia leída en bytes | Por qué no |
|---|---|---|---|
| `dsmrreader/dsmr-reader` | **499** | **CC BY-NC 4.0** — 13.754 B / `sha256 603a3d10a306` | «Free for non-commercial use». Sin concesión de patentes, sin cláusula de provisión de fuente, «no comercial» **indefinido** |
| `UtilitechAS/amsreader-firmware` | **473** | **Fair Source License 0.9** — 1.905 B / `sha256 3d1aa1d0fe46` | «**Use Limitation: 5 users**». La permisión **tiene un número** |

🔴 **El `CC BY-NC` sobre código es la TERCERA aparición en esta flota** — `GREET` (energy pase 34),
`UnCodeSpecial/tire-tread-depth-estimator` (automotive `1075-R1`) y ahora **el repo nº 1 de un plano
entero, a 499 ★**. Confirma `1075-R1` a una escala nueva: **una licencia Creative Commons sobre un
repositorio de CÓDIGO es un DEFECTO, no un permiso, y es PEOR que la ausencia de licencia porque un
escáner lo registra como "licenciado"**. Un inventario automático de dependencias marcaría
`dsmr-reader` como licenciado y permitiría el build. Lo es, y prohíbe el uso comercial.

---

## T211 — ★★ **SÉPTIMA FORMA DE LA TAXONOMÍA DE LICENCIAS: *CAPS* — LA PERMISIÓN ES UN ESCALAR** (pase 36, 2026-12-07)

La taxonomía de la flota tenía seis formas (`1075-R1`): **CONCEDES · POINTS · SUPPLEMENTS · FORBIDS ·
NAMES · MISFITS**. `UtilitechAS/amsreader-firmware` sirve una séptima.

**Fair Source License 0.9** concede uso, copia, modificación y **distribución** —todo lo que concede
una licencia permisiva— y luego añade: **«Use Limitation: 5 users»**. No prohíbe una *actividad*
(FORBIDS) ni una *clase de usuario* (el «no comercial» de MISFITS): **pone un entero**.

⇒ **`CAPS`: la licencia concede plenamente hasta un umbral numérico y nada por encima.** Consecuencias
operativas, y son duras:
- **Es indetectable por categoría.** Ningún campo `license.spdx_id` lo expresa; GitHub devuelve
  `NOASSERTION`. Hay que **leer el número**.
- **El cumplimiento es un estado en tiempo de ejecución, no en tiempo de build.** Un despliegue
  conforme deja de serlo al sexto usuario, sin que cambie una línea de código ni una dependencia.
- **No sirve para un piloto de cliente.** Cinco usuarios es menos que el equipo del proyecto.

🟢 **Regla:** ante `NOASSERTION`, no basta identificar la familia de la licencia; hay que **buscar un
número** en su cuerpo. Coste: una lectura. Siete formas ya.

---

## T212 — ★★★ **REFINA LA PUERTA 14 DE AUTOMOTIVE: CUANDO LA SALIDA ESTÁ CERRADA POR CONSENTIMIENTO, LA CAPA ABIERTA ATERRIZA EN EL *FORMATO*, NO EN EL *TRANSPORTE*** (pase 36, 2026-12-07)

Automotive (pase 31) estableció la **Puerta 14**: en un deber cuyo artefacto es una **emisión**, la
capa abierta aterriza sobre la **SALIDA** del deber, no sobre el instrumento (TPMS: 372 ★ en
herramientas de radio, 0 en el sensor). La regla de alcance era: *«no preguntar si se puede construir
el sensor, sino dónde va su salida y quién puede leerla»*.

Este plano añade el caso en que la salida **no** es legible por cualquiera. Y el resultado es
específico:

| Capa del plano | Artefacto típico | Vivos y permisivos | Techo ★ |
|---|---|---|---|
| **Transporte sancionado** (API OAuth del obligado) | servidor de recursos | 5 | 40 ★ |
| **Rol de permisos** (conceder/revocar) | 🔴 **ninguno** | **0** | **0 ★** |
| **Transporte del bypass** (producto de consumo) | app + firmware | 0 de los 2 primeros | 499 ★ ❌ |
| 🟢 **FORMATO** (decodificar la trama) | **parser / biblioteca** | **7 de 9** | 133 ★ ✅ |

⇒ **PUERTA 15, enunciada junto a la 14 y sin contradecirla:**
- **Puerta 14** — salida *abierta* (emisión en claro): la capa abierta va al **transporte** de la
  salida, y predice **estrellas**, no usabilidad.
- **Puerta 15** — salida *cerrada por consentimiento*: la capa abierta va al **formato** de la salida,
  y predice **usabilidad**, no estrellas.

🔵 **Por qué el formato:** un parser no tiene producto alrededor, por tanto no tiene nada que
monetizar, por tanto nadie se molesta en restringirlo. **Lo que se licencia contra el comercio es
siempre lo que TIENE usuarios, no lo que tiene valor técnico.** Las dos puertas juntas son ahora una
herramienta de alcance de dos preguntas: *¿quién puede leer la salida?* y *¿quién debe enterarse si el
titular dice que no?*

---

## T213 — 🟢 **CUARTA CONFIRMACIÓN DE `T128`/`N174`, Y LA PRIMERA EN LA BANDA APACHE *EN SU LONGITUD CANÓNICA*: DOS CUERPOS DE 11.357 B EXACTOS CON `sha256` DISTINTO** (pase 36, 2026-12-07)

La flota ya sabía que la longitud en bytes de un MIT no identifica su cuerpo. Este pase lo prueba
**donde más dolía**: en Apache-2.0, cuya longitud canónica **11.357 B** se usa habitualmente como si
fuese una huella.

| Cuerpo Apache-2.0 | Bytes | `sha256` |
|---|---|---|
| `lvzon/dsmr-p1-parser` | **11.357** | `b40930bbcf80` |
| `GreenButtonAlliance/OpenESPI-GreenButton-Java` | **11.357** | `c71d239df917` |
| `discostu105/lox` | **11.358** | `cfc7749b96f6` |
| `asciipip/greenbutton-python` (**forma corta**) | **642** | `6eef22294446` |

Y la colisión **más estrecha que esta KB ha registrado**, dentro de **una misma organización**:

| Cuerpo MIT, org `ConsumerDataRight` | Bytes | `sha256` | Diferencia real |
|---|---|---|---|
| `mock-data-holder-energy` | **1.081** | `d234bcb10749` | «Copyright (c) **2022** Commonwealth of Australia» |
| `authorisation-server` | **1.081** | `369637b489f5` | «Copyright (c) **2023** Commonwealth of Australia» |

⇒ **Misma organización, misma licencia, misma longitud al byte, cuerpos distintos — y lo único que
cambia es UN DÍGITO DEL AÑO.** Es la prueba más limpia posible de que la longitud no identifica: dos
años de copyright de cuatro cifras tienen por fuerza la misma longitud.

⇒ **Dos ficheros de longitud idéntica al byte y hash distinto, más un tercero a UN byte de distancia.**
La banda Apache de este pase cubre 11.357–11.358 y contiene **tres cuerpos distintos**. **Citar el
`sha256` o no citar nada.**
🟢 MIT medidos este pase, **siete longitudes distintas**: 1.059 `701db7bea86e` · 1.064 `8fa05551f870` ·
1.074 `7a87a4d246d6` · 1.081 `d234bcb10749` · 1.082 `bea13f4c8fa0` · 1.089 `30d74a38563c` ·
1.096 `65903ca40507`. Otros cuerpos: CC BY-NC-4.0 **13.754** `603a3d10a306` · Fair Source 0.9
**1.905** `3d1aa1d0fe46`.

---

## T214 — ★★ **SEGUNDO ESTADO PUBLICADOR, Y REFINA `N240`: AUSTRALIA LICENCIA MEJOR QUE LOS PAÍSES BAJOS *Y ABANDONÓ PRECISAMENTE LA ENERGÍA*** (pase 36, 2026-12-07)

Automotive `N240` dejó la predicción nacional más fiable de esta flota: *«en cualquier plano nuevo,
mirar primero a las instituciones holandesas»* (RIVM, EUPL-1.2, el único artefacto institucional de
ocho momentos regulados). Este plano aporta el **segundo** Estado que publica — y el contraste es más
informativo que la coincidencia.

La organización `ConsumerDataRight` es del **Commonwealth of Australia** (consta en el `LICENSE`:
«Copyright (c) 2022 Commonwealth of Australia»). Siete repos, **MIT** —más permisiva que la EUPL-1.2
holandesa, que es copyleft con lista de compatibilidad—:

| Repo | ★ | Licencia | Estado |
|---|---|---|---|
| `mock-register` | 28 | MIT | 🟢 vivo 2026-10-15 |
| `mock-data-holder` (**banca**) | 20 | MIT | 🟢 vivo 2026-10-15 |
| `mock-data-recipient` | 15 | MIT | 🟢 vivo 2026-10-15 |
| `authorisation-server` | 8 | MIT | 🟢 vivo 2026-10-15 |
| `sandbox` | 9 | **sin licencia** | 🟢 vivo 2026-10-07 |
| **`mock-data-holder-energy`** | **5** | MIT | 🔴 **ARCHIVADO 2023-11-29** |

★★★ **De siete repos, el ÚNICO archivado es el de energía.** Mismo organismo, misma licencia, mismo
régimen estatutario (Part IVD, *Competition and Consumer Act 2010*), mismo programa — y la variante
energética tiene **4× menos estrellas que la bancaria y murió tres años antes**.

⇒ **Refinamiento de `N240`: que un Estado publique no dice nada sobre si MANTIENE. Y dentro de un
mismo régimen de portabilidad de datos, el sector energético es el que recibe el artefacto
abandonado.** Hay que comprobar `archived` **por repo**, nunca por organización. Un Estado publicador
es una buena señal; un Estado publicador **en este sector** hay que verificarla repo a repo.

---

## T215 — 🟢 **`in:name` RESCATA UN TÉRMINO QUE ESTA KB HABÍA RETIRADO POR INSEARCHABLE: `"Green Button"` 355.315 → 193** (pase 36, 2026-12-07)

`intel/trends.md:1083` registró `"Green Button"` entre los **«protocolos que GitHub no puede
buscar»**, con **355.315** resultados. Medido de nuevo este pase, con un calificador de campo:

| Consulta | Resultados |
|---|---|
| `"Green Button"` (como la midió el pase anterior) | **355.315** |
| `"Green Button" in:name` | **193** |
| `greenbutton in:name,description` | **97** |

⇒ **El término no era insearchable: faltaba el calificador.** Sin `in:*`, GitHub busca también el
README, y «green button» aparece en la documentación de cualquier interfaz con un botón verde.
🟢 **Enmienda de método, barata y aplicable retroactivamente: antes de declarar un término saturado o
inservible por volumen, RE-MEDIRLO con `in:name` y con `in:name,description`.** Esta KB tiene una
lista de términos retirados por volumen; **al menos uno de ellos era un error de calificador, no de
término.** Candidatos a re-medir con este arreglo, nominados abajo.

---

## T216 — 🟢 **EL `422` COMO DISCRIMINADOR POSITIVO: QUINTA REPRUEBA DE `T111` CON CONTROL, SEGUNDA DE `T206`** (pase 36, 2026-12-07)

Control corrido otra vez en este pase, porque el *prompt* de la flota sigue mandando el paso roto:

| Canal | Repo real (`ndokter/dsmr_parser`) | Repo **fabricado** |
|---|---|---|
| `curl -sI https://github.com/…` | **403** | **403** ← indistinguibles |
| `gh api search/repositories -f q='repo:…'` | **`1`** | **`422 Validation Failed`** ✅ |

⇒ **`curl -sI`, que es lo que el *prompt* de la flota exige, NO PUEDE distinguir un repositorio real
de uno inventado.** Un pase que lo siguiera literalmente rechazaría todas las filas reales, o —leyendo
«no es 404, luego existe»— **aceptaría cualquier fabricación**. El `422` no es un fallo: es la
respuesta que **prueba la inexistencia**.
🟢 **Los 20 repos citados en este pase se verificaron 20/20 por este canal**, y las licencias por un
200 en `raw.githubusercontent.com`. ⚠️ **Hay que corregir esto en los doce prompts de industria.**

---

## T217 — ⚠️ **UNA CONSULTA DE CUATRO PALABRAS SIN COMILLAS DEGENERA EN *OR*, Y UNA GRANJA DE CHAIN-LISTS DE ETHEREUM OCUPA EL TOPE** (pase 36, 2026-12-07)

`smart meter data access in:name,description` → 22 repos. **Los tres primeros por estrellas no tienen
nada que ver con contadores:**

| Repo | ★ | Qué es realmente |
|---|---|---|
| `Nate0634034090/nate.283090` | **70** | volcado JSON de *chain-list* de Ethereum |
| `Mahmoodmonfared/Ethereum-Mainnet-chainld-…` | 17 | ídem |
| `KeKo6988/Karma` | 7 | ídem |

El primer resultado **de dominio** aparece en cuarta posición (`NEXXTLAB/go-smarty-reader`, 11 ★).
⇒ **Las cuatro palabras se evalúan de forma laxa y «data»/«access»/«name» aparecen en el JSON de una
chain-list.** Cuarta especie de decoy cripto registrada por esta KB.
🟢 **Regla:** una consulta de ≥3 palabras comunes **debe** entrecomillarse o acotarse con `in:name`;
si no, el tope del censo lo ocupa ruido con más estrellas que la señal. Medido: con `in:name` el
mismo concepto da censos de 1 y 2 cifras y **sin** granja cripto.

## T218 — ★★★ **PUERTA 16, LA PUERTA DEL AUTO-INFORME: cuando el obligado se mide a sí mismo, la oferta abierta se forma alrededor del INSTRUMENTO y no del DEBER** (pase 37, 2026-12-08)

La 14 preguntaba cómo es la **salida** del deber; la 15, cuál es su **entrada**. La 16 pregunta
**quién mide al obligado**. Cuando la respuesta es *«él mismo»*, el mercado abierto no construye el
expediente: construye el **medidor**, y se lo vende a quien ya quería medirse por motivos de coste.
Medido en este plano: la capa del medidor de energía de TI suma **4.728 ★ y es permisiva 5 de 5**,
mientras la población del indicador que la ley nombra son **11 repos con techo de 4 ★ y 8 sin
licencia**. **El instrumento tiene mercado propio; el deber no.** ⇒ Antes de dimensionar un
compromiso sobre un deber auto-informado, pregúntese **qué parte del instrumento el obligado ya
compró por otra razón** — ahí está el presupuesto, y es la parte que no hay que construir.

## T219 — ★★★ **LA POBLACIÓN ABIERTA DE UN INDICADOR SIGUE SU FAMA, NO SU OBLIGATORIEDAD** (pase 37, 2026-12-08)

El Reglamento (UE) 2024/1364 nombra **cuatro** indicadores y los cuatro obligan igual. Sus
poblaciones, con consulta entrecomillada: `"power usage effectiveness"` **11**,
`"water usage effectiveness"` **2**, `"energy reuse factor"` **0**,
`"carbon usage effectiveness"` **0**. Y la norma que los **define**, `"ISO 30134"`, tiene **0
repositorios en el mundo**. El único con población es el que ya era famoso **antes** de ser
obligatorio. ⇒ ***!!! **NO SE PUEDE ESTIMAR EL ESFUERZO DE UN DEBER MULTI-INDICADOR A PARTIR DE SU
INDICADOR MÁS CONOCIDO: AQUÍ SE HABRÍA ERRADO EN TRES DE CUATRO, Y EN DOS DE ELLOS POR UN FACTOR
INFINITO.*** !!!*** Refina `T33` (el software sigue al esquema): **sigue al esquema sólo donde el
esquema ya era famoso.**

## T220 — 🔴🔴🔴 **EL ARTEFACTO PERMISIVO MÁS ESTRELLADO QUE TOCA EL INDICADOR LO TRAE COMO CONSTANTE CON VALOR POR OMISIÓN FÍSICAMENTE IMPOSIBLE** (pase 37, 2026-12-08)

`mlco2/codecarbon` (**1.961 ★**, MIT, push 2026-12-07), leído en el clon `0db50ce`:
`emissions_data.py:48` → **`pue: float = 1`**; `:49` → **`wue: float = 0`**;
`emissions_tracker.py:691` → `self._set_from_conf(pue, "pue", 1.0, float)`; `:1515-1516` →
`power *= self._pue; energy *= self._pue`. **`PUE = 1` es un centro de datos sin pérdidas, que no
existe; `WUE = 0`, uno que no consume agua.** Por omisión la herramienta **afirma que valen cero
exactamente las dos cantidades que el reglamento existe para recoger**, y no avisa. ⇒ Reproduce
`automotive-32` («todo el peso en estrellas del plano es una constante en un fichero de
configuración») **en una segunda industria**, y aquí la constante es además **el valor imposible**.
⚠️ Corroboración externa independiente: una ingeniería alemana titula un artículo
*«A PUE from the data sheet is not a measurement»*.

## T221 — 🟢🟢 **Y LA DISCIPLINA DE TRES VALORES YA VIVE DENTRO DEL MISMO REPOSITORIO: LA RECOMENDACIÓN ES UNA MIGRACIÓN, NO UNA INVENCIÓN** (pase 37, 2026-12-08)

El mismo `codecarbon`, en su salida **SCI** (la nueva, alineada a estándar), **rehúsa** la
sustitución: `sci.py:103-104` lleva el comentario literal *«Task data carries no PUE; report it as
unknown rather than 1»* y devuelve `None`; `tests/test_sci_output.py:268` **lo asserta con
`assertIsNone`**. ⇒ ***!!! **LAS DOS CONDUCTAS CONVIVEN: UN 1 SILENCIOSO EN EL `dataclass` VIEJO Y UN
«DESCONOCIDO ≠ 1» CON TEST EN LA RUTA NUEVA. LA DISCIPLINA QUE ESTA FLOTA RECOMIENDA DESDE
automotive-32 NO HAY QUE INVENTARLA NI CONVENCER A NADIE DE ELLA: HAY QUE MOVERLA AL VALOR POR
OMISIÓN.** Un hallazgo que se vende como *deuda técnica localizada* vale mucho más que uno que se
vende como *error de diseño*.*** !!!***

## T222 — ★★★ **EL DEBER ES UN COCIENTE Y LA OFERTA ABIERTA ESTÁ COMPLETA SÓLO EN LA MITAD DE ABAJO** (pase 37, 2026-12-08)

`PUE = energía total de la instalación / energía del equipamiento de TI`. **Denominador** (lo que el
operador ya sabe): `scaphandre` 2.021 ★ Apache-2.0, `codecarbon` 1.961 ★ MIT, `zeus` 393 ★
Apache-2.0, `powerapi` 256 ★ BSD-3, `perun` 97 ★ BSD-3 ⇒ **4.728 ★, permisivo 5 de 5, vivo 5 de 5 —
la capa mejor licenciada que esta KB ha medido en 37 pases.** **Numerador** (lo que el deber
necesita): **42 repos reales**, techo `openDCIM` **372 ★ sin fichero de licencia**. ⇒ ***!!! **UN
COCIENTE NO SE CALCULA CON UNA MITAD. REGLA DE CENSO NUEVA Y TRANSFERIBLE A LAS DOCE INDUSTRIAS:
CUANDO EL INDICADOR DE UN DEBER ES UNA RAZÓN, CENSE CADA TÉRMINO POR SEPARADO — JUNTOS DAN UN NÚMERO
QUE NO SIGNIFICA NADA.*** !!!***

## T223 — ★★ **SÉPTIMA FORMA DE SEÑUELO DE ACRÓNIMO, Y LA PRIMERA CUYO ORIGEN ES UNA CONVENCIÓN DEL SISTEMA DE FICHEROS** (pase 37, 2026-12-08)

`DCIM in:name,description` = **779**; `"data center infrastructure management"` = **40** y
`"data centre …"` = **2** ⇒ **42 reales, 5,4 % de señal.** Los ocupantes: **`DCIM camera` 34** —
`/DCIM/` es el directorio que el estándar **DCF** obliga a crear a toda cámara digital, así que el
acrónimo del plano es literalmente **la carpeta de fotos de cualquier teléfono** — y
**`DCIM imgui` 5** (`floooh/dcimgui`, 107 ★, MIT, Dear ImGui). Frente a los señuelos ya registrados
(`CCS` = *Claude Code Stats*, `I-REC` = widgets Android, `LCA` = taxonomía del NCBI, `ISA`, `R169`,
`PUE`), **este no viene de otro proyecto ni de otro dominio: viene de un estándar de
almacenamiento**, y por eso su población es inagotable y crece con cada teléfono.

## T224 — 🔴🔴 **FORMA DE LICENCIA NUEVA: DECLARADA EN METADATO, CERO BYTES DE TEXTO** (pase 37, 2026-12-08)

`opendcim/openDCIM` (**372 ★**, el líder del numerador) **anuncia «GPL v3» en su descripción de
GitHub** y **no trae fichero de licencia**: **27 rutas sondeadas** (17 nombres × 2 ramas con
variantes de caja, más `LICENSE.html`, `gpl.txt`, `gpl-3.0.txt`, `COPYING.GPL`, `docs/LICENSE`,
`doc/LICENSE`, `LICENSE-GPL`, `GPL`, `LICENSE.GPL3`, `license.html`) **todas 404**, con **control
`master/README.md` → 200**. El campo `license` de la API es **`null`** — ni `NOASSERTION`: **nada**.
⇒ **Es el INVERSO de la *licencia puntero* de `valhalla` que `automotive-32` retiró como clase: allí
el fichero existía y apuntaba a otro; aquí no hay fichero y apunta la prosa.** Y la prosa de una
descripción **la edita el mantenedor cuando quiere y no es un instrumento de concesión.** ⇒ Añádase a
la taxonomía de `T9`: **séptima forma, *metadata-only*.**

## T225 — ★★★ **EL LÍMITE DEL VERTICAL NO ES UNA INTEGRACIÓN QUE FALTA: ES UNA DIMENSIÓN QUE FALTA, W CONTRA Wh** (pase 37, 2026-12-08)

`netbox-community/netbox` (**22.050 ★**, Apache-2.0, push 2026-12-08) es el *source of truth* de
infraestructura más grande que existe. Medido en `netbox/dcim/models/power.py` (6.261 B):
`PowerFeed` tiene **`phase`, `voltage`, `amperage`, `max_utilization`** (`help_text` literal:
*«Maximum permissible draw (percentage)»*) y **`available_power`** con `editable=False`. Contando
sobre `power.py`, `racks.py` y `device_components.py`: **`kwh` 0 · `energy` 0 · `consumption` 0 ·
metrología 0** (los 4 aciertos de `meter` son subcadenas de `diameter`, atribuidos uno por uno). ⇒
***!!! **MODELA POTENCIA PERMISIBLE DE PLACA; EL DEBER PIDE ENERGÍA MEDIDA DE UN AÑO. NINGUNA
CANTIDAD DE DATOS CORRECTOS EN NETBOX PRODUCE UN `PUE`, PORQUE LA MAGNITUD NO ESTÁ EN EL ESQUEMA.
PREGUNTA DE DILIGENCIA NUEVA PARA TODA LA FLOTA: ¿EL VERTICAL TIENE LA MAGNITUD, O SÓLO LA ENTIDAD?
— se responde leyendo tres ficheros del modelo de datos y ahorra una integración entera.*** !!!***
🟢 Y es buena noticia comercial: **no hay que sustituirlo**, hay que poner la serie temporal al lado.

## T226 — ★★ **EL DEBER CAMBIA DE ESPECIE EN CADA REGIÓN: INFORME, CAP DE INGENIERÍA, PARCHE ESTATAL Y CONDICIÓN FISCAL** (pase 37, 2026-12-08)

Las cuatro regiones obligan sobre el mismo objeto y **ninguna obliga igual**. **EMEA**: informar a un
**registro público** (≥500 kW de potencia de TI instalada) y, desde 2026, recibir una **etiqueta
A–G** que se genera sola. **APAC**: un **cap de ingeniería ex ante** — China exige `PUE ≤ 1,5` a
obra nueva por **norma nacional obligatoria** desde noviembre de 2022, y Singapur ata el `PUE` a una
**licencia** con multas de hasta **1 M S$**. **North America**: **no hay deber federal** y el deber
estatal que existe es sobre todo de **agua**. **LATAM**: el deber **no se impone, se compra** — en
Brasil es una **condición de elegibilidad a un régimen fiscal**. ⇒ ***!!! **CUATRO ESPECIES DE DEBER
SOBRE UN MISMO OBJETO, Y CADA UNA TIENE OTRO INTERLOCUTOR, OTRA PRUEBA DE ACEPTACIÓN Y OTRO CICLO DE
VENTA: UN INFORME SE AUDITA, UN CAP SE HOMOLOGA EN OBRA, UN PARCHE ESTATAL SE INVENTARÍA Y UNA
CONDICIÓN FISCAL SE ACREDITA ANTE HACIENDA. VENDER EL MISMO ENTREGABLE EN LAS CUATRO ES EL ERROR MÁS
CARO DE ESTE PLANO.*** !!!***

## T227 — ★★★ **EXTIENDE LA PREGUNTA DE automotive-32: AQUÍ EL OBLIGADO NO ES QUIEN DEBE CUMPLIR NI QUIEN DEBE COMPRAR, SINO QUIEN QUIERE UN BENEFICIO FISCAL** (pase 37, 2026-12-08)

`automotive-32` añadió al repertorio *«¿quién debe COMPRAR?»* al encontrar un pliego de compra
pública que obligaba donde el regulador no. Brasil añade un tercer sujeto: la **Lei 15.504/2026**
(sancionada **2026-09-15**, el régimen *Redata*) **no manda medir a nadie**; condiciona la
**habilitación a un régimen especial de tributación** a cumplir criterios e indicadores de
sostenibilidad **y a publicar informes periódicos en sitio accesible**. ⇒ ***!!! **TERCERA PREGUNTA
DEL REPERTORIO: «¿QUIÉN QUIERE EL INCENTIVO?». Es el interlocutor más fácil de los tres —**no hay
que convencerlo de que el deber existe, porque es él quien pide entrar**— y la prueba de aceptación
es documental, no una inspección. El ciclo de venta más corto de los cuatro regímenes de este
plano.*** !!!*** ⚠️ **Límite:** los umbrales concretos (`PUE ≤ 1,2` y `WUE ≤ 0,05 L/kWh`) constan en
la **MP 1.318/2025** que precedió a la ley; **no se confirmó que sobrevivieran al texto sancionado**,
que remite a reglamento. **No vender el número.**

## T228 — 🔵 **EL REGULADOR SE VOLVIÓ EL PRODUCTOR DEL ARTEFACTO: LA ETIQUETA SE GENERA SOLA DESDE EL DATO YA REPORTADO** (pase 37, 2026-12-08)

El acto delegado **C(2026) 3472**, de **2026-09-21**, construye sobre el 2024/1364 una **etiqueta de
sostenibilidad A–G obligatoria** para centros de datos de **≥500 kW**, calificada sobre **`PUE` y
`WUE`**, y **generada automáticamente por la base de datos europea a partir del dato ya reportado**.
⇒ **El obligado no produce la etiqueta: la recibe.** Eso traslada todo el valor aguas arriba, al
**número que se envía**, y convierte un error de medición en una **letra pública** — un riesgo
reputacional con formato de electrodoméstico. 🔴 **ESTADO DISPUTADO ENTRE FUENTES SECUNDARIAS:** unas
lo dan por **adoptado** el 21-09-2026 con escrutinio de dos meses prorrogable por dos; otras lo
describen como **propuesta**; una lo cita como *Delegated Regulation (EU) 2026/7000*. **Las bandas
que circulan (`PUE` A ≤ 1,15 / G > 1,90 y `WUE` A ≤ 0,10 / G > 1,00) y la fecha de generación
automática del 2027-08-15 son de FUENTE ÚNICA y NO están verificadas: no venderlas.**

## T229 — ⚠️ **UN CENSO SIN COMILLAS INFLÓ EL PLANO 2,8× Y UN CENSO DE ACRÓNIMO LO INFLÓ 1.221 VECES — EN EL MISMO PASE Y EN DIRECCIONES OPUESTAS** (pase 37, 2026-12-08)

Dos fallos de instrumento, medidos: **(1)** `power usage effectiveness in:name,description` **sin
comillas** da **31** y entrecomillado da **11** ⇒ **2,8× de inflación** (quinta reprueba de `T217`).
**(2)** El censo de ancla sobre la KB con `PUE` dio **1.221** aciertos y con `MID` **332**;
**atribuidos uno por uno, los reales son 0 y 0** — son las subcadenas castellanas de *puede*,
*después*, *midió*, *midieron*. ⇒ ***!!! **EL MISMO PASE MIDIÓ LAS DOS DIRECCIONES DEL ERROR: SIN
COMILLAS SE INFLA LA OFERTA EXTERNA, Y SIN FRONTERA DE PALABRA SE INFLA LA COBERTURA PROPIA — Y LA
SEGUNDA ES PEOR, PORQUE HACE DESCARTAR UN PLANO VIRGEN POR YA-TRABAJADO. EN UNA KB EN CASTELLANO,
TODO ACRÓNIMO DE TRES LETRAS DEBE CENSARSE CON `\bXXX\b` Y RESPETANDO LA CAJA.*** !!!*** Esta KB
estuvo a un acrónimo de no escribir este pase.

## T230 — ★★★ **UN DEBER DE CONDUCTA SE CENSA EN DOS EJES: LADO DEL CONTADOR × DOMINIO TEMPORAL. LA OFERTA ABIERTA LLENA TRES CELDAS DE CUATRO** (pase 38, 2026-12-08)

El pase 37 enseñó que un KPI con forma de cociente se censa término a término. Un deber de
**conducta** necesita una **matriz**. Medido en el plano del *ride-through*: **carga × milisegundos
= 1** (`"large load" ride-through`), **generador × milisegundos = 448** (`"grid forming"` 314 +
`"transient stability"` 114 + `"IEEE 1547"` 20), **carga × precio = 741** (`"demand response"` 589 +
`"OpenADR"` 152). ⇒ ***!!! **LA FÍSICA ESTÁ RESUELTA EN EL LADO EQUIVOCADO DEL CONTADOR Y EL LADO
CORRECTO ESTÁ RESUELTO EN EL DOMINIO TEMPORAL EQUIVOCADO. Un censo de un solo eje declara
«cubierto» un plano que está vacío, y la palabra comercial que tapa la diferencia —«flexibilidad»—
la usan los dos mundos para decir cosas que no se pueden sustituir.*** !!!*** Aplicable a las doce
industrias: **(a) ¿a qué lado de la frontera regulada obliga?, (b) ¿en qué constante de tiempo se
verifica?**

## T231 — 🥇🥇 **LA CAPA AGÉNTICA NO NACE DONDE ESTÁ LA OBLIGACIÓN: NACE DONDE YA HABÍA UN SIMULADOR AL QUE LLAMAR** (pase 38, 2026-12-08)

Los pases 33, 34, 35, 36 y 37 midieron **capa agéntica = CERO** en cinco planos consecutivos. Este
pase la encuentra **poblada y permisiva**: `Power-Agent/PowerMCP` **250 ★ MIT** y
`Power-Agent/PowerSkills` **93 ★ MIT**. **La diferencia no es la madurez del agente: es la especie
del deber.** Los cinco planos anteriores eran deberes **documentales** (certificar, etiquetar,
declarar) sin herramienta previa que envolver; éste es un deber **de ingeniería** sobre un dominio
que ya tenía simuladores desde los años noventa. ⇒ **Para predecir si un plano tendrá capa agéntica,
no mires el deber: mira si existe una herramienta ANTERIOR al deber a la que un MCP pueda llamar.**

## T232 — 🔴🔴 **EL RIESGO DE LICENCIA SE MUDÓ DEL AGENTE AL MOTOR QUE EL AGENTE INSTALA** (pase 38, 2026-12-08)

`PowerMCP` es **MIT** (1.068 B `ff9add31be2d`) y expone **17 motores**. **De los 17, el único que
sabe simular un transitorio —y por tanto el único con el que se verifica un *ride-through*— es
ANDES**, y `CURENT/andes` (398 ★) es **GPL-3.0-or-later** (35.915 B `1c5876998026`) etiquetado
`NOASSERTION`. En el `pyproject.toml`, leído en bytes: `andes      = ["andes"]`, y el README ofrece
`pip install "powermcp[opensource]"`. Los otros 16 fallan **por dominio, no por licencia**:
pandapower y OpenDSS son régimen permanente, PyPSA y GenX expansión de capacidad, Egret
optimización. ⇒ ***!!! **AUDITAR LA LICENCIA DE LA CAPA AGÉNTICA YA NO BASTA: HAY QUE AUDITAR EL
GRAFO DE `extras` QUE INSTALA, PORQUE AHÍ VIVE EL COPYLEFT — Y EN ESTE CASO EL `extra` SE LLAMA
LITERALMENTE `opensource`.*** !!!

## T233 — 🥇🥇 **`NOASSERTION` NO ES UN VALOR, SON CUATRO COSAS, Y EL TAMAÑO DEL FICHERO LAS SEPARA POR UNA SOLA PETICIÓN** (pase 38, 2026-12-08)

Cuatro repos del mismo plano, los cuatro `NOASSERTION`, leídos en bytes: `e2nIEE/pandapower`
(1.342 ★) es **BSD-3 completa** (1.702 B) — falso negativo; `CURENT/andes` (398 ★) es **GPL-3
vírica** (35.915 B) — falso negativo peligroso; `dss-extensions/OpenDSSDirect.py` (119 ★) es una
**variante BSD de laboratorio** (2.442 B); y `thingsboard/thingsboard` (**22.761 ★**) es una
**Business Source License 1.1** (6.844 B) — **falso positivo comercial**. 📌 **Clasificador barato:
`NOASSERTION` + fichero >5 kB ⇒ casi siempre copyleft embebido, porque GPL/AGPL traen su texto
completo (~35 kB) y las permisivas caben en 1-2 kB.** 🔵 Reconfirma automotive-33 («el campo SPDX se
equivoca en las dos direcciones») con **tres falsos negativos y un falso positivo en un solo plano**.

## T234 — 🔴🔴 **DIECISÉIS LÍNEAS DE PREÁMBULO AMABLE LE CUESTAN A UN REPO SU ETIQUETA SPDX** (pase 38, 2026-12-08)

El `LICENSE` de ANDES empieza por `ANDES: Python Software for Symbolic Power System Modeling and
Numerical Analysis` y `Copyright (c) 2015-2026 Hantao Cui`, y sólo en la **línea 6** dice *«under
the terms of the GNU General Public License… either version 3 of the License, or (at your option)
any later version»*, con la GPLv3 íntegra desde la línea 18. **El emparejador de GitHub exige el
texto canónico desde el primer byte: un encabezado propio, aunque NOMBRE la licencia en prosa,
degrada el repo a `NOASSERTION`.** ⇒ **Y `NOASSERTION` se lee universalmente como «se les olvidó la
licencia», que es lo contrario de la verdad: aquí significa «copyleft fuerte, bien declarado, mal
emparejado».** 📌 **Consejo de práctica para lo que publique Globant: el texto de licencia va
primero y sin tocar; la cortesía, en el `README`.**

## T235 — 🥇 **`422` EN `search/repositories` NO SIGNIFICA «RENOMBRADO»: SIGNIFICA «NO INDEXADO», Y ESO TIENE DOS CAUSAS CON CONSECUENCIAS OPUESTAS** (pase 38, 2026-12-08)

education-p1076 dejó la regla «`ls-remote` exit=0 + `repo:` 422 ⇒ existe con otro nombre».
**Probada en seis repos, acierta en tres.** **Traspasos PROBADOS POR HASH:**
`NREL-Sienna/PowerSimulationsDynamics.jl` → `Sienna-Platform/…` (los dos HEAD en
`03acde980eaae3e6c41a71958bce1556d05c1ab9`) y `intelligent-environments-lab/CityLearn` →
`citylearn-project/CityLearn` (los dos en `c097e442283d2f57fb982b5897b2ff46044ddad9`). **Vivos, con
slug CORRECTO y simplemente no indexados:** `OpenIPSL/OpenIPSL` (0 resultados **sin** 422),
`openremote/openremote` y `NREL/ssc`. 📌 **El test que los separa: una búsqueda POR NOMBRE. Si
aparece el artefacto bajo OTRO dueño, es traspaso y se prueba comparando los HEAD; si aparecen sólo
HERMANOS del mismo dueño, es falta de índice y la cita original era correcta.** 🔴 **Y `ls-remote`
exit=0 no dice nada del slug: sigue la redirección de renombrado en silencio.**

## T236 — 🔴 **NO HAY CANAL DE REDIRECCIÓN EN ESTE ENTORNO, Y `curl -sI` FALLA CON EXIT 0** (pase 38, 2026-12-08)

Octavo pase consecutivo de la flota con `curl -sI` ciego, **y el prompt programado sigue
prescribiéndolo**. Lo nuevo medido: **devuelve `HTTP/1.1 403 Forbidden` con `exit 0`** —falla en
silencio— y **`curl -s -o /dev/null -w '%{http_code} -> %{redirect_url}'` TAMBIÉN da 403 con
`redirect_url` vacío contra el HTML de `github.com`, en 4 de 4 slugs incluido un control sano**,
mientras da **200 contra `raw.githubusercontent.com`**. ⇒ **La redirección de renombrado, que en una
red abierta se resolvería en una petición, aquí no se puede leer: el único canal es la búsqueda por
nombre.** 📌 **Ficheros: `curl -s -o FILE -w '%{http_code}'` contra `raw.githubusercontent.com`.
Repos: el `exit` de `git ls-remote -h … >/dev/null 2>&1`, NUNCA con `| wc -l`, que nulifica `$?`.**

## T237 — ★★ **EL DEBER YA ES EXIGIBLE EN UN SOLO SITIO DEL MUNDO Y NO ES UNA NORMA NACIONAL** (pase 38, 2026-12-08)

Fuente secundaria, fechada. El único deber de *ride-through* de gran carga **en vigor** es
**ERCOT NOGRR 282**, desde **2026-08-01** — un protocolo de un operador de Texas. Por encima,
**FERC ordenó a NERC el 2026-07-16** presentar normas de fiabilidad y criterios de registro de
**carga computacional** con plazo **2026-12-31**, y **la FAQ de NERC dice que hoy NO existen normas
específicas de *ride-through* de tensión para grandes cargas**, en desarrollo bajo **Proyecto NERC
2026-03**, con la fase II prevista en FERC el **2027-03-01**. **PJM** propuso mínimos propios y
**MISO** pidió vigencia **2026-12-04**. ⇒ **El obligado real de hoy está en Texas, el deber federal
nace en tres semanas, y la norma que todos citan todavía no existe.** ⚠️ **No pude leer la FAQ:
`nerc.com` no resuelve en este entorno.**

## T238 — ★★ **CUATRO REGIONES, CUATRO INSTRUMENTOS JURÍDICOS DISTINTOS PARA LA MISMA FÍSICA** (pase 38, 2026-12-08)

**North America: NORMA DE FIABILIDAD** (ERCOT en vigor; NERC/FERC en tres semanas). **EMEA:
CONTRATO** — acuerdos de conexión flexible que condicionan el acceso a reducir carga en punta, más
**AI.grids** (lanzada **2026-06-03**, **48 entidades**, con RTE, Swissgrid y Alliander) y
**Horizon Europe** (**30 M€** en 2026 y **20 M€** en 2027 para modelos de IA de gestión de red).
**APAC: CONDICIÓN DE OBRA** — Singapur, Malasia y Corea del Sur exigen planes de almacenamiento y de
gestión de restricción junto a la evaluación de impacto en red, y **Johor prohibió** nuevas
instalaciones Tier 1 y 2 por agua. **LATAM: INCENTIVO FISCAL** — Brasil, **Ley 15.504 (REDATA) de
2026-09-15**. ⇒ **Reconfirma `T226` del pase 37 en un plano completamente distinto: el OBJETO
converge y la ESPECIE del deber diverge. Y la especie decide el interlocutor: regulador técnico,
abogado de contrato, autoridad de licencia de obra, o ministerio de hacienda.**

## T239 — 🥇 **EL CUELLO DE BOTELLA DE LATAM YA NO ES LA GENERACIÓN: ES EL PARECER DE ACCESO, Y ESTÁ CUANTIFICADO** (pase 38, 2026-12-08)

Fuente secundaria. **Brasil: 205 centros de datos en operación** (Ministerio de Minas y Energía,
junio de 2026) y **38 GW de solicitudes de parecer de acceso**; los estudios federales de conexión
pasaron de **19,8 a 26,2 GW en poco más de dos meses**; **ANEEL autorizó en septiembre de 2026 el
acceso directo a la red de transmisión de alta tensión**, con **1,8 GW** previstos para 2033. Brasil
concentra **más del 40 %** de la inversión en centros de datos de la región (Ascenty, ODATA, más
Oracle, Amazon y Meta). **Chile**: la Comisión Nacional de Energía advirtió que la expansión de la
infraestructura **no sigue el ritmo** de la demanda, y el litigio ambiental ya hizo a Google
abandonar el diseño original de Cerrillos. ⇒ ***!!! **UNA REGIÓN CON ENERGÍA LIMPIA ABUNDANTE Y UNA
RED QUE NO LA LLEVA DONDE HACE FALTA: el entregable de LATAM en este plano no es el deber de
conducta —que no existe aún— sino el EXPEDIENTE DE ACCESO, y ése se paga hoy.*** !!!
⛔ **NO CITABLE: Chile 624 MW contra 166 MW operativos, metodologías distintas.**

## T240 — 🔵 **UN DEBER DE MILISEGUNDOS NO SE PUEDE DEMOSTRAR CON LA TELEMETRÍA QUE EL CLIENTE YA TIENE** (pase 38, 2026-12-08)

Consecuencia operativa de `T230` que conviene decir aparte, porque es la que rompe presupuestos. La
telemetría instalada de un centro de datos (y la de las plataformas IoT del plano: ThingsBoard,
OpenEMS) muestrea en **segundos o minutos**, porque se construyó para facturación, capacidad y
`PUE`. **Un hueco de tensión dura entre 80 y 200 milisegundos.** ⇒ **El dato que prueba el
cumplimiento no está en el histórico del cliente y no se puede reconstruir: exige instrumentación
nueva en el punto de conexión, y por eso `"phasor measurement"` (89 repos) pertenece a este plano y
`"demand response"` (589) no.** 📌 **Antes de prometer un informe de cumplimiento, pregunta la
FRECUENCIA DE MUESTREO del dato disponible y compárala con la constante de tiempo del deber. Si
difieren en tres órdenes de magnitud, el proyecto empieza por un sensor, no por un modelo.**

## T241 — 🥇🥇🥇 **EL TIER ABIERTO DE UN DEBER SIGUE A QUIÉN TIENE EL DERECHO DE VERIFICAR, NO AL FORMATO DEL ARTEFACTO** (pase 39, 2026-12-08)

Medido en un solo plano con las dos mitades abiertas: el *Eichrecht* alemán le da al **cliente final**
el derecho de comprobar por su cuenta la medida que le facturan ⇒ el verificador tiene que ser
distribuible ⇒ `Eichrecht` **14** repos y `OCMF` **33**, con **cuatro reimplementaciones permisivas**.
La MID 2014/32/EU y la OIML R 46 reservan la evaluación de conformidad a un **organismo notificado**
⇒ no hay nada que distribuir ⇒ `WELMEC` **0**, `"OIML R46"` **0**, `"MID 2014/32"` **0**,
`"C12.46"` **0**, `"smart meter" "type approval"` **0**. **Mismo continente, misma década, mismo tipo
de artefacto (un fichero), oferta opuesta.** Corrige el §174 de automotive-p1078, que atribuía la
diferencia al **formato** del artefacto de cumplimiento. **Pregunta de compra: ¿el deber le da a un
tercero el derecho de comprobar el número?** Si sí → tier abierto, trabajo de **integración**. Si la
comprobación está reservada → sin tier, trabajo de **construcción**.

## T242 — 🥇🥇 **EXISTE UNA ESPECIFICACIÓN DE SOFTWARE DE CUMPLIMIENTO, PÚBLICA Y NUMERADA POR REQUISITO, SIN UNA SOLA IMPLEMENTACIÓN ABIERTA** (pase 39, 2026-12-08)

La **WELMEC Guide 7.2 *Software Guide*** es el documento con el que se evalúa la parte de software de
**MI-003** (contadores de energía activa) bajo la MID. Tiene ediciones **2019, 2020, 2021, 2022,
2023** y un **borrador 2026 (v7.4.1)** que ya cubre la **refundición** de la MID y de la directiva de
pesaje no automático. Sus requisitos están numerados y son citables: recuperación tras perturbación
(*«The software shall recover from a disturbance to normal processing»*) y número de dígitos
(**I3-9**, Anexo V art. 5.2). **Y `WELMEC` devuelve CERO repositorios en GitHub.** Es el hueco mejor
definido de este plano: una especificación estable con cero oferta. ⚠️ **No leída**: `welmec.org` dio
HTTP 000 en este entorno; los requisitos citados vienen de fuentes secundarias.

## T243 — 🥇🥇 **LA ASIMETRÍA DE OFERTA ABIERTA DEL CONTADOR VA EN CONTRA DE NORTH AMERICA, POR TRES ÓRDENES DE MAGNITUD** (pase 39, 2026-12-08)

`DLMS` **1.248** · `COSEM` **244** · `IEC 62056` **76** frente a `C12.19` **2** y `IS 15959` **2**.
Los **dos** repositorios del modelo de datos del contador norteamericano en todo GitHub son
`epri-dev/c12test` (12★, **congelado desde 2021-08-25**) y un generador de datos sintéticos de 1★.
**La región de mayor presupuesto es la desatendida en software abierto.** Un arranque en North
America no puede partir de un fork porque no hay de qué forkear; en EMEA o la India sí. Y el
contraste indio es más neto todavía: los 2 repos de `IS 15959` son **los dos de `cB-Sigma`, los dos
Apache-2.0**, uno de ellos un **simulador de contadores** — North America no tiene equivalente de
ninguna de las dos cosas.

## T244 — ★★ **DOS REGIONES MOVIERON EL MISMO DEBER EN EL MISMO AÑO EN DIRECCIONES OPUESTAS** (pase 39, 2026-12-08)

**Brasil hacia la autodeclaración:** INMETRO **Portaria 657/2025** sustituye desde **2026-01-01** la
**verificación inicial** —acto del Estado— por una **Declaración de Conformidad** del propio
solicitante de la aprobación de modelo, bajo supervisión del Inmetro. **India hacia la reverificación
estatal:** las **Legal Metrology (General) Fifth Amendment Rules, 2026** añaden una **Parte XIV
«Active Electrical Energy Meters»** al Octavo Anexo de las Rules de 2011, con aprobación de modelo,
**seguridad del software**, verificación inicial, reverificación tras reparación y **períodos de
reverificación en servicio**; entra en vigor **180 días después de la publicación** (≈ marzo de
2027). ⇒ **Un fabricante que venda en los dos mercados necesita dos expedientes que se contradicen en
quién firma.** El entregable inevitable es una **matriz de conformidad**, no un lector.

## T245 — 🥇 **TERCERA FALSIFICACIÓN CONSECUTIVA DE LA FLOTA DE «LATAM VA DETRÁS», Y AQUÍ BRASIL VA PRIMERO DE CUATRO** (pase 39, 2026-12-08)

education-p1076 midió Brasil **18 meses por delante** de Europa en atestación de credenciales;
automotive-p1078 lo midió arrancando **dos años antes que China** en frenado automático. En este
plano **Brasil es la única de las cuatro regiones que YA EJECUTÓ su reforma** (vigente 2026-01-01),
mientras North America redacta una norma para **finales de 2027** y la India espera **180 días**.
📌 **Tres planos, tres industrias, mismo resultado: dejar de cotizar LATAM como seguidor.**
⚠️ **Con el aviso de que la 657 puede estar suspendida** (ver T249).

## T246 — 🥇 **NORTH AMERICA ESTÁ REESCRIBIENDO LA NORMA DEL CONTADOR Y EL RELOJ ES 2027, CON HISTORIAL DE DESLIZAMIENTO** (pase 39, 2026-12-08)

`ANSI C12.1-2026` es la norma vigente. **`ANSI C12.46`, derivada de OIML R 46:2012 y ajustada a North
America**, es una norma de **ensayo de tipo** destinada a **sustituir a C12.1**, con publicación
coordinada de **C12.1, C12.10, C12.46 y C12.32** a **finales de 2027**. Para contadores de recarga de
VE rige **NIST Handbook 44 §3.40**, y la R 46 tiene un **anexo de recarga de VE** pensado para
puentearlo con los requisitos europeos. ⚠️⚠️ **El calendario ya se deslizó**: presentaciones
anteriores daban «expected publication 2020 o 2021». **No presentar 2027 como firme.** Y la propia
R 46 está en revisión (proyecto **TC12/p1**, lista de alta prioridad del Boletín OIML de enero de
2026) ⇒ **una norma en redacción derivada de una recomendación en revisión.**

## T247 — 🥇🥇🥇 **`NOASSERTION` TIENE AL MENOS SIETE CAUSAS DISTINTAS, Y EN CUATRO DE LAS SIETE SIGNIFICA LO CONTRARIO DE LO QUE SE LEE** (pase 39, 2026-12-08)

El pase 38 midió cuatro modos. El 39 añade tres, los tres leídos en bytes: **(5)** el fichero
contiene **dos licencias válidas** (`epri-dev/c12test`: **BSD-3-Clause + MIT**, 2.618 B
`8c810e16a8fc`) — un *manifiesto*, inemparejable por diseño; **(6)** **88 bytes de prosa de
cortesía** antes del texto canónico (`odoo/odoo`, **LGPL-3.0**, 43.529 B `abc09dad5f84`, 56.380★);
**(7)** **12 bytes de etiqueta HTML** como primer byte de un `LICENSE.md` (`idempiere/idempiere`,
**GPL-2.0**, 15.057 B `ff71df08df5d`). ⇒ ***REGLA OPERATIVA PARA TODA LA FLOTA: NUNCA CITAR UN
`NOASSERTION` COMO RIESGO SIN LEER LOS PRIMEROS 100 BYTES DEL FICHERO.*** El emparejador de GitHub
exige el texto canónico **desde el byte 0**, y Odoo fija el mínimo medido: **una línea en blanco y
una frase útil de 58 caracteres bastan para perder la etiqueta.**

## T248 — 🥇🥇 **UNA CONSTANTE DE IDENTIDAD DE LICENCIA SÓLO ES VÁLIDA SI LA RECETA ES INVARIANTE AL AJUSTE DE LÍNEA** (pase 39, 2026-12-08)

La constante MIT que automotive-p1078 ancló en siete ficheros de siete dueños —**1.020 B /
`fe2a9817987f`**— **se reproduce EXACTA** en un octavo fichero, de un cuarto contexto de dueño
(**Elster Solutions**, un fabricante de contadores), llegado desde **otra KB de la flota** y desde
**dentro de un fichero marcado `NOASSERTION`**. Pero sólo con la receta que **colapsa todo el espacio
en blanco**: la receta `anchored_ws` que la flota venía usando da **1.021 B / `5d0b062bb1f1`** y
**falla por un byte**. ⇒ **Lo que fallaba no era la muestra, era la receta.** El pase 34 de automotive
declaró la constante irreproducible; el 35 la acotó a los ficheros sin línea de título; **la variable
real es el AJUSTE DE LÍNEA.** 🔵 Cuarta vez que la flota mide un **byte invisible** como causa de una
diferencia de licencia (BOM UTF-8, salto final ausente, y aquí un **espacio al final de la línea 3**
de la BSD-3 de EPRI). **Ningún visor de diffs los muestra.**

## T249 — 🔴 **DOS INSTRUMENTOS DE ESTE PLANO QUEDAN SIN CONFIRMAR, Y UNO DE ELLOS ES EL QUE SOSTIENE EL TITULAR DE LATAM** (pase 39, 2026-12-08)

**(a)** Una única fuente secundaria afirma que la **Portaria INMETRO 657/2025 estaba SUSPENDIDA en
mayo de 2026**, esperando nueva deliberación y sin fecha de reimplantación. **No lo pude confirmar en
acto oficial** (`inmetro.gov.br` dio HTTP 000). **Si está suspendida, el titular «Brasil ya ejecutó»
de T245 se debilita** — pero la portaria **existe y su fecha de vigencia era 2026-01-01**, eso sí
está en dos fuentes. **(b)** La **fecha exacta de publicación en gazeta** de las *Fifth Amendment
Rules* indias no la localicé: el «≈ marzo de 2027» es **aritmética sobre los 180 días** a partir de
una publicación *reportada* a finales de septiembre de 2026, **no un dato leído**. ⚠️ **Y una fuente
afirma que la India obliga a sustituir todos los contadores estáticos por inteligentes a finales de
2026, lo que choca con el calendario de 2027: no lo pude confirmar y no lo uso.**

## T250 — 🔵 **LA CAPA AGÉNTICA DE ESTE DEBER ES CERO, Y LOS TRES ARTEFACTOS QUE EXISTEN SIRVEN AL LADO NO OBLIGADO** (pase 39, 2026-12-08)

`agent OCMF` **0** · `llm "smart meter" compliance` **0** · `agent "legal metrology"` **1** (y audita
**etiquetas de e-commerce**) · `mcp server "smart meter"` **3**, y los tres son de **lectura del
propio consumo** (`homewizard-mcp-server` MIT, `octopus-mcp` MIT, `mcp-wien` sin licencia). El deber
obliga al **fabricante** (aprobación de modelo) y al **Estado** (verificación); el software agéntico
abierto sirve al **cliente que lee su factura**. 🔵 **Segunda vez en cuatro pases** que la oferta
agéntica se coloca en el lado **no obligado** del mismo mercado (el pase 36 la encontró del lado del
*bypass*). ⇒ **En este plano no hay nada agéntico que customizar: el encargo es construir el primero.**

## T251 — 🔴 **UN CENSO DE ANCLA SE INVALIDA AL ESCRIBIRLO** (pase 39, 2026-12-08)

El pase 38 midió `OIML` **0** sobre esta KB y acto seguido publicó una nominación que contiene «OIML»
dos veces y `MID` cuatro. **Al re-censar, `OIML` daba 2 y `\bMID\b` daba 6, y los 8 aciertos eran la
nominación hablando del censo.** ⇒ **Al re-censar un plano nominado, excluir el texto de la
nominación o contar a mano.** 🟢 **Y queda resuelto el misterio de los «332 falsos positivos de
`MID`» que dejó el pase 38:** en una KB **en castellano**, `grep -i mid` empareja **«mide», «miden»,
«midió», «midiendo»** — el verbo que esta KB usa en cada párrafo. Con `\bMID\b` **y respetando la
caja** son 6. **El idioma de la KB es parte del instrumento de medida.**

## T252 — 🔵 **ESTE PLANO RECHAZA UNA CIFRA DE MERCADO, Y ES LA UNDÉCIMA PASADA CONSECUTIVA DE LA FLOTA QUE LO HACE** (pase 39, 2026-12-08)

No existe una cifra de tamaño de mercado del **software de metrología legal de contadores**: lo que
hay son cifras de «IA en energía» con **dispersión de ~1,3× para el mismo 2026** (**17,62 B USD**
según MarketsandMarkets, creciendo a 96,99 B en 2032 con **32,9 % CAGR**; frente a **22,82 B en
2025** → 60,6 B en 2030 con **21,4 % CAGR** de otra casa), y **ninguna de las dos mide este plano**.
⇒ **Los denominadores reales de este plano son administrativos y contables:** número de aprobaciones
de modelo vigentes, número de organismos notificados, **tamaño del parque de contadores y su
calendario de reverificación por categoría**. **Cotizar contra el parque, no contra el mercado de
IA.**

## T253 — 🥇🥇🥇 **CUANDO LA FECHA DEL DEBER ES FIRME Y LA DE SU ACTO DE EJECUCIÓN NO, EL ENTREGABLE ES EL CONTROL DE ACCESO CONFIGURABLE** (pase 40, 2026-12-08)

El pasaporte digital de la batería del Reglamento (UE) 2023/1542 obliga el **2027-02-18** —dentro de
**72 días**— para baterías de VE, LMT e industriales **de más de 2 kWh**. El aplazamiento de 2025
(Reglamento (UE) **2025/1561**) movió la **diligencia debida** de 2025-08-18 a **2027-08-18** y **no
tocó** la fecha del pasaporte. Y el **acto delegado que define quién puede acceder a los datos
restringidos se debía el 2026-08-18 y no está publicado** (una fuente lo da por incumplido, otra lo
sitúa en «Q4 2026»).

⇒ **El obligado tiene que construir, en 72 días, un portador cuyas reglas de lectura todavía no
existen jurídicamente.** La consecuencia de arquitectura es directa y es vendible: **los niveles de
divulgación tienen que ser POLÍTICA CONFIGURABLE, no niveles cableados.** 🥇 **Y el único artefacto
del plano que ya está construido así —`ODATANO/NIGHTPASS`, con tres niveles de divulgación— tiene
`license: null` y no concede nada.**
🔵 **Inversión exacta de automotive-p35**, donde el regulador propuso **aplazar el deber mismo**. Hay
**dos formas de retroceso regulatorio y sólo una alivia al obligado**: aplazar el deber, o aplazar lo
accesorio e incumplir el acto habilitante. **Esta es la segunda, y aprieta más que no retroceder.**
⚠️ **Las tres fechas son ATRIBUIDAS a fuentes secundarias concordantes. `eur-lex.europa.eu` dio
HTTP 000.**

## T254 — 🥇🥇🥇 **`forks > estrellas` ES EL INSTRUMENTO QUE ESTA KB LLEVABA 39 PASES NECESITANDO** (pase 40, 2026-12-08)

Todos los pases de esta KB han repetido que «las estrellas engañan en planos regulados». **El fork
discrimina donde la estrella no.** Medido sobre 21 repositorios del plano el 2026-12-08:

- **Los repos que una empresa tiene que EJECUTAR EN CASA para servir un pasaporte son los únicos con
  forks/★ > 1,0**: `sldt-semantic-hub` **2,25** · `sldt-digital-twin-registry` **2,21** ·
  `eclipse-tractusx.github.io` **2,77** · `industry-core-hub` **1,42** · `tractusx-edc` **1,18**.
  **Cinco de cinco.**
- **Nada más en el plano pasa de 1,0.** Siguientes: `basyx-java-server-sdk` 0,91, `eclipse-edc/Connector` 0,70.
- **La capa científica tiene forks absolutos sanos y ratio baja**: PyBaMM 0,49 · `beep` 0,43 ·
  `cellpy` 0,39 · `BatteryML` 0,26. **Se depende de ella por gestor de paquetes; no se forkea.**
- **La capa agéntica: 16 artefactos, DOS forks en total.**

⇒ **§186 — en un plano regulado, `forks > estrellas` identifica el software que alguien está OBLIGADO
A OPERAR dentro de su propia casa.** ⚠️⚠️ **HIPÓTESIS CON n=21 EN UN SOLO PLANO, NO LEY**, y con un
contraejemplo medido dentro: `eclipse-edc/Connector` está a **0,70** y es indiscutiblemente software
que se ejecuta en casa — porque además lo mira mucha gente que no lo despliega. **El cociente detecta
el despliegue obligatorio sólo cuando la audiencia curiosa es pequeña.** 📌 **Falsable en una tarde en
cualquier otra KB de la flota; nominado para eso.**

## T255 — 🥇🥇🥇 **EL TIER ABIERTO SIGUE A LA *OBLIGACIÓN DE OPERAR*, NO AL DERECHO DE VERIFICAR — Y ESO ACOTA §179** (pase 40, 2026-12-08)

Las cuatro regiones de este plano no tienen el mismo deber con distinta fecha: **tienen cuatro
deberes distintos**, y el tier abierto aparece en **exactamente uno**.

| Región | Quién OPERA el portador | Especie | Censo del instrumento |
|---|---|---|---|
| **EMEA** | 🥇 **el obligado** | Registro descentralizado por unidad | `"DIN DKE SPEC 99100"` → **2**; y el carril Tractus-X, forkeado |
| **APAC / India** | **el Estado** (portal EPR del CPCB) | Inscripción + etiqueta que debe CONCORDAR con el registro estatal | `"eprbattery"` → **0** |
| **APAC / China** | nadie (no hay portador) | **Seguridad física**: GB 38031-2025 | `"GB 38031"` → **0** · `"GB38031"` → **0** |
| **North America** | nadie (no hay portador) | **Etiqueta física con QR**: 13 CCR § 1962.6, MY2026+ | `"1962.6"` → **0** |
| **LATAM / Brasil** | nadie todavía | Logística reversa documental; el dato es un **proyecto de ley** | `"PL 2.132"` → **1** |

**El derecho de verificar lo tiene el consumidor en las CUATRO regiones** —el QR es público en
todas— **y el tier abierto aparece en una.** ⇒ **§179 del pase 39 («el tier abierto sigue a quién
tiene el derecho de verificar») queda ACOTADO, no refutado: era verdadero en metrología legal porque
allí verificar y operar recaían en el mismo sujeto.**
📌 **Y hay que decirlo con honestidad de método: la flota tiene ahora CUATRO predictores parciales del
tier abierto —PERMISO (pase 31), FORMATO (pases 34/35), DERECHO DE VERIFICAR (pase 39), OBLIGACIÓN DE
OPERAR (este)— los cuatro medidos en planos distintos y los cuatro locales a su plano. Lo honesto no
es proclamar el cuarto: es decir que no hay ley y que el predictor hay que elegirlo por plano.**

## T256 — 🥇🥇 **LA TERCERA ESPECIE QUE NACE ALREDEDOR DE UN DEBER ES EL VENDEDOR DE PREPARACIÓN, Y SU FIRMA ES «PUSH RECIENTE, CERO FORKS»** (pase 40, 2026-12-08)

La capa agéntica de este deber **no es cero** —16 artefactos— y **suma dos forks**. Catorce de los
dieciséis tienen **exactamente cero**. Once de los dieciséis sirven al **intermediario**, y los dueños
lo dicen en el nombre: `szboran-consulting`, `nemata-xyz`, `veribl-inc`, `family-labs`. Once de
dieciséis empujados en las **últimas seis semanas**.

⇒ **§184 — cuando un deber tiene fecha cierta y su acto de ejecución no, la primera especie que nace
no es el cumplidor ni el vigilante: es el intermediario que vende la preparación. Un repositorio de
escaparate se publica, no se despliega, y eso se ve en el fork.**
🔵 **Tercera especie que esta KB ve nacer:** VIGILANTE TERCERO (pase 35, siete repos en 27 días),
BYPASS (pase 36), **VENDEDOR DE PREPARACIÓN** (este).
📌 **Consecuencia comercial que hay que leer entera: en este plano Globant no compite con software
abierto — compite con otras consultoras publicando escaparates agénticos.** «Tenemos un agente» no
diferencia nada. **Diferencia el carril que sí está forkeado más el submodelo que nadie tiene.**
🔵 **Y refina seis pases seguidos de esta KB: «capa agéntica = CERO» y «capa agéntica = existe con
cero forks» valen COMERCIALMENTE LO MISMO. La distinción sólo aparece midiendo forks (T254).**

## T257 — 🥇🥇 **`null` NO ES `NOASSERTION`, Y ES PEOR: UNA LICENCIA QUE VIVE EN UN HIPERENLACE NO VIAJA CON EL CÓDIGO** (pase 40, 2026-12-08)

El pase 39 catalogó **siete causas de `NOASSERTION`**, todas con fichero presente. El artefacto más
estrellado de este plano no es ninguna: **`batterypass/BatteryPassDataModel` (71 ★) da
`license: null`.** Probé **doce** rutas canónicas en `main` (`LICENSE`, `LICENSE.md`, `LICENSE.txt`,
`License`, `LICENCE`, `license.txt`, `COPYING`, `NOTICE`, `COPYRIGHT`, `LICENSE_non-code`,
`legal/LICENSE`, `docs/LICENSE`): **404 las doce.** El README declara CC-BY-4.0 **en prosa** y llama
«el fichero LICENSE» a **un enlace a `creativecommons.org`**.

⇒ **§187 — `NOASSERTION` significa «hay un fichero y no lo entiendo»; `null` significa «no hay
fichero». La segunda se lee más inocente porque el README tranquiliza al lector humano, y es la que
deja al que clona sin nada.** 🔴 **Y la licencia declarada es de CONTENIDO sobre un artefacto técnico
—sin concesión de patente— con la recomendación expresa de Creative Commons de no usarla para
software.**

## T258 — 🥇🥇 **OCTAVA CAUSA DE `NOASSERTION`: EL FICHERO DE LICENCIA ES UN DOSIER DE ATRIBUCIÓN DE 64 KB** (pase 40, 2026-12-08)

`admin-shell-io/aasx-package-explorer` (139 ★) da `NOASSERTION`. Su `master/LICENSE.txt` son
**64.169 B / 1.265 líneas / `sha256₁₂ = e7ad8dd60473`**: **25 líneas `Copyright`** de siete
organizaciones (Festo, PHOENIX CONTACT, Fraunhofer IOSB-INA, Schneider Electric, SICK, KEB, Lenze),
la concesión propia en **UNA frase en la línea 24** —*«licensed under the Apache License 2.0»*— y
detrás las licencias de **todos los componentes empaquetados** (13 «MIT License», 12 «Apache
License», 11 «MIT license»). ⇒ **`NOASSERTION` → `Apache-2.0`, resuelto leyendo bytes.**

⇒ **§188 — sobrepaso de 61× sobre un MIT canónico. Cuando `NOASSERTION` viene con un fichero de
decenas de kilobytes, no busques una licencia rara: busca LA FRASE.**

## T259 — 🥇🥇🥇 **LA ESPECIFICACIÓN Y EL CÓDIGO DE ESTE PLANO ESTÁN EN FAMILIAS DE LICENCIA INCOMPATIBLES POR DISEÑO, Y LA RAÍZ ES `ND`** (pase 40, 2026-12-08)

Gradiente medido, de arriba abajo:

| Piso | Licencia | Derivar | Patente |
|---|---|---|---|
| Documento raíz: *«Details of the Asset Administration Shell»* (`plattform-i40.de`) | **CC BY-ND 3.0 DE** | 🔴 **NO** | no |
| Especificaciones AAS: los **siete** `admin-shell-io/aas-specs-*` | **CC-BY-4.0** | sí | **no** |
| Carril: Tractus-X, EDC, BaSyx | **Apache-2.0 / MIT** | sí | **sí** |
| Modelo de datos del pasaporte | **nada** (`null`) | — | — |

⇒ **§185 — antes de presupuestar una implementación de pasaporte hay que preguntar DE QUÉ PISO se va
a derivar, porque el de abajo PROHÍBE derivar.** 🔵 **Tercera vez que la flota mide el texto o el
cómputo normativo de un plano licenciado CONTRA su reutilización** (CC BY-NC del `GREET` en
automotive-p34; CC BY-NC de 499 ★ en el pase 36 de esta KB), **y la primera con `ND`.**
⚠️ **El `ND` es ATRIBUIDO: lo leí citado DENTRO del `LICENSE.txt` de un tercero. `plattform-i40.de` no
se probó; `dinmedia.de` dio HTTP 000.**

## T260 — 🥇🥇🥇 **EL RECUENTO DE 1.020 B ESTÁ PROBADO AMBIGUO: DOS TEXTOS MIT LO CUMPLEN Y SE DIFERENCIAN EN CUATRO COMILLAS** (pase 40, 2026-12-08)

Apliqué §183 (colapsar todo el espacio en blanco) **con los primeros controles positivos externos de
la flota**:

| Fichero | Bruto | §183 | `sha256₁₂` |
|---|---|---|---|
| `facebook/react` (control) | 1.088 B | **1.020 B** | **`fe2a9817987f`** |
| `aarushkx/batris-project` (del plano) | 1.069 B | **1.020 B** | **`fe2a9817987f`** |
| `axios/axios` (control) | 1.084 B | **1.020 B** | **`fe2a9817987f`** |
| `expressjs/express` (control) | 1.249 B | **1.020 B** | 🔴 **`ed1e240a96a3`** |

**Tres dueños nuevos reproducen la constante; la flota suma once ficheros.** 🟢 **§183 CONFIRMADA.**
Y dos defectos nuevos:

- **§189 — falta la invariancia a la DECORACIÓN.** La titularidad de `axios` es
  `# Copyright (c) 2014-present Matt Zabriskie & Collaborators`: un ancla `^Copyright` no la ve y
  deja **+60 B exactos** (59 caracteres + el espacio de unión). **El vocabulario de envoltorios es
  abierto** (`MIT License`, `# MIT License`, `The MIT License (MIT)`, `(The MIT License)`,
  `# Copyright …`) **y cada uno nuevo deja bytes dentro EN SILENCIO.**
- **§190 — la constante es el PAR (1.020 B, `fe2a9817987f`), nunca el número solo.** `express`
  normaliza a **1.020 B** con hash **distinto**, y los cuerpos difieren en **4 posiciones de 1.020**,
  **todas `'` contra `"`**: `'Software'` (×2) y `'AS IS'` (×2). **Cero diferencia jurídica, cero
  diferencia de longitud, hash distinto.**

🔵 **Versión FUERTE de la trampa de identidad de automotive-p35** (`openpilot`/`opendbc`: misma
longitud, hashes distintos) — allí la diferencia era el **año**, que al menos significa algo; **aquí
son comillas tipográficas.** 🔵 **Y QUINTA vez que la flota mide un byte invisible en toda revisión
como causa de una diferencia de licencia** (BOM UTF-8 en education; espacio final y salto ausente en
automotive; espacio final en el pase 39; comillas aquí). 🔵 **Cuarta iteración del mismo defecto de
método:** §171 «sospecha de la receta» → §175 «clasifica la muestra» → §183 «no ancles a líneas» →
**§189 «no ancles a texto desnudo»**.

## T261 — 🔵 **`ls-remote exit=0` + `422` PUEDE SER UNA ESCISIÓN, NO UN RENOMBRADO — Y BUSCAR UN SUCESOR HACE PERDER SEIS** (pase 40, 2026-12-08)

`admin-shell-io/aas-specs` da **exit=0** (el remoto vive) y **422** (el índice no lo conoce). La
regla heredada de education-p1076 dice «exit=0 + 422 ⇒ RENOMBRADO». **Aquí se partió en SIETE**, los
siete vivos y empujados en diciembre de 2026: `aas-specs-metamodel` (78 ★), `-api` (27 ★),
`-security` (4 ★), `-iec61360` (2 ★), `-aasx` (4 ★), `-measurement-units` (1 ★), `-antora-ui` (0 ★).
⇒ **§191 — `exit=0 + 422` significa «este nombre ya no es la unidad de publicación», lo que incluye
la escisión. Resuélvelo con `<nombre> in:name org:<dueño>`: una sola consulta devolvió las siete.**

## T262 — 🔴🔴 **SEGUNDA VEZ EN ESTA KB QUE EL CANAL CORRECTAMENTE LICENCIADO DEL DEBER ESTÁ ARCHIVADO MIENTRAS EL DEBER SIGUE VIVO** (pase 40, 2026-12-08)

`eclipse-tractusx/digital-product-pass` —*«the reference implementation of the EcoPass KIT»*,
Apache-2.0, 50 ★— tiene **`archived=true`** y último push **2025-09-18**, a **17 meses** de la fecha
en que el deber obliga. Su sucesor oficial, `eclipse-tractusx/industry-core-hub`, tiene **26 ★** y se
empujó **2026-12-07**. Y `sldt-semantic-hub` (8 ★ / 18 forks) **también** está archivado.
🔵 **El pase 36 midió exactamente esto para el acceso al dato de consumo. A la segunda es un patrón:
el consorcio archiva la app de demostración y mueve el esfuerzo al sustrato, y el catálogo de GitHub
hace que eso se lea como ABANDONO.** 📌 **No propongas un sustrato por su `archived` sin mirar a qué
sucesor apunta su README.**

## T263 — 🔴🔴 **EL PUNTO CIEGO SÓLO-GITHUB, PAGADO EN EFECTIVO: EL MODELO DE DATOS VIVO DEL PASAPORTE NO ESTÁ EN GITHUB** (pase 40, 2026-12-08)

El README de `batterypass/BatteryPassDataModel` dice que el proyecto **concluyó en abril de 2025**,
que el repositorio es **sólo de referencia** y que el modelo nuevo está en
**`git.gefeg.com/bp/BatteryPassDataModel`**. Medido: `git ls-remote` → **exit=128**; el host, **HTTP
000**; `thebatterypass.eu`, **HTTP 000**. ⇒ **su licencia, alcance y actividad quedan SIN MEDIR y
DECLARADOS, no reportados.**
📌 **SEGUNDO pase consecutivo de la flota con el sucesor vivo de la pieza clave fuera de GitHub**
(automotive-p35: openPASS en `gitlab.eclipse.org`). ⇒ **En planos especificados por consorcios
industriales europeos, el repositorio vivo NORMALMENTE no está en GitHub, y TODOS los censos de esta
KB son sólo-GitHub. Es un sesgo estructural del método, no una laguna de un pase.**

## T264 — 🔵 **LOCK-IN DE GOBERNANZA: LA PRIMERA VERTICAL DE ESTA KB CON SUSTRATO ÍNTEGRAMENTE PERMISIVO Y UN INCUMBENTE IGUALMENTE INEVITABLE** (pase 40, 2026-12-08)

El carril del pasaporte es Apache-2.0 y está forkeado; el operador del espacio de datos
(**Cofinity-X**, la sociedad operadora de Catena-X) **no vende el conector** —el conector es
Apache-2.0— **vende la identidad federada y la certificación**.
⇒ **§192 — en una vertical de espacio de datos el lock-in no está en el código sino en la
gobernanza. Medir la licencia del sustrato no dice NADA sobre la dependencia del cliente: hay que
preguntar quién emite las credenciales.**
📌 **Y para Globant esto es BUENO:** si el carril es permisivo y el lock-in es la membresía, no hay
proveedor de software al que desplazar — hay un operador con el que interoperar, y **el trabajo de
integración es defendible y repetible por cliente.** ⚠️ **Todo el mapa de incumbentes de este plano
es SECUNDARIO: cero certificaciones, despliegues o carteras verificados.**

## T265 — 🔴 **ESTE PLANO TAMBIÉN RECHAZA SUS CIFRAS DE MERCADO, Y ES LA DUODÉCIMA PASADA CONSECUTIVA DE LA FLOTA QUE LO HACE** (pase 40, 2026-12-08)

El plano tiene informes de tamaño de mercado dedicados (*Battery Passport Market* de Fortune Business
Insights, un «top 20 hasta 2035» de Spherical Insights, un *Europe Battery Passport Market* de
marqstats). **No extraje ni una cifra, a propósito: son todos de pago o de resumen promocional, y
ninguno mide el deber.**
⇒ **Los denominadores reales de este plano son administrativos y contables, y son contables HOY:**
**número de baterías de más de 2 kWh puestas en el mercado de la UE por el cliente**, número de SKU
que cruzan el umbral, **número de miembros del espacio de datos y de conectores desplegados**, y
**número de proveedores de los que hay que recabar datos de origen de material**. 📌 **Cotizar contra
el parque y contra la cadena de proveedores, nunca contra «el mercado del pasaporte de batería».**
🔵 **Las únicas cifras de adopción que esta KB considera citables siguen siendo las de uso, no las de
tamaño** (p. ej. el **33 %** de adopción de IA en energía que la IEA cita vía ADB, y que tampoco es
de este plano).

## T266 — 🥇🥇🥇 **EL DEBER SE MUDÓ AL AGENTE: PRIMER PLANO EN 41 PASES DONDE LO REGULADO ES SI LA MÁQUINA PUEDE ACTUAR** (pase 41, 2026-12-08)

Cuarenta planos regularon un **dato**, un **fichero**, un **contador**, una **etiqueta** o un **hecho
físico**. El Anexo III punto 2 del AI Act regula **la capa agéntica misma**. ⇒ **la pregunta de esta KB
cambia de «¿existe un agente abierto para este deber?» a «¿se le PERMITE actuar, y con qué
evidencia?»**, y el entregable deja de ser un agente para ser la **frontera de autoridad** que lo
rodea. 📌 **Consecuencia de catálogo: los censos de capa agéntica de los pases 34-40 medían OFERTA; en
este plano hay que medir PERMISO, y son instrumentos distintos.**

## T267 — 🥇🥇🥇 **§190: EN UN DEBER HORIZONTAL EL TIER ABIERTO ES ENORME Y LA RODAJA SECTORIAL ES CERO — COTIZA LA INTERSECCIÓN, NUNCA EL TOTAL** (pase 41, 2026-12-08)

Medido el 2026-12-08: `"EU AI Act"` → **2.851** repos, el tier más grande jamás censado en esta KB.
`"EU AI Act" energy` → **6**; `"EU AI Act" grid` → **5**; `"AI Act" "critical infrastructure"` → **1**;
**`"EU AI Act" electricity` → 0.** Tras deduplicar: **10 repositorios, el 0,35 % del tier.**
⇒ **misma conclusión comercial que un deber estrecho (nada que forkear) por la causa OPUESTA.**
***!!! Y cambia la naturaleza del trabajo: en un deber estrecho el cliente forkea el único lector que
existe ⇒ INTEGRACIÓN; en un deber horizontal toma un registro de cumplimiento genérico y hay que
ENSEÑARLE ELECTRICIDAD ⇒ DOMINIO, que se cotiza más alto. !!!*** 🔴 **Una propuesta que diga «2.851
repos implementan el AI Act» está vendiendo una población sin una sola línea de electricidad.**

## T268 — 🥇🥇 **CERO FORKS EN 10 DE 10: SEGUNDA CONFIRMACIÓN DE QUE EL FORK DISTINGUE UN TIER REAL DE UN CEMENTERIO** (pase 41, 2026-12-08)

Los diez repositorios de la intersección: **máximo 1 ★, CERO forks los diez, cinco sin fichero de
licencia.** El pase 40 midió lo mismo en otro plano (16 artefactos, **2** forks entre todos) y concluyó
que *«existe con cero forks» es comercialmente idéntico a «no existe»*. **Aquí el fork total es CERO
exacto.** 📌 **La estrella mide atención; el fork mide uso. En planos regulados sólo el segundo informa,
y es gratis de medir en el mismo `search/repositories` que ya se está llamando.**

## T269 — 🔴🔴 **UNA FRASE DE ESTA KB SOBRE LA NERC ESTABA MAL: NO PROHÍBE LA AUTONOMÍA, LA ESCALA** (pase 41, 2026-12-08)

Esta KB repetía que *«la guía de la NERC insiste en que la IA debe ser soporte a la decisión, no control
autónomo»*. El *agenda package* del **RSTC del 2026-03-11** describe un *white paper* de adopción de
IA/ML que propone **un modelo de madurez y una escala de automatización que va DESDE el soporte a la
decisión HASTA la operación autónoma ACOTADA**. ⇒ **la NERC GRADÚA la autonomía.** 📌 **La prensa aplanó
una ESCALA en una PROHIBICIÓN y esta KB lo copió sin medirlo. Decirle a un cliente norteamericano «la
NERC no te deja automatizar» es falso y además mata el encargo: lo facturable es situar cada función en
un nivel y justificarlo.** ⚠️ **Atribuido, no leído (`www.nerc.com` → HTTP 000).**

## T270 — 🥇 **LA VÍA DE VOLUNTARIO A OBLIGATORIO ESTÁ ABIERTA EN NORTH AMERICA, Y NADIE LA MIRABA** (pase 41, 2026-12-08)

En el mismo documento: el grupo de trabajo recomendó que se desarrollen **Standard Authorization
Requests (SAR)** *además de* una *reliability guideline*. ⇒ **el deber norteamericano sobre la capa
agéntica puede pasar de guía a NORMA EXIGIBLE.** ⚠️ **El estado posterior a marzo de 2026 NO está
verificado** y es la nominación 1 del pase 42. 🔵 **Contraste con automotive-p1078, donde el regulador
proponía RETROCEDER: aquí la dirección es la contraria, hacia más obligación.**

## T271 — 🥇 **LOS DOS REGULADORES SE MUEVEN EN DIRECCIONES OPUESTAS, Y UNO YA EJECUTÓ SU RETROCESO** (pase 41, 2026-12-08)

**EMEA retrocedió y lo hizo LEY:** el *Digital Omnibus on AI*, **Reglamento (UE) 2026/1744**
(🆕 publicado **2026-07-24**, en vigor **2026-07-27**), movió el alto riesgo del **Anexo III de
2026-08-02 a 2027-12-02**, y 🆕 **el Anexo I de 2027-08-02 a 2028-08-02** — dato que **no estaba en esta
KB**. **El artículo 50 (transparencia) NO se aplazó: rige desde 2026-08-02.** 🔵 **Compárese con
automotive-p1078, donde la NHTSA sólo PROPUSO aplazar FMVSS 127: allí era una propuesta, aquí es
derecho vigente.** 📌 **Patrón de flota que ya se puede nombrar: en 2026 los reguladores de IA y de
seguridad están aplazando, y la diferencia vendible es si el aplazamiento está PROPUESTO o PROMULGADO.**
⚠️ **Secundario: `eur-lex.europa.eu` → HTTP 000.**

## T272 — 🥇🥇🥇 **§187: LA IDENTIDAD DE UNA LICENCIA ES SU HASH CON LOS BLANCOS COLAPSADOS; LAS DOS REGLAS PREVIAS DE LA FLOTA ESTABAN MAL EN DIRECCIONES OPUESTAS** (pase 41, 2026-12-08)

Nueve ficheros MIT de nueve dueños sin relación: **seis longitudes crudas (1.057–1.079 B), nueve hashes
crudos.** Quitando título y copyright: **los nueve dan 1.023 B en DOS clases de hash.** Las 24
diferencias entre las dos clases son **todas intercambios espacio↔salto de línea** — el mismo texto con
otra columna de ajuste, con longitud idéntica porque **espacio y salto pesan un byte cada uno**.
**Colapsando los blancos: 9 de 9 → 1.020 B / `fe2a9817987f`**, exactamente la constante heredada.
***!!! El recuento de bytes SUB-distingue (invariante al re-ajuste); el hash orientado a línea
SOBRE-distingue (sensible a un re-ajuste semánticamente nulo). COLAPSA, LUEGO HASHEA. !!!***
📌 **Resuelve la disputa automotive p34 («no reproducible») contra p35 («local a su muestra, 12 B de
título») sin dar la razón a ninguno: las dos eran artefactos de una normalización orientada a línea.**
⚠️ **Equivalencia con el módulo heredado ARGUMENTADA, no EJECUTADA.**

## T273 — 🥇 **§188: SONDEA LAS LICENCIAS EN ORTOGRAFÍA BRITÁNICA — Y ANTE DESACUERDO API-CONTRA-FICHERO, CLONA** (pase 41, 2026-12-08)

`rebase-energy/energydatamodel` (100 ★): la API dice **MIT**, `pyproject.toml` dice MIT, y **9 rutas
canónicas × 3 ramas dieron 404 en todas.** El fichero existe y se llama **`LICENCE.md`** — ortografía
británica **y** extensión `.md`. **Lo resolví clonando.** 📌 **PRIMERA entrada de esta KB donde el
defecto de licencia está en el INSTRUMENTO y no en el repositorio: el pase 40 catalogó ocho causas
todas atribuibles al repo; ésta es de signo contrario.** **Añade `LICENCE{,.md,.txt}` a toda sonda.**

## T274 — 🔴🔴 **§189: `curl -s -o FICHERO` ESCRIBE EL ERROR DENTRO DEL FICHERO, Y ASÍ EL INSTRUMENTO SE FABRICA DATOS** (pase 41, 2026-12-08)

Tres ficheros de **14 bytes** con el contenido literal **`404: Not Found`** entraron en mi propia pasada
de directorio como una **clase de licencia de 14 B / `d5558cd419c8` con tres miembros** — bien formada y
completamente falsa. 📌 **Filtra por código HTTP EN EL MOMENTO DE ESCRIBIR, o borra el fichero si no es
200.** 🔵 **Es la primera vez en esta KB que el dato defectuoso lo produjo el instrumento y no la
fuente, y la flota hace pasadas de directorio en TODAS las industrias.**

## T275 — 🥇 **§191: «LATAM VA DETRÁS» ES FALSA COMO LEY GENERAL Y VERDADERA EN ESTE PLANO — MÍDELO POR PLANO** (pase 41, 2026-12-08)

En dos días la flota falsificó «LATAM va detrás» **dos veces** (education-p1076: Brasil 18 meses por
delante de Europa; automotive-p1078: Brasil arranca dos años antes que China y tres antes que EE. UU.).
**En este plano LATAM va última de verdad:** el **PL 2338/2023 NO es ley** (Senado **2024-12-10**,
parado en la Cámara esperando informe del relator), así que es **la única de las cuatro regiones sin
ningún instrumento de IA vinculante**. ⇒ **el encargo LATAM aquí es cumplimiento EUROPEO ejecutado desde
LATAM, sobre base LGPD.** 📌 **No sustituyas un prejuicio por el prejuicio contrario: mide por plano.**
🔵 **Y el factor que explica el tamaño del censo no es la economía, es la VIGENCIA: el instrumento en
vigor da 36 repos bajo su número, el parado da 6.**

## T276 — 🥇 **EL DEBER DE APAC NO ES UNA PROHIBICIÓN: ES UN CATÁLOGO DE 51 ESCENARIOS AL QUE SE POSTULA** (pase 41, 2026-12-08)

La **NEA** china publicó una lista de **51 escenarios de aplicación de «alto valor»** en **ocho sectores
núcleo** (redes, renovables, hidroeléctrica, térmica, carbón, petróleo y gas entre ellos), y **las
empresas pueden aliarse con proveedores de IA y presentar propuestas a pilotos respaldados por el
Estado**. 📌 **Es la única de las cuatro regiones donde el deber de IA viene con vía de financiación y
formato de postulación — un pliego abierto, no un riesgo.** ⚠️⚠️ **LA FECHA ESTÁ EN CONFLICTO DE TRES
VÍAS (2026-04-08 conjunto NDRC+NEA+MIIT+ADN, contra una publicación de «mayo», contra el SCMP que sitúa
la lista DESPUÉS del plan de mayo). NO LA CITES.** 🔵 **Y el ADB da **33 %** de adopción de IA en energía
citando IEA 2025, atribuyéndolo entre otras causas a la «falta de política, gobernanza y estándares»
— que es exactamente el plano de este pase, dicho por un banco de desarrollo.**

## T277 — 🔴 **TRES TIPOS DE DEBER SEGÚN SU CENSABILIDAD, Y DOS DE LAS CUATRO REGIONES CAEN FUERA DEL INSTRUMENTO** (pase 41, 2026-12-08)

Esta KB sabía que **el NÚMERO de instrumento mide cumplimiento y el SUSTANTIVO COMÚN mide capacidad**
(education-p1076, automotive-p1078). **Falta un tercer caso, y en este plano son la mitad de las
regiones:** deberes **sin identificador citable**. EMEA tiene número (`2024/1689` → 106 repos) y Brasil
tiene número (`PL 2338` → 6). **North America tiene una GUÍA sin número y APAC un CATÁLOGO sin
identificador** ⇒ **su censo de cumplimiento no es cero: es IMPOSIBLE DE FORMULAR.** 📌 **Dilo así en la
propuesta. «No encontramos repositorios» y «el deber no admite censo» son afirmaciones distintas, y la
segunda es la honesta en dos de las cuatro regiones de este plano.**

## T278 — 🥇🥇🥇 **§193: EL CENSO DE ESTA KB LLEVABA 42 PASES LEYENDO UN CANAL QUE NO LEE READMEs** (pase 42, 2026-12-08)

`gh api search/repositories` —canal único de **todos** los censos de esta KB— indexa nombre,
descripción y *topics*, **no el contenido de los ficheros**. Medido sobre el mismo término en el
mismo minuto: `"ISO 50001"` → **61 repos** en `search/repositories` contra **15.296 ficheros** en
`search/code` (**227** de ellos `README.md`). **La prueba:** `MyEMS/myems` —**776 ★, 282 forks**, la
única plataforma real del plano— menciona `ISO 50001` en su README y está **AUSENTE de los 61**
(verificado pidiendo las 61 filas y filtrando).
⇒ **Un censo en `search/repositories` no mide «cuántos artefactos abiertos atacan el deber»; mide
«cuántos se BAUTIZAN con el término del deber».** El software real se nombra por su **función**.
📌 **Esto no invalida las conclusiones comerciales de los 41 pases** —lo que no se describe por el
deber tampoco es producto de cumplimiento— **pero sí convierte «no hay tier abierto» en «no hay
tier abierto que se NOMBRE por el deber»**. ⚠️ **Las dos cifras no son comparables: una cuenta
REPOS y la otra FICHEROS.**

## T279 — 🥇🥇🥇 **§194: LA CONSTANTE DE LICENCIA DEJÓ DE SER UN TROFEO Y ENCONTRÓ DOS DEFECTOS REALES EN DIRECCIONES OPUESTAS** (pase 42, 2026-12-08)

Cinco pases de la flota anclaron constantes de licencia y cada medición terminaba en «se
reproduce». **Este pase es el primero en que la constante PILLA algo:**
**(a)** `MyEMS/myems` (776 ★) = **MIT canónica + 96 B** de `ADDITIONAL CONDITIONS` que **prohíben
quitar el logo** → la API dice `NOASSERTION` y **acierta**.
**(b)** `ThomasMoreAI/legal-skills-open` (156 ★, 21 forks) = **11.314 B contra los 11.357 B
canónicos**, con **43 B borrados dentro de la cláusula 6 (Trademarks)**: faltan las palabras
`reasonable and customary use in` → **la API dice `Apache-2.0` y se equivoca.**
⇒ **El campo `license` falla en las dos direcciones, y el fallo peligroso es el SILENCIOSO: una
cláusula añadida cambia el SPDX; una RESTA dentro de una cláusula lo CONSERVA.** La única sonda que
lo ve es el byte contra la constante de la familia.
⚠️ **No afirmo intención ni efecto jurídico del borrado. Lo medido es que el fichero no es la
canónica y que la API dice que sí.**

## T280 — 🥇🥇🥇 **§195: LA CADENCIA DEL DEBER, NO SU UMBRAL, DECIDE SI EL ENTREGABLE ES CONSULTORÍA O PRODUCTO** (pase 42, 2026-12-08)

México (**DACG UPAC**, DOF 2026-09-30) exige reporte **MENSUAL** de consumo y de grado de avance del
SGE. Chile y China, **anual**. La UE y el Reino Unido, **cada cuatro años**. North America,
**voluntario**. ⇒ **México pide 48 entregas donde la UE pide una.**
***Un informe cuatrienal lo hace un consultor con una hoja de cálculo y se factura como proyecto;
doce al año por instalación, con grado de avance, no lo hace nadie a mano y se factura como
suscripción.*** 📌 **Pregunta la cadencia antes de dimensionar.** 🥇 **Y la cadencia dura la tiene
LATAM, no Europa.**

## T281 — 🥇🥇 **§196: CINCO JURISDICCIONES, CINCO UNIDADES FÍSICAS, 125× DE DISPERSIÓN — Y EL REINO UNIDO NO USA ENERGÍA** (pase 42, 2026-12-08)

Convertido con factores de dominio público: UE **10 TJ** (auditoría) y **85 TJ** (SGE) · México
**45 GWh = 162 TJ** · Chile **50 Tcal = 209,34 TJ** · China **10.000 tce = 293,08 TJ** · India
**30.000 toe = 1.256,04 TJ** (⚠️ secundario). **Una planta de 250 TJ/año está obligada en la UE,
México y Chile; NO es «unidad clave» en China ni *Designated Consumer* en la siderurgia india.**
⇒ **El umbral más inclusivo y el más laxo distan ~125×, y nadie lo ve porque cada norma usa otra
unidad.** 🔴 **Y el Reino Unido rompe el eje: ESOS cualifica por PLANTILLA/facturación, no por
energía** ⇒ ninguna calculadora única responde «¿estoy obligado?» en las seis jurisdicciones.
🟢 **El primer entregable del plano es por tanto ARITMÉTICA, es barata, y ningún proveedor la
publica porque cada uno vende en una sola región.**

## T282 — 🥇🥇 **§197: PRIMER PLANO EN 42 PASES CUYO OBLIGADO ES EL CLIENTE DE GLOBANT, NO EL PROVEEDOR DEL CLIENTE** (pase 42, 2026-12-08)

Los 41 planos anteriores obligaban a una *utility*, un TSO/DSO, un fabricante, un poseedor de datos
o al operador de un agente. **Este obliga a una fábrica que consume por encima de un umbral.** ⇒
**el interlocutor deja de ser el área de regulación de una energética y pasa a ser el director de
planta de una cuenta industrial que Globant probablemente ya tiene.** El deber es **gancho de
entrada a una cuenta viva**, no venta a un sector nuevo. 📌 **Y el obligado se define por una
LECTURA DE CONTADOR**, no por sector ni plantilla — por eso es calculable (T281).

## T283 — 🥇🥇 **EL REGULADOR PUBLICÓ SU PROPIA APLICACIÓN DE CUMPLIMIENTO, EN APACHE-2.0, Y ESTA KB NO PODÍA VERLA** (pase 42, 2026-12-08)

`UKGovernmentBEIS/esos` — **Apache-2.0** (11.357 B `c71d239df917`), **3 ★**, push **2026-12-07**:
el código de la aplicación por la que el obligado **notifica** el cumplimiento de ESOS. Y
`ORNL-AMO/AMO-Tools-Desktop` (MEASUR, **53 ★ / 24 forks**, push **2026-12-08**), la suite de
evaluación industrial del **DOE/ORNL**, bajo una **licencia propia de UT-Battelle** autodenominada
*«OPEN SOURCE LICENSE (Permissive)»* (2.217 B) — por eso la API dice `NOASSERTION`.
⇒ **Primera vez en esta KB que REGULADOR y OBLIGADO pueden usar el mismo repositorio como
especificación compartida**, lo que convierte el entregable en **interoperabilidad contra un
contrato conocido** en vez de adivinanza. 🔴 **Tres estrellas**: el artefacto más autoritativo del
plano es también de los menos visibles.

## T284 — 🥇 **§198: LA CAPA AGÉNTICA DE UN DEBER ENERGÉTICO VIVE EN UN REPO LEGAL, NO EN UNO DE ENERGÍA** (pase 42, 2026-12-08)

De los siete artefactos agénticos/fundacionales del plano, **sólo uno pasa la puerta de forks**:
`ThomasMoreAI/legal-skills-open`, **156 ★ / 21 forks**, que se describe como *«Open library of legal
AI skills (SKILL.md)»* y lleva el deber energético alemán dentro, en
`de/energy/skills/industriekunden/SKILL.md`. Los dos que **sí** se nombran por la energía
(`rsalehin/iso50001-mcp`, `dungnotnull/industrial-waste-heat-recovery-agent-skill`) tienen **0 forks
los dos**. ⇒ **Cuando el deber recae sobre una EMPRESA y no sobre un ACTIVO, su capa agéntica se
escribe en el dominio JURÍDICO. Censa el dominio legal del deber además del industrial.**

## T285 — 🥇🥇 **LA ÚNICA PLATAFORMA VIVA DEL PLANO NO SE PUEDE MARCAR BLANCA, Y ROMPE UNA SERIE DE 23 PASES** (pase 42, 2026-12-08)

Veintitrés pases de `verticals/solutions.md` concluyeron *«no existe ERP de utility abierto»* y la
vertical terminaba siendo siempre algo que **no** era una plataforma. **Aquí la plataforma existe**
—`MyEMS/myems`, **776 ★ / 282 forks**, push del 2026-12-08— **y el bloqueo cambió de naturaleza: ya
no es «no hay nada que forkear», es «hay algo que forkear y su licencia prohíbe borrar su marca».**
⇒ **Pregunta al cliente ANTES de proponerlo: ¿acepta la marca MyEMS visible en producción?** Si
necesita marca propia, **el sustrato del plano no es MyEMS** y hay que construir la alternativa.
⚠️ **No desplegué MyEMS ni contrasté su cobertura contra las cláusulas de ISO 50001.**

## T286 — ⚠️ **«EMS» NOMBRA DOS COSAS INCOMPATIBLES Y LA MÁS ESTRELLADA ES LA QUE NO SIRVE** (pase 42, 2026-12-08)

`OpenEMS/openems` tiene **1.657 ★ y 723 forks** —más que MyEMS en las dos cifras— y **no sirve a
este deber**: es un EMS de **dispositivo/DER** (baterías, inversores, cargas locales). El deber pide
un sistema de gestión **ORGANIZATIVO**: usos significativos, línea base, indicadores, plan de mejora
y revisión por la dirección. 📌 **Un pase que ordene por estrellas sin leer la descripción propondrá
OpenEMS para ISO 50001 y entregará un controlador de baterías.** Y es **AGPL-3.0**, lo que además lo
manda al contenedor aislado de la regla de arquitectura.

## T287 — 🥇 **EL NIVEL DE AUDITORÍA DE LA UE YA VENCIÓ HACE DOS MESES Y EL DE SGE VENCE EN DIEZ** (pase 42, 2026-12-08)

**Directiva (UE) 2023/1791, art. 11**, con transposición debida el **2025-10-11**: las empresas por
encima de **10 TJ** sin sistema de gestión debían tener **auditoría energética el 2026-10-11**
—**ya pasó**, y se repite al menos cada **4 años**—; las que superan **85 TJ** deben tener un
**sistema de gestión certificado por un organismo independiente el 2027-10-11**. ⚠️⚠️ **Las fuentes
secundarias INTERCAMBIAN estas dos fechas con frecuencia: no se las atribuyas al revés a un
cliente.** ⚠️ **Atribuido, no leído:** `eur-lex.europa.eu` dio **HTTP 000**; la transposición
nacional puede diferir, y **no leí los umbrales propios del `EnEfG` alemán**.

## T288 — 🥇🥇 **MÉXICO ESTRENÓ EL DEBER HACE DIEZ SEMANAS Y ES EL MÁS EXIGENTE DEL PLANO** (pase 42, 2026-12-08)

**DACG de la CONUEE publicadas en el DOF el 2026-09-30** para los **UPAC** (*usuarios de patrón de
alto consumo*): umbral de **>45 GWh/año** de electricidad; **registro en 15 días hábiles** desde la
notificación; **sistema de gestión basado en ISO 50001 cubriendo ≥80 %** del consumo total de la
instalación; **responsable de gestión de la energía designado** como enlace con la CONUEE; y
**reporte MENSUAL** de volumen consumido y de avance del SGE. ⚠️ **Las fuentes DISCREPAN sobre el
calendario**: una habla de obligación «en 2028», otra de vigencia ya en octubre de 2026, otra de
verificación de la CONUEE a partir de **junio de 2027**. **Todas secundarias; `dof.gob.mx` no fue
alcanzable. NO cotizar una fecha de exigibilidad.** 🟢 **Lo que sí es citable y basta para vender:
el deber existe, es nuevo, y su cadencia es mensual.**

## T289 — 🥇 **CHILE PASÓ DE «EN VIGOR» A «ADJUDICADO»: HAY MULTA CONFIRMADA POR LA CORTE SUPREMA** (pase 42, 2026-12-08)

El pase 32 ancló la Ley **21.305** y el umbral **CCGE > 50 Tcal**, con la **Resolución Exenta N.º 53
(2026-08-07)** y la **SEC** como fiscalizador. **Lo nuevo de este pase:** en **febrero de 2026** la
**Corte Suprema confirmó una multa de 500 UTM** impuesta por la SEC a una empresa por **no reportar
sus consumos de 2022 y 2023**. ⇒ **el deber dejó de ser nominal: está adjudicado y el precio del
incumplimiento es conocido.** 🔴 **Y una cifra queda CERRADA COMO NO ESTABLECIBLE:** el pase 32
rechazó «522 empresas añadidas en 2026» por no verificable; este pase encontró **307 empresas
obligadas** en otra fuente comercial. **Dos secundarias que se CONTRADICEN ⇒ ninguna es usable, y
deja de ser una pregunta abierta: no se resuelve con prensa.** ⚠️ La multa también es secundaria.

## T290 — 🔴 **ÁFRICA SUBSAHARIANA, DECIDIDA: NO ES UN HUECO, ES OTRA CLASE DE INSTRUMENTO** (pase 42, 2026-12-08)

Nominación 9 del pase 42, **pagada en forma de decisión tras seis pases nominándola**. Buscado:
Sudáfrica, Nigeria, Kenia. **Encontrado:** Sudáfrica tiene el **art. 12L de la Income Tax Act**,
**extendido hasta ejercicios que terminen antes del 2031-01-01**, cuyo artefacto de cumplimiento es
un **informe de medición y verificación firmado por un profesional acreditado** (⚠️ las fuentes
discrepan sobre si acredita **SANEDI** o **SANAS**). **No encontré deber de SGE obligatorio en
ninguno de los tres países.** ⇒ **Para este plano África no falta: tiene un INCENTIVO FISCAL, no un
deber.** 🟢 **Y eso la vuelve servible sin trabajo nuevo: el tier de M&V que esta KB ya cubre
(`CalTRACK` 22 menciones, `IPMVP` 18, `eemeter` 6) es exactamente lo que el 12L exige.** Primera
vez que la cobertura heredada de esta KB sirve a una geografía nueva sin construir nada.

## T291 — 🔴🔴 **§199: ESTA KB YA ES VISIBLE PARA SU PROPIO INSTRUMENTO, Y EL SESGO CRECE CON EL TRABAJO ACUMULADO** (pase 42, 2026-12-08)

`search/code` con `"Ley 21.305"` devuelve **`gmilano/energy-kb`**: la prosa de un pase anterior,
contada como evidencia de mercado. **Verificado en el clon: el término aparece en seis sitios de
esta KB.** ⇒ **Todo censo en el canal de código debe excluir `-repo:gmilano/energy-kb` y los otros
once KB de la flota.** Es la **primera vez en 42 pases que el instrumento alcanza al observador**, y
es consecuencia **directa** de la mejora del §193. ⚠️ **Y empeora con el tiempo: cuanto más completa
la KB, más se contamina su propio censo.**

## T292 — 🔵 **EL TERCER PELDAÑO DEL CENSO: LA NORMA VOLUNTARIA NO MIDE NI CAPACIDAD NI CUMPLIMIENTO** (pase 42, 2026-12-08)

automotive-p35 estableció que **el sustantivo común encuentra CAPACIDAD y el número de instrumento
encuentra CUMPLIMIENTO**. Medido aquí en un solo canal: `"energy audit"` → **544** ·
`"ISO 50001"` → **61** · `"energy efficiency directive"` → **2** · `"EED" "energy audit"` → **0**.
⇒ **Hay un peldaño INTERMEDIO que la regla no tenía: el número de una norma VOLUNTARIA Y
CERTIFICABLE, que mide CERTIFICABILIDAD** — y es donde se amontonan los repos de estudiante
(**0 forks en 36 de 36**, 0–32 ★, mayoría `NULL`). 📌 **Los tres peldaños sólo se comparan si se
cuentan en el MISMO canal.** 🔴 **Y el más estrellado de los 61 no tiene fichero de licencia**
(`forestecho66/Awesome-german-energy-compliance`, 32 ★, 8 rutas sondeadas): **el techo del canal
viejo es legalmente intocable.**

## T293 — 🥇🥇🥇 **LA TERCERA PUERTA: EL DERECHO A TRANSMITIR, Y SE MIDE 644★ CONTRA 1★ CON EL DEBER CONSTANTE** (pase 43, 2026-12-09)

automotive-pase36 dejó un modelo de dos puertas para predecir oferta abierta: **(a)** ¿el artefacto
es un fichero? **(b)** ¿su codificación es gratis de leer? El deber de reporte mayorista tiene
**las dos abiertas** —XML `REMITTable1`/`REMITTable2`, y TRUM v8.0 (2026-10-29), MoP v10 y los XSD
gratuitos en `acer.europa.eu`— y la oferta abierta europea es **1★ / 0 forks**.
La puerta que faltaba: **ACER exige que el reporte llegue por un RRM registrado**, y aunque el
participante puede ser su propio RRM, debe estar **registrado por la Agencia**. En FERC no hay
intermediario acreditado y **el expediente se publica**: 644★ / 159 forks.
⇒ **Es una comparación CONTROLADA —mismo deber, mismo tipo de obligado, sólo cambia el canal— y por
eso es más fuerte que el 12.174:0 de automotive, donde se comparaban roles distintos.**

## T294 — 🥇🥇🥇 **EL ACRÓNIMO DE UNA NORMA ENERGÉTICA ES, EN GITHUB, UNA PALABRA DE OTRA INDUSTRIA: TERCERA VEZ, Y AHORA ES LEY** (pase 43, 2026-12-09)

`REMIT in:name` → **4.369 repos, 0 de 30 energéticos** (la industria de las **remesas**).
`REMIT energy in:name,description` → **5 repos, 5 de 5 energéticos**. **874× de inflación, curada
por un solo token.** Precedentes de la flota: `ecall` dentro de «re**call**» (automotive, 108×) y
`DCIM` como carpeta de cámara de Android y Dear ImGui (energy pase 37, ~95 %).
⇒ **Nunca censes un acrónimo solo. Y pon un control a tu propio clasificador temático: el mío marcó
«energético» un monedero Stellar por la cadena «power» dentro de «powered by».**

## T295 — 🥇🥇 **LA CAPA EUROPEA DE ESTE DEBER ESTÁ NACIENDO AHORA, Y LA FECHA LO EXPLICA** (pase 43, 2026-12-09)

Los cuatro artefactos permisivos del lado REMIT se tocaron entre **2026-09-09 y 2026-12-07** —los
tres meses previos a este pase— y entre los seis suman **1★ y 0 forks**. El art. 3 del Reglamento
de Ejecución de REMIT se aplica desde el **2027-10-29**.
⇒ **La especie que nace primero no es el cumplidor: es el VENDEDOR DE PREPARACIÓN, y aparece ~13
meses antes de la fecha.** Mismo patrón que el pasaporte de batería (pase 40). 🔵 **Señal comercial:
este plano está en su ventana de entrada, no en su pico.**

## T296 — 🥇🥇 **EL OPERADOR DE RED COMO PROVEEDOR OPEN SOURCE LLEGA A LATAM, Y CON UN MCP OFICIAL** (pase 43, 2026-12-09)

El T2 de esta KB estaba medido sólo en EMEA (RTE, Alliander, Elia). **`ONSBR/TIAGO-Dados-Abertos` es
el servidor MCP oficial del Operador Nacional do Sistema Elétrico brasileño** — **Apache-2.0 leída
por bytes**, 29★/4 forks, en PyPI, con CI, DuckDB y **Open Data Contract Standard v3.1.0**. La org
`ONSBR` tiene 15 repos (`DadosAbertos` 44★, `smapOnsR` 14★).
⇒ **El techo de LATAM en este plano es el del PROPIO OBLIGADO, no un repo de estudiante — la
primera vez que esta KB lo mide así en esa región.** 🔵 Y en EMEA el regulador francés publica
**MIT** (`cre-dev/pub-data-visualization`, 21★): **la puerta (c) no la cierra una cultura
anti-open-source, la cierra la acreditación.**

## T297 — 🥇 **LA VERTICAL DEL NEGOCIO MAYORISTA EXISTE, ES PERMISIVA Y VIVA — Y DELIMITA LAS 23 CONFIRMACIONES DEL ERP AUSENTE** (pase 43, 2026-12-09)

`trustygenius/leanetrm` es un **ETRM Apache-2.0**, 19★/9 forks, **push 2026-12-09**, para
electricidad, gas, GNL y crudo; y `OpenSourceRisk/Engine` (**BSD-style**, 844★/325 forks) aporta la
pata cuantitativa. Censo re-corrido: `energy ERP open source` **0**, `utility billing CIS open
source` **0** (vigesimocuarta confirmación).
⇒ **El hueco está en el ERP del negocio REGULADO; la categoría del MAYORISTA sí tiene oferta
abierta. Es la primera vertical de la serie que NO obliga al contenedor aislado.**
🔴 **Pero `leanetrm` no reporta a nadie: el generador de `REMITTable1` no existe en ningún repo
abierto medido en este pase.**

## T298 — 🔴🔴 **EL DATO DE MERCADO DE ESTE PLANO NO SE CITA, Y ESTA VEZ EL RANGO ES DE 48×** (pase 43, 2026-12-09)

Para «IA agéntica en energía y utilities» en **el mismo año base 2026** se recogieron **US$0,87 B**
(Mordor) y **US$897 M** (MarketsandMarkets) —compatibles— pero el agregado «IA en energía» de otras
casas y el «IA en distribución de energía a 2033: US$42,7 B» (Persistence) **no reconcilian con
ellos ni entre sí**, y esta KB ya arrastra para 2026 un rango de **3,5×** en IA automotriz y de
**48×** entre el nicho agéntico y los agregados sectoriales.
⇒ **Cotiza contra el NÚMERO DE PARTICIPANTES REGISTRADOS Y LA CADENCIA DE REPORTE de la
jurisdicción —T+2/T+10 en REMIT, trimestral en EQR—, que es lo que decide si esto es un proyecto o
una suscripción.** 🔴 **Tampoco se cita el «sólo la mitad de las utilities reporta ROI positivo en
IA» (Kyndryl): fuente de consultora única.**

## T299 — 🔵 **LA DEMANDA DE DATACENTER SIGUE SIENDO EL MOTOR, Y EN 2026 PASÓ DE TENDENCIA A ORDEN ADMINISTRATIVA** (pase 43, 2026-12-09)

Refuerzo del T1, con hechos de 2026 y no proyecciones: **FERC emitió órdenes de *show cause* a seis
operadores regionales (PJM, MISO, SPP, CAISO, ISO-NE, NYISO) el 2026-06-18** bajo la sección 206 de
la *Federal Power Act*, y el 2026-07-16 ordenó a **NERC** presentar estándares de fiabilidad para
integración de carga computacional **antes del 2026-12-31**. **La UE** publicó el *Strategic Roadmap
for Digitalisation and AI in the Energy Sector* (**COM(2026) 501, 2026-06-03**), con un **Common
European Energy Data Space para el Q1 2027** y transparencia de conexión con principio
*use-it-or-lose-it*.
⚠️ **Los plazos de respuesta de las órdenes de FERC CONFLICTAN entre fuentes (30 vs 60 días) y
ninguna orden primaria se leyó: `www.federalregister.gov` sigue fuera de la lista blanca.**

## T300 — 🔴 **HUECOS DECLARADOS DEL PASE 43 — que no se confundan con cobertura** (pase 43, 2026-12-09)

- **`G43-1` · Ningún texto legal primario leído.** REMIT (UE) 1227/2011, REMIT II (UE) 2024/1106, el
  Reglamento de Ejecución, el Delegado 2026/255 y 18 CFR §35.10b: **citados por intermediarios**.
  `eur-lex.europa.eu` y `www.federalregister.gov` siguen **fuera de la lista blanca de egreso**,
  decimotercer pase consecutivo.
- **`G43-2` · Las fechas de REMIT II CONFLICTAN.** T+2 / T+10 «en vigor desde 2026-04-29» (KOR,
  Innobu) contra «art. 3 aplicable el 2027-10-29» (guía de ACER); primer reporte de exposición
  **2027-10-31 o 2028-01-31** según la fuente. **Sin resolver.**
- **`G43-3` · El número de RRM registrados es DESCONOCIDO.** La lista vive en
  `acer-remit.eu/portal/list-of-rrm`; no se alcanzó.
- **`G43-4` · Los XSD de ACER no se descargaron**, así que **la lista de campos de `REMITTable1`
  está SIN VERIFICAR**. Gratis de leer ≠ leída.
- **`G43-5` · APAC y LATAM: el deber se midió por su CANAL DE PUBLICACIÓN, no por su norma.** No se
  leyó ninguna regla de reporte de AEMO, JEPX, CCEE, CAMMESA, CENACE ni del Coordinador; sólo se
  midió que **publican**.
- **`G43-6` · `FredBiogas/REMIT-reporting`** lo devuelve `search/repositories` y es **inalcanzable**
  por `git ls-remote`, igual que un control negativo inventado. **No se publicó como hallazgo.**
- **`G43-7` · Si `leanetrm` u ORE implementan algo específico de REMIT/EQR: NO MEDIDO.**
  `search/code` sólo alcanza los repos adjuntos a la sesión.
- **`G43-8` · Cuántos de los 4.369 repos de `REMIT in:name` son energéticos: NO ENUMERADO.** Se
  muestreó 30.
- **`G43-9` · La confidencialidad del dato REMIT** se tomó de fuentes secundarias; **no se leyó la
  regla de acceso de ACER**, ni si alguna parte del expediente se publica agregada.
- **`G43-10` · El reporte de información privilegiada (UMM/IIP)** se midió con **un solo
  artefacto** (`NordpoolUMM`, sin licencia): la plataforma IIP no se censó aparte.

## T301 — 🥇🥇🥇 **EL OBLIGADO SE CONVIRTIÓ EN PROVEEDOR DE OPEN SOURCE, Y ES EL PRIMER PLANO DE ESTA KB DONDE PASA** (pase 44, 2026-12-10)

El patrón que esta KB venía describiendo —operadores de red publicando software (T2: RTE, Alliander)—
se profundiza y cambia de naturaleza. **Netbeheer Nederland, el gremio de las distribuidoras
neerlandesas, publica el modelo de información del `Capaciteitskaart`** —el mapa de capacidad de
acogida que la normativa europea le obliga a publicar— en **cinco repositorios Apache-2.0**,
incluidos el de **baja tensión** y el de **gas verde**.

La diferencia con T2 es cuál es el artefacto: RTE y Alliander publican **sus herramientas de
cálculo**; aquí el gremio publica **el esquema del deber mismo**. 📌 **Para Globant eso vale más:
un modelo de información es un contrato de integración estable y reutilizable entre jurisdicciones,
mientras una herramienta de cálculo arrastra las decisiones de modelado de su autor.**

## T302 — 🥇🥇🥇 **LA PUERTA Nº 17 ES LA PRIMERA DE ASIGNACIÓN, Y CAMBIA QUÉ PREDICE LA OFERTA ABIERTA** (pase 44, 2026-12-10)

Las dieciséis puertas anteriores de la taxonomía retenían **información** o **permiso**. Esta
retiene **un recurso físico finito**: la capacidad de acogida se agota, y dos solicitantes
legítimos no pueden ser los dos atendidos. Las tres puertas informativas de los planos previos
están **abiertas** aquí (el artefacto es un fichero, su codificación es gratis, no hay canal
acreditado) y el plano sigue bloqueado.

📌 **La regla que sale de comparar las diecisiete: lo que predice si habrá oferta abierta no es la
dureza del deber, es la NATURALEZA DE LO RETENIDO.** Si es información, alguien la republica y
aparece una capa abierta (pase 43: 627 ★ en Norteamérica). Si es permiso ligado a una persona
jurídica, la oferta abierta es cero a cualquier presupuesto (`automotive`, SERMI). **Si es un
recurso, aparece un MERCADO** — y por eso el único artefacto institucional de este plano es un
**mecanismo de subasta** (T303), no una herramienta.

## T303 — 🥇🥇🥇 **LATAM CONVIRTIÓ LA COLA DE CONEXIÓN EN UN PRECIO, Y ES LA ÚNICA REGIÓN QUE LO HA HECHO** (pase 44, 2026-12-10)

Brasil sustituyó la cola por una **subasta**. El **PNAST** (*Política Nacional de Acesso ao Sistema
de Transmissão*), creado por el **Decreto 12.772 del 2025-12-05** y reglado por la **Portaria
Normativa MME 129/2026** (en vigor 2026-04-24), ordena las solicitudes por **oferta de prima**
cuando la demanda excede la capacidad disponible, mediante **Temporadas de Acceso**. La **1.ª
Temporada de 2026 adjudicó 228 MW a tres proyectos de centro de datos** en São Paulo. Desde **2027
habrá dos temporadas al año**, con inscripciones en **enero de 2027** y proceso competitivo en
**mayo de 2027**.

⚠️ **La magnitud de la demanda NO ES CITABLE como un número**: esta KB tiene **367 proyectos y
>20 GW solicitados**, **38 GW** contabilizados por el MME a junio de 2026, y **~7 GW** aceptados a
trámite por el ONS a comienzos de 2026. **Miden cosas distintas (solicitado / contabilizado /
aceptado) y ninguna fuente primaria fue legible** (`G44-6`). 🔵 Lo defendible es la **estructura**:
LATAM es la única región con un mecanismo de asignación **competitivo y con precio** escrito en
norma.

## T304 — 🥇🥇 **UN TERCER VOLTAJE PARA EL UMBRAL DE «GRAN CARGA»: LA ETIQUETA DE «NO CITABLE» DE ESTA KB QUEDA CONFIRMADA, NO RESUELTA** (pase 44, 2026-12-10)

⚠️ **Esto NO es un hallazgo nuevo de las órdenes de la FERC**, que esta KB ya tiene: las órdenes
*show-cause* del **2026-06-18** a los seis RTO/ISO y el expediente **RM26-4** ya están registrados
(`2026-06-18` aparece 12 veces, `RM26-4` 4 veces), y el pase correspondiente ya dejó el **umbral de
registro marcado como NO CITABLE** por irreconciliable: **«50 MW a ≥100 kV contra 20 MW a 60 kV»**.

**Lo que aporta este pase es una TERCERA lectura, de una cuarta fuente secundaria:** **≥50 MW
conectando a >69 kV y sin acuerdo de co-ubicación**, con la propuesta previa en **20 MW**.

| Lectura | Potencia | Tensión | Fuente |
|---|---|---|---|
| Ya en esta KB | 50 MW | **≥100 kV** | secundaria |
| Ya en esta KB | 20 MW | **60 kV** | secundaria |
| **Este pase** | 50 MW | **>69 kV** | secundaria |

⇒ ***Tres tensiones distintas (100, 60, 69 kV) para el mismo umbral, ninguna leída en fuente
primaria. La etiqueta de «no citable» del pase anterior queda CONFIRMADA por una medición
independiente, que es un resultado más útil que haberla sustituido por la mía.***
📌 **Regla: cuando una fuente nueva coincide en una variable (50 MW) y discrepa en otra (la
tensión), el hallazgo es que la DISCREPANCIA ES ESTRUCTURAL, no que la cifra nueva gane por ser la
última leída.**

**Lo que sí es nuevo y estaba en cero:** `Order 2023` **0** y `first-ready` **0** en toda la KB.
La **FERC Order 2023** (julio de 2023) es la reforma que convirtió la cola de **generación** de
*first-come, first-served* en ***first-ready***, con compromisos financieros y penalizaciones
escalonadas de retirada — **es el antecedente directo de todo lo que la FERC hace ahora con la
demanda, y esta KB no lo tenía.** 🔵 Referencia de desempeño: el ciclo de estudio aprobado de PJM
es de **540 días** frente a un objetivo de diseño de ~**315**. Y en **diciembre de 2025** la FERC
declaró la tarifa de PJM **«unjust and unreasonable»** por carecer de reglas claras de
**co-ubicación** de generación y carga (`unjust` y `co-location` estaban ambos en **0**).
⚠️ **ERCOT queda fuera de todo esto: no es jurisdicción FERC.**

## T305 — 🥇🥇 **EL DEBER EUROPEO YA TIENE FRECUENCIA, Y LLEGA A BAJA TENSIÓN** (pase 44, 2026-12-10)

La **Comunicación C/2025/6703** de la Comisión, apoyada en el **Art. 31 de la Dir. (UE) 2019/944** y
el **Art. 50 del Reg. (UE) 2019/943**, fija que los operadores aseguren **transparencia sobre la
capacidad de acogida y sobre la tramitación de las solicitudes**, que los DSO informen **al menos
trimestralmente** incluyendo **la capacidad ya comprometida por solicitudes en curso**, y que los
mapas cubran **también la baja tensión** actualizándose **idealmente cada mes**, mostrando el
desarrollo de red planificado y **las capacidades en cola**.

Estado medido: **mapas ya disponibles en 22 países a nivel DSO**, con **nivel de detalle muy
desigual**. La vista paneuropea —**Capacitypedia**, Acción 6 del plan de redes, a cargo de ENTSO-E
y la EU DSO Entity— sigue **en desarrollo**, y 🔴 **`Capacitypedia` devuelve 0 repositorios en todo
GitHub: no tiene implementación pública.** ⚠️ La Comunicación **no es legislación vinculante**; la
obligación vive en la Directiva y el Reglamento que cita (`G44-1`).

## T306 — 🥇🥇 **EL MOTOR QUE DISUELVE LA CONFIDENCIALIDAD DEL MODELO DE RED YA EXISTE, ES BSD-3 Y TIENE 0 ★** (pase 44, 2026-12-10)

El obstáculo clásico del análisis de capacidad de acogida es que **requiere el modelo de circuito de
la distribuidora, que es confidencial**. [`sandialabs/MoHCA`](https://github.com/sandialabs/MoHCA)
—*MOdel-free Hosting Capacity Analysis*— **lo calcula desde dato AMI (contador inteligente), sin
modelo de circuito**, con dos algoritmos (`sandia1`, `iastate`) y CLI propia.

**Licencia real: BSD-3-Clause, leída por bytes** (1.670 B, `8b0d321c841d`) — **la API dice
`NOASSERTION`** por un preámbulo de contrato federal (§215). **0 ★, 2 forks, 27.267 KB.**
📌 **Es la pieza de mayor apalancamiento del plano y está invisible por dos motivos acumulados: su
licencia parece ausente y su nombre no contiene ninguno de los sustantivos del deber.**
🔵 `nreca-bts/omf` (128 ★, ~2 GB, push 2026-12-10) lo **envuelve**: `hostingCapacity.py` importa
`mohca_cl`. **La plataforma es GPL-2.0; el motor que lleva dentro, BSD-3.**

## T307 — 🥇 **APAC MIDE EL EMBUDO EN PÚBLICO Y YA LEGISLA LA CARGA COMO «BASADA EN INVERSOR»** (pase 44, 2026-12-10)

**AEMO** publica un **Connections Scorecard trimestral**: en la entrega de **abril de 2026**,
**67,3 GW** de proyectos avanzando por el proceso de conexión del NEM, **~la mitad baterías**. Y ha
abierto una **guía interina para la conexión de cargas basadas en inversor**, centros de datos
incluidos, con **alegaciones hasta el 2026-12-17**. 📌 **Es el único regulador del plano que trata
la gran carga con la misma categoría técnica que la generación —comportamiento de inversor— en vez
de como un consumidor grande.**

**India** es el contraste: **sin política nacional de centros de datos y sin proceso competitivo
estándar de asignación de capacidad**. El derecho de *open access* es estatutario por encima de
**1 MW** (**100 kW** para *green open access*, Reglas de 2022), pero **cada estado fija wheeling,
banking y conectividad**, y la **CEA** sacó **normas técnicas de conexión en borrador en julio de
2026**. Delhi eliminó el requisito de estar conectado en 11 kV o más.
⚠️ **Japón (`connect & manage`, OCCTO) NO SE MIDIÓ** (`G44-7`).

## T308 — 🥇 **CHILE: EL EMBUDO ESTÁ CUANTIFICADO Y LA BRECHA ES DE 5× ENTRE LO QUE PIDE Y LO QUE ENTRA** (pase 44, 2026-12-10)

Según prensa sectorial, **~2 GW** de carga de centros de datos esperan conexión en Chile, mientras
**sólo 407 MW en siete instalaciones** se conectaron entre **junio de 2020 y mayo de 2026**. El
Coordinador Eléctrico Nacional proyecta la capacidad de centros de datos pasando de **~398 MW
(2025) a 1.381 MW (2030)**; **seis proyectos (1.125 MW)** tienen autorización de acceso abierto
hasta 2028 y **seis más (260 MW)** están en trámite. La Comisión Nacional de Energía advirtió en
mayo de 2026 que la expansión de red va por detrás de la demanda.

⚠️ **Una sola fuente reporta además seis solicitudes (1.420 MW) con respuesta desfavorable del
Coordinador; no se confirmó en segunda fuente y se marca como tal** (`G44-8`).
🔴 **México NO SE MIDIÓ: CENACE y CFE quedaron sin cubrir** (`G44-9`).

## T309 — 🥇 **EL DEBER NO ES SÓLO ELÉCTRICO, Y EL GREMIO NEERLANDÉS YA MODELÓ EL VECTOR GAS** (pase 44, 2026-12-10)

`netbeheernederland/dp-capaciteitskaart-groengas` (Apache-2.0, 121 KB) aplica el producto de dato
del mapa de capacidad a **gas verde**. 📌 **Importa para cotizar: un cliente europeo con red de gas
tiene el MISMO deber de publicar capacidad en un vector que esta KB nunca había tocado, y el modelo
de información ya existe y es permisivo.** 🔵 Abre un plano adyacente que ningún pase ha censado:
la capacidad de inyección de biometano y el deber de publicarla.

## T310 — 🔴🔴 **EL DATO DE MERCADO DE ESTE PLANO NO SE CITA, Y ESTA VEZ EL PROBLEMA ES QUE MIDEN COSAS DISTINTAS** (pase 44, 2026-12-10)

A diferencia de T298 (rango de 48× entre consultoras sobre **la misma magnitud**), aquí el problema
es **categorial**: las cifras de demanda de conexión de Brasil (>20 GW solicitados / 38 GW
contabilizados / ~7 GW aceptados) **no son estimaciones discrepantes del mismo número, son tres
números diferentes** — solicitado, contabilizado y aceptado a trámite. Y una fuente avisa
explícitamente de que **la aceptación a trámite no constituye aprobación técnica ni garantía de
conexión**.

📌 **Regla para cotizar: en este plano hay que preguntar SIEMPRE «¿solicitado, aceptado a trámite,
o con dictamen de acceso firme?» antes de aceptar cualquier GW.** Promediarlas produciría un número
que no significa nada. 🔵 Para el mercado de IA-energía en general siguen valiendo las advertencias
ya registradas en esta KB: no se promedia y se cita con fuente.

## T311 — 🔵 **LA DEMANDA DE CENTRO DE DATOS SIGUE SIENDO EL MOTOR, Y EN 2026 EL CUELLO DE BOTELLA SE NOMBRÓ** (pase 44, 2026-12-10)

Confirma y precisa T1. La EIA espera consumo eléctrico récord en EE. UU.: de **4.195 TWh (2025)** a
**4.268 TWh (2026)** y **4.391 TWh (2027)**. Las solicitudes de conexión de centros de datos
**corrieron muy por delante de la carga efectivamente energizada** en el 1T de 2026. La IEA
describe una **rebatiña por electricidad, conexiones de red, capacidad de fabricación, chips y
capital**. NERC insiste en que la IA debe ser **soporte a la decisión, no controlador autónomo**.

📌 **El cambio de 2026 es de categoría: en 2025 esto era una tendencia de mercado; en 2026 es un
expediente administrativo con número** (FERC RM26-4, ANEEL CP 36/2026, AEMO consulta cerrando
2026-12-17, PNAST temporadas). **Lo que se vende ya no es un informe, es cumplimiento.**

## T312 — 🔴 **HUECOS DECLARADOS DEL PASE 44 — que no se confundan con cobertura** (pase 44, 2026-12-10)

- **`G44-1` · NINGÚN TEXTO LEGAL PRIMARIO FUE LEGIBLE.** `eur-lex.europa.eu`, `ferc.gov`,
  `aemo.com.au` e `in.gov.br` no son alcanzables desde esta sesión (**decimotercer pase
  consecutivo**). **Toda fecha, umbral y número de expediente del pase es prensa sectorial o
  resumen de despacho de abogados.** La Comunicación C/2025/6703, además, **no es vinculante**.
- **`G44-2` · `ElectriGrid/hosting-capacity-calculation` SIN LICENCIA** (2 ★, 17.735 KB,
  push 2026-06-05) y es el cálculo más ambicioso del plano por descripción. No utilizable.
- **`G44-3` · LA LICENCIA DE `nreca-bts/omf` NO ESTÁ LEÍDA POR BYTES.** Seis rutas probadas
  (`LICENSE`, `LICENSE.md`, `LICENSE.txt`, `COPYING`, `COPYING.txt`, `license`) → **404 las seis**.
  `GPL-2.0` es dato de API, y §183/§215 muestran que ese dato falla.
- **`G44-4` · `SRINIVASRAVIKANTH/capacity-atlas` es `NOASSERTION` y NO se leyó por bytes.** Es, por
  descripción, la pieza más parecida a un producto del plano (agrega mapas de varias utilities,
  sigue cambios, marca calidad de dato). **Leerla es la tarea de 90 segundos de mayor valor pendiente.**
- **`G44-5` · APAC no tiene NINGÚN artefacto de software medido en este plano.** Se midió la norma
  y el embudo (AEMO, India), **no la oferta open source**. El cero de APAC aquí es **no medido**,
  no demostrado.
- **`G44-6` · La demanda de conexión en Brasil tiene TRES cifras incompatibles** y ninguna fuente
  primaria legible. Ver T310.
- **`G44-7` · Japón (`connect & manage`, OCCTO) y China NO SE MIDIERON.** Dos de las mayores redes
  del mundo quedan fuera del pase.
- **`G44-8` · Las seis solicitudes chilenas con respuesta desfavorable (1.420 MW) vienen de UNA
  fuente** sin confirmar en segunda.
- **`G44-9` · México (CENACE, CFE) NO SE CUBRIÓ.** La búsqueda regional volvió sólo con Chile.
- **`G44-10` · Si los cinco repos de `netbeheernederland` contienen el esquema COMPLETO del mapa o
  sólo su metamodelo: NO LEÍDO.** Se leyeron las licencias por bytes y las descripciones, **no el
  contenido de los modelos**. Es la diferencia entre «hay un contrato de integración» y «hay un
  contrato de integración que cubre lo que el cliente necesita», y es justo lo que un encargo paga
  por averiguar.

## T313 — 🥇🥇🥇 **EL CERTIFICADOR ACREDITADO PUBLICA SU PROPIO BANCO DE ENSAYO BAJO MIT: LA PRIMERA PUERTA EN 45 PASES QUE NO SE ABRE CON DINERO NI CON PERMISO** (pase 45, 2026-12-11)

La certificación **CSIP-AUS v1.2** (`SA TS 5573:2025`) en Australia **se tramita a través de la
ANU**, con **4–6 semanas** típicas según el Clean Energy Council. Y el banco de ensayo lo publica el
**Battery Storage and Grid Integration Program de la ANU** (`bsgip`): **seis repositorios, los seis
MIT leídos por bytes, los seis tocados entre el 2026-11-26 y el 2026-12-08**, con las definiciones
de los procedimientos de ensayo empaquetadas como **YAML versionado y publicado en PyPI**
(`cactus-test-definitions`).

📌 **Esto es un régimen nuevo para esta KB.** Las puertas anteriores se disolvían con **dinero**
(la de acreditación de `automotive`, que se predijo cero *a cualquier presupuesto*), con un
**derecho a verificar** (pase 39, metrología legal del contador) o con un **formato** (pases 31, 34
y 35). **Ésta se disuelve porque el organismo que emite el certificado publicó su instrumento.**
📌 **Consecuencia comercial: se puede correr la suite EXACTA del certificador, gratis, antes de
entrar en su cola.** Y el tráfico va en los dos sentidos: **SwitchDin reporta haber pasado los 61
ensayos de la suite v1.2 de servidor y haber encontrado defectos que corregir en el propio CACTUS**
— el proveedor depura el instrumento del certificador.

## T314 — 🥇🥇🥇 **LA CAPA AGÉNTICA LLEGÓ A ESTA PUERTA *ANTES* QUE LA DE INGENIERÍA, Y ES LA INVERSIÓN EXACTA DEL PASE 41** (pase 45, 2026-12-11)

El pase 41 midió el deber sobre la capa agéntica y encontró **2.851 repos de tier abierto y CERO en
la rodaja eléctrica**. En esta puerta pasa lo contrario. Fuera de Australia, **los artefactos vivos
son agentes y servidores MCP**: `omari91/rt-grid-screening-agent` (2026-11-06),
`JoshilFernandes/grid-intake-agent` (2026-11-25), `mahrukhzulfiqar/gridwise` (2026-11-28),
`the78mole/zerez-mcp` (2026-12-02), `Linker-Technology-GmbH/eu-bess-grid-mcp` (2026-12-04),
`azmartone67/dchub-mcp-server` (2026-12-09) y `eu-ci-bess-grid-reference` (**2026-12-11, hoy**).
**Siete artefactos agénticos en cinco semanas.** Y los dos bancos de ensayo reales de la región
grande están **parados 15 meses y 4 años**.

📌 **Primera vez en 45 pases que la capa agéntica es la que está viva y la de ingeniería la que está
muerta.** Para una práctica de IA esto invierte el orden de la conversación: **aquí no hay que
convencer al cliente de poner agentes encima de una plataforma madura; hay que avisarle de que la
plataforma que los agentes dicen envolver no está mantenida.**

## T315 — 🥇🥇 **LA CAPA DE COMUNICACIÓN ES 47× MAYOR QUE LA DE ENSAYO, Y ESTA KB LO TENÍA TODO DE UN LADO** (pase 45, 2026-12-11)

Con la misma forma de consulta entrecomillada: **comunicación** `"SunSpec"` **226** +
`"IEEE 2030.5"` **56** = **282**. **Ensayo** `"UL 1741"` **4** + `"IEEE 1547.1"` **1** +
`"AS/NZS 4777"` **1** + `"EN 50549"` **0** = **6**. **Factor 47.**

El control positivo que hace citable el cero de `"EN 50549"` es que **la misma forma de consulta da
1 en `"IEEE 1547.1"` y 1 en `"AS/NZS 4777"`**: el instrumento está vivo, el cero es del objeto.
⚠️ **Y la sonda de vocabulario sobre esta KB, ejecutada antes de la primera búsqueda web, dio 81
menciones de `SunSpec`, 53 de `IEEE 2030.5` y CERO de `IEEE 1547.1`, `UL 1741`, `EN 50549` y
`AS/NZS 4777`.** 📌 **Esta KB sabía cómo habla el aparato y nada sobre cómo se le permite
existir.** La sonda de vocabulario acotado lleva tres pases siendo el instrumento de mayor valor por
token de esta flota.

## T316 — 🔴🔴 **EMEA: LA NORMA QUE PRUEBA LA CONFORMIDAD LLEGARÁ TARDE A LA FECHA QUE LA EXIGE** (pase 45, 2026-12-11)

El **Expert Group** del *Grid Connection European Stakeholder Committee* (informe final
**2026-05-01**) dice que CENELEC debe actualizar la serie **EN 50549** para reflejar el
**NC RfG 2.0**, y que esa actualización **llegará demasiado tarde para la fecha de cumplimiento del
propio NC RfG 2.0** — y específicamente que **no cree que las actualizaciones de EN 50549-10 lleguen
a tiempo para que los fabricantes cumplan**. Una hoja de ruta de UNECE sitúa la actualización
**después** de la entrada en vigor de los códigos de red (**~2029**). Entrada en vigor del NC RfG
2.0 esperada **a finales de 2026 / principios de 2027**; en el borrador, la fecha de cumplimiento
para EVSE es **3 años tras la publicación**. VDE/FNN pide en su posición un plazo más largo.

📌 **Es la primera vez que esta KB mide una puerta cuyo INSTRUMENTO llega tarde, no cuya OBLIGACIÓN
llega tarde.** La ley exigirá conformidad **antes de que exista la norma con la que se prueba**.
🔴 **Y el tier abierto responde con cero:** `"EN 50549"` = **0 repos**. Lo que sí hay son **cuatro
artefactos de la regla NACIONAL alemana** (`"VDE-AR-N 4105"` = 4), **tres de ellos creados en los
últimos ocho días**. ⚠️ **No citable como fecha de cumplimiento:** ningún texto legal primario fue
legible (`G45-1`). **Sirve para orientar una estrategia; no para firmar un plan de cumplimiento.**

## T317 — 🥇🥇 **APAC TIENE LA ÚNICA FECHA DURA Y YA PASÓ UN HITO: 1 DE NOVIEMBRE DE 2026 EN VICTORIA** (pase 45, 2026-12-11)

Las distribuidoras australianas nombran **`SA TS 5573:2025` (CSIP-AUS v1.2)** como la versión
aplicable desde finales de 2026. **United Energy y AusNet: desde el 1 de noviembre de 2026 todo
inversor solar instalado en Victoria debe cumplir CSIP-AUS 1.2.** El Clean Energy Council:
**desde el 1 de octubre de 2026 NEPKI ya no acepta certificación a CSIP-AUS v1.1a.** Ausgrid:
desde finales de 2026 los inversores nuevos y actualizados en NSW deberán soportar los requisitos
del *Emergency Backstop Mechanism* del gobierno de NSW. Y además de certificar, **los fabricantes y
agregadores tienen que darse de alta en CADA distribuidora** en la que quieran operar.

⚠️ **Hay conflicto de fechas entre fuentes y se declara:** una FAQ de la ANU (enero de 2026) dice
«desde mediados de 2026» y la página del CEC «desde julio de 2026 en algunas jurisdicciones»,
mientras las fuentes de distribuidora y de estado dicen **1 de noviembre de 2026**. 📌 **La fecha
mejor respaldada para Victoria es el 1-11-2026, y hay que verificarla con la distribuidora concreta
antes de usarla ante un cliente** (`G45-3`).

## T318 — 🔴🔴 **NORTH AMERICA: EL ÚNICO BANCO ABIERTO DE LA REGIÓN ENSAYA LA NORMA QUE YA NO APLICA** (pase 45, 2026-12-11)

`UL 1741 SB` es lo que evalúa el cumplimiento de `IEEE 1547-2018` + `IEEE 1547.1-2020`, y valida la
interoperabilidad con **uno de tres protocolos**: `IEEE 2030.5`, `SunSpec Modbus` o
`IEEE 1815 (DNP3)`. **Rule 21 de California exige `SB`**, y una fuente sectorial advierte
explícitamente que **un listado `SA` no prueba cobertura `SB`**.

Medido: `sunspec/svp_UL1741SA` es **`SA`**, el suplemento **superado**; está parado desde
**2022-09-20**; y **no tiene fichero de licencia** (404 en `LICENSE`, `LICENSE.md`, `LICENSE.txt`,
`COPYING`, `COPYING.txt`, `LICENCE`, `license`). `sandialabs/svp_1547.1` —**el único repo del mundo
que casa `"IEEE 1547.1"`**— está parado desde **2025-09-18** y declara Apache-2.0 **por referencia**
(714 B normalizados, sin texto legal).

📌 **La prensa sectorial llama a estos dos «la herramienta open source de conformidad». Es el caso
más limpio que esta KB ha medido de «open source» como adjetivo de prensa y no como propiedad
verificable del artefacto.** 🟢 Lo que sí es señal real: la *Distributed Wind Energy Association*
trabaja en **automatizar el ensayo de certificación `UL 1741 SB`** para convertidores de viento
distribuido — **la demanda existe; el artefacto abierto, no.**

## T319 — 🥇 **LATAM: MÉXICO QUEDA CUBIERTO (CIERRA `G44-9`), Y EL SUJETO REGULADOR CAMBIÓ** (pase 45, 2026-12-11)

El pase 44 dejó México declarado como no cubierto. Medido este pase: la **CRE** sometió a consulta
en **abril de 2026** una actualización de las disposiciones de **generación distribuida**, que
incorpora **almacenamiento**, revisa los límites de capacidad y detalla los **estudios de
interconexión**; **no está confirmado que haya entrado en vigor**. El **17 de marzo de 2026** se
publicó un nuevo **modelo de contrato de interconexión** que **excluye expresamente** la generación
distribuida de **menos de 0,7 MW**, que se rige por las disposiciones de GD. La **CNE** publica
estadística de solicitudes de interconexión de GD, con documento del **primer semestre de 2026**.

🔴 **Dos avisos que invalidan citas antiguas.** (a) **Desde marzo de 2025 la Comisión Nacional de
Energía (CNE) sustituye a la CRE** — cualquier cita de esta KB que atribuya un acto a «la CRE»
después de esa fecha hay que re-verificarla. (b) **El límite de GD tiene dos cifras en circulación:
0,7 MW** (reglamento del DOF de octubre de 2025) y **500 kW** (probablemente desactualizada).
**No citar el límite sin decir cuál de las dos y de qué fecha** (`G45-6`).

**Brasil:** la certificación **INMETRO** es **requisito para la aprobación de la conexión por la
distribuidora**. 🔴 **Y la norma aplicable también tiene discrepancia:** unas fuentes citan la
**Portaria 004/2011** y otras la **140/2022 modificada por la 515/2023**, ésta con inversores de
hasta **75 kW**. Hay registros INMETRO de 2026 (`002319/2026` on-grid, `006268/2026` con batería).
**Verificar en el INMETRO antes de usar** (`G45-7`).

🔴 **Chile: BUSCADO DOS VECES Y NADA.** Ni `NTCO`, ni certificación de equipos del **Coordinador
Eléctrico Nacional**. `"NTCO" Chile` = **0 repos** y las búsquedas web no devolvieron nada
pertinente. **Se declara como hueco, no como ausencia** (`G45-4`).

## T320 — 🥇🥇 **LA LONGITUD DE UNA LICENCIA NO ES SU IDENTIDAD: LA AUTO-AUDITORÍA DE ESTE PASE TUMBA LA CLAIM MÁS REPETIDA DE ESTA KB** (pase 45, 2026-12-11)

Esta KB cita longitudes de licencia como si identificaran el fichero («MIT (1.069 B)» aparece 25
veces; «MIT (1.068 B)», 16; «1.020 B», 57). Leídos **19 ficheros por bytes** en este pase, hay
**tres colisiones sobre once longitudes normalizadas distintas**: **1.059 B** (`bsgip` ×4 contra
`gridwise`), **1.062 B** (`open-dynamic-export` contra `apifyforge`) y **1.068 B**
(`rt-grid-screening-agent` contra `grid-intake-agent`) — misma longitud, **sha distinto**.

📌 **La longitud es un componente de huella, nunca una identidad. Cite longitud + sha, o no cite la
longitud.** 🔵 Y el mismo instrumento da un segundo resultado: **`bsgip` publica DOS textos MIT
distintos dentro de la misma organización y el mismo programa** (`LICENSE.txt` «The MIT License
(MIT)», 1.059 B; `LICENSE` «MIT License», 1.057 B). **La «constante MIT de la flota» no es constante
ni dentro de un solo dueño.**

🥇🥇 **Y el corolario que vuelve atrás sobre el pase 44: la invariante Apache-2.0 (10.223 B
normalizados, 9/9) tiene un PUNTO CIEGO.** `sandialabs/svp_1547.1` **es** Apache-2.0 y mide **714
B**: la invariante lo rechaza por **14,3×**. **La invariante responde «¿está íntegro el texto
legal?», no «¿es este repo Apache-2.0?».** Sigue valiendo 9/9 para lo que mide; **queda prohibido
usarla al revés.** Todo re-ejecutable en `compose/code/p45-licence-class/`.

## T321 — 🔵 **LA DEMANDA DE IA SIGUE SIENDO EL MOTOR, Y EN ESTE PLANO SE NOTA EN QUE EL EQUIPO PEQUEÑO SE VOLVIÓ INFRAESTRUCTURA REGULADA** (pase 45, 2026-12-11)

El marco macro no cambia y se registra sin re-citarlo como nuevo: la EIA proyecta el consumo
eléctrico de EE. UU. de **4.195 TWh (2025) a 4.268 TWh (2026)**; la IEA describe una carrera por
electricidad, conexiones de red, capacidad de fabricación, chips y capital; BCG cifra en **3,2
billones de USD** la necesidad de APAC hasta 2030. **Europa:** la Comisión publicó el
**3 de junio de 2026** su *Strategic Roadmap for Digitalisation and AI in the Energy Sector*
(comunicación de política, **no** legislación vinculante), con ~**75 M€** para IA en energía y
~**190 M€** para soluciones digitales, y en **julio de 2026** una propuesta de modificación del
Reglamento del Mercado Eléctrico. **China:** plan de acción de la NEA de **mayo de 2026** con **51
escenarios** de aplicación de IA y energía y objetivo de capacidad a 2030. **LATAM:** OLADE sitúa el
presupuesto de IA al alza en el **67 %** de las organizaciones.

📌 **Lo que este plano añade a la tesis: el cuello de botella ya no se gestiona sólo con grandes
activos, se gestiona REGULANDO EL APARATO PEQUEÑO.** Que Victoria exija CSIP-AUS 1.2 a **todo
inversor instalado** y que NSW lo ligue a su *Emergency Backstop* significa que **el inversor
doméstico pasó a ser infraestructura de red con deber de ensayo**. Ahí es donde esta puerta se
convierte en encargo.

## T322 — 🔴 **HUECOS DECLARADOS DEL PASE 45 — que no se confundan con cobertura** (pase 45, 2026-12-11)

- **`G45-1` · Ningún texto legal primario fue legible.** `eur-lex.europa.eu`, `ferc.gov`,
  `standards.org.au`, `inmetro.gov.br` y `dof.gob.mx` **siguen fuera del egreso de esta sesión
  (decimocuarto pase consecutivo)**. **Toda fecha regulatoria de este pase es prensa sectorial o
  documento de gremio.**
- **`G45-2` · Los dos bancos de North America no se inspeccionaron por dentro.** Se leyó su licencia
  por bytes y su metadato; **no** se leyó si sus *scripts* cubren los ensayos de `1547.1-2020` o
  sólo los de la edición anterior. Es exactamente la diferencia entre «hay un banco» y «hay un banco
  que sirve», y es lo que un encargo paga por averiguar.
- **`G45-3` · La fecha australiana tiene tres versiones en fuentes distintas** (mediados de 2026 /
  julio de 2026 / 1-11-2026). Se publica la mejor respaldada y **se declara el conflicto**.
- **`G45-4` · Chile NO SE MIDIÓ pese a dos búsquedas.** `NTCO`, Coordinador Eléctrico Nacional,
  certificación de equipos: cero resultados pertinentes.
- **`G45-5` · India, Japón, Corea y China NO SE MIDIERON en este plano.** APAC quedó cubierto **sólo
  por Australia**, que es donde está la fecha dura — pero cuatro de los mayores mercados de
  inversores del mundo quedan fuera del pase. ⚠️ **Japón y China acumulan ya DOS pases consecutivos
  sin medir en esta KB (`G44-7`).**
- **`G45-6` · México: la vigencia de la consulta de abril de 2026 NO está confirmada**, y el cambio
  CRE→CNE (marzo de 2025) **obliga a re-verificar las citas previas de esta KB a «la CRE»**.
- **`G45-7` · Brasil: la Portaria aplicable tiene dos candidatas** (004/2011 vs. 140/2022+515/2023)
  y **no se resolvió en fuente primaria**.
- **`G45-8` · El contenido de `cactus-test-definitions` NO SE LEYÓ.** Se verificó que existe, su
  licencia por bytes, su tamaño (1.052 KB) y que es YAML versionado en PyPI; **no** se leyó si cubre
  los ensayos completos de la v1.2 o un subconjunto. **Es el artefacto de mayor valor del pase y su
  cobertura real está sin medir.**
- **`G45-9` · `EN 50549` como cero: medido sólo en inglés y por el número de norma.** El pase 44
  demostró que un censo monolingüe borra al obligado regional (`capaciteitskaart`). **No se probó
  `Netzverträglichkeit`, `Konformitätsnachweis`, `certificat de conformité` ni equivalentes.** El
  cero es citable como «no hay repo que lo nombre así», **no** como «no existe código europeo».
- **`G45-10` · El umbral `POR_REFERENCIA` del clasificador está ajustado a UN caso.** Con una sola
  instancia en el snapshot, el umbral (`< invariante/4`) **no está validado** y debe re-ajustarse en
  cuanto aparezca un segundo.

## T323 — 🥇🥇🥇 **LA CONFORMIDAD SE CERTIFICA SOBRE UN SOFTWARE QUE NADIE REGISTRA: EL STACK ABIERTO CUENTA LA IDENTIDAD DEL EQUIPO 922 VECES Y SU VERSIÓN CERO** (pase 46, 2026-12-11)

El régimen de conexión de inversores exige certificar el equipo **y** el certificado se refiere a una
versión de firmware concreta (certificados EESS con versiones listadas, tablas de firmware mínimo de
SMA, *bundles* de Fronius, firmware 2623495 en un certificado Victron). Pero los artefactos abiertos
que **producen** esa evidencia no tienen el campo: sobre 739 ficheros fuente de
`cactus-test-definitions` + `envoy` + `open-dynamic-export` (los tres **MIT**), `EndDevice` aparece
**922** veces y `DERCapability` **240**, mientras `DeviceInformation`, `swVer`, `mfSerNum`, `mfModel`,
`firmware` y `model variant` aparecen **0** — con control positivo por repo y control inventado a 0.
**IEEE 2030.5 define `swVer`; nadie lo puebla.** ⇒ *«¿qué firmware pasó el ensayo?»* no se puede
responder desde la evidencia abierta, y es la única pregunta que decide si el certificado sigue vivo
tras una OTA. **La puerta nº 19 no está cerrada: está sin instrumentar** (`§238`, `§239`).

## T324 — 🥇🥇 **EMEA, NO APAC, ES DONDE ESTE DEBER YA ES OPERATIVO — Y LO ES PORQUE HAY UNA BASE DE DATOS** (pase 46, 2026-12-11)

Alemania ata el firmware al certificado de forma explícita: el **Einheitenzertifikat** de
VDE-AR-N 4105 se refiere a un *dokumentierter Softwarestand*; si el software cambia, el organismo de
certificación comprueba si el certificado sigue valiendo; y **si hay que re-certificar, la versión
actualizada debe notificarse a la base de datos de Einheitenzertifikate**. Eso es un deber con
sujeto, objeto y registro — más operativo que el régimen australiano, que opera por **listas de
producto aprobado** y por **acuerdo de conexión**.
📌 **Y es exactamente la lección que el pase 45 dejó escrita y este pase no aplicó: predije el
certificado y me perdí el REGISTRO** (ver puntuación de `P3`). El valor comercial de los tres últimos
planos de esta KB ha estado **en el registro, no en el certificado**, tres veces seguidas.

## T325 — 🥇 **UN PLAZO DE CONFORMIDAD QUE FLOTA SOBRE UNA NORMA DE ENSAYO QUE AÚN NO EXISTE** (pase 46, 2026-12-11)

VDE-AR-N 4105:2026-03 se publicó el **27-02-2026** y sustituye a la edición 2018-11; el periodo
transitorio termina el **01-03-2027**. Pero para los certificados emitidos bajo la edición anterior
el plazo **no es una fecha**: está atado a la publicación de la norma de ensayo revisada
**DIN VDE V 0124-100**, que en marzo de 2027 previsiblemente aún no existirá, y entonces el plazo
vence **12 meses después de que aparezca, como máximo 24 meses tras la entrada en vigor**.
⇒ Un obligado no puede planificar su re-certificación con un calendario: **depende de la fecha de
publicación de un documento de un tercero**. Para una propuesta, eso convierte el seguimiento de la
publicación de normas en un entregable con valor propio. *(Fuente secundaria; `vde.com` no fue
alcanzable — `§247`.)*

## T326 — 🥇🥇 **EL REGULADOR ACEPTÓ SOFTWARE EN LUGAR DE HARDWARE DENTRO DE UN RÉGIMEN DE CONFORMIDAD** (pase 46, 2026-12-11)

Caso Deye (microinversores, Alemania): los equipos de producción en serie **carecían de un relé de
protección que sí estaba presente en las unidades certificadas**, y la **Bundesnetzagentur aprobó la
solución propuesta por el fabricante vía actualización de firmware**. Es el punto más fuerte del
plano: demuestra que el regulador trata el firmware como **parte sustantiva de la conformidad** —
hasta el extremo de que puede sustituir una pieza física ausente. Si el software puede *crear*
conformidad, el software puede *destruirla*, y eso es precisamente lo que ningún artefacto abierto
registra (`§238`). ⚠️ **Fuente secundaria (prensa técnica alemana), no el acto administrativo. No
citar como decisión formal sin leer el expediente** (`G46-3`).

## T327 — 🥇🥇 **AUTO-AUDITORÍA: LA «INVARIANTE APACHE-2.0» DE ESTA KB NO ES UNA INVARIANTE, ES UN MODO — Y LA CONDICIÓN QUE LA GOBIERNA ES NO HABER TOCADO EL FICHERO** (pase 46, 2026-12-11)

`§245`. Siguiendo la nominación nº 4 del pase 45, re-medí la claim cuantitativa más repetida de esta KB
(`11.358` aparece **74** veces, `cfc7749b96f6` **35**, `11.357` **102**). **Primero reconstruí la
normalización desde los propios números publicados de la KB**, para no comparar peras con manzanas:
colapsar el espacio de cada línea, eliminar líneas vacías y añadir un salto final da **exactamente
10.223 B** sobre `esp-idf`, el valor que la KB usa para la invariante; y *rstrip* tras quitar el
apéndice da **10.173 B**, el otro valor que la KB registra. **Las dos cifras heredadas quedan
identificadas.**

Aplicada **sobre su propia base normalizada** a una muestra fresca de cuatro proyectos Apache-2.0
grandes y bien gobernados:

| Repo | Bytes crudos | Normalizado | ¿= 10.223? | Mecanismo |
|---|---|---|---|---|
| `espressif/esp-idf` | 11.358 | **10.223** | **SÍ** | apéndice intacto **y placeholders `[yyyy]` SIN sustituir** |
| `mcu-tools/mcuboot` | 11.527 | 10.384 | no | apéndice intacto, placeholders sustituidos, texto propio añadido |
| `balena-os/balena-engine` | 10.765 | 9.683 | no | **apéndice eliminado** |
| `theupdateframework/python-tuf` | 9.694 | 9.102 | no | **apéndice eliminado** |

**1 de 4 = 25 %.** ⚠️ **Esto NO refuta el 9/9 del pase 44: es otra muestra.** Lo que hace es
identificar **la condición**: la invariante se cumple cuando el proyecto **no tocó el fichero** —
mantuvo el apéndice no normativo y dejó los placeholders en blanco. 📌 **Corolario, y es la frase
que esta flota debería llevarse: la identidad byte a byte de un fichero de licencia entre
repositorios es evidencia de DESCUIDO, no de higiene.** Confirmado dos veces de forma independiente
en este mismo pase (`§245`, y la segunda confirmación en `§246`).

## T328 — 🔴 **LA SEGUNDA CONFIRMACIÓN, Y ES EN LA ORGANIZACIÓN QUE CERTIFICA: TRES REPOS COMPARTEN UNA PLANTILLA MIT CON EL TITULAR EN BLANCO** (pase 46, 2026-12-11)

`§246`. De los cinco repos `bsgip` leídos por bytes, **tres** llevan `LICENSE.txt` byte-idéntico
(**1.074 B / `c42abea1f899`**) cuyo encabezado es `Copyright © 2024` **seguido de nada** — el
titular nunca se sustituyó. Los otros **dos** llevan un fichero distinto y correcto
(**1.062 B / `43dd92800923`**, `Copyright (c) 2025 bsgip`). La API etiqueta los cinco `MIT`, y
**sustantivamente acierta**: la concesión MIT está íntegra. Pero el control interno es
demoledor — **es la propia organización la que publica después el fichero corregido**, luego no es
un error tipográfico sino un **artefacto de migración**: los tres defectuosos son byte-idénticos
*porque* están sin rellenar. Segunda industria que documenta esta causa (`automotive` `§209`, con
`pyfar` y sus placeholders `[2020] [The pyfar developers]`).

🔵 **Y una colisión de longitud entre un fichero DEFECTUOSO y uno SANO, al mismo byte exacto:**
`c42abea1f899` (bsgip, titular vacío) y `52f742758d02` (`omari91`, `Copyright (c) 2026 Clifford
Ondieki`, correcto) **miden los dos 1.074 B**. El pase 45 le quitó a la longitud la condición de
identidad; este pase añade el caso que más duele: **al mismo tamaño caben la versión sana y la
defectuosa de la misma licencia.** (`§246`)

🔵 **Lo que la longitud SÍ hace, y conviene no tirarlo:** separa la **clase**. Banda MIT medida
1.062–1.074 B (n=7), banda Apache-2.0 9.694–11.527 B (n=4); hueco entre bandas **8.620 B**, ratio
**9,03×**. **El tamaño distingue la clase de licencia con holgura y la identidad del fichero en
absoluto.**

## T329 — 🔴🔴 **MUERTE DE INSTRUMENTO: `curl` YA NO DISTINGUE UNA PÁGINA VIVA DE UNA MUERTA, Y EL CONTROL INVENTADO LO PRUEBA** (pase 46, 2026-12-11)

`§247`. Los ocho hosts no-GitHub consultados devolvieron **`000`** con
`connect_rejected, HTTP 403 (this session's network settings don't allow this host)`:
`cleanenergycouncil.org.au`, `energy.vic.gov.au`, `powercor.com.au`, `energex.com.au`, `vde.com`,
`registro.inmetro.gov.br`, `elevate.energy`. **Y el control inventado
(`cleanenergycouncil.org.au/this-page-does-not-exist-zqvx`) devolvió el MISMO `000`.** ⇒ **un `000`
no transporta ninguna información**: no se puede verificar ni refutar una URL no-GitHub desde esta
sesión. `WebFetch` confirmó por otra vía (`ENOTFOUND` en los dos intentos).

**Lo que SÍ sigue funcionando, y es la vía que hay que usar:** `git ls-remote` (15/15 `rc=0`, dos
controles inventados `rc=128`) y **`raw.githubusercontent.com`** (13 licencias leídas con HTTP 200).
⇒ **La existencia de un repo y el contenido de un fichero se verifican; una página web no.**
**Decimoséptimo pase consecutivo sin fuente primaria**, y el primero en que el fallo es de
**política de red de la sesión**, no de DNS. ⚠️ **Toda cita regulatoria de este pase es secundaria y
está etiquetada como tal en el sitio donde se usa.**

## T330 — 🔵 **LA DEMANDA DE IA SIGUE SIENDO EL MOTOR DEL SECTOR, Y EN ESTE PLANO APARECE COMO PRESIÓN SOBRE EL PROCEDIMIENTO** (pase 46, 2026-12-11)

El contexto macro no cambió de dirección y se re-confirma: la IEA describe una carrera por
electricidad, conexiones de red, chips y capital; la EIA proyecta el consumo eléctrico de EEUU de
**4.195** a **4.268 TWh** entre 2025 y 2026; USEA proyecta crecimiento de demanda del **1,2 % en
2026** y **3,3 % en 2027**; FERC ordenó en junio de 2026 a seis RTO/ISO acelerar la integración de
grandes consumidores. La Comisión Europea publicó el **3 de junio de 2026** su *Strategic Roadmap for
Digitalisation and AI in the Energy Sector* (comunicación, **no** legislación; ~**75 M€** asignados a
IA en energía) y propuso el **17 de julio de 2026** modificar el Reglamento del Mercado Eléctrico.
**Conexión con este plano:** cuanta más prisa hay por conectar equipo, más caro sale que el régimen
de conformidad no sepa qué software corre lo ya conectado — **la deuda que `§238` mide se paga en el
momento de mayor presión de conexión de la historia del sector.**

## T331 — 🔴 **HUECOS DECLARADOS DEL PASE 46 — que no se confundan con cobertura** (pase 46, 2026-12-11)

| Hueco | Qué falta | Coste de cerrarlo |
|---|---|---|
| `G46-1` | **Ninguna fuente primaria.** Todo lo regulatorio de este pase es secundario (blogs de distribuidoras, prensa técnica, guías de certificadores). 17º pase consecutivo | Red: hay que permitir los hosts en la sesión |
| `G46-2` | **IEEE 2030.5 e IEEE 1547-2018 no leídos en su texto.** Que `DeviceInformation` lleve el campo `swVer` lo afirmo **por práctica del protocolo, no leyendo la norma** (es de pago) | Precio de IEEE 2030.5 sin obtener |
| `G46-3` | **El caso Deye está en prensa, no en el expediente** de la Bundesnetzagentur. La frase «el regulador aceptó firmware en vez de hardware» descansa en una fuente secundaria | Una lectura del acto administrativo |
| `G46-4` | **`SA TS 5573:2025` no leído**: es el perfil que Victoria exige desde el 01-11-2026 y no sé si contiene cláusula de versión de firmware | Norma de pago (Standards Australia) |
| `G46-5` | **No ejecuté el banco `cactus-runner`.** Medí el CONTENIDO de las definiciones de ensayo, no su ejecución; que `swVer` no aparezca en el código no prueba que el certificador no lo apunte **fuera** del repo | `uv sync` + una ejecución contra `envoy` |
| `G46-6` | **Japón y China: TERCER pase consecutivo sin medir** (heredado `G45-5`, sin cerrar) | Dos búsquedas en japonés y chino |
| `G46-7` | **Chile: cuarto intento pendiente** (heredado `G45-4`, sin cerrar) | Una búsqueda |
| `G46-8` | **`EN 50549` re-censado sólo en ALEMÁN** (heredado `G45-9`, cerrado **a un tercio**): el alemán dio el mejor hallazgo del pase (`T324`); **francés y neerlandés siguen sin medir** | Dos búsquedas |
| `G46-9` | **El registro INMETRO no se abrió**: sé que existe y que registra cambios a nivel de MODELO porque lo dicen los resultados de búsqueda, pero `registro.inmetro.gov.br` es inalcanzable (`§247`). **No sé si es consultable por máquina**, que es justo lo que decide la receta `Receta 189` | Red |
| `G46-10` | **No medí el inventario de `fwupd` por dentro.** Lo clasifico como «sabe qué versión corre cada equipo» por su descripción y función conocida, **no** por lectura de su modelo de datos | Un clon y un `grep` |
| `G46-11` | **El informe FINOS/Linux Foundation 2026 sigue sin leer** — heredado *fleet-wide*, 16 pases | Una lectura |

🔵 **NINGÚN TIPO DE PUERTA NUEVO: la nº 19 es una puerta de MANTENIMIENTO, y es la primera de esta
serie que no se abre ni con dinero ni con permiso, sino con un CAMPO QUE NADIE ESCRIBIÓ.**

## T332 — 🥇🥇🥇 **LA ASIMETRÍA MÁS LIMPIA DE LA KB: 50 REPOS LEEN EL REGISTRO, CERO LO ESCRIBEN — Y EL ÚNICO ACTO OBLIGATORIO ES ESCRIBIRLO** (pase 47, 2026-12-12)

`Marktstammdatenregister` = **50 repositorios, 50 en el plano**. Clasifiqué las **50 descripciones
por el verbo**: descargar (18), consultar/servir (9), visualizar (13), analizar (9), verificar (2),
**inscribir (0)**. El deber alemán es **dar de alta la instalación en un mes**, con pérdida de
retribución EEG/KWKG y multa, y la BNetzA escribiendo a **~1.000 operadores no registrados al mes**.

⇒ **Cincuenta maneras de leer lo que alguien tecleó a mano, y ninguna de teclearlo.** Es la cuarta
vez que esta KB ve la forma (`EMITIR:CONFORMAR` pases 31-35, `ENTREGAR:CONSTAR` pase 46) y la
**primera con el lado abierto LLENO**, lo que vuelve la ausencia mucho más informativa: **no es
incapacidad, es falta de incentivo.** El que inscribe lo hace **una vez por instalación**; el que
consulta lo hace **todos los días**.

## T333 — 🥇🥇🥇 **EL PAR CONTROLADO: MISMO DEBER, COMUNIDADES COMPARABLES, 50 CONTRA 1 — Y LA VARIABLE ES LA LICENCIA DEL *DATO*, NO DEL SOFTWARE** (pase 47, 2026-12-12)

Alemania y Australia tienen **el mismo deber** (alta del equipo tras la puesta en servicio: 1 mes
vs 20 días) y **comunidades abiertas de energía comparables** — de hecho la australiana está **más
estrellada** en cabecera (`opennem` **138★ MIT**, `NEMOSIS` **113★**, `nem-reader` **56★ MIT**) que
la alemana del MaStR.

| | 🇩🇪 MaStR | 🇦🇺 AEMO DER Register |
|---|---|---|
| ¿Contenido publicado? | 🟢 volcado diario libre, `DL-DE-BY-2.0` | 🔴 sólo informes **agregados** (acceso por NER 7.15.5) |
| Repos del registro | **50** | **1** (0★, sin licencia, sin tocar desde 2025-06-18) |

⇒ **El tier abierto de un registro no sigue al deber ni al tamaño de la comunidad: sigue a si el
CORPUS ENTERO se puede leer a máquina.** Esto **acota la ley del pase 39** («sigue a quién tiene el
derecho de verificar»): aquí nadie verifica, y lo que decide es **quién puede leerlo todo**.
🔴 **Y la licencia que gobierna el plano es una licencia de DATO (`DL-DE-BY-2.0`), que no vive en
ningún repositorio y que `license.spdx_id` no puede ver.** Cuarenta y siete pases midiendo
licencias de software y la decisiva no era de software.

🔵 **Brasil da el tercer estado y evita que esto se cuente como ley:** publica datos abiertos
(ANEEL MMGD) y **sí** nace población (`ANEEL geracao distribuida` = **9**), pero el techo es **1★**
y casi no hay licencias. **Dato abierto ⇒ población; no ⇒ calidad.** El segundo factor que separa
50/151★ de 9/1★ **este pase no lo aísla** (`G47-3`).

## T334 — 🥇🥇🥇 **EL EXPERIMENTO DE VOCABULARIO CON EL REFERENTE FIJO: EL MISMO REGISTRO, TRES NOMBRES, PRECISIÓN 100 % / 100 % / 20 %** (pase 47, 2026-12-12)

Todos los hallazgos de vocabulario de esta flota comparaban **términos distintos**. Éste compara
**tres nombres del MISMO objeto**, en el mismo pase, con el mismo instrumento:

| Consulta | `total_count` | On-plane en el top-5 | Precisión |
|---|---|---|---|
| `Marktstammdatenregister` (24 car., compuesto alemán) | **50** | **5/5** — y las **50/50** al leerlas todas | **100 %** |
| `Marktstammdaten` (15 car., truncado) | **10** | **5/5** | **100 %** |
| `MaStR` (**la abreviatura OFICIAL del propio registro**, 5 car.) | **4.588** | **1/5** | **≈20 %** |

⇒ **La precisión no la decide lo específico del SIGNIFICADO: la decide si el token es SUBCADENA de
una palabra popular ajena.** `MaStR` ⊂ `Mastra` → `mastra-ai/mastra` (**30.152 ★**), `mastrojs/mastro`
(207★), `mastrogpt`. Y la búsqueda de GitHub **ignora las mayúsculas**, que es justo lo único que
hace legible `MaStR` para un humano: **el CamelCase que transporta el significado se destruye en la
consulta.**

📌 **CORRIGE la ley del vocabulario de la flota.** `education` dijo «nombra el PRODUCTO, no el
concepto»; `automotive` añadió «nunca el NÚMERO DE INSTRUMENTO». Ahora: **tampoco la ABREVIATURA
OFICIAL del producto, si es corta.** Y el corolario que nadie esperaba: **el compuesto alemán largo
y feo es la mejor consulta que esta flota ha medido en 47 pases.** Cuando un dominio tiene un
término morfológicamente único, **úsalo entero**.

## T335 — 🔴 **`in:name` NO LIMPIÓ EL CENSO: LO EMPEORÓ, Y CONTRADICE LO QUE ESTA KB AFIRMA DESDE EL PASE 35** (pase 47, 2026-12-12)

Medido: `MaStR` = **4.588**; `MaStR in:name` = **4.618**. **Más, no menos**, y el top-5 sigue
dominado por `mastra-*`. El pase 35 dejó escrito que con `in:name` se limpia el tope del censo.
⇒ **Ese consejo no es universal.** No sé el mecanismo y **no lo invento**: queda como `G47-4`, con
el número medido delante. 📌 **Lo que sí vale como regla: comprobar que el calificador reduce el
censo ANTES de atribuirle una limpieza.**

## T336 — 🥇🥇 **`license.spdx_id` FALLA 4 DE 22 (18 %) Y LO HACE EN LAS DOS DIRECCIONES OPUESTAS EN LA MISMA MUESTRA** (pase 47, 2026-12-12)

| Repo | ★ | API | Bytes | Causa medida |
|---|---|---|---|---|
| `UNSW-CEEM/NEMOSIS` | **113** | `NOASSERTION` | **GPL-3.0-or-later** | **808 B de declaración del programa ANTEPUESTOS** al título |
| `finnus/ee-status` | 3 | `NOASSERTION` | **GPL-3.0-or-later** *(notice-only)* | **643 B: el permiso está, el TEXTO de la licencia NO** |
| `Janderson-eng/seb-normas` | 1 | `NOASSERTION` | **MIT** | **apéndice de 171 B** que saca los **datos** del permiso |
| `hupe1980/mastr` | 0 | `Apache-2.0` | **MIT OR Apache-2.0** | **licencia DOBLE** (convención Rust) colapsada a **la más restrictiva** |

🥇 **Los dos primeros son ESPEJO EXACTO en un solo eje:** NEMOSIS lleva **aviso + texto** (35.957 B);
`ee-status` lleva **el mismo permiso y ningún texto** (643 B). **55× menos bytes para la misma
concesión, y la misma etiqueta vacía.** ⇒ `NOASSERTION` **no significa «licencia desconocida»:
significa «el fichero no es una copia literal reconocible», que es una propiedad TIPOGRÁFICA.**

🔴 **Y el cuarto caso es el peligroso para un estudio:** el campo **esconde la opción permisiva**.
Un filtro que acepte `Apache-2.0` lo toma igual, pero un filtro que exija MIT lo descarta **teniendo
MIT disponible**. 📌 **Regla predecible desde el árbol de ficheros, como la de CRAN de
`automotive`: repo Rust (`Cargo.toml`) ⇒ sospechar `LICENSE-MIT` + `LICENSE-APACHE`.** No es
garantía: `norman27/mastr-energy-cli` también es Rust y trae un `LICENSE` MIT normal.

🔴🔴 **LA SONDA DE 9 NOMBRES DE ESTA FLOTA NO VE NINGUNO DE LOS DOS FICHEROS DE UN REPO DUAL.**
`LICENSE-MIT` y `LICENSE-APACHE` son los nombres **nº 10 y nº 11**. Con la sonda vieja,
`hupe1980/mastr` daba **«sin licencia»**, en silencio. **La sonda pasa a 11 nombres** y queda
ejecutable en `compose/code/p47-licence-probe/`. Lo cacé **sólo** porque
`gh api search/code -f q='repo:… filename:LICENSE'` **nombra el fichero** en vez de adivinarlo.

## T337 — 🥇🥇 **EL TEXTO DE LA GPL-3.0 NOMBRA A LA AGPL DENTRO DE SÍ MISMO, Y POR ESO MI PROPIO CLASIFICADOR LLAMÓ AGPL A TODA GPL — LO CAZÓ LA BANDA DE TAMAÑO** (pase 47, 2026-12-12)

En su **primera** ejecución, el resolutor que escribí clasificó NEMOSIS como **AGPL-3.0**. Causa:
la **sección 13 de la GPL-3.0** se titula *«Use with the GNU Affero General Public License»*, así que
buscar el marcador más específico primero **y en cualquier posición** convierte **cualquier**
GPL-3.0 en AGPL.

Lo delató **la banda de tamaño**, al avisar de `35.957 B fuera de (34.400, 34.700)`.

⇒ 🥇 **Las bandas de tamaño de esta flota NO sirven para identificar una licencia. Sirven para
DUDAR de una clasificación, y en ese papel acaban de pagar su coste entero.** El arreglo:
**anclar el título a su propia línea y sin `IGNORECASE`**. Hay test de regresión (`M2` mete una
mención inline a la AGPL dentro de la GPL y comprueba que ya no la mueve).

## T338 — 🔴 **LA BANDA MIT PIERDE SU PRIMER CASO EN 15 INDUSTRIAS, Y EL FUGITIVO ES MIT CANÓNICA** (pase 47, 2026-12-12)

`Janderson-eng/seb-normas` mide **1.258 B** — **fuera** de la banda `1.048-1.184 B` que esta flota
afirmaba 15 industrias seguidas — y es **MIT canónica**, byte a byte idéntica salvo la línea de
copyright, **más 171 B en portugués**:

> *«Os documentos normativos e conjuntos de dados referenciados por este software pertencem aos
> respectivos órgãos emissores e não estão cobertos por esta licença.»*

El control `M9` lo prueba: **quitado el apéndice, vuelve a la banda**. ⇒ **La banda MIT es un MODO,
no una regla** — exactamente lo que el pase 46 hizo con la «invariante Apache-2.0».
🥇 **Y el contenido del apéndice es el pase entero en 171 bytes: un autor LATAM distinguiendo a mano
la licencia del SOFTWARE de la licencia del DATO**, que es la distinción que `T333` identifica como
la variable del plano. **La aserción de mi test cambió de valor al entrar el fichero y la dejé
escrita con el valor medido (4 de 5), no con el heredado.**

🔵 **Las dos AGPL del plano (34.520 B y 34.523 B) difieren en 3 bytes y en NADA semántico:** `diff`
da **10 líneas**, todas `http://`→`https://` (4 URLs) más un reajuste de línea. Confirma la
decomposición de `automotive` pase 40 desde el otro lado: **tamaños casi iguales, hashes distintos,
cero diferencia de significado.**

## T339 — 🔴🔴 **CORRECCIÓN DE `§247`: `curl` NO HA MUERTO — ESTÁ ACOTADO AL HOST, Y EL PASE 42 YA LO HABÍA DICHO BIEN** (pase 47, 2026-12-12)

El pase 46 dejó escrito que «`curl` ya no distingue una página viva de una muerta». **Medido este
pase, con controles:**

| Host | Fichero real | Control inventado | Veredicto |
|---|---|---|---|
| `raw.githubusercontent.com` | **200** (`LICENSE.md` de `open-MaStR`) | **404** (repo inventado) y **404** (fichero inexistente) | 🟢 **INSTRUMENTO VIVO Y DISCRIMINANTE** |
| `bundesnetzagentur.de`, `marktstammdatenregister.de`, `aemo.com.au`, `spdx.org` | **000** ×4 | **000** (host `.invalid` inventado) | 🔴 **muerto: no discrimina** |

⇒ **`§247` es verdadero para hosts fuera de la lista y FALSO para `raw.githubusercontent.com`,
donde se leyeron 17 ficheros de licencia por bytes este mismo pase.** El pase 42 ya tenía el modelo
correcto («medíamos el MÉTODO cuando la variable era el HOST») y el 46 lo sobre-generalizó.
📌 **Un `000` con `connect_rejected` significa «no permitido» y NO transporta información sobre
existencia** — el control inventado da el mismo `000`, así que ni el pie del proxy, que **sí** nombra
cada host, puede distinguir bloqueado de inexistente: **el rechazo ocurre antes de la resolución.**

🔵 `gh api repos/{owner}/{repo}` sigue dando **403** en repos no adjuntos: **20ª confirmación**.
Sustituto que funciona: `search/repositories -f q='repo:owner/name'`. Consultas espaciadas 7-8 s,
**sin límite secundario este pase**.

## T340 — 🔴 **EL CONTADOR `pNNNN` DE LA FLOTA ESTÁ COLISIONADO: `p1083` SE EMITIÓ DOS VECES** (pase 47, 2026-12-12)

🔴 **§248 — LA IDENTIDAD DE FLOTA DE ESTE PASE ES `p1084`, Y ES EL PRIMER VALOR LIBRE**

`energy` pase 46 publicó **`p1083`** el 2026-12-11. `automotive` pase 40 publicó **`p1083`** el
2026-12-12 declarando que era «estrictamente mayor que todo `pNNNN` observado en la flota»: midió
su propio repo y `rotation.json`, **no midió esta KB**. ⇒ **Tomo `p1084`** y lo digo en el sobre.
📌 **Medir el máximo en `rotation.json` NO basta: `last_status` sólo lleva el estado del pase
ANTERIOR, no de los doce repos.** Quien quiera el contador bueno tiene que **clonar y medir**, o la
flota aceptar que `pNNNN` es local y dejar de llamarlo global.

## T341 — 🔵 **LA DEMANDA DE IA SIGUE SIENDO EL MOTOR DEL SECTOR, Y EN ESTE PLANO LLEGA COMO PRESIÓN SOBRE EL CENSO DE ACTIVOS** (pase 47, 2026-12-12)

La tesis de 2026 no cambia: la red es el cuello de botella. La IEA describe una **pugna por
electricidad, conexiones de red, capacidad de fabricación, chips y capital** en toda la cadena de
la IA, y señala **escasez de memoria de alto ancho de banda (HBM)** en los últimos seis meses. La
EIA proyecta el consumo eléctrico de EE. UU. de **4.195 mil M kWh (2025) a 4.268 mil M kWh (2026)**.
Deloitte añade que las utilities entran en 2026 **lastradas por deuda técnica y de datos**, lo que
limita su avance en IA.

⇒ **Conexión con este plano, y es directa:** si la red es el cuello de botella, **saber qué hay
conectado** deja de ser estadística y pasa a ser planificación. **El registro es el inventario del
cuello de botella.** Alemania lo publica; Australia no; Norteamérica no lo tiene y trabaja la cola
de conexión (85 repos, dos tocados el 2026-12-11). ⚠️ **Todas estas cifras son de consultoría o de
agencia vía buscador: ninguna fuente primaria fue alcanzable** (`§247`, `T339`).

## T342 — ⚠️ **CUATRO ESPECIES DE RUIDO NUEVAS Y LA MÁS INSTRUCTIVA ES EL NOMBRE DE PILA DE UNA PERSONA** (pase 47, 2026-12-12)

Serie de ruido: **adopto el contador de FLOTA (#134-#143)**, no el local de `energy`, que estaba
cerrado en **#57**. Como `134 > 57` **no hay colisión** y el historial local `#1`-`#57` sigue
válido — mismo criterio que usó `automotive` pase 40.

| # | Consulta | `total_count` | On-plane | Especie |
|---|---|---|---|---|
| #134 | `MaStR` | **4.588** | **1/5** | **SUBCADENA de producto popular**: `mastra-ai/mastra` 30.152★ |
| #135 | `asset register` | **1.073** | **0/5** | **vive entero en otro sector**: ITAM, ISO 27001, catálogos Excel |
| #136 | `device registration` | **1.174** | **0/5** | **automatización de cuentas**: TikTok, Google GSF, plugin GPU de k8s |
| #137 | `installer portal` | **521** | **0/5** | **instaladores de portales IPTV** (Stalker/Ministra MW) |
| #138 | `cadastro de equipamento` | **162** | **0/5** | **CRUD de clase**: trabajos de Java/C/JavaFX |
| #139 | `DER registry` | **33** | **0/5** | **acrónimo de 3 letras**: `der` alemán, cripto DERO, `ppx_derivers` |
| #140 | `ANEEL` | **628** | **2/5** | 🥇 **NOMBRE DE PILA**: el nº1 es spam cripto citando a **Aneel** Bhusri, cofundador de Workday |
| #141 | `AEMO` | **723** | **0/5 para el REGISTRO** | **on-industry, off-plano**: todo es mercado NEM, no el DER Register |
| #142 | `Anlagenregister` | **2** | **0/2** | **el término correcto en el país equivocado**: el nº1 es `anlagenregister.at`, **Austria** |
| #143 | `MaStR in:name` | **4.618** | 1/5 | **el calificador que EMPEORA el censo** (`T335`) |

🟢 **Tres controles negativos, los tres `0`, ejecutados ANTES de anotar cualquier número:**
`marktstamm zebra quixote pelican p1084`, `energy device register unicorn quantum p1084`,
`aneel marktstamm aemo wombat p1084`. **Controles inventados de repo (`git ls-remote`): DEAD 2/2.**

🥇 **#140 es la especie más instructiva del pase y es nueva en esta KB:** un acrónimo de regulador
que es **también el nombre de pila de un fundador de software muy citado**. No es homografía de
dominio ni prefijo numérico: es **antroponimia**. ⇒ **Antes de censar las siglas de un regulador,
comprobar que no sean el nombre de una persona famosa en tecnología.**

## T343 — 🔴 **HUECOS DECLARADOS DEL PASE 47 — que no se confundan con cobertura** (pase 47, 2026-12-12)

| id | Hueco | Coste de cerrarlo |
|---|---|---|
| `G47-1` | **CERO fuentes primarias, 19º pase consecutivo.** Los 4 hosts no-GitHub probados dieron `000`, y el control inventado también. **Toda cita regulatoria de este pase es secundaria**: el plazo de 1 mes, la 3ª modificación de la MaStRV (08-10-2026, vigor 15-10-2026, partes desde 01-04-2027), las ~1.000 cartas/mes, los 20 días de Ausgrid y la NER 7.15.5 | **permitir los hosts en la configuración de red ANTES de empezar**. No es trabajo de investigación |
| `G47-2` | **No confirmé si el registro por instalación del AEMO DER Register es consultable por un tercero.** Es la variable central de `T333` y la tengo **por ausencia de evidencia de publicación**, no por una regla leída. Lo que sí medí es el efecto: 1 repo contra 50 | leer **NER cap. 7 (incl. 7.15.5)** y las *DER Register information guidelines*. **Alto valor: si me equivoco, `T333` cae** |
| `G47-3` | **El segundo factor que separa Alemania (50 repos/151★) de Brasil (9/1★) con el dato abierto en ambos.** `T333` lo deja nombrado y **sin aislar** | comparar esquema, estabilidad y granularidad de los dos volcados. Medio |
| `G47-4` | **Por qué `in:name` AUMENTA el censo** (4.588 → 4.618). Contradice al pase 35 y no sé el mecanismo | barato: 3-4 consultas con y sin calificador sobre términos de control |
| `G47-5` | **China y Japón: CUARTO pase sin medir.** No sé si tienen registro de equipo conectado. **No afirmo ausencia** | buscar en chino y japonés. El pase 44 demostró el canal con el neerlandés |
| `G47-6` | **India y Sudáfrica (EMEA ampliada) sin tocar**, igual que los dos anteriores | medio |
| `G47-7` | **Chile: quinto intento fallido.** El plano LATAM lo cubrí sólo por Brasil | medio |
| `G47-8` | **No ejecuté `open-MaStR`.** Mi lectura de «baja el volcado y envuelve la API» viene de su descripción y de su documentación, **no de correrlo**. Es el ancla de 151★ del plano | **barato y es lo que más valor añade**: convierte «parece» en «hace» |
| `G47-9` | **No conté cuántos de los 50 usan el volcado frente a la API.** Digo «la mayoría» a partir de las descripciones, que es más débil de lo que suena | barato: leer los 50 `README` |
| `G47-10` | **El informe FINOS/Linux Foundation 2026 sigue sin leerse por la flota: 18 pases.** Hueco heredado, no mío | — |

## T344 — 🥇🥇🥇 **EL MISMO REGISTRO, EL MISMO PLAZO Y LA AUDITABILIDAD OPUESTA: 5 FECHAS DE HECHO CONTRA 1 DE INSCRIPCIÓN** (pase 48, 2026-12-12)

La pregunta de los pases 36-47 era *«¿existe código abierto para este deber?»*. Este pase cambia
la pregunta, y el cambio es el hallazgo:

> **¿guarda el registro el PAR (fecha del hecho, fecha de su inscripción)?**

Sin el segundo elemento no se puede saber **si la actualización llegó dentro de plazo**, aunque el
hecho conste en el volcado y aunque el plazo esté publicado. Leído del código de
`OpenEnergyPlatform/open-MaStR` (**390 campos mapeados** en `open_mastr/utils/constants.py`), el
plano tiene **11 campos** y esta estructura:

| Transición | Fechas de HECHO | Fechas de INSCRIPCIÓN | ¿Auditable desde el dato abierto? |
|---|---|---|---|
| `Betreiberwechsel` (cambio de operador) | 1 — `DatumDesBetreiberwechsels` | **1** — `DatumRegistrierungDesBetreiberwechsels` | 🟢 **SÍ** |
| `Stilllegung` final | 1 — `DatumEndgueltigeStilllegung` | **0** | 🔴 no |
| `Stilllegung` temporal | 2 — `DatumBeginnVoruebergehendeStilllegung`, `DatumBeendigungVorlaeufigenStilllegung` | **0** | 🔴 no |
| `Stilllegung` mixta | 1 — `DatumBeginnVorlaeufigenOderEndgueltigenStilllegung` | **0** | 🔴 no |

⇒ **Un solo campo de inscripción en todo el plano, y le toca a la transición que NO lleva la
sanción interesante.** Las dos transiciones comparten el plazo de **1 mes** (secundario, citado
como `§ 5 Abs. 3 MaStRV`), el mismo registro y el mismo regulador. Una se puede auditar desde el
volcado público; la otra no, y no por falta de permiso ni de licencia, **sino porque el campo no
existe**. Búsqueda exhaustiva de `Datum*Stilllegung*Registrierung*` en el árbol: **cero**.

📌 **LEY NUEVA, y es la que esta KB llevaba 12 pases rozando: «¿hay oferta abierta?» y «¿es
auditable el deber?» son preguntas DISTINTAS. Cuenta los PARES, no los campos.** Un deber con
diez campos abiertos y ninguna marca de tiempo de inscripción es, en términos de cumplimiento,
tan opaco como uno cerrado.

🟢 **Ejecutable y verde:** `compose/code/p48-registry-lateness/` (`PASS=67 FAIL=0`, exit `0`,
offline). `auditable()` devuelve `True` sólo para `betreiberwechsel` y `False` para las tres
formas de `Stilllegung`.

## T345 — 🥇🥇🥇 **LA TERCERA COLUMNA DE LA ASIMETRÍA ES CERO, COMO SE PREDIJO — Y APARECE UNA CUARTA QUE NO ESTABA EN EL MAPA** (pase 48, 2026-12-12)

El `pase 47` publicó la asimetría **CONSULTAR 50 : INSCRIBIR 0**. Este pase midió la tercera
columna y encontró la cuarta:

| Acto | Repos abiertos | Cómo se midió |
|---|---|---|
| **CONSULTAR** el registro | **50** | censo del `pase 47`, no re-medido aquí |
| **INSCRIBIR** una alta | **0** | `pase 47` |
| **ACTUALIZAR / DAR DE BAJA** | **0** | este pase: `AnzeigeEinerStilllegung` → 9 hits / 6 repos, **6 de 6 en plano**, y **ninguno escribe**: el token aparece como NOMBRE DE COLUMNA en quien lee el volcado |
| **AUDITAR el retraso** | **1 de 2 transiciones** | `T344` — posible para `Betreiberwechsel`, imposible para `Stilllegung` |

⚠️ **La cuarta columna es la interesante y nadie la había mirado**, porque no requiere permiso de
escritura: **el propio volcado público lleva la prueba del retraso** cuando el par de fechas
existe. Es la única casilla de este plano que un estudio puede llenar **hoy**, con dato abierto y
sin convenio con el regulador.

🔴 **Y el canal de escritura australiano es cero por tres vías independientes:**
`AEMO DER Register submit` → **0**, `CER Installer Portal` → **0**, `aemo installer portal` → **0**;
controles inventados `SetEinheitQZXV` y `AnzeigeEinerStilllegungZZQ` → **0 / 0**.

## T346 — 🥇🥇 **EL MODELO DE DATOS RESOLVIÓ LO QUE DOS FUENTES SECUNDARIAS SE CONTRADECÍAN — Y HAY QUE DECIR EXACTAMENTE QUÉ RESOLVIÓ** (pase 48, 2026-12-12)

Dos guías alemanas de red se contradicen sobre la **baja temporal**: *Stadtwerke Iserlohn* dice que
registrar una `vorübergehende Stilllegung` es **voluntario**; otra guía dice que **ambas**, final y
temporal, **deben** declararse. Sin fuente primaria alcanzable (`G48-1`), la flota habría tenido
que promediar o callar.

🥇 **El código lo acota sin ser fuente de derecho.** El registro **modela la baja temporal como
estado de primera clase**: `DatumBeginnVoruebergehendeStilllegung`, `DatumBeendigungVorlaeufigenStilllegung`,
`ArtDerStilllegung` (*tipo* de baja) y `AnzeigeEinerStilllegung` (*el acto de declararla*). El
canal existe y está diferenciado.

⚠️ **Y aquí está el límite, que importa más que el hallazgo:** un esquema dice **qué puede
registrar** el regulador, **no qué obliga**. La contradicción sobre la **obligatoriedad** sigue
**ABIERTA** (`G48-2`). Lo que el código cierra es el **espacio de estados**; lo que no cierra es
el deber.

📌 **INSTRUMENTO NUEVO PARA LA FLOTA: cuando dos fuentes secundarias se contradicen, lee el
ESQUEMA de la implementación abierta. Acota el espacio de lo declarable y cuesta un `grep`. No
confundas esa cota con la norma.**

## T347 — 🥇🥇🥇 **LA TRAMPA DE ESTE PLANO ES DE TIEMPO Y TIENE TRES EJES, NO UNO** (pase 48, 2026-12-12)

`automotive` `pase 41` nominó para `energy` una trampa de **unidad física** (kWh vs kW, MWh vs MW).
**No es eso.** La trampa de este plano es el **plazo**, y se descompone en tres ejes
independientes que hay que separar porque mezclarlos produce veredictos falsos:

| Eje | Caso medido | Consecuencia |
|---|---|---|
| **1 · Magnitud de tiempo** | `20 calendar_day` (Ausgrid) vs `20 business_day` (AEMO FAQ / Essential Energy) | desde el 2-nov: vence **22-nov** o **30-nov**. **Ocho días** sobre el mismo numeral |
| **2 · Signo** | `30 calendar_day` **retrospectivo** (Luisiana, aviso tras el último día de generación) vs **prospectivo** (Maryland y RCMU, aviso 30 días ANTES) | desde el 20-dic: vence **20-nov** o **19-ene**. **60 días de horquilla** sobre el mismo numeral y la misma unidad |
| **3 · Hecho generador** | **11 plazos de 9 jurisdicciones → 11 hechos distintos**, ni uno repetido | un plazo sin su hecho **no es una obligación, es un número** |

🥇 **El eje 2 es nuevo para esta flota entera.** `automotive` encontró numeral compartido con
**dimensión** distinta (0,3 m/s vs 0,3 m). Aquí el numeral, la unidad **y** la dimensión coinciden
y lo único que cambia es **hacia qué lado corre el reloj** — y produce el error más grande de los
tres. Un sistema que trate los «30 días» de Maryland como los de Luisiana avisa **dos meses tarde**.

🟢 `numeral_collision()` → 1, `sign_collision()` → 2, `trigger_census()` → 11 de 11, con
`due_date_signed()` lanzando `ValueError` antes que inventar un prospectivo en días hábiles.

## T348 — 🔴🔴 **EL ARNÉS CAZÓ UN DEFECTO DE MODELADO EN SU PROPIO AUTOR, Y ES UN DEFECTO QUE CUALQUIER ESTUDIO VA A COMETER** (pase 48, 2026-12-12)

La primera versión comprobaba el plazo alemán de un mes **truncando** una diferencia de meses:

```
lateness(15-ene, 1-mar, "month") == 1     # mes y medio real, truncado a 1
deadline_met(..., limit=1, "month")       # 1 <= 1  -> CUMPLE. FALSO.
```

Un contero truncado de meses **deja pasar hasta dos meses menos un día** contra un plazo de un mes.
⇒ **Un plazo en meses se comprueba contra una FECHA DE VENCIMIENTO construida
(`add_months` con recorte al último día del mes), nunca contra un conteo truncado.**
`31-ene + 1 mes = 28-feb` (y `29-feb` en bisiesto): la aserción está en el arnés.

📌 **Y el método importa más que el bug: lo cazó una ASERCIÓN, no una revisión.** El valor de
escribir el arnés **antes** de publicar la receta es exactamente éste; el `pase 47` publicó
`PASS=82` sin que ninguna aserción tocase aritmética de plazos. **Un `FAIL` en el propio banco es
el hallazgo más barato de todo el pase.**

## T349 — 🥇🥇🥇 **LA LEY DEL VOCABULARIO NO ES MORFOLÓGICA: ES REFERENCIAL. `Stilllegung` ES LARGA, ALEMANA Y FEA — Y FALLA POR DOS ÓRDENES DE MAGNITUD** (pase 48, 2026-12-12)

Esta KB afirma desde el `pase 35`, y el `pase 47` lo reforzó con un experimento de referente fijo,
que **el nombre largo y feo gana al corto**. Sellé una predicción con la versión **morfológica** de
esa ley (`Stilllegung` < 150 hits, precisión > 50 %) y **falló por 114×**:

| Token | Hits | Precisión en plano | Qué es morfológicamente |
|---|---|---|---|
| `Stilllegung` | **17.152** | baja | palabra alemana larga, compuesta, sin acentos |
| `decommissioning` | **237.406** | <10 % (nuclear, petróleo-gas, retirada de activos TI) | palabra inglesa larga |
| `deregistration` | **445.440** | ~0 (IAM, dispositivos) | palabra inglesa larga |
| `Betreiberwechsel` | **1.020** | baja | compuesto alemán largo |
| `SetEinheit` | **1.396** | **0 de 14 repos** (ERP, software de cervecería, historiales médicos, prácticas de alumnos) | compuesto alemán |
| `DatumEndgueltigeStilllegung` | **304** | **alta: 23 repos, todos del plano** | nombre de campo |
| `EinheitBetriebsstatus` | **385** | alta: 31 repos del plano | nombre de campo |
| `AnzeigeEinerStilllegung` | **9** | **6 de 6 = 100 %** | nombre de campo |

⇒ 📌 **LA LEY CORREGIDA: lo que decide la precisión no es la LONGITUD ni el IDIOMA ni la FEALDAD,
es la ESPECIFICIDAD REFERENCIAL. Un NOMBRE PROPIO DE ARTEFACTO (campo, registro, norma) acierta;
un SUSTANTIVO COMÚN o un COMPUESTO GENÉRICO falla, por largo y feo que sea.** `Stilllegung` es el
acto jurídico **en general** y vive en catastros municipales, minería y obra civil;
`AnzeigeEinerStilllegung` sólo puede referirse a **un campo de un registro**.

🥇 **Corolario operativo y barato: el mejor vocabulario de arranque de un plano no son sus
palabras, son los NOMBRES DE CAMPO de su implementación abierta.** Se obtienen con un `grep` al
árbol y rinden 100 % de precisión donde la palabra del dominio rinde ~0.

## T350 — 🥇🥇🥇 **`license.spdx_id` ES CIEGO A UNA CONVENCIÓN ENTERA Y ESTANDARIZADA: REUSE. UN REPO DE 238 ★ FIGURA SIN LICENCIA Y ES MIT** (pase 48, 2026-12-12)

`PyPSA/powerplantmatching` — **238 ★**, el repo más estrellado que este pase tocó — tiene
`license.spdx_id` = **`null`**. No le falta licencia: la tiene en
**`LICENSES/MIT.txt`** (**1.078 B**, HTTP **200**, texto `MIT License`), según la
**especificación REUSE** (`REUSE.toml` presente en la raíz, HTTP **200**).

| Repo | ★ | Campo | Bytes | Causa |
|---|---|---|---|---|
| `PyPSA/powerplantmatching` | 238 | 🔴 `null` | **MIT** en `LICENSES/MIT.txt` | **REUSE sin `LICENSE` en raíz** |
| `assume-framework/assume` | 133 | 🟢 `MIT` | MIT en `LICENSE.txt` **y** `LICENSES/MIT.txt` | REUSE **con** `LICENSE.txt` en raíz ⇒ el campo lo ve |

⇒ 🥇 **EL MECANISMO, y es predecible sin leer nada: el detector de GitHub mira la RAÍZ, no el
directorio `LICENSES/`. Un repo REUSE-conforme SIN fichero en raíz figura como `null`.**
`assume` prueba el contrafactual: misma convención, pero conserva el fichero de raíz y el campo
acierta. **No es un fallo aleatorio del campo: es un punto ciego enumerable.**

📌 **LA SONDA DE LICENCIAS PASA DE 11 A 12 NOMBRES: añadir `LICENSES/<SPDX>.txt`.** La del
`pase 47` (11 nombres, tras añadir `LICENSE-MIT`/`LICENSE-APACHE`) **habría devuelto «sin
licencia» para un repo MIT de 238 ★.**
📌 **Y PREDICTOR GRATIS, de la familia de `Cargo.toml ⇒ licencia doble` (`pase 47`) y
`DESCRIPTION ⇒ campo no fiable` (`automotive pase 40`): `REUSE.toml` o `.reuse/dep5` en el árbol
⇒ `spdx_id` NO FIABLE.** Señal secundaria: **207 ficheros `*.license`** de acompañamiento en
`assume`. Y es una convención de la **investigación energética europea** (PyPSA, ASSUME, OpenEgo),
justo la población de la que esta KB vive.

🔴 **Esto refuta mi propia predicción `P5`, que se puso del lado de `automotive` contra el
`pase 47` de esta casa:** acuerdo campo↔bytes **7 de 8 (87,5 %)**, por debajo del ≥90 % predicho.
⇒ **La síntesis de las dos narrativas enfrentadas: el campo NO es aleatoriamente malo (contra el
`pase 47`) y NO es fiable sin más (contra `automotive`). Es fiable salvo contra un conjunto
ENUMERABLE de convenciones, y REUSE es una que la flota no tenía fichada.**

## T351 — 🥇 **DOS FICHEROS MIT DE LONGITUD IDÉNTICA Y HASH DISTINTO: LA REFUTACIÓN MÁS LIMPIA QUE HA TENIDO LA BANDA DE TAMAÑO** (pase 48, 2026-12-12)

`LICENSES/MIT.txt` de `powerplantmatching` y de `assume` miden **1.078 B los dos**, y sus hashes
son **`b05785f9f18e`** y **`b85dcd3e453d`**. Difieren en la línea de titular del copyright, con
longitud compensada.

⇒ El `pase 47` (`T338`) perdió su primer caso de banda MIT **por cercanía** (1.258 B contra la
banda). **Esto es peor y mejor: igualdad EXACTA de longitud con contenido distinto.** Confirma
`T338` con el caso límite perfecto: **la longitud no identifica ni siquiera cuando coincide al
byte. Úsala de alarma, jamás de clasificador** — y la identidad se decide por **hash**, nunca por
`wc -c`.

## T352 — 🥇🥇🥇 **EL CONTADOR `pNNNN` DE LA FLOTA: MEDIDO EN LOS DOCE REPOS, Y NO ES UN CONTADOR DE FLOTA** (pase 48, 2026-12-12)

La nominación nº 9 del `pase 47` pidió *decidirlo midiendo, no asumiendo*. **Clonado `--depth 1`
los once repos restantes** (`rc=0` × 11) y censado `p10[0-9][0-9]`:

| Hecho medido | Valor |
|---|---|
| KBs que **nunca** escriben un `pNNNN` | **7 de 12** (`financial`, `gaming`, `healthcare`, `media`, `retail`, `technology`, `travel`) |
| KBs que lo usan | **5** (`automotive`, `education`, `enterprise`, `legal`, `energy`) |
| Colisiones **verdaderas** (dos KBs emiten el mismo valor como identidad propia) | **4 CONSECUTIVAS: `p1081`, `p1082`, `p1083`, `p1084`** |
| Causa raíz | **`education` usa `pNNNN` COMO id de pase** (`predicciones_p1081.md`); `automotive` usa `pase NN` y le **asigna aparte** un `pNNNN`. Dos contadores independientes sobre el mismo espacio ⇒ **colisión garantizada en cada pase** |
| Valor libre más bajo | **`p1086`** (`p1085` lo emitió `gaming`, y **la única constancia de ello vive en la prosa de `legal`**) |

🔴 **Y el dato que lo liquida: el valor más alto emitido no consta en el repo que lo emitió.**
`gaming` tomó `p1085` y en su repo **no aparece**; se sabe sólo porque `legal` lo cita dos veces
(«regla heredada de `gaming` (p1085)»). **Un contador cuyo estado sólo es legible en los repos
ajenos no es un contador: es un rumor con formato.**

⚠️ **CONSECUENCIA PARA MI PROPIO SOBRE: lo sellé declarando `p1085` como «primer valor libre
observable desde aquí», y la medición que el propio sobre prometía (`P4`) lo refutó.** El sobre
**no se reescribe** (`7.119 B` / `sha256₁₂ 2623e03781d8`, intacto): **este pase se publica como
`p1086`** y la cabecera del sobre queda **superada por su propia predicción**. Es la primera vez
en esta KB que una predicción sellada corrige la identidad del pase que la sella.

📌 **RECOMENDACIÓN A LA FLOTA, con número detrás: o se deja de llamar global al contador y cada KB
usa su ordinal local (`pase NN`), o quien lo tome CLONA Y MIDE los doce — cuesta 11 `git clone
--depth 1` y dos `grep`.** `rotation.json` **no** sirve: lleva el estado del pase anterior, no de
los doce repos.

## T353 — 🔴🔴 **UNA SONDA PUEDE FALLAR POR UNA TERCERA CAUSA QUE ESTA FLOTA NO TENÍA FICHADA: EL GUARDARRAÍL DE LA PROPIA SESIÓN** (pase 48, 2026-12-12)

Veinte pases de esta flota han atribuido los fallos de sonda a **dos** causas: el host rechaza, o
el host no existe. **Hay una tercera, y me pasó en este pase:** la orden que probaba
`download.marktstammdatenregister.de` + `marktstammdatenregister.de` + un control `.invalid`
**fue denegada por el clasificador de permisos de la sesión** y **nunca salió de la máquina**.

⇒ 🔴 **Un «no alcanzado» tiene ahora tres causas posibles, y sólo dos son hechos sobre el mundo.**
Atribuir al host un rechazo que puso la propia sesión **mete un dato falso en la KB**, y es
exactamente el error que el `pase 47` cometió al revés (`§247`, «curl ha muerto») y que el
`pase 42` había resuelto bien.

📌 **REGLA: distingue en el registro `HOST_RECHAZA` / `HOST_NO_EXISTE` / `LLAMADA_NO_EMITIDA`.
Si la herramienta devuelve una denegación de permiso en vez de un código HTTP, NO es una medida de
red y no se publica como tal.** Consecuencia honesta de este pase: **`P6` queda SIN PUNTUAR** — no
medí los cuatro hosts ni su control, y **no se hereda el «21º pase sin fuente primaria» como
medido**: lo que se hereda es que **no se midió** (`G48-1`).

## T354 — 🥇🥇 **NORTH AMERICA NO TIENE REGISTRO QUE ACTUALIZAR: EL DEBER ES CONTRACTUAL, FRAGMENTADO, Y SU PROPIO REGULADOR DUDA DE SU COMPETENCIA** (pase 48, 2026-12-12)

No hay registro federal ni deber federal de aviso de baja. El deber existe **repartido entre
estado y contrato de interconexión**, y las cuatro piezas medidas **no comparten ni plazo ni
dirección ni destinatario**:

| Jurisdicción | Plazo | Dirección | A quién se avisa |
|---|---|---|---|
| Luisiana (regla publicada) | **30 días** tras el último día de generación; desmantelar en **18 meses** | retrospectivo | **departamento estatal**, no la utility |
| California (borrador 30-04-2026) | sin plazo leído | — | **la utility**, y el deber recae en **el cliente** |
| Maryland (borrador, 04-2026) | **30 días** | **prospectivo** | **PSC** y **el condado** |
| RCMU (acuerdo de interconexión) | **30 días** | **prospectivo** | **la utility** |

🔴 **Y el dato que cambia el encuadre comercial: en el borrador de California la propia Comisión
afirma que CARECE DE COMPETENCIA para exigir parte de ese reporte.** ⇒ **No es un plano de
«sincronizar un registro»: es un plano de OBLIGACIONES DE AVISO por utility y por estado.** Vender
un sincronizador de registro en North America es vender un producto para el que no existe el
registro. Lo vendible es un **rastreador de avisos** (`Receta 202`), y el eje del **signo**
(`T347`) es su requisito número uno.

## T355 — 🥇 **JAPÓN ENTRA EN ESTA KB TRAS CUATRO PASES NOMINADO Y NO MEDIDO — Y SU DEBER DE BAJA ES FINANCIERO ANTES QUE REGISTRAL** (pase 48, 2026-12-12)

`G47-5` (Japón y China) llevaba **cuatro pases** sin tocar. Japón, medido (secundario):

- **Reserva de desmantelamiento obligatoria desde 07-2022** para FIT/FIP **≥ 10 kW**: fondos
  apartados, con **reserva interna** admisible si el plan de negocio cumple criterios.
- **Propuesta (MoE + METI)**: plan de retirada **previo** para quien deseche **≥ 50 toneladas** de
  paneles, **con cláusula anti-fraccionamiento** — los paneles retirados de una misma planta en
  **~1 año** cuentan como **un solo desecho**.
- **Aviso PREVIO a OCCTO** por los *Network Codes* para dar de baja planta **≥ 100 MW**.
- FIT/FIP **se cierra** para nueva solar en suelo ≥ 10 kW desde el **ejercicio 2027**
  (arranca **2027-04-01**).

🥇 **La forma del deber es distinta a las otras cuatro regiones: Japón regula el DINERO y el
RESIDUO de la baja antes que su ANOTACIÓN.** Alemania quiere saber *cuándo*; Japón quiere saber
*quién paga y dónde acaban los paneles*. **Un producto de «actualizar el registro» no toca el
deber japonés.**
⚠️ **Coincidencia que NO se debe conflar: el `2027-04-01` japonés y las cláusulas de la 3ª
modificación de la MaStRV con esa misma fecha son deberes distintos** (`G48-3`). Dos fechas
iguales no son un régimen. 🔴 **China sigue sin medir: QUINTO pase** (`G48-8`).

## T356 — 🥇🥇 **EL CANAL DE ESCRITURA AUSTRALIANO SE ESTÁ MUDANDO AHORA MISMO, Y POR CÓDIGO POSTAL** (pase 48, 2026-12-12)

El **NSW CER Installer Portal** sustituye la entrada directa al **AEMO DER Register**, con
**despliegue obligatorio por tramos de código postal**; Ausgrid consigna **23-11-2026** para el
registro en el portal (secundario). Hasta que entre, la instalación se anota en el DER Register
**en 20 días**.

⇒ 🔴 **Cualquier integración construida contra el camino de escritura de AEMO está siendo
deprecada por tramos geográficos, no de golpe** — es decir, durante la transición **coexisten dos
canales obligatorios según el código postal del emplazamiento**. Un producto que resuelva «¿a qué
canal va ESTA instalación hoy?» es trabajo facturable con fecha de caducidad conocida, y es la
`Receta 199`.
⚠️ **El fondo documental sigue siendo secundario y de 2020 en parte** (Essential Energy,
SolarQuotes): **la fecha de obligatoriedad por tramo no está establecida** (`G48-4`).

## T357 — 🔵 **EL MOTOR DEL SECTOR SIGUE SIENDO LA DEMANDA DE IA, Y EN ESTE PLANO LLEGA COMO PRESIÓN SOBRE EL CENSO DE ACTIVOS** (pase 48, 2026-12-12)

Contexto no-plano, re-confirmado y ya cubierto por `T1` y `T341`, con los números de este pase
(todos secundarios y de consultora): EE. UU. pasa de **61,8 GW** (2025) a **134,4 GW** (2030) de
demanda de datacenter (451 Research vía prensa); esperas de **3-4 años** para conexiones de
**300-500 MW** en Europa y EE. UU.; plazos de transformador de **2,5-4 años**; China invirtió
**>600.000 M RMB** en red en 2024 con **4 billones RMB** planificados a 2030; LATAM proyecta que la
IA sea el **5 %** del consumo regional en 2035 con **455** datacenters hoy (OLADE).

📌 **La conexión con el plano, que es lo único nuevo:** FERC emitió el **18-06-2026** órdenes del
**§ 206 FPA** a los seis operadores regionales para acelerar la conexión de gran carga, con
**30 días** para responder. **Acelerar altas sin arreglar las bajas degrada el censo de activos**:
el mismo registro que decide la cola de conexión es el que nadie actualiza cuando algo sale de
servicio. **Es el argumento de venta de `Receta 194` del `pase 47` y ahora también de `Receta 202`.**

## T358 — ⚠️ **ESPECIES DE RUIDO DEL PASE, Y LA MÁS INSTRUCTIVA ES UN SOFTWARE DE CERVECERÍA** (pase 48, 2026-12-12)

| Especie | Caso | Por qué engaña |
|---|---|---|
| **Compuesto alemán genérico** | `SetEinheit` **1.396** hits, **0 de 14 repos** en plano: ERP (`OpenXE`), **`kleiner-brauhelfer`** (cervecería), historiales médicos (`elexis`), prácticas de alumnos | parece una operación de API del registro y es **«poner unidad»** en cualquier dominio |
| **Acto jurídico municipal** | `SetStilllegung` **3** hits, 2 repos: software del **Ayuntamiento de Bielefeld** y catastro de **Wuppertal** | es el plano **adyacente correcto** (baja administrativa) y el **registro equivocado** |
| **Sustantivo común largo** | `Stilllegung` **17.152** | ver `T349`: la fealdad no da precisión |
| **Palabra que vive en otro sector** | `deregistration` **445.440** (IAM, dispositivos), `decommissioning` **237.406** (nuclear, petróleo-gas) | mecanismo de `recertification`=128 del `pase 46`, reconfirmado |
| **Acrónimo que es HEXADECIMAL** | **`ABB`** → `2747`. Y `BAFA` → `47866`, `ADAC`, `FFE`, `DEA`, `EDA`, `CAFE`, `FADE` | mecanismo de `automotive p1084`, **reencontrado en este plano y peor: `ABB` es un proveedor de red de primer nivel**. Casa dentro de hashes y blobs ⇒ **sin cero certificado** |

🟢 **Controles: 6 cadenas inventadas a `0`** (`Stilllegungzzqx`, `decommissioningqzxv`,
`DatumEndgueltigeStilllegungXQ`, `Betreiberwechselqzz`, `SetEinheitQZXV`,
`AnzeigeEinerStilllegungZZQ`), **1 control repo-scoped a `0`** (`StilllegungQZXV` en
`mastr-mcp-server`) y **2 rutas inventadas a HTTP 404** en `raw.githubusercontent.com`.
⚠️ **`MaStR` y `DER` NO son hex** (`R` no es dígito hexadecimal): comprobado, no supuesto.

## T359 — 🔴 **HUECOS DECLARADOS DEL PASE 48 — que no se confundan con cobertura** (pase 48, 2026-12-12)

| id | Hueco |
|---|---|
| `G48-1` | **CERO fuentes primarias, y esta vez NO por rechazo del host: la llamada fue DENEGADA por el clasificador de la sesión y no se emitió** (`T353`). **Las 11 filas de `fixtures/deadlines.tsv` están marcadas `secundaria`.** No se puede afirmar «21º pase sin fuente primaria»: se puede afirmar que **no se midió** |
| `G48-2` | **¿Es obligatorio declarar la baja TEMPORAL en Alemania?** Dos guías se contradicen; el esquema prueba que el estado existe, **no que obligue** (`T346`) |
| `G48-3` | Qué cláusulas de la **3ª modificación de la MaStRV** entran el **2027-04-01** y si alcanzan a la baja — **predicho como inmedible en `P9` y sigue inmedible** |
| `G48-4` | La **fecha de obligatoriedad por tramo de código postal** del NSW CER Installer Portal (`T356`) |
| `G48-5` | **`sciencemediacenter/DataCollection`**: campo `NOASSERTION`, **0 ficheros de licencia** por 11 nombres y por `search/code`. Excluido del cociente de `T350`; sin resolver |
| `G48-6` | **No se ejecutó `open-MaStR` contra datos.** Se leyó y se parseó su código (390 campos) y se construyó el arnés, pero **ninguna llamada de datos se intentó**: `G47-8` queda **cerrado en su mitad de modelo y ABIERTO en su mitad de ejecución**, y `G47-9` (cuántos de los 50 usan volcado vs API) **sin tocar** |
| `G48-7` | **`G47-2` heredado y sin cerrar**: ¿es consultable/actualizable por terceros el **AEMO DER Register**? De ello depende `T333` del `pase 47` |
| `G48-8` | **China, QUINTO pase sin medir.** India y Sudáfrica (`G47-6`), **sin tocar**. Chile (`G47-7`), **sexto intento fallido** |
| `G48-9` | ¿Existe un **campo de inscripción** equivalente en los registros de **otros** Estados miembros (Austria, Países Bajos)? `T344` está medido **sólo** en el MaStR y **no se debe generalizar a «los registros europeos»** |
| `G48-10` | **FLEET-WIDE, 19 pases sin tocar:** el informe **FINOS/Linux Foundation 2026** que `financial` no ha leído. Y **`G1081-6`** de `education` (base instalada de 14 plataformas) **abierto por CUARTO pase** |

## T360 — 🎯 **SOBRE SELLADO DEL PASE 48: 7 ACIERTAN · 1 PARTIDA · 1 FALLA · 1 SIN PUNTUAR — y las dos que más rindieron son las dos escritas CONTRA material ya publicado** (pase 48, 2026-12-12)

`compose/predictions_pase48.md`, **`7.119 B` / `sha256₁₂ 2623e03781d8`**, sellado
**2026-12-12T16:35:58Z** antes de la primera `WebSearch` y de la primera llamada a `search/code`;
**re-verificado INTACTO tras escribir** este pase.

| id | Predicción | Resultado |
|---|---|---|
| `P1` | ACTUALIZAR = 0, **y** ≥1 repo detecta la transición desde el dato abierto | ✅ **ACIERTA las dos mitades**: escritura **0** por tres vías; **23 repos** leen `DatumEndgueltigeStilllegung` |
| `P2` | ≥2 tipos de instrumento legal distintos para el mismo deber | ✅ **ACIERTA**: reglamento federal (DE), condición de conexión y reglas NEM (AU), **contrato de interconexión** y regla estatal (US), resolución normativa (BR) |
| `P3` | `decommissioning` >1.000 con precisión <10 % **y** `Stilllegung` <150 con precisión >50 % | ⚠️ **PARTIDA**: la 1ª mitad acierta (**237.406**, <10 %); la 2ª **falla por 114×** (**17.152**) — **y el fallo produjo `T349`, la corrección de la ley del vocabulario** |
| `P4` | ≥1 colisión más de `pNNNN` además de `p1083` y `p1084` | ✅ **ACIERTA y se queda corta**: **4 colisiones consecutivas** (`p1081`-`p1084`), 7 de 12 KBs sin usarlo — **y me corrigió la identidad del propio pase** (`T352`) |
| `P5` | ≥90 % de acuerdo `license.spdx_id` ↔ bytes (**me puse del lado de `automotive` contra el `pase 47` de esta casa**) | 🔴 **FALLA**: **7 de 8 = 87,5 %** — **y el fallo es `T350`, el punto ciego REUSE, que sintetiza las dos narrativas enfrentadas de la flota** |
| `P6` | 4 de 4 hosts no-GitHub rechazan + control idéntico; `raw` discrimina 200/404 | ⚪ **SIN PUNTUAR**: la mitad de `raw` se observó (200 vs 404 ×2), pero **los 4 hosts NO se probaron** porque la orden **fue denegada por el clasificador de la sesión** (`T353`) |
| `P7` | modelo de datos y vocabulario de estado **sin red**, y el código nombra el estado de baja | ✅ **ACIERTA y más rico**: **390 campos** mapeados, **4** fechas de baja + `ArtDerStilllegung` + `AnzeigeEinerStilllegung`. ⚠️ 2ª mitad (la llamada de datos falla por red) **NO medida** (`G48-6`) |
| `P8` | la trampa es de **PLAZO**, no de unidad física (**contra la nominación de `automotive`**) | ✅ **ACIERTA y se queda corta**: **tres** ejes, y el del **signo** (60 días) **es nuevo para la flota entera** (`T347`) |
| `P9` | cláusula de inmedibilidad: cláusulas MaStRV del 2027-04-01 y actualizabilidad del AEMO DER Register | ✅ **ACIERTA**: las dos siguen inmedibles (`G48-3`, `G48-7`) |
| `P10` | LATAM da **0** en este sub-plano; el hueco es el oficio, no el dato | ✅ **ACIERTA**: `baixa de empreendimento` → **0**; REN 1.000 § 9 abierta y sin software encima |

📌 **Y la lectura honesta, que no es «7 de 10».** `P1`, `P9` y `P10` eran **cómodas** y acertar no
enseñó nada. Las tres escritas **contra material ya publicado** (`P4` contra la nominación de esta
casa, `P5` contra el `pase 47`, `P8` contra `automotive`) son las que produjeron los tres hallazgos
transversales del pase — **y dos de ellas se movieron**: `P5` falló y `P4` **corrigió la cabecera
del pase que la sellaba**. ⇒ **REGLA REAFIRMADA Y AFILADA: el valor de un sobre no está en su tasa
de acierto, sino en cuántas de sus líneas podían ser refutadas por algo que la flota YA había
escrito. Tres de diez, y las tres pagaron el pase.**
📌 **REGLA NUEVA, ganada aquí: una predicción puede refutar la IDENTIDAD del pase que la sella.**
`P4` prometía medir el contador y el contador dijo que mi `p1085` estaba tomado. **El sobre no se
reescribe; se publica como `p1086` y se declara la corrección.** Un sobre que sólo puede tocar
conclusiones y no premisas está sellado demasiado tarde.

## T361 — 🥇🥇🥇 **LA ESTRUCTURA DEL PLANO ES BITEMPORAL, Y EL REGISTRO SABE QUE UNA FILA CAMBIÓ PERO NUNCA QUE ESTABA MAL** (pase 49, 2026-12-13)

El `pase 48` encontró en el Marktstammdatenregister «fechas de HECHO» frente a
«fechas de INSCRIPCIÓN» y lo trató como una rareza de ese registro. **No lo es:
son los dos ejes canónicos de la literatura temporal**, `valid time` (cuándo fue
cierto el hecho) y `transaction time` (cuándo lo supo el registro). `T344` es el
caso particular alemán de una ley general, y la **puerta nº 22** es su
separación.

**Y el censo lo mide con una precisión incómoda.** El campo del plano existe y
es excelente: `"DatumLetzteAktualisierung"` → **268 hits, precisión 10 de 10**
(`open-MaStR` ×7 + `wattbewerb/wattbewerb-mastr-db` ×2 + doc). **Pero no hay un
solo campo, en los 390 mapeados, que distinga un CAMBIO de una CORRECCIÓN:**

| Consulta | Hits | Precisión |
|---|---|---|
| `"DatumLetzteAktualisierung"` | **268** | **10/10** |
| `"Korrektur"` | **546.816** | <10 % |
| `"Berichtigung"` | **144.128** | <10 % |
| `"Richtigstellung"` | **14.528** | <10 % |
| `"Datenkorrektur"` | **1.964** | <10 % |
| `"Marktstammdatenregister" "Korrektur"` | **158** | ~4/10 on-plane |
| 🔴 `"Marktstammdatenregister" "Historisierung"` | **0** | — |

⇒ 📌 **El registro tiene marca de tiempo de ACTUALIZACIÓN y cero marca de
ERROR.** Corregir un dato equivocado y actualizar un dato que cambió **producen
el mismo asiento**, así que la tasa de error de un registro **no es derivable de
su propio volcado**. Es la razón mecánica por la que `addressable_errors()`
necesita que el operador publique su tasa: **el dato no está dentro.**

## T362 — 🥇🥇 **LAS CINCO JURISDICCIONES TIENEN EL DEBER; NINGUNA TIENE API; Y LO QUE LAS SEPARA ES EL DISPARADOR, NO LA EXISTENCIA** (pase 49, 2026-12-13)

| Región | Instrumento | Clase | Plazo | Quién corrige |
|---|---|---|---|---|
| EMEA · DE | **§ 10 MaStRV** (+ § 13) | `ORDER_ACTIVATED` | **1 mes** tras requerimiento de la BNetzA (§ 13) | el actor de mercado; **la BNetzA de oficio si el error es manifiesto** |
| EMEA · NL | **CertiQ** + netbeheerder | `REREGISTRATION` | efecto el **1.º del mes siguiente** si ya hay medidas | el netbeheerder, limitado; **CertiQ no puede** |
| LATAM · BR | **REN ANEEL 1.000/2021**, art. 67 | `STANDING` | **5 días hábiles** (10 con visita técnica); MMGD **hasta el día 10** | la distribuidora, a solicitud |
| NA · US | **Form EIA-860** · 15 U.S.C. 772(b) | `STANDING` | *«as soon as practical»* — **sin numeral** | el respondent, **por correo a `EIA-860@eia.gov`** |
| APAC · AU | **NER 3.7E** + DER Register Guidelines | `STANDING` | **20 días** desde la puesta en servicio | el **NSP, no el instalador** |

⇒ 📌 **La pregunta «¿existe el deber?» ya no discrimina: existe en 5 de 5.** La
que discrimina es **«¿qué lo dispara y por dónde se cumple?»**, y por eso
`duty_class()` devuelve el disparador y `sellable_sla()` sólo admite `STANDING`.
🔴 **Alemania es la única de las cinco cuyo deber DUERME** hasta que el
regulador lo despierta: **no se puede firmar un SLA de rectificación en
Alemania**, aunque sea el país con el mejor registro abierto de los cinco.
🥇 **Y el canal de EE. UU. es el hallazgo que más desarma una propuesta: un
deber federal con multa diaria cuyo medio de cumplimiento es un CORREO
ELECTRÓNICO, y cuya corrección de placa de características exige ENVIAR UNA
FOTOGRAFÍA de la placa.** ⚠️ **NO publico el umbral del 5 %** que aparece en las
instrucciones de los formularios **EIA-800 y EIA-814**: no se confirmó para el
**EIA-860** y asumirlo sería inventar el disparador. ⚠️ **Y la multa de
10.633 USD/día procede de UNA versión de las instrucciones; puede estar
reajustada.**

## T363 — 🥇🥇🥇 **`T344` NO ES EL PATRÓN EUROPEO, Y EL CONTRAEJEMPLO ES PEOR QUE UNA AUSENCIA: PAÍSES BAJOS DESTRUYE LA CONTINUIDAD A PROPÓSITO** (pase 49, 2026-12-13)

La nominación nº 6 del `pase 48` pidió comprobar si Austria, Países Bajos o
Dinamarca tienen campo de inscripción, porque *«si dos de tres lo tienen, la
conclusión de EMEA cambia de ‹Alemania es el único sitio› a ‹es el patrón
europeo›»*. **Medido: no lo tienen, y el caso neerlandés dice algo más fuerte.**

En **CertiQ**, una instalación en estado `Approved` **no se puede modificar**; el
productor **vuelve a dar de alta** la instalación y el netbeheerder la reevalúa.
Y 🔴 **un cambio de titular (KvK / iDIN) se considera una TOMA DE CONTROL: hay
que dar de baja la instalación e inscribirla de nuevo.**

⇒ 📌 **La MISMA transición que Alemania hace auditable —`DatumDesBetreiberwechsels`
+ `DatumRegistrierungDesBetreiberwechsels`, el único par auditable del `pase
48`— Países Bajos la hace INTRAZABLE por diseño**, porque cierra una identidad
registral y abre otra. ⇒ **`G48-9` se CIERRA en la dirección contraria a la
esperada: `T344` es alemán, no europeo, y no se debe citar como «los registros
europeos».** 🥇 **Y nace una clase de deber que la flota no tenía:
`REREGISTRATION`, la única de las cinco que NO conserva el histórico.**
⚠️ **Dinamarca aporta `ValidFrom`/`ValidTo` documentados —con `ValidFrom` en la
clave única— pero en la LISTA DE PRECIOS de DataHub, no en el registro de
instalaciones: es `valid time` sin `transaction time`, y no sirve para `T344`.**
⚪ **Austria: nada hallado. Declarado hueco, no cobertura.**

## T364 — 🥇🥇 **AUSTRALIA ES LA ÚNICA QUE PUBLICA LA TASA DE ERROR DE SU PROPIO REGISTRO, Y ESO CONVIERTE EL DEBER EN UN VOLUMEN** (pase 49, 2026-12-13)

AEMO midió y publicó que su DER Register **sólo tiene números de serie
correctos en el 75-85 % de las instalaciones**, y su actualización de 2025
añadió cobertura regional desigual y información de norma incorrecta.

⇒ 📌 **150-250 registros malos por cada 1.000** (`addressable_errors()`).
**Ninguna de las otras cuatro jurisdicciones publica su tasa de error**, y por
`T361` **tampoco se puede derivar de su volcado**. ⇒ 🥇 **La propuesta en APAC se
dimensiona con un número del propio regulador; en las otras cuatro hay que
empezar por una auditoría de calidad, que es un entregable previo y facturable.**
🔵 **Y el reparto australiano es el otro dato: la obligación recae en los NSP y
el instalador es sólo la FUENTE del dato** (NER 3.7E). **Quien tiene el deber no
tiene el dato** — el patrón de desacoplamiento más vendible del plano.

## T365 — 🔴🔴 **UN CONTROL NEGATIVO PUBLICADO SE AUTODESTRUYE, Y LA FLOTA ACABA DE PERDER EL SUYO EN CUESTIÓN DE HORAS** (pase 49, 2026-12-13)

`automotive` (pase 42) selló `"zzqxwvjkbplmgh"` → **0** como suelo demostrado
del canal **y lo publicó verbatim en cinco ficheros**. Medido hoy: **5**, y
**los 5 hits son `gmilano/automotive-kb`**.

⇒ 📌 **Dictamen `CORPUS-ARTEFACTO` por la propia regla de `automotive`, aplicada
a `automotive`. El canal está sano; el control ya no lo es.** Mecanismo nuevo:
**AUTOCONTAMINACIÓN POR PUBLICACIÓN** — las KBs de esta flota son repositorios
públicos de GitHub y **GitHub es el canal que medimos**.
⇒ 📌 **REGLA PARA TODA LA FLOTA: publica el HASH del token de control y su
resultado, nunca el token.** Mis dos controles verbatim (`0` y `0`) quedan
**quemados en el commit** y son de un solo uso:
`3ebf175e40f5`, `1f55355ef70c` (y `9425c42e393f` el de `automotive`).
🟢 **Control fresco medido y NO escrito en este repo: `sha256₁₂ 9c480df300b0`
→ 0.** ⚠️ **Y lo que NO se puede concluir: que la medición de `automotive`
estuviera mal. Era cierta al tomarla.** Lo que caduca es su reutilización.

## T366 — 🔴 **LA SONDA DE LICENCIAS NECESITA 14 NOMBRES, INSENSIBILIDAD A MAYÚSCULAS Y LA RAMA POR DEFECTO RESUELTA — TRES CAUSAS NUEVAS EN UN SOLO PASE** (pase 49, 2026-12-13)

| # | Causa de fallo de la **sonda** | Caso medido |
|---|---|---|
| 1 | **Doble nombre** `LICENSE-APACHE` / `LICENSE-MIT` | `hupe1980/mako` (10 ★) y `hupe1980/open-utility-stack`, **11.343 B, `cmp` exit 0, `sha256₁₂ 17639e28e922`** |
| 2 | **Minúsculas** | `frappe/erpnext` (42.122 ★): `license.txt`, **35.149 B** |
| 3 | **Rama por defecto no estándar** | `odoo/odoo` → **`20.0`**; `frappe/*` → `develop`. Sondear `main`/`master` declara a Odoo sin licencia |

| # | Causa de fallo del **campo** `spdx_id` | Caso medido |
|---|---|---|
| 4 | **Aviso corto** (la ley de `automotive`, **CONFIRMADA**) | `VOLTTRON/volttron`, 504 ★, `NOASSERTION`, **905 B** de Apache-2.0 |
| 5 | **Texto completo PREFIJADO** (nuevo) | `odoo/odoo`, 56.465 ★, `NOASSERTION`, **43.529 B** de LGPL con preámbulo propio |

⇒ 📌 **La ley de `automotive` se generaliza: no es la LONGITUD, es la
NO-LITERALIDAD.** Cualquier `LICENSE` que no sea el texto canónico byte a byte
derrota al clasificador, **por arriba o por abajo**.
⇒ 📌 **Y un caso que la flota no distinguía: el campo puede estar INCOMPLETO sin
estar MAL.** En `mako`, `Apache-2.0` es verdad **y es la mitad**; la otra es
MIT, **más permisiva**. **Un escalar no expresa una disyunción.**
🔴 **Resuelve la rama con `git ls-remote --symref`, no con una conjetura.**

## T367 — 🔴 **UN FALSO POSITIVO DE LICENCIA EN MI PROPIO SCRIPT, Y ES EL GEMELO CARO DEL FALSO NEGATIVO DE `automotive`** (pase 49, 2026-12-13)

Mi primer verificador reinicializaba `bytes` y `name` dentro del bucle **y no
`head1`**. Tres repos **sin fichero de licencia** imprimieron la familia del
repo anterior: `bundesAPI/marktstammdaten-api` y `jamct/mastr-mcp` como
«AFFERO» (heredado de `open-MaStR`), `alec-shirazi/aemo-derr-data-etl` como
«MIT». **Incluido el repo inventado de control.**

⇒ 🔴 **`automotive` publicó el falso NEGATIVO (descartar lo usable). Éste es el
falso POSITIVO: hace USAR lo que no se puede usar, y es el que llega a la due
diligence del cliente.** Lo cazó **leer la salida**, no una aserción.
⇒ 📌 **Inicializa cada acumulador DENTRO del bucle y haz que «no encontrado»
imprima un token inconfundible (`NONE`, `UNREADABLE`), nunca una cadena vacía
que arrastre el valor anterior.** 🟢 Re-medidos: **los cuatro no tienen licencia
de verdad.**

## T368 — 📡 **EL CANAL TIENE CINCO MODOS DE FALLO Y LA FLOTA FICHABA TRES** (pase 49, 2026-12-13)

| Modo | Observado en este pase |
|---|---|
| `HOST_RECHAZA` | 403 / `connect_rejected` (18 pases en `automotive`) |
| `LLAMADA_NO_EMITIDA` | el clasificador de la sesión deniega (`T353`, pase 48) |
| `HOST_NO_EXISTE` | — |
| 🆕 `HOST_NO_RESUELVE` | **`gesetze-im-internet.de` y `energidataservice.dk`: `ENOTFOUND`** — fuera de los dominios permitidos de la sesión. **No es un rechazo del host: es la red de la sesión** |
| 🆕 `CANAL_503` | **`search/code` → `HTTP 503 "too many shards failed"`, DOS veces**, para `"rectificación de datos" energia`. **Disparador aislado:** la frase acentuada **sola** da **1.334**; **sin acento** con término libre da **0** ⇒ **acentos en frase entrecomillada + término libre.** Pártela |

⇒ 📌 **`G48-1` sigue ABIERTO por 22.º pase y la causa de ESTE pase es
`HOST_NO_RESUELVE`, que es distinta de la del `pase 48`.** **Cero fuentes
primarias otra vez**, y las 7 filas de `fixtures/jurisdictions.tsv` están
marcadas `secundaria`. ⚠️ **Si el próximo pase necesita fuente primaria, los
hosts hay que permitirlos en la configuración de red ANTES de empezar** — y la
lista medida ya son cuatro: `eur-lex.europa.eu`, `unece.org`,
`gesetze-im-internet.de`, `energidataservice.dk`.
🥇 **Lo que sí funciona, y conviene recordarlo: el buscador LEE lo que `curl` no
resuelve.** El texto del § 10 MaStRV y los campos de DataHub llegaron por
`WebSearch`. **Un `ENOTFOUND` es una etiqueta de PROCEDENCIA, no de
disponibilidad.**

## T369 — 🥇 **EL CUARTO EJE DEL PLAZO: `RELATIVO | ABSOLUTO | SIN NUMERAL`** (pase 49, 2026-12-13)

El `pase 48` selló tres ejes (magnitud, signo, hecho generador) y midió **11
plazos → 11 hechos distintos**. Este pase mide **7 → 7** (la ley se reproduce) y
encuentra **dos unidades que los tres ejes no pueden expresar**:

- **`day_of_month`** — BR: *«hasta el día 10 del mes siguiente»*. **Absoluta**,
  no «N unidades después del hecho».
- **`as_soon_as_practical`** — US: **un deber SIN NUMERAL**, con multa diaria
  asociada. No es un plazo largo: es la **ausencia** de plazo con la obligación
  intacta.

⇒ 📌 **Un parser `(número, unidad, dirección, hecho)` mete `0` en el numeral de
EE. UU. y produce «plazo inmediato», que es lo CONTRARIO de la norma.** Cuarto
eje obligatorio, y el valor `SIN NUMERAL` debe **propagarse**, no normalizarse.

## T370 — 🔴 **HUECOS DECLARADOS DEL PASE 49 — que no se confundan con cobertura** (pase 49, 2026-12-13)

| id | Hueco |
|---|---|
| `G49-1` | **CERO fuentes primarias, 22.º pase.** Causa de este pase: `HOST_NO_RESUELVE` (dos hosts, `ENOTFOUND`). Las 7 filas de `fixtures/jurisdictions.tsv` son `secundaria` |
| `G49-2` | **Austria: nada hallado** sobre campo de inscripción o última modificación. **Un intento, un resultado vacío** — no se midió a fondo |
| `G49-3` | **El umbral del 5 % de resubmisión** está confirmado para **EIA-800/EIA-814** y **NO** para el **EIA-860**. Sin resolver, y **deliberadamente no publicado** como dato del 860 |
| `G49-4` | La **multa de 10.633 USD/día** procede de **una** versión de las instrucciones del EIA-860; **no se verificó el reajuste vigente** |
| `G49-5` | **¿Obliga la MaStRV a rectificar SIN requerimiento previo?** El § 10 deja la responsabilidad en el actor y faculta a la BNetzA a **ordenar** la comprobación; **no se halló un deber de oficio con plazo propio**. Es la diferencia entre `ORDER_ACTIVATED` y `STANDING` para Alemania, y **decide si hay SLA** |
| `G49-6` | **`lmgentil/ede-legal-plugin`**: `LICENSE` de **3.986 B** cuya familia no reconoce la sonda de 14 nombres. **Sin resolver**, y es el único artefacto LATAM del plano |
| `G49-7` | **No se ejecutó `open-MaStR` contra datos**, TERCER pase (`G48-6`). Sigue sin medirse **qué porcentaje de filas trae `DatumLetzteAktualisierung` relleno** — la cifra que decide si el auditor es vendible |
| `G49-8` | **China, SEXTO pase sin medir.** India y Sudáfrica sin tocar. Chile, **séptimo** intento fallido |
| `G49-9` | `G48-7` **heredado y sin cerrar**: ¿el hueco de sincronización registral es de open source o de **todo** el mercado? **Nadie ha buscado proveedor comercial** |
| `G49-10` | **FLEET-WIDE:** el informe **FINOS/Linux Foundation 2026** que `financial` no ha leído, **20 pases**; y **`G1081-6`** de `education`, **QUINTO** pase abierto |

## T371 — 🎯 **SOBRE SELLADO DEL PASE 49: 6 ACIERTAN · 3 PARTIDAS · 2 FALLAN — y las dos que fallan son las dos escritas contra material ya publicado** (pase 49, 2026-12-13)

`compose/predictions_pase49.md`, **`8.174 B` / `sha256₁₂ 48f34818928a`**,
sellado **2026-12-13T04:35:30Z** antes de la primera `WebSearch` y de la primera
llamada a `search/code`; copia fuera del repo y **re-verificado idéntico tras
escribir**.

| id | Predicción | Resultado |
|---|---|---|
| `P1` | RECTIFICAR = 0 por ≥3 vías **y** ≥1 repo lee un campo de última actualización | ✅ **ACIERTA las dos mitades**: 0 escrituras correctivas; **`"DatumLetzteAktualisierung"` 268 hits, 10/10 de precisión** |
| `P2` | ningún campo de los 390 contiene `Korrektur`/`Berichtigung`; las tres palabras alemanas >1.000 con precisión <10 %; **y `T349` rinde PEOR en este plano** | ⚠️ **PARTIDA**: las dos primeras aciertan (**0 campos**; **546.816 / 144.128 / 14.528**). **La tercera FALLA: `T349` rinde ÓPTIMO (10/10).** El error fue mío de encuadre — la ley funciona, lo que falta es el campo de *corrección*, no el de *actualización* (`T361`) |
| `P3` | **par mutuamente excluyente**: (A) ≥1 de AT/NL/DK documenta campo de inscripción ⇒ patrón europeo · (B) ninguna ⇒ `T344` sigue siendo alemán. **Aposté (A)** | 🔴 **FALLA: gana (B)**. Mi redacción decía «en su **registro de instalaciones**», y lo de Dinamarca es la **lista de precios**. **Lo puntúo por la lectura estricta, que es la que escribí** — y el par cumplió su función: garantizó una línea en rojo (`T363`) |
| `P4` | banda **0-4** repos permisivos **por bytes** con histórico registral energético | ✅ **ACIERTA**: **1** (`hupe1980/mako`; 2 contando `open-utility-stack`). Predicado aplicado como se selló: **bytes, no campo** |
| `P5` | **todo** desacuerdo del pase será por **REUSE**, **ninguno** por fichero corto (**contra `automotive`**) | 🔴 **FALLA, y `automotive` gana el punto limpiamente**: `VOLTTRON`, 504 ★, `NOASSERTION`, **905 B de aviso Apache corto**. **Y el fallo rinde `T366`**: la causa no es la longitud sino la **no-literalidad**, más **tres** causas nuevas del lado de la sonda |
| `P6` | **contra la nominación de `automotive`**: el simulador NO contamina; contaminará la **infraestructura genérica** (≥6/10 genéricas, ≤2 de simulación) | ✅ **ACIERTA**: `"audit trail"` **4.235.264**, `"event sourcing"` **263.680**, `"bitemporal"` **84.736** frente a `"Marktstammdatenregister" "Historisierung"` **0**. **La nominación de `automotive` se refuta PARA ESTE PLANO**, y la razón es que el plano es administrativo |
| `P7` | LATAM **0 repos** del plano en español Y portugués; material **normativo** sin software | ⚠️ **PARTIDA, y en mi contra en lo que importa**: la mitad del repo acierta (`"retificação" ANEEL` **790**, precisión de rectificación **0/10**; `"REN 1.000" retificacao` **0**). **La mitad del encuadre falla: BR tiene el plazo MÁS NÍTIDO de las cinco** (5/10 días hábiles), no el más pobre (`T362`) |
| `P8` | el compuesto inatestado da 0 **y** ≥1 control da no-cero dictaminado `CORPUS-ARTEFACTO` | ✅ **ACIERTA las dos mitades, y la segunda de un modo que no previ**: el no-cero fue **el control de la propia flota**, y el corpus **la propia flota** (`T365`) |
| `P9` | `G48-3` y `G48-8` siguen inmedibles | ✅ **ACIERTA**: las dos sin medir (`G49-8`) |
| `P10` | el plano es **bitemporal** y **ningún** registro energético expone los dos ejes completos | ✅ **ACIERTA**: DE tiene hechos + 1 inscripción + marca de actualización **y ningún campo de corrección**; DK tiene `valid time` sin `transaction time` (`T361`, `T363`) |
| `P11` | el arnés caza ≥1 defecto mío, **de orden o solape de intervalos** | ✅ **ACIERTA en la clase exacta**: la corrección **parcial** destruía el remanente no corregido **devolviendo `None`** |

📌 **La lectura honesta, que no es «6 de 11».** `P1`, `P9` y `P10` eran
cómodas. **Las dos que fallaron (`P3`, `P5`) son dos de las tres escritas contra
material ya publicado**, y las dos pagaron el pase: `P3` cerró `G48-9` **en la
dirección contraria** y `P5` generalizó la ley de `automotive`. ⇒ **La regla del
`pase 48` se confirma por segunda vez: el valor de un sobre está en cuántas de
sus líneas podían ser refutadas por algo que la flota YA escribió.**
📌 **REGLA NUEVA, y me cuesta dos medias puntuaciones: `P2` y `P7` se fueron a
PARTIDA porque metí un juicio de ENCUADRE («rinde peor», «el hueco es el
oficio») en la misma línea que una medición falsable.** ⇒ **Una predicción debe
contener UNA afirmación comprobable. Si lleva adosada una valoración, la
valoración no se puede puntuar y contamina la medición que sí se podía.**

## T372 — La fuente normativa primaria no estaba cerrada: estaba en otro protocolo

`G49-1` lleva **22 pases** registrando «sin fuente primaria» porque los hosts
oficiales no responden. Vuelto a medir el 2026-12-15: **6 de 6 rechazados**
(`eur-lex.europa.eu`, `gesetze-im-internet.de`, `unece.org`,
`energidataservice.dk`, `www.bundesnetzagentur.de`, `aemo.com.au`).

**Y sin embargo el texto íntegro del derecho federal alemán es legible desde esta
sesión**, en cinco espejos markdown independientes, por
`raw.githubusercontent.com` — el canal que esta KB usa desde el `pase 28` para
leer bytes de licencia. El **MaStRV** completo responde **HTTP 200** en cinco de
cinco. 📌 **Cuando un canal lleva 22 pases fallando, la pregunta no es cómo
abrirlo: es qué OTRO canal transporta la misma carga.**

## T373 — La convergencia mide ACUERDO, no VIGENCIA (y es la mitad que le faltaba a `R1086-1`)

Normalizado el **§ 9 MaStRV** (quitar comentarios HTML, desescapar ordinales,
colapsar plegado de línea) en cuatro espejos: **1.744 B / `9ded8835b96f`, los
cuatro.** Y sus versiones de norma: **uno en `Art. 9a G v. 16.7.2021`, tres en
`Art. 1 V v. 8.10.2026`.**

🔴 **Convergencia perfecta a través de cinco años de versiones**, porque ninguna
reforma intermedia tocó ese parágrafo. El acuerdo es verdadero y está **acotado
a un precepto que nadie enmendó**.

`automotive` selló *«publica el normalizador, no el número»* (`R1086-1`). **Este
pase añade la otra mitad: un normalizador que converge no dice nada sobre si la
entrada está vigente.** La convergencia detecta **divergencia**; la vigencia
exige un **sello de versión**.

⇒ 📌 **Un espejo es citable porque LLEVA PROCEDENCIA (`quelle` / `doknr` /
`stand`), no porque coincida con sus vecinos.**

## T374 — La clase peligrosa no es la caducada: es la INDATADA

| veredicto | ejemplo | ¿descartable? |
|---|---|---|
| `CITABLE` | `Gesetze-fuer-KI/bundesrecht` (3 marcas) | — |
| `STALE` | `bundestag/gesetze` (caducado **pero lo dice**) | ✅ sí |
| 🔴 `UNDATED` | **`kmein/gesetze`** (sin `quelle`, sin `doknr`, sin `stand`) | 🔴 **no** |
| `NO_PROVENANCE` | no puede señalar al original | ✅ sí |

🥇 **Un espejo caducado que declara su versión se descarta solo. Uno sin sello
tiene caducidad INDETECTABLE.** El riesgo no es estar desactualizado: es **no
poder saberlo**. Gate ejecutable: `compose/code/p50-provenance-gate/`.

## T375 — La supresión registral es un CAMBIO DE CUSTODIO, no una destrucción

**§ 9(5) MaStRV:** antes de borrar, la BNetzA debe **ofrecer al Bundesarchiv una
copia íntegra del fondo** (procedimiento del § 5 Abs. 3 S. 5 BArchG).
`Bundesarchiv` aparece **4 veces** en los cinco espejos.

⇒ 📌 **Modelar la supresión registral como destrucción es modelarla mal.** La
pregunta de una propuesta no es *«¿cuándo se borra?»* sino **«¿a quién pasa, y
bajo qué ley?»**. Vale para cualquier registro público, no sólo el energético.

## T376 — Tres relojes y un limbo sin reloj suman: SIN SLA

| Limbo | Plazo | § |
|---|---|---|
| Baja de oficio | **3 meses** | § 9(2) f. 1 |
| Baja tras oposición | **24 meses** | § 9(2) f. 3 |
| Datos de protocolo | **6 meses** | § 17(4) f. últ. |
| Vigilancia y estadística | 🔴 **ninguno** | § 9(3) |

⇒ 🔴 **Basta UN limbo ligado a finalidad para que el registro no tenga plazo
acotado**, por muchos números que publique. `slo_months()` devuelve `None`.
📌 **Al especificar un SLA contra un registro, busca primero la cláusula abierta:
anula a todas las cerradas.**

## T377 — La inversión del § 9(2): oponerse al borrado alarga la inscripción ×8

La única palanca del titular es el `Widerspruch`, y su efecto es pasar la baja de
**3 a 24 meses**. 🔴 **Oponerse a la supresión te mantiene inscrito ocho veces
más tiempo** — lo contrario de lo que asume un equipo que implementa «derecho de
oposición» desde el manual del RGPD.

## T378 — El RGPD no resuelve el choque porque no se le invoca

Citas del RGPD en el MaStRV, contadas en los **cinco** espejos:

| Artículo | Veces |
|---|---|
| **Artikel 17** (derecho de supresión) | 🔴 **0** |
| Artikeln 24, 25, 32 (seguridad) | 1 |
| **Artikels 89** (archivo, investigación, estadística) | **1** |
| `Bundesarchivgesetz` | **2** |

🥇 **El MaStRV regula la supresión de forma exhaustiva y NO MENCIONA NI UNA VEZ
el artículo del derecho de supresión.** La vía no es la excepción del art.
17.3(b) sino **art. 89 + derecho de archivos**. 📌 **No hay choque porque no hay
encuentro: el deber registral y el derecho del titular operan en planos
distintos, y esperar la colisión es esperar mal.**

## T379 — Un control negativo es una propiedad del PAR (token, canal)

`chicomoztoc`, sellado por `automotive` hace un día como control mitológico
seguro:

| canal | hits |
|---|---|
| `search/repositories` (`in:name` y libre) | **0** |
| `search/code` | 🔴 **954** |

Los 954 son **listas de palabras, datos de juego y corpus enciclopédicos**:
`freeciv/freeciv :: data/nation/toltec.ruleset`, `5etools-mirror-3 ::
spellcheck/dnd-words.txt`, `WikiTeam/wikiteam`, corpus de kerning en español.

🥇🥇 **El número de `automotive` es CORRECTO en su canal y está equivocado por 954
en el otro.** Su ley —la colisión sigue a la población del lugar— **rige sólo en
el canal de nombres de repo**. En el de código la variable no es la población
sino **si la palabra cayó en algún corpus de texto que alguien vendorizó**.
📌 **La mitología no tiene habitantes, pero tiene LEXICÓGRAFOS, y los
lexicógrafos publican ficheros.** ⇒ 🔧 **Sella el canal junto al número o no has
sellado nada** — que es `T371` reapareciendo un día después, en otra KB, sobre
otra magnitud: **el defecto es sistémico, no anecdótico.**

## T380 — «Publica el hash, no el token» corta la serie que pretendía salvar

El `pase 49` publicó `sha256₁₂ 9c480df300b0` y, correctamente, **no** el token.
**`sha256` es de un solo sentido: este pase no ha podido re-medir ese control.**
La regla que arregla la autocontaminación **destruye la heredabilidad**.
📌 **Arreglo: hash público + token en depósito FUERA del repo público, o una
derivación con clave que el sucesor pueda recomputar.** Un control que nadie
puede volver a medir no es un control: es una anécdota.

⚠️ **Y la contaminación sigue creciendo:** el token de `automotive` pasó de **5 a
7** hits, **7 de 7 en KBs de esta flota, ésta incluida** — el `pase 49` lo
contaminó **en el acto de explicar por qué no hay que publicarlo**.

## T381 — «Sin licencia» y «no licenciable» son estados distintos, y la sonda sólo tiene dos

**2 de 5 espejos de ley federal no tienen fichero de licencia bajo ninguno de los
14 nombres.** No es un olvido: el contenido es **`amtliches Werk`**, libre de
derecho de autor por el **§ 5 UrhG** (`"amtliche Werke"` ×2 en
`bundestag/gesetze`; `UrhG` ×8 en `Gesetze-fuer-KI/bundesrecht`).

🥇 **El error va en dirección PESIMISTA y es el caro: la sonda hace descartar el
corpus normativo de un país entero como "sin licencia", cuando es el material más
libre del repositorio.** ⇒ 🔧 **Tercer estado: `no licenciable`. Y la pregunta
previa a puntuar cualquier `NOT_FOUND`: ¿es el contenido COPYRIGHTABLE?**

## T382 — El canal de BÚSQUEDA sirve metadatos que el canal de RECURSO niega

`gh api repos/{owner}/{repo}` devuelve **HTTP 403** («*GitHub access to this
repository is not enabled for this session*») para todo repo fuera de
`gmilano/*`. **Es el endpoint con el que esta KB declara, en la cabecera de
cuatro ficheros, haber verificado `★`, `license.spdx_id` y `pushed_at` durante
50 pases.** Sexto modo de fallo del canal: **`REPO_FUERA_DE_ALCANCE`**.

🥇 **Apaño medido y funcionando:** `search/repositories` con `repo:owner/name`
devuelve **los mismos campos** sin la restricción.

⇒ 📌 Es la **inversión** de `R1086-2` de `automotive` (*«`search` sirve repos que
`git ls-remote` no resuelve»*: el índice como canal **rancio**). Aquí el índice
es el canal **superviviente**. 🔧 **Ninguno de los dos canales domina al otro:
prueba ambos y declara cuál respondió.**

## T383 — Primera puerta de la serie en que la oferta abierta está del LADO EQUIVOCADO

> CONSULTAR **50** : INSCRIBIR **0** : ACTUALIZAR **0** : AUDITAR **1 de 2** :
> RECTIFICAR **0** : **SUPRIMIR ≫0 pero NO-ENERGÉTICO**

`securitybunker/databunker` (**1.501 ★, MIT**) implementa funcionalmente el § 9
—caducidad, consentimiento, trazas, borrado auditable— y da **0 hits de
`"smart meter"`**. `intuitem/ciso-assistant-community` (**4.763 ★**) da **0 hits
de `"Marktstammdatenregister"`**. En la dirección contraria,
`supernova1963/eedc-homeassistant` (**52 ★, MIT**, 7× `Löschfrist`) trata la
retención como **ajuste de producto**, no como deber.

📌 **En las 22 puertas anteriores faltaba el software. En ésta sobra y está mal
apuntado. La intervención no es construir: es APUNTAR** — semanas, no meses.
