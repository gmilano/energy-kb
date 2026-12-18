---
industry: energy
region: Global
updated: 2026-12-18
---

# 🗺️ Mapa de mercado — Energy

> Key players, market map y oportunidades **por región**.
> Investigado 2026-11-20. Las cifras de mercado provienen de consultoras y prensa sectorial:
> se citan con su fuente porque **no concuerdan entre sí** (ver advertencia abajo).

## 🗂️ Qué cambió el 2026-12-18 — pase 52 (el plano del **deber de ATENDER LA RECLAMACIÓN y de ofrecer vía EXTRAJUDICIAL**: la **puerta nº 25**, la primera de la serie en que el obligado tiene que **CONTESTARLE A UNA PERSONA** — y la primera en que lo que decide el producto no es el plazo sino **A QUIÉN se le debe la respuesta**)

> **Identidad: `pase 52`, ordinal LOCAL**, leído de `git log -1` de este KB
> (HEAD `82c12bf`, `pase 51`, 2026-12-17). Directorio ejecutable:
> `compose/code/p52-complaint-clock/` — **`PASS=51 FAIL=0`**.
> **Sobre sellado antes de la primera búsqueda:** `compose/predictions_pase52.md`,
> **8.514 B**, `sha256₁₂ 256ac615110d`.

**El hallazgo, en una frase.** El `pase 51` preguntó *«¿era buena la medida, y
quién puede comprobarlo?»*. Éste pregunta lo siguiente —**«¿y si el cliente dice
que no lo es?»**— y la respuesta es que **el deber existe en las cuatro regiones,
lo soporta una ORGANIZACIÓN en las seis jurisdicciones medidas, y aun así la
oferta abierta del sector es CERO en todas; porque en Norteamérica la respuesta
no se le debe al cliente sino AL REGULADOR, y un acreedor que no es el cliente no
genera producto.**

🔴 **Deslinde obligatorio, para que la KB no cuente dos veces.** Esto **no** es
el plano de ACCESO A DATOS (`Receta 130`, rol `Permission Administrator`,
Regl. (UE) 2023/1162), que pregunta *quién puede OBTENER la lectura*.
Virginidad medida **antes** de sellar: `complaint` **0**, `dispute` **0**,
`ombudsman` **0**, `Beschwerde` **0**, `CGRF` **0**, `grievance` **0**,
`redressal` **0**, `ouvidoria` **0**, `111a` **0**, `Streitbeilegung` **0**,
`helpdesk` **0**, contra controles positivos `OCMF` **128**, `MaStR` **199**,
`EnWG` **3**, `REN 1.000` **8**, `Green Button` **25**.

### 🥇🥇🥇 El eje que faltaba en 25 puertas: el DESTINATARIO del plazo

| Región | Reloj | **Acreedor de la respuesta** | Entregable que eso implica |
|---|---|---|---|
| EMEA (DE) | 4 semanas *ab Zugang* | **el consumidor** | expediente con acuse + validador de negativa motivada |
| EMEA (UK) | 8 semanas | **el consumidor** | ídem + carta de respuesta final |
| **NA** (TN/TX/OR/UT) | 10–30 días | 🔴 **LA COMISIÓN** | **informe de cumplimiento + export** |
| APAC (IN) | 30 / 45 días | **el consumidor** | portal + app + seguimiento (**exigidos por el borrador**) |
| LATAM (BR) | **5 días hábiles** | **el consumidor** | expediente con protocolo y escalado a ouvidoria |

🥇 **Un mismo deber, dos destinatarios, dos productos que no se sustituyen.** Un
estudio que venda «gestión de reclamaciones» sin preguntar el destinatario vende
la mitad equivocada la mitad de las veces. Ejecutable en
`addressee_decides_deliverable()`, con control negativo que verifica que **NA
entero cae del mismo lado**.

📌 **Y corrige la deuda nº 1 que `automotive` p1091 dejó a `energy`** —*un deber
sobre una ORGANIZACIÓN es mercado de software; sobre un DISPOSITIVO, mercado de
documentación*—: aquí las seis jurisdicciones obligan a una organización y la
oferta sigue siendo cero. ⇒ **La pregunta no termina en «¿a quién obliga?»:
sigue en «¿ANTE QUIÉN responde?».**

### 🥇🥇 El vencimiento como LLAVE, no como multa

En **DE** (§ 111b: la solicitud *«ist erst zulässig»* cuando el § 111a ha
fallado), en **IN** (45 días sin decidir habilitan al Ombudsman) y en **BR** (la
ouvidoria que no responde en plazo abre la agencia estatal o la ANEEL),
**el plazo que vence ABRE la instancia siguiente**. En **NA**, el silencio no
abre nada.

🥇 **En los seis helpdesks abiertos del mundo, un SLA vencido PINTA EL TICKET DE
ROJO.** 📌 **La diferencia entre un indicador y una consecuencia jurídica es el
vertical entero que falta** — y es, por fin, un hueco de producto con una sola
frase de especificación.

### 🥇🥇 El hallazgo de licencia: la unidad no es el repo, es el DIRECTORIO

`chatwoot/chatwoot` (**41.627 ★**, rama 🔴 `develop`, API **`NOASSERTION`**)
concede **MIT Expat** en `LICENSE` (1.581 B, `602d38a80831`) con un preámbulo que
**excluye `enterprise/` y delega su licencia a `enterprise/LICENSE`** — 2.207 B
(`4c7b8e19559f`) de licencia **propietaria por asientos**. Dos licencias
incompatibles **en el mismo commit**, separadas por un nombre de directorio.
`Peppermint-Lab/peppermint` hace lo mismo **circularmente**: delega el repo
entero a un fichero que concede AGPLv3, y ese fichero **es él mismo**.

⇒ 🥇🥇🥇 **El `pase 51` fijó que un veredicto de licencia es propiedad del PAR
(repo, uso pretendido). Se quedó corto por un eje: es propiedad del PAR (RUTA,
uso).** ⇒ **Causa nº 7 de la sonda, `GRANT_BY_DELEGATION`**, con el criterio de
recuento publicado por adelantado para **no** inflarla a dos (`T392`).

### 🔴 Y la norma que esta KB cita 8 veces fue modificada hace siete semanas

Un catálogo comercial presenta la **REN ANEEL nº 1.000/2021** como *«revogado
pela REN nº 1.174 de 27/10/2026»*; comprobado en segunda búsqueda, **la 1.174 no
derogó en bloque: redactó de nuevo párrafos y derogó pasajes concretos.**
⇒ **La etiqueta «revogado por» es un ESCALAR sobre una derogación PARCIAL** —
tercera aparición del mismo defecto de tipo en tres dominios (licencia, vigencia,
alcance). 🔴 **Y muerde dentro de casa: `REN 1.000` aparece 8 veces en este KB y
ningún pase intermedio lo detectó** (`G52-9`). **Es la deuda nº 2 de `automotive`
disparando sobre datos ya publicados, no sobre los nuevos.**

### Huecos de este pase, numerados

`G52-1` versión del EnWG **no establecida** (espejo de clase INDATADA; contenido
corroborado, vigencia no) · `G52-2` reforma británica **en conflicto a cuatro
bandas**, publicada sin resolver · `G52-3` la regla PUCT de Texas de oct-2026,
**sin confirmar contra fuente oficial** · `G52-4` Canadá y 46 estados **sin
medir** · `G52-5` India, **dos borradores y dos fechas de efecto**, publicadas
las dos · `G52-6` licencias de `osTicket`, `OmbudsmanCloudCare`, `evandrojr` e
`interlegis` **no leídas por bytes** · `G52-7` **China, SÉPTIMO pase sin
establecer**; Corea y Japón sin medir · `G52-8` `intel/trends.md` tiene **376
encabezados y 367 identificadores distintos** (9 repetidos), y las nominaciones
viven **dentro del bloque `### LATAM`**: ambos medidos, publicados y **no
arreglados al vuelo** · `G52-9` REN 1.000/1.174, arriba · `G52-10` México, Chile,
Colombia y Argentina **sin medir en este plano**.

⚠️ **`G52-11`, y es de la flota:** el puntero de `rotation.json` se adelantó y se
verificó **antes** de la primera búsqueda (deuda 12), pero **en la rama de
desarrollo designada de esta sesión, no en `origin/main`**, que sigue en
`next = 10`. **Esta sesión no tiene permiso de empuje a `main`.** El `pase 48` de
`automotive` declaró verificación *«en `origin/main`»*; **las dos cosas no son
equivalentes y no deben leerse como el mismo control.**

## 🗂️ Qué cambió el 2026-12-17 — pase 51 (el plano del **deber de PROBAR QUE LA MEDIDA ES LEGALMENTE VÁLIDA**: la **puerta nº 24**, la primera que **no se cierra sobre un recurso ni un permiso sino sobre QUIÉN PUEDE ADAPTAR EL CRITERIO**)

> **Identidad: `pase 51`, ordinal LOCAL**, leído de `git log -1` de este KB
> (HEAD `17f3731`, `pase 50`, 2026-12-15). Directorio ejecutable:
> `compose/code/p51-metrology-gate/` — `PASS=32 FAIL=0`.

**El hallazgo, en una frase.** El `pase 50` preguntó *«¿cuánto hay que guardarlo
y cuándo hay que borrarlo?»*. Éste pregunta lo ANTERIOR en la cadena —**«¿era
buena la medida, y quién puede comprobarlo?»**— y la respuesta es que
**la capa permisiva es el PARSER y la restringida es el JUICIO: se puede leer la
lectura firmada con total libertad y NO se puede construir con libertad la cosa
que dictamina sobre ella.**

🔴 **Deslinde obligatorio con el `pase 39`, para que la KB no cuente dos veces.**
El `pase 39` midió la **norma de exactitud** norteamericana (`ANSI C12.1`,
`C12.46`, OIML R 46): *¿mide bien el aparato?*. Esta puerta mide la pregunta
siguiente: *¿puede la contraparte comprobarlo por su cuenta?*. **Planos
distintos, y el `pase 39` se cita y se extiende, no se repite.**

### 🥇🥇🥇 La puerta: hay concesión, es válida, y prohíbe la obra derivada

La especificación **OCMF** —el formato de toda lectura firmada legalmente válida
en Alemania— está bajo **CC BY-ND 4.0**, y la licencia **vive dentro de
`OCMF-en.md`**, no en un fichero de licencia (10 rutas probadas, 10 × 404;
`README` de 674 B sin una palabra de licencia). Mientras tanto el **verificador**
que la ley reconoce, `SAFE-eV/transparenzsoftware`, **sí concede Apache-2.0** —
en 673 B que **citan** la licencia en vez de contenerla, y por eso la API dice
`NOASSERTION`.

⇒ **La misma asociación publica el formato y el verificador, y la sonda de esta
casa se equivoca con los dos, en sentidos contrarios, el mismo día.**
(`P2` refutada: predije partes distintas.)

⚖️ **Sin exagerarlo:** ND restringe **publicar una versión modificada del
documento**; **no impide implementar el formato**, y por eso existen seis parsers
permisivos legítimos. 🔴 **Punto de REVISIÓN LEGAL (`G51-1`), NO acusación de
infracción.**

### 🥇🥇 El deber, leído en TEXTO PRIMARIO, y aparece un cuarto reloj

**MessEG** (122.080 B) y **MessEV** (227.025 B) leídos íntegros por los espejos
markdown que abrió el `pase 50` — y **con procedencia**: `stand`, `quelle`,
`doknr`, `ausfertigung` presentes (el espejo pasa su propio test de «indatada»).

| Pieza | Valor | Fuente |
|---|---|---|
| Eichfrist, contador de **punto de recarga** | **8 años** | Anlage 7 MessEV, Nr. **6.7** |
| Eichfrist, contador electrónico | **8 años** | Anlage 7, Nr. 6.3 |
| Eichfrist, contador de inducción | **16 años** | Anlage 7, Nr. 6.1 |
| Eichfrist, transformador de medida | 🔴 **nicht befristet** (sin plazo) | Anlage 7, Nr. 6.6 |
| Eichfrist por defecto | 2 años | § 34(1) MessEV |
| Registros de intervención | **3 meses tras expirar la Eichfrist, längstens 5 años** | § 31(2) Nr. 4 MessEG |

🥇 **El cuarto reloj no es absoluto: es RELATIVO A UN EVENTO.** Los tres del
`pase 50` eran plazos fijos (3, 24, 6 meses). Éste vence *«tres meses después de
que expire la Eichfrist»*, y **la Eichfrist la fija una tabla de OTRO
instrumento**.

🔴 **Y del cruce sale la aritmética del plano:** el tope de **5 años** del MessEG
contra una Eichfrist de **8 años** (Nr. 6.7) ⇒ **el tope vence 3 años ANTES que
el plazo que documenta**; con la de 16 años (Nr. 6.1), **11 años antes**.
`retention_binds_before_expiry()` lo fija en el arnés, **y fija también el caso
en que NO muerde** (Nr. 6.4, 4 años) para que el modelo no sea un «sí» constante.
⚠️ **Lectura literal del texto leído, no dictamen: `G51-2`.**

### 🥇🥇 El deber que es, literalmente, un problema de estadística

**§ 35 MessEV**: la autoridad **prolonga la Eichfrist de un LOTE** de contadores
de electricidad, gas, agua o calor *«nach anerkannten statistischen
Grundsätzen»*, determinando **tamaño de muestra y selección aleatoria**.
📌 **Es el primer deber de 24 puertas que el propio texto plantea como un
cálculo que el obligado tiene que resolver** — formación del lote,
dimensionado, muestreo, decisión y expediente. **`Receta 215`.**

### Predicciones: lo que salió mal, que es lo que vale

Sobre sellado **antes de la primera búsqueda**, 6.472 B,
`sha256 84e052aff58a6211208b2bb39a5fdbd8e0707b45f546a10e64670718fe62d474`:
`compose/predictions_pase51.md`. **Marcador: 3 confirmadas / 2 divididas /
2 refutadas / 1 confirmada-con-mecanismo-refutado.**

- 🔴 **`P2` REFUTADA.** Predije que el formato y el verificador los publicaban
  partes distintas. **Los publica `SAFE-eV` los dos.** Los **autores** del
  formato son los fabricantes (ABL, KEBA, has.to.be, Allego, chargebyte, LEM,
  DZG); la asociación es el editor de ambos.
- 🔴 **`P3` CONFIRMADA EN EL SUJETO Y REFUTADA EN EL TOKEN.** Sellé «capa
  agéntica de metrología legal = 0». La **eléctrica** es cero verdadero
  (`eichrecht agent LLM` → 0, `MetrologyAgent` → 0). Pero `"legal metrology"`
  devuelve **6 repos**, y son del **deber indio de productos envasados**.
  ⇒ `T385`.
- 🔴 **`P4` CONFIRMADA EN LA LETRA, REFUTADA EN EL MECANISMO — y es el mejor
  resultado del sobre.** Aposté a que el **fragmento de símbolo** rompería el
  cero del `pase 26`. Lo rompió **la frase entrecomillada**: `"outage
  management" agent` → **3 repos agénticos** que las cinco consultas de aquel
  pase no alcanzaron; el eje de símbolo devolvió ruido (`SAIDI` → 1.154) y un
  repo no agéntico. ⇒ **`T384`: `N404` de `automotive` se lee como una
  jerarquía y es una INDEPENDENCIA.**
- 🟡 **`P5` DIVIDIDA, exactamente donde el sobre dijo que se rompería.**
  Cleanest: **`eichrecht` 10/10** 🟢. Dirtiest: predije `pv` y **fue `grid`,
  `power` y `red`, los tres 0/10**, con `pv` en 1/10 🔴. ⇒ `T386`.
- 🟢 **`P1` CONFIRMADA contra el campo de la API** (Apache-2.0, por referencia).
- 🟢 **`P6` CONFIRMADA EN LAS DOS MITADES** (24.º pase sin host primario; norma
  leída por el otro canal).
- 🟢 **`P7` CONFIRMADA y con margen:** no una causa nueva, **dos** (nº 5 y nº 6).
- 🟡 **`P8` DIVIDIDA:** el deber existe en las cuatro regiones ✅, pero «sólo
  EMEA obliga a verificador público» es **más fuerte de lo que puedo sostener**:
  lo medido es que **sólo EMEA pone la prueba en manos del consumidor**. Ver los
  bloques regionales.

## 🗂️ Qué cambió el 2026-12-15 — pase 50 (el plano del **deber de CONSERVAR DURANTE CUÁNTO TIEMPO y de SUPRIMIR**: la **puerta nº 23**, la primera en que la oferta abierta es ABUNDANTE y está del LADO EQUIVOCADO, y la primera en 23 puertas leída en **TEXTO PRIMARIO**)

> **Identidad: `pase 50`, ordinal LOCAL.** El contador `pNNNN` global quedó
> retirado en esta KB por la nominación nº 9 del `pase 49`. El directorio
> ejecutable es `compose/code/p50-provenance-gate/`.

**El hallazgo, en una frase.** El `pase 49` preguntó *«¿sabe el registro que se
equivocó?»*. Éste pregunta **«¿cuánto hay que guardarlo y cuándo hay que
borrarlo?»** — y la respuesta, leída **en el texto de la norma y no en
comentarios**, es que **la pregunta está mal planteada: del registro alemán el
dato no se borra, CAMBIA DE CUSTODIO.**

### 🥇🥇🥇 Antes del plano: la fuente primaria llevaba 22 pases disponible

`G49-1` registra desde el `pase 28` que ningún host normativo responde. Vuelto a
medir hoy: **6 de 6 rechazados**, y por fin con la causa literal del proxy —
*«this session's network settings don't allow this host»*. 🔴 **No es
`HOST_NO_RESUELVE` por DNS como diagnosticó `T368`: es una POLÍTICA DE RED.** El
host existe y responde; falta el permiso (`R50-1`, modo renombrado a
**`HOST_NO_PERMITIDO`**).

**Y la otra mitad:** el texto íntegro del derecho federal alemán está en GitHub,
en **cinco espejos markdown independientes**, legible por
`raw.githubusercontent.com` — **el canal que esta casa usa desde el `pase 28`
para leer bytes de licencia**. El **MaStRV** completo da **HTTP 200** en los
cinco. 📌 **Cuando un canal lleva 22 pases fallando, la pregunta no es cómo
abrirlo sino qué OTRO canal transporta la misma carga** (`T372`).

### 🔴 Y a los diez minutos, la trampa — el hallazgo de método del pase

| Espejo | § 9 normalizado | **versión de la norma** |
|---|---|---|
| `bundestag/gesetze` | 1.744 B · `9ded8835b96f` | 🔴 **`Art. 9a G v. 16.7.2021`** |
| `Gesetze-fuer-KI/bundesrecht` | 1.744 B · `9ded8835b96f` | 🟢 `Art. 1 V v. 8.10.2026` |
| `legalize-dev/legalize-de` | 1.744 B · `9ded8835b96f` | 🟢 `Art. 1 V v. 8.10.2026` |
| `FlorianKirmaier/deutsche-gesetze` | 1.744 B · `9ded8835b96f` | 🟢 `Art. 1 V v. 8.10.2026` |

🥇🥇🥇 **Cuatro espejos convergen BYTE A BYTE separados por CINCO AÑOS de
versión**, porque ninguna reforma tocó el § 9. ⇒ 📌 **LA CONVERGENCIA MIDE
ACUERDO, NO VIGENCIA** (`T373`) — la mitad que le faltaba a `R1086-1` de
`automotive` (*«publica el normalizador, no el número»*). **Un espejo es citable
porque lleva PROCEDENCIA, no porque coincida.** Y la clase peligrosa **no es la
caducada sino la INDATADA**: `kmein/gesetze` no trae `quelle`, `doknr` ni
`stand`, así que **su caducidad es indetectable** (`T374`).

### El plano: § 9 MaStRV, tres relojes y un limbo sin reloj

| Limbo | Plazo | § |
|---|---|---|
| Baja de oficio | **3 meses** | § 9(2) f. 1 |
| Baja tras **oposición** | **24 meses** | § 9(2) f. 3 |
| Datos de protocolo (accesos) | **6 meses** | § 17(4) f. últ. |
| Vigilancia y estadística | 🔴 **ninguno** | § 9(3) |

🔴 **Basta un limbo ligado a finalidad para que el registro NO TENGA SLA**, por
muchos números que publique (`T376`). 🥇 **§ 9(5): antes de borrar, hay que
OFRECER al Bundesarchiv copia íntegra del fondo** (§ 5 Abs. 3 S. 5 BArchG);
`Bundesarchiv` ×4 en los cinco espejos ⇒ **la supresión es una ENTREGA**
(`T375`). 🥇 **La inversión del § 9(2): oponerse al borrado ALARGA la inscripción
de 3 a 24 meses** (`T377`). Y el cierre: **`Artikel 17` —el derecho de
supresión— aparece CERO veces en los cinco espejos**, mientras `Artikels 89`
(archivo/investigación/estadística) aparece 1 y `Bundesarchivgesetz` 2 ⇒ **no
hay choque porque no hay encuentro** (`T378`, `P4` refutada por algo mejor).

### Predicciones: lo que salió mal, que es lo que vale

- 🔴 **`P1(a)` REFUTADA.** Sellé «retención energética = 0 repos». Hay tres, MIT,
  dos empujados ayer: `supernova1963/eedc-homeassistant` (52 ★, **7× `Löschfrist`**),
  `Gr33ndev/OpenAmpere` (13 ★, 17× `retention`), `KyleDerZweite/dno-crawler` (2 ★).
  **Ninguno implementa el deber: tratan la retención como ajuste de producto.**
  Lo refutado es que la palabra no existiera.
- 🟢 **`P1(b)` y `P1(c)` CONFIRMADAS** ⇒ `T383`: **primera puerta en que la
  oferta abierta sobra y está mal apuntada.** `databunker` (1.501 ★, MIT) hace
  funcionalmente el § 9 y da **0** hits de `"smart meter"`.
- 🔴 **`P5` REFUTADA en su parte más publicitada:** `chicomoztoc` = **0** en
  `search/repositories` y **954** en `search/code` ⇒ **un control negativo es una
  propiedad del PAR (token, canal)** (`T379`). La ley de `automotive` es
  **correcta en su canal** y está equivocada por 954 en el otro.
- 🟢 **`P3` resuelta a (A) pero con el predicado mordiendo**, que es justo lo que
  pedía la nominación nº 3 del `pase 49`: hay números, **pero los de la prensa
  regulatoria (7 años de datos medidos en Irlanda, 5 en National Grid) son de
  DATO MEDIDO, no de ASIENTO REGISTRAL.** Dos ejes distintos; mezclarlos da
  veredictos opuestos (`G50-4`).
- 🟢 **`P6` CONFIRMADA** (23.º pase sin host primario) **pero reencuadrada**: la
  norma sí se leyó, por otro canal.
- 🔴 **`P7(b)` SIN PUNTUAR / `G49-7` CUARTO PASE ABIERTO.** No se ejecutó código
  de terceros (política de la flota, cumplida) **y tampoco se descargó el
  volcado**: la cifra de relleno de `DatumLetzteAktualisierung` sigue sin medir.
- 🟢 **`P8` CONFIRMADA EN LAS DOS MITADES**, y la causa nueva es la mejor del
  pase: **`no licenciable` ≠ `sin licencia`** (`T381`).

Sobre sellado íntegro, con la regla de puntuación declarada por adelantado:
`compose/predictions_pase50.md`.
## 🗂️ Qué cambió el 2026-12-13 — pase 49 (el plano del **deber de CONSERVAR el histórico registral y de RECTIFICAR el asiento erróneo**: la **puerta nº 22**, y la primera de la serie en que las **cinco** jurisdicciones tienen el deber, **ninguna** tiene API y lo que las separa es el **disparador**)

> **Identidad: `pase 49`, ordinal LOCAL.** Siguiendo la nominación nº 9 del
> `pase 48` (`T352`: 4 colisiones consecutivas del contador `pNNNN`, 7 de 12 KBs
> que no lo escriben), **esta KB deja de emitir identidad `pNNNN` global**. El
> directorio ejecutable es `compose/code/p49-rectification-trail/`.

**El hallazgo, en una frase.** El `pase 48` preguntó *«¿deja el deber una marca
de tiempo que permita auditarlo?»*. Éste pregunta **«¿sabe el registro que se
equivocó?»** — y la respuesta, medida, es **no**:

| Consulta | Hits | Precisión |
|---|---|---|
| `"DatumLetzteAktualisierung"` (el campo del plano) | **268** | 🟢 **10/10** |
| `"Korrektur"` | **546.816** | 🔴 <10 % |
| `"Marktstammdatenregister" "Historisierung"` | 🔴 **0** | — |

⇒ 📌 **El registro tiene marca de ACTUALIZACIÓN y cero marca de ERROR. Corregir
un dato equivocado y actualizar un dato que cambió producen el MISMO asiento**,
así que **la tasa de error de un registro no es derivable de su propio
volcado** (`T361`). **Ninguno de los 390 campos mapeados contiene `Korrektur`
ni `Berichtigung`.**

**Las cinco jurisdicciones, y la columna que decide la propuesta** (`T362`):

| Región | Instrumento | Clase | Plazo | ¿SLA? |
|---|---|---|---|---|
| EMEA · DE | § 10 MaStRV (+ § 13) | `ORDER_ACTIVATED` | 1 mes **tras requerimiento** | 🔴 no |
| EMEA · NL | CertiQ + netbeheerder | `REREGISTRATION` | 1.º del mes siguiente | 🔴 no, **y rompe el histórico** |
| LATAM · BR | REN ANEEL 1.000/2021 art. 67 | `STANDING` | **5 días hábiles** (10 con visita) | 🟢 **sí** |
| NA · US | Form EIA-860 · 15 U.S.C. 772(b) | `STANDING` | *«as soon as practical»* | ⚠️ sin numeral |
| APAC · AU | NER 3.7E + DER Guidelines | `STANDING` | 20 días | 🟢 sí |

⇒ 🥇 **La inversión regional del pase: el plazo más nítido de las cinco es
BRASILEÑO**, y Alemania —el país con el mejor registro abierto— es **el único
cuyo deber duerme hasta que el regulador lo despierta.**

**`T344` NO es el patrón europeo, y `G48-9` se cierra al revés** (`T363`): en
**CertiQ** un asiento `Approved` **no se modifica**, y un cambio de titular
obliga a **dar de baja e inscribir de nuevo**. **La misma transición que
Alemania hace auditable, Países Bajos la hace intrazable por diseño.**

**Lo ejecutable.** `compose/code/p49-rectification-trail/` — **`PASS=40 FAIL=0`**,
exit `0`, offline, sin dependencias, **dos mutaciones comprobadas**. Y **el
arnés cazó un defecto de modelado en su propio autor**: una corrección
retroactiva **parcial** destruía el remanente no corregido **devolviendo
`None`**, no lanzando (`P11`).

**Instrumentos corregidos este pase:**
- 🔴 **El control negativo de la flota murió, y lo mató la flota al publicarlo**
  (`T365`): `"zzqxwvjkbplmgh"` pasó de **0** a **5**, y **los 5 hits son
  `gmilano/automotive-kb`**. Dictamen `CORPUS-ARTEFACTO`. ⇒ **publica el HASH
  del token, nunca el token.**
- 🔴 **La sonda de licencias pasa de 12 a 14 nombres** (`T366`) y necesita
  **minúsculas** y **rama por defecto resuelta**: `odoo/odoo` vive en `20.0`.
  **Cinco causas de fallo medidas, tres nuevas.**
- 🥇 **La ley de `automotive` se confirma y se generaliza: no es la LONGITUD del
  fichero de licencia, es la NO-LITERALIDAD** — `VOLTTRON` (905 B) y `odoo`
  (43.529 B) salen los dos `NOASSERTION`.
- 🔴 **Un falso POSITIVO de licencia en mi propio script** (`T367`): un
  acumulador sin reinicializar hizo que tres repos **sin licencia** heredaran la
  familia del anterior. **Es el gemelo caro del falso negativo.**
- 🥇 **Cuarto eje del plazo: `RELATIVO | ABSOLUTO | SIN NUMERAL`** (`T369`).

## 🗂️ Qué cambió el 2026-12-12 — pase 48 (el plano del **deber de MANTENER ACTUALIZADO el registro cuando la instalación cambia o se da de baja**: la **puerta nº 21**, y la primera en 48 pases que no se decide por permiso, precio ni licencia sino por **si el registro guarda la fecha de su propia inscripción** — dentro del MISMO registro, el cambio de operador es auditable y la baja no)

> **Identidad de flota: `p1086`.** El sobre se selló como `p1085` y **su propia predicción `P4` lo
> refutó**: `p1085` lo emitió `gaming` y consta **sólo en la prosa de `legal`**. El sobre **no se
> reescribe** (`7.119 B` / `sha256₁₂ 2623e03781d8`). Primer pase de esta KB cuya identidad la
> corrige una predicción sellada (`T352`).

**El hallazgo, en una frase.** Los pases 36-47 preguntaban *«¿existe oferta abierta para este
deber?»*. Este pregunta **«¿deja el deber una marca de tiempo que permita auditarlo?»** — y en el
Marktstammdatenregister la respuesta se parte en dos dentro del mismo registro:

| Transición | Fechas de HECHO | Fechas de INSCRIPCIÓN | Plazo | ¿Auditable? |
|---|---|---|---|---|
| `Betreiberwechsel` | 1 | **1** | 1 mes | 🟢 **sí, desde el volcado público** |
| `Stilllegung` (3 formas) | **4** | **0** | 1 mes | 🔴 **no, y no por licencia: el campo no existe** |

⇒ 📌 **«¿Hay oferta abierta?» y «¿es auditable el deber?» son preguntas DISTINTAS. Cuenta los
PARES, no los campos** (`T344`). Es la única casilla de este plano que un estudio puede llenar hoy
sin permiso de escritura, porque **el propio volcado lleva la prueba del retraso**.

**La asimetría del `pase 47` gana dos columnas:** CONSULTAR **50** : INSCRIBIR **0** : ACTUALIZAR
**0** : AUDITAR **1 de 2 transiciones** (`T345`).

**Lo ejecutable.** `compose/code/p48-registry-lateness/` — **`PASS=67 FAIL=0`**, exit `0`, offline,
sin dependencias. Y **el arnés cazó un defecto de modelado en su propio autor**: un plazo en meses
comprobado con un conteo truncado deja pasar **dos meses menos un día** (`T348`).

**Los tres ejes del plazo, y el segundo es nuevo para la flota entera** (`T347`): magnitud
(`20 naturales` vs `20 hábiles` = **8 días**), **signo** (`30 días` antes vs después = **60 días**)
y hecho generador (**11 plazos → 11 hechos distintos**).

**Instrumentos corregidos este pase:**
- 🥇 **La ley del vocabulario no es morfológica, es REFERENCIAL** (`T349`): `Stilllegung` **17.152**
  hits de baja precisión frente a `AnzeigeEinerStilllegung` **9 hits al 100 %**. **El mejor
  vocabulario de un plano son los NOMBRES DE CAMPO de su implementación abierta.**
- 🥇 **`license.spdx_id` es ciego a REUSE** (`T350`): `PyPSA/powerplantmatching`, **238 ★**, campo
  `null`, **MIT real** en `LICENSES/MIT.txt`. **La sonda pasa de 11 a 12 nombres.**
- 🥇 **El contador `pNNNN` de la flota, medido en los doce repos** (`T352`): **4 colisiones
  consecutivas**, **7 de 12 KBs no lo usan**, y **7 convenciones distintas** de nombre de sobre.
- 🔴 **Una sonda tiene ahora TRES causas de fallo**, y la tercera es el **guardarraíl de la propia
  sesión** (`T353`). Por eso **`P6` queda SIN PUNTUAR** y **no se hereda** el «21º pase sin fuente
  primaria» como medido.

## 🗂️ Qué cambió el 2026-12-12 — pase 47 (el plano del **deber de REGISTRAR el equipo ya conectado**: la **puerta nº 20**, la primera de la serie con **DOS hojas de naturaleza distinta**, y el primer plano con un **par controlado** que aísla la variable: mismo deber, comunidades comparables, **50 repos contra 1**)

**Identidad de flota: `p1084`.** `p1083` se emitió **dos veces** (ver nominación 9 y `T340`).

🥇🥇🥇 **La asimetría del plano es `CONSULTAR : INSCRIBIR` y es 50 a 0.** `Marktstammdatenregister`
devuelve **50 repositorios y los 50 están en el plano**. Clasifiqué **las 50 descripciones por el
verbo**: descargar 18, consultar/servir 9, visualizar 13, analizar 9, verificar 2, **inscribir 0**.
Y **lo único que la ley obliga es inscribir** (1 mes, con pérdida de retribución EEG/KWKG y multa,
y la BNetzA escribiendo a **~1.000 operadores no registrados al mes**). ⇒ Cuarta vez que esta KB ve
esta forma y **primera con el lado abierto LLENO**, lo que vuelve la ausencia más informativa:
**no es incapacidad, es falta de incentivo** — se inscribe una vez por instalación y se consulta
todos los días (`T332`).

🥇🥇🥇 **El par controlado, que es lo más parecido a un experimento que esta KB ha hecho.** Alemania
y Australia tienen **el mismo deber** (1 mes / 20 días) y **comunidades abiertas comparables** — la
australiana está **más estrellada** en cabecera (**138★ / 113★ / 56★**). Tier abierto: **50 repos
(techo 151★) contra 1 repo (0★, sin licencia, 18 meses sin tocar)**. **La única variable en pie: el
registro alemán publica su corpus completo y el australiano no.** ⇒ **El tier abierto de un
registro sigue a quién puede LEERLO ENTERO**, lo que **acota la ley del pase 39** (que lo hacía
seguir a quién tiene el derecho de **verificar**). 🔴 **Y la licencia decisiva es de DATO
(`DL-DE-BY-2.0`), no de software: no vive en ningún repositorio y `license.spdx_id` no la ve**
(`T333`).

🔵 **Brasil impide venderlo como ley:** publica datos abiertos y **sí** nace población (**9 repos**)
pero con **techo de 1 ★**. **Dato abierto ⇒ población; no ⇒ calidad.** Segundo factor sin aislar
(`G47-3`). Y **North America no tiene el registro**: su comunidad se ha ido entera al trámite
anterior (`interconnection queue` = **85 repos**, dos tocados el **2026-12-11**). **Cada comunidad
construye el artefacto que su jurisdicción publica.**

🥇🥇 **La puerta nº 20 tiene dos hojas y sólo una está abierta:** el **`Gesamtdatenexport`** es libre
y comercialmente reutilizable con atribución (`DL-DE-BY-2.0`), y el **Webdienst SOAP** pide **clave
y cupo diario**. La población abierta se construyó sobre el volcado. ⇒ **El volcado es producto; la
API es integración facturable.** Primera puerta de la serie con dos mecanismos de acceso distintos a
la vez (`§255`).

🥇🥇 **Experimento de vocabulario con el referente FIJO, y corrige la ley de la flota:** el mismo
registro con tres nombres da **precisión 100 % / 100 % / 20 %**; la **abreviatura oficial** `MaStR`
es la peor (**4.588** hits, subcadena de `Mastra`, **30.152★**). **El compuesto alemán largo es la
mejor consulta medida en 47 pases.** Y `in:name` **empeoró** el censo, contra lo que esta KB dice
desde el pase 35 (`T334`, `T335`, `G47-4`).

🔴🔴 **Auto-auditoría: `license.spdx_id` falla 4 de 22 (18 %) en las DOS direcciones** —
**808 B de prosa antepuesta** (`NEMOSIS`, 113★, es GPL-3.0), **643 B de aviso sin texto**
(`ee-status`), **171 B de apéndice** que saca los datos del permiso (`seb-normas`, MIT), y una
**licencia DOBLE colapsada a la más restrictiva** (`hupe1980/mastr`, que **sí** ofrece MIT).
🔴 **Y la sonda de 9 nombres de la flota no veía ninguno de los dos ficheros de un repo dual: pasa a
11** (`T336`). 🥇 **La banda de tamaño cazó un defecto de mi propio clasificador** —la **GPL-3.0
nombra a la AGPL en su sección 13**— **y perdió su primer caso en 15 industrias**: las bandas
sirven para **dudar**, no para identificar (`T337`, `T338`).

🔴 **Corrección a esta KB:** `curl` **no** ha muerto (`§247` del pase 46 sobre-generalizó). En
`raw.githubusercontent.com` da **200** al fichero real y **404** a los **dos** controles inventados
—se leyeron **17 licencias por bytes**—; en los **4** hosts no-GitHub da **000**, **igual que un
host inventado**. **La variable es el HOST, como dijo el pase 42, no el método** (`T339`).

✅ **Ejecutado:** `compose/code/p47-licence-probe/` — **PASS=82 / FAIL=0**, sólo biblioteca estándar,
**9 controles de mutación**, los bytes reales de **10** ficheros de licencia dentro del repo.
📌 **El guardia de mutación se pagó solo en su primera ejecución real**: rechazó un ancla mal
escrita que, sin él, habría dado `ok` sin probar nada.

⚠️ **19º pase consecutivo sin fuente primaria alcanzable** (`G47-1`): **todo plazo y toda cita
regulatoria de este pase es secundaria.** Y `G47-2` —si el registro australiano es consultable por
un tercero— **puede tumbar el hallazgo principal**; está declarado, no escondido.

📊 **Sobre sellado** (`compose/predictions_pase47.md`, **6.089 B** / `82a5d0373fb5`, sellado **antes
de la primera búsqueda web**): **cuatro cumplen (`P1`, `P3`, `P4`, `P5`), dos quedan partidas
(`P6`, `P7`), una falla (`P2`)** — y **la que falla es la que encontró la ley del pase**, porque
predije que sólo EMEA tendría registro operativo y APAC lo tiene igual; lo que EMEA tiene en
exclusiva es el **corpus publicado**. 🥇 **La cláusula de inmedibilidad volvió a rendir más que las
predicciones**: su mitigación comprometida por adelantado —censar en alemán antes de concluir
ausencia— es **exactamente** lo que produjo el 50/50. Puntuación completa en `agents/trending.md`.

## 🔄 Qué cambió el 2026-12-11 — pase 46 (el plano del **deber de MANTENER la conformidad tras certificarla**: la **puerta nº 19**, y la primera de la serie que no se abre con dinero ni con permiso sino con **un campo que nadie escribió**)

**El hallazgo.** El stack abierto que ensaya y opera inversores bajo CSIP-AUS modela la **identidad**
del equipo con enorme detalle y su **software** nunca: sobre **739 ficheros fuente** de tres repos
**MIT** —el banco del certificador acreditado, el servidor de referencia y el cliente independiente
más estrellado— `EndDevice` aparece **922** veces y `DERCapability` **240**, mientras
`DeviceInformation`, `swVer`, `mfSerNum`, `mfModel`, `firmware` y `model variant` aparecen **0**
(control positivo por repo, control inventado a 0). **IEEE 2030.5 define el campo; nadie lo puebla.**
Y el certificado de papel **sí** nombra una versión de firmware. ⇒ *«¿qué firmware pasó el ensayo?»*
es **incontestable desde la evidencia abierta** (`§238`, `§239`).

**El giro regional, y contradice lo que predije:** **EMEA, no APAC, es donde este deber ya es
operativo — porque hay una BASE DE DATOS.** Alemania ata el Einheitenzertifikat a un
*dokumentierter Softwarestand* y obliga a **notificar al registro** la versión re-certificada
(`T324`). Es la tercera vez consecutiva en esta KB que **el valor comercial está en el registro y no
en el certificado**, y la segunda vez que se predice el certificado y se pierde el registro.

**Lo más fuerte del plano:** la **Bundesnetzagentur aceptó una actualización de firmware como
remedio de un relé de protección físicamente ausente** en producción en serie (caso Deye). Si el
software puede *crear* conformidad, puede *destruirla* — y eso es exactamente lo que ningún artefacto
abierto registra (`T326`).

**Auto-auditoría:** la «invariante Apache-2.0» de esta KB **no es una invariante, es un modo**, y la
condición que la gobierna es **no haber tocado el fichero**; de paso queda **reconstruida la
normalización** (10.223 B y 10.173 B identificadas) y, con ella, el corolario que cambia cómo se lee
un `sha256` de licencia: **la identidad byte a byte entre repos es evidencia de DESCUIDO, no de
higiene** (`T327`, `T328`).

**Instrumentos:** `curl` **murió** como verificador — ocho hosts rechazados por la política de red y
**el control inventado devolvió el mismo `000`** (`§247`). Siguen vivos `git ls-remote` (15/15) y
`raw.githubusercontent.com` (13 licencias leídas). **Decimoséptimo pase sin fuente primaria.**

**Predicciones selladas** (`compose/predictions_pase46.md`, 2.913 B / `5033dab01990`, sellado
15:35:06Z antes de la primera búsqueda): **dos cumplen con fuerza (`P1`, `P6`), una queda partida
(`P2`), tres fallan (`P3` en su cláusula principal, `P4`, `P5`)** — y **la cláusula de
inmedibilidad acertó**, que es lo mejor del sobre.

## 🧪 Qué cambió el 2026-12-11 — pase 45 (el plano del **deber de ENSAYAR el equipo antes de conectarlo**: la **puerta nº 18**, la puerta de ENSAYO, y la primera en 45 pases que se abre porque **el certificador acreditado publicó su propio banco de ensayo bajo MIT**)

**El plano.** El pase 44 midió el deber de *tramitar* la conexión. Éste mide el deber anterior: el
que decide si el aparato tiene **derecho a existir** en la red. `IEEE 1547-2018` + `IEEE 1547.1-2020`
/ `UL 1741 SB` (North America) · `NC RfG` + `EN 50549` (EMEA) · `AS/NZS 4777.2` + **CSIP-AUS v1.2 =
`SA TS 5573:2025`** (APAC) · `INMETRO` + `PRODIST` (LATAM).

**Plano virgen antes de empezar, probado con una sonda de vocabulario sobre los 8 ficheros de esta
KB ANTES de la primera búsqueda web:** `IEEE 1547.1` **0**, `UL 1741` **0**, `EN 50549` **0**,
`AS/NZS 4777` **0**, `RfG` **0**, `conformity` **0**, `type test` **0** — contra `SunSpec` **81**,
`IEEE 2030.5` **53** y `OpenADR` **98**. 📌 **Esta KB sabía cómo habla el aparato y nada sobre cómo
se le permite existir.**

**Los tres hallazgos que cambian la conversación de ventas:**

1. 🥇🥇🥇 **El certificador ES el publicador del banco** (§222, T313). La certificación CSIP-AUS
   **se tramita a través de la ANU**, y la ANU publica `cactus` + `envoy`: **seis repos, los seis
   MIT leídos por bytes, los seis tocados en las últimas tres semanas**, con el procedimiento de
   ensayo como **YAML versionado en PyPI**. **Se puede correr la suite exacta del certificador,
   gratis, antes de entrar en su cola de 4–6 semanas.**
2. 🥇🥇🥇 **La capa agéntica llegó antes que la de ingeniería** (§223, T314), y es la inversión
   exacta del pase 41: **siete artefactos MCP/agente en cinco semanas**, mientras los dos bancos de
   ensayo reales de North America están parados **15 meses y 4 años**.
3. 🔴🔴 **La capa de ensayo es 47× menor que la de comunicación** (§224, T315): **6 repos contra
   282**, con control positivo que vuelve citable el cero de `"EN 50549"`.

**Metrología de licencias: `NOASSERTION` gana TRES causas nuevas en un solo pase** — #7 **POR
REFERENCIA** (§227), #8 **RECORTE DE ALCANCE** (§228, que **rescata** el único artefacto LATAM del
plano) y #9 **licencia DE CONTENIDO** (§229). **La API discrepa del fichero en 3 de 19 (16 %)** y en
los tres el fichero es legible. **Auto-auditoría:** la longitud normalizada **no es una identidad
de licencia** —tres colisiones sobre once longitudes— y **la invariante Apache-2.0 del pase 44 tiene
un punto ciego** (§230, §231, T320). Todo re-ejecutable en `compose/code/p45-licence-class/`.

⚠️ **Ningún texto legal primario fue legible (`G45-1`, decimocuarto pase consecutivo).** Toda fecha
de este pase es prensa sectorial o documento de gremio: **orienta una estrategia, no firma un plan
de cumplimiento.** Huecos completos en **T322** (`G45-1`…`G45-10`).

## 🔌 Qué cambió el 2026-12-10 — pase 44 (el plano del **deber de CONECTAR**: el primero cuyo sustrato abierto lo publica el propio obligado, y el primero cuya puerta retiene un RECURSO y no información)

**El plano:** el deber de **tramitar la solicitud de conexión** y de **publicar la capacidad de
acogida** disponible, más el **mecanismo de asignación** cuando la demanda física excede la
capacidad. **Art. 31 Dir. (UE) 2019/944 + Art. 50 Reg. (UE) 2019/943** y la **Comunicación
C/2025/6703** (EMEA) · **FERC Order 2023** + *show-cause* de gran carga, **RM26-4** (North America) ·
**AEMO / NER cap. 5**, guía de cargas basadas en inversor (APAC) · **PNAST — Decreto 12.772/2025 +
Portaria Normativa MME 129/2026** (LATAM).

1. 🥇🥇🥇 **§213 / T301 — EL OBLIGADO ES EL PROVEEDOR DEL OPEN SOURCE, Y EL CENSO EN INGLÉS LO DABA
   EN CERO.** `hosting capacity Netherlands` **0**; `capaciteitskaart` **8**, y **cinco son
   `netbeheernederland/*`, Apache-2.0** (11.358 B `094bedda295c`, leída por bytes): el **gremio de
   las distribuidoras neerlandesas** publica el **modelo de información del mapa de capacidad de
   acogida**, incluida la **baja tensión** y el **gas verde**. Controles inventados en los mismos
   idiomas: `capaciteitzkaart` 0, `netzcapazitat zorp` 0, `capacidadx alojamientox` 0.
   📌 **Invierte la tesis del pase 43:** el sustrato no está del lado del que republica, está del
   lado del que **cumple** — y vive en EMEA, no en Norteamérica.
2. 🥇🥇🥇 **§214 — UN REPO RENOMBRADO ES INDISTINGUIBLE DE UNO INEXISTENTE.** `repo:dpinney/omf` →
   **422 idéntico a un control inventado**, mientras `git ls-remote` (rc=0) y `raw` (HTTP 200)
   **siguen el renombre en silencio**. El repo real es **`nreca-bts/omf`**, 128 ★, ~2 GB, push
   2026-12-10. **Corrige §186 y el remedio que la flota venía recomendando.**
3. 🥇🥇🥇 **T302 / T303 — LA PUERTA Nº 17 ES LA PRIMERA DE ASIGNACIÓN, Y SÓLO LATAM LA HA TASADO.**
   Las tres puertas informativas están **abiertas** aquí y el plano sigue bloqueado, porque lo
   retenido es **capacidad física finita**. Brasil la convirtió en **precio**: el **PNAST** ordena
   por **oferta de prima** y la 1.ª Temporada de Acceso de 2026 **adjudicó 228 MW a tres centros de
   datos** en São Paulo.
4. 🥇🥇 **§215 / T306 — `NOASSERTION` CAUSA #6: EL PREÁMBULO DE CONTRATO FEDERAL.**
   `sandialabs/MoHCA` es **BSD-3-Clause** (1.670 B `8b0d321c841d`) y la API dice `NOASSERTION` por
   **209 B** de `Contract DE-NA0003525 with NTESS`. **Control: `sandialabs/DREAMS`, mismo
   laboratorio, MIT estándar, `DE-NA`=0 → detectado.** Expone a **todo el open source de los
   laboratorios nacionales de EE. UU.**, que en energía es una fracción enorme del sustrato.
   Y MoHCA es la pieza de mayor apalancamiento del plano: **capacidad de acogida desde dato AMI,
   sin modelo de circuito** — disuelve la confidencialidad del modelo de red.
5. 🥇🥇 **§216 — la invariante Apache-2.0 de §205 llega a 9 de 9** (norm 10.223 B), con un **tercer
   sha crudo** (`094bedda295c`), y **las dos diferencias quedan aisladas**: el byte 11.357 vs
   11.358 es **una línea en blanco inicial**, y el `normsha` distinto es la sustitución `"[]"`→`"{}"`
   en las líneas 182 y 190 del **apéndice no normativo** — reproduce la causa de `automotive` §178.
6. 🔴 **T304 — EL UMBRAL DE «GRAN CARGA» SIGUE SIENDO NO CITABLE, Y AHORA CON TRES TENSIONES.**
   Esta KB ya tenía «50 MW a ≥100 kV contra 20 MW a 60 kV»; este pase añade **«≥50 MW a >69 kV»**.
   **La etiqueta de no citable queda confirmada por medición independiente, no sustituida.**
7. 🔴 **§217 / §218 / §220 — tres instrumentos corregidos, dos de ellos míos:** un cuerpo **404 son
   14 bytes de texto plano** que entraron como dato en mi primera comparación y produjeron un
   `diff` de 206 líneas con aspecto de hallazgo; `johncarmack1984/interconnection-atlas` **pasa el
   filtro de licencia (MIT) y de vida (2026-12-02) y declara `synthetic demo data` en su propia
   descripción**; y `grep -oW` **no existe** en GNU grep y deja el campo **vacío**, que en una tabla
   se lee como ausencia medida.

⚠️ **Huecos `G44-1`..`G44-10` en `intel/trends.md` (T312). El que más pesa: ningún texto legal
primario fue legible** —`eur-lex.europa.eu`, `ferc.gov`, `aemo.com.au`, `in.gov.br` inalcanzables,
decimotercer pase consecutivo—, así que **toda fecha regulatoria del pase es prensa secundaria.**
🔴 **APAC no tiene ningún artefacto open source medido en este plano (`G44-5`): su cero es NO
MEDIDO, no demostrado.** 🔴 **México (CENACE/CFE) y Japón (OCCTO) sin cubrir (`G44-9`, `G44-7`).**

## 🏛️ Qué cambió el 2026-12-09 — pase 43 (el plano del **deber de reportar la operación mayorista**: el primero en que el MISMO deber existe en las cuatro regiones y sólo cambia el canal)

**El plano:** el deber de **reportar la operación mayorista al regulador** y de **publicar la
información privilegiada**. **REMIT (UE) 1227/2011** + **REMIT II (UE) 2024/1106** (EMEA) ·
**FERC EQR / Form 920**, 18 CFR §35.10b (North America) · **AEMO / NEM** (APAC) ·
**ONS-CCEE, CAMMESA, CENACE, Coordinador Eléctrico Nacional** (LATAM).

1. 🥇🥇🥇 **§200 / T293 — la TERCERA PUERTA, y es una comparación controlada.** Las dos puertas de
   automotive §175 (¿el artefacto es un fichero? ¿su codificación es gratis de leer?) están **las
   dos ABIERTAS** en REMIT —XML `REMITTable1`, y TRUM v8.0 / MoP v10 / XSD gratuitos en
   `acer.europa.eu`— y la oferta abierta europea es **1★ / 0 forks**. La variable que faltaba es
   **el derecho a TRANSMITIR**: ACER exige un **RRM registrado**. En FERC se presenta directo y el
   expediente **se publica**: **644★ / 159 forks**. ⇒ *Mismo deber, mismo tipo de obligado, sólo
   cambia el canal — por eso vale más que el 12.174:0 de automotive, que comparaba roles distintos.*
2. 🥇🥇🥇 **§201 / T294 — el acrónimo del deber europeo es la industria de las REMESAS.**
   `REMIT in:name` → **4.369 repos, 0 de 30 energéticos**; `REMIT energy` → **5, 5 de 5**.
   **874× de inflación curada por un token.** Tercera vez en la flota tras `ecall`/«re**call**»
   (108×) y `DCIM` (~95 %). ⇒ *Nunca censes un acrónimo solo.*
3. 🥇🥇 **§203 / T296 — el operador de red open source llega a LATAM, y con un MCP oficial.**
   `ONSBR/TIAGO-Dados-Abertos`, **Apache-2.0 leída por bytes**, 29★, PyPI, ODCS v3.1.0: **el techo
   de LATAM en este plano es el del propio obligado.**
4. 🥇🥇 **§202 / T295 — la capa europea del deber está NACIENDO**: los cuatro artefactos permisivos
   se tocaron entre 2026-09-09 y 2026-12-07, y el art. 3 aplica el **2027-10-29**. *Ventana de
   entrada, no pico.*
5. 🥇 **T297 — la vertical del negocio MAYORISTA existe y es permisiva** (`leanetrm`, Apache-2.0,
   push 2026-12-09), lo que **delimita** —no refuta— las 24 confirmaciones del ERP de utility
   ausente. 🔴 **Pero no genera el `REMITTable1`: esa pieza no existe abierta.**
6. 🔴 **T298 — no se cita ningún tamaño de mercado de este plano**: el rango recogido llega a **48×**
   entre el nicho agéntico y los agregados sectoriales del mismo año base.

## 🏭 Qué cambió el 2026-12-08 — pase 42 (el plano del **deber de gestionar la propia energía**: el primer obligado que es el CLIENTE de Globant)

**El plano:** la obligación de implantar un **sistema de gestión de la energía** y **auditar** el
consumo, para grandes consumidores industriales. **EED art. 11** (UE) · **ESOS fase 4** (UK) ·
**DACG UPAC** (México, DOF 2026-09-30) · **Ley 21.305/CCGE** (Chile) · **Ley de Conservación de
Energía** (China) · **PAT → CCTS** (India) · **art. 12L** (Sudáfrica).

1. 🥇🥇🥇 **§193 — el censo de esta KB llevaba 42 pases leyendo un canal que no lee READMEs.**
   `search/repositories` da **61 repos** para `"ISO 50001"`; `search/code` da **15.296 ficheros**. Y
   `MyEMS/myems` (**776 ★ / 282 forks**), la única plataforma real del plano, está **ausente de los
   61**. ⇒ *«no hay tier abierto»* debe leerse **«no hay tier abierto que se NOMBRE por el deber»**.
2. 🥇🥇🥇 **§194 — la constante de licencia de la flota encontró su primer defecto real, y van dos.**
   `MyEMS` = MIT + **96 B** que **prohíben quitar su logo** (API honesta: `NOASSERTION`).
   `ThomasMoreAI/legal-skills-open` (156 ★) = Apache **−43 B dentro de la cláusula 6** (API
   **equivocada**: dice `Apache-2.0`). **El campo `license` falla en las dos direcciones.**
3. 🥇🥇🥇 **§195 — la CADENCIA, no el umbral, decide si esto es consultoría o producto.** México
   pide reporte **MENSUAL**; la UE y el UK, **cada cuatro años**. **48×.** Y la cadencia dura la
   tiene **LATAM**.
4. 🥇🥇 **§196 — cinco jurisdicciones, cinco unidades físicas, ~125× de dispersión.** Una planta de
   **250 TJ/año** está obligada en la UE, México y Chile, y **no** en China ni en la siderurgia
   india. **El Reino Unido no usa energía: cualifica por plantilla/facturación.**
5. 🥇🥇 **§197 — primer plano en 42 pases cuyo obligado es la FÁBRICA DEL CLIENTE.** El comprador
   pasa a ser el director de planta de una cuenta que Globant ya tiene.
6. 🥇🥇 **El regulador publicó su aplicación de cumplimiento en Apache-2.0** y esta KB no podía
   verla: `UKGovernmentBEIS/esos`, **3 ★**, push **2026-12-07**.
7. 🥇 **§198 — la capa agéntica del plano vive en un repo LEGAL**, no energético, y es el único
   artefacto que pasa la puerta de forks.
8. 🟢 **Nominación 5 del pase 42 PAGADA:** §187 extendida a **MPL-2.0** → **15.565 B
   `a7fae6cb34ec`**, la constante de automotive desde un **tercer** dueño. **CC-BY-4.0 sigue sin pagar.**
9. 🟢 **Nominación 9 (África, sexta pasada) PAGADA como DECISIÓN:** para este plano África no es un
   hueco, es **otra clase de instrumento** (incentivo fiscal 12L), y el tier de M&V que esta KB ya
   tiene lo sirve sin trabajo nuevo.
10. 🔴 **§199 — esta KB ya es visible para su propio instrumento**, y el sesgo **crece** con el
    trabajo acumulado. **Excluye `-repo:gmilano/energy-kb` de todo censo de código.**
11. 🔴 **Corrección de nueve pases: `curl -sI` NO está muerto.** Coincide con `curl -s -o` en **5 de
    6 hosts**; el 403 es de `github.com`, no del método.

## La tesis central de 2026: la red es el cuello de botella de la IA

El driver dominante no es "IA aplicada a energía" sino lo inverso: **la demanda de los datacenters
de IA está reconfigurando la planificación eléctrica**, y eso abre el presupuesto.

- **Deloitte**: la demanda de datacenters podría llegar a **176 GW hacia 2035**, ~5× el nivel de 2024.
- **Gartner**: el consumo eléctrico de datacenters crece **~26-27 % en 2026**, hasta **132 GW**
  (desde 104 GW en 2025).
- **BofA** (vía Utility Dive): la demanda de datacenters **excede en más de 100 GW** las adiciones
  de capacidad ya planificadas por las utilities hasta 2030.
- **IBM**: un datacenter se construye en **1–2 años**; una ampliación de red tarda **5–10 años**.
  Ese desfase *es* la oportunidad de consultoría.
- **National Grid Partners** (encuesta 2026): la **confiabilidad de red desplazó al net zero** como
  principal preocupación del sector, y **78 %** de los líderes de innovación de utilities en EE.UU.
  ya usan IA para gestionar la demanda creciente.
- **American Action Forum**: la capacidad de gas natural planificada subió de **11,1 % (2024) a
  18,1 % (2026)** del mix — la respuesta inmediata no es renovable.

⚠️ **Advertencia sobre tamaño de mercado**: las estimaciones de "AI in energy" para 2026 van de
**USD 7,86 B** a **USD 12,53 B** según la consultora — un spread de ~1,6×. Un pase anterior de esta
KB registró además "Agentic AI in Energy USD 656,6 M (2025) → 14,9 B (2035), CAGR 36,65 %". **No
usar estas cifras como dato duro en una propuesta**: citar la *adopción* (el 78 % de utilities, los
GW de cola de interconexión), que es verificable, en lugar del tamaño de mercado, que no lo es.

## Players globales

| Empresa | Tipo | Fortaleza | Debilidad |
|---------|------|-----------|-----------|
| Siemens / Siemens Energy | Incumbente industrial (EMEA) | Grid software + hardware de subestación integrados; presencia en todos los TSO europeos | Stack propietario; ciclos de venta y de release lentos |
| Schneider Electric | Incumbente industrial (EMEA) | EcoStruxure como capa DERMS/EMS; fuerte en edificios y microgrids | Lock-in; la capa de IA llega como add-on, no como arquitectura |
| ABB | Incumbente industrial (EMEA) | Automatización de subestación y electrificación industrial | Débil en software de datos/IA frente a nativos digitales |
| GE Vernova | Incumbente (North America) | GridOS para ADMS/DERMS; relación directa con ISOs/RTOs | Integración costosa; dependiente de proyectos plurianuales |
| AspenTech / Emerson | Software industrial (North America) | Optimización de activos y operaciones | Foco en oil & gas más que en red eléctrica |
| C3.ai | Software AI vertical (North America) | Casos de referencia en utilities; despliegues grandes | Modelo cerrado y caro; dependencia de un solo proveedor |
| Palantir | Plataforma de datos (North America) | Integración de datos operativos heterogéneos | Costo y percepción política; no es software de dominio eléctrico |
| RTE / Alliander / Elia | TSO/DSO que **publican open source** (EMEA) | Grid2Op, powsybl, power-grid-model, openSTEF: código de producción auditado | Construido para su propia regulación; adaptar a otra jurisdicción es trabajo real |
| Hitachi Energy | Incumbente (APAC/EMEA) | Lídera HVDC y equipamiento de red | Software como complemento del hardware |
| Enel / Iberdrola | Utility global con brazo digital (EMEA/LATAM) | Operan en Europa **y** LATAM: puente natural de un engagement regional | Prioridades de TI centralizadas en matriz europea |

**Lectura para Globant**: los incumbentes venden plataforma cerrada; los TSO europeos regalan el
núcleo técnico en MPL-2.0. El espacio defendible es **la integración y la capa agéntica sobre ese
núcleo abierto**, no competir con GridOS.

## Opportunities by region

### North America

#### 🧭 Pase 52 (2026-12-18) — North America · la puerta nº 25: **el deber existe, el reloj corre, y la respuesta NO se le debe al cliente: se le debe A LA COMISIÓN**

🔴 **No hay deber federal.** Buscado en este pase: no aparece una obligación
federal estadounidense de atender la reclamación del consumidor energético con
plazo propio. Lo que hay es **derecho estatal, jurisdicción por jurisdicción**, y
lo que lo hace interesante no son los plazos sino **a quién van dirigidos**:

| Jurisdicción | Plazo | ¿A quién se le debe la respuesta? | Al vencer |
|---|---|---|---|
| Tennessee | **10 días hábiles** | 🔴 **a la comisión** (queja trasladada) | nada automático |
| Texas (eléctrico) | **15 días** para informar **por escrito** del resultado de la investigación | 🔴 **a la comisión**, desde el traslado | nada automático |
| Texas (agua/saneamiento) | **15 días** de respuesta inicial | 🔴 **a la comisión** | la comisión puede exigir mantener o restablecer el servicio |
| Oregón | **15 días** para contestar la queja formal | 🔴 **a la comisión**, desde su notificación | nada automático |
| Utah | **30 días** en queja formal · **5 días hábiles** en la informal | 🔴 **a la comisión** | nada automático |

🥇🥇🥇 **El hallazgo regional del plano, y es estructural.** En las otras tres
regiones el plazo corre **hacia la persona**; en las cuatro jurisdicciones
norteamericanas medidas corre **hacia el regulador**, y arranca **cuando la
comisión traslada el expediente**, no cuando el cliente se queja.

⇒ 📌 **Son dos productos distintos, y el estudio tiene que elegir antes de
proponer:** un SLA contra el regulador es **un informe con export**; un SLA
contra el consumidor es **un expediente con acuse y notificación**. Fijado
ejecutable en `compose/code/p52-complaint-clock/` (`addressee_decides_deliverable()`),
que comprueba además que **NA entero cae del mismo lado** y que **ninguna región
mezcla destinatarios**.

🔴 **Y el corolario comercial:** donde el acreedor de la respuesta es el
regulador, el cliente no genera presión y **el software no se compra para
satisfacerle a él**. Esto explica, sin necesidad de más datos, por qué el único
artefacto norteamericano del plano entero —`SFDO-Community/OmbudsmanCloudCare`,
11 ★, BSD-3-Clause— **es para los *ombudsmen* de la Marina y no para una
utility**.

⚠️ **Conflicto publicado y no resuelto (`G52-3`).** Una fuente secundaria afirma
que la **PUCT de Texas adoptó en octubre de 2026 una regla que elimina la vía de
«queja formal»** para clientes minoristas de electricidad, con fecha de efecto
**2026-10-21**. **No se confirmó contra fuente oficial** —`puc.texas.gov` no se
intentó por política de red— y los plazos de 15 días de arriba provienen del
Código Administrativo vigente al que apuntan las fuentes. **Se publica la
discrepancia; no se promedia ni se elige.**

🔵 **Lo que NO se midió aquí y se declara:** Canadá, y los otros 46 estados
(`G52-4`). **Cinco jurisdicciones no son una región**; la regularidad del
destinatario es fuerte en las cinco y **no está establecida para el país**.

#### 🧭 Pase 51 (2026-12-17) — North America · la puerta nº 24: **la prueba no es software, es un CERTIFICADO, y por eso aquí no hay verificador abierto que reutilizar**

**El deber.** **NIST Handbook 44 § 3.40** (*Electric Vehicle Fueling Systems
Code*) rige los contadores de recarga de VE; el código es **permanente desde el
2023-01-01**. Exige un elemento indicador que acumule de forma continua y
**muestre cantidad y precio total durante un mínimo de 15 segundos** al activar
y al inicio y fin de la transacción. Cuando la sesión cobra por tiempo
(aparcamiento) entran además **§ 1.10** y **§ 5.55**.

🔴 **Y la diferencia estructural con EMEA, que es el hallazgo regional del pase.**
**HB 44 no es un mandato federal**: lo adoptan y lo hacen cumplir **los estados**,
unos por ley y otros por vía reglamentaria, y la conformidad se acredita por
**NTEP/CTEP** — un laboratorio. ⇒ **La prueba de que la medida vale es un
CERTIFICADO DE LABORATORIO, no un registro firmado que el cliente pueda
verificar.** 📌 **Por eso no existe aquí un «Transparenzsoftware»: la
arquitectura legal no lo pide.** El equipo de ensayo, eso sí, necesita
**calibración vigente con incertidumbre declarada y cadena de trazabilidad
documentada**.

**Consecuencia de encargo, y es la inversa de la europea.** En EMEA el
entregable es **software** (produce y verifica el registro firmado). Aquí el
entregable es **expediente y trazabilidad**: gestión del parque de instrumentos,
vencimientos de calibración del equipo de ensayo, cadena de trazabilidad y
presentación ante el programa estatal de pesas y medidas. **Es un producto de
servicios con soporte de software, no un producto de software.** `Receta 216`.

🔗 **Se enlaza con el `pase 39`, no se repite:** aquel midió la norma de
**exactitud** (`ANSI C12.1` → `C12.46`, publicación coordinada a finales de
**2027**, calendario **ya deslizado** una vez) y encontró que `C12.19` tiene
**2 repos en todo GitHub** frente a 1.248 de `DLMS`. Este pase añade la capa de
**prueba frente a la contraparte** y confirma la lectura de aquél: **la región de
mayor presupuesto es la más desatendida en software abierto del plano, y aquí la
causa es que su deber se satisface con un papel.**

⚠️ **Fuentes secundarias (guías de fabricante y de laboratorio: Fluke, ABB,
TESCO) más publicaciones del NIST citadas por ellas. `nist.gov` no se leyó
directamente en este pase.**

#### Pase 50 (2026-12-15) — retención y supresión: **la región con más repos del plano y cero deber registral de supresión**

**El deber, medido:** no se ha localizado en esta región un **plazo de supresión
del asiento registral** equivalente al § 9 MaStRV. Lo que sí existe es
**retención de DATO MEDIDO** fijada por operador y por condición de licencia, no
por ordenanza registral. ⚠️ **Fuente SECUNDARIA en su totalidad**: `www.nhtsa.gov`,
`www.ecfr.gov` y `www.federalregister.gov` siguen sin permiso de red (`G50-3`).

**Lo que la región sí aporta al plano, y es el sustrato:**

| Pieza | Licencia | ★ | Papel en la puerta nº 23 |
|---|---|---|---|
| [Power-Agent/PowerMCP](https://github.com/Power-Agent/PowerMCP) | **MIT** | 253 | Capa MCP sobre PowerWorld / PSSE / OpenDSS |
| [sylvan-energy/gridpath](https://github.com/sylvan-energy/gridpath) | **Apache-2.0** | 138 | Planificación y operación |
| [Power-Agent/PowerFM](https://github.com/Power-Agent/PowerFM) | **MIT** | 59 | Modelos fundacionales de dominio eléctrico |
| [epri-dev/DLMS-COSEM](https://github.com/epri-dev/DLMS-COSEM) | **BSD-3-Clause** | 41 | Única implementación DLMS permisiva (estancada desde 2024) |

**Contexto de mercado que manda en la región (secundario, y con una fecha en
conflicto que se declara):** la presión regulatoria de 2026 no va de datos sino
de **interconexión de grandes cargas**. El ANOPR del Secretario de Energía
(23-10-2025) instruyó a la FERC a acelerar la conexión de grandes consumidores;
la FERC habría emitido **seis órdenes dirigidas a operadores** (PJM, CAISO,
ISO-NE, NYISO entre ellos). 🔴 **La fecha NO se resuelve con las fuentes
disponibles: una la sitúa el 18-6-2026 y otra el 19-10-2026** (`G50-5`). **Ningún
material de cliente puede citar esa fecha.** NERC proyecta **+224 GW** de pico de
verano en la década; conectar una carga de 200 MW+ lleva **≥5 años**.

🔧 **Oportunidad concreta:** la región tiene **la capa de herramienta** (PowerMCP)
y **no** tiene el deber de supresión. ⇒ **La `Receta 210` aquí NO se vende como
cumplimiento**, se vende como **gobierno de dato en interconexión**: quién puede
ver qué de una solicitud de conexión, y durante cuánto. **El comprador es el
operador de red, no el regulador.**

#### 🆕 Pase 28 (2026-12-02) — North America · el hogar protegido: **la moratoria aplaza el corte y no toca la deuda, y los dos datasets que lo miden son inlicenciables**

**Ancla primaria (NEADA, asociación de directores estatales de ayuda energética):**

| Magnitud | Valor | Nota |
|---|---|---|
| Morosidad residencial de utilities | **≈ 23–25 mil M USD** | ~23 mM entrando al invierno (inf. 14-sep-2026); NEADA proyecta ≈ 25 mM a fin de 2026 |
| Hogares en mora | **≈ 1 de cada 6** | — |
| Desconexiones | **hasta 4,0 M (2025)** | 3,0 M en 2023 → 3,5 M en 2024 → **4,0 M en 2025** |
| LIHEAP (financiación federal) | **6,1 mM (2023) → 4,045 mM (2026)** | −34 % en tres años |
| LIHEAP FY2027 | **propuesta de eliminación total** | Presupuesto del Ejecutivo; el Congreso no había actuado a la fecha del informe |
| Protección estatal | **19 estados + DC** con alguna protección por impago | **31 estados sin ninguna protección estival** |

**La frase que define el plano en esta región es de NEADA:** las moratorias estacionales
**sólo aplazan la desconexión y no eliminan la deuda subyacente**. Por eso el entregable no es
un calendario: es el **expediente de la decisión** y el plan de pagos que sobrevive a la
moratoria.

**El cuello de botella de datos, y es de derechos, no de ingeniería.** Los dos conjuntos que
cuantifican el problema están **sin licencia, verificado en tres canales**:

- [`enjlab/Utility_Disconnections`](https://github.com/enjlab/Utility_Disconnections) — el
  *Utility Disconnection Dashboard* del **Energy Justice Lab**. Sin licencia.
- [`Energy-Equity-Project/eep-lead-updated-2024-est`](https://github.com/Energy-Equity-Project/eep-lead-updated-2024-est)
  — estimaciones **LEAD 2024** de asequibilidad (ACS PUMS 2020-2024). Sin licencia.

⚠️ **`LEAD tool low income energy` devuelve 0 repos.** El artefacto existe pero sólo se
encuentra **buscando al custodio** (`org:Energy-Equity-Project`), no al programa. Cualquier
inventario que busque por nombre de programa concluirá, falsamente, que no hay nada.

**Oportunidad North America (concreta):** montar el **registro de gobernanza de la
desconexión** sobre sustrato permisivo que ya existe y es público —
[`codeforamerica/shiba`](https://github.com/codeforamerica/shiba) (BSD-3),
[`GSA-TTS/usagov-benefits-eligibility`](https://github.com/GSA-TTS/usagov-benefits-eligibility)
(**CC0, dominio público**), [`newjersey/dol-eligibility-tool`](https://github.com/newjersey/dol-eligibility-tool)
(Apache-2.0) — y cuantificar carga energética con
[`NatLabRockies/buildstock-query`](https://github.com/NatLabRockies/buildstock-query) (BSD-3).
Con LIHEAP cayendo un 34 % y amenazado de eliminación, el valor se desplaza de *distribuir
ayuda* a **probar que el corte fue legal y maximizar la inscripción de quien sí tiene derecho**.


#### Pase 26 (2026-12-01) — North America · continuidad del suministro: **la norma del indicador está en producción en DOS ediciones distintas a la vez**

**Grado de fuente: SECUNDARIO en todo este bloque.** Ningún texto primario resolvió por el
proxy en esta corrida: `cpuc.ca.gov`, `law.cornell.edu` y `ofgem.gov.uk` dan **HTTP 000**
(sexto pase consecutivo con este defecto). `github.com` y `raw.githubusercontent.com` **sí**
resuelven, por eso licencias, estrellas y `pushed_at` son de primera mano y **las fechas y
cifras regulatorias no lo son**.

**El hallazgo explotable, y es un defecto de conformidad, no una oportunidad de analítica:**
`IEEE 1366` no es una norma única en producción. Se reporta que **Alaska** (3 AAC 52.495)
adopta por referencia **IEEE 1366-2012** —y que las reglas estatales *prevalecen* sobre la
norma donde entren en conflicto— mientras **Nuevo México** (17.9.589 NMAC) incorpora las
definiciones de **IEEE 1366-2022**. **California** reporta bajo la Decisión CPUC **16-01-008**,
y los informes de SDG&E publican resultados **con y sin *major event days***. **Oregón**
(OAR 860-023-0111) exige calcular SAIDI, SAIFI y **MAIFI-E** del año anterior después del
31 de diciembre. A nivel federal se reportan a la **EIA** anualmente.

⇒ **Una sola implementación de SAIDI es no conforme en al menos uno de esos estados.** El
umbral de *major event day* (**TMED**, el método 2,5-beta) cambia entre ediciones, y el TMED es
**exactamente lo que decide si el peor día del año cuenta o no**. Un engagement multiestado que
trate «SAIDI» como un cálculo único **entrega un número inválido en la mitad de las
jurisdicciones**.

**Lo que NO se pudo establecer y se declara:** si algún estado cambió sus requisitos de reporte
en 2026. Se buscó y no apareció. **Hueco declarado, no cobertura.**

**Contexto de 2026 (secundario):** la **FERC** emitió el **2026-06-18** órdenes a **seis**
RTO/ISO para acelerar la integración de cargas grandes (centros de datos). Los generadores
siguen bajo normas obligatorias de **NERC** con *enforcement* de FERC. Se reporta una orden
ejecutiva de junio de 2026 (**EO 14409**) sobre riesgo cibernético habilitado por IA en
infraestructura crítica. **Y el dato que delimita el alcance de cualquier oferta agéntica:**
se reporta que **a agosto de 2026 ninguna comisión estatal de servicios públicos había
abordado específicamente la IA operativa de las utilities** (Foley Hoag) y que la guía de
**NERC trata la IA como soporte a la decisión, no como controlador autónomo de red**
(Deloitte). ⇒ **No hay permiso regulatorio para un agente que conmute; sí hay vacío para un
agente que calcule y documente.**

##### 985-NA — Oportunidades

- **985-NA-1 · Motor de indicador con la edición como parámetro.** El entregable no es «SAIDI»:
  es un motor donde **la edición de IEEE 1366 y la regla de TMED son configuración
  versionada por jurisdicción**, con el mismo conjunto de eventos produciendo el número de
  Alaska (-2012) y el de Nuevo México (-2022) **y la diferencia explicada**. Esto es
  **inconstruible a partir de un repo**: el único repo del planeta que nombra el indicador
  ([`Top-Dog/SAIDI-SAIFI-Calculator`](https://github.com/Top-Dog/SAIDI-SAIFI-Calculator)) tiene
  3 ★, es de 2018 y **no tiene licencia**.
- **985-NA-2 · Reconciliación «con y sin major event days».** SDG&E ya publica las dos
  versiones; el trabajo facturable es el **puente auditable** entre ambas: qué días se
  clasificaron como MED, con qué umbral, y qué pasa con el número si el umbral se recalcula.
  Es el análogo de la Receta 84 (reproducibilidad del número ya presentado) aplicado a
  continuidad.
- **985-NA-3 · Riesgo de interrupción por tormenta sobre base permisiva.** Hay sustrato MIT
  real y reciente: [`kylejones200/outage-prediction-…`](https://github.com/kylejones200/outage-prediction-and-reliability-analytics-storm-driven-outage-risk-prediction-and-long-term)
  (MIT, 2026-11-28) y [`adamslab-ub/…-Active-DNR-GRL`](https://github.com/adamslab-ub/Real-Time-Outage-Management-Active-DNR-GRL)
  (MIT, 29 ★). **El despacho de cuadrillas está sin licencia** ([`psahithireddy/storm-outage-dispatch`](https://github.com/psahithireddy/storm-outage-dispatch)),
  así que esa mitad se escribe.
- **985-NA-4 · Lo que no hay que prometer.** `vegetation management utility powerline` →
  **`total_count` = 0**. La gestión de vegetación —principal causa de interrupción en la
  región— **no tiene nada open source**. Es un proyecto desde cero o nada.

### Pase 25 (2026-11-30) — ACV y huella de carbono: la obligación llegó a su **primera fecha real** y el Noveno Circuito la partió en dos

- 🔴 **California SB 253 — la primera entrega ya ocurrió, hace 20 días.** El reglamento de **CARB**
  entró en vigor el **2026-10-12** tras la aprobación de la OAL, y los **primeros informes de
  Alcance 1 y 2 vencieron el 2026-11-10** (fecha ya prorrogada tres meses desde el objetivo
  anterior de agosto). **Para el año de reporte 2026 sólo se exigen Alcance 1 y 2.**
- 🔴 **Y el 2026-11-09, un día antes del vencimiento, el Noveno Circuito partió la ley en tres:**
  mantuvo en vigor el reporte de **Alcance 1 y 2**, **devolvió el Alcance 3 al tribunal de
  instancia**, y dejó en pie la suspensión de **SB 261**. **El Alcance 3 queda desplazado a 2027.**
  ⚠️ Una fuente describe el fallo como medida cautelar preliminar y **no** sentencia de fondo:
  se cita como **provisional**, no como régimen definitivo.
- ⚠️ **No verificado:** cuántas empresas presentaron efectivamente antes del 2026-11-10, y si
  aplica un requisito de aseguramiento en 2026 — las fuentes consultadas **se contradicen** y
  varias son anteriores al fallo del 9 de noviembre. No se usa como base de una promesa.
- **Origen del software: NA sigue escribiendo el motor.** `brightway2-*` (BSD-3) tiene desde 2026
  una entidad comercial titular del copyright (**Brightway Labs GmbH**), y los artefactos
  agénticos permisivos del plano son de autoría individual norteamericana y europea
  (`agent-carbon-tracker` MIT, `eco-router-mcp` MIT).
- **La forma del engagement en NA es distinta a la del resto del plano:** el cliente **ya entregó**
  Alcance 1 y 2 con hoja de cálculo y necesita (a) **reproducibilidad auditable** del número que
  presentó y (b) estar listo para Alcance 3 en 2027, que es donde el ACV deja de ser contabilidad y
  pasa a ser **modelado de cadena de suministro** — y por tanto donde entra `premise`/Brightway y
  el intercambio PACT. **La ventana es de 12 meses y la fecha ya existe.**

**Contexto regulatorio (verificado)**: el **18 de junio de 2026** FERC emitió *show-cause orders* a
seis operadores de red — **PJM, MISO, SPP, CAISO, ISO-NE y NYISO** — dándoles **60 días** para
defender o reformar sus marcos de interconexión de cargas grandes. **No se creó una regla nacional
única**: cada RTO/ISO mantiene su propio marco (ERCOT incluido). Reportes indican que los
datacenters pagarían el costo íntegro de las mejoras de red atribuibles a su interconexión.

- **Oportunidad 1 — "Large-load interconnection studies as a service"**: seis marcos regulatorios
  divergiendo a la vez es demanda de consultoría pura. Automatizar estudios de interconexión
  (load flow + escenarios + documentación regulatoria) con `pandapower`/`PyPSA` + `PowerMCP`.
- **Oportunidad 2 — Flexibilidad de carga de datacenters**: un estudio comisionado por Duke indica
  que cargas flexibles podrían evitar decenas de miles de millones en plantas nuevas. `vessim`
  simula exactamente esto (carbono + batería + PV on-site de datacenter).
- **Oportunidad 3 — Agentes de sistemas de potencia sobre base nacional**: `Power-Agent` (Harvard
  SEAS) y `EnergyPlus-MCP` (LBNL) son MIT/BSD y de origen estadounidense: hablan el idioma
  regulatorio y de laboratorio del cliente norteamericano.
- **Riesgo**: cumplimiento **NERC CIP** para cualquier cosa que toque el bulk electric system. Una
  afirmación que circula en blogs —que FERC exigiría modelos de IA "100 % transparentes"— **no pudo
  verificarse**: no citarla.


**Actualización del segundo pase (2026-11-20)** — fuentes secundarias (snippets de prensa; el fetch
directo de páginas falla en este entorno, ver nota de método al pie):

- **Referencia de producción que se puede citar**: **CAISO**, con **OATI**, tiene una arquitectura
  multi-agente ("Genie") **en entorno de producción** para **gestión de interrupciones (outage
  management)**, con **humano en el bucle**. La misma fuente describe la estrategia de CAISO en tres
  niveles: **Embed → Specialize → Customize**. Fecha aproximada: **agosto de 2026**. Es el caso de
  North America más cercano a "agentes en operación real de red", y el patrón que replica —humano
  validando la acción crítica— coincide con la regla de arquitectura de `compose/patterns.md`.
- **El expediente FERC siguió moviéndose**: hay cobertura del **10 de noviembre de 2026** sobre un
  "fast track de 60 días" para la conexión de datacenters de IA, continuación de las *show-cause
  orders* del 18 de junio. Además, FERC habría instruido a **PJM** a crear opciones de servicio de
  transmisión para **cargas co-localizadas que puedan limitar su retiro de energía de la red** — eso
  es exactamente el producto de flexibilidad de la Oportunidad 2, pero ahora con forma tarifaria.
- **Riesgo político nuevo, y es el que puede frenar un proyecto**: un informe de la **Electricity Law
  Initiative de Harvard** sostiene que los usuarios residenciales están **subsidiando** el costo de
  energía de los datacenters, y pide más supervisión de los contratos utility-datacenter. En el
  Congreso, el **Bipartisan American Affordability and Jobs Act of 2026** incluiría protecciones
  obligatorias al ratepayer; se reporta que FERC **no puede imponerlas** con la ley actual.
- **Lectura para una propuesta**: el discurso "aceleramos tu interconexión" ya tiene contrapeso
  político. El encuadre que resiste es **"demostramos que la carga no la pagan los hogares"**:
  trazabilidad de costo, atribución de refuerzos de red y evidencia auditable. Eso es trabajo de
  datos, y es facturable.


#### Actualización del tercer pase (2026-11-20)

- **El regulador federal se movió y creó trabajo facturable.** FERC emitió en **junio de 2026** un
  conjunto de órdenes dirigidas a los operadores regionales (PJM, ERCOT, SPP, MISO y otros) sobre
  interconexión de **cargas grandes**, en el expediente **RM26-4-000**. Las fuentes secundarias
  discrepan sobre si fijó reglas nuevas o exigió a cada operador explicar su plan: lo segundo es lo
  más repetido. Efecto práctico igual en ambos casos: **cada RTO tiene que producir y defender una
  metodología de estudio**, y eso es análisis, datos y documentación.
- **Precedente concreto de agentes en ese hueco**: AWS y **Duke Energy** presentaron *Agentic Grid
  Planning*, donde los agentes reducen la preparación de datos de los estudios de interconexión de
  **semanas a horas**, con el ingeniero tomando toda decisión final. Es exactamente la Receta 1 de
  esta KB, ya validada por un tercero — se puede citar como precedente, no como capacidad propia.
- **GE Vernova lanzó GridOS for Transmission (junio 2026)**: el espacio tiene producto propietario
  consolidándose. Competir de frente es caro; integrarse o complementar es más realista.
- **Señal de demanda**: se reporta que **78 % de las utilities de EE. UU.** despliegan al menos una
  aplicación de IA para gestionar la demanda de interconexión de datacenters.
- **Riesgo legislativo a vigilar**: el proyecto **DATA Act** crearía la figura de *consumer-regulated
  electric utility*, eximiendo de buena parte de la Federal Power Act a instalaciones totalmente
  desconectadas de la red. Es **propuesta, no ley**. Si avanzara, abre un mercado de diseño de
  sistemas aislados; no conviene presupuestar sobre ello todavía.

#### Actualización del cuarto pase (2026-11-20)

**El vacío regulatorio es, literalmente, el producto.** Un análisis jurídico de septiembre de 2026
(Foley Hoag) sostiene que la **Arizona Corporation Commission es la única comisión estatal** que ha
abierto un examen formal del despliegue de IA en el sector energético, y describe el resultado como
un *"regulatory vacuum"* para la IA operativa en la industria eléctrica. Al mismo tiempo:

- **FERC no tiene norma sobre IA operativa**, pero sí emitió órdenes de co-ubicación en PJM y
  **órdenes de *show cause* sobre grandes cargas a los seis RTO/ISO**.
- **NERC: estándares de carga computacional previstos para diciembre de 2026.**
- **NIST** desarrolla un *perfil de infraestructura crítica* para su AI Risk Management Framework,
  con la energía **identificada explícitamente como foco primario**.
- Al menos **cinco estados** tienen legislación pendiente sobre IA y energía en la sesión 2026.
- **EO 14409** (junio de 2026) instruye a las agencias a reforzar la infraestructura federal frente
  a riesgos habilitados por IA.

**Oportunidad 4 — Preparación para el perfil NIST de infraestructura crítica.** La secuencia es
inusualmente favorable: existe un marco (AI RMF), se está escribiendo el perfil sectorial, y no hay
todavía norma vinculante de FERC. Un cliente que llegue con gobernanza alineada al perfil antes de
que cierre, llega con ventaja y sin coste de remediación. El entregable —inventario de sistemas de
IA, clasificación de riesgo, trazabilidad de decisión, plan de pruebas— es consultoría pura y no
depende de que el perfil final cambie en los detalles.

**Oportunidad 5 — Siting de datacenter como herramienta consultable.**
[azmartone67/dchub-mcp-server](https://github.com/azmartone67/dchub-mcp-server) (MIT) publica un
*Data Center Power Index* diario sobre **300+ mercados**, expuesto por MCP. Tiene 3 ★ y es
irrelevante como producto; es relevante como **prueba de que el patrón funciona**. La pregunta
"¿dónde puedo enchufar 500 MW?" es la pregunta de 2026 en Norteamérica, y convertirla en una
herramienta que un agente consulta —sobre datos del cliente y de los seis ISO— es un encargo
delimitado y vendible.

⚠️ **Dato que no pudimos verificar**: un blog afirma mandatos NERC CIP-011/CIP-014 para sistemas de
IA en 2026. No se encontró fuente primaria. **No usar en una propuesta** sin consultar los dockets de
NERC/FERC directamente.

#### Actualización del quinto pase (2026-11-20)

**El regulador nombró a los operadores, y existe una librería BSD-3 que lee a todos.** El
2026-06-18 la FERC emitió *show-cause orders* bajo la §206 de la Federal Power Act a **seis
operadores regionales** —PJM, MISO, SPP, CAISO, ISO-NE y NYISO— cubriendo, según el anuncio, unos
200 millones de personas en más de 30 estados, a petición del Secretario de Energía. La coincidencia
operativa es el dato aprovechable: **esos seis, más ERCOT, son exactamente los siete ISO/RTO que
[`gridstatus`](https://github.com/gridstatus/gridstatus) (BSD-3-Clause, 456 ★) extrae con una sola
interfaz** (ver `repos/foundations.md`).

Matices que cambian el alcance de una propuesta:

- **No es una norma nacional.** La FERC actuó por órdenes, no por reglamento final: **no** se crea una
  regla única de interconexión para datacenters. Las fuentes secundarias **discrepan** sobre los
  plazos (unas hablan de 60 días para justificar o reformar tarifas, otras de informes a 30 días);
  tratar la fecha como indicativa.
- **ERCOT queda en gran medida fuera** de la jurisdicción de la FERC. Un alcance "EE. UU." que
  prometa homogeneidad regulatoria entre ERCOT y los demás es incorrecto.
- **El coste de conexión lo paga el datacenter**, incluidas las mejoras asociadas a su propia
  conexión, bajo el marco descrito.
- **NERC emitió una alerta de Nivel 3 en mayo de 2026** — la tercera en sus 58 años de historia — y
  la FERC le encargó desarrollar reglas de fiabilidad para **grandes cargas computacionales**, con
  recomendaciones finales previstas para finales de 2026.
- **DOE, septiembre de 2026:** 31 proyectos en 26 estados seleccionados en el programa **SPARK**
  (reconductorado acelerado y tecnologías avanzadas de transmisión).

**Oportunidad concreta, no genérica:** analítica de **cola de interconexión y de grandes cargas** para
los seis operadores nombrados. La base de datos es `gridstatus` (BSD-3), el dimensionado del recurso
en sitio es `REopt_API` (BSD-3 + marca), y la huella horaria es `open-grid-emissions` (MIT). Los tres
son nuevos en esta KB y los tres son de origen norteamericano.

**Reserva de método:** todo lo regulatorio de este bloque viene de fuentes secundarias (prensa
especializada, blogs jurídicos y notas de análisis). Las órdenes de la FERC y los expedientes de
NERC son las referencias autoritativas y **no se han podido abrir desde este entorno**. Sirve para
planear; no para firmar un compromiso de cumplimiento con fecha.

**Actualización del sexto pase (2026-11-20) — la postura regulatoria norteamericana ya tiene una frase operativa**

- **La NERC dice que la IA debe asistir la decisión, no actuar de forma autónoma.** Es el hallazgo
  regulatorio más accionable de este pase para North America. Convierte la tesis *human-in-the-loop*
  de esta KB (pase 3: sin `operatorfabric-core` una demo agéntica de red no es desplegable) en un
  **requisito de cumplimiento** y no en una preferencia de arquitectura. En una propuesta a una
  utility de EE. UU., la capa de aceptación humana trazable no se negocia: se presupuesta.
- **Reparto de competencias, para saber a quién se le responde**: FERC y NERC fijan los estándares de
  fiabilidad y podrían extender ese papel a activos de red habilitados por IA; el DOE lleva la
  iniciativa en IA del sector energético; el NIST aporta el marco. Deloitte añade recomendaciones de
  gobernanza, ciberseguridad y **recuperación de costes** con supervisión humana — ese último punto
  es el que decide si un proyecto de IA entra en la base tarifaria.
- **Legislación estatal: existe una serie documental para citarla.** El NCSL publica *AI in Energy*
  en partes (Parte 2: *Challenges*; Parte 3: *Legislative Landscape*). Los pases anteriores
  registraron "al menos cinco estados con legislación pendiente" sin fuente localizable; ahora la
  serie del NCSL es el sitio donde verificarlo antes de afirmarlo ante un cliente.
- **Tensión federal-estatal, y es un riesgo de proyecto real**: borradores iniciales de la OBBBA
  incluían una **moratoria federal sobre normas estatales de IA** de al menos diez años; su estado
  lo recoge el informe del NCSL. En paralelo, un *Ratepayer Protection Pledge* de la Casa Blanca
  (marzo de 2026) y las reglas estatales de utilities inciden ambos sobre **quién paga la red que
  consume el datacenter**. Para un encargo plurianual, la jurisdicción aplicable puede cambiar a
  mitad del contrato: conviene cláusula de revisión regulatoria.
- **Consolidación del lado del cliente**: la fusión **NextEra–Dominion por 67.000 M USD** estaba bajo
  revisión regulatoria de 180 días en Virginia, Carolina del Norte y Carolina del Sur. Una fusión de
  ese tamaño congela decisiones de compra de software durante la revisión y las libera en bloque
  después: es calendario comercial, no sólo noticia sectorial.
- **El dinero que mueve la demanda**: Microsoft, Amazon, Alphabet y Meta planeaban más de
  **600.000 M USD** de inversión en IA en 2026. Deloitte proyecta que las empresas de petróleo y gas
  dedicarán **la mitad de su gasto en TI a IA y IA generativa para 2029**.
- **Programa federal nuevo para esta KB**: la propia hoja de ruta europea cita la **"Genesis mission"**
  de EE. UU. como el esfuerzo estatal comparable al chino. No aparecía en ningún pase anterior; queda
  anotada para verificación primaria en el próximo.
- ⚠️ **Lo que la adopción real dice, y matiza todo lo anterior**: las encuestas describen un uso
  desigual — los casos **analíticos** se adoptan, la **automatización en campo** no, y las utilities
  se declaran cautelosas con los usos operativos avanzados hasta estabilizar sus cimientos de datos.
  S&P Global reporta inversión agresiva **con retornos mixtos** y dificultad para incrustar contexto
  de dominio en los flujos de IA. **Ese es exactamente el trabajo que se vende**: no el modelo, la
  ingeniería de contexto de dominio a su alrededor.

#### Actualización del séptimo pase (2026-11-20): la regulación puso fecha, y eso crea una ventana con vencimiento

Lo que cambia respecto al sexto pase es que las obligaciones dejaron de ser orientaciones y pasaron a
tener **plazo**. Eso convierte el trabajo de cumplimiento en demanda datable.

| Hecho | Fecha | Por qué es oportunidad |
|-------|-------|------------------------|
| La **FERC** emitió órdenes de *show cause* bajo la sección 206 de la Federal Power Act a los seis operadores regionales (PJM, MISO, SPP, CAISO, ISO-NE, NYISO) | **18 jun 2026** | Cada RTO debe justificar o reformar **cómo se conectan las cargas grandes**. Seis procesos regulatorios simultáneos, cada uno con necesidad de estudio técnico |
| La FERC ordenó a la **NERC** crear estándares de fiabilidad **exigibles** para datacenters | plazo **31 dic 2026** | Un estándar exigible con fecha es un programa de cumplimiento con presupuesto |
| La NERC emitió una **alerta de Nivel 3** — la tercera en sus 58 años de historia | **may 2026** | Señal de severidad: la fiabilidad dejó de ser un tema de planificación |
| Guía **CISA / NSA** para infraestructura crítica: zero trust, defensa en profundidad, **mínimo privilegio** | **may 2026** | Es la base normativa del patrón *el agente propone, el humano acepta* |
| **DOE** seleccionó 31 proyectos en 26 estados vía el programa **SPARK** | **sep 2026** | Financiación pública ya asignada, con socios ejecutores por definir |

**El número que dimensiona el mercado, y que no es de una consultora:** las *investor-owned utilities*
tienen **capex planificado de al menos 1,4 billones de USD hasta 2030** (reporte de abril de 2026),
más de **21 % por encima** del plan del año anterior, y **más de 30** de esas utilities citan
datacenters como principal motor de crecimiento. En PJM —que incluye el corredor de datacenters del
norte de Virginia— hay **95 solicitudes de ajuste de carga grande por ~54 GW** acumuladas hasta
noviembre de 2025.

**Dónde está el trabajo proponible, en orden de cercanía al dinero:**

1. **Analítica de cola de interconexión y cargas grandes.** Ya es la *Receta 21*. Las órdenes de la
   FERC la convierten en obligación de seis operadores a la vez. Precedente citable: **AWS con Duke
   Energy** lanzó *Agentic Grid Planning*, con agentes que reducen la preparación de datos de los
   estudios de interconexión **de semanas a horas**, con los ingenieros tomando la decisión final.
   Ese es exactamente el patrón *asiste, no decide* — y lo validó un hiperescalador con una utility.
2. **Programa de cumplimiento NERC para datacenters**, contra el plazo del 31 de diciembre de 2026.
3. **Curtailment y flexibilidad de carga como producto de red** (*Receta 4*): las órdenes de la FERC
   mencionan explícitamente cómo se curtailan las cargas grandes cuando la red está estresada y que
   los datacenters paguen el **100 %** de las mejoras de red que causan.

⚠️ **Límite jurisdiccional que cambia la propuesta:** las órdenes de la FERC **no cubren ERCOT**, la
red principal de Texas, que está en gran medida fuera de su jurisdicción. Una propuesta para un
cliente tejano no puede apoyarse en este argumento regulatorio; hay que reconstruirlo sobre las reglas
de ERCOT. No proponer lo mismo en Houston que en Richmond.


#### Actualización del octavo pase (2026-11-20): de la orden regulatoria a la factura, y quién la paga

Lo que el octavo pase añade a las órdenes de la FERC ya registradas es **la pelea distributiva que
viene detrás**, que es la que un cliente de utility tiene hoy en la agenda:

- **Lo que las órdenes de la FERC explícitamente no resolvieron**: no abordan la **escasez de
  capacidad de generación** y no aprueban ningún datacenter concreto. Son reforma de **tarifa de
  conexión**, no de oferta. Una propuesta que prometa "resolver la interconexión" sobre este
  argumento se queda corta en la mitad del problema.
- **El servicio minorista es competencia estatal.** Las comisiones estatales aprueban las tarifas
  minoristas con las que una utility sirve a un datacenter, y **varios estados están escribiendo sus
  propias tarifas de carga grande**. Consecuencia directa: *no hay una propuesta nacional de EE. UU.*
  — hay tantas como comisiones estatales. Es el mismo límite jurisdiccional que ya se registró para
  ERCOT, generalizado.
- **Proyecto de ley federal pendiente**: la *Bipartisan American Affordability and Jobs Act of 2026*
  contendría protecciones obligatorias al contribuyente; su §2107 instruiría a la FERC a que las
  utilities cobren a los datacenters la transmisión a **coste incorporado e incremental**. Brookings
  señala que **con la ley actual la FERC no puede imponer esas medidas**. ⚠️ Pendiente: no citar como
  derecho vigente.
- **Investigación de Harvard** sostiene que las utilities ofrecen **contratos especiales secretos** a
  datacenters y aprovechan huecos entre regulación federal y estatal para desplazar costes a la
  factura del consumidor común. Es el riesgo reputacional del cliente: una propuesta que incluya
  **trazabilidad y auditabilidad de la asignación de costes** se vende sola en ese contexto.

**Dato de adopción que conviene llevar a una reunión** (National Grid Partners, *2026 Utility
Innovation Survey*): la **fiabilidad de red superó al net zero** como preocupación principal del
sector —del 43 % al **73 %** de los líderes que la ponen en su top 3—; el **74 %** dice que el
crecimiento de carga por datacenters de IA ya afecta la fiabilidad; y el **78 %** declara estar
**desplegando u operacionalizando al menos una aplicación de IA** para gestionar la demanda de
interconexión. Ese 78 % es el número que convierte esta KB en oferta: el comprador ya decidió.

**Precedente citable nuevo:** **Emerald AI** (del portafolio de National Grid Partners) corrió un
piloto en el Reino Unido con **National Grid y NVIDIA** en el que software de IA recortó el consumo
de un datacenter durante estrés de red simulado **en más de un tercio y en menos de un minuto**. Es
el caso de *flexibilidad de carga como producto de red* (*Receta 4*) con nombres propios.

⚠️ **Contrapeso de IDC que conviene decir antes de que lo diga el cliente**: según Gaia Gallotti, la
barrera para escalar IA agéntica en operaciones centrales de energía **no es la tecnología sino el
entorno de datos**, más la escasez de perfiles y una cultura sectorial cautelosa. Eso reordena la
propuesta: **la primera fase es ingeniería de datos**, y conviene venderla como tal en lugar de
prometer agentes en producción en el trimestre uno.


#### Noveno pase (2026-11-20) — el vacío regulatorio es la oportunidad, y la oferta abierta contra el plazo es cero

**El dato más vendible de la región: hay un vacío regulatorio declarado y un plazo encima.**

- **Ningún regulador estatal ha abordado la IA operativa de utilities.** Según el análisis de
  **Foley Hoag** (septiembre de 2026), al **agosto de 2026 ninguna comisión estatal de servicios
  públicos** había tratado específicamente la IA *operativa* de una utility. La **Arizona
  Corporation Commission** es la única que abrió un examen formal y está recabando datos de uso de
  IA de las utilities. La fuente lo llama literalmente un **vacío regulatorio**.
- **Y a la vez hay fecha límite.** Los estándares de **carga computacional de NERC** están
  previstos para **diciembre de 2026** (guía de NewGen Strategies & Solutions). NERC también estaría
  desarrollando estándares de IA en operación del sistema de potencia, con foco en ciberseguridad y
  **supervisión humana**.
- **FERC ya actuó por la vía de la carga, no de la IA**: órdenes de co-ubicación en PJM y órdenes de
  *show cause* sobre grandes cargas a los RTO/ISO.
- **Orden ejecutiva EO 14409 (junio de 2026)**: instruye a las agencias a atender riesgos
  habilitados por IA sobre infraestructura crítica (citada por Foley Hoag).
- **NIST** desarrolla un perfil de infraestructura crítica para su **AI RMF**, con energía como foco
  primario.
- **Estados y Congreso (NCSL)**: al menos **20 estados** con proyectos pendientes de ciberseguridad
  e infraestructura crítica; propuesta de **Colorado** que ata incentivos fiscales a datacenters a
  **certificaciones de eficiencia**; en el Congreso se discutió una **moratoria de 10 años** a las
  normas estatales y locales de IA.
- **Nueva York (NY PSC)**: orden del **17 de septiembre de 2026** con presentaciones debidas el
  **16 de noviembre de 2026**.
- **Dinero público al modelo de red**: el DOE financia **GridFM 2.0 con 11,5 M USD** para modelos de
  IA de planificación de red (vía Coherent Market Insights), y Avangrid amplía su uso de IA.

**La oportunidad, dicha con precisión.** El cruce de las dos primeras viñetas es el servicio: el
cliente tiene que demostrar cumplimiento ante un estándar que llega en diciembre de 2026, y **no
hay regulador que le haya dicho cómo**. Este pase midió además que **la oferta abierta contra ese
plazo es cero**: `"NERC CIP"` devuelve 573 repos y **ninguno es del sector** (lo único adyacente es
`argonne-citadel/grid-stix`, GPL-3.0, 2 ★). El expediente de cumplimiento es **trabajo de
consultoría facturable, no un repo que forkear** — exactamente lo que sostiene la *Receta 29*.

**Participación de mercado, con la dispersión de siempre:** North America ≈ **36 %** (openPR) y
**38,6 % en 2026** (Coherent Market Insights). Dos cifras para la misma región y el mismo año: citar
adopción, no tamaño (T8).

⚠️ **Precisión que conviene no perder:** el proyecto **GridFM 2.0 del DOE** y la organización
GitHub [`gridfm/*`](https://github.com/gridfm) (Apache-2.0, ya catalogada) **no se verificaron como
la misma cosa** en este pase. Son adyacentes por nombre y por tema; no afirmar la relación en una
propuesta sin comprobarla. Y del lado abierto hay un límite real: `gridfm-graphkit` **no publica
checkpoint preentrenado** — se entrena, no se descarga.


### Actualización del décimo pase (2026-11-20) — North America

**Hallazgo de oferta que cambia el posicionamiento en esta región.** Nueve pases construyeron la
tesis T2 ("los operadores de red se volvieron proveedores de open source") sobre casos **europeos**:
RTE (`Grid2Op`), Alliander (`power-grid-model`, `openstef`, `s4casting`), la familia LF Energy. La
consecuencia implícita era que el stack abierto de la energía es de origen EMEA y, por licencia,
**MPL-2.0** — copyleft por archivo.

**Norteamérica tiene su propia capa institucional y es más permisiva**: `epri-dev` (**59 repos**,
dominante **BSD-3-Clause**), `GridProtectionAlliance` (**66 repos**, dominante **MIT**, los diez
principales con push de noviembre de 2026) y el portafolio energético de `sandialabs` (**30 repos**,
BSD-3/MIT bajo un preámbulo de contrato DOE). Son ~125 repos que esta KB tenía catalogados con tres.

**Lo que habilita en una propuesta norteamericana**, y es una ventaja comercial concreta: se puede
ofrecer una base de **marca blanca** sin la obligación de MPL de liberar el motor modificado. Para un
cliente de utility que quiere producto propio, **BSD-3 de EPRI/Sandia y MIT de GPA son mejores
términos que MPL-2.0 de LF Energy.** Ver `repos/foundations.md` y **T47**.

**Contexto regulatorio añadido (fuentes secundarias, concordantes):**

- **Vacío regulatorio formal, con una excepción nombrada.** Según análisis de Foley Hoag, la
  **Arizona Corporation Commission es la única comisión estatal** que ha abierto un examen formal
  sobre el despliegue de IA en el sector eléctrico. El resto es ausencia de guía, no prohibición —
  lo que convierte el **expediente de justificación** en el entregable, no el modelo.
- **EO 14409 (junio de 2026)** instruye a las agencias a reforzar la infraestructura frente a
  riesgos cibernéticos habilitados por IA. Se suma al plazo de **diciembre de 2026** de los
  estándares de carga computacional de NERC que esta KB ya rastrea (Receta 29).
- **El DOE anunció ~11,5 M USD** para desarrollar **foundation models de IA para planificación de
  redes eléctricas**. Es financiación pública dirigida exactamente a la categoría que esta KB
  catalogó en el cuarto pase (`PowerFM`, `gridfm-*`) y clasificó como vía de **evaluación**, no de
  producción. Un cliente puede ahora apuntar a dinero público concreto para ese piloto.
- **Cuota de mercado**: las consultoras sitúan a Norteamérica en **~38,6 % del mercado global de IA
  en energía en 2026**. Como todas las cifras de este documento, es estimación de consultora: útil
  para dimensionar relativamente, no para firmar.

**Oportunidad nueva — "el lado del activo de campo está vacío".** Este pase midió con ocho consultas
que las cuatro categorías que una utility norteamericana compra primero **no tienen base open source
mantenida**: mitigación de riesgo de incendio/PSPS (**cero** repos del sector en tres ángulos de
consulta), salud de transformador por DGA (lo mejor: **MIT, 18 ★, 2022**), capacidad de alojamiento
de DER (**MIT, 7 ★, 2022**) e inspección de línea por visión (YOLO académicos de 34-37 ★, el de
145 ★ **sin licencia**). Es el perfil de demanda alta con oferta inexistente: **trabajo a medida y
por eso facturable**, y hay que presupuestarlo como desarrollo, nunca como integración. Ver
`repos/trending.md` (pase 10, Gap 3) y **T48**.



### Actualización del undécimo pase (2026-11-20) — North America

**La regulación federal nombró la categoría, y la oferta abierta que la implementa es de un TSO
noruego bajo MIT.** Entre las prioridades críticas que FERC publicó en **enero de 2026** figura, con
esas palabras, *"advanced demand response, **dynamic line ratings**, and emerging cybersecurity
technologies at the operational level"*. Esta KB había abierto el frente del "activo de campo" en el
pase 10 con ocho consultas y cuatro ceros — **y no había buscado DLR**. Existe:
[`statnett/linerate`](https://github.com/statnett/linerate) (MIT, CIGRE TB 601 + TB 207 + IEEE 738,
push 2026-11-20).

**Oportunidad concreta:** una oferta de DLR en la que las **ecuaciones no se escriben** —están
implementadas, trazables y referidas a la página del estándar— y lo facturable es telemetría
meteorológica, integración con el EMS y validación. Se puede defender ante un cliente citando a la
vez el estándar (CIGRE TB 601) y la prioridad del regulador (FERC, enero 2026).

**El contexto de demanda, actualizado con los movimientos de 2026:**

- **FERC, 18 de junio de 2026:** órdenes de *show cause* a los **seis** operadores regionales (PJM,
  MISO, SPP, CAISO, ISO-NE, NYISO), con 60 días para justificar o reformar las tarifas de conexión de
  grandes consumidores y 30 días para informar cómo garantizarán generación suficiente. ⚠️ **No crea
  una regla nacional de interconexión**: varias fuentes secundarias lo presentaron como regla final y
  eso es inexacto — fueron órdenes de *show cause*.
- **Detrás del medidor:** ~**48 GW** de capacidad propuesta de centro de datos con generación
  *behind-the-meter* a principios de 2026, frente a menos de 2 GW a finales de 2024. El límite de
  *netting* de PJM se presentó en febrero de 2026 y FERC lo aceptó en junio.
- **Coste y riesgo tarifario:** los centros de datos pagan su interconexión; el reparto del coste de
  transmisión sigue abierto. Un informe de la *Electricity Law Initiative* de Harvard Law sostiene que
  hay contratos especiales opacos que trasladan coste a la factura doméstica. Los reguladores
  estatales mantienen la tarifa minorista y varios estados están escribiendo **clases tarifarias de
  gran carga** propias.
- **Prioridad declarada por las *utilities*:** una encuesta de National Grid Partners sitúa la
  fiabilidad entre las tres primeras prioridades para el **73 %** de los encuestados, frente al 43 %
  en 2025. Y el **54 %** señala la **incertidumbre regulatoria** como su principal preocupación para
  desplegar IA agéntica.
- **Despliegue agéntico con cifra citable:** en **Duke Energy**, agentes de IA redujeron la
  preparación de datos para estudios de interconexión *de semanas a horas*, **con los ingenieros
  tomando todas las decisiones de ingeniería finales**. Esa última cláusula es la que hace el caso
  proponible en un sector regulado: es el patrón "humano autoriza" que el pase 9 ya identificó.
- Lanzamientos 2026 del lado vendor: **GE Vernova GridOS for Transmission** y **Delta Energy QORTEX**.

⚠️ **Dispersión de mercado, otra vez:** para IA agéntica en energía y *utilities* en 2026 las cifras
van de **~0,87 B USD** (Mordor) a **4,8 B USD** (Fact.MR) — un factor **5,5×** en el mismo año.
Consistente con la nota de método de este documento: **citar adopción y mandato regulatorio, no
tamaño de mercado.** Fact.MR sí aporta un reparto utilizable: **operación de red = 34 %** de la
demanda.

### Actualización del duodécimo pase (2026-11-20) — North America

**El dato regulatorio del año, con fecha y con instrumento: el 18 de junio de 2026 la FERC emitió
órdenes de *show cause* bajo la Sección 206 de la Federal Power Act a los seis operadores regionales
—PJM, MISO, SPP, CAISO, ISO-NE y NYISO— sobre cómo se conectan a la red las cargas grandes, es decir
los datacenter de IA.**

Qué exige y qué queda abierto:

- **Plazos: las fuentes se contradicen y hay que tratarlo como tal.** Una dice **60 días** para
  justificar o reformar las tarifas que rigen la conexión de datacenter, y **30 días** para informar
  de cómo garantizarán generación suficiente. Otra describe un único plazo de 30 días. **Citar el
  instrumento (órdenes del 18 de junio de 2026, §206 FPA), no el plazo**, mientras no se consulte el
  documento primario.
- **Asignación de costes: hay consenso en lo básico.** El datacenter paga **íntegramente** las mejoras
  de interconexión directamente atribuibles a su propia conexión, en vez de repartirlas entre la base
  de clientes. **Lo que sigue abierto** —y es donde se van a pelear los casos— es el reparto de las
  mejoras de *transmisión* entre el datacenter y los clientes existentes.
- **No es una regla nacional.** Las órdenes **no cubren ERCOT** (Texas), que queda en su mayor parte
  fuera de la jurisdicción de la FERC. Cualquier propuesta que hable de "regulación federal de cargas
  grandes en EEUU" tiene que excluir Texas explícitamente.
- **Antecedente de la cadena de mando:** el procedimiento arranca de una instrucción del Secretario
  de Energía Chris Wright a la FERC en **octubre de 2025** para que considerase acelerar la
  interconexión de cargas grandes.
- **Fiabilidad, con fecha límite dura:** en **julio de 2026** la FERC ordenó a la **NERC** crear
  estándares de fiabilidad **exigibles** para datacenter antes del **31 de diciembre de 2026**.
  (Fuente de menor autoridad; verificar contra NERC.) Esta fecha ya dirigía la **Receta 29** y queda
  reconfirmada.
- **Texas por vía legislativa, no regulatoria:** la **SB6** obliga a las cargas grandes a **recortar
  consumo durante emergencias de red**. En un modelo de ERCOT citado en el análisis, la respuesta de
  demanda **eliminó el deslastre forzoso en todos los escenarios probados**, con **menos del 5 % de
  la demanda del datacenter** a lo largo de **86 horas**. Es la cifra más útil del pase para vender
  flexibilidad: el coste de la flexibilidad necesaria es pequeño y acotado.
- **Capa estatal:** las comisiones estatales aprueban las tarifas minoristas con las que las
  utilities sirven al datacenter, y **varios estados ya están escribiendo tarifas de carga grande con
  clase de tarifa específica para hiperescala**. Es donde se decide el caso de negocio real, cliente
  por cliente.

**Oportunidad para Globant, concreta y con calendario:** los procedimientos contenciosos que siguen a
las órdenes tienen intervinientes con intereses opuestos (hiperescalares, utilities, defensores del
cliente, reguladores estatales) y **todos necesitan análisis cuantitativo de cola de interconexión y
de adecuación de generación** en plazos de 30–60 días. Eso es la **Receta 21** (analítica de cola de
interconexión) y la **Receta 29** (cumplimiento NERC), y la ventana de la segunda **se cierra el 31
de diciembre de 2026**.

**Lado open source de la región en este pase:** sin novedades institucionales. El barrido del pase 10
(`epri-dev`, `GridProtectionAlliance`, `sandialabs`) sigue siendo la cobertura buena, y el único
añadido es `ahmedelshazly27/opendss-mcp-server` (MIT, 4 ★), de autor individual, sobre OpenDSS de
EPRI. Se busca y no aparece **código abierto de ORNL para `Grid-Orch`** (arXiv 2605.12728), que
sería la pieza MCP más completa de distribución si se liberase: **36 herramientas en once
categorías** sobre OpenDSS, con dashboard QSTS. Hoy es un paper, no un cimiento.

#### Actualización del decimotercer pase (2026-11-20)

**Estado de ejecución de las órdenes de FERC de junio de 2026** — la KB ya registraba las órdenes;
lo nuevo es que **han empezado a producir expedientes concretos**, que es lo que crea trabajo:

- **MISO presentó revisiones tarifarias ante FERC el 28 de agosto de 2026** (expediente
  **ER26-3650**) para fijar requisitos de fiabilidad en la interconexión de **cargas grandes**.
  Un expediente abierto con número es un punto de entrada verificable, no una tendencia.
- Las órdenes exigieron a cada operador **justificar o reformar su tarifa de carga grande en 60
  días** y presentar **informe de adecuación de generación en 30 días**.
- El reparto de costes que se consolida: **el datacenter paga íntegro el refuerzo de red atribuible
  a su propia interconexión**. Eso convierte el *estudio de interconexión* en una pieza de
  negociación económica, no sólo técnica.
- **ERCOT queda en gran medida fuera de la jurisdicción de FERC**: Texas —uno de los mercados de
  datacenter más activos— **no** se rige por estas órdenes. Un encargo de EE. UU. no es un encargo
  homogéneo: hay que preguntar el mercado antes de prometer el marco.
- FERC pidió además considerar **"tecnologías alternativas de transmisión"** y mayor acomodo a la
  generación **detrás del medidor** (*behind-the-meter*).

⚠️ *Fuentes secundarias (prensa sectorial y blogs jurídicos). El expediente ER26-3650 y los textos
de las órdenes no se han leído en la fuente primaria de FERC. Verificar antes de citar un número
ante cliente.*

**Consecuencia directa de la corrección de licencia de este pase, y es específicamente de North
America:** **OpenADR es el protocolo de referencia de respuesta a la demanda de esta región**, y
esta KB afirmaba que su versión 3.0 no tenía implementación abierta licenciada. Era falso
(T45 derogada). **La capa 3.0 está disponible y es permisiva** —`openleadr-rs` (Apache-2.0 OR MIT),
`ElaadNL/openadr3-client` (Apache-2.0) y `eclipse-volttron/volttron-openadr-ven` (Apache-2.0, de
origen **North America**, PNNL)— de modo que una propuesta de agregador de respuesta a la demanda en
esta región **ya no tiene que ofrecerse sobre 2.0b ni presupuestar una reimplementación**. Es el
cambio de posición comercial más concreto que produce este pase.

### Actualización del decimocuarto pase (2026-11-21) — North America

**El hallazgo de la región es que el regulador escribió la regla de arquitectura que esta KB ya
exigía en sus recetas.** La guía de **NERC** sobre IA en el sistema eléctrico establece que la IA
debe funcionar como **herramienta de apoyo a la decisión (*decision-support*), no como controlador
autónomo**. Esa frase es exactamente la restricción que la Receta 46 de esta KB expresa como *"el
texto de razonamiento nunca llega al actuador"*.

Por qué importa comercialmente, y es un cambio de discurso: hasta este pase el *human-in-the-loop*
se vendía como **buena práctica de ingeniería**. Con la guía de NERC encima de la mesa pasa a ser
**la lectura del regulador de referencia de la región**. El argumento deja de ser "conviene" y pasa
a ser "es lo que espera NERC". Un diseño agéntico que escriba en el lazo de control en NA ya no es
sólo arriesgado: es **contrario a la guía publicada**, y conviene decirlo así en un SOW.

#### El contador de actividad regulatoria que NA no tenía

Los pases anteriores registraron que NA **no tiene contador de expedientes** y que por eso el
trabajo en la región es *advisory-shaped*. Eso se corrige en parte: la **NCSL** (National Conference
of State Legislatures) publica una serie **"AI in Energy"** (abril de 2026) cuya **Parte 3 es el
panorama legislativo** y la **Parte 2 los desafíos**. Es un **seguimiento estado por estado** de la
legislación de IA aplicada a energía, que es precisamente el instrumento que faltaba: en NA la
actividad regulatoria **no está en un registro federal, está en 50 legislaturas estatales**, y hay
quien las cuenta.

- Documentos localizados: `AI-in-Energy-Part-2-Challenges-web.pdf` y
  `AI-in-Energy-Part-3-Legislative-Landscape-web.pdf` (dominio `documents.ncsl.org`).
- La serie recoge además la **moratoria federal propuesta** sobre reglas estatales de IA que figuró
  en borradores iniciales de la ley presupuestaria de 2025, y que habría limitado la autoridad
  estatal y local **al menos 10 años**. No se aprobó en esa forma: **no presentarla como vigente.**
- ⚠️ **Snippet-sourced.** Ambos PDF se identifican por título y nombre de archivo; no se han leído
  desde este entorno. Ver la nota de instrumento del pase.

#### La cifra física citable de la región

**EIA** (consumo eléctrico total de EE.UU., miles de millones de kWh):

| Año | Consumo | Δ |
|-----|---------|---|
| 2025 | 4.195 | — |
| 2026 | 4.268 | +1,7 % |
| 2027 | 4.391 | +2,9 % |

Es una **proyección oficial, no una estimación de consultora**, y por eso es la cifra preferible
para abrir una conversación en NA — del mismo modo que esta KB prefiere citar adopción antes que
tamaño de mercado. Los datacenters de IA son el principal motor del incremento.

**Morningstar DBRS** añade el ángulo que le interesa a una utility: *la adopción de IA es nueva para
las autoridades regulatorias*, que ahora deben **evaluar la inversión en IA que las utilities
proponen**, no sólo revisar el desembolso de capex. Eso describe un entregable concreto y vendible:
**el expediente que justifica una inversión en IA ante el regulador tarifario** — no el modelo, el
expediente.


#### Actualización del decimoquinto pase (2026-11-21) — North America

**El hallazgo regulatorio es una distinción, y es la que decide la forma del encargo:** la FERC está
interviniendo la IA **por el lado de la carga**, no por el de la operación. Lo que ha hecho es
**ordenar a NERC que redacte reglas de fiabilidad para la integración de grandes cargas
computacionales** —centros de datos de IA y minería de criptoactivos— con **objetivo de cierre a
finales de 2026**; las propuestas en borrador salieron a comentario público en agosto y las
recomendaciones finales van a la FERC antes de fin de año. ⚠️ Fuentes secundarias (análisis
sectorial y blogs de cumplimiento); **no verificado contra documento primario de FERC o NERC desde
este entorno**.

> **La FERC no ha emitido guía específica sobre IA operativa de la utility.** Esa es la frase
> comercialmente relevante. Significa que en NA el trabajo de **agentes en operación sigue sin
> regulación propia**, y por tanto es **de forma asesora** —exactamente el mismo patrón que la KB
> hermana de automotive midió para NA (sin lista enumerada de alto riesgo y sin contador de
> expedientes). Lo que **sí** tiene fecha es la **interconexión de la carga grande**: ahí hay un
> plazo de 2026 y, con él, una ventana con vencimiento.

**El gancho de cumplimiento que necesitaba la receta 47.** Dos afirmaciones concurrentes, ambas
secundarias y ambas ⚠️ **sin verificar contra los documentos de NERC**:

- **NERC CIP asume un sistema de control operado por humanos** y **no aborda agentes autónomos**.
- Una herramienta de IA que toca un **BES Cyber System categorizado hereda las obligaciones de ese
  sistema**.

Si la segunda se sostiene, es el argumento de venta entero del expediente auditable: la pregunta del
cliente deja de ser "¿puedo usar IA?" y pasa a ser "¿qué obligaciones hereda lo que acabo de
conectar?", que es una pregunta de **alcance y evidencia** —el tipo de entregable que esta KB ya
tiene recetado. Verificar contra NERC primario es el **open item 15-R1**.

**Despliegues con nombre** (⚠️ todos de guía de práctica o material de proveedor, no de la utility):

- **Duke Energy** — planificación de red **agéntica** sobre AWS; se reporta que la preparación de
  datos para estudios de interconexión bajó **de semanas a horas** en 2026. La misma fuente advierte
  que sus cifras de reducción de cortes vienen de **automatización de red, no de IA**: no cruzar los
  dos números.
- **National Grid** — acuerdo de IA operativa con **Air Space Intelligence** para localización de
  DER, mapeo de cortes y despliegue de almacenamiento.

**La frontera de arquitectura, ahora también como guía de práctica de NA.** Los agentes **no entran
en la zona de control** —SCADA, EMS, funciones de control de ADMS, despacho DERMS, automatización de
subestación, PLC y sistemas de seguridad—: **sin herramienta, sin credencial y sin ruta de red**,
credenciales de sólo lectura por defecto y rutas de revocación explícitas. Tercera vía independiente
que llega a la misma frontera (ver `agents/trending.md`, pase 15).

**Primera oferta abierta permissiva de origen NA que engancha con el expediente CIP.** Hasta este
pase, la receta 47 no tenía **ninguna** pieza permisiva norteamericana:

- [`idaholab/CIEMAT`](https://github.com/idaholab/CIEMAT) — MIT, *Cyber-Informed Engineering
  Microgrid Analysis Tool*, **Idaho National Laboratory**.
- [`idaholab/CIEBAT`](https://github.com/idaholab/CIEBAT) — MIT, el equivalente para baterías.
- [`maxoliverbr/eia-api-ts`](https://github.com/maxoliverbr/eia-api-ts) — MIT, wrapper de la **EIA
  API v2** construido **para uso agéntico**: la pieza de acceso al dato público federal.
- [`mzy2240/ESA`](https://github.com/mzy2240/ESA) — Apache-2.0, automatiza PowerWorld desde Python.

*Cyber-Informed Engineering* es el marco con el que se argumenta ciberseguridad de OT ante el
regulador, y que venga de un laboratorio nacional con licencia MIT lo hace citable en una propuesta.

### Actualización del pase 16 (2026-11-24) — North America

**La normalización llega antes que la regulación, y escribe la restricción de arquitectura.**

El **NIST** desarrolla un **Trustworthy AI in Critical Infrastructure Profile** del AI RMF, dirigido
a operadores de infraestructura crítica, cuyas necesidades declaradas son **comportamiento
determinista, explicabilidad, degradación elegante y operación a prueba de fallos**. Hay una
*community of interest* abierta a comentarios. Para esta KB es la primera vez que la restricción que
sostiene desde el pase 1 aparece en **un borrador de organismo de normalización** y no en el análisis
de un consultor.
⚠️ **Estado del borrador no verificado** y **ninguna fuente lo vincula a la Genesis Mission**
(ítem 16-R1). Cobertura secundaria.

**El gancho comercial se desplaza.** La FERC **sigue sin emitir guía sobre IA operativa de utility**;
su actividad está en el lado de la demanda. Lo nuevo y fechado:

- **Junio de 2026: órdenes de *show cause* sobre grandes cargas a los seis RTO/ISO.** La FERC actúa
  sobre **cómo se conectan y se tarifan las cargas computacionales**, no sobre cómo se opera la red
  con IA.
- **Estándares de carga computacional de la NERC: vencimiento diciembre de 2026** — consistente con
  el «cierre a finales de 2026» que esta KB registró en el pase 15.
- **Deloitte** sostiene que la guía de la NERC trata la IA como **herramienta de apoyo a la decisión,
  y no como controlador autónomo**, con la supervisión humana en el centro. Cuarta confirmación
  analítica, ahora de una Big Four, de que **el producto vendible en NA es advisory-shaped**.
- **Legislación estatal (NCSL):** al menos **cinco estados** con proyectos de ley sobre IA y energía
  en la sesión de 2026. **Colorado y Virginia** proponen **atar incentivos fiscales de centros de
  datos a certificaciones de eficiencia energética** — es decir, convertir la eficiencia en
  **requisito documental**, que es trabajo de expediente.
- **Brookings:** un proyecto de permisos de 2026 instruiría a la FERC a cobrar a los clientes de
  centros de datos de IA **el coste incorporado y el coste incremental** del servicio de transmisión.

**Genesis Mission y los laboratorios nacionales como canal.** Más de **5.000 M USD** anunciados
(julio de 2026), con la **American Science and Security Platform** uniendo los **17 laboratorios
nacionales** del DOE, supercomputadores y datasets federales. **MOU NIST–DOE Office of Science de
agosto de 2026**; el NIST canaliza parte por sus **Centers for AI in Manufacturing and Critical
Infrastructure** (asociación público-privada con **MITRE**), e incluye un **AI Economic Security
Center** para acelerar **agentes de IA de detección y remediación de ciberamenazas**, con las **redes
eléctricas explícitamente en su alcance**.
⚠️ Una fuente observa que **el impacto del acuerdo sigue sin demostrarse**. Es un canal de
financiación y de credibilidad, no un cliente.

**Oportunidad concreta, por orden de madurez:**
1. **Expediente de conformidad contra el perfil NIST** (receta 55): los cuatro requisitos del perfil
   son auditables y el cliente no tiene cómo demostrarlos hoy. Se vende antes de que el perfil se
   publique, porque el borrador ya dice qué va a pedir.
2. **Expediente de carga computacional** para el plazo NERC de diciembre de 2026 y las órdenes de
   *show cause* de la FERC: es un trabajo de datos y documentación, no de control.
3. **Certificación de eficiencia de centro de datos** en Colorado y Virginia, atada a incentivo
   fiscal: tiene una contraparte que paga y una fecha.

⛔ **No citar `micro-ark.com`** (afirma que la FERC exige trazas de auditoría de IA «100 %
transparentes»): no verificable contra fuente primaria y contradictorio con el resto.

### Actualización del pase 17 (2026-11-24) — North America

**La fecha accionable del trimestre: los estándares de *carga computacional* de la NERC vencen en
diciembre de 2026.** El pase 15 registró que la FERC había ordenado a la NERC escribir reglas de
fiabilidad para **grandes cargas computacionales** con cierre a finales de 2026. Este pase lo fecha:
**diciembre de 2026**, es decir **el mes que viene**. Y la FERC emitió además **órdenes de gran
carga a los RTO/ISO en junio de 2026**. Para el estudio esto es una ventana de expediente, no una
tendencia: cualquier cliente con un centro de datos en interconexión tiene una obligación
documental con fecha, y la obligación es **de carga**, no de operación con IA.

**Lo que sigue sin existir, y es la buena noticia del posicionamiento:** la FERC **no ha emitido
guía sobre IA operativa de *utility***. El marco que sí avanza es de **normalización**, no de
regulación: el **NIST** desarrolla un *Trustworthy AI in Critical Infrastructure Profile* del AI RMF
que una fuente jurídica de este pase espera que se convierta en **estándar de facto** de la
operación energética estadounidense, y que **nombra energía** como foco. Es la **segunda fuente
independiente** sobre ese borrador (cierre parcial del ítem 16-R1) y mantiene la forma comercial que
esta KB viene recetando para NA: **trabajo con forma de asesoría y de expediente, no de control**.

**Capa legislativa estatal, nueva en esta KB.** La **NCSL** (*National Conference of State
Legislatures*) documenta que **al menos cinco estados** tienen legislación pendiente sobre IA y
energía en la sesión de **2026**, y que **Colorado y Virginia** tramitan proyectos sobre **eficiencia
energética de centros de datos**. En el plano federal, los proyectos del 119.º Congreso varían
mucho, incluyendo alguno que impondría **requisitos de generación propia** a las empresas de centros
de datos; y un proyecto de *permitting* de 2026 instruiría a la FERC para que las *utilities*
**cobren a los clientes de centros de datos de IA los costes de transmisión** (Brookings).

> **Lectura comercial de NA, afinada.** El dinero regulatorio de NA está **en el lado de la carga**
> (interconexión, coste atribuible, eficiencia del centro de datos, fiabilidad de gran carga), no en
> el lado de la operación con IA. El producto que se vende aquí es **el expediente**: estudio de
> interconexión, atribución de costes, y cumplimiento de un estándar NIST que todavía no es
> obligatorio pero que conviene anticipar. Duke Energy (planificación agéntica en AWS, estudios de
> interconexión de semanas a horas) sigue siendo el precedente a citar.

**Oferta abierta nueva para NA en este pase, y es sustancial.** El núcleo de optimización de red del
sector es **de origen norteamericano** y entra hoy en la KB: `lanl-ansi/*` (Los Alamos),
`Sienna-Platform/*` y `NatLabRockies/PRAS`. Eso da a un *engagement* de NA un stack de
planificación, adecuación y dinámica con **licencias permisivas**, con una condición que hay que
poner por escrito en la propuesta: **dos repos de `lanl-ansi` imponen indemnidad al licenciatario
frente al Gobierno de EE. UU.**, y uno de ellos, `InfrastructureModels.jl`, es la **dependencia
común** de la familia (T73/T74). Preferir **Sienna** (BSD-3 limpio) como base.

⚠️ `micro-ark.com` volvió a aparecer en el barrido de NA de este pase y **sigue descartado** (T71):
sus afirmaciones sobre cumplimiento NERC CIP de la IA no se verifican contra fuente primaria y
contradicen al resto de las fuentes sobre la ausencia de guía de la FERC.
⚠️ Todo lo regulatorio de esta actualización es **secundario de calidad jurídica o institucional**
(Baker Botts, NCSL, Brookings, NewGen), no texto primario: los *open items* **15-R1** (NERC) y
**16-R1** (NIST) siguen abiertos.


### Actualización del pase 18 (2026-11-24) — North America

**Lo que esta región tiene y nadie había inventariado: el acceso a datos de modelo meteorológico más
traccionado del mundo abierto, y es MIT.**

- [blaylockbk/Herbie](https://github.com/blaylockbk/Herbie) — **MIT** (1.078 B), **801 ★**, 148
  forks, *push* 2026-11-17. Descarga **HRRR, RAP, GFS, GEFS e IFS** desde NOMADS de la NOAA y desde
  los *NODD partners* (AWS, Google, Azure). Es el repo con más tracción de toda la capa meteorológica
  y **no estaba en una KB con 555 direcciones**. Para un *engagement* norteamericano de forecasting
  renovable, es el primer `pip install` de la arquitectura.
- **El bloque corporativo de modelos es todo Apache-2.0 y todo de esta región**:
  [NVIDIA/physicsnemo](https://github.com/NVIDIA/physicsnemo) (**3.475 ★**),
  [NVIDIA/earth2studio](https://github.com/NVIDIA/earth2studio) (1.255 ★),
  [NVIDIA/earth2mip](https://github.com/NVIDIA/earth2mip) (257 ★),
  [google-research/weatherbench2](https://github.com/google-research/weatherbench2) (650 ★) y su
  sucesor [weatherbenchX](https://github.com/google-research/weatherbenchX) (277 ★),
  [neuralgcm/neuralgcm](https://github.com/neuralgcm/neuralgcm) (1.041 ★) y
  [google-deepmind/graphcast](https://github.com/google-deepmind/graphcast).

**La oportunidad, y es de integración, no de modelo.** Norteamérica concentra el cómputo, los modelos
y los datos abiertos de esta capa. Lo que **le falta** está medido:

| Hueco medido | Evidencia | Qué vende un estudio |
|--------------|-----------|----------------------|
| **Evaluación de pronóstico de *potencia*** (no de atmósfera) | [SolarArbiter/solarforecastarbiter-core](https://github.com/SolarArbiter/solarforecastarbiter-core), el marco financiado por el DOE, **MIT y dormido desde 2023-05-22**; `-dashboard` 2023-05-01; `-api` 2024-05-21. `weatherbench2`/`weatherbenchX` están vivos pero evalúan **atmósfera**, no MW | **La región tiene los modelos y los datos y dejó caducar su marco de evaluación.** Un arnés de evaluación de pronóstico de potencia, con las métricas que el ISO acepta, es un entregable con hueco verificado |
| **Orquestación agéntica sobre NWP** | Techo de **25 ★** en 69 repos (`agent weather forecasting llm`) | Los modelos están hechos; decidir **qué modelo correr, con qué condiciones iniciales y cuándo el conjunto está demasiado disperso para recomendar** no está publicado por nadie |
| **Riesgo de incendio / vegetación para utility** | Techo de **17 ★**; los motores viven dentro de WRF-Fire y de código de investigación de NCAR | Desarrollo a medida con componentes sueltos (`NCAR/fire-indices` MIT, `NCAR/fire_behavior` Apache-2.0), **no** integración de una vertical existente. Presupuestar como desarrollo |

**Encaje con la tesis regulatoria que esta KB ya sostiene.** Las órdenes de *show cause* de la FERC
del 18 de junio de 2026 a los seis operadores (PJM, MISO, SPP, CAISO, ISO-NE, NYISO) sobre
interconexión de **grandes cargas** —ya inventariadas en esta KB— desplazan el trabajo billable del
pronóstico de **generación** al pronóstico de **carga**. La capa que este pase abre sirve a los dos:
las mismas condiciones meteorológicas que mueven la generación renovable mueven la demanda de
climatización, y es el mismo cubo de datos.

⚠️ **Advertencia de propuesta específica de esta región.** El modelo más citado en material comercial
norteamericano es `microsoft/aurora` (1.049 ★, código **MIT**). Su propio README nombra *«critical
infrastructure operations»* entre los riesgos de uso consecuente y declara que el código *«has not
been developed nor tested for non-academic purposes»*. **No ponerlo en una propuesta de operación de
red** (T80). El sustituto permisivo y sin esa advertencia es `graphcast` (código Apache-2.0, pesos
**CC BY 4.0**) o la familia `anemoi` de ECMWF.

### Actualización del pase 19 (2026-11-24) — North America

**La superficie de revisión regulatoria se corrió al *cost recovery*, y la restricción de
arquitectura recibió su cuarta confirmación independiente.**

- **Lo nuevo y lo más vendible: el regulador ya no sólo revisa el capex, revisa la inversión en IA.**
  Según análisis de **Morningstar DBRS**, las autoridades regulatorias deben ahora *«mirar más allá
  de la revisión del desembolso de capex»* para evaluar las inversiones en IA que las *utilities*
  proponen. Eso convierte el expediente de recuperación tarifaria en un **entregable**: una utility
  que quiere poner IA en base tarifaria necesita justificarla ante la comisión estatal, y eso es
  documentación de método, trazabilidad de datos y evaluación — no un modelo. Encaja exactamente con
  el perfil «asesor, no controlador» que esta KB sostiene para NA desde el pase 12.
- **Cuarta confirmación de la restricción de arquitectura, y la primera por vía de consultora:**
  la guía de **NERC** trata la IA como **herramienta de apoyo a la decisión, no como sistema
  autónomo** (vía Deloitte). Las tres anteriores fueron el criterio propio de esta KB, NERC directo
  (pase 14) y la medida de mercado de la IEA (23 % en tiempo real). **Cuatro fuentes no equivalentes
  coinciden**: en NA no se vende control autónomo, se vende asistencia con registro de auditoría.
- **Marco legislativo, con nombre y dividido en partes:** la **NCSL** (Conferencia Nacional de
  Legislaturas Estatales) publica una serie de tres partes *«AI in Energy»* —entre ellas
  *Legislative Landscape* y *Challenges*— cuyo hallazgo central es que la política federal de IA
  aborda la energía **sólo indirectamente**, incentivando la adopción de IA en todos los sectores.
  También registra que un **moratorio federal de 10 años** sobre normas estatales de IA figuró en
  borradores iniciales del paquete de reconciliación de 2025 y habría invadido la autoridad estatal.
  ⚠️ **No fue promulgado**: citarlo como riesgo histórico de borrador, nunca como derecho vigente.
- **Demanda, con cifra de la agencia:** la **EIA** proyecta consumo eléctrico de **4.195 TWh (2025)
  → 4.268 TWh (2026) → 4.391 TWh (2027)**, con los centros de datos de IA como motor principal.
  Es una serie de la propia agencia federal, el tipo de número que esta KB prefiere al informe de
  consultora.

⚠️ **Fuentes de este bloque: NCSL, Morningstar DBRS, Deloitte, EIA y KPMG vía `WebSearch`,
**todas a nivel de fragmento**. Los dominios `documents.ncsl.org`, `morningstar.com` y `iea.org`
**no son alcanzables desde esta sesión** (fuera de los dominios permitidos de red). Se registran
como **listadas en búsqueda y sin verificar**, igual que esta KB hizo con arXiv en el pase 15 —
nunca como bibliografía. Ítem abierto **19-R2**.

### Actualización del pase 20 (2026-11-28) — North America

**Plano del pase: programación hidrotérmica bajo incertidumbre** (SDDP, operación de embalses,
pronóstico de afluencias). Virgen por grep de control sobre 13 términos independientes
(`SDDP` 0, `hydrothermal` 0, `NEWAVE` 0, `DECOMP` 0, `embalse` 0, `predespacho` 0, `caudal` 0,
`streamflow` 0, `inflow` 0, `msppy` 0, `pywr` 0, `InfrastructureSystems` 0,
`stochastic dual dynamic` 0) mientras `Sienna` ya aparecía 24 veces: **la plataforma estaba, su
extensión hidráulica no.** Mismo defecto de vocabulario que `Lanelet2` en automotive.

**EL HALLAZGO REGULATORIO MÁS ÚTIL DE NA ESTE PASE ES UNA AUSENCIA, Y ESTÁ FECHADA:**
a **agosto de 2026 ninguna comisión estatal de servicios públicos (PUC) se había pronunciado
sobre el uso de IA *operacional* por parte de las propias utilities** (NCSL, *AI in Energy —
Part 3: Legislative Landscape*). Esto es lo contrario de un vacío comercial: significa que
**no hay un mostrador de presentación (filing counter) que obligue a una metodología**, así que
el cliente elige la suya — y la elige una sola vez. Es la configuración en la que un estudio
define el estándar de facto en lugar de cumplir uno ajeno. Regla de venta: **en NA no se vende
el deadline, se vende la auditabilidad de un método que todavía nadie te está exigiendo.**

**Lo que sí está fechado y mueve dinero:**

| Instrumento | Fecha | Qué obliga | Lectura comercial |
|---|---|---|---|
| Órdenes FERC a seis RTO/ISO | jun-2026 | Acelerar e integrar grandes consumidores (data centers) | La cola de interconexión se vuelve un problema de *optimización*, no de trámite |
| Orden Ejecutiva 14409 | jun-2026 | Endurecer infraestructura crítica frente a riesgos habilitados por IA; *clearinghouse* de ciberseguridad IA | Atribuida a prensa secundaria — **no se localizó el texto primario**, se publica como ATRIBUIDA-NO-VERIFICADA |
| Estándares de fiabilidad NERC (vía FERC) | vigente | Obligatorios para generadores | 5.ª confirmación de que NERC trata la IA como *decision support*, no control autónomo |
| Retiros de capacidad ~11 GW | 2026 | Mayormente carbón y gas | Menos margen térmico = el valor del agua almacenada sube |

**Suministro abierto en NA, y el dato de proceso importa más que la fila:**
el ecosistema **Sienna** (ex NREL) es BSD-3-Clause y es la base NA del plano —
`Sienna-Platform/PowerSimulations.jl`, `PowerSystems.jl` (ambas `LICENSE` de 1.588 B,
sha256_12 `605ca9ab8b34`, **byte-idénticas**) y `Sienna-Platform/HydroPowerSimulations.jl`
(1.535 B, `501cc6710f68`, 14★, push 2026-11-07). También NA:
`SOLARIS-JHU/DFL-UPHES` (MIT, 8★, 2026-09-16), *decision-focused learning* para programación
day-ahead de bombeo hidráulico subterráneo — el único repo del plano que acopla aprendizaje y
decisión en una sola pérdida.

**GAP 546, DÉCIMA OBSERVACIÓN, Y LA PRIMERA CON PRUEBA DE SHA A ESCALA DE ORGANIZACIÓN:**
la organización **se renombró `NREL-Sienna` → `Sienna-Platform`**. `git` sigue el renombre y la
API de búsqueda no: `user:NREL-Sienna` devuelve `total=1` **sin error alguno** (la variante
silenciosa, la peor) mientras `user:Sienna-Platform` devuelve `total=33`. Probado con HEAD
byte-idéntico en dos repos: `PowerSimulations.jl` → `26dce9bc84d55c5289e22d7c6ae7c967c8e57f44`
en **ambos** nombres; `HydroPowerSimulations.jl` → `560c70274f2a14de5c3fae85bd1f3bb8996d8580`
en ambos. **Consecuencia, y conviene decirla con precisión porque la primera lectura de este pase fue
equivocada: esta KB ya estaba en el nombre nuevo.** Un pase anterior inventarió
`Sienna-Platform/PowerSystems.jl` (373★) y `Sienna-Platform/PowerSimulations.jl` (319★) con
estrellas y push medidos el 2026-11-18/20, así que **no hay dato viejo que corregir**. El daño del
renombre fue otro y fue de *método*: las sondas de este pase se escribieron contra
`user:NREL-Sienna`, recibieron `total=1` sin error y por eso **la extensión hidráulica
`HydroPowerSimulations.jl` pareció no existir** — cuando el inventario ya tenía a sus dos
hermanas. `git ls-remote --symref` responde liveness + rama por defecto + renombre en una llamada,
y es lo que destapó la discrepancia.

### Actualización del pase 21 (2026-11-29) — North America

**El acceso a la energía también es un segmento norteamericano, y esta KB no lo tenía.** Veintiún
pases trataron NA como mercado de utility establecida. Existe un segmento de electrificación
remota con presupuesto federal propio y fechado:

- **DOE Office of Indian Energy, «Unleashing Tribal Energy Development»: ~US$50 M**, cierre de
  postulación **24-jul-2026**, descrito por la propia oficina como **la mayor inversión única de
  su historia**. Financia planificación y desarrollo de proyectos de escala comunitaria y de gran
  escala. *Planificación* es una categoría elegible explícita — es decir, el entregable de este
  plano es financiable, no un subproducto.
- **C-MAP 2026** (*Community Microgrid Assistance Partnership*, Office of Electricity): hasta
  **US$3,5 M** para fortalecer micro-redes en regiones remotas; convocatoria **cerrada**, con
  anuncio de adjudicatarios en **otoño 2026**. Tribus elegibles.
- Casos nombrados: **Unalakleet Microgrid Optimization** (Alaska) en el webinar de mayo 2026 de la
  oficina, y **San Carlos Apache** (750 kW PV + controlador de micro-red + almacenamiento).
- **GAO-24-106278** inventaría los programas federales disponibles para micro-redes tribales,
  incluidas aldeas nativas de Alaska. Es el mapa de financiamiento, publicado por el auditor.

**La lectura comercial:** NA no compra «acceso a la energía», compra **optimización de micro-red
remota con expediente para un programa federal**. Es el mismo entregable del resto del plano —un
plan defendible— con el revisor cambiado: aquí el revisor es un programa de subsidio, no un
ministerio ni un banco multilateral.

**Y empalma con la restricción de arquitectura que esta KB sostiene desde el pase 14:** la
revisión regulatoria de NA ya se movió «más allá del desembolso de capex» para evaluar inversiones
de IA (Morningstar DBRS, pase 19) y NERC trata la IA como **soporte a la decisión, no sistema
autónomo**. Un plan de electrificación remota es, por construcción, soporte a la decisión con
humano en el lazo. **Quinta confirmación independiente**, y la nueva viene de la encuesta
**L.E.K. de feb-2026**: la adopción es mayor en **funciones analíticas** que en **automatización
de campo**. Esta capa es analítica.

**Gap medido, no silencio:** no se encontró material 2026 sobre electrificación en la **Nación
Navajo** ni en **Puerto Rico** en esta sesión, pese a buscarlos por nombre. Ambos son candidatos
obvios del segmento. Se declara como hueco de búsqueda, **no** como ausencia de necesidad.

### Actualización del pase 22 (2026-11-29) — North America

**La comunidad solar es un segmento que esta KB no tenía, y su dinámica es la inversa de la
europea: contracción nacional con crecimiento concentrado en pocos estados.**

- **Wood Mackenzie / CCSA**: **+12 % en 2026** y luego una **contracción media del 5 % anual hasta
  2030** si no aparecen programas estatales nuevos. Es la primera vez que esta KB registra un
  segmento energético en contracción estructural en NA.
- **Concentración**: **Nueva York e Illinois fueron el 68 % de la capacidad de 2025.**
- **El esquema de compensación es el producto, y no es net metering simple.** Nueva York compensa
  vía **VDER** (*Value of Distributed Energy Resources*, el «value stack»); **Illinois** está
  limitado a **virtual net metering** porque la capacidad del *Adjustable Block Program* se agotó;
  **Maryland** transiciona de NEM 1.0 (retail completo) a **NEM 2.0** con compensación menor por la
  *Utility RELIEF Act*; **Virginia** amplió *shared solar* en **+525 MW** en territorio Dominion y
  **+50 MW** en Appalachian Power por ley de 2026; **Maine** retrocedió por recortes legislativos a
  su *net energy billing*; **Connecticut** propone un programa focalizado en clientes de bajos
  ingresos.
- **Volumen regulatorio**: el *50 States of Solar* del NC Clean Energy Technology Center contó
  **284 acciones de política en tres meses** en **45 estados + DC + Puerto Rico** (Q2-2026), con
  comunidad solar entre los temas más frecuentes; el Q3-2026 habilitó *meter socket adapters* e
  integración de almacenamiento.

**La lectura comercial, y conecta con el hallazgo de vertical de este pase:** el entregable no es
el panel sino la **administración de suscriptores y créditos de factura bajo reglas que cambian por
estado** — es decir, CRM + facturación + asignación, exactamente la arquitectura de **OptimCE**
(Apache-2.0). **Pero el motor de cálculo no se reusa**: Europa reparte con *clave de reparto* sobre
período de 15 minutos, NA acredita con **VDER / NEM** sobre tarifa. Se reusa el modelo de datos y
el expediente; se reescribe la liquidación. Decirlo al revés es lo que rompe una propuesta.

**Reconfirmación, 6.ª vez por un camino nuevo:** un segmento cuya economía la fija el regulador
estado por estado es un segmento donde el entregable es el **dossier** (método, linaje, evaluación),
no el modelo — la misma conclusión que trajeron la recuperación tarifaria (Morningstar DBRS), la
guía NERC de IA como soporte a la decisión, el 23 % de la IEA y la encuesta L.E.K.


### Actualización del pase 23 (2026-11-30) — North America · eólica marina: el mercado lo define hoy el **litigio**, no la subasta

**Ninguna subasta de áreas desde enero de 2025.** El plano marino estadounidense en 2026 no se lee
en resultados de licitación sino en expedientes judiciales.

- **22-dic-2025:** BOEM emitió **órdenes de paralización** a cinco proyectos en construcción —
  Vineyard Wind 1, Revolution Wind, Coastal Virginia Offshore Wind, Sunrise Wind y Empire Wind. El
  fundamento declarado fue de **seguridad nacional**: interferencia de radar (*clutter*) señalada
  por el Departamento de Guerra.
- **Principios de feb-2026:** los tribunales dictaron **medidas cautelares contra las cinco
  órdenes**, y los cinco proyectos continuaron. Un tribunal declaró además **ilegal** la moratoria
  de permisos.
- **10-ago-2026:** un tribunal concedió a **BOEM** su propia solicitud de **reconsiderar la
  aprobación** del proyecto Atlantic Shores. En **oct-2026** la administración presentó mociones en
  varios litigios pidiendo devolver aprobaciones a la agencia.
- **Compra de salida de concesiones:** el Departamento del Interior reembolsaría **≈US$3.900 M**
  bajo acuerdos de terminación de concesiones existentes (informe de sep-2026).
- **Permisos de águila:** la administración **reanudó** la emisión de permisos *eagle take* para
  instalaciones eólicas — señal de sentido contrario dentro del mismo expediente.

**La lectura para Globant, y es incómoda pero es la honesta:** en NA el riesgo dominante de un
proyecto marino **no es técnico ni de recurso, es administrativo y reversible por vía judicial**.
Un banco de cribado de diseño (Receta 76) **no cubre ese riesgo**. Lo que sí tiene demanda en este
contexto es lo que esta KB sabe hacer: **trazabilidad de supuestos y de versiones de modelo** —
quién calculó qué, con qué versión, bajo qué supuesto y en qué fecha— porque es exactamente lo que
se pide cuando una aprobación se reabre y hay que reconstruir el expediente técnico años después.

⚠️ **Limitaciones declaradas:** las fuentes son análisis jurídico y servicios de investigación del
Congreso, no las resoluciones primarias; **el estado procesal cambia mes a mes** y varias fuentes
son inconsistentes entre sí en fechas. Antes de usar cualquiera de estas fechas en un entregable,
verificar contra el expediente judicial vigente. No se adoptó ninguna cifra de capacidad perdida
ni de empleo, porque las que aparecieron proceden de partes interesadas.

### Actualización del pase 24 (2026-11-30) — North America · **el continente que escribe el software es el que está cerrando las plantas**

**La capacidad se contrae y el dato es de fuente oficial.** La EIA sitúa la capacidad operable de
EE. UU. en **~18,2 millones de b/cd al 2026-01-01**, tras una caída neta de **250.000 b/cd durante
2025** (−1 % interanual). El bruto fue mayor: los dos cierres grandes retiraron **~400.000 b/d** y
ampliaciones menores compensaron el resto.

| Activo | Capacidad | Qué pasó | Cuándo |
|--------|-----------|----------|--------|
| LyondellBasell Houston | 263.776 b/cd | Fin de operaciones de refino; la capacidad de la Costa del Golfo cayó ~3 % | marzo 2025 |
| Phillips 66 Los Ángeles | 138.700 b/cd | Cese de producción de combustibles; **−5 % de la capacidad de PADD 5** | 4T 2025 |
| Valero Benicia (California) | 145.000 b/d | ⚠️ **Estado en conflicto entre fuentes**: una dice cierre completado en abril 2026, otra lo describe como *idled*. Se registra como conflicto, no se resuelve | 2026 |

Las dos primeras instalaciones representaban **~17 % de la capacidad de refino de California** antes
de cerrar (fuente secundaria). La Costa Oeste es la más expuesta porque **las conexiones por
oleoducto limitadas dificultan reemplazar capacidad perdida con suministro de otras regiones**.

🔴 **Y AQUÍ ESTÁ LA INVERSIÓN DEL PLANO (T114): Norteamérica es, con diferencia, el mayor
**productor de software** de este plano y a la vez el que **retira activos**.** Las piezas de región
documentada por bytes de licencia son todas de aquí: **IDAES** (consorcio DOE: UC/LBNL, Sandia,
CMU, West Virginia), **Cantera** (Caltech), **BioSTEAM** (University of Illinois), **RMG-Py** (MIT).
Es financiación pública de laboratorio nacional produciendo infraestructura de ingeniería de proceso
**permisiva y distribuible**, en el momento en que la base industrial doméstica que la motivó se
reduce.

**La oferta que se deriva, y es específica de NA:** el cliente aquí no pide capacidad nueva, pide
**exprimir la que queda y documentar el cierre de la que se va** — reconciliación de balances en
unidades envejecidas, re-certificación de desempeño tras *revamp*, y expedientes de
desmantelamiento. `IDAES` + `thermo` + `Cantera` cubren eso y **se pueden distribuir al cliente**,
que es justamente lo que un simulador propietario con licencia por asiento no permite.

**Reconfirmado sin cambios:** NERC sigue tratando la IA como **herramienta de apoyo a la decisión y
no como controlador autónomo de red** — relevante aquí porque el control avanzado de procesos
quedó medido en **cero real** (T121), así que la propuesta honesta en NA es analítica y de
expediente, no de lazo cerrado.



#### 985-M-NA — El desvío y los servicios auxiliares tras **RTC+B** (pase 27, 2026-12-01)

> ⚠️ **GRADO DE FUENTE.** Todo el bloque regulatorio de este pase es **secundario**. **No se leyó
> un solo texto regulatorio primario:** `eepublicdownloads.blob.core.windows.net` (el PDF del
> *ENTSO-E Balancing Report 2026*) da **ENOTFOUND** por el proxy — **sexto pase consecutivo con
> este defecto de red**, como `climate.ec.europa.eu`, `fda.gov`, `rsa.ie` y `eur-lex.europa.eu`
> en pases anteriores. **`github.com` y `raw.githubusercontent.com` SÍ resuelven**, y por eso
> licencias, bytes, estrellas, forks y `pushed_at` **son de primera mano**. Donde las fuentes
> discrepan **se imprime la discrepancia en vez de resolverla.**

**El cambio estructural ya ocurrió y es la base de cualquier propuesta en ERCOT: RTC+B entró en
servicio a medianoche del 4 al 5 de diciembre de 2025** (aviso propio de ERCOT **M-F110525-04**).
Lo que cambió:

- El mercado en tiempo real **co-optimiza energía y servicios auxiliares cada 5 minutos**. Antes
  los auxiliares se compraban en el *day-ahead* y esa capacidad quedaba fuera del tiempo real.
- **Se eliminó el ORDC** (adder de escasez de energía) y se sustituyó por **ASDC**, adders sobre
  los precios de los auxiliares ⇒ **un generador en reserva ya no cobra escasez por estar
  disponible**.
- **ECRS pasó de 2 h a 1 h** de duración exigida, y **SCED lee el estado de carga telemetrado**
  de la batería en cada despacho de 5 minutos.
- Comportamiento inicial reportado: los precios DA de auxiliares **se dispararon tras el
  arranque y volvieron hacia niveles normales**, con una **prima DA sobre RT que persiste**.

**Dos pistas legales separadas, y confundirlas arruina un alcance:** se reporta que **FERC actuó
en junio de 2026 mediante ÓRDENES a sus seis RTO/ISO** (PJM, MISO, SPP, CAISO, ISO-NE, NYISO)
**en lugar de una regla federal** — y **ERCOT está en gran medida fuera de la jurisdicción de
FERC**. Una fuente anterior esperaba regla final en junio-2026: **las fuentes se contradicen
sobre si hubo regla u órdenes, y se imprime así.** Bajo **FERC Order 2222** las agregaciones de
DER —demanda respondible incluida— deben poder competir en energía, capacidad y **auxiliares**.

**Cifras de grandes cargas que NO se pueden citar como una sola:** se reporta
**>438 GW** de solicitudes de interconexión de gran carga (~**90 %** datacenters) **y también**
**198 GW sólo en el 1T-2026** con **86 GW en revisión**; y un **crecimiento de demanda real de
datacenters del 15,5 %** entre enero-2025 y enero-2026. Se reporta además una **pausa de
aprobaciones para energizar datacenters de IA de ≥75 MW**. **La PUCT aprobó PGRR145 «Batch Zero»
el 2026-06-18, vigente en su mayor parte desde 2026-07-11.** **La dispersión ES el dato.**

**La oportunidad, y es de aritmética no de datos:** la capa de datos de NA está bien servida por
**MCP permisivos nacidos este año** (`kardashev-mcp` MIT con **LMP, colas y grandes cargas de
ERCOT**; `inframaporg/mcp` MIT con precios de nodo; `wattlas-mcp` MIT con **moratorias locales y
expedientes citados**). Lo que **no** existe es la capa de liquidación: `ERCOT ancillary`
devuelve **8 repos y exactamente UNO permisivo**
([`mpc-bess-ercot`](https://github.com/ThibaudCambronne/mpc-bess-ercot) MIT, 2 ★), y el estudio
público del impacto de RTC+B sobre precios de liquidación
([`rayliu-energytrading/ERCOT-RTC-B-Study…`](https://github.com/rayliu-energytrading/ERCOT-RTC-B-Study-and-LMP-Price-Forecasting-Model-))
tiene una **licencia MIT truncada con puntos suspensivos literales y sin titular** ⇒ **inusable**
(ver T137). **Un engagement de ERCOT post-RTC+B empieza sin base de código reutilizable para la
pieza que importa.**

**Límite duro que se escribe en la portada:** la guía **NERC** trata la IA como **soporte a la
decisión, no como controlador autónomo de red** (ya registrado en esta KB). **Ninguna propuesta
de este plano oferta un lazo cerrado sobre despacho ni sobre oferta vinculante.**

#### Pase 29 (2026-12-03) — North America · almacenamiento geológico: **la autoridad del permiso cambió de manos siete veces y el software del expediente sigue sin existir**

La oportunidad en NA de este plano no es tecnológica: es **jurisdiccional**. El
permiso Class VI del programa UIC es el documento que habilita inyectar CO2, y
quién lo revisa ha cambiado siete veces. **Colorado obtuvo la primacía de la EPA
por regla final de octubre de 2026, efectiva el 12 de noviembre de 2026**: la
ECMC pasa a ser autoridad de permiso y *enforcement*, **salvo en tierras
indígenas, donde la EPA la retiene**. Es el **séptimo** estado, tras Luisiana,
Virginia Occidental, Wyoming, Arizona, Dakota del Norte y Texas. La EPA conserva
supervisión federal bajo la Safe Drinking Water Act, y la primacía **no aprueba
ningún proyecto**: cambia quién revisa y fiscaliza.

**Por qué eso es un mercado.** Siete autoridades distintas revisando el mismo
tipo de expediente técnico producen **siete criterios de suficiencia**, y ninguna
publica un validador. El operador multiestado necesita un expediente que sea
defendible ante la autoridad que le toque. Colorado, además, **no tiene aún pozos
Class VI activos**: un permiso emitido por la EPA y otro proyecto en revisión
técnica que **se traslada a la ECMC** — es decir, hay expedientes vivos cambiando
de revisor ahora mismo.

⚠️ **PRECISIONES QUE EVITAN VENDER DE MÁS:** (a) Utah figura como aprobación
**propuesta** el 2026-10-29 y **no localicé decisión final** — no es primacía
vigente; (b) las fuentes discrepan un día sobre el anuncio de Colorado (12 vs 13
de octubre) y **no leí el Federal Register**.

**Contexto de demanda, que es el que paga.** FERC ordenó el **18 de junio de
2026** a seis RTO/ISO mejorar y acelerar la integración de grandes consumidores
como centros de datos; los hiperescalares anunciaron **más de 600.000 M USD** de
inversión en IA sólo para 2026; y se prevé retirar **~11 GW** de capacidad en
2026, mayormente carbón y gas. Para el plano importa por una razón concreta: el
CCS es la vía por la que una planta térmica existente puede seguir operando bajo
presión de demanda de IA. ⚠️ Una lectura de agosto de 2026 indica que **ninguna
comisión estatal de servicios públicos había abordado específicamente la IA
operativa en utilities** — el vacío regulatorio es del lado de la IA, no del CCS.

**Capa abierta medida en NA:** el único repo del plano que toca el expediente es
[asw84/Permit2Plume](https://github.com/asw84/Permit2Plume) (MIT, **0★**), y
reconstruye un expediente de la EPA en lugar de producirlo. La herramienta de
referencia del DOE/NETL, `NRAP-Open-IAM`, **no está en GitHub** (404 en
`ls-remote`): vive en GitLab y en el EDX de NETL bajo petición por correo.
#### 🆕 Pase 30 (2026-12-04) — North America · el certificado horario: **la norma que lo haría obligatorio fue rechazada por quienes tendrían que aplicarla**

**El hecho que ordena la región, y es contraintuitivo.** El **GHG Protocol** —el estándar de
contabilidad que usan de facto todas las grandes corporaciones— sometió a consulta pública dos
cambios en su guía de Alcance 2 que convertirían el certificado horario en obligatorio: **matching
horario** (aplicable siempre que se usen instrumentos contractuales por el método basado en
mercado) y **deliverability** (que el certificado proceda de la región de red donde se consume).
**Ambas fueron rechazadas por la mayoría de los consultados.**

| Propuesta | Respuestas | Resultado reportado |
|---|---|---|
| *Matching* horario | **909** | **~70 % apoyo escaso o nulo** (otra fuente lo resume como ~22 % de apoyo medio) |
| *Deliverability* | **875** | **59 % en contra** (otra fuente: ~30 % de apoyo) |

Matices que sí constan: se contemplan **exenciones para organizaciones pequeñas**, **perfiles de
carga** y una **implantación por fases** como medidas de viabilidad, y el horario **no se exigiría**
cuando se usa un factor de emisión de mezcla residual. **Las dos propuestas siguen sobre la mesa** y
**la guía actual sigue vigente** hasta que se publique y sea aplicable la nueva.
⚠️ **Fechas en conflicto entre fuentes:** una indica cierre de consulta el **31-ene-2026**; otra
refiere una consulta en **Q2 2027** y una norma ISO conjunta en **Q4 2028**. **No cotizar ninguna
como firme.**

**El otro vector, el fiscal, sí mantiene el horario pero con la puerta más estrecha.** El crédito
**45V** de hidrógeno limpio: reglas finales de **3-ene-2025**, que **ampliaron dos años** la
transición respecto a la propuesta (de 2028 a **2030**) y exigen **matching horario desde 2030 para
todas las instalaciones**, **sin cláusula de derecho adquirido** para las que entren en servicio
antes. La contabilidad horaria sólo se puede usar si la **media anual** del proceso no supera
**4 kg CO2e/kg H2**. Y la **OBBB (4-jul-2025)** movió el inicio de construcción de 1-ene-2033 a
**1-ene-2028**.

**Mercado (rango con alcance nombrado, según la regla de esta KB).** El mercado REC de EE. UU. se
estima en **~5,5 MM USD en 2026** (GMI), con demanda de **cumplimiento ~3,6 MM USD en 2025** y
demanda **voluntaria proyectada a ~5 MM USD en 2035**. En el reparto global, Fortune Business
Insights sitúa **NA segunda con ~10 MM USD en 2026**. **No son comparables entre sí: distintas
bases y definiciones.**

**Suministro abierto de la región: es el más vivo del plano.**
[`singularity-energy/open-grid-emissions`](https://github.com/singularity-energy/open-grid-emissions)
(**MIT**, 96★, **31 ramas y 0 de bot**, commit 2026-12-03) produce generación y **emisiones
horarias** de las redes estadounidenses — es el insumo sin el que un certificado horario no se
convierte en una cifra de Alcance 2 defendible. Y
[`wattcarbon/open-eac-alliance`](https://github.com/wattcarbon/open-eac-alliance) (**Apache-2.0**),
el repositorio de metodologías de M&V **del lado de la demanda** (baterías, electrificación,
respuesta de demanda, eficiencia), **está ARCHIVADO** desde ~2026-11.

**Oportunidad para Globant en NA**: la decisión que el cliente tiene **hoy** no es «implantar
horario», es «**cuánto me cuesta estar preparado para una norma que puede no llegar**». Se vende
**Receta 98** (contabilidad que emite la cifra anual y la horaria en paralelo, con el régimen
declarado) y, para quien ya tiene 45V en juego, la ruta horaria obligatoria de 2030 **sin derecho
adquirido**, que es la única fecha firme de la región.


#### 🆕 Pase 31 (2026-12-04) — North America · el punto de recarga como punto de venta: **el deber está escrito con un número exacto, el sector está 3,1 puntos por debajo de él, y no hay software que lo calcule**

**El deber, con su número y su mecánica.** **23 CFR 680** (regla final NEVI, Federal Register
2023-02-28) obliga a que **cada puerto** de carga financiado con fondos del Título 23 mantenga
un **uptime medio anual superior al 97 %**, y la mecánica es la parte difícil: **se calcula
mensualmente sobre los doce meses previos** (ventana móvil), y **permite descontar** cortes de la
red eléctrica, vandalismo y mantenimiento programado. Las fuentes secundarias discrepan sobre la
**cadencia de reporte** (una dice trimestral vía §680.112, otra lo describe como fichero
trimestral con prueba de las exclusiones) y sobre si la ventana es móvil o de año natural:
**esa discrepancia se declara, no se resuelve**, porque el texto del eCFR no se pudo leer en este
pase (ver hueco de canal).

**La brecha, medida contra el propio número.** El índice de Paren sitúa la fiabilidad nacional
estadounidense en **93,9 sobre 100 en el 3T de 2026** — **3,1 puntos por debajo** del 97 % que la
norma exige. **El deber no es aspiracional y el sector no lo cumple de media**, y ahí vive el
encargo.

**Lo que cambió en 2026 y acota el alcance comercial.** La guía provisional de la FHWA de **agosto
de 2025** **mantuvo** los estándares mínimos (potencia, número de puertos, **uptime**, pago, datos
y reporte, interoperabilidad) y lo que hizo fue estrechar qué revisan las oficinas de división
sobre los planes estatales. **No se encontró ninguna propuesta de derogación del requisito de
uptime**: lo único que la FHWA rescindió en 2026 (regla final de mayo, efectiva 2026-06-10) es el
uso obligatorio del formulario FHWA-1273 de 1987, que **no toca la Parte 680**. En cambio, una ley
de asignaciones de **febrero de 2026 redirigió ~879 M USD** de fondos NEVI no comprometidos, lo
que **reduce la flota de cargadores cubierta por la regla** — menos puertos obligados, mismo deber
por puerto.

**El segundo régimen, estatal, y sus fechas en disputa.** California añade su propia capa: la
**CEC** adoptó estándares de fiabilidad y de datos de cargador, y aquí las fuentes **no
concuerdan** — una los da adoptados en octubre de 2025 con efecto **2026-04-01**, otra sitúa el
arranque del requisito de uptime en **2026-09-28**, y la propia página de la CEC dice que el
reporte aplica a estaciones instaladas **a partir del 2026-09-28**; una tercera lo describe como
97 % por año natural durante los seis primeros años tras la instalación. **Tres lecturas, una
fecha que decide quién está dentro: se declara la dispersión.** Colorado, Florida y Maryland
están explorando estándares y **no** han adoptado regulación formal.

**El mapa de software de la región en este plano: CERO.** De las 14 piezas de la capa de prueba
inventariadas hoy, **ninguna es de origen norteamericano**. El único repo de la región que toca el
asunto (`jaksanders/NEVI-self-reporting-gap`, 0★, sin licencia, 2026-07-20) **analiza la brecha de
autorreporte que ChargerHelp identificó, y no produce el informe**. **La región que escribió el
número exacto es la que no escribió el software para calcularlo.**

**Oportunidad, y es la más clara del pase.** Un **motor de uptime conforme a 23 CFR 680** con tres
propiedades que hoy no existen en abierto: (a) cálculo **por puerto**, mensual sobre ventana de 12
meses, con **la edición de la norma y la cadencia como parámetros fechados** (el patrón que esta
KB ya usó para los indicadores de continuidad en el pase 26); (b) **libro de exclusiones** con
prueba adjunta por evento —corte de red, vandalismo, mantenimiento— que es la pieza litigable;
(c) **doble salida** NEVI federal y CEC californiana desde el mismo almacén de eventos, porque
los dos regímenes conviven sobre el mismo cargador y sus fechas no coinciden. Receta P101.

#### 🆕 Pase 32 (2026-12-05) — North America · el certificado energético del edificio: **la única región del mundo SIN deber nacional, y la única que tiene todo el software del plano — porque tiene el ESQUEMA**

**El resultado regional es una inversión completa del patrón de esta KB, y está medido.** No
existe certificado de eficiencia energética obligatorio a escala federal. Lo que existe es:

- **Un esquema de intercambio publicado, `HPXML`** — y de él cuelga **toda** la oferta abierta
  del plano en el mundo: `NatLabRockies/OpenStudio-HPXML` **70 ★** (push diario),
  `hpxmlwg/hpxml` **44 ★**, `canmet-energy/h2k-hpxml` **13 ★** (NRCan),
  `OpenStudio-HPXML-Calibration` **9 ★**, `hpxml_version_translator` **4 ★**.
- **La única capa agéntica del plano con tracción real**: `LBNL-ETA/EnergyPlus-MCP` **134 ★**.
- **Ordenanzas municipales de *benchmarking*** escritas alrededor de **ENERGY STAR Portfolio
  Manager**: Chicago y Washington DC (reporte anual al 1 de junio), Ann Arbor (plazo
  **01-06-2026 vencido**, ciudad **preparando acción de cumplimiento**), San Diego, y
  **Nueva Orleans desde el 01-01-2026** para ≥50.000 ft², con los inmuebles menores en 2027.
  ⚠️ **Todo esto de guías de proveedor y páginas de ciudad, no de fuente federal: no pude
  alcanzar `energystar.gov` ni `portfoliomanager.energystar.gov` (000, T171).**

> 🟢 **DATO INSTITUCIONAL FECHADO Y VIVO, Y ES EL QUE HAY QUE VIGILAR:** en **enero de 2026** el
> Congreso asignó **≥ USD 33 millones** a ENERGY STAR para el ejercicio 2026, y en **marzo de
> 2026** se anunció **el traslado del programa de la EPA al DOE**. ⚠️ **El traslado NO está
> confirmado como efectivo.** Portfolio Manager sigue operativo y sigue siendo la herramienta
> sobre la que están escritas las ordenanzas. ==> **Si el programa se mueve al DOE, el canal de
> todas las ordenanzas municipales se mueve con él.** Engancha con el hallazgo del pase 26 de
> esta KB (una organización entera del DOE llevaba 25 pases ausente): **es la misma casa.**

**Riesgo de licencia concentrado y poco habitual, medido por bytes** (ver T164 y
`repos/foundations.md`): el esquema `hpxmlwg/hpxml` **no tiene licencia** (0 de 17 nombres
probados); `EnergyPlus-MCP` tiene **concesión bespoke** (`License.txt` 2.474 B `107827bf9e23`,
**no es SPDX**); y cinco repos de `NatLabRockies` **declaran dos titulares corporativos
distintos** — `Alliance for Energy Innovation, LLC` y `Alliance for Sustainable Energy, LLC` —
**entre hermanos del mismo stack**. `hes-pnnl/hes-common`, **vivo y de PNNL**, es
**inlicenciable**. **La única pieza permisiva limpia de toda la capa es
`hpxml_version_translator` (BSD-3-Clause).**

**Oportunidad.** **Banco agéntico de auditoría energética sobre el esquema** (Receta 109): todo
el stack existe, es institucional y está vivo; lo que no existe es el producto que lo compone con
la frontera de licencia resuelta y lo apunta a una ordenanza municipal concreta. **Y la jugada
estructural: esta región exporta el esquema. Quien publique el puente HPXML ↔ expediente europeo
del art. 22 vende en las dos regiones a la vez** (Recetas 106 y 109).


#### 🆕 Pase 33 (2026-12-05) — North America · el ahorro como acto certificado: **la región está DEROGANDO el deber y es la única que tiene el software — la asimetría más vendible del plano**

**Lo que cambió, con fecha y votación.** La **Arizona Corporation Commission derogó sus reglas de
eficiencia energética eléctrica por 4-0 el 2026-07-08**, acordando que *las reglas EEE ya no son de
interés público*, en parte por los recargos sobre el cliente; los recargos se eliminan por fases.
El estándar original de 2010 pedía **22 %** de ahorro acumulado para 2020 y los reguladores
sostienen que las utilities ya lo superaron; los críticos señalan que **el propio análisis de la
comisión admite que la derogación puede elevar costes a largo plazo**. Florida, Indiana y Ohio han
eliminado de hecho sus programas EERS; New Hampshire, Ohio e Iowa los derogaron.
⚠️ **Conflicto registrado y no resuelto:** **26 estados + DC** con EERS (Grist citando ACEEE)
frente a **«más de 30»** (NCSL). Se declara la derogación de Arizona con fecha; **no el recuento**.

**Y la paradoja que hay que llevar a una reunión.** La misma comisión de Arizona es, según
comentario jurídico sectorial, **la única que ha abierto un examen formal sobre despliegue de IA
en el sector energético (expediente AU-00000A-26-0060)**; y la **Public Service Commission de
Nueva York ordenó el 2026-09-17 a 12 utilities de electricidad, gas y agua presentar un inventario
de todos sus casos de uso de IA**. ⚠️ Fuentes de despacho y consultoría, con discrepancia entre
ellas sobre si a octubre de 2026 existía ya guía formal estatal: se registra, no se afirma.

**La oferta, que es toda de aquí.** `opendsm/opendsm` **Apache-2.0, 245 ★** (11.355 B
`756b71ae407c`); `opendsm/caltrack` **CC-BY-4.0, 59 ★**; `opendsm/eeweather` **Apache-2.0, 52 ★**;
`kW-Labs/nmecr` **MIT, 26 ★**, en R; `NatLabRockies/IPMVP` **6 ★ y sin licencia**. Y el detalle
que decide la venta: **esa oferta es institucional y de laboratorio, no de mercado** — es `T47`
de esta KB otra vez.

🟢 **Oportunidad regional.** El activo transportable **no** es el expediente de cumplimiento
—que aquí se está extinguiendo— sino el **cómputo**: un motor de ahorro medido con método
publicado, exportable a las jurisdicciones donde el deber crece (ver EMEA). **Vender aquí el
motor como producto de eficiencia operativa y de *pay-for-performance* privado; vender el mismo
motor en EMEA como cumplimiento.** Mismo código, dos propuestas de valor, y la segunda tiene
plazo legal.

#### 🆕 Pase 34 (2026-12-06) — North America · la certificación de sostenibilidad del combustible: **el régimen de verificación más codificado del mundo, con plazos numéricos en el reglamento y CERO software abierto que los implemente**

Es la región donde el deber de verificar está escrito con reloj. En **40 CFR parte 80, subparte M**,
el **auditor tercero independiente** debe **registrarse ante la EPA y obtener un identificador de
empresa antes de realizar auditorías** (§ 80.1471) y presentar **un QAP general y al menos un QAP
específico de vía** para aprobación (§ 80.1472). Los plazos de **EMTS** son el corazón operativo: la
información de lote se presenta **dentro de 5 días hábiles** desde la asignación del RIN; ventas,
separaciones y retiros, **5 días hábiles**; compras, **10**. Un **RIN problemático (PIR)** se notifica
a la EPA por la línea de soporte de EMTS y al generador por escrito **dentro de 5 días hábiles** desde
su identificación, con explicación inicial de por qué se cree inválido.

**Lo que cambió en 2026, con instrumento:** la regla de estándares del RFS para 2026 y 2027 publicada
el **1 de abril de 2026** (*Federal Register* **2026-06275**, 91 FR 16388-16500) traslada el registro
del auditor de anual a **bienal** —el texto razona que no es necesario exigir renovación anual y que
un período de dos años es más apropiado— y **relaja la frecuencia de visitas a agregadores de materia
prima** respecto del requisito previo de **200 días**. Y el **Inspector General de la EPA** recomendó
reducir el **riesgo de conflicto de interés del auditor QAP** durante las revisiones y comunicar los
requisitos para que sea menos probable que verifiquen RINs inválidos.

🔴 **El contraste con la oferta es el dato de la región:** `EMTS RIN reporting` **GH:0**,
`renewable identification number RIN` **GH:0**, `LCFS carbon intensity` **GH:0**. **Cada obligación
tiene un plazo citable y no existe una sola implementación abierta.** Y el cómputo de referencia está
cerrado por licencia: **`GREET`** (copyright de **UChicago Argonne, LLC**) se distribuye bajo licencia
**basada en CC BY-NC 4.0 con la definición modificada**, **prohíbe modificar y descompilar el código
fuente**, exige acuerdo separado para uso comercial, y se publica en **Excel y .NET**; además la
versión que el **Departamento del Tesoro** adoptó para el crédito fiscal de SAF es **`40BSAF-GREET`**,
y Argonne advierte que el R&D GREET **puede no ser** la versión de un programa regulatorio.

🟢 **Oportunidad regional.** No es un calculador: es **una máquina de plazos y un expediente de
independencia**. Se vende la **prueba de cumplimiento** —reloj de días hábiles, generación del QAP
general y por vía, detección y notificación de PIR, y registro de independencia por encargo que
responde directamente al hallazgo del Inspector General— porque es el único régimen del plano donde
el software puede *demostrar* cumplimiento en lugar de describirlo (**Receta 118**). El cómputo, en
cambio, **se reimplementa desde el método publicado y nunca se toma del binario** (`T183`, `T184`).
Lo permisivo que hay en la región es institucional pero lateral: **`sandialabs/BenSAF`**
(BSD-3-Clause, **1.515 B**, sha256 `71db791d0d42`, 0 ★, push 2026-07-13), de un laboratorio nacional,
evalúa beneficios de SAF y **no lleva cadena de custodia**.

#### 🆕 Pase 35 (2026-12-07) — North America · la etiqueta energética del producto: **la región tiene el registro MÁS ABIERTO del mundo y la obligación MÁS DÉBIL, y por eso tiene menos software que Europa**

**El contraste que define la región, y es el experimento natural del pase.** EE. UU. tiene **dos
instrumentos y hay que no confundirlos**:

| Instrumento | Naturaleza | Registro público | Acceso | Oferta abierta medida |
|---|---|---|---|---|
| **EnergyGuide** (FTC, **16 CFR Part 305**) | **Obligatorio**, *«comprehensive, mandatory, and nationally uniform»* | **No hay base pública de modelos consultable por API** | — | `energyguide label` → **0 repos** |
| **ENERGY STAR** (EPA) | **Voluntario** (etiqueta de respaldo) | **`data.energystar.gov`** | **Datos abiertos**: CSV / XML / Excel + API, **actualización diaria**, API por categoría (lavadoras, secadoras, lavavajillas, frigoríficos, congeladores, deshumidificadores) + *Model Index* | **18 repos** (`energy star api`) |

⇒ **La región que más abrió el dato es la que menos software tiene, y la causa es la obligación, no
el canal.** ENERGY STAR es una etiqueta **voluntaria**: no hay una población de obligados que tenga
que interactuar con el registro. EnergyGuide sí obliga, pero **no publica un registro consultable**,
así que no hay nada sobre lo que construir. **Europa tiene las dos cosas a la vez y tiene el doble
de repositorios.** Ésta es la medición que sostiene `T193`.

**Movimiento regulatorio con fecha, 2026:**
- **La FTC quiere ampliar EnergyGuide y añadir INSTRUCCIONES DE REPARACIÓN.** Un aviso previo
  (ANPR, *Energy Labeling Rule*) plantea exigir etiqueta en **productos y tipos de lámpara nuevos**
  y **cómo repararlos**, además de alinear la regla con los requisitos del DOE. ⚠️ Según un resumen
  de firma legal de **2026-10-27 el aviso AÚN NO se había publicado en el Federal Register**, y el
  plazo de comentarios corre **60 días desde la publicación**. **No se pudo confirmar si ya se
  publicó** (`1079-G1`).
- **El texto codificado está vivo**: el `eCFR` del **2026-12-03** registra el Título 16 **modificado
  por última vez el 2026-11-18**. No se verificó qué cambió de la Parte 305 en esa modificación.
- **Commerce retiró su programa voluntario obsoleto**, regla final con efecto **2026-01-15**
  (documento `2026-00690`), declarando que el programa **obligatorio DOE/FTC EnergyGuide lo
  sustituye**. ⇒ **La región consolidó en un solo instrumento obligatorio justo este año.**
- **ENERGY STAR sigue financiado**: el Congreso asignó **≥ USD 33 M** para el ejercicio 2026 (dato ya
  registrado por esta KB en el plano de edificios; se reutiliza, no se revende como nuevo).

**La oportunidad de North America, y es de puente, no de producto:** el fabricante que vende en EE. UU.
y en la UE declara **el mismo modelo dos veces, en dos esquemas, con dos semánticas de clase
energética y dos regímenes de obligatoriedad**. No existe ninguna pieza abierta que reconcilie
`data.energystar.gov` con EPREL — **medido: 0 repositorios hacen el puente**. Ésa es la `Receta 125`.
⇒ **Y si la FTC publica la ampliación con instrucciones de reparación, EE. UU. entra exactamente en
el terreno donde la UE ya tiene datos declarados y vigilantes que los auditan** (los tres `*-watch`
de este pase). El estudio que ya sepa leer EPREL llega con la pieza escrita.


#### 🆕 Pase 36 (2026-12-07) — North America · el acceso al dato de consumo: **el deber es AMBIGUO POR DISEÑO — una utility puede decir «Green Button» con verdad ofreciendo sólo un botón de descarga**

**El estándar.** «Green Button» es el nombre comercial de **NAESB REQ.21 ESPI**, versión **v3.3
(septiembre de 2022)**, con certificación complementaria **DOE DataGuard** para manejo de datos.

🔴 **El hallazgo regulatorio de la región, y es una ambigüedad explotada:** el estándar tiene **dos
formas** y ambas se anuncian con el mismo nombre.

| Forma | Qué es | Qué permite a un tercero |
|---|---|---|
| **Download My Data (DMD)** | el titular **descarga un fichero** XML | **nada automatizable**: el tercero depende de que el cliente le mande un adjunto |
| **Connect My Data (CMD)** | **API OAuth 2.0** con autorización delegada | acceso programático continuo, revocable |

★★ **Una utility puede afirmar literalmente que «ofrece Green Button» implementando sólo DMD.** El
nombre no distingue el fichero de la API. ⇒ **Para un *engagement* en esta región, la primera
pregunta de descubrimiento no es «¿tiene Green Button?» sino «¿tiene CMD en producción, con
*sandbox* y registro de terceros?».** La diferencia entre las dos respuestas es la diferencia entre
un producto y un formulario.

**No hay deber federal.** El acceso al dato de consumo se manda por **comisión estatal**, utility por
utility. ⇒ **Aplica directamente `N236` de automotive (pase 31): federal ⇒ una regla y un artefacto
nacional; estatal ⇒ 50 esquemas y el censo se desploma.** Aquí es estatal, y el censo del canal
sancionado es **129 repos con techo de 40 ★**, consistente con la predicción.

**Estado del despliegue, y es desigual hasta dentro de un mismo grupo** (fuente: guías de un vendedor
de acceso a datos, *secundaria y con fechas inconsistentes* — se registra como indicio, no como
hecho):
- **Consumers Energy (Michigan)**: CMD vía UtilityAPI, certificado NAESB REQ.21 ESPI **v3.3**.
- **Xcel Energy (Minnesota)**: CMD con **OAuth 2.0** para datos de intervalo y facturación.
- **National Grid (NY / Brooklyn Union Gas)**: CMD **en beta**; el tercero debe firmar un *Data
  Security Agreement* y pasar *sandbox* antes de producción.
- **Unitil (New Hampshire)**: API CMD **en pruebas**, sin OAuth en producción; objetivo 2025-2026.
- **Public Service Co. of North Carolina**: CMD **anunciada para 2026-2027**, no viva.
- **Hawaiian Electric**: CMD en desarrollo, con cuentas y datos restringidos.

⚠️ **Los plazos se contradicen entre sí** (Unitil apunta a 2025-2026, PSNC a 2026-2027) y provienen de
páginas comerciales. **Verificar con cada utility o con la Green Button Alliance antes de
comprometer un calendario.**

🟢 **Lo vendible aquí, y es inmediato:** el **expediente de habilitación de tercero** —registro ante
la utility, paso de *sandbox*, *Data Security Agreement*, alineación con DataGuard— es un entregable
repetible que **no existe como software abierto** y que todo cliente que quiera leer consumo en
EE. UU. debe producir **una vez por utility**. Ver `Receta 131`.
#### 🆕 Pase 37 (2026-12-08) — North America · el deber declarativo del centro de datos: **no hay deber federal, y el deber estatal que sí existe es sobre todo de AGUA — no de energía**

**El dato que decide el encuadre:** la *Data Center Water and Energy Transparency Act of 2026*
(**S. 4213**) **es un proyecto de ley, no ley**. ⇒ **ninguna obligación federal de reportar energía
pesa hoy sobre un centro de datos privado en EE. UU.** Lo que existe es estatal y desigual:

| Jurisdicción | Estado | Qué obliga realmente |
|---|---|---|
| **New Jersey** | 🟢 **promulgado** | **Energía Y agua**; la BPU **publica** el dato en su web en **30 días**; programa inicial de **3 años** |
| **Virginia** | 🟢 **promulgado** (HB 496 + SB 553) | 🔴 **Sólo AGUA**: el suministrador reporta volúmenes **mensuales** de centros con permiso de aire estatal. **Cero requisito de `PUE`** |
| **Illinois** | ⚠️ sin confirmar | SB 2181: reporte **anual** de energía y agua desde 2026-01-01 |
| **California** | ⚠️ propuesta | AB 1577: reportes **mensuales** a la CEC de consumo **y de *effectiveness*** |
| **Michigan** | ⚠️ propuesta | SB 762 |

🥇 **LA OPORTUNIDAD, Y ES LA MÁS BARATA DE TODO EL PLANO: EN NEW JERSEY EL DATO YA ES PÚBLICO POR
OBLIGACIÓN DEL REGULADOR.** La BPU debe publicarlo en 30 días ⇒ **se puede construir el *benchmark*
competitivo de un mercado entero con dato del propio regulador, sin pedir nada al cliente y sin
firmar un NDA.** Es exactamente la forma que `pase 35` midió como la más abierta del mundo, ahora con
un segundo especimen.

🥇 **Y la oportunidad de encuadre:** el deber de Virginia es de **agua** y el mercado lo lee como de
energía. **El primer entregable en NA es un MEMO DE ALCANCE QUE DICE POR ESCRITO QUÉ DEBERES NO
EXISTEN** (`Receta 136`) — **tercer plano de esta flota con esa forma** (retirada y odómetro en
automotive). ⇒ **en NA el entregable recurrente es un HALLAZGO NEGATIVO**, y cobrarlo como tal es
más honesto y más rápido que vender un cumplimiento inexistente.

⚠️ **Toda la tabla es de fuente secundaria** (rastreadores legales y despachos), **con fechas
mutuamente inconsistentes** en Illinois, California y Michigan. **No usar un plazo estatal concreto
sin verificarlo en el registro legislativo del estado.** `congress.gov` y `govinfo.gov` **no se
leyeron**: no están habilitados en este entorno.

#### 🆕 Pase 38 (2026-12-08) — North America · el *ride-through* de la gran carga: **el único deber de este plano VIGENTE EN EL MUNDO es un protocolo de un operador de Texas, y el federal nace en TRES SEMANAS sobre una norma que la propia NERC dice que todavía no existe**

Fuente **secundaria** y fechada; la primaria **no se pudo leer** (`nerc.com` no resuelve en este
entorno — ver huecos declarados).

| Hecho | Fecha / cifra | Quién |
|---|---|---|
| **ERCOT NOGRR 282**, requisitos de *ride-through* para grandes cargas computacionales — **EN VIGOR** | **2026-08-01** | ERCOT (Texas) |
| FERC ordena a NERC presentar normas de fiabilidad y **criterios de registro** de carga computacional | orden **2026-07-16**, plazo **2026-12-31** | FERC → NERC |
| **La FAQ de NERC: NO existen normas específicas de *ride-through* de tensión para grandes cargas** | en desarrollo, **Proyecto NERC 2026-03** | NERC |
| Fase II (*ride-through* de carga) prevista en FERC | **2027-03-01** | NERC |
| Alerta de **nivel 3** (el nivel más alto) | **2026-05-04** | NERC |
| PJM propone mínimos propios de *ride-through* de tensión y frecuencia | 2026 | PJM |
| MISO con presentación pendiente, vigencia pedida | **2026-12-04** | MISO |
| FERC ordena a seis grandes operadores explicar cómo acelerar la conexión de centros de datos | **2026-06-18** | FERC |
| Tarifa **High Impact Large Load** de SPP | vigente **2026-01-15** | SPP |
| `CLO-001-1` cubre **estudios de interconexión y datos de modelado** (no la conducta) | 2026 | NERC |

⇒ ***!!! **LA ESTRUCTURA DEL MERCADO AQUÍ ES LA INVERSA DE LA HABITUAL: EL OBLIGADO REAL DE HOY
ESTÁ EN TEXAS POR PROTOCOLO DE OPERADOR, MIENTRAS LA NORMA NACIONAL QUE TODO EL MUNDO CITA TODAVÍA
NO EXISTE. Para una propuesta esto es una ventana, no un riesgo: el cliente que opere en ERCOT ya
incumple o ya cumple, y el que opere en PJM o MISO tiene tres semanas de aviso y ningún proveedor
con producto hecho —el censo del lado de la carga vale 1.*** !!!***

🟢 **El entregable de NA es el banco de ensayo de `Receta 140`** (HELICS BSD-3 + un motor de
transitorios permisivo + el modelo de la instalación del cliente), y el producto que se entrega al
regulador **no es un informe: es el fichero de modelo y el juego de ajustes de protección
defendido con simulación**.

⛔ **NO CITABLE, registrado sin promediar:** el tamaño del evento de Virginia de julio de 2026
—**~1.500 MW contra ~3,8 GW**, factor 2,5 entre dos fuentes secundarias— y el **umbral de
registro**: **50 MW a ≥100 kV contra 20 MW a 60 kV**. Tampoco es citable **la adopción de CLO-001
por el consejo de NERC en octubre de 2026** (fuente única, sin verificar), ni la previsión de que
**cada GW de centro de datos baje la tarifa un 1-2 %** (previsión de la propia utility), ni
**64,4 GW (2025) → 75,8 GW (2026)** de potencia de centro de datos (fuente única).

### Actualización del pase 39 (2026-12-08) — North America · la metrología legal del contador: **el deber está en REESCRITURA con reloj a 2027, y la oferta abierta del modelo de datos norteamericano es de DOS repositorios en todo GitHub**

**El instrumento.** `ANSI C12.1-2026` es la norma de exactitud vigente. **`ANSI C12.46`, derivada de
**OIML R 46:2012** y ajustada a North America, es una norma de **ensayo de tipo** (cómo demuestra un
fabricante que un diseño mide bien) destinada a **sustituir a C12.1**, con publicación coordinada de
**C12.1, C12.10, C12.46 y C12.32 a finales de 2027**. Para contadores de **recarga de VE** rige
**NIST Handbook 44 §3.40**, y la R 46 incorpora un **anexo de recarga de VE** pensado para puentear
HB 44 con los requisitos europeos.
⚠️⚠️ **El calendario ya se deslizó**: presentaciones anteriores daban *«expected publication 2020 o
2021»*. **No presentar 2027 como firme ante un cliente.** Y la R 46 de la que deriva **está ella misma
en revisión**: proyecto **TC12/p1** en la lista de alta prioridad del Boletín OIML de enero de 2026.
⇒ **Una norma en redacción derivada de una recomendación en revisión: es exactamente la situación en
la que un cliente paga por que alguien le siga el expediente.**

🔴 **Y la oferta abierta de la región es la peor de las cuatro, por tres órdenes de magnitud.**
`C12.19` (el modelo de datos del contador norteamericano) → **2 repositorios** en todo GitHub, frente
a `DLMS` **1.248** y `COSEM` **244**. Los dos son `epri-dev/c12test` (12★, **congelado desde
2021-08-25**) y un generador de datos sintéticos de 1★. ⇒ ***!!! **PARA UN ENCARGO DE NORTH AMERICA
ESTO INVIERTE EL SUPUESTO HABITUAL DE ESTA KB: LA REGIÓN DE MAYOR PRESUPUESTO ES LA DESATENDIDA EN
SOFTWARE ABIERTO, Y UN ARRANQUE AQUÍ NO PUEDE PARTIR DE UN FORK PORQUE NO HAY DE QUÉ FORKEAR.*** !!!

🥇 **La pieza que sí se puede tomar, y su licencia estaba mal etiquetada.** `epri-dev/c12test`
([repo](https://github.com/epri-dev/c12test)) prueba la conformidad con **C12.18/C12.19/C12.21/
C12.22**. El catálogo dice `NOASSERTION`; **leído en bytes es BSD-3-Clause + MIT** (2.618 B
`8c810e16a8fc`). **Es el único artefacto de ensayo del deber con licencia usable del plano entero.**
→ `Receta 144`.

**Contexto regulatorio de IA de la región que toca a este plano** (de pases y fuentes secundarias de
este): la **FERC** actuó en junio de 2026 sobre interconexión de grandes cargas, exigiendo a los
operadores regionales salvaguardas para que los costes no se trasladen a los consumidores; el
**NIST** desarrolla desde 2026-04-07 un *Trustworthy AI in Critical Infrastructure Profile* del AI
RMF, que puede volverse estándar de facto para IA operativa en energía; y a agosto de 2026
**ninguna comisión estatal había abordado específicamente la IA operativa de una utility salvo
Arizona** (expediente **AU-00000A-26-0060**). ⚠️ **Secundarias, no leídas.**

#### 🆕 Pase 40 (2026-12-08) — North America · el pasaporte digital de la batería: **la región no tiene portador de datos: su deber es una ETIQUETA FÍSICA CON QR, y el censo de su propia cita regulatoria es CERO**

**Lo que existe, atribuido a fuentes secundarias (no se leyó el texto: `nist.gov`, `epa.gov` y las
páginas de CARB no se alcanzaron):** **no hay mandato federal** de pasaporte de batería en EE. UU. Lo
que sí hay es **etiquetado estatal**: la regla de California citada como **13 CCR § 1962.6**, dentro
de *Advanced Clean Cars II*, para vehículos de **año-modelo 2026 en adelante**, con **código QR** y
datos de química, cátodo, ánodo, fabricante y fecha de fabricación, **visible al retirar la batería
del vehículo**. Las propias fuentes avisan de que **no es equivalente al pasaporte completo de la
UE**. ⚠️ **La cita `13 CCR § 1962.6` no la verifiqué contra el código de regulaciones.**

**Censo de cumplimiento de la región: `"1962.6"` → CERO repositorios en todo GitHub.** No es una
sorpresa y es informativo: **donde el deber es una etiqueta, no nace software abierto, porque no hay
infraestructura que operar.**

🥇 **La lectura de mercado, y es la que evita el error de dimensionado más caro del plano:** North
America es, de las cinco celdas regionales de este pase, **la única donde el deber NO obliga a
operar un portador y TAMPOCO lo opera el Estado**. ⇒ **El sustrato Tractus-X/EDC aquí es
sobredimensionamiento puro.** El encargo correcto es pequeño y honesto: generación y verificación de
la etiqueta, destino del QR y gobernanza de lo que hay detrás. **`Receta 152`.**

📌 **El encargo grande de la región existe, pero es por EXPOSICIÓN, no por deber local:** un
fabricante norteamericano que **ponga baterías de más de 2 kWh en el mercado de la UE** está sujeto al
**2027-02-18** igual que un europeo. **Ese es el *pipeline* real: vender el cumplimiento europeo a
obligados estadounidenses, con California colgada detrás como caso fácil.**

**Contexto de IA de la región que toca a este plano** (de este pase y de fuentes secundarias): la EIA
espera **consumo eléctrico récord en 2026 y 2027** (de **4.195 TWh en 2025 a 4.268 TWh en 2026**)
empujado por centros de datos de IA; la guía de la **NERC** insiste en que la IA debe ser **soporte a
la decisión, no control autónomo**; y el informe de legislación de la **NCSL** de abril de 2026
describe el panorama federal y estatal de IA y energía a febrero de 2026. ⚠️ **Secundarias.**

#### 🛡️ Pase 41 (2026-12-08) — North America · el deber sobre la capa agéntica: **la región NO tiene instrumento con número, y la frase que esta KB repetía sobre la NERC está MAL: no prohíbe la autonomía, la ESCALA**

🔴🔴 **CORRECCIÓN A UN TEXTO DE ESTA PROPIA KB (pase 40, región North America, y de ahí hacia atrás).**
Esta KB afirmaba: *«la guía de la **NERC** insiste en que la IA debe ser **soporte a la decisión, no
control autónomo**»*. **Eso es una simplificación de prensa que heredamos.** El *agenda package* del
**RSTC del 2026-03-11** describe un *white paper* de adopción de IA/ML que propone **un modelo de
madurez y una ESCALA DE AUTOMATIZACIÓN que va DESDE el soporte a la decisión HASTA la OPERACIÓN
AUTÓNOMA ACOTADA** (*bounded autonomous operation*). ⇒ **La NERC no excluye la autonomía: la gradúa.**
📌 **La prensa aplanó una ESCALA en una PROHIBICIÓN, y esta KB lo copió.** Decirle a un cliente
norteamericano «la NERC no te deja automatizar» es falso y además destruye el encargo: lo que la NERC
pide es **situar cada función en un nivel y justificarlo**, que es trabajo facturable.
⚠️ **Atribuido al *agenda package*, NO leído: `www.nerc.com` dio HTTP 000.**

🥇 **Y en el mismo documento está el reloj que nadie ha mirado:** el grupo de trabajo recomendó que se
desarrollen **Standard Authorization Requests (SAR)** *además de* una *reliability guideline*. ⇒ **la
vía de lo VOLUNTARIO a lo OBLIGATORIO está abierta en North America.** ⚠️ **El estado posterior a
marzo de 2026 NO lo verifiqué** — es la nominación 1 del pase 42.

**Censo de la región, y el resultado ES el hallazgo: no hay nada que censar.** A diferencia de EMEA,
esta región **no tiene instrumento con número** para este plano: su deber es una **guía voluntaria**.
`"NERC CIP"` → **47 repos**, pero miden **ciberseguridad, no IA**. ⇒ **donde el deber es una guía sin
número, el censo de cumplimiento no es cero: es IMPOSIBLE DE FORMULAR.** 📌 **Tercer modo de la regla
de censos de la flota: el NÚMERO mide cumplimiento, el SUSTANTIVO mide capacidad, y la AUSENCIA DE
NÚMERO significa que el deber todavía no es censable.**

**Contexto de demanda (secundario, y amplía la serie que ya traía esta KB):** la **EIA** proyecta
**4.195 TWh (2025) → 4.268 TWh (2026) → 4.391 TWh (2027)**. El informe de la **NCSL de abril de 2026**
describe el panorama legislativo de IA y energía a febrero de 2026 y menciona una **moratoria federal
propuesta sobre normas estatales de IA (10 años)** que figuró en borradores tempranos de la ley de
presupuesto. ⚠️ **Su estado final no lo verifiqué; si sigue viva, cambia quién regula este plano.**

🔵 **Dato de canal que vale para la región:** la **FERC** publicó en **julio de 2026** un documento
titulado *«Beyond Black Boxes: AI Agents That Program the Tools of Grid Planning»*. **Es la primera vez
que esta KB ve a un REGULADOR eléctrico publicando sobre agentes.** ⚠️ **`www.ferc.gov` → HTTP 000: no
lo leí.** **Leerlo es nominación del pase 42.**


### 🏭 El deber de gestión energética — North America (added 2026-12-08, pase 42)

**Medido: North America es la ÚNICA de las cinco regiones donde este deber NO EXISTE.** No hay
mandato federal de sistema de gestión de la energía ni de auditoría para el consumidor industrial.
Lo que hay es **voluntario**:

- **`50001 Ready`** del DOE: autoevaluación y autodeclaración, **sin certificación obligatoria**.
  Censo: `"50001 Ready"` → **4 repos**. La guía del programa está en datos abiertos
  (`michaelbmuller/50001-ready-guidance-2018`, **MPL-2.0**) pero **estancada desde 2020-11-17**.
- **`ORNL-AMO/AMO-Tools-Desktop` (MEASUR)**: **53 ★ / 24 forks**, push **2026-12-08**, la suite de
  evaluación industrial del **DOE/ORNL** (vapor, aire comprimido, hornos, bombas). ⚠️ **Licencia
  PROPIA de UT-Battelle, LLC**, autodenominada *«OPEN SOURCE LICENSE (Permissive)»* (2.217 B
  `37cbc1768cff`) — **no es familia SPDX**, por eso la API dice `NOASSERTION`. **Usable, pero exige
  lectura legal: no la metas en un inventario como si fuera BSD.**

🔵 **Lectura comercial, y es incómoda pero útil:** en North America **no se puede vender
cumplimiento en este plano, porque no hay nada que cumplir.** Se vende **ahorro** — y el comprador
industrial estadounidense ya tiene presupuesto por el precio de la energía, no por el regulador.
⇒ **El mismo expediente técnico (línea base + usos significativos + plan) se vende aquí como caso
de negocio y en EMEA/LATAM como cumplimiento. Es la misma pieza con dos relatos**, y conviene
construirla una vez (Receta 167).

📌 **La herramienta del DOE es el activo regional desaprovechado:** 53 ★ para la suite oficial de
evaluación industrial del gobierno federal es **poquísimo**, y está **viva** (push del día). ⚠️
**Lo que NO medí:** si MEASUR tiene API o sólo UI de escritorio — determina si se puede orquestar
desde un agente, y es tarea del pase 43.

🔴 **Canadá: SIN MEDIR** en este plano (ni el programa CIPEC ni obligaciones provinciales). Hueco
declarado, no cobertura.

### 🏛️ El deber de reporte mayorista — North America (added 2026-12-09, pase 43)

**El deber:** **FERC EQR / Form 920** (18 CFR §35.10b). Todo vendedor jurisdiccional resume
trimestralmente sus contratos y transacciones mayoristas. **Se presenta DIRECTO a FERC, sin
intermediario acreditado, y FERC REPUBLICA el expediente** (descarga masiva por año en ZIP).

**Lo que eso produce, medido:** el ecosistema abierto más grande del plano en cualquier región.
[`catalyst-cooperative/pudl`](https://github.com/catalyst-cooperative/pudl) (**MIT** leída por
bytes, **627★ / 156 forks, push 2026-12-09**) republica **todos los EQR de 2013 a hoy en Apache
Parquet**, actualizados por trimestre, en un bucket S3 gratuito del **AWS Open Data Registry**;
[`ferc-xbrl-extractor`](https://github.com/catalyst-cooperative/ferc-xbrl-extractor) (**MIT**, 17★)
pasa el XBRL de FERC a SQLite; [`pipeworx-io/mcp-ferc-eqr`](https://github.com/pipeworx-io/mcp-ferc-eqr)
(**MIT**) ya es un servidor **MCP** del EQR. **Total: 644★ / 159 forks, todo MIT verificado.**

**La oportunidad:** aquí **no se vende cumplimiento** —el EQR se presenta solo y es rutina— se vende
**inteligencia competitiva sobre un expediente público que casi nadie lee**: a quién le vende cada
competidor, a qué precio medio, qué contratos vencen por zona. Margen alto y riesgo regulatorio
nulo, porque el dato ya es público. **Receta 168.**

**Contexto regulatorio de 2026 que mueve el presupuesto:** FERC emitió **órdenes de *show cause* a
PJM, MISO, SPP, CAISO, ISO-NE y NYISO el 2026-06-18** (sección 206 FPA) para acelerar la conexión de
grandes cargas, y el **2026-07-16** ordenó a **NERC** presentar estándares de fiabilidad de
integración de carga computacional **antes del 2026-12-31**.
⚠️ **Los plazos de respuesta CONFLICTAN entre fuentes (30 vs 60 días) y ninguna orden primaria se
leyó:** `www.federalregister.gov` sigue fuera de la lista blanca de egreso.
🔴 **No embarcar `contextkits/ferc-compliance-codes`** («the industry standard MCP server for
FERC»): su LICENSE son **123 B terminados en «...»**, sin renuncia de garantía (§207).


#### 🆕 Pase 44 (2026-12-10) — North America · el deber de conectar: **el antecedente que faltaba es la Order 2023 y el `first-ready`; el sustrato es de laboratorio federal y pierde su licencia por declararla**

**Lo que esta KB NO tenía y es el marco de todo lo demás:** `Order 2023` **0** y `first-ready` **0**
antes de este pase. La **FERC Order 2023** (julio de 2023) convirtió la cola de **generación** de
*first-come, first-served* en ***first-ready***, con compromisos financieros y penalizaciones
escalonadas de retirada. **Es el antecedente directo de la actuación de la FERC sobre la demanda**
(órdenes *show-cause* del 2026-06-18, **RM26-4**, ya registradas en esta KB).
🔵 Desempeño medido de la cola: **ciclo de estudio aprobado de PJM = 540 días** frente a ~**315** de
objetivo de diseño. Y en **diciembre de 2025** la FERC declaró la tarifa de PJM **«unjust and
unreasonable»** por falta de reglas claras de **co-ubicación** de generación y carga.
⚠️ **ERCOT fuera de jurisdicción FERC.**

🔴 **El umbral de gran carga sigue NO CITABLE y este pase lo confirma con una tercera lectura:**
esta KB tenía «50 MW a ≥100 kV» y «20 MW a 60 kV»; se añade **«≥50 MW a >69 kV, sin co-ubicación»**.
**Tres tensiones, ninguna leída en fuente primaria (T304).**

**El sustrato, y la anomalía de licencia que lo esconde:**

| Artefacto | Licencia | ★ | Qué aporta |
|---|---|---|---|
| [sandialabs/MoHCA](https://github.com/sandialabs/MoHCA) | ⚠️ **BSD-3** leída por bytes (1.670 B `8b0d321c841d`); **API: `NOASSERTION`** | 0 | **Capacidad de acogida desde dato AMI, sin modelo de circuito.** La pieza de mayor apalancamiento del plano |
| [nreca-bts/omf](https://github.com/nreca-bts/omf) | 🔴 API: GPL-2.0, **no leída** (`G44-3`) | **128** | Plataforma NRECA que **envuelve** MoHCA (`hostingCapacity.py`, 26.918 B) |
| [sandialabs/DREAMS](https://github.com/sandialabs/DREAMS) | **MIT** (1.085 B `97227912d763`) | 2 | **Control de instrumento de §215** |
| [SRINIVASRAVIKANTH/capacity-atlas](https://github.com/SRINIVASRAVIKANTH/capacity-atlas) | ⚠️ `NOASSERTION`, no leída (`G44-4`) | 1 | Agrega mapas de capacidad de varias utilities y **marca problemas de calidad de dato** |

📌 **Oportunidad: el cribado de cartera contra las tres variables del umbral (potencia × tensión ×
co-ubicación), con la tensión PARAMETRIZADA** porque las fuentes no se reconcilian. Se apoya en
`gridstatus` (BSD-3, 458 ★) y `pudl` (MIT, 627 ★), **que esta KB ya tenía**. **Receta 175.**
📌 **Y la oportunidad técnica de mayor margen es la receta 174:** vender análisis de capacidad de
acogida **a clientes que no pueden entregar su modelo de red**, usando MoHCA por CLI.
🔴 **No embarcar `johncarmack1984/interconnection-atlas`** (MIT, push 2026-12-02): **dato sintético
por su propia descripción** (§218).

#### 🆕 Pase 45 (2026-12-11) — North America · el deber de ensayar: **el único banco abierto de la región ensaya el suplemento SUPERADO y no tiene licencia; y la demanda de automatizarlo ya está declarada por el gremio**

**El marco.** `UL 1741 SB` es lo que evalúa el cumplimiento de `IEEE 1547-2018` +
`IEEE 1547.1-2020`, y valida la interoperabilidad con **uno de tres protocolos**: `IEEE 2030.5`,
`SunSpec Modbus` o `IEEE 1815 (DNP3)`. **Rule 21 de California exige `SB`** (CPUC E-5000/E-5036), y
la propia literatura sectorial advierte que **un listado `SA` no prueba cobertura `SB`**: hay que
mirar el certificado modelo a modelo.

🔴🔴 **El sustrato, y es el peor que esta KB ha medido en una región grande.** Son los dos únicos
artefactos del mundo que casan `"IEEE 1547.1"` y `"UL 1741"`:

| Artefacto | Licencia **leída por bytes** | ★ / forks | Push | Veredicto |
|---|---|---|---|---|
| [sandialabs/svp_1547.1](https://github.com/sandialabs/svp_1547.1) | 🔴 **Apache-2.0 POR REFERENCIA** (761 B raw / **714 B norm** `d53dbcb69518`): preámbulo `DE-NA0003525`/NTESS + estrofa de cabecera con la URL, **sin texto legal**. API: `NOASSERTION` | 11 / **12** | **2025-09-18** | ⚠️ Usable (la concesión es explícita) pero **invisible a todo chequeo automático de SPDX o de longitud** |
| [sunspec/svp_UL1741SA](https://github.com/sunspec/svp_UL1741SA) | 🔴🔴 **NINGUNA: 404 en las 7 rutas candidatas** | 5 / **7** | **2022-09-20** | 🔴 **NO INCORPORAR.** Y es **`SA`**, el suplemento **superado** |

📌 **Oportunidad, y es la más clara de la región: el banco de ensayo `UL 1741 SB` automatizado NO
EXISTE en abierto, y la demanda está declarada en público** — la *Distributed Wind Energy
Association* trabaja en automatizar el ensayo de certificación `SB` para convertidores de viento
distribuido. **Hay cliente, hay norma y no hay artefacto.** Es el hueco más limpio del pase.
📌 **Y hay un atajo medido: el banco australiano (`cactus`, MIT) comparte con `UL 1741 SB` dos de
los tres protocolos de interoperabilidad (`IEEE 2030.5` y `SunSpec Modbus`).** La capa de transporte
se reutiliza; lo que hay que escribir es la **capa de procedimiento**. **Receta 179.**

🔵 **Y el artefacto agéntico vivo de la región no es de ensayo, es de localización:**
[azmartone67/dchub-mcp-server](https://github.com/azmartone67/dchub-mcp-server) (**MIT** 1.077 B /
1.072 B norm `b22ea1bcc33a`, 3 ★, push 2026-12-09), capa de orquestación de red, interconexión,
fibra y suelo **para agentes**. ⚠️ **Dos licencias en un artefacto: código MIT, dato CC-BY-4.0.**
Leer las dos antes de embarcarlo.

⚠️ **`G45-2`: no se inspeccionó por dentro ninguno de los dos bancos.** Se leyó licencia y metadato;
**no** si sus *scripts* cubren los ensayos de la edición `1547.1-2020` o sólo de la anterior.

#### 🆕 Pase 46 (2026-12-11) — North America · el deber de MANTENER la conformidad: **no hay registro ni notificación, hay LISTAS POR UTILITY y la re-confirmación escrita del fabricante — y el plazo duro que llega es de RIDE-THROUGH, que se arregla con firmware**

- **Forma del deber:** la región **no** tiene base de datos de certificados ni obligación de
  notificar una re-certificación. El alcance se gestiona con **listas por utility** (p. ej. la lista
  de *advanced legacy equipment* de Hawaiian Electric) y, cuando un *update* de campo cambia la
  curva volt-var o la tabla de disparo, con **re-confirmación escrita del fabricante**.
- **Vía de ensayo:** **UL 1741 Supplement SB** como procedimiento para las funciones avanzadas de
  **IEEE 1547-2018**. Se registran revisiones de UL 1741 fechadas **21-05-2026** y **14-08-2026**
  (sin confirmar qué cambió en cada una). **No se encontró vía de certificación UL para IEEE 2800**
  a 2026.
- **El plazo duro:** **NERC PRC-029-1**, aprobada vía **Orden FERC 909** (24-07-2025), **efectiva el
  01-10-2026**; requisitos de diseño para recursos **no-BES** hacia **01-01-2027** (o la fecha
  efectiva, la que sea posterior). Un recurso basado en inversores que no aguante la perturbación
  como especifica la norma queda **fuera de cumplimiento** — y la vía práctica de arreglo es
  **firmware**, lo que mete a esta región de lleno en el plano aunque no tenga registro.
- **Límite de alcance que conviene decir en una propuesta:** un certificado UL 1741 SB **sobre el
  inversor no hace conforme a la planta en su punto de interconexión**.
- **Oportunidad:** `Receta 190` — comprobador de **alcance** de certificado por utility, con el
  expediente de re-confirmación del fabricante como adjunto.
- ⚠️ **Todo lo anterior es secundario** (blogs de proveedor, guías de certificadores, resúmenes de
  despacho). los registros del sector (NERC, FERC, UL) **no fueron alcanzables** (`§247`).
  **Verificar con el NRTL emisor antes de contractualizar** (`G46-1`).

#### 🗂️ Pase 47 (2026-12-12) — North America · el registro del equipo conectado: **la única de las cuatro regiones SIN registro por equipo, y su comunidad abierta se ha ido entera al trámite ANTERIOR**

**Qué hay, medido.** No existe registro federal por equipo conectado. Lo que hay es **proceso**, no
corpus:

| Instrumento | Qué obliga | Estado |
|---|---|---|
| **FERC Order 2222** | que RTO/ISO y distribuidoras tengan procesos de **registro y revisión** de DER **no discriminatorios** | vigente, implementación por RTO |
| **Maryland (PSC)** | *DER Registry Roadmap* comparando **registro centralizado público** frente a **registros por distribuidora**; informes trimestrales **CONFIDENCIALES** de registro de DER a Exelon y Potomac Edison | **redactándose** |
| **Indiana (IURC)** | las distribuidoras proponen registro estatal de **AGREGADORES** con requisitos mínimos y listado transparente | propuesta |

⇒ **El deber se expresa como procedimiento y el dato resultante es CONFIDENCIAL donde existe**
(Maryland lo ordena así explícitamente). **No hay corpus que leer**, y por eso el tier abierto del
registro es **0**.

🥇 **Y la oferta abierta no desaparece: se DESPLAZA al trámite anterior.** `interconnection queue`
= **85 repos**, con [`ranajahanzaib/interconnection-queue-triage`](https://github.com/ranajahanzaib/interconnection-queue-triage)
(**MIT**, 3★) y `grid-interconnection-economics` (**MIT**, 3★) **tocados el 2026-12-11**, y
`selormdzakpasu/gen_interconnection_queues` recopilando las colas de los **siete ISO**. Para la
generación grande, `EIA-860` = **26 repos** (techo 1★).
⇒ **Cada comunidad construye el artefacto que su jurisdicción publica.** Alemania publica el
registro y tiene 50 repos; EE. UU. publica la cola y tiene 85.

**La lectura comercial.** A una utility norteamericana **no se le vende «cumplimiento del
registro», porque no hay registro que cumplir.** Se le vende **inventario de lo ya conectado**, y
el argumento no es regulatorio sino de **deuda de datos**, que el propio sector reconoce: Deloitte
describe a las utilities entrando en 2026 **lastradas por deuda técnica y de datos**, lo que limita
su avance en IA. La pieza de conciliación de la `Receta 191` **es la misma** y se reutiliza aquí
(`Receta 194`).

⚠️ **Contexto de demanda, y es de consultoría:** la EIA proyecta el consumo eléctrico de EE. UU. de
**4.195 mil M kWh (2025) a 4.268 mil M kWh (2026)**; la NCSL documenta el debate de una **moratoria
de 10 años** sobre la capacidad de los estados de regular la IA; la guía de la **NERC** sigue
tratando la IA como **apoyo a la decisión** y no como operación autónoma. **Ninguna fuente primaria
fue alcanzable** (`G47-1`).

#### El deber de ACTUALIZAR el registro — North America (added 2026-12-12, pase 48)

**No hay registro que actualizar, y ése es el hallazgo regional.** No se encontró registro federal
ni deber federal de aviso de baja. El deber existe **repartido entre estado y contrato de
interconexión**, y las cuatro piezas medidas **no comparten plazo, ni dirección, ni destinatario**:

| Jurisdicción | Plazo | Dirección | A quién se avisa | Fuente |
|---|---|---|---|---|
| Luisiana (regla publicada) | **30 días** tras el último día de generación; desmantelar en **18 meses** | retrospectivo | **departamento estatal** | secundaria |
| California (borrador 30-04-2026) | sin plazo leído | — | **la utility**; el deber es **del cliente** | secundaria |
| Maryland (borrador 04-2026) | **30 días** | **prospectivo** | **PSC + condado** | secundaria |
| RCMU (acuerdo de interconexión) | **30 días** | **prospectivo** | **la utility** | secundaria |

🔴 **El dato que cambia el encuadre: en el borrador de California la propia Comisión afirma que
CARECE DE COMPETENCIA para exigir parte de ese reporte.** ⇒ No es un plano de sincronización
registral: es un plano de **obligaciones de aviso**, y el producto correcto es un **rastreador por
(estado × utility)** (`Receta 202`), no un sincronizador.

⚠️ **Y la trampa de signo vive aquí:** las dos colisiones medidas de `sign_collision()` son
**Luisiana (30 días DESPUÉS) contra Maryland y RCMU (30 días ANTES)** — **60 días de horquilla
sobre el mismo numeral y la misma unidad** (`T347`).

**Presión de contexto, que es el argumento de urgencia:** FERC emitió el **18-06-2026** órdenes del
**§ 206 FPA** a los seis operadores regionales para acelerar la conexión de gran carga (30 días para
responder), con la demanda de datacenter proyectada de **61,8 GW** (2025) a **134,4 GW** (2030).
**Acelerar altas sin arreglar bajas degrada el censo de activos sobre el que se decide la propia
cola de conexión** (`T357`).

**Oportunidad, en una línea:** vender **determinación de obligaciones de aviso** y limpieza del
censo de activos — **no** integración registral. ⚠️ **Rango de cuota de ingresos de la región: esta
KB tiene lecturas en conflicto (`~37 %`-`~42 %` según pase); se cita el rango o nada.**


#### El deber de RECTIFICAR el asiento erróneo — North America (added 2026-12-13, pase 49)

🥇🥇 **Corrección a `T354` de esta KB.** El `pase 48` concluyó que en North
America *«no hay registro: hay avisos contractuales por utility y estado»*.
**Para este plano eso es incompleto: existe un deber federal de corrección y
tiene multa diaria asociada.** El **Form EIA-860** instruye al respondent a
*verificar la información que la EIA le presenta y, si es incorrecta, revisar la
entrada y aportar el dato correcto*; y si tras la presentación anual toma o
decide una acción no reportada (alta, baja, *uprate*/*derate*), debe **avisar a
la EIA lo antes posible** y el personal de la agencia le **asiste en enmendar**
su declaración.

🔴 **Y el canal es el hallazgo: `EIA-860@eia.gov`.** La corrección de datos de
**placa de características** de años anteriores se hace **enviando una imagen
de la placa** por correo. ⇒ 📌 **Un deber federal con sanción diaria cuyo medio
de cumplimiento es un correo electrónico y una fotografía. No hay API, no hay
formulario de rectificación, no hay acuse estructurado.**

Clase: **`STANDING`** — pero el plazo es *«as soon as practical»*, **sin
numeral** (`T369`). ⇒ **Se puede prometer detección y expediente; no se puede
prometer un plazo, porque la norma no da uno.**

⚠️ **Dos cifras que NO se publican como dato del 860, a propósito:** el umbral
de resubmisión del **5 %** está confirmado para **EIA-800 / EIA-814** y **no**
para el 860 (`G49-3`); y la multa de **10.633 USD/día** por violación bajo
15 U.S.C. 772(b) procede de **una** versión de las instrucciones y puede estar
reajustada (`G49-4`). **Decirlas sin verificar es inventar el disparador.**

**Oportunidad.** Reconciliación padrón-propio ↔ volcado EIA, con expediente
fotográfico por hallazgo y **cola de salida humana** (`Receta 208`). El contexto
de 2026 ayuda: con FERC ordenando en junio a seis RTO/ISO acelerar la
integración de grandes cargas y con la pelea de jurisdicción federal-estatal
abierta, **la calidad del padrón de generación es el insumo de todas esas
decisiones**. ⚠️ **Texas queda fuera del alcance de esas órdenes federales.**
### EMEA

#### 🧭 Pase 52 (2026-12-18) — EMEA · la puerta nº 25: **el deber mejor escrito de las 25 puertas, con cuatro elementos obligatorios en la negativa — y CERO repos en GitHub**

🥇🥇 **Alemania, § 111a EnWG, leído en TEXTO PRIMARIO** por el canal de espejos
markdown (`bundestag/gesetze/master/e/enwg_2005/index.md`, **713.626 B**,
`sha256₁₂ 2309e4241494`). ⚠️ **Versión NO establecida — ver `G52-1` y `T394`:**
el fichero **no trae `stand`, `quelle` ni `doknr`** y es por tanto de la clase
**INDATADA**. El contenido está corroborado de forma independiente por búsqueda;
la corroboración es del **contenido**, nunca de la **vigencia**.

**Lo que el § 111a obliga, literal:**

| Elemento | Texto |
|---|---|
| Obligados | *«Energieversorgungsunternehmen, **Messstellenbetreiber** und Messdienstleister»* — 🥇 **el operador del punto de medida está DENTRO**, lo que engancha esta puerta con la nº 24 |
| Reloj | *«innerhalb einer Frist von **vier Wochen ab Zugang** beim Unternehmen zu beantworten»* |
| Materias | conexión a la red, suministro **y MEDICIÓN de la energía** |
| Si no se estima | *«die Gründe **in Textform** darzulegen»* |
| + | citar el procedimiento del § 111b **con dirección y página web** del órgano |
| + | declarar que **está obligada a participar** |
| + | 🔴 **publicarlo en su propia web** (*«auf seiner Webseite»*) |
| + | 🥇 **informar a las OTRAS empresas** de la cadena si pueden subsanarla |

Y el § 111b cierra el mecanismo: la participación **es obligatoria** para la
empresa, y la solicitud del consumidor *«ist erst zulässig»* **cuando el § 111a
ya ha fallado** ⇒ 🥇 **el vencimiento del plazo no es una sanción: es la LLAVE de
la instancia siguiente.** La Schlichtungsstelle Energie es **gratuita** para el
consumidor; **máx. 30 EUR** por reclamación manifiestamente abusiva y sólo tras
aviso previo (§ 111b(6), fuente secundaria). Régimen en vigor desde
**2011-08-04**.

🔴 **Y el contraste que define la región:** este deber, el más detallado de las
25 puertas —**cuatro elementos obligatorios en una sola respuesta negativa**—
tiene **CERO software**. `Schlichtungsstelle` → **0 repos en GitHub**. El
término del órgano que la ley obliga a nombrar **no existe como token de
software**. 📌 **Ningún helpdesk abierto modela «una respuesta negativa es
INVÁLIDA si le falta uno de estos cuatro elementos», y ahí está el entregable.**

**Reino Unido — el mismo deber, reloj distinto, y una reforma en conflicto.**
Acuse en **2 días hábiles**, resolución en **8 semanas**, *deadlock letter* para
escalar antes, y **12 meses desde la respuesta final** para acudir al Energy
Ombudsman.

🥇 **Aquí aparece la figura que el `pase 51` no tenía:** el plazo del consumidor
(12 meses) **empieza a contar con un acto de la propia empresa** —su carta de
respuesta final—. ⇒ **El obligado fija el arranque del reloj de su contraparte.**
El `pase 51` encontró un reloj relativo a un evento *fijado por otro
instrumento*; éste es relativo a un evento **que fija el propio deudor**.

⚠️ **Conflicto publicado y NO resuelto (`G52-2`).** Cuatro fuentes dan cuatro
versiones de la reforma: (a) traslado automático al Ombudsman a las **6 semanas**
con consentimiento previo; (b) la espera **se reduce de 8 a 4 semanas**; (c) en
**junio de 2026** el Gobierno dijo que la recortaría a **6 semanas** y la propia
web del Ombudsman sigue diciendo 8 hasta que entre en vigor; (d) se obligará a
pagar compensación cuando no se cumplan sus resoluciones. **Ninguna confirmada
contra fuente oficial; eur-lex y los hosts normativos siguen rechazados.**
**No se promedia y no se elige** (regla 16).

#### 🧭 Pase 51 (2026-12-17) — EMEA · la puerta nº 24: **la única región que pone la prueba EN MANOS DEL CONSUMIDOR, y el precio es que el criterio no se puede adaptar**

**El deber, leído en texto primario.** **MessEG** (*Mess- und Eichgesetz*,
122.080 B, `stand: Art. 38 G v. 23.10.2024`) y **MessEV** (227.025 B, `stand:
Art. 13 V v. 11.12.2024`), ambos leídos íntegros desde el espejo
`Gesetze-fuer-KI/bundesrecht` (push **hoy**), más la **directiva MID
2014/32/EU** (Anhang V para el `EU-Elektrizitätszähler`, Anlage 3 Nr. 3 MessEV).

**Lo que hace única a la región:** el obligado no sólo mide bien, sino que
**entrega al cliente un registro firmado que el cliente puede verificar con
software independiente**. De ahí que exista un **verificador de referencia**
publicado (`SAFE-eV/transparenzsoftware`, **Apache-2.0 por referencia**) y una
familia de verificadores desplegados (**Chargy**, AGPL-3.0, 6 repos, empujados
el 2026-12-16 y el 2026-12-17).

🔴 **Y el precio: el criterio es CC BY-ND 4.0.** La especificación OCMF se puede
**implementar** pero no **publicar adaptada**. ⇒ **Un estudio puede construir
todo el ingest, el parser, el expediente y el panel; no puede publicar una
variante del criterio ni embeber el texto de la especificación en documentación
derivada.** `G51-1`, punto de revisión legal.

**Los plazos que mandan el calendario de un encargo** (Anlage 7 MessEV): punto de
recarga **8 años** (Nr. 6.7), electrónico **8** (6.3), inducción **16** (6.1),
continua **4** (6.4), transformador de medida **sin plazo** (6.6). Registros de
intervención: **3 meses tras expirar la Eichfrist, máximo 5 años**
(§ 31(2) Nr. 4 MessEG) — con la aritmética cruzada de `G51-2`.

🥇 **El encargo con mejor forma de la región, y sale del propio texto:**
**§ 35 MessEV**, prolongación de la Eichfrist **por muestreo estadístico de un
lote**, *«nach anerkannten statistischen Grundsätzen»*. Un operador con
cientos de miles de contadores **no los sustituye cada 8 años: muestrea**. Eso es
formación de lote, dimensionado, selección aleatoria, decisión y expediente
defendible ante la autoridad. **`Receta 215`.**

**Contexto regulatorio de IA de la región que toca a este plano** (secundarias):
el acuerdo político del **Digital Omnibus on AI** del **2026-05-07** movería la
fecha de conformidad del **Anexo III** del AI Act de agosto de 2026 a
**2027-12-02** — ⚠️ **no es derecho hasta su adopción y publicación en el DOUE;
hasta entonces rigen los plazos originales**. La **Hoja de Ruta Estratégica de
Digitalización e IA en Energía** de la Comisión (**2026-06-03**) incluye esquema
de calificación de centros de datos, marco de intercambio transfronterizo de
datos y ~**265 M€** de I+i. **Ofgem** publicó guía ética de IA en mayo de 2025 y
**segunda edición en mayo de 2026**, con un *sandbox* de 12 meses anunciado para
finales de otoño de 2026 **que aún no había abierto**.

🔴 **`www.ptb.de` RECHAZADO por política de red**, junto a
`gesetze-im-internet.de`, `eur-lex.europa.eu` y `bundesnetzagentur.de` — 4 de 4,
con la causa literal del proxy (*connect_rejected, HTTP 403*). **Es el 24.º pase
sin host normativo primario, y es AJUSTE DE ENTORNO, no carencia de
investigación**: la norma se leyó íntegra por el canal de espejos.
⚠️ **El PTB es el instituto que certifica este mismísimo plano.**

#### Pase 50 (2026-12-15) — retención y supresión: **la única región con el deber ESCRITO, NUMERADO y ahora LEÍDO EN PRIMARIO**

**El deber, en texto.** § 9 MaStRV (Alemania), leído en cuatro espejos
convergentes y citable por el que lleva procedencia
([`Gesetze-fuer-KI/bundesrecht`](https://github.com/Gesetze-fuer-KI/bundesrecht),
`doknr: BJNR084210017`, `stand: Art. 1 V v. 8.10.2026`):

| Limbo | Plazo | § |
|---|---|---|
| Baja de oficio | **3 meses** | § 9(2) f. 1 |
| Baja tras oposición | **24 meses** | § 9(2) f. 3 |
| Datos de protocolo | **6 meses** | § 17(4) f. últ. |
| Vigilancia y estadística | 🔴 **ninguno** | § 9(3) |
| **Entrega previa al Bundesarchiv** | **obligatoria** | § 9(5) + § 5(3)(5) BArchG |

🥇 **Es el deber más completo de las 23 puertas: tiene responsable (BNetzA),
plazos numéricos, un disparador por oposición, un custodio nombrado y una
derogación del RGPD identificada (art. 89).** Y aun así **no admite SLA**, por el
limbo del § 9(3).

**Retención de DATO MEDIDO en la región (eje distinto, `G50-4`), toda
secundaria:** el código de contadores irlandés exige conservar **7 años
completos** de datos medidos por contador registrado (DPIA de ESB Networks);
National Grid fija **5 años** para datos de consumo; ENWL describe un borrado
automático en ciclo de **7 años**; SP Energy Networks usa *«periodo de control de
precios + 2 años»*; Ofgem documenta **13 meses** en el propio contador. 🔴 **Y el
dato más interesante: la Recomendación de la Comisión de 2011 sobre contadores
inteligentes DECLINA fijar un plazo único porque «depende de la finalidad»** —
es decir, **el regulador europeo se negó explícitamente a poner el número que
Alemania sí puso.**

**Los repos del plano son alemanes, los tres:**
[`supernova1963/eedc-homeassistant`](https://github.com/supernova1963/eedc-homeassistant)
(**MIT**, 52 ★, **7× `Löschfrist`**),
[`Gr33ndev/OpenAmpere`](https://github.com/Gr33ndev/OpenAmpere) (**MIT**, 13 ★,
17× `retention`),
[`KyleDerZweite/dno-crawler`](https://github.com/KyleDerZweite/dno-crawler)
(**MIT**, 2 ★). Más el sustrato de red publicado por los propios operadores:
`Grid2Op` y `powsybl` (RTE, **MPL-2.0**), `power-grid-model` y `openSTEF`
(Alliander / LF Energy, **MPL-2.0**), `OpenEMS` (**AGPL-3.0**, 1.671 ★; en 2026
Fraunhofer ISE y FENECON publicaron sobre él la implementación abierta de
comunicación con contador vía jEEBus).

**Marco de política (secundario):** la **Hoja de Ruta Estratégica de
Digitalización e IA en el Sector Energético** de la Comisión (3-6-2026) organiza
el asunto en tres pilares —energía para la IA, IA para el sistema energético, y
**gobierno de datos**— y es **comunicación de política, no legislación
vinculante**; le siguió una propuesta de modificación del Reglamento del Mercado
Eléctrico (17-7-2026). ⚠️ **Las fechas del AI Act y su Anexo III siguen en
conflicto entre fuentes secundarias (`G50-6`, heredado de `G1086-2` de
`automotive` y `G1084-5` de `education`): ningún material de cliente puede citar
una fecha de alto riesgo.**

🔧 **Oportunidad concreta:** es la **única** región donde la `Receta 210` se vende
como **cumplimiento literal de una norma citable**, con el texto como dato
versionado. **Y el gancho comercial es el § 9(5):** casi ningún integrador modela
la entrega al archivo, porque implementar `DELETE` produce el mismo resultado
observable. **Es un defecto invisible en pruebas y visible en una auditoría.**

#### 🆕 Pase 28 (2026-12-02) — EMEA · el hogar protegido: **el deber se volvió un deber de REPORTE, y Alemania publica la ratio 18:1 que demuestra que el proceso es el producto**

**Ancla regulatoria primaria (y es nueva de 2026):**

- **Art. 28(1) Dir. (UE) 2019/944**: los Estados definen «cliente vulnerable», concepto que
  puede incluir la **prohibición de desconexión en momentos críticos**.
- **Art. 28a Dir. (UE) 2019/944** (añadido por la reforma de 2024): los Estados deben asegurar
  que los clientes vulnerables y en pobreza energética estén **plenamente protegidos frente a
  la desconexión eléctrica**.
- **Recomendación (UE) 2026/1001, de 30 de abril de 2026** — sobre protección frente a las
  desconexiones energéticas; invoca los arts. 28 y 28a y el art. 28 de la Dir. (UE) 2024/1788 (gas).
- **Doc. del Consejo ST-8824-2026, de 4 de mayo de 2026** — pide **monitorizar tasas de
  desconexión, sus CAUSAS y los planes de pago**. ⬅ **Esto convierte el deber de no cortar en un
  deber de MEDIR y REPORTAR**, que es precisamente lo que ningún sistema incumbente modela.

**Ancla cuantitativa (Alemania, Monitoringbericht 2026 de BNetzA/BKartA):**

| Magnitud | 2025 | 2024 |
|---|---|---|
| **Avisos de corte** (*Sperrandrohungen*) emitidos por comercializadoras | **≈ 4,6 M** | ≈ 4,6 M |
| **Cortes ejecutados** (electricidad) | **254.624** (+7 %) | 238.072 |
| Cortes de gas | 34.018 | — |
| Concentración regional | NRW: **82.155** (2024) = más de ⅓ nacional | — |

> **La ratio es el hallazgo: ≈ 4,6 M de amenazas → 254.624 cortes ≈ 18 : 1.** Por cada corte
> ejecutado hay ~18 expedientes que se abrieron y **se resolvieron sin cortar**. **El producto
> no es el corte: es el procedimiento** — y 18 de cada 19 veces su resultado es que el corte no
> ocurre. Ningún repo de ninguna región modela ese expediente.

**Ancla probatoria (Reino Unido, Ofgem):** desde el **8-nov-2023**, antes de instalar un
contador de prepago **sin consentimiento** la comercializadora debe hacer **≥ 10 intentos de
contacto** y una **visita de bienestar**, con prohibición absoluta en los hogares de mayor
riesgo (p. ej. con menores de 2 años) y **30 £ de crédito por contador**.

- **Revisión de cumplimiento de mercado (3-jun-2026): 1.925 instalaciones INDEBIDAS**, con
  compensaciones y cancelación de deuda; un comercializador acordó **18,6 M £** adicionales.
- **Evaluación de proceso fase 1 (28-oct-2026)**: la deuda subió tras la moratoria de
  feb-2023 y **sigue elevada**; aplicación **inconsistente** entre comercializadoras; caída
  **«indicativa»** del 36 % en auto-desconexión severa — **Ofgem subraya que es indicativa, no
  probada**.
- Estrategia conjunta de deuda energética (*energy debt circuit breaker*, oct-2026), que
  incluye revisar las reglas de prepago involuntario.

> **1.925 instalaciones indebidas es la medida del fallo de la cadena probatoria**, no del
> fallo de la norma. La norma existe y es explícita; lo que no existe es el sistema que
> **pruebe** los 10 intentos y la visita. Ahí está el engagement.

**Oferta open source EMEA del plano — y el arbitraje de licencia:** la actuación sobre el
contador tiene una vía **Apache-2.0** ([`OSGP/open-smart-grid-platform`](https://github.com/OSGP/open-smart-grid-platform),
120 ★, NL) frente a la familia **GPL-2.0** de [`Gurux`](https://github.com/Gurux/gurux.dlms.java)
(FI, 5 lenguajes) y a **BUSL-1.1** en [`u9n/dlms-cosem`](https://github.com/u9n/dlms-cosem)
(SE, 124 ★, **no open source**). **Las estrellas apuntan otra vez a la respuesta equivocada.**
Del lado del deber, EMEA aporta sólo [`blackwellrd/fuel_poverty_refined`](https://github.com/blackwellrd/fuel_poverty_refined)
(**BSD-3**, 1 ★) y [`h0me5k1n/eon-next-prepay`](https://github.com/h0me5k1n/eon-next-prepay)
(**MIT**, 0 ★).

⚠️ **Huecos EMEA declarados tras buscarlos:** `Ofgem` devuelve un paquete de **bioinformática**
(`ofGEM`) antes que cualquier cosa del regulador; `"priority services register"` +
`"vulnerable customer"` → 29 repos, **todos de fraude bancario** bajo guías de la FCA. **No
existe implementación abierta del Priority Services Register británico**, que es el censo mismo
de los hogares protegidos.


#### Pase 26 (2026-12-01) — EMEA · continuidad del suministro: **la única región donde el indicador ya mueve dinero en una dirección y en la otra**

**Grado de fuente: SECUNDARIO.** `ofgem.gov.uk` da **HTTP 000** por el proxy; las cifras de
abajo vienen de prensa y de informes de terceros que citan a Ofgem.

**EMEA es la región donde este plano está más maduro, y la madurez se mide en libras.** El
régimen del Reino Unido es el **Interruptions Incentive Scheme (IIS)** dentro de **RIIO-ED2**,
con guía de reporte propia (*RIIO-ED2 Annex F — Interruptions*). Las unidades no son SAIDI/SAIFI
sino **CI** (*Customer Interruptions*) y **CML** (*Customer Minutes Lost*).

**Y no es sólo reporte: es premio y castigo.** El informe anual ED 2024-25 de Ofgem
(publicado en enero de 2026) muestra resultados de incentivo por DNO que se reportan como
**NPg −£17,1 M**, **NGED +£13,8 M** y **SP Energy Networks/ENW +£11,6 M**, con el IIS entre las
áreas señaladas. Se reporta además que **12 de 14 DNO** incumplieron objetivos ambientales.
Un tercero (Imperial Consultants) afirma que las CI **cayeron de 86,60 a 39,71** desde el
inicio del esquema — **cifra de tercero, no de Ofgem, y marcada como tal**.

⇒ **La diferencia estructural con las otras tres regiones:** aquí el indicador es un
**instrumento de ingresos bidireccional**, no una obligación de publicar ni una multa. Un DNO
con un expediente de interrupciones mejor documentado **cobra**. Eso cambia el comprador: no es
*compliance*, es la unidad que defiende el *allowed revenue*.

**Marco de IA que aplica encima (secundario):** la Comisión publicó el **2026-06-03** una
*Strategic Roadmap for Digitalisation and AI in the Energy Sector* (comunicación de política,
no norma vinculante), organizada en tres pilares (*Energy for AI*, *Digitalisation and AI for
the Energy System*, *Data for AI*), y el **2026-07-17** una propuesta de **modificación del
Reglamento del Mercado Eléctrico**. El marco horizontal sigue siendo el **AI Act, Reglamento
(UE) 2024/1689**, y la pregunta operativa es la **clasificación de alto riesgo**. Se reportan
~**75 M€** de Horizon Europe para IA en energía y una declaración de intenciones de **14**
asociaciones industriales europeas. La Comisión misma señala que la adopción es **despareja**
por requisitos de seguridad de infraestructura crítica, gobernanza fragmentada y escaso
intercambio de datos.

**Hueco declarado:** no se ubicó el régimen de continuidad de **ARERA** (Italia), ni la norma
**EN 50160** de calidad de tensión, ni los esquemas de Alemania, Francia o España, ni nada de
Oriente Medio y África para este plano. `ARERA` tiene **0** menciones en esta KB y sigue en 0:
**se buscó, no se encontró, y se dice.**

##### 985-EMEA — Oportunidades

- **985-EMEA-1 · Expediente CI/CML para el *reopener*.** El entregable es el paquete de reporte
  del IIS con **trazabilidad por evento**, pensado para una revisión donde el regulador puede
  mover ±£17 M. La palanca no es la media: es **qué eventos entran en CI y en CML**, y poder
  demostrarlo.
- **985-EMEA-2 · El AI Act como entregable, no como obstáculo.** Un motor de indicador que
  alimenta decisiones de inversión regulada cae en la zona donde la **clasificación de alto
  riesgo** hay que argumentarla. La Receta 2 de este archivo ya tiene la forma para
  *forecasting*; aquí se replica para **continuidad**, y el expediente de clasificación es
  facturable por sí mismo.
- **985-EMEA-3 · La base permisiva existe y es europea.** [`PVKonovalov/flisr`](https://github.com/PVKonovalov/flisr)
  (**MIT**, el FLISR más maduro del mundo con 4 ★) es sustrato real. La tesis islandesa sobre
  **el ADMS de Veitur** ([`guddijon/…`](https://github.com/guddijon/MSc-Thesis-Veitur-FLISR-supplement))
  demuestra que **hay demanda de utility real en la región** — pero su licencia es
  *«© 2027 … All rights reserved»*, **datos propiedad de Veitur Utilities** y código sólo para
  revisión académica: ⇒ **sirve como evidencia de mercado, NO como componente.**

### Pase 25 (2026-11-30) — ACV y huella de carbono: EMEA es donde la obligación **ya es exigible**, y el régimen se simplificó en el mismo año

- 🔴 **CBAM en régimen definitivo desde el 2026-01-01.** El estatus de **declarante CBAM
  autorizado** es **obligatorio** para importar bienes CBAM al territorio aduanero de la UE desde
  esa fecha. **La primera declaración anual cubre las importaciones de 2026 y vence el
  2027-09-30.** Un solicitante que presentó su solicitud antes del **2026-03-31** puede seguir
  importando provisionalmente hasta que la autoridad resuelva.
- ⚠️ **Detalles en conflicto entre fuentes, y se declaran como tales:** el umbral de exención de
  **50 t/año** (que sustituyó al umbral por valor) — **las fuentes discrepan sobre si electricidad
  e hidrógeno quedan excluidos de esa exención**, con una afirmando que el importador de
  electricidad o hidrógeno necesita autorización *siempre*, sea la cantidad que sea. **Para energy
  esa discrepancia es precisamente la que importa** y hay que resolverla contra el texto del
  Reglamento, no contra guías de proveedor. También están en conflicto el calendario de compra y
  entrega de certificados (50 % de tenencia trimestral desde 2027 vs. compra y entrega desde
  febrero de 2027). El factor de asignación gratuita decrece desde **97,5 % en 2026** hasta 0 % en
  2034.
- **CSRD, tras el Ómnibus I — el ámbito se estrechó:** la Directiva **(UE) 2026/470** limita el
  reporte ESRS y de Taxonomía a entidades de la UE con **>1.000 empleados y >450 M€ de volumen de
  negocio**, y **saca a las pymes cotizadas** del ámbito obligatorio; aplica a ejercicios que
  comiencen a partir del **2027-01-01**. Las ESRS revisadas (Reglamento Delegado **(UE) 2026/1563**)
  **recortan los puntos de dato obligatorios en más del 60 %** y el total en más del 70 %, y
  **eliminan las normas sectoriales**. ⚠️ Las fechas del trámite (adopción 2026-07-03, publicación
  2026-09-21, entrada en vigor 2026-11-10) **están en conflicto entre fuentes** y varias guías
  siguen describiendo las ESRS revisadas como borrador: se citan con la reserva y se verifican
  contra el *Diario Oficial* antes de usarse en una propuesta.
- 🔴 **La lectura estratégica, y es contraintuitiva: el régimen obligatorio se ABLANDÓ y el
  fronterizo se ENDURECIÓ el mismo año.** CSRD cubre menos empresas con menos puntos de dato;
  CBAM empezó a cobrar. **El trabajo se desplazó de *reportar sobre uno mismo* a *demostrar el
  carbono incorporado de lo que se importa*** — que es un problema de ACV de producto y de
  cadena, no de memoria de sostenibilidad.
- **Origen del software: EMEA escribe casi todo el stack de ACV.** openLCA (GreenDelta, Alemania,
  MPL-2.0, 273★), Brightway (Suiza/Alemania, BSD-3), `premise` y la suite completa del **Paul
  Scherrer Institute** (Suiza, BSD-3/MIT, 22 repos), `lca_algebraic` (Mines Paris, BSD-2),
  `optimex` (RWTH Aachen, BSD-3), `PELCA` (Mitsubishi Electric R&D **Europe**, LGPL-3.0),
  `cabestan` (hubblo, Francia, Apache-2.0), y **PACT/WBCSD** (Ginebra).
- 🔴 **El hueco de EMEA es el que paga: CBAM no tiene software abierto.** La consulta
  `CBAM carbon border adjustment` devuelve **33 repos en total**, el techo es **3★**, y **casi
  todos sin licencia**; el único MIT real es [`jndunlap/cbam-api`](https://github.com/jndunlap/cbam-api)
  (**MIT**, 1.071 B, 2★, push 2025-11-24, autor único). **El régimen con la fecha más dura del
  plano tiene el inventario abierto más pobre del plano.**

**Contexto regulatorio (verificado con matices)**: la Comisión publicó en **junio de 2026** la
hoja de ruta **COM(2026) 501** de digitalización e IA en energía, que compromete construir
**foundation models para gestión y planificación de red**, con financiación modesta de
**~EUR 75 M para 2026-2027**. Un marco de intercambio transfronterizo de datos energéticos se
desarrollaría **desde 2027**. Sobre el **AI Act**: el Digital Omnibus movió el calendario y las
obligaciones de alto riesgo del Anexo III aplicarían desde el **2 de diciembre de 2027**
(Reglamento (UE) 2026/1744); la guía de clasificación de la Comisión seguía en **borrador**, con
versión final esperada a fines de 2026. En **Alemania, BNetzA asumió la supervisión de IA el 29 de
julio de 2026**.

- **Oportunidad 1 — Conformidad AI Act para operadores de red**: gestión de red y load forecasting
  se tratan generalmente como **alto riesgo**. Hay una ventana de ~12 meses antes de diciembre de
  2027 para construir el expediente técnico, la gestión de riesgos y la supervisión humana. Es
  trabajo de ingeniería facturable con fecha límite legal.
- **Oportunidad 2 — Integración del stack de origen EMEA**: `powsybl` (RTE), `power-grid-model`
  (Alliander), `openSTEF` (LF Energy), `Grid2Op` (RTE), `dpsim` (RWTH Aachen) son todos MPL-2.0 y
  escritos por los propios operadores. Responden la pregunta de **soberanía digital** antes de que
  el cliente la haga.
- **Oportunidad 3 — Movilidad eléctrica**: `evcc` (7638 ★) y `SteVe` muestran dónde está la masa
  crítica real de la comunidad europea. Agregación de carga y V2G sobre base probada.
- **Players a tener en cuenta**: Enedis, E.ON, Stedin e i-DE ya exploran IA; **Eurelectric** corre
  un workstream de IA y digitalización llamado **Digitopia**.
- ⚠️ Las fechas del AI Act provienen de blogs de consultoría y **se contradicen entre sí**
  (varias fuentes antiguas decían agosto de 2026). Verificar contra el Diario Oficial antes de
  comprometer un plan de cumplimiento.


**Actualización del segundo pase (2026-11-20)** — segunda confirmación independiente, y un límite
de verificación que hay que dejar de pedir:

- **El AI Act: la fecha queda confirmada por búsqueda independiente** (nueve fuentes secundarias
  concordantes). El **Digital Omnibus on AI, Reglamento (UE) 2026/1744**, se publicó en el Diario
  Oficial el **24 de julio de 2026** y entró en vigor el **27 de julio de 2026**. Mueve el alto
  riesgo **autónomo del Anexo III** del 2 de agosto de 2026 al **2 de diciembre de 2027**, y el
  **embebido en productos regulados del Anexo I** al **2 de agosto de 2028**. **Difiere la
  aplicación, no los requisitos.**
- ⚠️ **La verificación primaria que pidió el pase anterior no es posible desde este entorno**:
  `eur-lex.europa.eu` devuelve **HTTP 403 del proxy** (política de red), igual que `huggingface.co`
  y `gitee.com`. No es un fallo transitorio: **dejar de pedirla en cada pase** y marcar la fecha como
  "concordancia de múltiples fuentes secundarias", que es lo que es. Si un cliente firma un plan de
  cumplimiento, la cita debe salir del Diario Oficial consultado **fuera** de esta KB.
- **Dos ventanas con fecha propia, ambas vendibles**: (1) el **modelo de contrato de conexión a red
  para datacenters** comprometido por la Comisión para el **segundo semestre de 2026**, respaldado
  por una declaración de intención de **catorce asociaciones industriales europeas**; (2)
  **AI.grids**, iniciativa para construir un **modelo de IA compartido para operación de red**,
  lanzada con acuerdo de proyecto el **3 de junio de 2026**. La segunda es la que puede convertirse
  en estándar de facto: estar dentro vale más que venderle a un TSO aislado.
- **Contrapeso que conviene decir en la reunión**: la prensa del **19 de noviembre de 2026** describe
  proyectos de IA frenados en Europa por red tensionada, competencia por agua y electricidad y
  oposición local, y las cinco "AI gigafactories" de la UE con disponibilidad energética limitada y
  huecos de financiación. La restricción europea **no** es el modelo: es el punto de conexión.
- **Precedente regulatorio nacional a vigilar**: en **Polonia**, el operador de transmisión exige
  **aprobación previa** para sistemas de IA que influyan en el despacho. Una fuente de vendor estima
  **3–6 meses** adicionales de plazo; el número es de vendor, el requisito es el dato. Si otro TSO
  copia el mecanismo, el cronograma de cualquier piloto de despacho cambia.


#### Actualización del tercer pase (2026-11-20)

- **Hay una política industrial europea explícita para IA en energía, con dinero asignado.** La
  Comisión publicó el **Strategic Roadmap for Digitalisation and AI in the Energy Sector**,
  referenciado como **COM(2026) 501, de 3 de junio de 2026**, que incluye una iniciativa insignia
  **`AI.grids`** para un modelo de IA compartido de operación de red. Un documento del Consejo
  (ST-10101-2026) cifra en torno a **75 M€ de Horizon Europe para 2026–2027** dirigidos a redes,
  autoconsumo y almacenamiento, más un marco de intercambio transfronterizo de datos energéticos y
  entrenamiento de modelos **a desarrollar desde 2027**.
- **Por qué importa para posicionarse**: un roadmap con fondos y una iniciativa nombrada es un
  calendario de licitaciones. El socio natural no es el cliente final sino el consorcio.
- **Regulación nacional que ya añade plazo**: se reporta que el TSO polaco **PSE** exige aprobación
  previa para sistemas de IA capaces de influir en el despacho, con **3–6 meses** de impacto en
  cronograma. En Alemania aplican los requisitos de **Bundesnetzagentur** y el régimen **KRITIS** de
  infraestructura crítica. Esto se presupuesta como fase, no como trámite.
- **El AI Act sigue sin confirmación primaria desde este entorno** (ver "Gaps declarados"): el
  desplazamiento del alto riesgo de Anexo III de **2-ago-2026 a 2-dic-2027** vía Digital Omnibus
  tiene concordancia de múltiples fuentes secundarias; una de ellas data el Reglamento (UE)
  2026/1744 como vigente desde el **27-jul-2026**, y no se pudo verificar. Sirve para planear,
  **no para firmar un compromiso de cumplimiento**.

#### Actualización del cuarto pase (2026-11-20)

**Hay dinero asignado, con fecha y cifra.** La *Strategic Roadmap for Digitalisation and AI in the
Energy Sector* de la Comisión Europea (publicada el **3 de junio de 2026**) es una comunicación de
política, **no legislación vinculante** — pero su financiación es concreta: **Horizon Europe
financiará modelos de IA para gestión de red con convocatorias de 30 M€ en 2026 y 20 M€ en 2027**.

**El calendario del AI Act se movió, y esto cambia la conversación con el cliente.** Según Baker
Botts, un acuerdo político del **7 de mayo de 2026** desplaza el plazo de cumplimiento de los
sistemas de alto riesgo del Anexo III del **2 de agosto de 2026 al 2 de diciembre de 2027**.
⚠️ **Condición crítica**: la adopción formal estaba **pendiente**, y hasta su publicación en el
Diario Oficial **los plazos originales siguen en vigor**. Un cliente que ya planificó para agosto de
2026 no debe desmovilizar basándose en un acuerdo político.

Marcos que se acumulan sobre el mismo sistema: **AI Act + NIS2 + REMIT** (bajo REMIT, el trading
energético con IA debe ser transparente, auditable y libre de manipulación de mercado), y en Reino
Unido la guía de **Ofgem *"Ethical AI use in the energy sector"*, segunda edición de mayo de 2026**.

**Oportunidad 4 — Conformidad multi-marco como un solo entregable.** Lo que un operador europeo
necesita no es cumplir el AI Act: es cumplir AI Act, NIS2 y REMIT **sobre el mismo sistema de IA**,
con una sola trazabilidad. Esa consolidación es el trabajo facturable, y el desplazamiento del plazo
a diciembre de 2027 abre la ventana para hacerlo bien en lugar de a la carrera.

**Oportunidad 5 — Captura de Horizon Europe.** 50 M€ en dos convocatorias, dirigidas
específicamente a modelos de IA para gestión de red. El stack de origen EMEA que esta KB ya
documenta —`powsybl`, `power-grid-model`, `Grid2Op`, `openSTEF`, `operatorfabric-core`, todos
MPL-2.0 y todos de operadores de red europeos— es exactamente el perfil que esas convocatorias
esperan. Posicionarse como integrador en un consorcio es una vía de entrada con financiación
pública, no con presupuesto de cliente.

**La oferta sigue siendo EMEA-dominante.** De los repos nuevos de este pase, los de origen EMEA
incluyen `FlexMeasures` (LF Energy), `iec104-python` (Fraunhofer FIT), `Gurux` DLMS,
`JutulDarcy.jl` y `ecalc`/`xtgeo`/`resdata` (Equinor), `PowerDynamics.jl`, `Simplus-Grid-Tool`,
`RL2Grid`, `EV2Gym`, `open-meteo` y los MCP de NESO. **Es la región con mayor oferta open source
del sector, por un margen amplio** — argumento de soberanía tecnológica utilizable tal cual.

#### Actualización del quinto pase (2026-11-20)

**Hay hoja de ruta europea de IA en energía, hay dinero asignado, y la barrera declarada es de
datos — que es precisamente lo que un repo nuevo de esta KB resuelve.**

- **Hoja de ruta de IA para la energía (Comisión Europea).** Alcance declarado: conexiones de red,
  abastecimiento de energía limpia, **servicios de flexibilidad** y recuperación de calor residual.
- **Horizon Europe: ~75 M€ para tecnologías de IA en energía en 2026-2027** (documento del Consejo
  ST-10101-2026, 4 de junio de 2026), con foco en **redes, autoconsumo y almacenamiento**. Es la
  cifra de financiación más concreta que esta KB ha podido situar en EMEA.
- **Legislación prevista en 2026** para acelerar el despliegue de contadores inteligentes y
  establecer **indicadores de rendimiento de red inteligente a escala UE**.
- **Esquema de calificación de datacenters** (eficiencia energética, agua, energía limpia,
  reutilización de calor residual y **flexibilidad**); el acuerdo modelo se esperaba para el segundo
  semestre de 2026.
- **Recomendación regulatoria explícita:** integrar la gestión energética basada en IA **dentro** de
  la regulación de red, y construir un marco UE unificado para **flexibilidad de demanda dirigida por
  IA**.
- **Utilities nombradas** en el informe de la CE como exploradoras de IA: **Enedis, E.ON, Stedin e
  i-DE**. Son nombres accionables para prospección, no un mercado abstracto.

**El dato de adopción, que es el que vale.** Según la lectura de una consultora del *summit* de
utilities de Ámsterdam (marzo de 2026): las utilities europeas se desplazan hacia sistemas basados en
flexibilidad **pero carecen de vías claras de monetización**, y siguen desplegando IA como
**soluciones puntuales aisladas**, con poca integración en sistemas y flujos de trabajo centrales.
Eso describe un mercado de **integración**, que es exactamente lo que esta KB sostiene que es
proponible, y no un mercado de modelos.

**La barrera declarada tiene una respuesta técnica nueva.** El informe de la CE sobre IA en redes
inteligentes cita el cumplimiento de **GDPR**, la recolección de datos y el preprocesado extenso como
obstáculos para **entrenar** modelos. [`OpenSynth-energy/OpenSynth`](https://github.com/OpenSynth-energy/OpenSynth)
(**Apache-2.0**, 77 ★, cohorte LF Energy) publica modelos generadores de **perfiles sintéticos de
consumo de contador**: datos que no pertenecen a ningún consumidor. Para un cliente europeo que no
puede exportar datos de medición, va **antes** de `openstef` en el pipeline. Es el encaje
regulación→repo más limpio de este pase.

**Capa de datos de mercado:** [`fboerman/entsoe-py`](https://github.com/fboerman/entsoe-py) (**MIT**,
745 ★, 270 forks) es el cliente canónico de la API de ENTSO-E y **el repo con más estrellas añadido
en cinco pases**. La alternativa "GridStatus europeo", `jo20ow/Obsyd` (37 zonas de oferta), es
**AGPL-3.0**: no usarla en un SaaS de cliente.

**Lo que sigue sin equivalente abierto en EMEA:** emisiones horarias de red. `open-grid-emissions`
(MIT) sólo cubre EE. UU. Gap medido, no omisión.

**Actualización del sexto pase (2026-11-20) — la UE pasó de principios a hoja de ruta sectorial, con fechas**

Este es el bloque regulatorio que más se mueve y el que más cuidado exige al citarlo (ver la nota de
verificación al final).

- **`Strategic Roadmap for Digitalisation and AI in the Energy Sector`, publicada el 3 de junio de
  2026.** Es una **comunicación de política, no legislación vinculante**, y esa distinción hay que
  decirla en la primera reunión. Señala cambio regulatorio significativo **hacia 2030** y se organiza
  en **tres pilares**:
  1. *Energy for AI* — cómo se alimenta la demanda de la IA.
  2. *Digitalisation and AI for the Energy System* — la IA aplicada a la operación del sistema.
  3. *Data for AI and the Energy System* — el acceso a datos, que es el cuello de botella real.
- **Encaje con el resto del aparato europeo**: se apoya en el *AI Continent Action Plan* y la *Apply
  AI Strategy*, y complementa el *Cloud and AI Development Act*.
- **Seguimiento legislativo con fecha**: el **17 de julio de 2026** se publicó una propuesta de
  **modificación del Reglamento del Mercado Eléctrico**. Aquí deja de ser declarativo: una
  modificación del EMR toca las reglas con las que opera un cliente TSO o DSO.
- **La línea que decide la arquitectura de un copiloto de red**: la Comisión **redactó guías de
  clasificación de sistemas de IA de alto riesgo conforme al artículo 6 del AI Act**. Si un asistente
  de operación de red entra en esa categoría, el *human-in-the-loop* deja de ser diseño y pasa a ser
  obligación — la misma conclusión que la guía de la NERC en North America, por vía legal distinta.
- **Financiación, con su tamaño real**: se reportan unos **75 M EUR** asignados a IA en energía, con
  apoyo de Horizon Europe. Es una cifra de programa, no de mercado: útil para encontrar consorcios y
  convocatorias, no para dimensionar un negocio.
- **Movimiento industrial organizado**: **catorce asociaciones industriales europeas** firmaron una
  declaración de intenciones, con un **acuerdo modelo previsto para la segunda mitad de 2026**. En
  paralelo, utilities y una empresa tecnológica lanzaron (junio de 2026) una **alianza de IA para
  descarbonizar los datacenters de la UE**. Son las puertas de entrada institucionales a un encargo
  europeo.
- **Por qué la adopción europea va lenta, en palabras de la propia Comisión**: la adopción sigue
  **desigual** por los **requisitos estrictos de seguridad de la infraestructura energética crítica**,
  la **gobernanza fragmentada** y el **acceso limitado a datos**. Las tres son restricciones de
  integración, no de modelo — es decir, son servicio.
- **El contrapunto que ya no es sólo técnico**: análisis de abril de 2026 advierten que la demanda de
  los datacenters amenaza los objetivos de descarbonización europeos. Y en versión de proveedor (hay
  que etiquetarla como tal): el CTO de Lenovo pronostica que **la energía superará al cómputo como
  restricción primaria de diseño** de la infraestructura de IA en EMEA en 2026.
- ⚠️ **Nota de verificación, sexto pase consecutivo con la misma limitación.** Todo lo anterior
  proviene de **fuentes secundarias** (análisis jurídicos, prensa sectorial, páginas vinculadas a la
  Comisión). El documento del Consejo **ST-10101-2026** existe y está referenciado, pero
  `data.consilium.europa.eu` **no resuelve desde este entorno** (igual que el intento previo a
  `conventuslaw.com`). **La verificación primaria del registro de la UE sigue siendo la restricción
  vinculante de esta KB.** Orientar estrategia con esto: sí. Citar un artículo o una fecha en un
  entregable contractual sin abrir el documento oficial: no.

#### Actualización del séptimo pase (2026-11-20): la Comisión puso cifras y fechas, y financia exactamente la capa que esta KB cataloga

El sexto pase registró la hoja de ruta de la Comisión Europea del 3 de junio de 2026 con sus tres
pilares y advirtió que no se pudo abrir el registro primario. El séptimo pase añade **el presupuesto y
el calendario**, que es lo que convierte una comunicación política en una oportunidad fechada. El
documento es **COM/2026/501**, presentado el **3 de junio de 2026** como parte del paquete de
soberanía tecnológica, con tres pilares: integrar los datacenters en el sistema energético, usar
digitalización e IA para optimizar la infraestructura, y mejorar el intercambio y disponibilidad de
datos energéticos europeos.

| Partida / hito | Cifra o fecha | Lectura para Globant |
|----------------|---------------|----------------------|
| Horizon Europe 2026-2027, soluciones avanzadas de red inteligente | **~100 M€** | Convocatorias con socio industrial requerido |
| Horizon Europe, aplicaciones de **IA en energía** | **~75 M€** | El encaje directo de esta KB |
| Dentro de esa partida: **foundation models para gestión y planificación de red** | **30 M€ (2026) + 20 M€ (2027)** | Financia la categoría que el pase 4 añadió (`gridfm`, `GridSFM`) |
| Soluciones digitales para renovables, edificios inteligentes y eficiencia | **~190 M€** | Encaje de las recetas de edificios y eficiencia |
| Comunidad de práctica **AI.grids** para modelos de IA de red | en lanzamiento | Foro donde hay que estar presente |
| Modelos de IA en **prueba de concepto** | **Q1 2027** | La ventana de preparación es **ahora** |
| Primeros modelos **operativos** | **fin de 2027** | Horizonte de proyecto plurianual |
| Contrato modelo para conexión de datacenters a la red | desde **mediados de 2026** | Instrumento contractual nuevo que alguien tiene que aplicar |
| **Foro anual de Digitalización Energética** | desde **2026** | Canal de posicionamiento |
| Declaración de intención inicial | **14 actores**, incl. **ENTSO-E**, **E.DSO** y **WindEurope** | Los decisores están identificados y son pocos |

**La cifra que la Comisión usa para justificar el gasto:** optimización de operación y mantenimiento
basada en IA podría ahorrar **hasta 94 000 M€ anuales para 2035** (≈110 000 M USD). ⚠️ Es una
**proyección de la Comisión**, no un resultado medido: citarla como lo que es.

**La consecuencia técnica que une esto con `repos/foundations.md`:** si la UE financia foundation
models de red con 50 M€ entre 2026 y 2027, esos modelos consumirán **CGMES** — el modelo de datos de
la red europea. El séptimo pase añadió once repos de la tubería CIM/CGMES, nueve de ellos permisivos
(Apache-2.0, BSD-3, MPL-2.0), con autoría de **Elia Group, Alliander, Statnett, PNNL y SOPTIM**.
**Quien controla la tubería de datos CGMES entra en estos proyectos; quien sólo tiene el modelo, no.**
Es la oportunidad EMEA más concreta de este pase.

⚠️ **Limitación de verificación, séptimo pase consecutivo:** el registro primario de la UE sigue
inaccesible desde este entorno. `eur-lex.europa.eu` **no resuelve** (`ENOTFOUND`), igual que
`data.consilium.europa.eu` en los pases 1-6. Todas las cifras de esta tabla provienen de **cobertura
secundaria** del mismo documento COM/2026/501 (despachos jurídicos y prensa sectorial). **No citar una
cifra presupuestaria ni una fecha de artículo en una propuesta sin abrir antes el documento oficial.**
Para que el próximo pase pueda cerrar esto, haría falta habilitar `eur-lex.europa.eu` en la política de
red de la sesión.


#### Actualización del octavo pase (2026-11-20): la hoja de ruta se vuelve instrumento, y el cuello de botella se cuantifica

- **Esquema europeo de calificación de datacenters, con umbral concreto.** El 21 de septiembre de
  2026 la Comisión propuso un esquema de *rating* para datacenters de **al menos 500 kW de potencia
  TI**, que calificaría eficiencia energética **y de agua**, estrés hídrico local, reutilización de
  calor residual y **cómo la instalación interactúa con la red eléctrica**. Las normas mínimas de
  desempeño están en **consulta hasta el 14 de diciembre de 2026** y la propuesta legislativa se
  planea para **2027**. ⚠️ Ese umbral de 500 kW es el dato operativo: define **qué clientes quedan
  dentro**, y la ventana de consulta abierta es una oportunidad de posicionamiento, no sólo de
  cumplimiento.
- **"Interacción con la red" como criterio calificable** es la novedad estratégica: convierte la
  flexibilidad de carga de un ahorro voluntario en un **atributo que se puntúa**. La *Receta 4* pasa
  de optimización a cumplimiento.
- **Acuerdos tripartitos de conexión a red** y un marco europeo de **intercambio transfronterizo
  simplificado de datos energéticos** son dos de las medidas clave de la hoja de ruta del 3 de junio
  de 2026 ya registrada (COM/2026/501). El segundo es el que habilita técnicamente el resto.
- **Financiación, con una cifra que amplía la ya registrada**: bajo **Horizon Europe** se habrían
  asignado alrededor de **75 M€ para tecnologías de IA en energía durante 2026 y 2027**. ⚠️ Esta KB
  tenía registrado 30 M€ (2026) + 20 M€ (2027) = 50 M€ para *foundation models* de gestión y
  planificación de red. Las dos cifras no se contradicen necesariamente —una es el subconjunto de
  *foundation models* y la otra el total de IA en energía— pero **ninguna está confirmada contra
  fuente primaria desde este entorno**. Citar el rango, no un número.
- **El cuello de botella, cuantificado**: más de **70 proyectos de datacenter europeos** fueron
  bloqueados, rechazados o fuertemente restringidos **en los primeros cuatro meses de 2026**,
  afectando una inversión estimada en **42.000 M USD**. En **Irlanda** los datacenters consumen ya
  en torno al **23 % de la electricidad** del país. **Energinet**, el operador danés, declaró en
  **marzo de 2026** una pausa temporal de nuevas solicitudes de conexión para vaciar el *backlog*.
- **Respuestas nacionales divergentes** (OCDE): Italia mejorando la planificación locacional, el
  Reino Unido reformando las colas de conexión, los Países Bajos usando **zonas de gestión de
  congestión**. Un regulador nacional exigiría a los datacenters nuevos instalar generación
  despachable o almacenamiento **en sitio**. ⚠️ La fuente no nombra el país en el extracto: verificar
  antes de usarlo en una propuesta concreta.
- **Posición competitiva, con sesgo declarado**: el *chief digital officer* de Schneider Electric
  sostiene que EE. UU. va claramente delante, seguido de China, con Europa rezagada y Medio Oriente
  creciendo más rápido. ⚠️ Schneider vende infraestructura: interés comercial en ese diagnóstico.

**Dónde está el trabajo proponible en EMEA, en orden de cercanía al dinero:**

1. **Expediente de *rating* de datacenter** contra el esquema de ≥500 kW: medición de eficiencia
   energética e hídrica, calor residual e **interacción con la red**. Es un entregable documental y
   analítico con plazo regulatorio, y hoy no tiene herramienta abierta de referencia.
2. **Analítica de cola de conexión para el modelo europeo**, que es donde el stack CIM/CGMES ya
   catalogado (`powsybl-core`, `entsoe/application-profiles-library`, `Talk2PowerSystem`) rinde de
   inmediato. El caso de Energinet demuestra que el *backlog* es el problema declarado del operador.
3. **Modelado de escenarios con datos nacionales ya publicados y permisivos**: `MAHTEP/TEMOA-Italy` y
   `TEMOA-Europe` (código MIT, datos CC-BY-4.0) eliminan el coste de construir el dataset del país
   en Italia y a escala europea.


#### Noveno pase (2026-11-20) — la fecha del AI Act para energía operativa se movió, y eso cambia el discurso comercial

**El hallazgo regulatorio más accionable del pase, y aplica a casi todo proyecto de IA energética
en EMEA.**

- **El *Digital Omnibus* corrió el plazo de alto riesgo.** Acuerdo político del **7 de mayo de
  2026**: la fecha de obligaciones para los sistemas de **alto riesgo del Anexo III** —que es donde
  cae **la mayor parte de la IA operativa de energía**— pasa del **2 de agosto de 2026** al
  **2 de diciembre de 2027** (Baker Botts).
- ⚠️ **Con una condición que hay que decir en la misma frase:** *hasta la adopción y publicación
  formales, las fechas originales siguen vigentes.* Es decir: **no es una prórroga que se pueda dar
  por firme**. El servicio correcto no es "relájense", es **preparar el expediente con la fecha
  original y capitalizar el margen si la prórroga se consolida**.
- **Hoja de Ruta Estratégica de Digitalización e IA en el Sector Energético**, publicada el
  **3 de junio de 2026**: es una **comunicación de política, no legislación vinculante**, y señala
  cambio regulatorio hacia 2030. Tres medidas con traducción directa a trabajo:
  **acuerdos tripartitos de conexión a red**, un **esquema europeo de calificación (*rating*) de
  datacenters**, y un **marco europeo de intercambio transfronterizo simplificado de datos
  energéticos**.
- **Otras obligaciones que ya están vigentes y se olvidan**: **NIS2** (la energía es servicio
  esencial) y **REMIT** (comercialización energética asistida por IA).
- **Reino Unido, fuera del régimen de la UE y con vía propia**: Ofgem publicó guía de IA ética en
  mayo de 2025 y **segunda edición en mayo de 2026**, con un **piloto de sandbox** previsto para
  **finales del otoño de 2026**. Es la jurisdicción donde hoy se puede probar con el regulador
  mirando.
- **Players recurrentes** en los informes de la región: Siemens y Siemens Energy, Schneider
  Electric, ABB, GE, Honeywell, IBM, Microsoft, Oracle, C3.ai, Vestas, EDF, Shell, National Grid.

⚠️ **Afirmación descartada en este pase.** Una fuente consultada atribuía a "Kelvin AI" una
**Serie D de 200 M £** y sostenía que las utilities polacas van **12-18 meses** por detrás de sus
pares de Europa occidental. **Ninguna de las dos tiene sustento verificable** en las fuentes
disponibles. No usar en material de cliente. Se registra para que un pase futuro no la reencuentre
y la crea nueva.

**Lectura de oferta que acompaña a la regulación:** la región sigue siendo donde está el código.
Este pase añadió, todo de origen EMEA: la pila **ISO 15118** (`ecog-io/*`, Apache-2.0), el stack
**EEBus** (`enbility/eebus-go` MIT y `NIBEGroup/openeebus` Apache-2.0, este último publicado por un
**fabricante**), la ingeniería **IEC 61850-6** (`openscd/open-scd`, Apache-2.0), el benchmark de
precio (`jeslago/epftoolbox`, Apache-2.0) y **`alliander-opensource/s4casting`** (MPL-2.0, push de
hoy) — tercera aparición de Alliander en esta KB.


### Actualización del décimo pase (2026-11-20) — EMEA

**Contexto regulatorio nuevo. ⚠️ Advertencia de método que esta región ya arrastra: ninguna de estas
fechas pudo verificarse en fuente primaria desde este entorno** — `eur-lex.europa.eu` y
`energy.ec.europa.eu` **no resuelven** (ver **T49**). Todo lo de abajo tiene concordancia de varias
fuentes secundarias y **sirve para planear, no para firmar**.

- **Hoja de ruta estratégica de digitalización e IA en energía, `COM(2026) 501`, presentada el 3 de
  junio de 2026.** Tres pilares; uno de ellos se titula **"Energy for AI"** y cubre explícitamente
  **conexión a red y emplazamiento (*siting*) de datacenters**. Es el instrumento europeo equivalente
  a las *show-cause orders* de FERC que esta KB ya rastrea en Norteamérica: misma preocupación, dos
  mecanismos distintos.
- **Acuerdo tripartito modelo**, previsto para publicarse y promoverse en el **segundo semestre de
  2026**, entre **operador de datacenter + parte energética + autoridad pública**. Esta es, de todo
  el paquete, **la pieza con forma de servicio facturable más clara**: un contrato modelo
  tripartito necesita, de cada parte, un expediente técnico —perfil de carga, flexibilidad
  comprometida, estudio de conexión— que nadie tiene preparado. Ver **T50**.
- **Horizon Europe destinaría ~75 M€ a tecnologías de IA en energía para 2026-2027.** Financiación
  concreta y con ventana: es el argumento para que un piloto europeo no salga del presupuesto
  operativo del cliente.
- **La Oficina Europea de IA tiene potestades de ejecución desde el 2 de agosto de 2026**, y los
  proveedores de modelos de propósito general deben **documentar el consumo energético de sus
  modelos**. Esto cierra el círculo de T16 ("lo que la IA consume ya es parte del alcance"): pasa de
  buena práctica a obligación documental del proveedor.
- **El plazo del Anexo III sigue sin ser firme.** Se mantiene íntegro lo establecido en **T41**: el
  *Digital Omnibus* (acuerdo político del 7 de mayo de 2026) correría la fecha al 2 de diciembre de
  2027, pero **hasta la publicación formal rigen el 2 de agosto de 2026 (Anexo III) y el 2 de agosto
  de 2027 (Anexo I)**. Preparar contra la fecha original; tratar la prórroga como margen.
- **Diagnóstico propio de la Comisión**: su informe sobre IA y IA generativa en redes inteligentes
  sitúa la **fragmentación** como la barrera principal, y plantea el equilibrio entre armonización a
  escala UE y autonomía regional. Es el argumento de venta de un integrador paneuropeo.

**Oportunidad nueva — calor de distrito.** Vertical ausente de esta KB durante nueve pases y
dominante en Escandinavia, Alemania, Polonia y los bálticos. Hay base **MIT** para el estudio
completo (`oemof/DHNx` 47 ★, `jylambert/topotherm` 37 ★, `oemof/tespy` 440 ★, `oemof/oemof-demand`
76 ★) y **nada** para la operación: no existe SCADA de calor, ni facturación de calor, ni gestión de
subestación térmica abierta. **Vender diseño y dimensionado; no vender operación.**

**Riesgo nuevo que hay que declarar en cualquier propuesta de interoperabilidad europea.** El
transporte real de modelos de red entre TSOs europeos (**EDX** y **OPDM** de ENTSO-E) está
implementado en MIT por **una sola cuenta individual** (`Haigutus`, 2-10 ★ por repo). Es la pieza que
hace operable el CGMES y el punto de fallo más concentrado que ha catalogado esta KB. Proponerlo como
acelerador internalizado, con plan de mantenimiento propio presupuestado.



### Actualización del undécimo pase (2026-11-20) — EMEA

**ENTSO-E convirtió al centro de datos en sujeto del sistema eléctrico, y eso crea un entregable
documental nuevo.** El informe de la asociación de TSOs europeos publicado el **8 de mayo de 2026**
(hay fuentes secundarias que lo fechan el 15; la nota de prensa primaria dice 8) sostiene que los
centros de datos *"se están convirtiendo en usuarios eléctricos sistémicamente relevantes cuyo
comportamiento influye cada vez más en la operación del sistema"*.

- **Demanda:** ENTSO-E espera que la demanda eléctrica de centros de datos en Europa crezca **más del
  50 % entre 2025 y 2030**. El material del propio informe da un rango de **199-254 TWh** para el año
  final, sin año explícito en la tabla citada — se registra con esa salvedad.
- **La advertencia operativa, que es el argumento de venta:** ENTSO-E alerta de que los operadores
  **podrían verse forzados a reducir la penetración de renovables** si el crecimiento de centros de
  datos no se gestiona. Es decir: el coste de no gestionar la flexibilidad se paga en renovable
  vertida.
- **Palanca regulatoria:** la **EU Cloud and AI Development Act** en preparación; la cobertura
  apunta a que podría triplicar el tamaño del mercado europeo de centros de datos en 5-7 años.
- **Peticiones de ENTSO-E a los legisladores:** legislar los beneficios de la flexibilidad y
  **actualizar los códigos de conexión** para que los centros de datos sostengan la seguridad de red.
  Un código de conexión actualizado es, otra vez, **expediente de cumplimiento facturable** — el
  patrón que T50 describe para EMEA.
- **Cuello de botella declarado por la industria:** la asociación europea de centros de datos sitúa
  el acceso a red como su principal problema (**67 %** de los operadores según un resumen
  secundario). Los retrasos de conexión afectan ya a planes de expansión de hiperescalares en Europa.

**Oportunidad concreta y nueva de este pase:** el patrón **NL→CIM trazable** tiene ahora plano y
dependencia, ambos de un TSO y ambos permisivos —
[`Talk2PowerSystem`](https://github.com/statnett/Talk2PowerSystem) (Apache-2.0, arquitectura:
*few-shot* con plantillas SPARQL + GraphDB) y [`cimsparql`](https://github.com/statnett/cimsparql)
(MIT, ejecutable). Para un TSO/DSO europeo con modelo CGMES, eso es una propuesta de "consulta en
lenguaje natural sobre tu propio modelo de red, con respuesta trazable al estándar IEC" cuyo
precedente lo firma un operador par, no un vendor. **Argumento de soberanía incluido: el stack es de
origen EMEA.**

⚠️ **Nota de oferta, y es una corrección sobre este propio documento:** la medición de oferta europea
de esta KB está sesgada a la baja. El código canónico de investigación europea vive en **GitLab
autoalojado** y GitHub indexa espejos que a veces pierden la licencia (ver T53, con evidencia en el
clúster eólico de DTU). Cualquier afirmación de "no hay oferta europea de X" en pases anteriores debe
leerse como "no hay oferta europea de X **indexada en GitHub**".

### Actualización del duodécimo pase (2026-11-20) — EMEA

**El paquete regulatorio europeo se completó en dos tiempos y ya tiene umbral numérico: a la
Hoja de ruta estratégica de digitalización e IA en energía del 3 de junio de 2026 le siguió, el
21 de septiembre de 2026, una propuesta de reglamento delegado que establece un esquema común de
calificación de la UE para datacenter con demanda de potencia de TI instalada de 500 kW o más.**

Lo que el esquema obliga a reportar, y que es la lista de requisitos de cualquier producto de
cumplimiento: **eficiencia energética, uso de agua, consumo de energía limpia, reutilización de
calor residual y flexibilidad**. Esas cinco métricas son el alcance funcional, no una enumeración
genérica.

Resto del cuadro, actualizado:

- **Las dos acciones bandera de la Hoja de ruta:** (1) un **acuerdo tripartito modelo** para integrar
  datacenter en la red, **voluntario**, entre autoridades públicas, operadores de datacenter,
  operadores de red y suministradores; (2) el esquema de calificación, con trabajo iniciado sobre
  **estándares mínimos de rendimiento energético**. **Catorce asociaciones industriales europeas**
  acordaron trabajar en el modelo tripartito bajo dirección de la Comisión. Se esperaba para el
  segundo semestre de 2026 y **no se ha confirmado su publicación** — comprobar en el pase 13.
- **Demanda, con cifras de la propia Comisión:** los datacenter europeos consumieron **~68 TWh en
  2024**, y la Comisión espera **114 TWh en 2030**, **más del 3 % de la demanda eléctrica total de la
  UE**. Es la serie más citable de este documento porque es del regulador, no de una consultora
  (comparar con T8 y con la dispersión de 4,6× del noveno pase).
- **Dinero concreto para IA en energía:** **~75 M€** asignados a tecnologías de IA en energía para
  **2026–2027** bajo **Horizon Europe**. Y la Comisión lanzó una **Community of Practice** bajo la
  iniciativa **AI.grids** para apoyar la gestión y planificación de red con IA — es decir, una puerta
  de entrada institucional, no sólo una convocatoria.
- **ACER** participa, con catálogos de indicadores de red inteligente a escala UE a finalizar **a
  mediados de 2026**.
- **Geografía del mercado (JLL, mitad de 2026):** los proyectos *greenfield* son el **39 % del
  pipeline 2026–2028** frente al **8 % de lo ya entregado**, y los emplazamientos hiperescalares
  *greenfield* están ahora a **175 km de media de una ciudad-hub**. Lectura: el datacenter europeo se
  está yendo a donde está la red y la energía, no a donde está el usuario — lo que **crea** el
  problema de conectividad y latencia que luego hay que resolver con ingeniería.
- **Contrapunto de seguridad energética (EUISS):** la UE afronta precios altos, restricciones de red
  y exposición a importaciones, mientras EEUU, China y el Golfo combinan ambición tecnológica con
  energía abundante y asequible. Útil como marco de por qué la eficiencia es obligatoria aquí y
  opcional en otras regiones.

**Oportunidad para Globant:** el esquema de calificación convierte **cinco métricas** en obligación
de reporte para todo datacenter ≥ 500 kW de TI. Eso es un producto de instrumentación, cálculo y
expediente auditable, y la métrica de **flexibilidad** es la que conecta con la red (Receta 4) y con
el acuerdo tripartito. Súmese la **Receta 27** (tubería CGMES, dirigida por COM/2026/501) y la
**Receta 2** (expediente AI Act).

**Lado open source de la región en este pase**, y es el más productivo:

- **`powsybl/pypowsybl-mcp` (MPL-2.0, RTE)** rompe el cero de agentes de operación de red. Un **TSO**
  publicando la capa agéntica sobre su propio motor de red es la confirmación ejecutable de T2, y el
  activo de referencia más vendible de la región (Receta 30).
- **Energinet (Dinamarca)** publica dos bancos de simulación: **`IMTB` (MPL-2.0, usable)** y **`MTB`
  (83 ★, ⛔ licencia revocable, no-OSI)**. Ver T33 — es una trampa de procurement, no una nota al pie.
- **`ClariGrid` (Apache-2.0)**: normalización de datos de mercado europeos entre fuentes. Autor
  individual, 3 ★: patrón a copiar.
- **Gaps declarados, con nombre:** **TenneT** tiene organización en GitHub (`tennet-nl-opensource`) y
  está **vacía — un solo repo, `.github`**, pese a declarar estrategia de open source alojada en LF
  Energy (ilustración exacta de T15). **Terna** y **Swissgrid** no tienen organización localizable y
  aparecen sólo como fuente de datos de terceros. **Fingrid** no publica repos propios pero expone
  API pública con clave gratuita.

#### Actualización del decimotercer pase (2026-11-20)

**Calendario del AI Act, con el matiz que importa para energía.** Fuentes de este pase (bufetes y
guías sectoriales, **todas secundarias**) coinciden en:

- El **Reglamento (UE) 2026/1744** se publicó en el **Diario Oficial el 24 de julio de 2026** y se
  aplica desde el **27 de julio de 2026**.
- Desplaza las obligaciones de **alto riesgo del Anexo III** —donde cae *la mayor parte de la IA
  operativa de energía*— de **2 de agosto de 2026** a **2 de diciembre de 2027**.
- Las de **IA embebida en productos del Anexo I** pasan a **2 de agosto de 2028**.
- **Precisión de alcance que corrige lecturas anteriores:** la guía de 2025 trataba el control de
  red y el mantenimiento predictivo como alto riesgo **en bloque**; la lectura posterior lo **estrecha
  a los sistemas en que un fallo de la IA pondría en peligro el suministro** (IA como *componente de
  seguridad* en electricidad, gas y calor). No todo modelo que toca la red es Anexo III, y afirmar lo
  contrario infla el presupuesto de cumplimiento de una propuesta.

⚠️ **Esta KB ha arrastrado tres calendarios del AI Act incompatibles durante varios pases, y sigue
sin leerse la fuente primaria.** El `automotive-kb` registró el mismo problema. **Recomendación
explícita para el próximo pase de energy: gastar el presupuesto en UNA fuente primaria (el texto del
Reglamento (UE) 2026/1744 en el Diario Oficial) en lugar de más lectura secundaria.** Es el único
ítem de este archivo cuya incertidumbre no baja buscando más.

**Hoja de ruta de la Comisión (3 de junio de 2026)** — la KB ya la menciona; se añaden dos
elementos accionables:

- Estructura en **tres pilares**, con **`AI.grids`** como eje de red.
- Incluye un **esquema europeo de clasificación de datacenters** sobre eficiencia energética, **uso
  de agua**, consumo de energía limpia, **reutilización de calor residual** y **flexibilidad**.
  Es un instrumento de *reporting*: produce **obligación de medir y declarar**, que es exactamente la
  forma de trabajo que un estudio de datos puede entregar. El pilar de flexibilidad y el de calor
  residual conectan con las recetas de DR y de edificios ya catalogadas.

**Hallazgo de oferta de este pase, y refuerza la tesis de soberanía de EMEA:** la **capa de medición
y de modelo de datos de DER es la capa más europea del stack**. De las 13 piezas nuevas con origen
identificable, **9 son EMEA** (Alemania, Países Bajos, Suecia, Dinamarca, Eslovenia) y 4 North
America. El motivo es regulatorio y no cultural: el **mandato de medidor inteligente** y el **derecho
de acceso local a los datos del hogar** son políticas europeas, y producen código. Sumado a lo que el
pase 12 ya registró, **un encargo EMEA puede montarse de punta a punta sobre código de origen EMEA,
desde el medidor hasta el motor de red** — `mbmd` / `iec62056-21` / `dsmr-p1-parser` (medición) →
`saref-linkml` (semántica) → `openleadr-rs` + `openadr3-client` (flexibilidad) → `pypowsybl` (red).
Eso responde la objeción de soberanía digital **sin ningún modelo ni librería de origen estadounidense
o chino en la ruta crítica**.

### Actualización del decimocuarto pase (2026-11-21) — EMEA

**Corrección de precisión, y es importante porque afecta a cómo se cita el AI Act en un entregable.**
Esta KB venía registrando **Reg (UE) 2026/1744** (OJ 24-jul-2026) como "el AI Act para energía". Ese
número **no es el AI Act**. Son dos instrumentos distintos y hay que nombrarlos por separado:

| Instrumento | Qué es | Papel |
|-------------|--------|-------|
| **Reg (UE) 2024/1689** | **El AI Act propiamente dicho.** Se aplica horizontalmente, energía incluida | La norma sustantiva: define sistema de alto riesgo y sus obligaciones |
| **Reg (UE) 2026/1744** | Instrumento **modificativo** (OJ 24-jul-2026) | Mueve las fechas: Anexo III → **2-dic-2027**, Anexo I → **2-ago-2028**, y estrecha el alcance |

**Consecuencia práctica:** citar "Reg (UE) 2026/1744" a secas como fundamento de una obligación es
un error de forma — la obligación nace de **2024/1689**; 2026/1744 dice **cuándo** empieza a
aplicarse. En un documento de cliente van los dos, y en ese orden. La pregunta sustantiva sigue
siendo la misma que esta KB viene registrando: **si un sistema energético concreto cae en "alto
riesgo"**, y la Comisión tiene guías de clasificación en borrador.

> **Regla de método que esto deja, y vale para toda la flota de KBs:** cuando una fecha de
> aplicación y una obligación vienen de **números de norma distintos**, registrar los dos números y
> cuál hace qué. Un pase que guarda sólo el instrumento modificativo pierde la base legal, y un pase
> que guarda sólo la norma base publica una fecha equivocada.

#### La hoja de ruta, ahora con el dinero desglosado

La **Strategic Roadmap for Digitalisation and AI in the Energy Sector** de la Comisión
(**3-jun-2026**, ya en la KB) es **comunicación de política, no legislación vinculante**, sobre tres
pilares: *Energy for AI*, *Digitalisation and AI for the Energy System*, *Data for AI*. El desglose
presupuestario localizado este pase:

- **~€ 75 M** asignados a **IA en energía**.
- **~€ 190 M** a **soluciones digitales de energía** en sentido amplio.
- Origen: **Horizon Europe**.

Eso confirma lo que el séptimo pase ya anotaba —la Comisión **financia exactamente la capa que esta
KB cataloga**— y ahora con la cifra separada entre lo estrictamente agéntico y lo digital-general.

#### Movimiento de industria, que es señal de dónde se va a contratar

- **Declaración de intención firmada por 14 asociaciones industriales europeas**, con un **acuerdo
  modelo esperado en el segundo semestre de 2026**. Un acuerdo modelo es una plantilla contractual:
  cuando aparece, el trabajo de integración se estandariza y se licita.
- **Alianza de utilities y tecnológicas para descarbonizar los datacenters de la UE** (jun-2026).
- Se menciona una **propuesta de modificación del Reglamento del Mercado Eléctrico** posterior a la
  hoja de ruta (fecha citada 17-jul-2026). ⚠️ **Fecha sin verificar** — no citarla sin comprobar.
- Barrera de adopción recurrente en las fuentes: requisitos estrictos de seguridad de la
  infraestructura crítica, **gobernanza fragmentada** y **datos poco compartidos**. Es la misma forma
  de *adopción-sin-consolidación* que esta KB ya midió en otras industrias.

⚠️ **Todo este bloque es snippet-sourced.** `eur-lex.europa.eu` sigue sin resolver desde este
entorno, por lo que **el texto primario del AI Act y de su instrumento modificativo continúa sin
leer** — el open item del pase 13 **sigue abierto**, y conviene que siga marcado como tal.


#### Actualización del decimoquinto pase (2026-11-21) — EMEA

**El operador de transmisión europeo publicó la segmentación comercial del producto de
flexibilidad, y es la mejor noticia del pase para EMEA.** ENTSO-E publicó el **8 de mayo de 2026**
*"Data centres and the power system: expected trends, challenges and opportunities"*. Lo sustantivo:

- Pide **actualizar los códigos de conexión** para que los centros de datos **sostengan** la
  seguridad y fiabilidad de la red, en vez de limitarse a consumir de ella.
- **Aconseja explícitamente no restringir la integración de renovables** para acomodar centros de
  datos, y en cambio **dirigir a los promotores a regiones con menos tensión de red**.
- Define una **ruta por etapas**: primero los sistemas de control garantizan operación segura para
  la red; **sólo después** la instalación puede ofrecer **servicios de flexibilidad**. La
  participación depende del **diseño de mercado de cada país**.

> **La frase que vale dinero:** los centros de datos **hiperescala** están en la mejor posición para
> prestar flexibilidad, mientras que los de **colocation** están **limitados por el control del
> inquilino**. Eso convierte la flexibilidad en colocation en un problema de **contrato y de
> software de coordinación entre operador e inquilinos** — no de hardware ni de red. Es precisamente
> la clase de problema que un estudio de software puede resolver, y define un segmento desatendido
> con una causa nombrada.

**Instrumento nuevo en el horizonte: la *Cloud and AI Development Act*.** El informe urge a los
legisladores a actuar **antes** de ella; se le atribuye el objetivo de **potencialmente triplicar el
tamaño del mercado europeo de centros de datos en 5–7 años**. ⚠️ **Estado de adopción no verificado
desde este entorno** — citarla como instrumento *en preparación*, nunca como derecho vigente.

**Corrección que se mantiene y se repite porque es la que más veces se ha torcido en esta KB:** el
AI Act es el **Reg. (UE) 2024/1689**; el **Reg. (UE) 2026/1744** es el instrumento que **mueve las
fechas**. No son el mismo texto y no se conflatan. El registro primario sigue **sin leerse** desde
este entorno (open item heredado del pase 13).

**La capa de oferta EMEA se extiende del contador al modelo de red.** La KB ya tenía una capa de
**medición** de origen europeo casi completa; este pase añade la de **intercambio de modelos de red
CIM/CGMES (IEC 61970)** y la de **subestación IEC 61850**, ambas permisivas y ambas europeas:

- [`sogno-platform/cimpy`](https://github.com/sogno-platform/cimpy) (Apache-2.0, RWTH Aachen),
  [`cim4j`](https://github.com/sogno-platform/cim4j) (Apache-2.0, activo),
  [`RWTH-IAEW/cimpyorm`](https://github.com/RWTH-IAEW/cimpyorm) (BSD-3-Clause).
- [`robidev/iec61850_open_server`](https://github.com/robidev/iec61850_open_server) (Apache-2.0,
  IED abierto) y [`beanit/iec61850bean`](https://github.com/beanit/iec61850bean) (Apache-2.0, pila
  MMS; ⚠️ sin push desde jul-2023).
- [`phasenexa/nexa-bidkit`](https://github.com/phasenexa/nexa-bidkit) (MIT) para ofertas
  *day-ahead* e intradiario en mercados europeos.
- [`jannickfahlbusch/ha-ppc-smgw`](https://github.com/jannickfahlbusch/ha-ppc-smgw) (Apache-2.0,
  SMGW alemán) y [`HandyHat/ha-hildebrandglow-dcc`](https://github.com/HandyHat/ha-hildebrandglow-dcc)
  (MIT, SMETS/DCC británico).

**Consecuencia de posicionamiento:** con medición + modelo de red + subestación + oferta de mercado
todos disponibles en licencia permisiva y **de origen europeo**, una propuesta en EMEA puede
responder la pregunta de soberanía **sin una sola dependencia estadounidense en la capa de datos**.
Eso era un argumento parcial en el pase 13 y ahora es un **stack completo**.

⚠️ **Nota de licencia europea, nueva:** aparece **EUPL-1.2** en proyectos financiados por la UE
(`HVDC-Wise_lib`). Es **copyleft débil con compatibilidad explícita**, no permisiva, y **engaña a
los detectores por palabra clave** porque su texto nombra GPL, LGPL, AGPL y MPL (ver T59 en
`repos/trending.md`). En EMEA hay que esperar encontrarla y clasificarla a mano.

### Actualización del pase 16 (2026-11-24) — EMEA

**La UE publicó la arquitectura completa de su política de IA en energía, y el plazo que bloqueaba
los proyectos operativos se movió dieciséis meses.**

**1. El plazo (el dato más vendible del pase).** El **Digital Omnibus on AI** es **derecho vigente**:
**Reglamento (UE) 2026/1744** — Parlamento **16-jun-2026**, Consejo **29-jun-2026**, DOUE
**24-jul-2026**, en vigor **27-jul-2026**.

| Obligación | Antes | **Vigente** |
|------------|-------|-------------|
| Alto riesgo **Anexo III** autónomo — incluye **suministro de electricidad, gas, calor y agua** | 2-ago-2026 | **2-dic-2027** |
| Alto riesgo **Anexo I** (IA embarcada en producto regulado) | — | **2-ago-2028** |
| **Artículo 50**, transparencia | 2-ago-2026 | **NO aplazado**, vigente desde 2-ago-2026 |

Aplaza el **Capítulo III, secciones 1-3**, salvo el artículo **6(5)**. **La IA que gestiona u opera
suministro eléctrico es Anexo III**, así que el expediente de alto riesgo vence el **2-dic-2027**.
⚠️ **Cómo venderlo sin equivocarse:** «hay tiempo para el expediente de alto riesgo, **no** para la
transparencia del artículo 50, que ya rige». Y, para esta KB: **2024/1689 es el AI Act; 2026/1744 es
el Omnibus que mueve sus fechas.** Una fuente de mayo de 2026 todavía decía que el Omnibus no estaba
adoptado: estaba desactualizada, no equivocada (T67).

**2. La hoja de ruta.** **Strategic Roadmap for Digitalisation and AI in the Energy Sector**,
**COM(2026) 501**, **3-jun-2026**. Tres pilares (*Energy for AI*; *Digitalisation and AI for the
energy system*; *Data for AI and the energy system*), **siete acciones faro**, ~**265 M€** de I+i y
~**75 M€** de Horizon Europe para IA en energía **2026-2027**. **Es una comunicación de política, no
legislación vinculante**, pero señala cambio regulatorio hacia 2030.

**3. La pieza que sí es vinculante y ya se movió.** **21-sep-2026**, *Data Centre Energy Efficiency
Package*: la Comisión propuso un **reglamento delegado** con un **esquema común de calificación de
centros de datos** para potencia TI instalada **≥ 500 kW**, más consulta sobre **estándares mínimos
de rendimiento**. Califica eficiencia energética, **eficiencia hídrica**, uso de renovables,
**reutilización de calor residual** y **flexibilidad**.

**4. Dos acciones faro que conectan con el inventario de esta KB.**
- **Acuerdo tripartito modelo** para integrar centros de datos en la red: la UE reconoce que la
  integración es **contractual y de coordinación**, exactamente lo que ENTSO-E dijo del *colocation*
  en el pase 15. **Refuerza la receta 50 con respaldo institucional.**
- **AI.grids**: marco piloto de **modelos fundacionales paneuropeos para gestión y planificación de
  red**. **Hay dinero público europeo detrás de la capa de *grid foundation models*** que esta KB
  inventaría (`gridfm`, `PowerFM`). Es el primer *pull* financiado de esa capa.

**5. Resto del marco, sin cambios de fondo:** **NIS2** (energía = servicio esencial), **GDPR** para
datos de consumo, **REMIT** para trading con IA. **Reino Unido:** guía de IA ética de **Ofgem**,
**2.ª edición mayo de 2026**, y **piloto de *sandbox*** previsto — vía de entrada de bajo riesgo
regulatorio para un primer proyecto británico.

**Oportunidad concreta:**
1. **Expediente de calificación de centro de datos ≥ 500 kW** (receta 54): hay umbral, hay criterios
   —incluida **flexibilidad**, que es donde esta KB tiene stack— y hay un reglamento delegado en
   curso. Contraparte que paga y fecha.
2. **Expediente de alto riesgo Anexo III con horizonte 2-dic-2027**: ahora es planificable, y el
   artículo 50 da un entregable inmediato.
3. **Posicionarse en AI.grids** como integrador de la capa de modelos fundacionales de red.

⚠️ **Procedencia declarada.** `energy.ec.europa.eu`, `data.consilium.europa.eu` y `www.twobirds.com`
**no resuelven DNS desde el egress de esta sesión**: **no se leyó texto primario**. Los puntos 2-4
están corroborados por **seis fuentes secundarias independientes** coincidentes en fecha, número de
documento, pilares y umbral (Legal500, Eversheds Sutherland, EUREC, Eurelectric, Conventus Law,
FSR-EUI). **Secundario convergente, no bibliografía primaria** (ítem 16-R2).
⚠️ Sin verificar: una consultora sitúa a las utilities polacas **12-18 meses por detrás** de sus
pares de Europa occidental en madurez de IA. Atribuible, no adoptable.

### Actualización del pase 17 (2026-11-24) — EMEA

**El hallazgo regulatorio del pase, y corrige el error más repetido de esta KB.** Hay por fin un
mecanismo que explica las dos fechas contradictorias del AI Act que esta KB arrastra desde el pase
13, y hace compatibles las dos fuentes que el pase 16 registró como opuestas (**T67 → T77**):

- **acuerdo político** sobre el *Digital Omnibus* en IA: **7 de mayo de 2026**;
- ese acuerdo mueve el plazo de los sistemas de **alto riesgo del Anexo III** —que captura la mayor
  parte de la IA operativa de energía e infraestructura crítica— de **2-ago-2026** a **2-dic-2027**;
- **hasta la adopción y publicación en el Diario Oficial, los plazos originales siguen en vigor.**

> **Cómo se dice esto a un cliente de EMEA, y conviene decirlo así literalmente:** «el plazo
> **acordado** es diciembre de 2027; el plazo **vigente** es agosto de 2026». Dar sólo el primero
> hace que el cliente planifique sobre una norma que **todavía no existe**; dar sólo el segundo le
> hace gastar de más. Y recordar la distinción que esta KB se repite: el AI Act es el
> **Reg(UE) 2024/1689**; el **2026/1744** es lo que **mueve las fechas**. No confundirlos.

**Instrumento regulatorio sectorial nuevo, y es un regulador eléctrico: Ofgem (Reino Unido).**
Primera vez que esta KB puede nombrar en EMEA una **guía de IA de un regulador de energía** y no
sólo derecho horizontal de IA: **Ofgem publicó guía de IA ética en mayo de 2025 y una segunda
edición en mayo de 2026**, y planea un **piloto de *sandbox* de IA de 12 meses**.

> **Por qué el *sandbox* es la pieza comercial y no la guía.** Un *sandbox* regulatorio es una vía
> **nombrada y con plazo** para pilotar IA sobre un sistema regulado **con el regulador dentro**.
> Para el estudio es la mejor forma posible del producto que esta KB lleva dieciséis pases
> recetando —la **compuerta** auditable, no el control autónomo—: en un *sandbox* la compuerta deja
> de ser un argumento de venta y pasa a ser **el entregable que el regulador examina**. El Reino
> Unido se convierte así en la jurisdicción de EMEA donde antes se puede colocar un piloto de
> operación asistida. ⚠️ Fechas y alcance del piloto **de *snippet***, sin leer el documento de
> Ofgem: verificar antes de usarlo en propuesta.

**Dinero público europeo, con cifras.** Para **2026-2027**, **Horizon Europe** destina del orden de
**75 M€** a tecnologías de IA en energía —redes, autoconsumo y almacenamiento—, dentro de una
inversión total de I+I que una fuente jurídica sitúa en torno a **265 M€**. Esto confirma con cifra
la señal que el pase 16 registró cualitativamente (**AI.grids**): **hay financiación pública europea
detrás de la capa de modelos fundacionales de red** que esta KB inventaría (`gridfm`, `PowerFM`).

**Marco regulatorio aplicable, consolidado** (lista útil para un expediente de EMEA): AI Act, más
**NIS2** —que trata la energía como servicio esencial—, **RGPD** para datos de contador inteligente
y **REMIT** para negociación de energía dirigida por IA.

**Jugadores nombrados por los informes de mercado:** Schneider Electric, Siemens, GE, ABB,
Honeywell, IBM, Microsoft, Oracle, C3.ai y Vestas; IBM reforzó en **marzo de 2026** sus plataformas
de previsión de demanda y optimización energética. Del lado institucional: Comisión Europea, ENISA,
reguladores nacionales (p. ej. **URE** en Polonia) y los operadores de red.

⚠️ **Procedencia, declarada otra vez y sin mejora.** `data.consilium.europa.eu` (donde está el
documento primario **ST-10101-2026-INIT**, Consejo de la UE, **4-jun-2026**), `www.bakerbotts.com` y
`www.twobirds.com` **no resuelven DNS desde el egress de esta sesión**. La hoja de ruta de la
Comisión (**3-jun-2026**, tres pilares, **siete acciones emblemáticas**, esquema de calificación de
centros de datos, intercambio transfronterizo de datos de energía) queda **corroborada por fuentes
secundarias convergentes**, nunca como bibliografía primaria. Ítem **16-R2 sigue abierto**, ahora
con el documento **localizado e ilegible desde aquí**.
⚠️ **No citar** la afirmación de que las empresas energéticas polacas van «12-18 meses por detrás»
de sus pares de Europa Occidental: fuente única de guía comercial, no verificada.


### Actualización del pase 18 (2026-11-24) — EMEA

**Esta región no sólo adopta la capa meteorológica de IA: la fabrica, la licencia en Apache-2.0 y
publica su propio nivel de madurez.** Es, de las cuatro regiones, la que sale mejor posicionada de
este pase.

- **`anemoi` (ECMWF, Reading/Bonn) es infraestructura europea abierta**, 9 repos vivos, **todos
  Apache-2.0**: [anemoi-core](https://github.com/ecmwf/anemoi-core) (177 ★ / **133 forks**),
  [anemoi-inference](https://github.com/ecmwf/anemoi-inference), [anemoi-datasets](https://github.com/ecmwf/anemoi-datasets)
  (88 ★ / **84 forks**), `-transform`, `-utils`, `-registry`, `-configs`, `-plugins`. Los ratios
  fork/★ cercanos a 1 son la huella de **servicios meteorológicos nacionales trabajando dentro del
  repo**, no de popularidad.
- **La familia `earthkit`, también de ECMWF y Apache-2.0, está declarada `graduated` = lista para
  operación** en 4 de sus piezas (`earthkit-data`, `-meteo`, `-plots`, `-hydro`), más `eccodes`.
  `earthkit-hydro` (36 ★) es, además, la primera pieza **hidrológica** de esta KB, que tenía
  `hydropower` con **0 menciones**.
- **El resto de la pila europea**: [ecmwf/ecmwf-opendata](https://github.com/ecmwf/ecmwf-opendata)
  (Apache-2.0, 342 ★), [ecmwf/cfgrib](https://github.com/ecmwf/cfgrib) (Apache-2.0, 465 ★),
  [metno/gridpp](https://github.com/metno/gridpp) (⚠️ **LGPL-3.0**, Instituto Meteorológico Noruego),
  [earthobservations/wetterdienst](https://github.com/earthobservations/wetterdienst) (MIT, 457 ★,
  datos observados de servicios nacionales) y la familia **Open Climate Fix** del Reino Unido
  (`pvnet`, `graph_weather`, `metnet`, `skillful_nowcasting`, `quartz-frontend`, **todo MIT**).

**AIFS: dato operativo y límite de verificación, declarados por separado.** Según resumen de
`WebSearch` sobre páginas de `ecmwf.int` y el artículo correspondiente en *GMD*, el AIFS determinista
es **operativo desde el 25 de febrero de 2025** y pasó a **AIFS Single v2 el 12 de mayo de 2026**;
el conjunto **AIFS ENS** es operativo desde el **1 de julio de 2025** y también pasó a v2 el 12 de
mayo de 2026. ⚠️ **`www.ecmwf.int`, `arxiv.org`, `gmd.copernicus.org` y `huggingface.co` son
inalcanzables desde esta sesión**, así que (a) estas fechas son **secundarias**, no byte-verificadas,
y (b) **este pase no hace ninguna afirmación sobre la licencia de los pesos de AIFS**, que viven en
Hugging Face. Hay un conflicto reportado por terceros (CC BY 4.0 en la *model card* frente a un
enlace a Apache-2.0) y queda **explícitamente sin resolver**.

**Por qué esto encaja con el movimiento regulatorio europeo que esta KB ya tiene inventariado.** La
*Strategic Roadmap for Digitalisation and AI in the Energy Sector* de la Comisión y su iniciativa
insignia **AI.grids** —un modelo fundacional europeo para la operación de red— tienen un precedente
exacto y ya construido: **el modelo fundacional europeo para la atmósfera ya existe, es Apache-2.0 y
lo mantiene una organización intergubernamental con sus Estados miembros dentro del repo.** El
argumento de *engagement* en EMEA no es «podríamos construir esto»: es **«la plantilla de gobernanza
que la Comisión quiere para la red ya funciona en meteorología, y éstos son los 17 repos»**.

**Oportunidad concreta y su condición.** La pila está `graduated` en datos e `incubating` en modelo
(T82), y ECMWF pide por escrito **fijar un *tag* liberado** para uso operacional. Eso convierte el
primer entregable en algo muy vendible y muy acotado: **una distribución pinneada y validada de la
pila `anemoi` + `earthkit` para un TSO o DSO europeo**, con la matriz de madurez como anexo de
riesgo. `gridpp` entra como **dependencia LGPL enlazada**, nunca como base a forkear.

### Actualización del pase 19 (2026-11-24) — EMEA

**El *Roadmap* de junio tiene un artefacto contractual con fecha, y es el gancho comercial que
faltaba.**

Esta KB ya tiene inventariado el *Strategic Roadmap for Digitalisation and AI in the Energy Sector*
de la Comisión (**3 de junio de 2026**) y sus tres pilares — *Energy for AI*, *Digitalisation and AI
for the Energy System*, *Data for AI and the Energy System*. Lo que este pase añade es **lo que se
mueve detrás**:

- **Un acuerdo modelo entre asociaciones industriales, esperado en el segundo semestre de 2026.** El
  *Roadmap* se ancla en una **declaración de intenciones de 14 asociaciones industriales europeas**,
  con un **acuerdo modelo** previsto para H2-2026. **Esto es un artefacto contractual, no una
  política**: un acuerdo modelo de intercambio de datos es precisamente lo que destraba los
  *engagements* de datos que el propio *Roadmap* dice que están bloqueados por «gobernanza
  fragmentada y escaso intercambio de datos». Para un estudio, **el entregable es la implementación
  de referencia de ese acuerdo** — espacios de datos, control de acceso, procedencia — y la ventana
  es ahora, antes de que el acuerdo se publique.
- **Propuesta de modificación del Reglamento del Mercado Eléctrico, 17 de julio de 2026**, vinculada
  al *Roadmap*. ⚠️ **Estado de tramitación sin verificar**: se registra la fecha de la propuesta, no
  su adopción. Esta KB ya documenta que confundir el instrumento con su fecha de aplicación es su
  error más repetido (Reg. (UE) 2024/1689 vs 2026/1744): **no repetirlo aquí**.
- **ACER** trabaja con la Comisión en **indicadores de red inteligente**: métrica comunitaria, es
  decir, el criterio contra el que un DSO tendrá que reportar.
- **Soberanía como prioridad declarada:** la UE enmarca el control soberano sobre *«soluciones
  digitales, modelos de IA y algoritmos»* como prioridad estratégica. **La tabla del plano de forja
  de este pase es la respuesta operativa a eso**: AMIRIS, REMix, FAME, `mosaik` y DIETER son
  modelado energético **de autoría institucional europea y licencia permisiva o LGPL** (DLR, DIW
  Berlin, OFFIS). Un *engagement* EMEA que necesite argumentar soberanía ya no depende sólo de la
  pila `anemoi` de ECMWF: **hay motor de mercado, de sistema y de co-simulación, todo europeo y todo
  auditable**. Ése es el aporte comercial directo del hallazgo de forja.
- **Freno declarado, en palabras de la fuente:** la adopción sigue siendo **desigual** por los
  requisitos estrictos de seguridad de la infraestructura crítica, la gobernanza fragmentada y el
  escaso intercambio de datos. Las tres son condiciones de proyecto, no objeciones.

⚠️ **Fuentes: resumen de firma legal (Conventus Law) y documentos de política de la Comisión vía
`WebSearch`, a nivel de fragmento.** `conventuslaw.com` **no resuelve desde esta sesión** (fuera de
los dominios permitidos); se verificó explícitamente y se registra como tal. El número «14
asociaciones» y la fecha del acuerdo modelo son **de fuente secundaria**: confirmar contra el texto
de la Comisión antes de usarlos en una propuesta. Ítem abierto **19-R3**.

### Actualización del pase 20 (2026-11-28) — EMEA

**EMEA ES LA PRUEBA EN CONTRARIO DEL PASE, Y ESTÁ MEDIDA:** Noruega opera el sistema eléctrico
más dependiente de hidroelectricidad del mundo desarrollado **y su cadena de herramientas de
programación es cerrada.** SINTEF declara que **SHOP** (planificación de corto plazo y oferta)
lo usan **~25 productores hidroeléctricos, entre ellos los noruegos que generan ~80 % de la
electricidad del país**, y que ha sido «la herramienta de elección para este problema durante
décadas». La familia se reparte el problema: **SHOP** (diario/oferta), **EMPS** (largo plazo,
modelado de mercado) y **ProdRisk** (gestión estacional e interanual de embalses). SINTEF lista
el suministro de SHOP **como un servicio de soporte de decisión**, no como software libre: no se
localizó repositorio, precio ni licencia 2026 — se declara **COMERCIAL, SIN REPO LOCALIZABLE**.

**Por qué esto es una venta y no un obstáculo:** el cliente europeo que no es uno de esos ~25
productores no tiene ruta de adopción abierta al estado del arte regional. Y el propio SINTEF
publicó en 2026 el proyecto **InterOpt**, sobre cómo la IA puede hacer que las herramientas de
planificación *aprendan de la experiencia*, con **ANEO, Hydro Energi y Å Energi** como socios;
más un paper IEEE 2026 (SINTEF/NTNU/UQAC) de ofertas en bloque day-ahead en dos etapas que
**rinde a la par del modelo horario tradicional con muchísimo menos cómputo**. Es decir: la
agenda está publicada, la herramienta no. Ahí entra un stack permisivo.

**Suministro abierto EMEA verificado (todas las licencias leídas en bytes):**

| Repo | Licencia (bytes / sha256_12) | ★ | Último push | Qué aporta |
|---|---|---|---|---|
| [Deltares/Wflow.jl](https://github.com/Deltares/Wflow.jl) | MIT (1.081 B / `c86f059ee60a`) | 168 | 2026-11-26 | Modelo hidrológico distribuido en Julia — afluencias físicas |
| [Deltares/Ribasim](https://github.com/Deltares/Ribasim) | MIT (1.069 B / `9e716300e281`) | 64 | 2026-11-27 | Asignación de recursos hídricos (agua como restricción multiuso) |
| [neuralhydrology/neuralhydrology](https://github.com/neuralhydrology/neuralhydrology) | BSD-3-Clause (1.522 B / `24f55e857ae6`) | 598 | 2026-11-26 | LSTM lluvia-escurrimiento; rama por defecto **master** |
| [OpenSimHub/OpenHPL](https://github.com/OpenSimHub/OpenHPL) | MPL-2.0 (16.724 B / `4b89d4518bd1`) | 39 | 2026-11-10 | Librería Modelica de central hidroeléctrica (dinámica de conducción) |
| [energy-modelling-toolkit/hydro-power-database](https://github.com/energy-modelling-toolkit/hydro-power-database) | CC-BY-4.0 (18.649 B / `95df2e956486`) | 70 | 2026-01-19 | Base JRC de centrales hidroeléctricas — **es dato, no código** |
| [Fraktal-Norge-AS/HydroRL](https://github.com/Fraktal-Norge-AS/HydroRL) | MIT (1.072 B / `6d3caa1df41f`) | 2 | 2023-06-05 | RL para programación hidroeléctrica, empresa noruega — **~41 meses sin push** |

**Política EMEA, actualizando el pase 19 con cifras que antes no teníamos:** la *Strategic
Roadmap for Digitalisation and AI in the Energy Sector* (**3-jun-2026**) es comunicación de
política, **no legislación vinculante**, organizada en tres pilares (*Energy for AI*,
*Digitalisation and AI for the Energy System*, *Data for AI*). **La dotación es modesta y ahora
está cuantificada: ~75 M€ para IA en energía y ~190 M€ para soluciones digitales energéticas más
amplias.** Contrastar con los 50 M€ de INFRAEOSC que registró el pase de education: son órdenes
de magnitud de *capacitación*, no de despliegue. La propuesta de enmienda al **Reglamento del
Mercado Eléctrico (17-jul-2026)** sigue **SIN VERIFICAR en cuanto a adopción** — se registra la
fecha de la propuesta, nunca su aplicación (el error más repetido de esta KB). La declaración de
intención de **14 asociaciones industriales** con **acuerdo modelo esperado en H2-2026** sigue
siendo el artefacto contractual vendible, y la ventana es *antes* de que publique.

**El propio diagnóstico de la Comisión sigue siendo el mejor argumento de venta:** la adopción de
IA en energía es despareja por los *strict safety requirements* de la infraestructura crítica, la
*fragmented governance* y el *limited data-sharing*. Un plano hidrotérmico es exactamente donde
esas tres cosas se cruzan: el dato de afluencia es compartido, la decisión es crítica y la
gobernanza está repartida entre operador, regulador y productor.

### Actualización del pase 21 (2026-11-29) — EMEA

**Hallazgo estructural sobre esta propia KB, medido en 20 términos: la «A» de EMEA estaba
vacía.** `África` 2 menciones, `Africa` 0, `subsahariana` 0, `Nigeria` 0, `Kenia`/`Kenya` 0,
`Etiopía` 0, `Ghana` 0, `Tanzania` 0, `Sudáfrica`/`South Africa` 0, `Eskom` 0. Y la «M»
casi: `Medio Oriente` 1, `Middle East` 0, `Arabia`/`Saudi` 0, `Emiratos`/`UAE` 0, `Masdar` 0,
`ACWA` 0, `Egipto` 0, `Marruecos` 0. **EMEA en esta KB significaba Europa.** El propio buscador lo
confirmó desde el otro lado: la consulta regional de EMEA devolvió explícitamente que hay poco
sobre Medio Oriente o África más allá de una nota sobre los EAU. Este pase corrige África; **Medio
Oriente sigue siendo un hueco declarado**.

#### El compromiso con fecha, número y **objeción publicada**

- **Mission 300** (Banco Mundial + Banco Africano de Desarrollo): **más de 50 millones de personas
  conectadas en 40 países**, anunciado el **2026-06-16**. Metas a 2030: **250 M** (BM) + **50 M**
  (BAfD). Cerca de **US$15 mil millones** comprometidos y **~US$4,5 mil millones** de
  co-financiamiento. **Consejo de Sector Privado** lanzado en **mar-2026**. Hay *Progress Portal*.
- **Y la objeción hay que citarla junto al número:** **ODI** sostiene que el BM **no publicó la
  línea de base, el puente ni la fecha** desde la cual aísla su cifra, y que alcanzar el hito de
  junio implicaría un salto muy pronunciado en nueve meses. **Tratar los 50 M como cifra
  disputada.** Un cliente que la cite merece el dato y la objeción, no uno de los dos.

#### El gancho vendible, y es literal

Los **National Energy Compacts** de Mission 300 tienen «palancas digitales» (análisis GSMA), y los
países se agrupan por prioridad: **Nigeria** en el grupo de crecimiento rápido vía **mini-redes y
solar autónomo**; **Kenia** en el grupo de **planificación de mínimo costo y optimización de red**.

**El *compact* de Kenia nombra el entregable exacto de este plano.** No hay que construir el
argumento: el compromiso nacional ya pide planificación de mínimo costo, y el motor que la produce
—OnSSET— es **MIT** y lo firman KTH y el Banco Mundial. Es la coincidencia más limpia entre
instrumento político y base técnica abierta que esta KB ha registrado.

#### Los instrumentos regulatorios, con fecha

- **Nigeria**: cuando la red principal llega a una mini-red, el desarrollador elige entre **tres
  opciones** — interconectarse, vender activos por el equivalente a dos años de utilidad, u operar
  como respaldo. Es la respuesta al riesgo que mataba la bancabilidad de mini-redes.
- **Regulaciones Modelo Africanas de Mini-Redes**: plantilla para que los países adapten marcos.
- **Kenia**: reformas tarifarias de **EPRA**, acreditadas con mejorar la confianza del inversor.
- **DARES** (Banco Mundial) en Nigeria para expansión de acceso fuera de red.

#### Las dos cifras que invierten la narrativa

1. **Desde 2020, y por primera vez en el continente, las mini-redes y el solar autónomo conectaron
   más personas que las redes nacionales** (PNUD). La extensión de red dejó de ser el canal
   principal: el canal principal es exactamente lo que este plano modela.
2. **Solo el 14 % de los US$9.100 millones comprometidos a electrificación por mini-redes estaba
   desembolsado a principios de 2025.** El cuello de botella **no es el capital, es el pipeline
   bancable** — y un pipeline bancable es un conjunto de planes defendibles. El producto es el
   expediente.

**Sobre Europa, el dato nuevo y preciso:** el Roadmap Estratégico de Digitalización e IA en Energía
es la **Comunicación COM(2026) 501** (adoptada 3-jun-2026) — esta KB tenía el Roadmap desde el
pase 19 sin su número de documento. Y el **FSR/EUI** plantea la pregunta operativa que faltaba:
bajo el **Reglamento (UE) 2024/1689** (AI Act), **la cuestión abierta es si una tecnología
energética determinada califica como sistema de IA de alto riesgo**. Esa pregunta es un
entregable de consultoría, no una curiosidad jurídica. Se suma la alianza utilities + tecnológicas
para descarbonizar centros de datos en la UE (jun-2026).

### Actualización del pase 22 (2026-11-29) — EMEA

**El gancho más fechado y más accionable que esta KB ha encontrado en EMEA: una obligación legal
vencida, con Estados miembros nombrados en incumplimiento, y una implementación open source
Apache-2.0 funcionando en uno de ellos.**

- **Directiva (UE) 2024/1711** introdujo el **nuevo artículo 15a de «energy sharing»** (energía
  compartida) y modificó el artículo 4 (libre elección de suministrador). El plazo de transposición
  de **esas dos disposiciones** es el **17 de julio de 2026** —posterior al **17 de enero de
  2025** del resto de la directiva—, y la Comisión **abrió procedimientos de infracción** por falta
  de notificación el **25 de septiembre de 2026**.
- **18 Estados miembros** figuran reportados sin notificar transposición completa: Bélgica,
  Estonia, Irlanda, Grecia, España, Francia, Croacia, Letonia, Lituania, Luxemburgo, Hungría,
  Malta, Países Bajos, Polonia, Rumanía, Eslovenia, Finlandia y Suecia.

> **Advertencia de verificación, y es el error más repetido de esta KB:** la fecha del 17-jul-2026,
> el acto de infracción del 25-sep-2026 y **la lista de 18 Estados** provienen de **buscador y
> fuente secundaria**. **No se verificaron a nivel de documento** porque
> `energy.ec.europa.eu` y `eur-lex.europa.eu` **no resuelven en esta sesión** (`ENOTFOUND`: están
> fuera de los dominios permitidos). Se citan como **reportados**, no como derecho confirmado.
> Antes de usar la lista en una propuesta hay que abrir el registro de infracciones y la ficha NIM
> de EUR-Lex. Que la obligación exista está sólidamente reportado; **qué Estado está exactamente en
> qué estado, no**.

**Por qué esto se vende, y es una coincidencia que no se puede fabricar:** la obligación legal es
*repartir energía entre miembros de una comunidad*, y **OptimCE** —13 repos **Apache-2.0**, push
2026-11-28— implementa precisamente eso (generación y **simulación de claves de reparto**, CRM de
miembros, facturación, y **generación del expediente regulatorio ante el CWaPE**), construido
en **Bélgica**, que **está en la lista de infracción**. El pase 19 identificó que la ventana
EMEA era *antes de que publique el modelo de acuerdo*; aquí la ventana es más concreta todavía:
**el plazo ya venció y hay implementación de referencia**.

- **Demanda institucional con dinero detrás:** la convocatoria Horizonte Europa
  **HORIZON-CL5-2026-02-D3-20** pide explícitamente **herramientas open source** para gestionar
  activos compartidos y energía compartida en comunidades energéticas. No es una inferencia de
  mercado: es un comprador declarando el producto.
- **Procedencia del software y lo que implica:** OptimCE sale de **Locomotrice** (Win2Wal
  2023-2026, **Université de Liège** laboratorio BEMS + **CECOTEPE**) con cooperativas ciudadanas.
  Encaja con T92 del pase 20 —donde el organismo debe poder auditarse, abre— y con la prioridad de
  **soberanía** europea sobre modelos y algoritmos: toda la pila del plano es europea e
  institucional (TUM, ULiège, Portugal).
- **Sin cambios:** Roadmap **COM(2026) 501** (3-jun-2026), ~**75 M€** para IA en energía y ~**190
  M€** para digitalización energética; la pregunta abierta del AI Act (Reglamento (UE) 2024/1689)
  sobre si una tecnología energética califica como **alto riesgo** sigue siendo entregable de
  consultoría.

### Actualización del pase 22 (2026-11-29) — EMEA · primera medición del **Medio Oriente**

El pase 21 midió que «EMEA» en esta KB significaba **Europa**: África con 2 menciones y Medio
Oriente con 1, y lo dejó declarado como región virgen. **Primera medición de la M de EMEA:**

- **Saudi Electricity Company se renombró «Saudi Energy» en febrero de 2026.** Dato de
  identificación, no cosmético: es exactamente la clase de renombre que T91 demostró invisible para
  la búsqueda — cualquier inventario que busque «Saudi Electricity Company» a partir de ahora
  devolverá resultados incompletos sin avisar.
- **Saudi Energy energizó 49 subestaciones y 131 transformadores de transmisión en el H1 de 2026.**
- Acuerdos de 2026 de Saudi Energy con **HUMAIN** y otros actores de infraestructura digital que
  ligan explícitamente **planificación de infraestructura eléctrica con expansión de IA**.
- **Masdar** inició la construcción de un proyecto de energía limpia de **US$ 6.000 M** en Abu
  Dabi para soportar crecimiento de IA y datacenters (**octubre de 2025**); ADNOC y Masdar firmaron
  en **2024** un pacto con Microsoft para alimentar datacenters con el portafolio limpio de Masdar.
- **S&P Global** espera que la capacidad de datacenters del **CCG supere los 3 GW** en cinco años;
  el **Middle East Institute** describe una **red integrada de electricidad y datacenters**
  liderada por Arabia Saudita, EAU y Qatar, posicionada como clúster de *back-end* de IA.

> **Hueco declarado:** **no se encontró ningún marco regulatorio de IA para utilities** de Arabia
> Saudita ni de EAU. Las fuentes del tramo son mayoritariamente **comentario sectorial y blogs de
> proveedor** (dos de ellos con encuadre promocional explícito), y varias cifras fechadas 2026 no
> se pudieron contrastar contra fuente oficial. Se registra como **primera pasada de una región
> virgen**, con el nivel de confianza más bajo de este pase: **lo verificable es la escala
> anunciada, no la regulación.**

**Nota de alcance del plano:** el Medio Oriente **no aportó nada al plano de comunidades
energéticas P2P** — ni regulación, ni software, ni piloto. El material de la región es de
**generación a escala y datacenters**, que es otro plano. Se dice explícitamente para que el
silencio no se lea como cobertura.


### Actualización del pase 23 (2026-11-30) — EMEA · la hoja de ruta de la Comisión, y la **inversión** que esconde el resultado de AR7

#### 🔴 El instrumento más importante para esta KB de todo el pase, y no es marino

**Hoja de Ruta Estratégica para la Digitalización y la IA en el Sector Energético, COM(2026) 501
final, adoptada el 3-jun-2026**, dentro del *European Technological Sovereignty Package*.

- **Tres pilares:** (I) integración **sostenible de los centros de datos** en el sistema energético;
  (II) despliegue de soluciones digitales y de IA **en** el sistema energético; (III) **datos** para
  la IA y el sistema energético.
- Complementados por acciones sobre **confianza en las soluciones de IA**, **ciberseguridad de
  infraestructura energética crítica**, **competencias digitales** del sector y cooperación
  internacional.
- **Lenguaje de soberanía explícito:** la UE debe conservar **control soberano** sobre las
  soluciones digitales, los modelos de IA y los algoritmos de los que depende su sistema energético.
- **Continuación legislativa:** propuesta de **modificación del Reglamento del Mercado Eléctrico,
  17-jul-2026**, que se presenta como derivada de la Hoja de Ruta.
- Es una **comunicación de política, no legislación vinculante** — pero marca la dirección a 2030.

⚠️ La cifra de **hasta €94.000 M anuales de ahorro para 2035** por optimización de O&M con IA
procede del **material de prensa de la propia Comisión**: se etiqueta como tal y **no** se usa como
dato independiente. El dictamen del CESE enumera objetivos que **no coinciden** con el marco de
tres pilares; prevalece el texto final de la Comisión.

**Por qué importa más que cualquier hallazgo marino:** el pilar de soberanía y el de datos son la
justificación institucional de **preferir un stack abierto y auditable** frente a uno propietario
extracomunitario, que es precisamente la tesis de arquitectura de esta KB. Es el argumento que
faltaba para la primera página de una propuesta en EMEA.

#### La eólica marina británica: AR7 batió el récord **y el flotante empeoró**

Resultados anunciados el **14-ene-2026**: **8.437,5 MW** adjudicados en ocho proyectos, la mayor
subasta eólica marina de Europa. **8.245 MW de cimentación fija** y **192,5 MW flotantes**. RWE se
llevó ≈6,9 GW; SSE, 1,4 GW de Berwick Bank.

🔴 **La inversión que hay que leer, porque contradice la narrativa del sector:** dentro de una
subasta récord, **el flotante subió de precio y bajó de volumen**.

| | AR6 | AR7 (14-ene-2026) | Dirección |
|---|---|---|---|
| Precio de ejercicio flotante (precios de 2024) | £194,97/MWh | **£216,49/MWh** | ⬆️ **más caro** |
| Capacidad flotante adjudicada | ≈400 MW (un proyecto) | **192,5 MW** (dos proyectos) | ⬇️ **menos de la mitad** |

Los dos flotantes son **Erebus** (mar Céltico, Blue Gem Wind) y **Pentland** (norte de Escocia,
CIP). ⚠️ Las fuentes discrepan en el reparto por proyecto (92,5 + 100 MW frente a 100 + 100); el
total de 192,5 MW sí es consistente. La firma de los contratos por la LCCC se sitúa el
**26-mar-2026** según una fuente de **menor fiabilidad**: se registra con esa etiqueta.

**La lectura:** "el flotante está escalando en Europa" **no es lo que dice AR7**. Para una
propuesta, eso cambia el argumento: el valor del cribado barato de configuraciones (Receta 76)
**sube** cuando el coste por MW flotante sube, porque el margen de error se estrecha.

**Contexto de arranque de ronda:** 2026 se esperaba más flojo en adjudicación de áreas tras un 2025
con licitaciones desiertas o rediseñadas; varias rondas concluyen en 2026 (A09 en Francia, North
Sea Central y Hesselø en Dinamarca, Bass Strait en Australia).

### Actualización del pase 24 (2026-11-30) — EMEA · **la puerta regulatoria del plano, y cae sobre el IMPORTADOR el 2027-01-01**

**EMEA no aporta a este plano capacidad: aporta la obligación.** El Reglamento de Metano de la UE
(**(UE) 2024/1787**) impone a los **importadores** de petróleo, gas y carbón demostrar que el
producto viene de productores con medidas de **MRV equivalentes** a las europeas.

| Elemento | Contenido | Fecha |
|----------|-----------|-------|
| Equivalencia MRV para contratos nuevos | Obligatoria para contratos **firmados o renovados después del 2024-08-04** | **2027-01-01** |
| Contratos anteriores al 2024-08-04 | Deber más ligero: **«todos los esfuerzos razonables»** para lograr equivalencia + informe anual de resultados | en vigor |
| Alternativa para GNL | El productor puede acreditar **OGMP 2.0 Nivel 5 con verificación** en lugar de la equivalencia | 2027-01-01 |
| Reporte de **intensidad** de metano | Obligación posterior y separada | **2028-08-05** |
| Periodo de gracia en sanciones | La Comisión **recomienda** a los Estados no multar a importadores por incumplimientos de **2027-2029**, salvo infracción fraudulenta. **Es una recomendación NO VINCULANTE y las obligaciones siguen vigentes**; reevaluable antes del **2028-01-01** | recomendación de 2026 |
| Presión política | Macron pidió a la UE un **retraso de un año** de los requisitos de importación. **No hay decisión confirmada** en las fuentes consultadas | 2026 |

⚠️🔴 **ADVERTENCIA DE FUENTE, OBLIGATORIA Y REPETIDA DEL PASE 22:** todo lo anterior proviene de
**circulares de despachos de abogados y resúmenes secundarios**. **`energy.ec.europa.eu` NO RESUELVE
en esta sesión** —`getaddrinfo ENOTFOUND`, confirmado otra vez en este pase, y lo mismo le pasa a
`eur-lex.europa.eu`— así que **ninguna de estas fechas está verificada a nivel de documento**. Son
pistas fechadas y accionables para una propuesta, **no** texto legal citable ante un cliente. Para
levantar esto hace falta habilitar esos dominios en la configuración de red de la sesión.

**Por qué esta puerta es el mejor gancho comercial del plano:** la obligación **no recae sobre quien
emite** sino sobre **quien compra**, y un importador no puede firmar un contrato conforme sin que su
proveedor tenga MRV equivalente. **El deber viaja por la cadena de suministro aguas arriba, desde
una mesa de compras europea hasta un activo del Golfo o de APAC** — exactamente las dos regiones
donde está creciendo la capacidad (T114). El entregable es un **expediente de equivalencia**, y es
la Receta 79.

**La contracción europea, con sus cifras en conflicto declaradas:** la Comisión afirma que ha
cerrado **~un cuarto** de las refinerías del bloque en 20 años, con **~10 %** menos de capacidad;
otras fuentes hablan de **−20 % y 35 cierres desde 2009** (datos de Concawe). ⚠️ **Son métodos y
ventanas temporales distintos y no se adopta un número único.** Cierres concretos de 2026: **Shell
Wesseling 90.000 b/d** (marzo 2026), **Ineos Grangemouth** (primavera 2026), **BP Gelsenkirchen**
reducida; **~550.000 b/d** retirados o degradados desde comienzos de 2025 (S&P Global). S&P proyecta
otra caída de **un quinto hasta ~9 millones de b/d en 2035**. Reacción política: el comisario
**Dan Jørgensen** habló de *«wake-up call»* y von der Leyen giró hacia las refinerías por seguridad
de suministro (octubre 2026).

**Y EMEA también escribe software de este plano:** **NeqSim** (Equinor, Noruega, Apache-2.0, el
motor de gas natural), **tespy** (consorcio oemof, Alemania, MIT), **aphros** (ETH Zúrich, MIT), y
**Metroscope** (Francia, Modelica) — este último con la licencia que **no** es permisiva (T118).
Que la operadora estatal noruega publique su motor de procesos en Apache-2.0 es el argumento de
credibilidad más fuerte disponible para una propuesta europea.



#### 985-M-EMEA — El cuarto de hora como unidad de liquidación, y la única región donde se arranca desde un repo (pase 27, 2026-12-01)

> ⚠️ **Fuentes secundarias.** El *ENSTO-E Balancing Report 2026* **no se pudo leer** (ENOTFOUND
> por el proxy). Ver el aviso de grado de fuente en **985-M-NA**.

**El hecho estructural: el período de liquidación de desvíos (ISP) es de 15 minutos** y es la
unidad de los mercados de balance europeos; **PICASSO** opera **aFRR** y **MARI** opera **mFRR**.
Grecia liquida también cada 15 minutos.

**Reforma nórdica, que es la más fechada y la más explotable:**
- La liquidación pasó de **60 a 15 minutos**: cada cuarto de hora liquida de forma independiente.
- **Dinamarca y Finlandia** valoran el desvío con **mFRR y aFRR**; **Suecia y Noruega** siguen con
  **mFRR solamente** hasta su propia entrada en PICASSO. ⇒ **el mismo producto se liquida con dos
  fórmulas distintas dentro del mismo mercado nórdico**, y un alcance que asuma una sola
  construye mal el motor.
- **El 1 de junio de 2026 Fingrid sustituyó la regla max/min por una mezcla ponderada por volumen
  de precios mFRR y aFRR.**
- Se reporta que la metodología de precio de desvío migra de **basada en promedio a marginal**, y
  una reforma de mFRR esperada en 2026.

**DISCREPANCIA QUE SE IMPRIME, NO SE RESUELVE:** la cadencia de *clearing* de **MARI**. Una
fuente la da en **MTU de 15 minutos**; otra describe un *clearing* **continuo cada 4 segundos**.
*(El valor de 4 segundos corresponde, por lo que se entiende del diseño, al ciclo de optimización
de activación de **PICASSO/aFRR** y no al clearing de MARI — pero **no se pudo confirmar contra
fuente primaria**, así que ambas lecturas quedan registradas.)* **Un motor de liquidación que
elija mal esta constante produce una factura indefendible.**

**La oportunidad: es la única región del plano donde la base de código existe, es permisiva y está
viva.** El *stack* entregable, todo con licencia verificada por byte-read:

- **Acceso y normalización:** [`nordic-balancing`](https://github.com/Razikale365/nordic-balancing)
  MIT (5 fuentes → 15 min UTC), [`esett-py`](https://github.com/hoofir/esett-py) MIT,
  [`entsoe-quickstart`](https://github.com/whipeeer-creator/entsoe-quickstart) MIT,
  [`ceps-ote`](https://github.com/whipeeer-creator/ceps-ote) MIT,
  [`entsoe-api-node`](https://github.com/rabinage/entsoe-api-node) MIT (17 ★),
  [`krose/entsoeapi`](https://github.com/krose/entsoeapi) MIT (26 ★, **R**).
- **Procedencia:** [`nordic-balancing-watch`](https://github.com/Razikale365/nordic-balancing-watch)
  MIT — **cuándo se publicó cada precio y cada revisión posterior**. Es la pieza que convierte un
  número en evidencia.
- **Aritmética fina:** [`afrr-remuneration`](https://github.com/energy2market/afrr-remuneration)
  MIT — **remuneración aFRR en resolución de SEGUNDOS**, el único del plano que baja del cuarto
  de hora.
- **Oferta:** [`nexa-mfrr-nordic-eam`](https://github.com/phasenexa/nexa-mfrr-nordic-eam) MIT
  —construye, **valida** y emite el **CIM XML** de la oferta mFRR nórdica—.
- **Protocolo de flexibilidad:** **UFTP / LF Energy Shapeshifter**, Apache-2.0 en Java (13 ★,
  **12 forks**) y **MIT-OR-Apache en Rust con firma**.
- **Mapa de alcance:** [`awesome-european-energy-data`](https://github.com/whipeeer-creator/awesome-european-energy-data)
  **CC0** — *«la interfaz, el acceso y qué se rompe. 13 países, TSO por TSO»*. **Es el documento
  con el que se estima un engagement europeo de este plano.**

**Aviso de copyleft:** [`ASAM`](https://github.com/AncillaryServicesAcquisitionModel/ASAM) es el
repo **más estrellado** del plano (19 ★) y es **GPL-3.0** (35.149 B `3972dc9744f6`, byte-idéntico
al par que registró la KB de automotive). **Oráculo fuera de proceso para pruebas diferenciales;
no se vendoriza en un entregable propietario.**

**Contexto de política, y es lo más débil del bloque:** ENTSO-E respondió en **noviembre de 2025**
a la consulta de la Comisión sobre la **Hoja de Ruta Estratégica de Digitalización e IA en
energía**, esperada para el **2T-2026**, pidiendo estándares de seguridad de IA para
infraestructura crítica —auditabilidad, resiliencia— y mecanismos que garanticen que **la IA
apoya al operador humano en vez de desplazar su supervisión**, más un **organismo independiente
a nivel UE**. Una publicación de la Comisión de **enero de 2026** sobre IA en redes inteligentes
recomienda guía sectorial específica sobre **AI Act y GDPR** en energía y un marco unificado para
**flexibilidad de demanda dirigida por IA**. ⚠️ **NO SE PUDO CONFIRMAR si la Hoja de Ruta del
2T-2026 se publicó.** Hueco declarado, no cobertura.

#### Pase 29 (2026-12-03) — EMEA · almacenamiento geológico: **la única región con una CIFRA OBLIGATORIA y un titular nombrado, y la cifra está en disputa al doble**

EMEA es la región donde este plano tiene **una obligación cuantificada con
sujetos identificados**, lo que no ocurre en ninguna otra. El Net-Zero Industry
Act fija **50 Mt/año de capacidad de inyección de CO2 operativa para 2030** y
reparte la obligación entre **44 productores de petróleo y gas identificados por
la Comisión**. La capacidad sólo cuenta si está en un sitio **con permiso bajo la
Directiva 2009/31/CE** y **disponible para el mercado** en 2030. Y la Comisión ya
dictaminó: la comunicación **COM(2026) 252, de 28 de mayo de 2026**, concluye que
las contribuciones proyectadas por los productores **no muestran avance
suficiente**.

**La disputa, que es el entregable.** Las proyecciones a 2030 difieren casi al
doble y conviven en documentos oficiales y sectoriales:

| Fuente | Capacidad proyectada a 2030 | Naturaleza |
| --- | --- | --- |
| *Briefing* de la CCSA sobre el informe de la Comisión | **hasta 33,1 Mtpa** | asociación sectorial |
| Análisis de 33 sitios planificados (Enerdata) | **~60 Mt/año** (rango medio) | consultora, condicionado a FID a tiempo |
| Obligación NZIA | **50 Mt/año** | vinculante |

Una obligación de 50 entre una estimación de 33 y otra de 60 **es exactamente el
hueco donde se vende un expediente de reconciliación por sitio**, marcando cuáles
dependen de una decisión final de inversión pendiente.

**Palanca adicional poco explotada:** el NZIA obliga a los Estados miembros a
**publicar los datos geológicos** de sitios potenciales de almacenamiento. Es
insumo público, gratuito y por Estado miembro — el sustrato de cribado.

⚠️ **LÍMITES DECLARADOS:** (a) **no encontré ningún texto de propuesta
legislativa para reformar la Directiva 2009/31/CE**; la actualización documental
localizada es la **guía revisada del 23-jul-2024**. No vender una reforma en
curso. (b) `eur-lex` sólo se alcanzó por resultado de búsqueda; **el PDF primario
no se leyó** — undécimo pase consecutivo de la flota sin texto regulatorio
primario.

**Contexto de política digital que afecta al encargo.** La **Hoja de Ruta
Estratégica para la Digitalización y la IA en el Sector Energético**, adoptada el
**3 de junio de 2026**, es **comunicación no vinculante** pero señala cambio
regulatorio a 2030, y su texto reivindica que la UE conserve **control soberano**
sobre las soluciones digitales, modelos y algoritmos de los que depende su
sistema energético. Asignación modesta: **~75 M EUR** a IA en energía y **~190 M
EUR** a soluciones digitales energéticas más amplias (Horizonte Europa). Se firmó
una **declaración de intenciones de catorce asociaciones industriales europeas**,
con acuerdo modelo esperado en el **segundo semestre de 2026**. ⚠️ Una fuente
menciona una propuesta de modificación del Reglamento del Mercado Eléctrico el
**17-jul-2026**: **no confirmada en fuente primaria**.

**Reino Unido, con el estado real de las FID.** Track-1 pasó FID: contratos del
East Coast Cluster firmados el **10-dic-2024** y HyNet el **24-abr-2025**, con
arranque previsto en **2028**. Track-2 (Acorn, Viking) tiene apoyo pero **sin FID
confirmada**: **9.400 M GBP** comprometidos para CCUS en el período de la
Spending Review y **200 M GBP** anunciados para que Acorn alcance FID, con
calendario declarado sólo como «later in this Parliament subject to readiness and
affordability». ⚠️ **No localicé información de licencias de almacenamiento de la
NSTA para 2026: hueco declarado.**

**Capa abierta medida en EMEA — y es la mejor del mundo en este plano.** El único
stack permisivo, institucional y vivo es europeo:
[sintefmath/JutulDarcy.jl](https://github.com/sintefmath/JutulDarcy.jl) (MIT,
171★, SINTEF Digital, Noruega) con
[Jutul.jl](https://github.com/sintefmath/Jutul.jl) (MIT, 80★) y
[PyJutulDarcy](https://github.com/sintefmath/PyJutulDarcy) (MIT, 35★), más
[CO2BLOCK](https://github.com/ImperialCollegeLondon/CO2BLOCK) (Imperial College,
**dominio público**). **La región que tiene la obligación cuantificada es también
la que tiene el software permisivo. Esa coincidencia no se repite en ningún otro
plano de esta KB.**
#### 🆕 Pase 30 (2026-12-04) — EMEA · el certificado horario: **la región que tiene el estándar, el registro y el aplazamiento a la vez**

**EMEA aporta el marco institucional del plano.** El GO europeo tiene base obligatoria en la
Directiva de Energías Renovables (**Art. 19**) y en **EN 16325**, mientras **EECS** —el sistema que
operan los *issuing bodies*— es **voluntario**. La **AIB (Association of Issuing Bodies)** agrupa
**30 miembros** emisores de GOs de electricidad y ha publicado un **Reflection Paper** sobre el
marco post-2030 en el que presenta los GOs como **el instrumento principal para probar origen y
titularidad**, pidiendo vínculo más estrecho con la **Union Database** y **supervisión más fuerte de
las afirmaciones energéticas corporativas**. La AIB también respondió a la consulta de revisión de
la **Directiva de Diseño del Mercado Eléctrico** y a un *position paper* de ENTSO-E sobre diseño de
mercado de GOs.

**Señal de granularidad, y hay que marcarla como débil:** se reporta que la AIB tiene calendario de
implantación de **EECS 2.0** y que el cambio esperado para 2026 es la **granularidad horaria**, en
sustitución de certificados anuales. ⚠️ **Esto viene de UNA fuente de comentario sectorial y no se
pudo confirmar en publicaciones de la AIB: no citar como hecho.**

**Señal de mercado que sí es nítida:** desde el **2-ene-2026**, Platts cambió sus evaluaciones de
precio de «EU Guarantees of Origin» a **«AIB Guarantees of Origin»**, de modo que el precio de
referencia refleja ahora certificados de **países miembros de la AIB certificados EECS**. Es un
cambio de definición del subyacente, no de nivel de precio: **cualquier serie histórica de precio
de GO cruza una discontinuidad en esa fecha.**

**El aplazamiento, que es la noticia estructural de la región.** El acto delegado **RFNBO**
(Reglamento Delegado 2023/1184) fija la correlación **mensual hasta final de 2029** y **horaria
desde 2030**, permite a un Estado miembro adelantarla a **julio de 2027** y lleva incorporada una
**revisión en 2028**. Sobre la mesa hay cuatro propuestas de retraso: **2036** (liderada por
Chequia), **2038** (liderada por Alemania), **2040** (variante modelada en un estudio de impacto de
EDF) y la posición de **BDEW**, que pide evitar el salto a horaria en 2030 o posponerlo a **2035**
alineado con el escalonamiento de adicionalidad. Capstone esperaba la revisión **publicada para
junio de 2026** con la transición movida a **2032-2033**. ⚠️ **No se pudo confirmar si la revisión
fue adoptada ni su fecha final: verificar en el Diario Oficial.**
**Nota jurídica que cambia el diseño del sistema:** bajo **RED III Art. 30** el modelo obligatorio
de cadena de custodia para RFNBO es el **balance de masas**, y **no se admite *book-and-claim*** —
que es la diferencia dura frente a un GO. **Un GO no sirve para certificar condición RFNBO.**

**Suministro abierto de la región: es donde está el pensamiento, y está parado.**
[`project-origin/*`](https://github.com/project-origin/registry) (**Apache-2.0**, de **Energinet**,
el TSO danés) contiene el diseño federado y el argumento cuantitativo contra blockchain (**300 M de
contadores europeos → hasta 1,2 · 10⁹ tx/hora, 11 · 10¹² tx/año**), pero su **`main` está congelado
desde 2025-09-22** bajo **10 ramas `renovate/*` de 17**.
[`Future-Energy-Associates/granular_certificate_registry`](https://github.com/Future-Energy-Associates/granular_certificate_registry)
(**Apache-2.0**, Reino Unido, financiado por **Google y Quinbrook**) es **el único registro vivo**
(commit 2026-10-23) y **siembra su demo con datos de Elexon**.
[`energywebfoundation/origin`](https://github.com/energywebfoundation/origin) (**MIT**, 109★) está
**formalmente sustituido por Green Proofs** (aviso sólo en `docs/index.md`). Piezas menores del
Reino Unido: `bloomgithub/rego-tracker` y `TannerL22/uk-carbon-rego-monitor` (**ambos sin
licencia**) para **REGO**. Y `pypsalabs/spain-datacenter-decree` (**sin licencia**, 5★) modela el
decreto español de *data centers*, que es el punto donde este plano toca la tesis central de esta KB
(la red como cuello de botella de la IA).

**Oportunidad para Globant en EMEA**: el encargo defendible es **el expediente de doble régimen**
(Receta 98) más **la integración con la Union Database** que la propia AIB pide; y, en hidrógeno,
señalar que **el GO no vale para RFNBO** (balance de masas, no *book-and-claim*) es la corrección
que más dinero ahorra en fase de diseño.


#### 🆕 Pase 31 (2026-12-04) — EMEA · el punto de recarga como punto de venta: **la única región del mundo que exige que el kWh esté FIRMADO, y por eso es la única que escribió el software**

**El deber de precio, con artículo y umbral.** El **Reglamento (UE) 2023/1804 (AFIR)**, aplicable
desde el **2024-04-13**, obliga en su **artículo 5**: en puntos de acceso público **de ≥50 kW**,
el **precio ad hoc debe basarse en el precio por kWh** de la electricidad entregada, y el operador
debe **mostrar ese precio por kWh —y cualquier tasa de ocupación por minuto— ANTES de que el
usuario inicie la sesión**, de modo que la comparación sea posible. **Por debajo de 50 kW** no hay
obligación de facturar por kWh, pero **sí de revelar los componentes en un orden fijo**: precio
por kWh, luego por minuto, luego por sesión, luego el resto. Y las diferencias de precio entre
usuario final y proveedor de servicios de movilidad deben ser **proporcionadas y objetivamente
justificadas**.

**El deber de medida, que es lo que hace a esta región única.** La metrología legal alemana
(*Mess- und Eichrecht*, «Eichrecht») va un paso más allá del precio: exige que el **valor de
contador esté FIRMADO criptográficamente** en el inicio y el fin de la transacción, y que el
cliente pueda **verificarlo por su cuenta** con una software de transparencia. La Open Charge
Alliance lo documenta explícitamente: *«las leyes Eichrecht alemanas exigen que los CDR incluyan
valores de contador firmados para el inicio y el final de la transacción»*. El formato es **OCMF**.

**Y aquí está la correlación limpia del pase: el software nace donde está la obligación.**
**14 de 14** piezas de la capa de prueba inventariadas hoy son **EMEA** (Alemania ×8, Países Bajos
×2, Dinamarca, Eslovenia). La verificación completa —*Chargy*, siete repos **AGPL-3.0** empujados
todos **hoy 2026-12-04**— es alemana. El carril permisivo (`hupe1980/emob` + `hupe1980/ocmf`,
**MIT OR Apache-2.0**) es alemán. La publicación de precios ad-hoc (`ladepreis-api`) es alemana;
la danesa (`zipel/ChargingPrices`) es su equivalente nacional. **Ninguna otra región tiene una
sola pieza.**

**La grieta de la región, y no es técnica.** El **BEUC** (federación europea de consumidores)
publica en 2026 una nota de política que sostiene que **la transparencia sigue fallando en la
práctica** pese a AFIR: información de precios **fragmentada, difícil de interpretar o
excesivamente técnica**, y una amplia dispersión de precios ad hoc documentada en los Países
Bajos; propone una hoja de ruta para endurecer las disposiciones de precio. **La norma existe,
la capa de datos existe, y el resultado para el consumidor sigue siendo ilegible.** Eso es un
encargo de producto, no de cumplimiento.

> ⚠️ **No verificado, y se marca como tal:** una fuente secundaria afirma que un tribunal de
> **Múnich** resolvió en **octubre de 2026** sobre un recargo de *roaming* no explicado,
> aplicando la prueba de proporcionalidad del art. 5. **No se pudo confirmar en fuente primaria
> ni en prensa judicial.** Se registra como **claim de blog**, no como jurisprudencia. Precedente
> del pase 24 de automotive: una posición legislativa se dio la vuelta en 48 horas; no se arrastra
> un fallo sin confirmar.

**Oportunidad.** Dos encargos distintos y los dos tienen sustrato hoy: (a) **expediente Eichrecht
por el carril permisivo** —firma → verificación → línea de factura sobre el dual MIT/Apache de
Rust, sin tocar la AGPL de Chargy, con Chargy desplegado **sin modificar** como verificador de
referencia (receta P102); (b) **capa de legibilidad de precio AFIR** que convierta los componentes
que el art. 5 obliga a revelar en una comparación que el conductor entienda antes de enchufar,
apoyada en `ocpi-tariffs` para el cálculo —**con su ausencia de licencia resuelta antes de
empezar, porque con 40★ es la pieza más usada del plano y no se puede redistribuir** (receta P103).

#### 🆕 Pase 32 (2026-12-05) — EMEA · el certificado energético del edificio: **la región ordenó 27 registros, no ordenó ningún esquema, y seis meses después del plazo está en infracción con los 27**

**La región con el deber más fuerte del mundo en este plano y con la oferta abierta más
desproporcionadamente pequeña respecto a él.** Cronología, toda de fuente secundaria nombrada
⚠️ (no se alcanzó texto primario: `eur-lex.europa.eu` y `energy.ec.europa.eu` devuelven **000**,
T171):

- **EPBD refundida (UE) 2024/1275**: transposición el **29-05-2026**. Su **art. 22** exige
  **bases de datos nacionales de prestación energética de edificios en pie para esa fecha**, y
  la guía de la Comisión describe el plazo como **no aplazable** para las obligaciones de
  **sistema de control independiente**. Alcance previsto de la base: certificados, **pasaportes
  de renovación**, **indicador de preparación inteligente** e inspecciones, con acceso para
  propietarios, autoridades y entidades financieras.
- **15-07-2026: la Comisión envía cartas de emplazamiento a los 27 Estados miembros** por no
  haber transpuesto plenamente. Dos meses para responder; después, dictámenes motivados.
  ⚠️ **Matiz que no se oculta: la infracción es por transposición/notificación INCOMPLETA, no
  por inacción; varios Estados tienen transposición parcial.**
- **Marzo de 2026**: 19 Estados ya habían recibido emplazamiento por el borrador del **Plan
  Nacional de Renovación de Edificios** (plazo 31-12-2025).
- Excepción de calendario registrada: el **art. 17(15)** (prohibición de incentivos a calderas
  de combustible fósil) vencía antes, el **01-01-2025**.

> ***!!! LA OFERTA ABIERTA PARA CONSTRUIR ESAS 27 BASES DE DATOS ES CERO. Y LAS OTRAS DOS PIEZAS
> QUE LA PROPIA DIRECTIVA NOMBRA ESTÁN IGUAL: `building renovation passport` 3 repos / 0 con
> ≥10 ★, `smart readiness indicator` 5 / 0. LAS TRES PIEZAS NOMBRADAS POR LA DIRECTIVA SUMAN
> ONCE REPOSITORIOS EN EL MUNDO Y NINGUNO LLEGA A 10 ★. !!!***

**🇬🇧 Y el contraejemplo que decide la tesis del pase está DENTRO de esta región.** El Reino
Unido (fuera de la UE) tiene **el mejor canal del mundo en este plano**: registro público de
England & Wales con ~**23-30 millones** de certificados, **volcado masivo de ~5,6 GB**, **API de
desarrollador** y **OGL v3.0** sobre los campos no-dirección; acceso vía cuenta **GOV.UK One
Login** con *bearer token*, volcado mensual y API diaria. ⚠️ Una fuente sitúa la **retirada del
sitio `opendatacommunities` el 30-05-2026** con migración a `get-energy-performance-data.communities.gov.uk`
— **no confirmado, y no pude probar ninguno de los dos hosts (000).** La **Regulación 30A**
prohíbe publicar en el volcado el nombre de una persona o los datos con *opt-out*; una fuente
afirma que la reforma retirará ese *opt-out* — **sin confirmar**.
==> ***TODA LA OFERTA ABIERTA SOBRE ESE CANAL SON DIEZ REPOS Y NINGUNO PASA DE 7 ★*** (el mayor,
`centrefornetzero/epc-ppd-address-matching`, **MIT**, es además **el repo más estrellado de la
capa del registro en el mundo entero**). Cuatro de los diez están **archivados o autodeclarados
obsoletos** —incluida la calculadora **del propio ministerio británico**,
`UKGovernmentBEIS/beis-business-energy-efficiency-sme-alpha`— y cinco **no tienen licencia**.

**La mejor pieza europea, y hay que decir qué no es.**
`EURAC-EEBgroup/pyBuildingEnergy` (**BSD-3-Clause**, `LICENSE.md` 1.520 B `78f5fa2ecdbe`,
**65 ★**, push **2026-12-02**), de EURAC Research: implementa **ISO 52000**, la norma de cálculo
que la EPBD referencia. ⚠️ **Calcula la prestación; no emite el certificado, no lo inscribe y no
modela el expediente administrativo.** Y los dos implementadores españoles de ISO 52000-1
(`pachi/epbdjs` **MIT**, `energiacte/epbdcalc`) están **archivados y autodeclarados obsoletos**.
`CarlosBeltranVelamazan/NBEM` (**MIT**, 1.083 B `e8d55636a3b3`, 6 ★, ES) construye modelos de
parque **a escala nacional a partir de certificados** — es el precedente más cercano a lo que el
art. 22 quiere.

**Oportunidad.** **Vender el esquema y el control, no el CRUD** (Receta 106): 27 Estados
necesitan lo mismo, ninguno tiene oferta abierta, y **el primer esquema nacional de intercambio
que se publique fija el estándar de facto de los otros veintiséis**. Y en el Reino Unido, la
Receta 105: **separar la mejora del edificio de la mejora del factor de red** — hueco nombrado
por `Mele0/EPC` («*EPC Mirage*», **MIT**, 0 ★) y por nadie más.
**⚠️ Reloj: el emplazamiento del 15-07-2026 da dos meses; el siguiente paso son dictámenes
motivados. La ventana de «llegar antes del texto definitivo» se está cerrando por arriba.**


#### 🆕 Pase 33 (2026-12-05) — EMEA · el ahorro como acto certificado: **tres países publican el precio exacto del kWh ahorrado y no existe UN SOLO repositorio que calcule contra ninguno de los tres**

**El deber sube, y las fechas son de 2026.** Art. 8 de la EED **(UE) 2023/1791**: nuevos ahorros
anuales del **1,3 % (2024-2025) → 1,5 % (2026-2027) → 1,9 % (2028-2030)** (media 1,49 %). Los
ahorros de un periodo **no** cuentan para periodos anteriores, y los que sólo reflejan derecho
obligatorio de la UE **no se pueden reclamar**. ⚠️ **No se halló información sobre procedimientos
de infracción relativos al art. 8: se declara como no establecido, no como ausente.**

| País | Instrumento 2026 | La cifra que lo ordena |
|---|---|---|
| **Francia** | **6ª periodo CEE, 2026-01-01 → 2030-12-31** (decreto **n.º 2025-1048**, *JO* 2025-11-04) | **1.050 TWh cumac/año** (+35 %), **280 TWh cumac/año** a precariedad, penalización **0,015 €/kWh cumac** (**0,02 €** en precariedad), **221 fiches** estandarizadas, tope de **500 TWh cumac** para programas |
| **España** | **Orden TED/133/2026, de 25 de febrero** (BOE-A-2026-4522) | **810 ktep = 9.420,28 GWh**; **2,31 M€/ktep = 198.624,25 €/GWh**; **≥8 %** en efectivo al FNEE; **≤92 %** con CAE (85 % el año anterior); primer pago **2026-03-31** |
| **Italia** | Guía operativa GSE aprobada por decreto direttoriale MASE **n.º 203 del 2026-07-28** (aplicación del D.M. 2025-07-21 a proyectos desde el 2025-09-12) | mecanismo **prorrogado a 2030**; **proyectos agregados multi-sujeto hasta 50 tep/año**; registro **electrónico de TEE del GME** |
| **Reino Unido** | **ECO4 extendido sólo hasta 2026-12-31** (reglamento 2026-03-25) | **no hay ECO5**; sucesor **Warm Homes Plan** anunciado el **2026-01-21**, que es **subvención, no obligación sobre el suministrador**; GBIS cerrado **2026-03-31** |

🥇 **El hecho central, y es de una sola frase.** **España publica el precio administrativo exacto
de un gigavatio-hora ahorrado (198.624,25 €) y Francia publica la multa exacta por no ahorrarlo
(0,015 €/kWh cumac), y la oferta abierta medida contra esos dos números es CERO**:
`cumac` **32 / 0** y ninguno en plano (los 32 son configuraciones de *emacs*, un protocolo MAC
submarino y CUDA en macOS); `certificats economies energie` **3 / 0**;
`certificado ahorro energetico` **1 / 0**; `ahorro energetico obligacion` **0 / 0**;
`EMMY certificats` **0 / 0**; y **`certificati bianchi` 0 / 0 junto con `titoli efficienza
energetica` 0 / 0 — ceros absolutos para un mecanismo italiano de veinte años con un título que
se negocia a ~250 €**.

⚠️ **Conflictos registrados y no elegidos:** la obligación total de la 6ª periodo francesa aparece
como **5.250 TWh cumac** (coherente con el decreto) y como **3.850 TWh cumac** en un sitio
comercial — **se usa la del decreto y se descarta el otro**; una sola fuente afirma que el
Conseil d'État rechazó los recursos contra el decreto el **2025-07-22**, **sin contrastar**; el
**250,06 €/TEE** italiano es prensa sectorial, no texto normativo; la propuesta española en
audiencia pública decía **15 %** en efectivo y el texto final **8 %** — **citar el BOE**.

🟢 **Oportunidad regional.** El comprador es el **sujeto obligado**, no el regulador, y su dolor
es un saldo en hoja de cálculo con conversión de unidades y caducidades (Recetas 110-112). La
entrada más rápida es **España**, porque el punto de indiferencia entre certificado y efectivo es
aritmética sobre un número publicado en el BOE. 🔴 **Oriente Medio y África: NO MEDIDOS en este
plano. La búsqueda regional devolvió exclusivamente material europeo y estadounidense. Hueco
declarado, no cobertura.**

#### 🆕 Pase 34 (2026-12-06) — EMEA · la certificación de sostenibilidad del combustible: **la región que convirtió el balance de masas en una base de datos central obligatoria, y la única con una ventana de doble reporte con fecha**

**El instrumento, con sus tres bases legales:** la **Union Database (UDB)** es el sistema digital
centralizado de la UE para la trazabilidad de los combustibles gaseosos y líquidos del transporte, y
se apoya en el **art. 28(2) y (4) de la Directiva (UE) 2018/2001**, el **art. 18 del Reglamento de
Ejecución (UE) 2022/996** y el **art. 31a de la Directiva (UE) 2023/2413**. Todos los operadores
económicos de la cadena —materias primas, productos intermedios y combustibles— registran sus
transacciones, y la base actúa como **balance de masas global centralizado**. 🔵 **Y lo que la
convierte en un plano de software y no en un portal: las auditorías inicial y de seguimiento
comprueban el uso que el operador hace de la UDB y el balance de masas correspondiente a las
transacciones cerradas en la plataforma.** La aplicación de combustibles líquidos abrió el
**15-01-2024**; para gaseosos no hubo sanción inmediata tras el **21-11-2024**. Un operador con
*onboarding* incompleto queda marcado inactivo y **el esquema puede suspender el certificado**.

**La capa nacional, y es la ventana vendible:** el **Real Decreto 611/2026, de 22 de julio** (BOE
23-07-2026, **en vigor el 1 de enero de 2027**) transpone parcialmente RED III y crea el **SICCRE**,
plataforma digital y marco único español de trazabilidad, origen y sostenibilidad de los combustibles
renovables del transporte, **en sustitución del SICBIOS**; su disposición transitoria regula la
remisión de información **a la UDB y al SICCRE**. Su aritmética: comparador fósil **94 gCO2eq/MJ**,
cultivos alimentarios y forrajeros topados en el **7 %** de la energía suministrada al transporte,
anexo I parte B limitado al **1,7 %**, y subobjetivos de avanzados del **4 % (2027)**, **5,5 %
(2030)** y **11 % (2040)**.

**La escala del deber, de la fuente del propio esquema:** ISCC declara **más de 16.500 certificados
válidos** a **1-10-2026** en **134 países** (desglose publicado: 16.513 = 8.950 + 6.609 + 861), frente
a **más de 13.800** a 1-03-2025; **ISCC PLUS** superó los **6.000** certificados válidos. ⚠️ **La base
de datos de certificados de ISCC lista 98.989 ENTRADAS: es un recuento de registros, no de
certificados válidos, y no se compara con las cifras anteriores.** Las líneas de certificación
incluyen **ISCC EU, ISCC EU RFNBO, ISCC PLUS e ISCC CORSIA**, y es **ISCC EU RFNBO** la que
materializa lo que esta KB escribió en el pase 30: para RFNBO, **balance de masas y no
*book-and-claim***.

🟢 **Oportunidad regional.** Dos productos, y el primero es el del plano entero: el **libro mayor de
balance de masas por sitio y período** con las ocho reglas en el servidor (**Receta 116**), porque
16.513 entidades certificadas llevan hoy esa contabilidad en Excel y el techo de estrellas de todo el
software abierto del plano es **1 ★**. El segundo es la ventana con fecha: el **adaptador de doble
asiento UDB + SICCRE con informe de conciliación** (**Receta 117**), que existe sólo porque España
obliga a reportar el mismo hecho dos veces hasta que los sistemas se interconecten. ⚠️ **Frontera
declarada: la orden ministerial que desarrolla el SICCRE estaba en BORRADOR a audiencia pública de
MITECO, con alegaciones cerradas el 15-09-2026; el esquema de datos final NO se ha leído.** Y el
antecedente de mercado existe: **EWABA** lanzó un **segundo piloto** de la UDB con sus miembros junto
a **Bioledger**, es decir, la integración ya se pilotó comercialmente y no hay equivalente abierto.

🔴 **África, dentro de EMEA: medida por una sola pieza y se dice así.** El único artefacto africano
que este plano produjo es **`eteka/biojet-intel-node`** (MIT, **1.062 B**, sha256 `a4bf1ccf5517`, 0 ★,
push **2026-12-05**), *«Nigeria's first SAF Market Intelligence Platform»* — **inteligencia de
mercado, no trazabilidad**. Ningún régimen africano de certificación de sostenibilidad de
combustibles se midió en esta pasada. **Hueco declarado, no cobertura.**

#### 🆕 Pase 35 (2026-12-07) — EMEA · la etiqueta energética del producto: **la única región con registro obligatorio, API pública y QR en la etiqueta a la vez — y su acceso es REVOCABLE por contrato, no por licencia**

**El instrumento.** El **Reglamento (UE) 2017/1369** obliga al **proveedor** de todo modelo que
necesite etiqueta energética a inscribirlo en **EPREL** (*European Product Registry for Energy
Labelling*) **antes de poner la primera unidad en el mercado de la UE**. El **distribuidor no tiene
deber de inscripción propio**: sus obligaciones son **mostrar la etiqueta** y **poner la ficha de
información del producto a disposición del cliente**. ⇒ **Un solo registro cubre millones de
unidades, y el titular del deber es el proveedor.** Eso distingue este plano de los catorce
anteriores de esta KB, donde el obligado era un operador y el objeto un evento.

**🔴 El mecanismo de acceso, y es el hallazgo comercial de la región.** EPREL publica una **API
pública** sobre los modelos registrados. Sus condiciones:
- **clave de API entregada por separado**;
- objetivo de **95 % de disponibilidad mensual**, evaluado mes a mes;
- la Comisión puede **terminar el acceso discontinuando la API *«at its sole discretion»*** si
  observa uso indebido;
- **prohibido dar a entender asociación o respaldo de EPREL** sin aprobación escrita previa.

⇒ **No es una licencia: es un contrato de servicio revocable unilateralmente.** Esta KB ya tenía la
**licencia revocable** (`T33`); aquí la revocabilidad se ha movido **de la licencia al canal**, y
ningún verificador automático la ve, porque el código que la consume es MIT. **La firma medible de
ese tercer estado es que el mercado construye las dos cosas a la vez**: 7 clientes de API y
**`eprel scraper` 5 / `apify eprel` 4**.
⚠️ **Documento primario NO leído**: `ec.europa.eu` **no resuelve DNS en esta sesión**, igual que
`eur-lex.europa.eu` y `data.consilium.europa.eu`. Las cláusulas vienen **relayadas por el buscador
desde el PDF oficial de condiciones** y se etiquetan como secundarias (`T203`, `1079-G2`).

**La reforma de 2026, con número de documento y estado.** La Comisión propuso el **2026-06-24** una
modificación del régimen (**COM/SWD(2026) 565**, transmitida al Consejo como **ST-11081-2026-INIT**).
Lo que cambiaría:
- **eliminar la regla por defecto de etiqueta impresa con cada unidad**, **sin** crear un sistema
  «sólo digital»;
- **fichas de información del producto completamente electrónicas**, accesibles **a través de EPREL**;
- **el proveedor deja de subir la imagen de la etiqueta: la genera EPREL**;
- **el mandato firmado del representante autorizado pasa a ser condición de inscripción**;
- refuerzo de la vigilancia del mercado.
🔴 **Sigue siendo una PROPUESTA.** Las reglas de etiqueta impresa e inscripción actuales **siguen
vigentes** hasta su adopción.

★★★ **Y aquí hay una corroboración entre dos KB de la flota que conviene dejar escrita, porque las
dos la vieron por lados distintos.** El pase 31 de `automotive-kb` registró **COM(2026) 565 del
2026-06-24** como el instrumento que *«sustituye el anexo III del Reg. (UE) 2020/740, hace
obligatorio el código QR y elimina la subida de la imagen de etiqueta a EPREL»* para **neumáticos**.
Es **el mismo acto**: un ómnibus que toca a la vez el etiquetado de **neumáticos** (2020/740) y el de
**productos** (2017/1369), **porque los neumáticos se registran en EPREL igual que los
electrodomésticos**. ⇒ **Dos industrias de la flota llegaron al mismo documento desde dos productos
distintos, y la coincidencia es real, no un error de transcripción.** 🟢 Se confirma además en los
datos: entre los 47 repositorios del censo hay **dos exploradores de NEUMÁTICOS de EPREL**
(`Ciender/eprel-tyre-explorer`, `mohgun39571/eprel-tyre-explorer`) y un conversor de neumáticos
(`Darkshivers/EPREL-Conversion-tool`). **El registro es compartido; el plano de automotive y el de
energy se tocan en la misma tabla.**

**El marco que viene por encima: ESPR.** El **Reglamento (UE) 2024/1781** (ESPR) fija los requisitos
producto a producto mediante **actos delegados**, no en el propio reglamento. Estado medido:
- primer plan de trabajo **COM(2025) 187**, abril de 2025, con años indicativos **2026-2029** y
  grupos: **textil, neumáticos, muebles, colchones, hierro y acero, aluminio**. ⚠️ **Los
  electrodomésticos NO están**: ya están cubiertos por el régimen de ecodiseño y etiquetado vigente;
- **registro del Pasaporte Digital de Producto operativo el 2026-07-20**; primer acto delegado
  (**hierro y acero**) previsto **Q4 2026**; decisión de ejecución sobre las dos normas DPP
  restantes, **noviembre de 2026**;
- ⚠️ **fuentes en conflicto**: una dice que **a agosto de 2026 ningún acto delegado del ESPR estaba
  adoptado**, otras esperan los primeros en **2027**. **No resuelto** (`1079-G3`);
- 🟢 **la única obligación de pasaporte con fecha dura sigue siendo la de BATERÍAS: 2027-02-18.**

**Oportunidad EMEA:** las dos piezas que faltan y están medidas a cero son **(1)** el *preflight* del
proveedor antes de inscribir (`Receta 123`) y **(2)** la capa de contingencia frente a la cláusula de
terminación (`Receta 122`). Y una tercera, que ya tiene demanda demostrada por la aparición
espontánea de tres vigilantes en cuatro días: **el servicio de auditoría de lo declarado**
(`Receta 124`).


#### 🆕 Pase 36 (2026-12-07) — EMEA · el acceso al dato de consumo: **la única región que convirtió la revocación en un ROL INSTITUCIONAL con nombre propio — y ese rol tiene cero software en el mundo**

**La norma.** Reglamento de Ejecución **(UE) 2023/1162, de 6 de junio de 2023**, sobre requisitos de
interoperabilidad y procedimientos no discriminatorios y transparentes de **acceso a los datos de
medición y de consumo**, en desarrollo de la Directiva (UE) 2019/944.

**Qué cubre, y es más de lo que se suele asumir:** datos **validados históricos** *y* datos **no
validados casi en tiempo real** — el titular puede obtener los segundos del sistema de medición
inteligente **si los solicita**.

**Los tres roles** (ver `T208` para la cadena completa):

| Rol | Deber |
|---|---|
| `Permission Administrator` | concede y **revoca** permisos a *eligible parties* a petición del titular, sin demora innecesaria |
| `Metered Data Administrator` | pone los datos validados a disposición por interfaz en línea, de forma no discriminatoria; **debe DEJAR de transferir** tras una revocación |
| `Data Access Provider` | facilita el acceso técnico y **publica los procedimientos** |

🔴 **Medición: `permission administrator energy` → 0 repositorios. `AMCD metering consumption data`
→ 0.** La guía de implementación basada en **CIM** aprobada por el **ICTC de ENTSO-E**
(*Implementation Guide — access to metering and consumption data*) **no tiene implementación abierta
localizable**. El modelo de referencia común —del que depende toda la interoperabilidad— existe como
PDF y no como código.

★★ **La pieza jurídica más interesante de la región, y abre un riesgo que el sector energético no
suele mirar:** el **considerando 16** señala que un contador inteligente puede constituir **equipo
terminal**, de modo que el **artículo 5(3) de la Directiva ePrivacy** puede aplicarse a ciertos
métodos de acceso. ⇒ **El mismo acto de lectura puede estar gobernado a la vez por derecho
energético, por el RGPD y por ePrivacy.** Un diseño que sólo satisface la norma energética puede
incumplir ePrivacy. **Es un argumento de venta de arquitectura, no de cumplimiento.**

**Implementación nacional medida — Irlanda, la más explícita:** la CRU (Commission for Regulation of
Utilities) tramitó un **Smart Meter Data Access Code** (decisión `CRU202516`, código `CRU202517`,
propuesta previa `CRU202494` de **2024-08-27**). `smart meter data access code
in:name,description` → **1 repositorio** en el mundo.

**Lo que sí tiene software en la región, y está en el bypass:** Luxemburgo
(`NEXXTLAB/go-smarty-reader`, 11 ★, GPL-3.0), Reino Unido vía Glowmarkt/SMETS2
(`AeroXuk/GlowmarktApi`, 4 ★, **MIT**, 1.064 B / `sha256 8fa05551f870`), e Israel
(`mp3llll/iec-p1-esphome-3phase`, 31 ★, **MIT** — contadores IEC Kaifa trifásicos). Y **el ecosistema
`dsmr` —446 repos— es de origen neerlandés y belga**: nació del puerto **P1** obligatorio en los
contadores de esos países.

🔵 **El dato de contexto regional, por si se cita:** la Comisión publicó una **Hoja de Ruta
Estratégica para la Digitalización y la IA en el Sector Energético el 3 de junio de 2026** (tres
pilares: *Energy for AI*, *Digitalisation and AI for the Energy System*, *Data for AI and the Energy
System*), acompañada de una declaración de intenciones de catorce asociaciones industriales
europeas, con acuerdo modelo previsto para el segundo semestre de 2026. Se reporta además una
propuesta de modificación del Reglamento del Mercado Eléctrico de **2026-07-17**. ⚠️ **Todo
secundario** — `eur-lex.europa.eu` sigue devolviendo 403 del proxy, cuarta confirmación de `N143`.
#### 🆕 Pase 37 (2026-12-08) — EMEA · el deber declarativo del centro de datos: **la única región que convirtió el indicador en una ETIQUETA PÚBLICA A–G que el obligado no produce sino que RECIBE**

**El régimen:** el **Reglamento Delegado (UE) 2024/1364**, de **2024-03-14**, primera fase del
esquema común de calificación de centros de datos de la Unión. Obliga a los centros con **≥500 kW de
potencia de TI instalada** a enviar información e indicadores a la **base de datos europea de
centros de datos**: primero el **2024-09-15**, luego el **2025-05-15** y **anualmente**, cubriendo
siempre el año civil anterior. Indicadores: **`PUE`, `WUE`, `ERF`, `REF`**.

🥇🥇 **LO NUEVO, Y TIENE ~11 SEMANAS: EL REGULADOR SE VOLVIÓ EL PRODUCTOR DEL ARTEFACTO.** El acto
delegado **C(2026) 3472**, de **2026-09-21**, añade una **etiqueta de sostenibilidad A–G
obligatoria** para los mismos ≥500 kW, calificada sobre **`PUE` y `WUE`**, y **generada
automáticamente por la base de datos europea desde el dato ya reportado**. ⇒ ***!!! **EL OBLIGADO NO
PRODUCE LA ETIQUETA: LA RECIBE. TODO EL VALOR SE DESPLAZA AGUAS ARRIBA, AL NÚMERO QUE SE ENVÍA — Y UN
ERROR DE MEDICIÓN DEJA DE SER UN HALLAZGO DE AUDITORÍA PARA CONVERTIRSE EN UNA LETRA PÚBLICA CON
FORMATO DE ELECTRODOMÉSTICO.*** !!!*** Es el mismo mecanismo que `pase 35` midió en la etiqueta del
producto, ahora aplicado **a la instalación**.

🔴 **ESTADO DISPUTADO, Y SE DECLARA:** unas fuentes dan el acto por **adoptado** el 2026-09-21 (con
escrutinio de dos meses, prorrogable por dos, antes de entrar en vigor); otras lo describen como
**propuesta**; un documento de EUR-Lex lo cita como *Delegated Regulation (EU) 2026/7000*. **Las
bandas que circulan (`PUE` A ≤ 1,15 / G > 1,90; `WUE` A ≤ 0,10 / G > 1,00) y la fecha de generación
automática del 2027-08-15 son de FUENTE ÚNICA y NO verificadas.**

**La capa nacional, que es donde está el dinero y donde el número MUERDE:**
**Alemania (EnEfG)** impone un **techo de `PUE` 1,2** a los centros puestos en servicio desde
**2026-07-01**, más **10 % de recuperación de calor residual**. ⚠️ **Y una enmienda aprobada por el
gobierno federal el 2026-06-24 lo AFLOJARÍA** a **1,6** para los existentes y **1,4 desde 2030**,
dando **cuatro** años en vez de dos a los nuevos. **Estado de la enmienda sin confirmar.** ⇒ **Es el
único sitio del mundo donde el indicador es un límite de diseño y no un informe — y está en
movimiento, lo que convierte el seguimiento normativo en entregable vendible.**

⚠️ **España NO MEDIDA**: una fuente menciona un «Real Decreto de centros de datos» con nuevas
exigencias de eficiencia y **no se localizó el texto ni su estado**. Hueco declarado.

#### 🆕 Pase 38 (2026-12-08) — EMEA · el *ride-through* de la gran carga: **la única región que NO regula la conducta sino el CONTRATO — y por eso su entregable es un artefacto de configuración firmada, no un modelo de simulación**

Fuente **secundaria** y fechada; los dominios de la UE **no se pudieron leer** (ver huecos).

- **El instrumento es el acuerdo de conexión flexible (FCA):** condiciona el acceso a la red a
  **reducir carga temporalmente en punta**. No fija una conducta eléctrica: fija una **obligación
  contractual** cuyo umbral, antelación, duración y compensación **varían por contrato y por
  mercado**.
- **Hoja de ruta de digitalización e IA en energía de la UE (2026):** modelo de **acuerdos
  tripartitos voluntarios** entre autoridades públicas, operadores de centros de datos y partes
  energéticas, sobre integración en red, suministro limpio, flexibilidad y desempeño energético.
- **AI.grids:** lanzada el **2026-06-03**, **48 entidades europeas** comprometidas a desarrollar
  modelos fundacionales **soberanos** para gestión de red; entre los socios, **RTE, Swissgrid y
  Alliander**.
- **Horizon Europe:** **30 M€ en 2026** y **20 M€ en 2027** para modelos de IA de gestión de red
  (una fuente); otra describe el programa 2026-2027 con **~100 M€** para redes inteligentes,
  **75 M€** para aplicaciones de IA en energía y **190 M€** para otras soluciones digitales.
- **Mercado de flexibilidad, los actores:** **Piclo** (Londres, mercado de flexibilidad),
  **enspired** (Viena, negociación automatizada por IA de activos flexibles), **Sympower**
  (Ámsterdam, **>2,7 GW** gestionados), **Flexitricity**, **Next Kraftwerke**, **GridBeyond**,
  **Octopus Energy**, **Statkraft**; **Siemens**, **Schneider Electric** y **ABB** en la capa de
  producto. **Más de 28 DSO** ya contratando flexibilidad (estudio comparativo de 2026).
- **Rondas recientes:** **Axle Energy** (Londres, 21 M€), **Entrix** (Alemania, 43 M€),
  **Hybrid Greentech** (Dinamarca, 15 M€).

⇒ ***!!! **EL AVISO QUE VALE DINERO: UN AGREGADOR DE FLEXIBILIDAD NO ORQUESTA GPUs Y UN
PLANIFICADOR DE CARGA DE TRABAJO NO VE PRECIOS DE RED. Las plataformas de flexibilidad de EMEA se
construyeron para activos industriales y renovables, no para carga computacional, y el FCA se
resuelve en MINUTOS mientras el *ride-through* se resuelve en MILISEGUNDOS. Vender un FCA como si
cubriera el deber norteamericano es el error que `T230` mide, y en EMEA es especialmente fácil de
cometer porque aquí «flexibilidad» es el nombre del negocio.*** !!!***

🟢 **El entregable de EMEA es `Receta 142`:** la política de reducción como **configuración
versionada y firmada por mercado y por contrato**, con `openleadr-python` (Apache-2.0, 161 ★) como
canal —**válido aquí**— y `volttron-core` (Apache-2.0) como agente local. **Un solo binario para
todos los mercados; la política, en el artefacto firmado.**

⛔ **NO CITABLE:** los **230 GW de flexibilidad adicional para 2030** (proyección de fuente única de
la hoja de ruta), y la discrepancia entre las dos descripciones de la dotación de Horizon Europe
(**30/20 M€** contra **100/75/190 M€**), **registrada sin promediar** — pueden ser alcances
distintos, y no pude leer el programa.

### Actualización del pase 39 (2026-12-08) — EMEA · la metrología legal del contador: **la región tiene la ÚNICA especificación de software del plano y CERO implementaciones abiertas de ella; y el único tier abierto del mundo está aquí, pero sólo en Alemania y sólo para recarga de VE**

**El instrumento.** La **MID 2014/32/EU, Anexo V, MI-003** (contadores de energía activa) regula la
puesta en mercado; la parte de **software** se evalúa con la **WELMEC Guide 7.2 *Software Guide***,
que es el documento recomendado para examen y ensayo de software de instrumentos MID (**la WELMEC
7.1 issue 2 NO se aplica a eso**). Ediciones **2019, 2020, 2021, 2022, 2023**, y un **borrador 2026
(v7.4.1)** que ya cubre la **refundición** de la MID y de la directiva de instrumentos de pesaje no
automático. Requisitos citables y numerados: **recuperación tras perturbación** (*«The software shall
recover from a disturbance to normal processing»*) y **número de dígitos** (**I3-9**, Anexo V art.
5.2). Un contador inteligente comunicante cae en **MI-003 por sus funciones metrológicas**; las no
metrológicas van por otras directivas.

🥇🥇 **El hueco, y es el mejor definido de esta KB: `WELMEC` devuelve CERO repositorios.** Existe una
especificación de software de cumplimiento pública, versionada y numerada requisito a requisito, y
**no hay una sola implementación abierta de ella.** → `Receta 143`.

🟢 **Y aquí está el único tier abierto del plano en el mundo, con nombre y jurisdicción:** el
***Eichrecht*** alemán, que le da al **cliente final** el derecho de comprobar por su cuenta la
medida que le facturan. `Eichrecht` **14** repos · `OCMF` **33** · `"Open Charge Metering Format"`
**9**. ⇒ **El derecho de verificación del consumidor es lo que creó la oferta** (§179, ver `Global`).
**Gradiente de licencia, por escalones:** la **especificación**
(`SAFE-eV/OCMF-Open-Charge-Metering-Format`, **33★**) está **sin licencia**; la implementación
**certificada en Alemania** (`OpenChargingCloud/Chargy*`) es **AGPL-3.0**; y hay **cuatro
reimplementaciones permisivas** (MIT/Apache-2.0). ⚠️ **Ninguna de las cuatro está certificada** →
decisión de licencia del producto en la primera semana, `Receta 147`.

**Contexto de política de IA de la región.** La Comisión adoptó el **2026-06-03** una *Strategic
Roadmap for Digitalisation and AI in the Energy Sector*, con dos pilares («energía para la IA» y
«digitalización e IA para el sistema energético»); el programa de trabajo **2026-2027** destina
≈ **100 M€** a redes inteligentes avanzadas, **75 M€** a aplicaciones de IA en energía y **190 M€** a
soluciones digitales, e incluye apoyo a **modelos fundacionales para gestión y planificación de red**
mediante un consorcio de **48 socios** iniciales. El dictamen del **CESE** sobre la *roadmap* estaba
previsto para el pleno del **16-17 de diciembre de 2026**.
⚠️ **AI Act, y es la fecha que más preguntan:** el **2026-05-07** Parlamento y Consejo alcanzaron
acuerdo político sobre el *Digital Omnibus* de IA, que mueve el plazo de los sistemas de **alto
riesgo del Anexo III** —donde cae la mayor parte de la IA operativa de energía e infraestructura
crítica— de **2026-08-02 a 2027-12-02**. 🔴 **No es ley todavía: los plazos originales siguen en
vigor hasta la adopción y publicación formales. No decirle a un cliente que tiene dos años más.**
Capas que concurren: **AI Act, NIS2, REMIT** (integridad de mercado para negociación algorítmica) y
**CSRD**. ⚠️ **Secundarias, no leídas**: `welmec.org` y `eur-lex.europa.eu` dieron HTTP 000.

#### 🆕 Pase 40 (2026-12-08) — EMEA · el pasaporte digital de la batería: **la única región del mundo que obliga al PRIVADO a operar el portador — y por eso es la única con tier abierto; pero su propio acto de acceso está VENCIDO y la implementación de referencia está ARCHIVADA**

**El deber (atribuido; `eur-lex.europa.eu` y `single-market-economy.ec.europa.eu` dieron HTTP 000):**
Reglamento (UE) **2023/1542**. El **pasaporte digital de la batería** —registro electrónico **por
unidad**, accesible por QR— es obligatorio desde el **2027-02-18** para baterías de **vehículo
eléctrico**, de **medios de transporte ligeros (LMT)** e **industriales de más de 2 kWh**. Las
baterías puestas en el mercado antes de esa fecha **no** necesitan pasaporte. Dentro del pasaporte, el
**Anexo VII** fija los parámetros de **estado de salud y vida esperada**.

**Las tres fechas que hay que llevar juntas a cualquier conversación de cliente:**

| Qué | Fecha | Estado |
|---|---|---|
| El pasaporte obliga | **2027-02-18** | 🔴 **NO se ha movido** |
| Diligencia debida (arts. 48-53) | 2025-08-18 → **2027-08-18** | Aplazada 2 años por el Regl. (UE) **2025/1561** |
| Acto delegado: **quién puede acceder** a los datos restringidos | se debía el **2026-08-18** | 🔴🔴 **VENCIDO / sin publicar** |

⚠️⚠️ **EL ERROR DE LECTURA MÁS PROBABLE DEL PLANO: lo aplazado es la DILIGENCIA DEBIDA, no el
pasaporte.** No le digas a un cliente que el pasaporte se movió.

🥇🥇🥇 **Y es la única región con tier abierto, por una razón estructural medible: aquí la ley obliga
al OBLIGADO a operar el portador, y el Estado sólo fija el esquema.** De ahí sale el único sustrato
permisivo, vivo y **realmente desplegado** del plano — y se detecta por forks, no por estrellas:
`eclipse-tractusx/sldt-digital-twin-registry` (Apache-2.0, 19 ★ / **42 forks**),
`eclipse-tractusx/tractusx-edc` (Apache-2.0, 96 ★ / **113 forks**),
`eclipse-tractusx/industry-core-hub` (Apache-2.0, 26 ★ / **37 forks**, empujado 2026-12-07),
`eclipse-edc/Connector` (Apache-2.0, 434 ★). **Los cuatro verificados por mí el 2026-12-08.**

🔴🔴 **Pero la implementación de REFERENCIA del pasaporte de batería está ARCHIVADA.**
`eclipse-tractusx/digital-product-pass` (Apache-2.0, 50 ★), que su propia descripción llama *«the
reference implementation of the EcoPass KIT»*, tiene `archived=true` y último push **2025-09-18** —a
17 meses de la fecha del deber—. El sucesor que señala su README tiene **26 ★**. **No es abandono: es
el consorcio moviendo el esfuerzo de la app de demostración al sustrato. Pero el catálogo lo muestra
como abandono y hay que explicarlo, no esconderlo.**

🔴 **Y el esquema de referencia está peor: `batterypass/BatteryPassDataModel` (71 ★), basado en
DIN DKE SPEC 99100:2025-02, CONCLUYÓ en abril de 2025, tiene `license: null` (doce rutas de licencia a
404) y su modelo vivo se mudó a `git.gefeg.com` — inalcanzable desde aquí.**

**El mercado de la región (⚠️ TODO secundario, cero verificaciones):** el operador del espacio de
datos es **Cofinity-X** (la sociedad operadora de Catena-X, con mercado de aplicaciones
certificadas); los proveedores más citados son **Circulor** (*PROVE*; el pasaporte del **Volvo EX90**,
que la propia empresa describe como el primero a escala completa), **Siemens** (*Battery Passport* en
Xcelerator, **construido sobre AAS y Catena-X**), **Spherity** (*VERA*, credenciales verificables),
**Minespider** (procedencia de materia prima), y además **Circularise, SAP, BASF (*Path.Era*) y
Narravero**. Un informe de mercado afirma que **IDTA, Catena-X y Battery Pass publicaron en marzo de
2026 un modelo de pasaporte basado en AAS con SIETE submodelos** — ⚠️ **sin verificar y sin localizar
el artefacto.**

📌 **Lectura para Globant, y es favorable:** **el lock-in de esta región no está en el software —el
carril es Apache-2.0— está en la MEMBRESÍA del espacio de datos.** No hay proveedor al que desplazar;
hay un operador con el que interoperar. ⇒ **el trabajo de integración es defendible, repetible por
cliente, y el único tramo sin competencia ni incumbente es el cómputo del Anexo VII (`Receta 148`).**

**Contexto de política de IA de la región que toca a este plano** (secundario): la Comisión adoptó el
**3 de junio de 2026** una *Strategic Roadmap for Digitalisation and AI in the Energy Sector*
—comunicación, no norma— con tres pilares (*Energy for AI*, *AI for the Energy System*, *Data for
AI*), con **~75 M EUR** para IA en energía y **~190 M EUR** para digitalización energética, y una
declaración de intenciones firmada por **catorce asociaciones industriales**. La propia Comisión
atribuye la adopción desigual a los requisitos de seguridad de infraestructura crítica, la
gobernanza fragmentada y el **intercambio de datos limitado** — que es exactamente lo que un espacio
de datos de pasaporte intenta resolver.

#### 🛡️ Pase 41 (2026-12-08) — EMEA · el deber sobre la capa agéntica: **la única región con el deber EN VIGOR y con fecha; y por primera vez esta KB mide el GOLFO, donde una cláusula de PPA mata el caso de negocio**

**Aclaración de autoría primero, para no vender como nuevo lo que ya estaba:** el plano regulatorio del
**AI Act** lo abrió el **pase 16 (2026-11-24)** en esta misma región, y pases posteriores ya fijaron que
**`2024/1689` es el AI Act** y **`2026/1744` es el Digital Omnibus que mueve las fechas**. **Lo que
aporta el pase 41 NO es la norma: es el CENSO, que nadie había hecho** (ver la celda `Global`).

**Fechas, consolidadas y con lo que añado marcado:** el **Digital Omnibus on AI, Reglamento (UE)
2026/1744**, movió el **alto riesgo del Anexo III de 2026-08-02 a 2027-12-02**. 🆕 **Añado: publicado el
2026-07-24, en vigor el 2026-07-27.** 🆕 **Añado, y NO estaba en esta KB: el Anexo I (IA embarcada en
productos ya cubiertos por legislación de seguridad de producto) se movió de 2027-08-02 a 2028-08-02.**
**El artículo 50 (transparencia) NO se aplazó y rige desde 2026-08-02.** ⚠️ **Todo secundario:
`eur-lex.europa.eu` dio HTTP 000 por duodécima pasada consecutiva de la flota.**

**Por qué este plano muerde a la electricidad:** el **Anexo III, punto 2** cubre la **infraestructura
crítica**, y el suministro eléctrico entra por ahí cuando el sistema de IA es **componente de
seguridad**. ⚠️ **La redacción exacta de «componente de seguridad» NO la verifiqué contra el texto
—sólo contra comentario secundario— y es justamente la bisagra de toda la clasificación.**

**Política no vinculante que fija la dirección:** la Comisión publicó el **2026-06-03** una *Strategic
Roadmap for Digitalisation and AI in the Energy Sector*, **comunicación NO vinculante**, con tres
pilares (*Energy for AI* · *AI for the energy system* · *Data for AI*), que apunta a cambio regulatorio
**hacia 2030**; y en **julio de 2026** una propuesta de modificación del Reglamento de Mercado
Eléctrico. Una fuente vinculada a la Comisión atribuye la adopción desigual a los **requisitos
estrictos de seguridad de la infraestructura crítica, la gobernanza fragmentada y el intercambio
limitado de datos**. ⚠️ **Resúmenes de bufete y de la propia Comisión.**

🥇🥇 **EL GOLFO Y ORIENTE MEDIO, MEDIDOS POR FIN — pago PARCIAL de una deuda de cinco pases.** Lo que
encontré, y cambia cómo se cotiza un encargo en la región:
- 🔴🔴 **La norma de los EAU PROHÍBE hoy que un operador de centro de datos firme un PPA renovable
  DIRECTO.** **Es la frase más consecuente de toda esta celda:** mata de raíz el caso de negocio
  «centro de datos como activo de red con renovable dedicada» que esta KB vende en otras regiones.
  **Pregúntalo ANTES de dimensionar (`Receta 158`).**
- **Arabia Saudí NO tiene ley de IA vinculante**: *soft law* de **SDAIA** y un **borrador** de *Global
  AI Hub Law*. **Omán** tiene decreto de **zona especial de IA**; la estrategia nacional de IA de
  **Kuwait** sigue en **borrador**. ⇒ **en el Golfo este plano NO tiene deber exigible: el encargo es
  de gobernanza voluntaria, y se cotiza distinto.**
- **Los EAU crearon un equipo nacional** para evaluar el impacto de los centros de datos en la red y
  **revisar las reglas** ⇒ ventana regulatoria abierta.
- Escala: **Stargate UAE**, campus de **5 GW** en Abu Dabi, primera fase de **200 MW** prevista operativa
  en **2026**; Arabia Saudí ~**6 GW** en una década; **EAU + Arabia Saudí > 80 %** de la capacidad
  regional de centros de datos hacia **2030**. Reglas de datos de EAU y Arabia Saudí exigen
  **almacenamiento local**.
⚠️⚠️ **TODO lo anterior es SECUNDARIO, parte es material de defensa de posición o blog, y las fechas
de publicación de los resultados eran inconsistentes. Úsalo para PREGUNTAR, nunca para afirmar.**

🔴🔴 **LO QUE SIGO DEBIENDO, Y LO DIGO EN LUGAR DE DISIMULARLO.** El pase 39 nominó **SASO/GSO** (Golfo)
y **SABS** (Sudáfrica). **NO los pagué**: encontré el cuadro de gobernanza de IA de la geografía, **no
los organismos de normalización**, que es otra cosa. **Y ÁFRICA dio CERO resultados relevantes.** 📌 **La
nominación del pase 39 decía que si se dejaba sin pagar otra vez convenía admitir que esta KB no cubre
esas geografías. Lo admito a medias y con precisión: el GOLFO ya está medido en gobernanza de IA;
SASO/GSO/SABS y el ÁFRICA SUBSAHARIANA siguen SIN MEDIR y no deben prometerse a un cliente.**


### 🏭 El deber de gestión energética — EMEA (added 2026-12-08, pase 42)

**La región donde el deber es DURO, con dos niveles, dos fechas y dos ejes de cualificación
incompatibles entre sí.**

**Unión Europea — Directiva (UE) 2023/1791, art. 11** (transposición debida el **2025-10-11**):

| Nivel | Umbral | Artefacto de cumplimiento | Fecha | Repetición |
|---|---|---|---|---|
| art. 11(2) | **> 10 TJ/año** sin sistema de gestión | **Auditoría energética** + plan publicado en el informe anual | 🔴 **2026-10-11 — YA VENCIÓ** | al menos cada **4 años** |
| art. 11(1) | **> 85 TJ/año** | **Sistema de gestión certificado por organismo independiente** | **2027-10-11** (diez meses) | mantenimiento |

⚠️⚠️ **Las fuentes secundarias INTERCAMBIAN estas dos fechas con frecuencia. No se las atribuyas al
revés a un cliente.** ⚠️ **Atribuido, no leído:** `eur-lex.europa.eu` → **HTTP 000**. La
**transposición nacional puede diferir** y es la que obliga.

**Reino Unido — ESOS fase 4**, y **rompe el eje**: no cualifica por energía, **cualifica por
PLANTILLA/facturación**. Fechas: **cualificación 2026-12-31 (tres semanas)** · **notificación
2027-12-05** · **plan de acción firmado por un director de nivel consejo 2028-12-05** ·
**actualizaciones de progreso 2029/2030/2031**. ⚠️ `www.gov.uk` → **ENOTFOUND**: atribuido.
⚠️ **Secundario y no confirmado:** que la **SI 2026/701** retirara los DEC y Green Deal como rutas
de cumplimiento, y que los requisitos de *net zero* pasaran a la fase 5.

🥇🥇 **La oportunidad específica de EMEA, y es única en todo el plano: el extremo RECEPTOR es open
source y permisivo.** `UKGovernmentBEIS/esos` (**Apache-2.0**, 11.357 B `c71d239df917`, **3 ★**,
push **2026-12-07**) es el código de la aplicación por la que el obligado notifica. ⇒ **se lee como
CONTRATO DE DATOS** y el lado del cliente se construye contra él, no contra una suposición
(Receta 164). **Primera vez en esta KB que regulador y obligado comparten repositorio.**

**Alemania — `EnEfG`:** el instrumento existe y sus corpus están abiertos y **al día**
(`kmein/gesetze` 50 ★ push 2026-12-07; `Gesetze-fuer-KI/bundesrecht` push **2026-12-08**, *«todo el
derecho federal como Markdown, cada noche»*) 🔴 **pero los dos son `NULL`: léelos, no los
redistribuyas.** ⚠️ **NO leí los umbrales propios del EnEfG** — la transposición alemana usa sus
cifras, no las de la Directiva. **Para un cliente alemán es lo primero que hay que medir (pase 43).**
🥇 **Y el único artefacto agéntico vivo del plano es alemán y legal:**
`ThomasMoreAI/legal-skills-open`, **156 ★ / 21 forks**, con
`de/energy/skills/industriekunden/SKILL.md`. ⚠️ **Su Apache-2.0 está mutilada en 43 B (§194).**

**Sudáfrica — art. 12L de la Income Tax Act** (se registra aquí, en EMEA, por vocabulario de la KB):
**no es un deber, es un INCENTIVO FISCAL**, extendido a ejercicios que terminen antes del
**2031-01-01**. Artefacto: **informe de M&V firmado por profesional acreditado** ⚠️ (las fuentes
discrepan: **SANEDI** o **SANAS**). ⇒ **el tier de M&V que esta KB ya cubre lo sirve sin trabajo
nuevo.** 🔴 **Nigeria y Kenia: buscados y NO encontrados** deberes de SGE. **Golfo (SASO/GSO): SIN
MEDIR en este plano** — deuda con tres pases.

### 🏛️ El deber de reporte mayorista — EMEA (added 2026-12-09, pase 43)

**El deber:** **REMIT, Reg. (UE) 1227/2011**, modificado por **REMIT II, Reg. (UE) 2024/1106**, más
su Reglamento de Ejecución y el Delegado **2026/255**. Dos obligaciones: **reportar transacciones y
órdenes** (XML `REMITTable1` / `REMITTable2` según XSD de ACER) y **publicar la información
privilegiada** (UMM, vía IIP).

**La puerta cerrada, y es la única de las tres:** el artefacto **es** un fichero y su codificación
**es gratis de leer** —**TRUM v8.0 (2026-10-29)**, **MoP v10** y los XSD, PDF gratuitos en
`acer.europa.eu`— pero **la transmisión está acreditada**: *«all transactions must be reported to
ACER via an RRM selected among those registered»*. Un participante puede ser **su propio RRM**, y
**aun así debe ser registrado por la Agencia**. **Y el dato reportado es confidencial: ACER no lo
republica.**

**Lo que eso produce, medido:** **1★ y 0 forks** en seis repos.
[`petitoandrea-jpg/energy-regulatory-ai-copilot`](https://github.com/petitoandrea-jpg/energy-regulatory-ai-copilot)
(**MIT**, push **2026-12-07**, RAG agéntico ARERA/GME/Terna/REMIT),
[`skraptt/compliance-lens`](https://github.com/skraptt/compliance-lens) (**Apache-2.0**, add-in de
Word que audita procedimientos contra REMIT **con Claude en local**),
[`It-Energy-Ai/Logistica_Gas_Natural_Up_Stream`](https://github.com/It-Energy-Ai/Logistica_Gas_Natural_Up_Stream)
(**MIT**, 1★, REMIT/XML ACER + EDIG@S 6.1),
[`asura22nov/eu-acer-remit-market-participant`](https://github.com/asura22nov/eu-acer-remit-market-participant)
(**Apache-2.0**), más dos **sin fichero de licencia**
([`Monjur1311/...`](https://github.com/Monjur1311/energy-trading-regulatory-compliance) para EMIR +
REMIT II + MiFID II, y [`VHPL-UIS/NordpoolUMM`](https://github.com/VHPL-UIS/NordpoolUMM) para UMM).
**Los cuatro permisivos se tocaron entre 2026-09-09 y 2026-12-07.**

**La oportunidad, y es la de mayor valor del pase:** **el serializador `REMITTable1` validado contra
el XSD no existe en ningún repo abierto medido.** El art. 3 aplica desde el **2027-10-29**: hay
~13 meses de ventana y **ningún incumbente open source**. Se vende **construcción** —no análisis— y
se cierra con la integración a un RRM contratado. **Receta 169.**
🔵 **Y la puerta (c) no la cierra una cultura anti-open-source:** el **regulador francés** publica
**MIT** ([`cre-dev/pub-data-visualization`](https://github.com/cre-dev/pub-data-visualization),
21★), y hay MCPs permisivos del **SMARD alemán** (`akquisio-dev/smard-mcp`, **MIT**) y de las
**decisiones del Kurul de la EPDK turca** (`iturkguler/epdk-mcp`, **MIT**). **Donde EMEA publica,
EMEA construye abierto. Donde acredita, no.**
⚠️ **Las fechas CONFLICTAN:** T+2/T+10 «desde 2026-04-29» (KOR, Innobu) contra «art. 3 el
2027-10-29» (ACER); primer reporte de exposición **2027-10-31 o 2028-01-31**. **No citar sin el
Diario Oficial** (`eur-lex.europa.eu` fuera de la lista blanca, decimotercer pase). **El número de
RRM registrados es DESCONOCIDO.**


#### 🆕 Pase 44 (2026-12-10) — EMEA · el deber de conectar: **la región que tiene la obligación vinculante es también la que tiene el MEJOR sustrato abierto del plano, y lo publica el gremio de los propios obligados — estuvo invisible 43 pases por buscar sólo en inglés**

**El deber, con frecuencia y nivel de tensión:** la **Comunicación C/2025/6703** de la Comisión,
apoyada en el **Art. 31 de la Dir. (UE) 2019/944** y el **Art. 50 del Reg. (UE) 2019/943**, fija
transparencia **sobre la capacidad de acogida y sobre la tramitación de solicitudes**; los DSO
informan **al menos trimestralmente**, incluyendo **la capacidad ya comprometida por solicitudes en
curso**; y los mapas deben cubrir **también la baja tensión**, actualizarse **idealmente cada mes** y
mostrar **el desarrollo planificado y las capacidades en cola**.
**Estado: mapas ya disponibles en 22 países a nivel DSO, con detalle muy desigual.**
⚠️ **La Comunicación NO es legislación vinculante**; la obligación vive en la Directiva y el
Reglamento que cita (`G44-1`). ⚠️ Una fuente de mayo de 2026 describe además una propuesta de
directiva con **plazo de 1 mes** para responder a solicitudes de puntos de recarga **≤100 kW**, con
**concesión automática en caso de silencio** si hay capacidad; **no se pudo confirmar el texto final
ni su estado de adopción** y se registra como no confirmado.

**🥇🥇🥇 El sustrato, y es el hallazgo del pase entero:**

| Repo (`netbeheernederland/*`) | Licencia **leída por bytes** | Tamaño | Push | Qué es |
|---|---|---|---|---|
| [im-capaciteitskaart](https://github.com/netbeheernederland/im-capaciteitskaart) | **Apache-2.0** (11.358 B `094bedda295c`) | 3.608 KB | 2025-01-27 | **El modelo de información del mapa de capacidad** |
| [dp-capaciteitskaart-ls](https://github.com/netbeheernederland/dp-capaciteitskaart-ls) | **Apache-2.0** | 764 KB | 2025-11-19 | **Baja tensión** — el nivel que la Comunicación pide y casi nadie cubre |
| [dp-capaciteitskaart](https://github.com/netbeheernederland/dp-capaciteitskaart) | **Apache-2.0** | 309 KB | 2025-11-05 | Producto de dato |
| [capaciteitskaart](https://github.com/netbeheernederland/capaciteitskaart) | **Apache-2.0** | 27 KB | 2026-02-28 | Raíz del producto de dato |
| [dp-capaciteitskaart-groengas](https://github.com/netbeheernederland/dp-capaciteitskaart-groengas) | **Apache-2.0** | 121 KB | 2025-04-07 | **Gas verde** — el deber no es sólo eléctrico |

🟢 **Los cinco son byte-idénticos en licencia** (mismo `sha256[:12]`), coherente con un gremio
aplicando una plantilla. **Y `hosting capacity Netherlands` devuelve 0: el hallazgo sólo aparece
buscando `capaciteitskaart` (§213).**

📌 **Oportunidad EMEA, y es la de arranque más barato del plano: adoptar el modelo de información
del gremio como CONTRATO DE INTEGRACIÓN** en vez de diseñar el esquema del mapa. **Receta 173.**
⚠️ **`G44-10`: no se leyó el contenido de los modelos, sólo licencias y descripciones.** Decidir
cobertura es la primera tarea facturable.

🔴 **El contraste dentro de la propia región:** el único artefacto EMEA que toca el **expediente
real de solicitudes** es [`marcodallastella/ree-grid-tracker`](https://github.com/marcodallastella/ree-grid-tracker)
— *git-scraping* mensual del dato de **acceso y solicitudes de conexión de Red Eléctrica de
España**, push **2026-12-09** — y **no tiene fichero de licencia**: se puede leer para entender el
formato, no incorporar. 🔴 **`Capacitypedia`** (la vista paneuropea de ENTSO-E + EU DSO Entity,
Acción 6 del plan de redes) **sigue en desarrollo y tiene 0 repositorios públicos.**

#### 🆕 Pase 45 (2026-12-11) — EMEA · el deber de ensayar: **la norma que PRUEBA la conformidad llegará tarde a la fecha que la EXIGE, y el tier abierto responde con cero a la norma europea y con cuatro MCP a la regla alemana**

🔴🔴 **El hallazgo regulatorio del pase, y es una puerta con un agujero.** El **Expert Group** del
*Grid Connection European Stakeholder Committee* (informe final **2026-05-01**) dice que CENELEC
debe actualizar la serie **EN 50549** para reflejar el **NC RfG 2.0** y que esa actualización
**llegará demasiado tarde para la fecha de cumplimiento del propio NC RfG 2.0** — y específicamente
que **no cree que las actualizaciones de EN 50549-10 lleguen a tiempo para que los fabricantes
cumplan**. Una hoja de ruta de UNECE la sitúa **después** de la entrada en vigor de los códigos
(**~2029**). Entrada en vigor del NC RfG 2.0 esperada **finales de 2026 / principios de 2027**;
en el borrador, cumplimiento **EVSE a 3 años de la publicación**. VDE/FNN pide plazo más largo.
📌 **Mientras tanto, la base de conformidad es interina:** donde el borrador de NC RfG 2.0 no es
exhaustivo, los requisitos restantes **se derivan de EN 50549-1**, y `NC RfG 2.0` + `EN 50549-1`
y `-10` **pueden usarse para conformidad**. Los certificados de unidad de 2026 citan
**`EN 50549-1:2019+A1:2023`**.

**La capa nacional, que es donde de verdad se cumple:** Alemania **`VDE-AR-N 4105:2026-03`**, con el
certificado de unidad inscrito en el **registro ZEREZ**. Suiza, declaración que nombra
`SN EN 50549-1` + `SN EN 62109`. España añade revisión del modo de **inyección cero**.

**El sustrato — y el contraste es el dato:**

| Consulta / artefacto | Resultado |
|---|---|
| `"EN 50549"` | 🔴 **0 repos en todo GitHub.** La norma europea de conformidad **no tiene código público ninguno** |
| `"Anlagenzertifikat"` (certificado de planta) | 🔴 **0 repos** |
| `"VDE-AR-N 4105"` (la regla NACIONAL) | 🟢 **4 repos**, **tres creados en los últimos ocho días** |
| [the78mole/zerez-mcp](https://github.com/the78mole/zerez-mcp) | 🥇🥇 **MIT** (1.070 / 1.065 norm `afdf57627b7d`), 0 ★, push **2026-12-02**. **Cliente Python + MCP para buscar IDs ZEREZ y los datos técnicos publicados.** No implementa el certificado: **implementa el acceso al REGISTRO**, y es el único artefacto abierto del mundo que toca el certificado de este deber |
| [JoshilFernandes/grid-intake-agent](https://github.com/JoshilFernandes/grid-intake-agent) | 🥇🥇 **MIT** (1.073 / 1.068 norm `f54cff8c84d0`), 0 ★, push **2026-11-25**. **Admisión agéntica del alta alemana** (wallbox, bomba de calor, almacenamiento): MCP + *Agent Skills* + LangGraph con humano en el bucle y **evals en CI** |
| [Linker-Technology-GmbH/eu-bess-grid-mcp](https://github.com/Linker-Technology-GmbH/eu-bess-grid-mcp) | 🥇 **MIT** (1.079 / 1.074 norm `a23311289680`), 0 ★, push **2026-12-04**. MCP de solo lectura de cumplimiento para BESS C&I (30 kW–5 MWh), reglas DE/AT/CH/DK |
| [the78mole/grid-flow-oss](https://github.com/the78mole/grid-flow-oss) | ⚠️ **MIT** (1.078 / 1.073 norm `0414fc028f63`), 0 ★, **52 KB**, push 2026-07-21. Plataforma **BPMN** del alta de conexión con validación del armario de contador **por IA**. **Esqueleto, no producto** — se cita porque nombra el proceso correcto |
| [Linker-Technology-GmbH/eu-ci-bess-grid-reference](https://github.com/Linker-Technology-GmbH/eu-ci-bess-grid-reference) | 🔴 **CC BY 4.0** (17.447 B, §229), 0 ★, push **2026-12-11 (hoy)**. **Dato con atribución, NO código** |

📌 **Oportunidad: el expediente de certificación del fabricante NO EXISTE en abierto, y el
calendario lo hace urgente.** Si la norma que prueba la conformidad llega en ~2029 y la obligación
entra en vigor en 2027, **cada fabricante que venda en Europa necesita gestionar un expediente
contra una base interina y cambiante**. 📌 **Y la pieza de arranque ya está, es MIT y tiene 9 días:
`zerez-mcp` da el acceso al registro.** Lo que falta es el expediente. **Recetas 180 y 181.**

⚠️ **`G45-9`: el cero de `"EN 50549"` se midió SÓLO en inglés y por el número de norma.** El pase 44
demostró que un censo monolingüe borra al obligado regional. **No se probó `Netzverträglichkeit`,
`Konformitätsnachweis` ni `certificat de conformité`.** El cero es citable como «no hay repo que lo
nombre así», **no** como «no existe código europeo».

#### 🆕 Pase 46 (2026-12-11) — EMEA · el deber de MANTENER la conformidad: **la región MÁS operativa del plano, y lo es porque Alemania tiene una BASE DE DATOS de certificados — más un plazo que FLOTA sobre una norma que aún no existe**

- **El deber, nombrado:** el **Einheitenzertifikat** de **VDE-AR-N 4105** se refiere a un
  **`dokumentierter Softwarestand`**. Si el software cambia, **el organismo de certificación
  comprueba si el certificado sigue siendo válido**; y si hay que re-certificar, **la versión
  actualizada debe notificarse a la base de datos de Einheitenzertifikate**. Deber + sujeto + objeto
  + **registro** (`T324`).
- **La edición y el plazo:** **VDE-AR-N 4105:2026-03**, publicada el **27-02-2026**, sustituye a la
  **2018-11**; transición hasta el **01-03-2027**. Para certificados de la edición anterior el plazo
  **no es una fecha**: vence **12 meses después de publicarse DIN VDE V 0124-100** (norma de ensayo
  revisada, previsiblemente inexistente en marzo de 2027), **máximo 24 meses** tras la entrada en
  vigor (`T325`). ⇒ **la planificación de re-certificación depende de la fecha de publicación de un
  documento de un tercero.**
- **Práctica de fabricante (el mapa que hay que construir):** Fronius gestiona la conformidad por
  **número de *bundle* de firmware**, que se incrementa al cambiar cualquier firmware relevante; SMA
  declara conformidad **a partir de una versión de firmware**; SolarEdge publica **firmware mínimo
  por modelo**.
- **El caso que define el plano:** microinversores **Deye** salieron de producción en serie **sin un
  relé de protección que sí tenían las unidades certificadas**, y la **Bundesnetzagentur aprobó la
  solución vía actualización de firmware** (`T326`). **El regulador trató el software como parte
  sustantiva de la conformidad, hasta sustituir una pieza física ausente.**
- **Contexto de política:** la Comisión publicó el **03-06-2026** su *Strategic Roadmap for
  Digitalisation and AI in the Energy Sector* (comunicación, no legislación; ~**75 M€** a IA en
  energía; declaración de intenciones de **14 asociaciones** industriales) y propuso el
  **17-07-2026** modificar el Reglamento del Mercado Eléctrico. El **AI Act** (Reg. (UE) 2024/1689)
  aplica horizontalmente; **si las tecnologías de red caen en alto riesgo sigue abierto**.
- **Oportunidades:** `Receta 186` (vigilante del Einheitenzertifikat) y `Receta 187` (seguidor de
  plazos que flotan). **Esta es la región por la que empezar en este plano.**
- ⚠️ **Fuentes secundarias:** `vde.com` **inalcanzable** (`§247`); el caso Deye viene de **prensa
  técnica**, no del expediente (`G46-3`). `EN 50549` re-censado **sólo en alemán** — francés y
  neerlandés pendientes (`G46-8`, cierre parcial del heredado `G45-9`).

#### 🗂️ Pase 47 (2026-12-12) — EMEA · el registro del equipo conectado: **la ÚNICA región con deber, corpus abierto y licencia de dato — y la única donde este plano se puede facturar hoy**

**El instrumento.** **Marktstammdatenregister (MaStR)** de la Bundesnetzagentur. Deber: **alta de la
instalación en 1 mes** desde la puesta en servicio (también cabe inscripción previa), para
**fotovoltaica conectada a red, almacenamiento en batería y cogeneración**. Sanción: **pérdida de la
retribución EEG/KWKG** y multa (EnWG). Ejecución real, y es el dato que convierte el deber en
mercado: la BNetzA declaró que en 2026 **escribiría a ~1.000 operadores de instalaciones no
registradas cada mes**. ⚠️ **3ª modificación de la MaStRV fechada 08-10-2026, en vigor 15-10-2026,
con partes aplicables desde 01-04-2027**; **no pude leer el texto** (`G47-1`) y **no sé** si toca el
plazo de un mes.

🥇🥇 **Lo que hace única a esta región no es el deber: es que el registro se PUBLICA.**

| Hoja de la puerta nº 20 | Condición | Estado |
|---|---|---|
| **`Gesamtdatenexport`** (volcado masivo diario, `.xml`/`.csv`) | **ninguna**; licencia **`DL-DE-BY-2.0`** (Datenlizenz Deutschland – Namensnennung – 2.0), **uso comercial permitido con mención de fuente y enlace al dataset** | 🟢 **ABIERTA POR LEY** |
| **Webdienst SOAP** | **clave de API** + **cupo diario** | 🔴 **CON LLAVE** |

⇒ **Resultado medido: 50 repositorios, precisión 50/50**, techo **151 ★**. Y **el reparto comercial
cae solo**: el volcado es **producto**, la API es **integración facturable** (tramitar la clave es
parte del encargo).

🔴 **El techo del plano es AGPL-3.0 y eso decide la arquitectura de la propuesta.**
[`open-MaStR`](https://github.com/OpenEnergyPlatform/open-MaStR) (**151★**,
**AGPL-3.0-or-later**, 34.520 B / `76a97c878c9c`) es la única pieza que hace el trabajo completo; si
el entregable es un **servicio**, la AGPL **alcanza a los usuarios por red**. Ruta limpia medida:
**`mastr2sql` (MIT) + `marktstammdatenregister-dev/mastr` (MIT) + `mastr-cim` (MIT)**.
⚠️ Y **`bundesAPI/marktstammdaten-api` (37★), la mejor documentación de la API, NO TIENE LICENCIA.**

🔵 **Marco europeo, para encuadre y no para argumentar:** la Comisión publicó el **Strategic Roadmap
for Digitalisation and AI in the Energy Sector** el **2026-06-03** (comunicación de política, **no**
legislación vinculante), con tres pilares (energía para la IA, digitalización e IA para el sistema,
datos) y **~75 M€** para IA en energía más **~190 M€** para soluciones digitales vía Horizon Europe;
una **propuesta de modificación del Reglamento del Mercado Eléctrico** de **2026-07-17**; y catálogos
de **indicadores de red inteligente** con ACER previstos para mediados de 2026. El **AI Act** sigue
siendo el marco horizontal y la pregunta operativa es si un sistema del sector eléctrico es
**«de alto riesgo»**. **Todo esto es secundario** (`G47-1`).

⚠️ **Austria aparece y conviene no confundirla:** el censo de `Anlagenregister` devuelve **2** repos
y el primero es `anlagenregister.at` — **término correcto, país equivocado** (`#142`). **No medí
Austria como plano.**

#### El deber de ACTUALIZAR el registro — EMEA (added 2026-12-12, pase 48)

**Es la región del plano, y la única con el par de fechas.** El Marktstammdatenregister es el
registro mejor instrumentado de los cuatro medidos, y aun así sólo **una** de sus dos transiciones
es auditable (`T344`).

| Hecho medido | Valor |
|---|---|
| Plazo del `Betreiberwechsel` | **1 mes**, y **requiere concurso del operador antiguo Y del nuevo** (secundaria) |
| Plazo de la `Stilllegung` final | **1 mes**, citado como **`§ 5 Abs. 3 MaStRV`** (secundaria) |
| Campos de inscripción en todo el plano | **1** — `DatumRegistrierungDesBetreiberwechsels` |
| Campos de hecho | **5** |
| Al dar de baja, ¿se borra la fila? | 🔴 **No: se MARCA `stillgelegt` y el histórico se conserva** |
| Baja **temporal**: ¿obligatoria? | ⚠️ **FUENTES EN CONFLICTO, no se publica claim** (`G48-2`) |
| Repos que leen los campos del plano | **23** (`DatumEndgueltigeStilllegung`), **31** (`EinheitBetriebsstatus`) |
| Repos que ESCRIBEN | **0** (`T345`) |

🥇 **El esquema acotó lo que dos guías de red se contradecían**: el registro **modela** la baja
temporal como estado de primera clase (`DatumBeginnVoruebergehendeStilllegung`,
`DatumBeendigungVorlaeufigenStilllegung`, `ArtDerStilllegung`, `AnzeigeEinerStilllegung`).
⚠️ **Un esquema dice qué es declarable, NO qué obliga** (`T346`): la obligatoriedad sigue abierta.

🔴 **El ancla es AGPL-3.0.** `OpenEnergyPlatform/open-MaStR` (**151 ★**, 34.520 B /
`76a97c878c9c` leídos por bytes) se **usa** y no se **embarca**. El tier permisivo del plano existe
(`powerplantmatching` MIT 238 ★, `assume` MIT 133 ★, `mastr-tool` MIT, `open-data-api` CC0) pero
**el ancla no está en él** — inverso a la capa agéntica, que es toda MIT y de 6 ★.

**Contexto regulatorio de la región, re-confirmado:** la Comisión publicó el **03-06-2026** su
*Strategic Roadmap for Digitalisation and AI in the Energy Sector* (comunicación, **no** norma
vinculante, 7 acciones a 2030); el **17-07-2026** propuso modificar el Reglamento del Mercado
Eléctrico ligándolo al AI Act; **ACER** cierra catálogos de indicadores de red inteligente a
mediados de 2026 con recomendaciones en 2028; **`AI.grids`** arrancó con **48 socios**; ENTSO-E y
la EU DSO Entity preparan un *digital twin toolbox*. Los DSO **siguen sin guía** sobre qué usos de
IA son de alto riesgo y dónde está la responsabilidad.

**Oportunidad, en una línea:** el **auditor de retraso del `Betreiberwechsel`** (`Receta 197`) es
el único producto de este plano que emite un **veredicto de cumplimiento** con dato abierto, y
Alemania es el único sitio donde se puede construir. ⚠️ **No generalizar a «los registros
europeos»: medido sólo en el MaStR** (`G48-9`).


#### El deber de RECTIFICAR el asiento erróneo — EMEA (added 2026-12-13, pase 49)

**EMEA tiene el mejor registro abierto del plano y el deber menos firmable de
los cinco.** Alemania: el **§ 10 MaStRV** deja la **responsabilidad por la
exactitud en el actor de mercado** y faculta a la **BNetzA** a **obligarle a
comprobar** sus datos y a **inscribir los corregidos**; los datos
**manifiestamente erróneos** la autoridad **puede corregirlos de oficio**. El
**§ 13** da a los operadores de red **un mes desde el requerimiento** para
comprobar.

⇒ 📌 **Clase `ORDER_ACTIVATED`: el deber DUERME hasta la orden.**
`sellable_sla()` → **`False`**. 🔴 **No se firma un SLA de rectificación en
Alemania** (`T362`). ⚠️ **Y queda abierto si existe un deber de oficio con plazo
propio sin requerimiento previo (`G49-5`): es exactamente lo que separa
`ORDER_ACTIVATED` de `STANDING`, y decide si hay contrato con penalización.**
⚠️ **Una guía secundaria apoya la obligación en el § 5 y menciona una multa de
hasta 50.000 €; los textos legales consultados sitúan el § 5 en el ALCANCE del
deber de registro, no en la rectificación. NO se publica ninguna de las dos
cosas como dato** — es la misma disciplina con la que `automotive` se negó a
publicar `GB 15084`.

🥇🥇🥇 **Países Bajos cierra `G48-9` en la dirección contraria a la esperada**
(`T363`). **CertiQ** no puede modificar los datos de una instalación —el
*Verzoek tot Vaststelling* lo comprueba y aprueba el **netbeheerder**—; con
estado `Approved` el productor **ya no puede cambiar nada**; un cambio de
potencia, dirección o conexión se tramita **volviendo a dar de alta**; y si ya
hay medidas enviadas, el cambio **sólo surte efecto el primer día del mes
siguiente**. 🔴 **Y un cambio de titular (KvK / iDIN) se considera una TOMA DE
CONTROL: hay que dar de baja la instalación e inscribirla de nuevo.**

⇒ 📌 **La MISMA transición que el `pase 48` encontró auditable en Alemania
—el par `DatumDesBetreiberwechsels` + `DatumRegistrierungDesBetreiberwechsels`—
Países Bajos la hace INTRAZABLE por diseño.** Clase nueva: **`REREGISTRATION`**,
la única de las cinco que **no conserva el histórico**.

⚠️ **Dinamarca:** `ValidFrom` / `ValidTo` **documentados** y con `ValidFrom` en
la **clave única** — pero en la **lista de precios de DataHub**, no en el
registro de instalaciones. Es **`valid time` sin `transaction time`**: no sirve
para `T344`. 🔵 **Y un detalle de campo que confirma el riesgo de `p49`: usuarios
de openHAB informaron que los filtros de fecha de ese dataset no se comportaban
como esperaban, y la corrección propuesta fue «hacer coincidir todo periodo de
validez que INTERSECTE la fecha consultada» — un defecto de SOLAPE DE
INTERVALOS en producción, la misma clase que el arnés cazó en su autor.**
⚪ **Austria: nada hallado en un intento. Hueco declarado (`G49-2`), no cobertura.**

**Contexto regulatorio 2026 que da la venta:** la Comisión adoptó el **3 de
junio de 2026** su *Strategic Roadmap for Digitalisation and AI in the Energy
Sector* (comunicación de política, no norma vinculante), con pilares de
digitalización, IA para el sistema energético y **datos para IA y energía**, y
una declaración de intenciones firmada por **catorce asociaciones industriales**.
⇒ 🥇 **La calidad y trazabilidad del dato registral es precisamente el pilar
«datos» de esa hoja de ruta**: el expediente de rectificación se vende como
preparación, no como coste.
### APAC

#### 🧭 Pase 52 (2026-12-18) — APAC · la puerta nº 25: **la ÚNICA región cuyo regulador NOMBRA EL ARTEFACTO DE SOFTWARE en el texto del deber — y la única con oferta abierta, que son 25 trabajos de curso**

🥇🥇🥇 **India.** El deber vigente son la **Regla 15** de las *Electricity
(Rights of Consumers) Rules, 2020* —resolución **ordinariamente en 30 días, 45
como tope**— sobre el **§ 42(5) de la Electricity Act, 2003**, que deja el
procedimiento del **CGRF** (*Consumer Grievance Redressal Forum*) a cada
comisión estatal. Varias guías añaden que, **si el foro no decide en 45 días, el
consumidor queda habilitado para escalar al Electricity Ombudsman** ⇒ **segundo
caso del plano en que el vencimiento es la LLAVE, no la multa.**

**Y el borrador que lo reescribe exige software por su nombre:**

| Lo que el borrador impone | Detalle |
|---|---|
| Estructura de foros | **al menos dos niveles**: nivel de empresa y nivel de distrito o municipio |
| Composición | un presidente y **no más de tres** vocales, representantes de consumidores incluidos |
| Plazos | **30 días ordinariamente, 45 como tope** |
| Apelación | del foro de distrito al de empresa **en 90 días**, antes del Ombudsman |
| 🔴 **Artefacto** | **portales web Y aplicaciones móviles** para presentación en línea, **vistas virtuales** y **seguimiento** del expediente |

⚠️ **Conflicto publicado y NO resuelto (`G52-5`): hay DOS borradores y DOS fechas
de efecto.** (a) Primer borrador **2026-03-12**, comentarios hasta
**2026-04-11**, entrada en vigor propuesta **2026-10-01**. (b) Borrador revisado
**2026-11-23**, comentarios hasta **2026-12-23** —**dentro de cinco días**— y
entrada en vigor propuesta **2027-04-01**. **Las fuentes son despachos y prensa
sectorial, no la gaceta.** No se elige entre las dos.

⇒ 🥇 **El cruce que vale el pase.** India es la única de las cuatro regiones cuyo
regulador **nombra el artefacto de software**, y es también la única con oferta
abierta sobre el deber: **25 repos agénticos**, de los cuales **0 de energía**,
techo de **1 ★**, **22 sin licencia** y **≥8 identificables como hackathon o
proyecto de fin de carrera por su propio nombre**. 📌 **El regulador que pide
software por su nombre es el que tiene el mercado más claro y la oferta menos
utilizable del plano entero.**

🥇 **Y una señal de calle que no es un repo:** **dos equipos independientes**
construyeron, el **2026-11-20** y el **2026-12-10**, reclamación agéntica
multilingüe (marathi/hindi/inglés) **para el mismo distrito, Nanded**, sin
relación entre sí. **Un distrito concreto que aparece dos veces en un mes es una
señal de demanda local; un repo suelto no lo es.**

**Australia — el deber se cumple por PERTENENCIA A UN ESQUEMA, no por plazo.**
La *National Energy Retail Law* exige a comercializadoras y distribuidoras
**tener procedimientos de reclamación**; la pertenencia al esquema de
*ombudsman* estatal es obligatoria para los suministradores autorizados (p. ej.
**EWOQ** en Queensland, para residenciales y pequeñas empresas elegibles).
**Desde el 2026-01-01**, en Australia del Sur, los **proveedores externos de
actividades REPS** quedan obligados a integrarse en un esquema independiente de
resolución de disputas.

🥇🥇 **Y el hallazgo de integridad de datos, que es el mejor de la región.** Un
informe de **octubre de 2026** mide que **EWON (NSW) no tiene jurisdicción sobre
proveedores no miembros**, de modo que **las estadísticas oficiales de
reclamaciones sobre recursos energéticos del consumidor (solar y baterías) salen
SESGADAS por la frontera de pertenencia al esquema.** ⇒ 📌 **La cifra pública de
reclamaciones no mide el problema: mide la intersección del problema con el
padrón del esquema.** Para cualquier propuesta que use datos de reclamaciones
como línea base, **eso es un defecto de denominador y hay que escribirlo en la
metodología.**

🔵 **No establecido y declarado:** China y Corea del Sur, **sin medir en este
plano**; Japón, sin medir. 🔴 **China suma así su SÉPTIMO pase sin establecer** en
esta KB (`G52-7`).

#### 🧭 Pase 51 (2026-12-17) — APAC · la puerta nº 24: **la región donde el TÉRMINO del deber nombra OTRO deber, y el corpus abierto pertenece entero a esa otra lectura**

🥇🥇🥇 **El hallazgo regional del pase, y es de vocabulario con consecuencia
operativa.** En la India, *«Legal Metrology»* nombra las **Legal Metrology
(Packaged Commodities) Rules**: **etiquetado de productos envasados y fichas de
comercio electrónico**. En Alemania la misma expresión nombra la **calibración
del contador**. Medido: `"legal metrology"` devuelve **6 repos agénticos y los
seis son de la lectura india** (uno de ellos, `lmpc-compliance-engine`, lleva la
sigla **LMPC** en el nombre). La lectura alemana **no tiene ni un repo bajo ese
nombre inglés**: vive bajo `eichrecht`, 14 repos, **10/10 de precisión**.

⇒ 📌 **Dos deberes sin relación comparten término, y cada corpus regional es
INVISIBLE al vocabulario del otro.** Un encargo buscado desde un escritorio de
APAC con las palabras correctas en inglés encuentra etiquetado de envases.
**`T385`.**

**El deber de medida eléctrica en la región, por fuentes secundarias:**

| País | Instrumento | Qué exige |
|---|---|---|
| **Corea del Sur** | *Criteria for Type Approval on EV Charging*, en ley desde **enero de 2020** (citado como primicia mundial por KRISS/KATS) | Aprobación de modelo para recarga de VE; **ámbito obligatorio ampliado en 2026** |
| **Japón** | *Measurement Act* | Aprobación de modelo por **NMIJ/AIST** y verificación periódica por **JEMIC** para todo contador usado en transacción comercial. ⚠️ **Las fuentes NO concuerdan** sobre si la estación de recarga en sí entra en el ámbito |
| **China** | **JJG 1148-2022** (punto de recarga CA) y **JJG 1149-2018** (cargador externo), bajo la *Metrology Law* | Calibración obligatoria para instrumentos de liquidación comercial. La certificación **CQC es voluntaria**: las estaciones **no** están en la lista CCC obligatoria |
| **India** | *Legal Metrology (Packaged Commodities) Rules* | **Otro deber** (etiquetado), y es el que ocupa el corpus de GitHub |

🔴 **Laguna declarada, no silenciada (`G51-4`).** No se leyó **ningún texto
primario** de esta región: las cuatro filas salen de guías de certificación,
portales de metrología y notas de fabricante. **Corea es la que tiene el anclaje
legal más claro; Japón es el más contradictorio entre fuentes; de China sólo se
tienen los números de las JJG citados por un proveedor.** Un documento del
**APLMF** (Asia-Pacific Legal Metrology Forum) describe los tres sistemas pero
**está desfasado** (cita NRLM y MITI, ya reorganizados) y **no se arrastra como
vigente**.

**Consecuencia de encargo.** Es la región con **más fragmentación de régimen y
menos sustrato abierto verificado** del plano: tres instrumentos nacionales
distintos, ninguna implementación de referencia pública hallada, y un corpus de
software que responde a otro deber. ⇒ **Un paquete de conformidad EMEA NO se
reutiliza aquí** — misma conclusión que `P1088-6` de `automotive` alcanzó por
otra vía, y por segunda vez en dos industrias.

#### Pase 50 (2026-12-15) — retención y supresión: **HUECO INFORMADO — cero repos del plano y cero instrumento localizado**

🔴 **Se declara el hueco en vez de simular cobertura** (`P9` confirmada en su
mitad APAC). Buscado: `"retention period" "metering"`, `"right to erasure"
"smart meter"`, y la vía regional de adopción/regulación. **Repos del plano
atribuibles a APAC: 0.** **Instrumento de retención registral localizado: 0.**

**Lo único con fecha y número que la región sí aporta (secundario):** la norma
australiana de 2024 obliga a **contadores inteligentes universales en el NEM para
2030**, y el regulador revisa la regulación de redes. **Ése es un deber de
DESPLIEGUE, no de retención** — y es exactamente el patrón que el `pase 49` ya
anotó para Australia: AEMO es el único que publica su propia tasa de error, pero
no publica plazo de guarda registral.

**Contexto de mercado (secundario, y la región es el motor):** se espera que
Asia-Pacífico concentre cerca del **85 % del crecimiento mundial de demanda
eléctrica en 2026**; el consumo de centros de datos subió **17 % mundial en
2025**, y **50 %** en los orientados a IA (AIE). El **MOU de la Red Eléctrica de
la ASEAN** (noviembre 2025) busca unificar redes regionales ante la demanda de
centros de datos. China tiene un **Plan Nacional de Integración IA-Energía**.
⚠️ Parte del material disponible es contenido de proveedor (Microsoft) o posts de
LinkedIn: **se trata como promocional hasta contraste con AIE, APEC o
regulador.**

🔧 **Oportunidad concreta, y es de SECUENCIA:** la región está construyendo el
registro **ahora** (contador universal para 2030). ⇒ **El deber de retención
llegará DESPUÉS del despliegue, como ocurrió en Alemania.** La intervención
vendible hoy no es cumplimiento sino **diseñar el esquema de retención antes de
que la norma lo fije** — barato ahora, migración cara después.

⚠️ **`G50-7`: China (séptimo pase sin tocar en profundidad), India y Sudáfrica
siguen sin medición propia en esta KB.** Se declara, no se rellena.

#### 🆕 Pase 28 (2026-12-02) — APAC · el hogar protegido: **el prepago convierte una decisión regulada en un evento automático que ningún contador estatutario registra**

**Ancla primaria (Australia, AER — la serie más limpia del mundo en este plano):**

| Magnitud | Valor | Variación |
|---|---|---|
| Importe mínimo de desconexión | **300 → 500 AUD** (inc. GST), **vigente 1-jul-2026** | electricidad y gas |
| Clientes residenciales con ≥ 90 días de mora **o** en programa de dificultad | **4,6 %** | desde 4,0 % el año anterior |
| Participación en programas de dificultad | **2,2 %** | desde 1,7 % |
| Deuda media **al entrar** en el programa | **2.340 AUD** | **+11 %** |
| Desconexiones residenciales de electricidad | **32.717** | **+65 %** |
| Deuda media **en el momento del corte** | **2.622 AUD** | oct–dic 2025 |
| Clientes endeudados **sin** plan de pagos ni programa | **≈ 1 de cada 3** | AEMC |

> **El dato más incómodo, y es del propio regulador:** salen **más** clientes de los programas
> de dificultad **por incumplimiento** que por completarlos con éxito. El programa de
> protección expulsa más de lo que gradúa. Eso es un problema de **seguimiento y
> acompañamiento**, es decir, exactamente el trabajo de un agente.

**Ancla primaria (India, Ministerio de Energía — respuesta parlamentaria Rajya Sabha,
a 30-jun-2026):**

- **5,73 crore** (57,3 M) contadores inteligentes instalados bajo **RDSS**, sobre **20,33 crore
  sancionados** (≈ 28 %); **7,24 crore** en total contando todos los esquemas.
- Plazo del RDSS **extendido dos años, hasta el 31-mar-2028**.
- **El prepago es el modo POR DEFECTO** de la mayoría de instalaciones domésticas del RDSS.

> **Y aquí está la frontera del plano entero.** El prepago **elimina la decisión de
> desconexión**: cuando el saldo llega a cero el suministro cesa **sin decisor, sin
> comprobación de vulnerabilidad, sin aviso y sin expediente**. La protección estatutaria se
> construyó sobre un acto administrativo que el prepago **hace desaparecer**. Por eso Ofgem
> sólo puede llamar **«indicativa»** su caída del 36 % en auto-desconexión severa: **nadie
> puede medir un corte que nunca se decidió.** Un país que pasa 20,33 crore de contadores a
> prepago por defecto está convirtiendo su mayor política de protección en un evento invisible.

**Oferta open source APAC del plano:** el repo más estrellado de todo el plano es de aquí y es
un bot de Telegram — [`m4hi2/PrepaidMeterAlert`](https://github.com/m4hi2/PrepaidMeterAlert)
**MIT** (1.078 B `2a2e5361fe59`), **32 ★**, Bangladesh — más
[`rezuwan19/Nesco-Prepaid-Meter-Balance`](https://github.com/rezuwan19/Nesco-Prepaid-Meter-Balance)
**MIT** (NESCO, Bangladesh). Son, de facto, **la única capa de aviso de auto-desconexión que
existe en abierto**, y la construyeron usuarios, no utilities ni reguladores.
[`paadevelopments/sts_ea07_da07`](https://github.com/paadevelopments/sts_ea07_da07) implementa
la criptografía de tokens **STS (IEC 62055)** del prepago — **sin licencia**.

⚠️ **Huecos APAC declarados:** nada on-plane para China, Corea ni Japón; para India, **ninguna
implementación abierta** del lado del consumidor pese a 5,73 crore de contadores instalados; de
Australia, **ningún artefacto abierto** pese a tener la mejor serie estadística del mundo —
**el regulador publica los números y nadie publica el código**.


#### Pase 26 (2026-12-01) — APAC · continuidad del suministro: **el regulador publica el formulario y el deber es VOLUNTARIO — y por eso la oferta abierta es cero**

**Grado de fuente: SECUNDARIO**, y una parte **de opinión** (marcada fila por fila).
`cea.nic.in` da **HTTP 000** por el proxy.

**India es el caso que corrige la tesis del pase 19 de automotive, y por eso vale el bloque.**
La **CEA** publica dos formatos mensuales de reporte de fiabilidad:
**Format 53** — *Reliability Index at Customer Level* — y
**Format 54** — *Reliability Indices (11 kV Feeders)* —, con la página de regulaciones
actualizada el **2026-08-19**. O sea: **el artefacto existe, está publicado y está fechado.**

**Y la oferta open source es exactamente cero** (`DISCOM outage SAIFI india` → `total_count` = **0**).

**El mecanismo, y es la corrección:** el pase 19 de automotive concluyó que *«el formato
publicado es el foso, y sólo un formato invita al open source»* —EMEA publica el fichero .DDD
y aparecen 8 repos permisivos; EEUU publica un registro de dispositivos y aparece nada—. India
aquí **publica un formato** y **también** aparece nada. La tesis necesita dos condiciones más:

1. **El formato debe ser un esquema legible por máquina, no un formulario.** Format 53/54 son
   **plantillas de tabla en blanco** para que una DISCOM rellene y presente. El .DDD es un
   **fichero binario firmado** que tres partes (autoridad, operador, fabricante) deben
   decodificar **idénticamente**. Un formulario no se implementa: se rellena.
2. **El deber debe ser obligatorio.** Se reporta (**fuente de opinión sectorial, verificar**)
   que el mandato de la CEA de publicar índices **no es estatutario y el cumplimiento es
   voluntario**: de **72 DISCOM**, sólo **36** publican datos de interrupción de cualquier tipo,
   y de esas 36 **sólo 17** usan SAIFI y SAIDI; la lista 2021-22 cubriría **49 de 72**.

⇒ **Formulario + voluntario = cero oferta abierta y cero demanda de conformidad.** La tesis
refinada: *lo que crea oferta open source no es que el regulador publique, es que publique un
**esquema de intercambio** que **varias partes** estén **obligadas** a interpretar igual.*

**Resto de la región (secundario):** el plan quinquenal **2026-2030** de **China** señala la IA
para volatilidad de red y **curtailment** renovable. **Vietnam** introdujo en **enero de 2026**
una tarifa de dos partes para almacenamiento en baterías —se reporta como la primera gran
economía de la ASEAN en hacerlo—. Se citan ~**33 %** de adopción de IA en el sector energético
(IEA 2025 vía ADB) y los frenos: falta de política/gobernanza/estándares, disponibilidad de
datos y políticas corporativas. **24,2 GW** de capacidad anunciada de centros de datos en nueve
mercados APAC para 2025-2030 (ArkTerra, modelado de tercero). **Ember** estima hasta
**US$ 67 000 M** de ahorro regional al 2035 por adopción de IA. La IEA señala la asimetría
temporal que define la región: **IA en 1-2 años, red en 5-10**.

**Huecos declarados:** no se ubicó instrumento de continuidad para **Japón**, **Corea**,
**Australia** (NEM), **Indonesia** ni **Filipinas** en este plano. Se buscó y está vacío.

##### 985-APAC — Oportunidades

- **985-APAC-1 · La oportunidad es la que crea el propio hueco de cumplimiento.** Si 36 de 72
  DISCOM no publican nada y sólo 17 usan los índices estándar, el entregable es el
  **instrumento de medición primero**: del dato de alimentador de 11 kV al Format 54, con la
  definición de interrupción sostenida explícita. **No es analítica: es instrumentación.**
- **985-APAC-2 · Alcance por DISCOM, no por país, y presupuestar que el dato no existe.**
  Es la misma lección que el pase 19 de automotive sacó de India (alcance por estado, no por
  país) aplicada al dato: en más de la mitad de las DISCOM **la línea base no existe**, así que
  un proyecto que empieza por el dashboard **no tiene qué mostrar**.
- **985-APAC-3 · Lo que NO hay que vender aquí.** Un expediente de defensa de penalización
  —que es el entregable de EMEA y de LATAM— **no tiene comprador en India**, porque sin deber
  estatutario no hay penalización que defender. Vender el mismo producto en las cuatro regiones
  es el error que este bloque previene.
- **985-APAC-4 · China y el curtailment, con la advertencia de siempre.** El plan quinquenal
  nombra la IA para volatilidad y curtailment, pero **no se ubicó ningún esquema de dato
  obligatorio** contra el que escribir código. Mismo diagnóstico que Japón en automotive c19:
  objetivo declarado, esquema ausente ⇒ **sin artefacto, sin oferta abierta.**

### Pase 25 (2026-11-30) — ACV y huella de carbono: **APAC dejó de ser sólo el activo y pasó a escribir la herramienta** (revierte T114)

- 🔴 **El hallazgo del pase, y contradice lo que esta KB publicó hace un pase.** T114 (pase 24)
  afirmó *«cero artefactos de origen asiático o del Golfo»*. **`tiangong-lca` son 21 repositorios,
  17 con push en los últimos 6 días**, que publican el stack ACV completo de la **Universidad de
  Tsinghua** (Escuela de Medio Ambiente): la especificación de datos **TIDAS**, una base de
  inventario **ILCD de procesos unitarios de China**, plataforma, CLI, SDKs y **servidor MCP** —
  con el núcleo en **MIT leído byte a byte** (banda 1.063-1.077 B).
  Región establecida **por evidencia del artefacto (T104)**: `tsinghua.edu.cn/enven/info/1088/2348.htm`,
  `docs.tiangong.earth`, `lca.tiangong.earth`, y artículo en *Journal of Industrial Ecology* (2026).
  TIDAS se presentó en la **Shanghai International Carbon Neutrality Expo de 2025**.
  ⚠️ **No verificado:** el objetivo de listar ~4.000 procesos unitarios en GLAD es un plan citado
  en material más antiguo, no un estado confirmado.
- ⚠️ **Pero el gradiente de licencia deja fuera lo que más se querría (T128):** `worker` (motor
  LCIA y *solver*), `database` (esquema + RLS), `identity-center`, `release-workflows`,
  `web-portal` y **`agent-skills`** están **sin licencia** (24 sondas de archivo + segundo oráculo).
  **Lo que declara y usa el dato es MIT; lo que lo calcula y lo gobierna, no.**
- **El ETS chino, que es el motor de demanda del dato:** el mercado nacional cubre ya generación
  **más acero, cemento y aluminio** — **3.680 emisores clave** y **~8,3 Gt CO₂**, es decir **>65 %**
  del total nacional (962 cementeras, 232 acerías, 97 plantas de aluminio). Umbral de inclusión
  **26.000 t CO₂e/año** (notificación de enero de 2026); el plan de asignación de 2026 se emitió a
  principios de septiembre de 2026, con asignación **gratuita y por intensidad** para los tres
  sectores nuevos. Precio **~94,40 CNY/t** el 2026-09-04. El viceministro anunció el 2026-08-13 la
  extensión a **petroquímica y química**; papel y aviación civil en preparación.
  ⚠️ **Las fuentes discrepan** en la cobertura (60 / 65 / 70 %) y en la fecha de incorporación de
  los tres sectores (marzo de 2025 vs. 2026 como primer año completo de cumplimiento): se cita el
  rango, no un punto.
- **El acoplamiento que crea la oportunidad:** el acero y el aluminio chinos exportados a la UE
  **caen bajo CBAM**, cuyo período definitivo arrancó en enero de 2026. **La misma tonelada necesita
  un número de carbono verificable en dos regímenes a la vez**, y TianGong es la única base de
  inventario **MIT** que cubre procesos unitarios chinos. Ésa es la costura de la Receta 83.
- **Regulación de IA, por si el entregable lleva modelo dentro:** la ley marco de IA de **Corea del
  Sur** entró en vigor el **2026-01-22** (primera legislación nacional integral de IA en
  Asia-Pacífico) y la de **Australia** el **2026-03-01**. La **ADB** atribuye la tasa de adopción
  de IA del **33 %** en el sector energético de la región a falta de política, gobernanza y
  estándares — no a falta de tecnología.

**Contexto regulatorio (verificado)**: en **diciembre de 2025**, la **NDRC y la NEA de China**
emitieron guía sobre el uso de IA en planificación de red, gestión de equipamiento, operación y
seguridad — es la política pública más explícita del mundo sobre IA en red eléctrica. En general,
la regulación de IA en APAC apunta a **usuarios y deployers** más que a desarrolladores de modelos,
con aplicación desigual entre países.

- **Oportunidad 1 — Escala de medición inteligente**: India aprobó **más de 200 millones** de
  medidores inteligentes; Singapur apuntaba a **medición avanzada nacional en 2026**. Eso es
  ingeniería de datos y NILM a escala poco común. Recursos: `zhgqcn/awesome-NILM-with-code`,
  `MyEMS` (MIT, de origen chino, ya hablando el idioma del mercado).
- **Oportunidad 2 — Gestión de baterías residenciales agregadas**: en Japón, **ITOCHU y Lunar**
  usan IA para gestionar baterías residenciales mediante la plataforma **Gridshare** — patrón
  replicable con `EOS` + `evcc`.
- **Oportunidad 3 — Herramientas internas tipo "Discom GPT"**: **Apraava Energy** lanzó en India
  una herramienta Discom GPT reconocida por el Ministerio de Energía. Asistentes de dominio sobre
  datos de distribuidora, replicables en toda la región.
- **Players**: ABB, GE, Schneider Electric y Siemens aparecen como proveedores dominantes; utilities
  regionales como Chubu Electric Power figuran en material del IEA.


**Actualización del segundo pase (2026-11-20)** — fuentes secundarias (IEA citada de segunda mano):

- **La asimetría que define todo el negocio en APAC**: un datacenter se construye en **1–2 años**;
  una ampliación de red tarda **5–10**. En muchas jurisdicciones la espera por conexión llega a
  **5–10 años**. Eso convierte **flexibilidad, co-localización y generación on-site** en el producto,
  no en la alternativa.
- **India — el país con el sustrato de datos más grande de la región**: más de **200 millones** de
  medidores inteligentes aprobados bajo el **RDSS**, incentivos fiscales a datacenters en el
  **presupuesto 2026**, y una calidad de red que es **restricción de diseño**: se reportan
  variaciones rutinarias de **±5 % en tensión y ±1 Hz en frecuencia**. Un modelo entrenado con
  supuestos europeos de estabilidad **no transfiere**; la oportunidad es justamente la robustez.
- **Japón** — red partida en **dos frecuencias** (50/60 Hz), **TEPCO Power Grid** usando **drones con
  IA** para diagnóstico de equipamiento, y electricidad industrial reportada en torno a
  **USD 0,25/kWh** por dependencia de LNG importado. Precio alto + activos envejecidos = inspección
  asistida y eficiencia tienen ROI calculable, no especulativo.
- **China** — **State Grid** opera una plataforma de orquestación con IA **a escala de ciudad** en
  tiempo real. Es la mayor referencia de despliegue del mundo y, a la vez, **el mercado menos
  accesible**: régimen estricto de registro y evaluaciones de seguridad para servicios de IA.
- ⚠️ **El gap de repos APAC sigue abierto y ahora se sabe por qué no se puede cerrar desde aquí**:
  la hipótesis del pase anterior era "están en Gitee, no en GitHub". **`gitee.com` devuelve HTTP 403
  del proxy** en este entorno, así que la hipótesis **no es testeable** con las herramientas de esta
  KB. Lo único verificado de origen APAC sigue siendo `MyEMS` (MIT, 763 ★) y
  `ronaldowzy/price_forecast` (MIT, 25 ★, forecasting de precio spot para mercados chinos). Un
  engagement en APAC que dependa de "base open source local" necesita verificación **fuera** de esta
  KB.
- **Patrón regulatorio regional**: las reglas de IA de APAC apuntan mayoritariamente a **usuarios y
  deployers**, no a desarrolladores de modelos, y lo específico del sector energético está poco
  desarrollado. Para un cliente eso significa que **la obligación cae sobre él**, no sobre el
  proveedor del modelo — argumento directo para vender gobernanza.


#### Actualización del tercer pase (2026-11-20)

- **El dato de adopción más útil del pase, y es un dato de freno**: una encuesta a operadores de red
  de **13 países** (China, Japón y Corea incluidos) encuentra que sólo **23 % usa IA en operación en
  tiempo real**, frente a **~70 % en mantenimiento de activos y planificación operativa**. La
  conclusión comercial es directa: en APAC el encargo vendible hoy es **activos y planificación**,
  no sala de control. Vender tiempo real es vender contra la evidencia.
- **Escala de demanda**: Wood Mackenzie proyecta que los datacenters impulsen un alza de **790 TWh**
  en los mercados de APAC, con 2026 como año bisagra. APAC se estima en torno a **9,45 B USD en
  2025** (~28 % del mercado global de IA en energía); Japón ~**1,66 B USD en 2026**. Cifras de
  investigación de mercado: direccionales, no exactas.
- **China**: State Grid aplica aprendizaje por refuerzo a programación y modos de operación, y el
  plan quinquenal **2026–2030** apunta explícitamente a IA para volatilidad de red y vertido
  renovable. Es el mayor desplegador y el menos accesible como cliente.
- **Japón**: la restricción es acceso a potencia de red, que se estrecha en 2026; los datacenters
  revierten una década de caída de demanda eléctrica. Mercado de derivados eléctricos en
  crecimiento rápido.
- **India**: concentración en datacenters (Hyderabad como foco) con retrasos severos de entrega de
  red; mercado spot vía **IEX** (day-ahead y term-ahead).
- **Condicionamiento regulatorio nuevo**: se reporta que **Singapur, Malasia y Corea del Sur** exigen
  a los desarrolladores de datacenter planificar **almacenamiento en baterías y vertido** junto con
  la evaluación de impacto en red; **Johor** restringió ciertos proyectos por consumo de agua. Eso
  convierte el dimensionamiento de BESS en requisito de permiso — y conecta con `PyBaMM` y `SAM`
  (ver `repos/foundations.md`).

#### Actualización del cuarto pase (2026-11-20)

**Marco regional específico de IA y energía, y es nuevo.** APEC publicó las *Policy Recommendations
on the Mutual Enhancement Between AI and Energy in the Asia-Pacific (**2026–2030**)*: **voluntarias**,
piden planificación **coordinada** de instalaciones de cómputo e infraestructura energética y
mencionan posibles *benchmarks* IA-energía. Es el único instrumento regional que trata IA y energía
como un problema conjunto en lugar de dos políticas separadas.

**Leyes de IA que ya están en vigor** (no futuras — varias fuentes las describen como pendientes y
han quedado desactualizadas):

- **Corea del Sur**: *AI Basic Act* **en vigor desde el 22 de enero de 2026**; el ministerio plantea
  2026 como **año piloto con aplicación limitada**.
- **Vietnam**: ley de IA **efectiva el 1 de marzo de 2026**, regulador Ministerio de Ciencia y
  Tecnología.
- **China**: el marco más extenso ya existente. **Indonesia**: reglas vía Regulación Presidencial.
  **Singapur**: consulta sobre guías de gestión de riesgo de IA, posible cierre a finales de 2026.

**Energía y datacenter**: **Singapur** apunta a medición avanzada **nacional en 2026**. **Tailandia**
tiene reglas en borrador para que datacenters promovidos por el **BOI** contraten directamente con
generadores renovables, con *wheeling* por la red. Análisis de IBM señala el freno estructural: buena
parte de la región depende de **monopolios de utility respaldados por el Estado**, lentos en adoptar
tarifas flexibles. **Malasia** enmarca un ecosistema cloud *"seguro y soberano"* como base de la
adopción de IA.

**Oportunidad 4 — Soberanía de datos como requisito de arquitectura, no como preferencia.** Entre la
ley coreana, las reglas indonesias, el encuadre soberano de Malasia y el marco chino, un despliegue
de IA energética multinacional en APAC necesita diseño **por jurisdicción** desde el inicio:
residencia de datos, modelos desplegables on-premise, trazabilidad local. Es trabajo de arquitectura
y de compliance, y es facturable precisamente porque no se puede resolver con un SaaS único.

**Oportunidad 5 — PPA directo para datacenter en Tailandia.** Si la regla del BOI se confirma,
habilita contratación directa datacenter↔renovable con *wheeling*. Modelar, optimizar y verificar ese
contrato es un encargo concreto, y la combinación `FlexMeasures` + `opendsm` (ambas Apache-2.0) es el
punto de partida que lo cubre.

**Oferta open source de origen APAC — medida, y es escasa.** En las once consultas de este pase, los
únicos repos energéticos de origen APAC fueron `MyEMS` (MIT, China, ya en esta KB),
`stevenjoezhang/hass-state-grid` (MIT, 72 ★, consumo de State Grid), `GeoBrain` (Apache-2.0, 88 ★,
subsuelo) y `douyimin/CIG-bench` (MIT, 66 ★). **El hueco es de oferta, no de demanda**: APAC es, según
un informe, la región que lidera la *adopción*. Para un encargo APAC se integra stack EMEA o
norteamericano; no hay base regional sobre la que construir.

#### Actualización del quinto pase (2026-11-20)

**La asimetría temporal es el argumento comercial de la región, y ahora tiene cifra.** Según la
lectura de los informes de la AIE: la capacidad de IA se construye en **1-2 años**, las mejoras de
red tardan **5-10 años**, y **la brecha es más ancha en APAC que en ninguna otra región**. Todo lo
que esta KB propone —previsión, flexibilidad, optimización de lo existente— vive dentro de esa
brecha, porque es lo único que se puede desplegar en el plazo corto.

**El dato de adopción más riguroso que esta KB ha encontrado en cinco pases.** Encuesta de la AIE a
operadores de red de **13 países**, China y Japón incluidos:

| Uso de IA | Operadores que lo aplican |
|-----------|---------------------------|
| **Operación en tiempo real** | **23 %** |
| Planificación de desarrollo de red | 54 % |
| Mantenimiento de activos y planificación operativa | ~70 % |

Leído para una propuesta: el mantenimiento y la planificación ya están adoptados —ahí se compite
contra incumbentes—, y **el tiempo real está casi vacío**. También explica por qué
`operatorfabric-core` (capa *human-in-the-loop*) importa: el salto de 54 % a 23 % es el salto de
recomendar a actuar, y ningún operador lo da sin trazabilidad.

**Demanda y mercado (fuentes de consultora, indicativas):**

- **790 TWh** de incremento atribuido a datacenters; fuera de China, **India concentra ~50 %** del
  crecimiento regional de demanda y el **Sudeste Asiático ~25 %**.
- En **Japón**, los datacenters están **revirtiendo una década de caída** de la demanda energética.
- **China:** State Grid opera IA en red; se describe una plataforma de orquestación a escala de
  ciudad que integra **previsión, *trading*, regulación y liquidación en un solo sistema operativo**.
  Advertencia recogida: la **falta de flexibilidad** de las redes chinas podría anular las ganancias
  de eficiencia de la IA.
- **India:** más de **200 millones de contadores inteligentes** aprobados bajo el RDSS; plan de Adani
  de ~100 000 M USD de infraestructura de IA anclada en renovables.
- **Japón:** TEPCO Power Grid desarrolla drones automatizados para captura 3D de equipos; Chubu
  Electric entrenó un modelo de red neuronal sobre datos de red a **30 segundos** de resolución.
- **Diseño de mercado:** licitaciones que **exigen cada vez más almacenamiento y flexibilidad** en
  2026; China despliega *Green Power Direct Connection* a escala completa; **Tailandia y Vietnam**
  avanzan marcos de PPA directo.

**El gap de repos de origen APAC se mueve, poco pero verificado.**
[`PyPSA/PyPSA-China`](https://github.com/PyPSA/PyPSA-China) es un modelo del sistema energético chino
con **licencia MIT confirmada** (declarada en README y en `LICENSES/MIT.txt`; la API de GitHub dice
`null` por el esquema REUSE). 49 ★, 15 forks, push 2026-07-14. Con `MyEMS` (MIT, 763 ★) y
`price_forecast` (MIT, 25 ★) del cuarto pase, **ya son tres piezas permisivas y verificadas** con
alcance APAC.

**Precisión obligada:** `PyPSA-China` vive bajo la organización `PyPSA`, de liderazgo europeo. Es un
modelo **de** China, no necesariamente un repo **de origen** chino. La hipótesis de que el ecosistema
local está en Gitee **sigue sin ser testeable** desde este entorno (`gitee.com` → 403, octavo pase
consecutivo). **No afirmar cobertura local en una propuesta APAC.**

**Actualización del sexto pase (2026-11-20) — aparece el programa estatal chino, y una cifra de adopción que sirve de ancla**

- **China tiene un `National Plan for AI-Energy Integration`.** Lo cita la hoja de ruta de la Comisión
  Europea al enumerar los esfuerzos estatales comparables (junto a la *Genesis mission* de EE. UU.).
  Es la primera vez que esta KB registra un **programa nacional chino específico de integración
  IA-energía**, y encaja con lo que los pases anteriores ya habían anotado sobre China usando IA para
  mejorar la eficiencia renovable. Queda pendiente de verificación primaria.
- **La cifra de adopción que conviene llevar, porque es sobria**: un documento del **ADB** (*Enabling
  AI Implementation in the Energy Sector*, junio de 2026) cita una tasa de adopción de IA del **33 %**
  en el sector energético (atribuida a datos de la IEA de 2025), y señala como causas del resto
  **política, gobernanza y estándares débiles**. En el otro extremo del mismo sector, ABB reporta que
  el **71 %** de los líderes energéticos de Asia-Pacífico ven la IA y la automatización como
  habilitadores clave de la transición. La distancia entre 71 % de intención y 33 % de adopción es el
  mercado direccionable, y es un argumento mejor que cualquier proyección de tamaño.
- **Dónde no se adopta, y coincide con las otras dos regiones**: la IEA sostiene que la adopción sigue
  **limitada en la operación de red crítica para el sistema**. Un análisis de Temasek añade el motivo
  concreto: incrustar IA en sistemas físicos exige **datos específicos de dominio e integración con
  legado**. Tercera región consecutiva en la que la barrera es integración, no modelo.
- **El desfase temporal, en su versión APAC y descrito como agudo**: la infraestructura de IA se
  construye en **1–2 años** y la ampliación de red tarda **5–10**. Es la misma tesis central de esta
  KB, y la lectura regional es que en APAC la brecha es más pronunciada.
- **Capacidad anunciada, con fuente nombrada**: modelización de ArkTerra Partners cuenta **24,2 GW**
  de capacidad de datacenter anunciada en **nueve mercados APAC** para 2025–2030. El Singapore Green
  Finance Centre, con Standard Chartered y Temasek, estima **9–15 GW** de demanda en el Sudeste
  Asiático para 2030. Son dos recortes distintos (capacidad anunciada vs. demanda estimada): no
  sumarlos ni presentarlos como la misma magnitud.
- **Regulación concreta y accionable**: **Vietnam** introdujo en **enero de 2026** una **tarifa de dos
  partes para almacenamiento en baterías**. Es el elemento de política más específico del pase para
  APAC y afecta directamente al caso de negocio de un BESS (ver la Receta 13). Los analistas añaden
  que en almacenamiento APAC la **certeza de política pesa ya más que el coste** en la decisión de
  inversión, y un informe de ERM observa que los reguladores están saliendo del molde tradicional de
  EHS.
- **Competencia instalada que hay que asumir en una propuesta**: Siemens, GE, Schneider, ABB, IBM,
  Microsoft y Enel aparecen listados como los proveedores principales de IA aplicada en energía en la
  región; el ADB, Microsoft, KPMG y Banpu NEXT son además activos institucionalmente.
- ⚠️ **El gap de repos de origen APAC sigue abierto.** Este pase no encontró ninguno nuevo. Dado que
  LATAM se cerró buscando por **nombre de framework + país** (`pypsa-` + país), la acción concreta
  para el próximo pase es aplicar la misma receta aquí: `pypsa-india`, `pypsa-vietnam`,
  `pypsa-indonesia`, `pypsa-korea`, `calliope-` y `osemosys-` con sufijo de país asiático.

#### Actualización del séptimo pase (2026-11-20): APAC dejó de ser un gap de oferta, y el dato de adopción más útil de toda la KB es de aquí

**Primera corrección: APAC no carecía de repos, esta KB carecía del término de búsqueda.** Los pases
anteriores registraron la región como delgada. Buscando por el **instrumento regulatorio local** en
lugar de por el nombre de la región aparecen cuatro repos australianos reales y verificados:

| Repo | Licencia | ★ | Qué resuelve |
|------|----------|---|--------------|
| [longzheng/open-dynamic-export](https://github.com/longzheng/open-dynamic-export) | **MIT** | 57 | Control dinámico de exportación y curtailment de inversores bajo **CSIP-AUS / SEP2 / IEEE 2030.5** |
| [bje-/NEMO](https://github.com/bje-/NEMO) | ⚠️ GPL-3.0 | 55 | Optimizador del **National Electricity Market** |
| [UNSW-CEEM/NEMSEER](https://github.com/UNSW-CEEM/NEMSEER) | ⚠️ GPL-3.0 | 39 | Pronósticos del **AEMO** para el NEM (UNSW) |
| [ethanndickson/sep2_client](https://github.com/ethanndickson/sep2_client) | Apache-2.0 | 24 | Cliente IEEE 2030.5 en Rust |

`open-dynamic-export` es el accionable: **MIT**, mantenido, y atado al régimen de conexión
**obligatorio** en Australia. Una propuesta de agregación de DER en Australia ya no empieza de cero.

**Segunda, y el dato más valioso que este pase aporta a toda la KB: la IEA midió el hueco agéntico.**
Una encuesta de la **IEA a operadores de red de 13 países** —China y Japón incluidos— encuentra:

- **23 %** usa IA para **operación en tiempo real**
- **~70 %** la usa para **mantenimiento de activos y planificación de la operación**

Esto coincide exactamente con lo que esta KB medía contando repos: no hay agente de operación de red
proponible, y sí hay una capa madura de mantenimiento, forecasting y planificación. **El trabajo
vendible hoy está en el 70 %, no en el 23 %.** Usar este dato para reencuadrar cualquier conversación
en la que el cliente pida "autonomía": la industria entera está en el otro lado.

**Dimensión de la demanda:**

| Hecho | Cifra | Fuente |
|-------|-------|--------|
| Inversión anual en red de **China e India** | **> 300 000 M USD para 2030** | Bloomberg, vía DWS APAC CIO View |
| Crecimiento de demanda por datacenters en Asia-Pacífico | **790 TWh** | Wood Mackenzie, perspectiva 2026 |
| Participación de **India** en el crecimiento fuera de China | **~la mitad** | Wood Mackenzie |
| Datacenters en **Japón** | revierten **una década** de caída de demanda eléctrica | Wood Mackenzie |
| Plan de **Adani** (India) | **100 000 M USD**, hub de IA anclado en renovables | cobertura sectorial |

**Players con despliegue real, que son el precedente citable de la región:**

- **State Grid Corporation of China** construyó una plataforma de IA a escala de ciudad que integra
  **forecasting, trading, regulación y liquidación**, y usa IA para gestión de red en tiempo real. Es
  el despliegue más ambicioso del mundo en esta categoría.
- **TEPCO Power Grid** (Japón) desarrolla drones que recogen datos 3D de equipamiento.
- **Chubu Electric** (Japón) entrenó un modelo de red neuronal sobre datos de red de **30 segundos**.

**Oportunidad, y el límite que hay que decir en voz alta.** Las licitaciones nuevas de la región
exigen cada vez más **almacenamiento y flexibilidad de red** (Wood Mackenzie 2026) — ese es el encaje
de las recetas de BESS y flexibilidad. ⚠️ Pero expertos advierten que la **flexibilidad limitada de la
red china** podría anular las ganancias de eficiencia que la IA prometa: en China el cuello de botella
es físico, no algorítmico. Proponer optimización de despacho allí sin verificar la flexibilidad
disponible es proponer un resultado que la red no puede ejecutar.

⚠️ **Gap de este pase, declarado explícitamente:** las búsquedas no devolvieron **detalle regulatorio
concreto de China, India ni Japón** sobre IA en energía. Hay cifras de inversión y casos de
despliegue, pero no el equivalente de la orden de la FERC o de COM/2026/501. No se puede construir un
argumento de cumplimiento para esos tres países con lo que hay hoy en esta KB. Es un hueco de
investigación, no una ausencia de regulación.


#### Actualización del octavo pase (2026-11-20): el regulador deja de dar acceso y empieza a pedir contrapartida

- **Magnitud, con dos mediciones concordantes**: Wood Mackenzie (junio de 2026) cifra en más de
  **32 GW** la capacidad de datacenter planificada en más de **1.150 proyectos** presionando las
  redes de la región, y sostiene que **la disponibilidad de red es la restricción definitoria** del
  crecimiento. Oxford Economics reporta que el *pipeline* de desarrollo regional alcanzó un récord de
  **26,5 GW en el primer semestre de 2026**. Dos casas distintas, mismo orden de magnitud.
- **El giro regulatorio, y es el dato más accionable del pase para APAC**: los reguladores de la
  región se están alejando de los acuerdos tradicionales de utility hacia marcos que exigen a los
  datacenters **compartir responsabilidad** por fiabilidad, flexibilidad y descarbonización de la
  red. Wood Mackenzie agrupa las medidas en **cuatro categorías**, y conviene usarlas como checklist
  de propuesta:

  | Categoría de medida | Qué exige | Entregable que genera |
  |---------------------|-----------|----------------------|
  | **Acceso condicional** | La conexión se concede contra compromisos | Expediente de compromisos y su verificación |
  | **Diversificación geográfica** | Llevar el proyecto a donde hay red | Análisis locacional y de sitio |
  | **Requisitos de soporte a la red** | Flexibilidad, respuesta de demanda, almacenamiento | Diseño y operación de flexibilidad (*Receta 4*) |
  | **Controles de capacidad** | Topes y escalonamiento de la carga | Plan de rampa y modelado de escenarios |

- **Australia es el caso más avanzado**: el marco nacional obligaría a los grandes operadores a
  **financiar su propia generación y los costes de conexión**, e impondría estándares obligatorios de
  eficiencia energética y conservación de agua. JLL añade que la legislación esperada exigiría que
  los desarrolladores **garanticen generación renovable nueva que iguale la capacidad adicional**.
  ⚠️ Parte del detalle viene de un solo medio: verificar antes de apoyarse en ello. Es coherente, eso
  sí, con que Australia sea también la **única jurisdicción APAC con repos abiertos de su norma de
  conexión** (`CSIP-AUS`, `IEEE 2030.5`, `open-dynamic-export` MIT, `sep2_client` Apache-2.0).
- **El resto de mercados también aprieta**: en **Japón, India y Corea del Sur** los gobiernos empezaron
  a dirigir el desarrollo de datacenters hacia regiones con mejor disponibilidad de red y suministro
  más bajo en carbono. La actividad de protesta se extiende desde Corea del Sur hacia **Japón,
  Malasia, Indonesia e India**: es riesgo de licencia social, igual que en LATAM.
- **Efecto competitivo que conviene nombrar en una propuesta**: los requisitos de eficiencia, compra
  de renovable y evaluación de impacto en red **elevan la barrera de entrada y favorecen a los
  operadores grandes y bien capitalizados**. Y los inversores tratan ya el **estado de red y la
  ubicación como primer punto de *due diligence*** en mercados eléctricos liberalizados. Eso define
  el comprador: operadores grandes e inversores, no desarrolladores pequeños.
- **Infraestructura regional de largo plazo**: la **Pan-Asia Power Grid Initiative** del Banco
  Asiático de Desarrollo permitiría exportar electricidad entre países con exceso de solar, viento e
  hidro mediante redes de transmisión interconectadas, acompañada de un **Asia-Pacific Digital
  Highway** de 20.000 M USD para corredores de fibra, cables submarinos, satélite y datacenters
  regionales. ⚠️ Es **propuesta, no programa en operación**: no construir un caso de negocio sobre
  ella.

**Players nombrados en las fuentes de este pase**: Wood Mackenzie (analista Xiaonan Feng), JLL (James
Cameron, *APAC energy advisory*), Oxford Economics con AEMO, y el Banco Asiático de Desarrollo. Los
hiperescaladores invierten en Singapur, Malasia, Indonesia, Tailandia y Filipinas.


#### Noveno pase (2026-11-20) — T5 confirmado con los países asignados, y el instrumento multilateral que faltaba

**T5 de esta KB decía "tres regímenes divergentes". Este pase los asigna país por país**, que es lo
que hacía falta para elegir jurisdicción en un SoW (fuente: panorama regulatorio APAC de Latham &
Watkins):

| Régimen | Países | Qué implica para un proyecto |
|---------|--------|------------------------------|
| **Vinculante basado en riesgo** | **Corea del Sur**, **Vietnam** | Hay obligación formal: el expediente de conformidad es entregable |
| **Normas dirigidas (targeted)** | **China** | Obligación por caso de uso concreto, no marco horizontal |
| **Voluntario, basado en principios** | **Japón**, **Singapur**, **Australia** | No hay expediente obligatorio: el argumento es de gobernanza, no de cumplimiento |

- **Corea**: la **AI Basic Act** es descrita como **la primera ley integral de IA plenamente
  operativa de la región**, en vigor el **22 de enero de 2026**. ⚠️ Las fuentes discrepan sobre el
  día exacto de enero: verificar contra el texto oficial antes de citar la fecha en un contrato.
- **Vietnam**: ley de IA basada en riesgo con efecto el **1 de marzo de 2026**, y una **resolución
  energética 2026-2030** con mecanismos especiales para desatascar cuellos de botella históricos.
- **Indonesia**: regulación nacional de IA aún en elaboración según la fuente consultada.
- **Tailandia**: borrador de reglas que permitirían a los datacenters **contratar directamente con
  generadores renovables** — es el mismo instrumento de "acceso condicional" que T37 ya identificó
  como convergencia de las cuatro regiones.
- **APEC** publicó **Recomendaciones de Política sobre el Refuerzo Mutuo entre IA y Energía en
  Asia-Pacífico (2026-2030)**: **voluntarias**, piden alinear los planes de infraestructura de IA
  con los planes energéticos nacionales y mencionan posibles **benchmarks voluntarios IA-energía**.
  Es el primer instrumento multilateral específico IA-energía que registra esta KB.
- **Estructura de mercado (IBM)**: buena parte de la región depende de **monopolios de utility con
  respaldo estatal**, lentos para adoptar **tarifas flexibles** — el freno a cualquier producto de
  flexibilidad no es técnico, es tarifario. Hubs nombrados: **Singapur, India, Malasia**.
- **Soberanía de dato**: Malasia enmarca un ecosistema de nube **"seguro y soberano"** como base de
  su adopción de IA; se espera que la **localización de datos** siga siendo prioridad regional.
- Un informe de mercado sostiene que **APAC lidera la adopción** (openPR). Dato de adopción, no de
  tamaño (T8).

**Oferta de origen APAC añadida este pase**, que es lo que permite responder un engagement de la
región con código de la región: **`Ninemilo/OpenVigil`** (Apache-2.0, 180 ★) —la plataforma agéntica
de O&M eólico, con proveedores de modelo **SiliconFlow / Alibaba Bailian / DeepSeek**—,
**`waiwera/waiwera`** (LGPL-3.0, simulador geotérmico, Nueva Zelanda, push de hoy) y
**`kinverarity1/lasio`** (MIT, registros de pozo LAS, Australia).


### Actualización del décimo pase (2026-11-20) — APAC

**Contexto regulatorio nuevo. ⚠️ `apec.org` no resuelve desde este entorno** (ver **T49**): lo de
abajo es concordancia de fuentes secundarias.

- **La reunión ministerial de energía de APEC de 2026 respaldó recomendaciones de política que
  vinculan IA y energía**, y encargó a su **Energy Working Group** la creación de un **grupo de
  trabajo específico**. Los ministros instaron además a **coordinar la planificación de
  infraestructura energética y de cómputo** y a adoptar herramientas de IA para la **operación de
  sistemas eléctricos**. Es el primer instrumento multilateral de esta KB que pide explícitamente IA
  *en la operación* —justo la categoría donde esta KB lleva **seis ceros consecutivos** de oferta
  abierta proponible. Demanda institucional declarada contra oferta medida en cero: eso es alcance.
- **Singapur aprobó su *Digital Infrastructure Bill* el 7 de octubre de 2026**: licenciamiento
  obligatorio para datacenters grandes, con **referencias de eficiencia energética**. Los detalles de
  ejecución siguen pendientes. Es el régimen de **acceso condicional** que T37 describe, ahora con
  fecha de aprobación.
- **Tailandia habría pausado la aprobación de nuevos proyectos de datacenter** mientras redacta
  normas nacionales. Un freno administrativo es, para un cliente, un problema de *cronograma de
  conexión*, que es exactamente lo que un estudio de interconexión resuelve.
- **Corea del Sur: la *AI Basic Act* está en vigor desde el 22 de enero de 2026.** Japón sigue
  promoviendo IA **sin sanciones**. Las fuentes **discrepan** sobre qué países tienen estatuto
  vinculante (una lista incluye a Taiwán y Vietnam; otra deja a India sin ley alguna): tratar el
  estado país por país como **no asentado** y verificarlo en fuente primaria antes de comprometer
  cumplimiento.
- **Malasia: el build-out de Johor iría camino de ~1 GW a finales de 2026** (fuente secundaria).
  Combinado con la pausa tailandesa y el licenciamiento singapurense, el mapa APAC de carga de
  datacenter se está redibujando por **regulación**, no por demanda.

**Nota de oferta, sin cambios en este pase.** Las ~125 piezas institucionales encontradas son de
origen **norteamericano** (EPRI, GPA, Sandia) y las de calor de distrito, **europeas**. **Este pase
no encontró oferta nueva de origen APAC.** Se registra explícitamente como pase sin hallazgo
regional, no como cobertura: la credencial APAC verificable sigue siendo la del séptimo pase
—`open-dynamic-export` **MIT**, `sep2_client` Apache-2.0, `NEMSEER` y `NEMO` GPL-3.0, vía el
vocabulario **CSIP-AUS**— más `MyEMS` (MIT, origen China) y los proveedores de modelo de `OpenVigil`
(SiliconFlow, Alibaba Bailian, DeepSeek) del noveno pase.

**Precisión de vocabulario útil para APAC y NA a la vez, hallada en este pase:** la familia de normas
de conexión de DER se busca por **el nombre de la norma local** (T36) y los nombres son distintos en
cada región pero **comparten el estándar base IEEE 2030.5**: `CSIP-AUS` en Australia, `IEEE 2030.5`
en Norteamérica (cliente de referencia de EPRI, BSD-3, 96 ★). Buscar `CSIP` a secas devuelve clientes
**SIP de telefonía**.



### Actualización del undécimo pase (2026-11-20) — APAC

**APAC es donde el crecimiento de demanda es físico y donde la regulación ya obliga al centro de
datos a gestionar su propio impacto de red.**

- **Magnitud:** Wood Mackenzie proyecta un aumento de la demanda eléctrica global de **920 TWh en
  2026**, con **Asia-Pacífico aportando el grueso** del incremento (una fuente titula la cifra
  regional en **790 TWh**; se registran las dos, con la discrepancia a la vista).
- **China — el único caso de orquestación de red a escala de ciudad:** **State Grid** opera una
  plataforma de orquestación con IA que gestiona la red en tiempo real con foco en operación
  flexible y baja en carbono. En política, la iniciativa **"AI Plus"** sitúa la IA como herramienta de
  transformación económica incluida la energía, y el **Plan Quinquenal 2026-2030** apunta
  explícitamente a IA para **volatilidad de red y vertido de renovable**. Es la referencia global de
  IA aplicada a operación, y es de un operador estatal.
- **Japón:** foco en resiliencia de red, infraestructura inteligente y eficiencia. Los centros de
  datos están **revirtiendo por sí solos la tendencia de caída de demanda** eléctrica. Su mercado de
  futuros eléctricos se describe como el de derivados de electricidad de mayor crecimiento del mundo
  — base para casos de *trading* y cobertura. La **AI Promotion Act** es de corte promocional y, según
  fuente secundaria, **sin penalizaciones explícitas**.
- **India:** el límite no es la ambición sino la **entrega de red**: el objetivo de duplicar capacidad
  proyectada para el final del próximo ejercicio fiscal choca con retrasos severos de red. El
  mercado **IEX** opera *day-ahead* y *term-ahead*. Adopción empresarial citable: **Tata Power** con
  despliegue de Databricks en operaciones de renovable y red inteligente.
- **Regulación que crea trabajo, y es el dato más accionable:** **Singapur, Malasia y Corea del Sur**
  exigen a los promotores de centros de datos presentar **planes de almacenamiento en baterías y de
  gestión de curtailment junto con evaluaciones de impacto de red**. En **Johor** hay prohibición de
  construcción de instalaciones grandes por tensión hídrica.

**Oportunidad concreta:** el requisito regulatorio "evaluación de impacto de red + plan de BESS +
gestión de curtailment" es un **entregable técnico-documental repetible** por jurisdicción, y la KB
tiene con qué hacerlo: `pandapower`/`powsybl` para el estudio de red, el clúster de almacenamiento del
pase 10 (`snl-quest` BSD-3, `StorageVET`/`DER-VET` BSD-3) para el dimensionado y valoración del BESS,
y `HELICS` (BSD-3, nuevo en este pase) para acoplar los simuladores del estudio.

⚠️ Las cifras de tamaño de mercado APAC siguen divergiendo (una fuente da **9,45 B USD en 2025**,
otras bastante más). Citar la regulación y la demanda física, no el tamaño.

### Actualización del duodécimo pase (2026-11-20) — APAC

**El hallazgo de este pase en APAC no es regulatorio: es que la región tenía un ecosistema de código
abierto completo que esta KB no había visto. Australia pasa de 2 repos a más de 30, y el motivo de la
ceguera era el vocabulario — se nombran por el instrumento regulatorio local (`ISP` = Integrated
System Plan) y por el centro universitario (`CEEM`), no por el sector.**

#### El cuadro regulatorio, con los cuatro regímenes separados

- **Corea del Sur — el más duro y ya en vigor.** La **AI Basic Act** entró en vigor en **enero de
  2026** y es descrita como la primera legislación nacional integral de IA del mundo. Es el régimen
  que impone más carga de cumplimiento de la región.
- **China — el más estricto en contenido y registro.** Registro obligatorio, etiquetado de contenido
  y sanciones de hasta **50 millones de CNY**. Más de **550 servicios de IA generativa registrados a
  mediados de 2026**. En energía, **State Grid China** ya usa IA para reconocimiento de imagen y voz
  en gestión de activos, e IA generativa para detección de faltas — es el operador más avanzado del
  mundo en despliegue real, y no publica código.
- **Japón — *soft law* deliberado.** La **AI Promotion Act** (aprobada el 28 de mayo de 2025, en
  vigor el 4 de junio de 2025) es una ley marco **sin sanciones**. En energía, Japón anunció planes
  de **reubicar centros de datos junto a emplazamientos de eólica marina y nuclear**.
- **India — sin ley específica.** Guía nacional de gobernanza de IA de **noviembre de 2025** del
  MeitY, y **incentivos fiscales a datacenter en el presupuesto de 2026**.

#### La restricción física, que en esta región manda sobre la regulatoria

- **Esperas de conexión de red de 5 a 10 años** en muchas jurisdicciones de la región; las
  limitaciones de red alargan los plazos de desarrollo **varios años** en los mercados clave.
- **India, calidad de suministro:** la red varía **±5 % en tensión y ±1 Hz en frecuencia de forma
  rutinaria**. Consecuencia directa de diseño: cualquier carga sensible necesita acondicionamiento
  propio, y **Reliance Industries está construyendo plantas de generación cautiva** para su
  infraestructura de IA — lo que **fragmenta la red** y crea el problema de coordinación que luego
  hay que resolver.

**Cómo vender aquí, y es distinto de las otras regiones:** en North America y EMEA el gancho es el
**cumplimiento** (orden de la FERC, esquema de calificación de la UE). En APAC el gancho es la
**restricción física** — conexión, calidad de suministro, generación cautiva. La propuesta que entra
es la que reduce el plazo de conexión o sustituye red por flexibilidad, no la que produce un
expediente.

#### Lado open source: Australia es ahora la región mejor cubierta de APAC

- **`Open-ISP`** reimplementa en abierto la metodología del **Integrated System Plan de AEMO** —que
  AEMO **no publica**—: `ISPyPSA` (31 ★, push el día de este pase), `isp-trace-parser`,
  `isp-workbook-parser` (lee el **IASR** desde los Excel de AEMO). **Los tres GPL-3.0.**
- **`UNSW-CEEM`** (29 repos barridos) es de hecho el proveedor de datos abiertos del NEM:
  **`NEMOSIS`** (113 ★, GPL-3.0-or-later — la API decía `NOASSERTION`, ver T31), **`NEMSEER`**
  (GPL-3.0, pronósticos), **`nempy`** (71 ★, **BSD-3**, procedimiento de despacho), **`NEMED`**
  (**BSD-3**, emisiones), **`DER_disturbance_analysis`** (**MIT**).
- ⚠️ **La frontera de licencia es la decisión de arquitectura de cualquier proyecto australiano:**
  copyleft en la **capa de datos** (inevitable: no hay producto del NEM que no pase por `NEMOSIS`),
  permisivo en la **capa de modelo**. Aislar GPL tras un servicio separado y embeber sólo `nempy` y
  `NEMED`. Ver **T32** y **Receta 31**.
- **`UNSW-CEEM/Pacific_Islands_Energy_Balance`** es el único activo de esta KB que cubre los países
  insulares del Pacífico — **sin licencia declarada**, por tanto bloqueado, pero vale saber que
  existe.
- **Gaps declarados, con nombre:** **cero repos institucionales de Grid-India, AIST (Japón) y KEPCO
  (Corea).** De India sólo hay proyectos comunitarios de un autor
  (`randomaban-beep/india-power-demand-pipeline`, MIT, ingiere informes diarios y telemetría SCADA de
  Grid-India con ERA5; `carobashok/grid-india`, desde los PDF del NLDC). **No se encontró evidencia
  alguna de publicación de código por AIST ni por KEPCO** — se declara en vez de dejarlo en silencio.
  **State Grid China** despliega IA a gran escala y **no publica**: el mayor asimétrico de la región
  entre capacidad y apertura.

#### Actualización del decimotercer pase (2026-11-20)

**Tamaños de mercado nacionales (estimaciones de consultora, baja confianza).** Se registran porque
la KB no tenía cifra por país en APAC, con la advertencia habitual de este archivo —las consultoras
no concuerdan entre sí y estas cifras no están corroboradas por una segunda fuente independiente:

| País | IA en energía 2025 | 2026 (proyectado) |
|------|--------------------|-------------------|
| Japón | ~USD 1,31 B | ~USD 1,66 B |
| India | ~USD 1,19 B | ~USD 1,52 B |

⚠️ **Usar la forma, no el número**: ambos mercados crecen ~27 % interanual según la misma fuente, y
China sigue descrita como el mayor mercado de la región. Para una propuesta sirve el orden de
magnitud ("mercado nacional de mil millones de dólares, creciendo a dos dígitos altos"), no el decimal.

**Restricción estructural de Japón que cambia el diseño técnico:** la red japonesa está
**fragmentada y opera a dos frecuencias distintas** (50 Hz / 60 Hz). No es una curiosidad: significa
que un modelo de optimización o un agente de balance entrenado sobre un área **no se transfiere** a
la otra sin re-parametrizar, y que la interconexión entre áreas es un recurso escaso y caro. Cualquier
propuesta de "optimización nacional" en Japón que no nombre esta restricción se delata como genérica.
Utilities como **Chubu Electric** ya operan sistemas propios de IA para operación de red.

**India — los dos anclajes de política que dan presupuesto:** la **National Smart Grid Mission** y el
objetivo nacional de **500 GW de capacidad no fósil para 2030**. El crecimiento está acoplado a
**datacenters + renovables** (el plan de ~USD 100 B de Adani se presenta como ancla de infraestructura
de IA sobre energía renovable). La restricción declarada por las propias fuentes: **madurez desigual
de la red y huecos de infraestructura digital** — es decir, en India el trabajo previo a cualquier
agente es de **datos e instrumentación**, no de modelo.

**China:** la IA en energía está tratada como **prioridad estratégica nacional** con financiación
central para redes inteligentes e integración de renovables en el marco del **14.º Plan Quinquenal**.
Se mantiene lo que la KB ya registraba de las reglas de la NDRC/NEA.

📄 **Fuente primaria disponible y no leída (tarea concreta para el próximo pase):** la IEA publica
**"Energy and AI in East Asia"** (`iea.blob.core.windows.net`). Es un informe de agencia
intergubernamental, no de consultora — **la mejor fuente de esta región que esta KB tiene
identificada y aún no ha abierto**. Debería ser la primera lectura del próximo pase de APAC, por
delante de cualquier búsqueda nueva.

### Actualización del decimocuarto pase (2026-11-21) — APAC

**El gap regulatorio de APAC se cierra parcialmente, y con dos instrumentos fechados y de país.**
Los pases 12 y 13 registraron "cero texto regulatorio de nivel país alcanzable" en APAC y lo
anotaron como **no establecido, no como cobertura**. Ese cero se rompe:

| País | Instrumento | Fecha | Qué hace |
|------|-------------|-------|----------|
| **Vietnam** | **Tarifa de dos partes para almacenamiento en baterías** | **enero de 2026** | Separa **cargo por capacidad** y **cargo por energía** |
| **India** | **CEA Cyber Security in Power Sector Regulations, 2026** | 2026 | Regulación de ciberseguridad del sector eléctrico; existe *crosswalk* abierto a NIST CSF 2.0 |

Dos observaciones de método sobre **cómo** aparecieron, porque las dos son reutilizables:

1. La tarifa vietnamita apareció en prensa sectorial de **almacenamiento**, no en búsquedas de
   "regulación IA energía". **La regulación que importa para un proyecto de flexibilidad no se
   publica bajo la etiqueta "IA".** Se publica como tarifa, como código de red o como norma de
   ciberseguridad.
2. La regulación india apareció **dentro de GitHub**, en
   [`Johnbjoseph-cybersec/india-ot-regulation-crosswalk`](https://github.com/Johnbjoseph-cybersec/india-ot-regulation-crosswalk)
   (MIT) — un repo que **mapea la norma del CEA contra NIST CSF 2.0**. Es la primera vez en esta KB
   que **el canal que sí resuelve (GitHub) entrega texto regulatorio** que el canal web no entregaba.
   **Regla nueva: cuando el lado demanda no resuelve, buscar la norma como artefacto de cumplimiento
   en GitHub** (`crosswalk`, `mapping`, `checklist`, `compliance`), no sólo como documento.

#### La restricción estructural de la región, ahora desde fuente primaria y generalizada

La KB venía sosteniendo, a partir de Japón, que la **fragmentación de red** impide que los modelos
se transfieran entre áreas (el caso de las **dos frecuencias** japonesas). El informe **IEA "Energy
and AI in East Asia"** (anunciado **7-abr-2026**) lo eleva a rasgo **de toda la región**: *la falta
de interconexiones transfronterizas en East Asia* implica que la IA debe resolver la gestión del
sistema **dentro de cada país**.

**Eso deja de ser una curiosidad japonesa y pasa a ser la tesis de entrada en APAC:** en esta región
**no se vende una plataforma regional**, se vende **un despliegue por país**, porque el sistema
eléctrico no está acoplado. Es un argumento que sube el precio del proyecto y a la vez lo hace
defendible, y conviene decirlo literalmente en una propuesta.

Otras cifras del informe, todas snippet-sourced:

- El consumo eléctrico de los **datacenters de la región se espera que **más que se duplique**.
- **~6 de cada 10 chips** del mundo (GPU o CPU) se fabrican en la región: APAC es a la vez **demanda
  de electricidad y cuello de botella del suministro global de silicio**.
- Uso principal de IA identificado: **integración de renovables variables** (solar y eólica).
- Japón, Corea, China y Chinese Taipei tienen **objetivos de net zero** declarados.

#### El dato de adopción, y confirma el cero más persistente de esta KB desde el lado demanda

Presentación del **ADB** — *Enabling AI Implementation in the Energy Sector* (Asia Clean Energy
Forum, jun-2026):

- **33 % de adopción de IA** en el sector energético (atribuido a IEA, 2025).
- Causas del hueco: **falta de política, gobernanza y estándares**, y disponibilidad limitada de datos.
- **71 % de los pilotos se estancan** antes de producción (atribuido a McKinsey, 2025).
- La IEA añade la frase que importa: **la adopción de IA sigue siendo limitada en la operación de red
  crítica para el sistema**, aun donde el valor potencial es claro.

Esa última línea es **confirmación independiente y desde el lado institucional** del cero que esta
KB midió siete u ocho pases contando repos: no es que no se hayan encontrado los agentes de
operación de red — **es que la operación de red es donde la IA todavía no ha entrado**, y lo dice la
IEA. Cuando un cliente pregunte *"¿por qué no hay agentes de red open source?"*, hay ahora dos
mediciones independientes, una de oferta (GitHub) y una de demanda (IEA), que apuntan al mismo sitio.

- **ArkTerra Partners**: **24,2 GW** de capacidad de datacenter anunciada en **nueve mercados APAC**
  para 2025-2030, con el aviso de que **sin almacenamiento de larga duración** ese pipeline arriesga
  consolidar suministro respaldado por fósiles.

#### Lado open source: dos repos de origen APAC nuevos

- [`mesmo-dev/mesmo`](https://github.com/mesmo-dev/mesmo) — **MIT** (byte-read, 1.099 B), 67 ★ /
  17 forks / 15 issues. *Multi-Energy System Modeling and Optimization*. Origen **TUMCREATE
  (Singapur)**, según el copyright del propio `LICENSE`. ⚠️ **Sin push desde 2024-09-03**: es
  referencia de modelado multi-vector, no base viva.
- [`172629438/loomgrid`](https://github.com/172629438/loomgrid) — **MIT** (byte-read, 1.078 B), 2 ★.
  Dimensionamiento de almacenamiento comercial e industrial (C&I), descripción bilingüe
  chino/inglés. Origen **China**. Tracción nula: se registra por procedencia, no se recomienda.

⚠️ **Instrumento:** `iea.blob.core.windows.net` **no resuelve** desde este entorno (sexto host
primario confirmado muerto). El PDF del informe East Asia está **localizado pero no leído**: el open
item del pase 13 pasa de *"identificado, no leído"* a *"identificado, ilegible desde este entorno,
contenido snippet-sourced"*. **No es cobertura; es un gap con el límite medido.**


#### Actualización del decimoquinto pase (2026-11-21) — APAC

**El *open item* más antiguo de esta KB queda parcialmente cerrado, y el número que entrega es el
más importante de toda la serie para la capa agéntica.** El informe de la IEA **"Energy and AI in
East Asia"** —identificado pero sin leer desde el pase 13— sigue **sin poder leerse byte a byte**
(`iea.blob.core.windows.net` **no resuelve** desde este entorno; es otro host primario muerto
confirmado). Pero sus cifras llegaron por snippet de la propia comunicación de la IEA y de cobertura
secundaria:

> **Sólo el 23% de los operadores de red de Asia Oriental usa IA en operación en tiempo real,
> frente al 54% que la usa en planificación del desarrollo de la red.** La IEA atribuye la
> diferencia a **preocupaciones de fiabilidad**: muchos operadores **evitan deliberadamente** el uso
> en tiempo real.

**Por qué esto reorienta la propuesta en APAC.** La KB venía imponiendo la restricción de
arquitectura por criterio propio; el pase 14 la encontró publicada por NERC. Este dato la mide
**desde el lado de la demanda y con dos cifras comparables**: el mercado ya eligió, y eligió
planificación por más del doble. La consecuencia es direccional y se puede decir sin matizar: **en
APAC se vende agente de planificación, estudio y desarrollo de red; no agente de control en tiempo
real.** Y el 23% no es inmadurez del cliente a la que convencer — **es su política de riesgo**, que
coincide con la del regulador de NA. Discutirla es perder la reunión.

**Resto de lo que entrega el informe** (todo por snippet, ⚠️ sin lectura directa):

- Publicado en **abril de 2026**. Se reporta coproducción con el **Korea Energy Economics
  Institute** ⚠️ sin verificar.
- El consumo eléctrico de los centros de datos de la región **se espera que más que se duplique**.
- **Casi 6 de cada 10 chips** del mundo —GPU o CPU— se fabrican en la región: la exposición de APAC
  a la IA es **industrial además de eléctrica**.
- **KEPCO** (Corea, estatal) está desarrollando un modelo de IA para **optimización de red**: un
  incumbente regional con nombre, es decir un competidor y a la vez un comprador potencial de capa.
- **La falta de interconexiones transfronterizas** en Asia Oriental hace que el valor de la IA sea
  **intra-país**. Esto **generaliza a toda la región** lo que la KB tenía medido sólo para Japón (las
  dos frecuencias de red, pases 13–14): **los modelos no transfieren entre países**, y por tanto
  **se vende despliegue país por país, nunca una plataforma regional**.

**El gap regulatorio de APAC se cierra con un instrumento vinculante y fechado** —era el déficit
admitido de la región durante varios pases:

- **Corea del Sur** tiene el marco más duro de la región: la *Framework Act on the Development of
  Artificial Intelligence and the Creation of a Foundation for Trust* (**"AI Basic Act"**) **entró
  en vigor el 22 de enero de 2026**. Obliga a quien provee IA **de alto impacto** o generativa a
  **notificar al usuario con antelación** y a **etiquetar las salidas generativas**. Si la IA de red
  se lee como de alto impacto, **es el primer deber con forma de expediente de toda APAC** — y
  Corea es además donde está KEPCO.
- **Japón**: la *AI Promotion Act* sigue siendo de mano ligera. El **segundo AI Basic Plan** se
  aprobó en **julio de 2026**, pero es **documento de estrategia, no ley**.
- **India**: en **julio de 2026** el gobierno señaló que puede ir a **legislación de IA dedicada**,
  con modelo **basado en riesgo** esperado. Su presupuesto 2026 adoptó **incentivos fiscales para
  centros de datos**. ⚠️ Las fuentes se contradicen sobre el estado actual: una dice que no hay ley
  dedicada, otra reporta el giro. Registrar como **en transición**, no como régimen.
- Restricción física citable: las **esperas de conexión a red llegan a 5–10 años** en muchos
  mercados.

⚠️ **Lo que sigue sin establecerse:** no se encontró **ninguna regla específica de IA en sistemas de
energía** en Japón ni en Corea. La regulación que existe es **transversal de IA**, no sectorial
eléctrica. Eso es un hueco de conocimiento declarado, no cobertura.

**La oferta de origen APAC se mueve por segunda vez, ahora con licencia leída byte a byte:**
[`ruikelyu/Real-time-operation-strategy-of-virtual-power-plants`](https://github.com/ruikelyu/Real-time-operation-strategy-of-virtual-power-plants)
(MIT, 65 ★, push 2026-11-08) y
[`ronaldowzy/price_forecast`](https://github.com/ronaldowzy/price_forecast) (MIT, 25 ★, mercados
eléctricos de China). Sigue siendo una capa delgada y académica, pero el "cero de oferta APAC" ya no
se puede escribir.

### Actualización del pase 16 (2026-11-24) — APAC

**La región pasa de un instrumento vinculante a dos, y uno nombra al sector energético en su texto.**

- **Corea — AI Framework Act (AI Basic Act), en vigor 22-ene-2026.** Novedad de este pase sobre lo
  registrado en el pase 15: **obliga a desarrolladores y a implementadores (*deployers*)**, y los
  sectores que enumera incluyen **energía**, agua potable, salud y nuclear. **La energía está
  nombrada.** Corea es además donde **KEPCO** construye su propia IA de optimización de red.
- **Vietnam — primera ley de IA, en vigor 1-mar-2026**, basada en riesgo, con **decreto de
  implementación del 30-abr-2026**. Más la **Resolución 253/2025/QH15**, con mecanismos especiales
  para el desarrollo energético nacional **2026-2030**: ley de IA y política energética avanzando en
  paralelo en el mismo país.
- **China:** el marco más extenso vigente, por capas (recomendación algorítmica, *deepfakes*, IA
  generativa).
- **Indonesia:** hoja de ruta nacional de IA como Reglamento Presidencial, **pendiente**, esperada
  en el primer semestre de 2026.
- **Singapur:** MAS en consulta sobre **AI Risk Management Guidelines**; objetivo de **medición
  avanzada nacional en 2026**.
- **Australia:** la **AEMC** tiene regla de **medidores inteligentes universales en el NEM para
  2030** y está revisando cómo los datos de la era IA pueden sostener el sistema energético.
- **Tailandia:** borrador de reglas de centros de datos que permitiría a los promovidos por el **BOI
  contratar directamente con generadores renovables**, con transporte por la red (*wheeling*).

> **Matiz que se vende, y hay que mantenerlo exacto.** **Sigue sin existir norma de IA específica del
> sector energético en Japón o Corea.** Lo que hay es **ley transversal de IA que nombra la energía
> como sector cubierto**. La obligación llega por la vía horizontal: el expediente se construye
> contra la ley de IA del país, **no** contra el regulador eléctrico. Esa distinción es el encuadre
> correcto de una propuesta de cumplimiento en la región.

**Capa blanda regional, nueva.** **APEC AI Initiative (2026-2030)**, adoptada en la Declaración de
Líderes de **Gyeongju (2025)**. Los **ministros de Energía** reunidos en **Pekín** bajo la
presidencia china de 2026 respaldaron recomendaciones de cooperación IA-energía, con **tres hojas de
ruta de consenso hasta 2030**, y encargaron al **Energy Working Group** crear un grupo dedicado a IA
y energía. Metas reafirmadas: **duplicar la cuota de renovables respecto de 2010 para 2030** y
**-45 % de intensidad energética respecto de 2005 para 2035**. En **abril de 2026** el foro
**EGNRET** reunió siete economías APEC con **APERC, IEA e IRENA** sobre IA en **pronóstico,
optimización de red y energía inteligente**.
⚠️ Texto completo de las recomendaciones **no localizado**; fecha exacta de la reunión de Pekín y
contenido de las hojas de ruta **sin confirmar** (ítem 16-R3).

**La restricción física se reconfirma, con la misma magnitud.** **IBM**: la infraestructura de IA se
construye en **1-2 años** y las mejoras de red tardan **5-10 años**, desajuste que describe como
**agudo en APAC** — coincide con los «5-10 años de cola de conexión» que esta KB registró en el
pase 15 por otra fuente.

**Oportunidad concreta:**
1. **Agente de planificación, nunca de tiempo real** (receta 52, sin cambios): sigue siendo la
   lectura correcta, y el 23 % frente al 54 % del pase 15 sigue siendo el número que lo sostiene.
2. **Expediente de notificación previa y etiquetado** para Corea (alto impacto y IA generativa) y
   **expediente de riesgo** para Vietnam: **dos jurisdicciones con fecha y con deber de forma**.
3. **Despliegue país por país, nunca plataforma regional** — sin interconexiones transfronterizas,
   el valor es intra-país y los modelos no transfieren (pase 15, se mantiene).

### Actualización del pase 17 (2026-11-24) — APAC

**APAC pasa de dos instrumentos vinculantes a cuatro, y uno es de un país que esta KB no tenía.**
El pase 15 cerró el hueco regulatorio de APAC con Corea; el 16 lo amplió. Este pase añade **Vietnam**
con una ley de IA **en vigor y con decreto de desarrollo**, que es el estado más avanzado posible:

| País | Instrumento | Estado y fecha |
|------|-------------|----------------|
| **Corea** | AI Framework Act / AI Basic Act | **En vigor 22-ene-2026**, con decreto de aplicación simultáneo. Alto impacto y IA generativa: aviso previo al usuario |
| **Vietnam** | **Primera ley de IA**, marco basado en riesgo | **En vigor 1-mar-2026**, con **decreto 142/2026/ND-CP** de desarrollo (abril de 2026) |
| **China** | Enfoque sectorial: recomendación algorítmica, *deepfakes*, IA generativa | Vigente; descrito por un despacho como el marco más completo de la región |
| **Singapur** | **MAS** en consulta sobre gestión de riesgo de IA | Consulta, **no ley** |
| **Indonesia** | Hoja de ruta nacional de IA | En tramitación como **Reglamento Presidencial** |

**Capa blanda regional, con el documento primario identificado.** El ítem **16-R3 queda mejorado**:
el documento se llama exactamente ***APEC Policy Recommendations on the Mutual Enhancement Between AI
and Energy in the Asia-Pacific (2026-2030)***, es de la **APEC Energy Ministerial Meeting de 2026**,
y se confirma **voluntario**. Cubre **planificación coordinada de infraestructura de cómputo y de
energía** e **interconexión energética regional**. ⚠️ `www.apec.org` **no resuelve DNS** desde este
entorno: el ítem **sigue abierto** (localizado, no leído).

**Australia entra como mercado regulatorio, no sólo como origen de repos.** La **AEMC** está
reformando el mercado eléctrico para la era de la IA, con una **regla de contador inteligente
universal para 2030**; **Singapur** apunta a medición avanzada nacional **en 2026**; y **Tailandia**
tramita reglas que permitirían a los centros de datos promovidos por la **BOI** contratar
**directamente** con generadores renovables, con la energía **transportada por la red nacional**.
Vietnam fija además mecanismos especiales de energía para **2026-2030** (Resolución 253/2025/QH15).

> **La restricción estructural de APAC se confirma y ahora tiene su contrapartida de oferta.** IBM
> sitúa el desfase en su forma más clara: **la infraestructura de IA se construye en 1-2 años y la
> red tarda 5-10**, y califica la brecha de **aguda en APAC**. Súmese lo que esta KB ya midió —sin
> interconexiones transfronterizas, los modelos **no transfieren** entre países; IEA: **23 %** de
> operadores de Asia Oriental usan IA en **tiempo real** frente al **54 %** en **planificación**— y
> la receta comercial no cambia, se refuerza: **vender agentes de planificación, nunca control en
> tiempo real, y desplegar país por país, nunca una plataforma regional.** La **medición avanzada
> con fecha** (Singapur 2026, Australia 2030) es el mandato que **crea la base instalada** que la
> capa de medición permisiva de esta KB sabe leer.

**Oferta abierta nueva de origen APAC en este pase:** `csiro/ensys-NEMX.jl` y `ensys-iPASA.jl`
(**BSD-3-Clause**, agencia científica nacional australiana, con **DOI**), la plataforma
`opennem/*` (**MIT**) y `csiro-energy-systems/gen_agents_localLLM_on_Setonix` (**Apache-2.0**,
agentes con **LLM local** en el supercomputador nacional **Setonix**). Esto último es el patrón de
**soberanía** que la región pide —Malasia enmarca la nube «segura y soberana» como base de la
adopción de IA—: **el modelo no sale de la infraestructura nacional.** Australia pasa así de
«región con repos académicos copyleft» a **región con stack permisivo de agencia nacional**.

**Jugadores:** gobiernos y reguladores (MAS, AEMC, Asamblea Nacional de Vietnam, BOI de Tailandia,
ministros de energía de APEC), **KEPCO** construyendo su propia IA de optimización de red
(incumbente nombrado, y Corea es donde está la ley), más IBM, hiperescalares y *utilities*.

⚠️ **Sigue sin establecerse** —tercer pase consecutivo— que exista **regulación de IA específica del
sector energético** en Japón o Corea: lo que hay es **derecho de IA transversal**. El expediente de
un cliente de APAC se construye contra la **ley de IA del país**, no contra el regulador eléctrico.


### Actualización del pase 18 (2026-11-24) — APAC

**El hallazgo regional de este pase es una asimetría legal dura y medida: el modelo de IA
meteorológica más traccionado de origen APAC es el único de los cuatro grandes que está
comercialmente prohibido.**

| Repo de origen APAC | ★ | Licencia real | Veredicto |
|---------------------|---|---------------|-----------|
| [198808xc/Pangu-Weather](https://github.com/198808xc/Pangu-Weather) (Huawei Cloud) | **1.402** | **Sin fichero de licencia** en `main` ni `master`; README línea 143: pesos **CC BY-NC-SA 4.0**; línea 145 en negrita: ***«The commercial use of these models is forbidden.»*** | 🚫 **Excluido** |
| [HFAiLab/OpenCastKit](https://github.com/HFAiLab/OpenCastKit) | 385 | **MIT** (1.063 B, rama `master`) — implementación abierta de FourCastNet y GraphCast | ⚠️ Usable, pero *push* de **2023-04-18**: inventariado por procedencia y licencia, **no** como base de producto |
| [shiyu-coder/WindFM](https://github.com/shiyu-coder/WindFM) | 126 | **MIT** (1.081 B, rama `master`) — *foundation model* de pronóstico de **potencia eólica *zero-shot*** | ⚠️ Usable; *push* de 2025-09-17. **Único FM específico de potencia eólica de toda esta KB** |

**Consecuencia de propuesta, y no es menor.** En un *engagement* en APAC, el modelo que el cliente
probablemente ya conoce y nombra —Pangu— **no se puede usar**, y los sustitutos limpios (`anemoi`,
`graphcast`, la pila `earthkit`) son todos de **otras regiones**. Eso convierte una conversación
técnica en una conversación de licencias en la primera reunión, y es mejor llevarla preparada:
la ruta recomendada es `anemoi-inference` (Apache-2.0) o `earth2studio` (Apache-2.0) con
`ecmwf-opendata`/`Herbie` como fuente, y `WindFM` **sólo** si el caso es específicamente eólico y se
acepta un repo sin actividad reciente.

**Confirmación de la regla que esta KB ya tenía: en esta capa el filtro de licencia corre ANTES del
filtro de popularidad** (T47, formulado originalmente para la capa de medición). Aquí se repite con
precisión: 1.402 ★ excluidas, 385 ★ y 126 ★ usables. **La tracción y la usabilidad apuntan en
direcciones opuestas, otra vez, y otra vez en APAC.**

**Encaje con la demanda regional ya inventariada.** La tesis de la región sigue siendo la del
*datacenter* como restricción de red: pipeline récord de **26,5 GW** en el primer semestre de 2026
con ~4,8 GW en construcción; Japón superando a India como segundo mercado operativo tras China
continental; Australia, India, Japón y Malasia proyectados a superar 2 GW operativos cada uno para
2028; colas de conexión en Tokio acercándose a la década y desplazamiento a Hokkaido, Fukuoka y
Toyama; Malasia congelando aprobaciones de red no-IA; y una expectativa regulatoria en Australia de
**emparejar generación renovable nueva con capacidad añadida**. ⚠️ Todo esto es **informe de
mercado** (Cushman & Wakefield, JLL, CBRE, datacenterHawk vía `WebSearch`), no fuente primaria, y
las cifras difieren entre informes. **Lo que la capa de este pase aporta a ese problema**: el
emparejamiento renovable-carga que Australia quiere exigir **es un problema de pronóstico de
generación y de carga sobre el mismo cubo meteorológico**, y la pila para resolverlo es permisiva
—pero no es de origen APAC, con la única excepción utilizable de `WindFM`.

### Actualización del pase 19 (2026-11-24) — APAC

**Un banco multilateral de desarrollo puso número a la brecha piloto→producción, y Vietnam puso
fecha a una tarifa de almacenamiento.**

- **El número que acompaña al 23 % de la IEA, ahora desde el BAsD.** El **Banco Asiático de
  Desarrollo** publicó *«Enabling AI Implementation in the Energy Sector»* (junio de 2026), que cita
  **33 % de adopción de IA** (atribuido a datos de la IEA de 2025) y **71 % de pilotos atascados
  antes de producción** (atribuido a McKinsey, 2025). ⚠️ **La diapositiva viene con el texto
  desordenado en la fuente recuperada**: ambas cifras se registran **atribuidas, no adoptadas**.
  Encajan con lo que esta KB ya midió —la IEA sostiene que la adopción *«sigue siendo limitada en
  operaciones de red críticas para el sistema»*— y refuerzan la tesis regional: **en APAC se vende
  planificación, no control en tiempo real**.
- **Lo accionable del 71 %:** si dos de cada tres pilotos mueren antes de producción, el producto
  vendible no es otro piloto — es **industrialización**: MLOps, gobierno del dato, evaluación y el
  expediente que permite a un operador aceptar el sistema. Es el mismo entregable que el *cost
  recovery* norteamericano, con otra justificación.
- **Vietnam: tarifa de almacenamiento de dos partes, enero de 2026** — cargos de **capacidad** y de
  **energía** separados. Es el **primer instrumento tarifario de almacenamiento con fecha** que esta
  KB registra en la región, y cambia el caso de negocio de un activo de baterías: con cargo de
  capacidad separado, **el pronóstico y el despacho optimizado tienen un ingreso identificable al
  que atarse**. Complementa lo que la KB ya tiene de almacenamiento en LATAM (ANEEL, CREG).
- **China:** la iniciativa **«AI Plus»** y el **Plan Quinquenal 2026-2030** apuntan explícitamente a
  **volatilidad de red y vertido (*curtailment*) de renovables**. Es la misma clase de problema que
  esta KB tiene como gancho comercial en Brasil, con un plan estatal detrás.
- **Política certidumbre > coste:** en decisiones de inversión en baterías en APAC, la certidumbre
  regulatoria ya pesa **más que el coste** (entrevista sectorial). Y el desfase estructural se
  mantiene: un centro de datos se construye en **1-2 años**, una mejora de red tarda **5-10**.
- **Riesgo de encadenamiento fósil, con cifra:** modelización de ArkTerra Partners cuenta **24,2 GW**
  de capacidad de centro de datos anunciada en **nueve mercados APAC** para 2025-2030; sin
  almacenamiento de larga duración, ese *pipeline* arriesga fijar generación fósil. ⚠️ Análisis
  privado: atribuir, nunca adoptar.

⚠️ **Fuentes: presentación del BAsD, eco-business, Energy-Storage.news, Manila Times y Temasek vía
`WebSearch`, a nivel de fragmento.** `asiacleanenergyforum.adb.org` **no es alcanzable desde esta
sesión**; el PDF del BAsD se registra como **listado en búsqueda y sin verificar** (ítem abierto
**19-R4**). **Sigue sin establecerse** —cuarto pase consecutivo— que exista regla de IA
**específica del sector energético** en Japón o Corea: lo que hay es derecho transversal de IA
(Ley Marco de IA de Corea, en vigor desde el 22-ene-2026, ya inventariada).

### Actualización del pase 20 (2026-11-28) — APAC

**APAC APORTA EL ARTEFACTO MÁS ESTRELLADO DE TODO EL PLANO Y NO ES UTILIZABLE COMO BASE
PROPIETARIA — ESO ES EL HALLAZGO, NO UNA QUEJA:**
[PREP-NexT/PREP-SHOT](https://github.com/PREP-NexT/PREP-SHOT) — **586★**, **GPL-3.0**
(35.148 B, sha256_12 `8b1ba204bb69`), push 2026-10-14, rama `main`. Origen **verificado leyendo
el README, no inferido**: desarrollado por **Zhanwei Liu y Xiaogang He del PREP-NexT Lab de la
National University of Singapore**. *Pathways for Renewable Energy Planning coupling Short-term
Hydropower OperaTion*: acopla expansión de capacidad y transmisión con **operación hidroeléctrica
de corto plazo**, que es precisamente la articulación que los modelos de expansión suelen omitir.

Consecuencia comercial exacta, sin adornos: **el repo de referencia del plano en APAC es
GPL-3.0**, así que sirve como *benchmark*, como validador cruzado y como material de formación,
pero **no como base de un entregable alojado o de código cerrado**. Cuando el cliente pregunte
«¿no podemos partir del más estrellado?», la respuesta es que sí se puede *medir contra él* y no
se puede *vender encima de él*. Esto repite el patrón que automotive bautizó como riesgo de
licencia por capas: la capa más visible del plano es la menos adoptable.

**La configuración APAC es la inversa de EMEA y conviene decirla así:** aquí el artefacto
institucional de primera línea **está abierto** (aunque con copyleft fuerte) mientras que en
Noruega está cerrado. APAC tiene el modelo publicado y le falta el tejido de herramientas
alrededor; EMEA tiene el tejido y el modelo está bajo contrato.

**Contexto de adopción APAC (mantenido del pase 19, sin nuevas cifras primarias este pase):**
el ADB (*Enabling AI Implementation in the Energy Sector*, jun-2026) cita **33 % de adopción**
(atribuido a IEA 2025) y **71 % de pilotos que no llegan a producción** (atribuido a McKinsey
2025) — **el texto de la diapositiva fuente está desordenado, así que ambas cifras se atribuyen,
no se adoptan.** La lectura accionable del 71 % es que el producto es la **industrialización**
(MLOps, gobierno del dato, evaluación, expediente de aceptación), el mismo entregable que en NA
se justifica por recuperación de costos. Nuevo matiz 2026 de Banpu NEXT (Colin Koon Peng Ho):
en decisiones de almacenamiento en baterías, **la certeza regulatoria ya pesa más que el costo**.
Se mantienen: tarifa birraria de almacenamiento de **Vietnam (ene-2026)**, *AI Plus* de China y
el Plan Quinquenal 2026-2030 apuntando a **volatilidad de red y curtailment**, y los 24,2 GW
anunciados de data centers en 9 mercados APAC 2025-2030 (ArkTerra, análisis privado, atribuir).
El desfase estructural sigue siendo el argumento: **data center 1-2 años, refuerzo de red 5-10.**

**GAP DECLARADO COMO GAP, NO COMO COBERTURA:** no se localizó **ningún** instrumento regulatorio
hidroeléctrico específico 2026 en China, India, Japón ni los países del Mekong, y la cuenca del
Mekong —donde la coordinación de embalses transfronterizos es el problema político-técnico
central de la región— **quedó sin medir en este pase**. Esto es un hueco de **cobertura
(requiere fuentes en chino, vietnamita y tailandés)**, no una afirmación de baja actividad.
Tampoco se encontró ningún repo de programación hidrotérmica de origen chino, indio o japonés:
el único origen APAC verificado en el plano es Singapur (PREP-SHOT).

### Actualización del pase 21 (2026-11-29) — APAC

**La región tiene las dos cifras de escala del plano y la restricción financiera mejor formulada.**

- **ESMAP** (*Tracking SDG7*): el solar fuera de red alcanzó **385 millones de personas en 2023**
  y sumó **+64 millones en 2024** en soluciones Tier 1 y Tier 2; las **mini-redes** dan servicio
  **Tier 4 o superior a casi 48 millones**. Es la medida de mercado que a este plano le faltaba, y
  separa por **nivel de servicio** — lo que importa, porque Tier 1 es una luz y Tier 4 es carga
  productiva.
- **La frase que mejor describe la economía del plano, del foro de la ADB: las comunidades de
  último kilómetro son «más de último kilómetro», lo que hace los proyectos más pequeños y más
  difíciles de financiar.** El costo de transacción por conexión **sube** a medida que el programa
  avanza. Esa es, exactamente, la justificación de automatizar la planificación: si cada proyecto
  es más chico, el expediente debe costar menos, y ahí entra el software abierto más una capa de
  redacción asistida.

#### Por país

- **Indonesia**: cerca del acceso universal con **bolsones remotos** sin servir (Banco Mundial,
  feature de **ene-2026**), con financiamiento dirigido a conexión de último kilómetro, mejora de
  red y solar. Cuota de **485 MW** de solar en techo para 2026. Se reporta además una **iniciativa
  de mini-redes de «100 GW»** para islas remotas — **cifra reportada vía análisis de BMI, no
  verificada contra el anuncio oficial; citar con esa reserva** (una cifra de ese orden en
  mini-redes es extraordinaria y merece la verificación antes de usarse).
- **Filipinas**: memo de política de **Yale CBEY (ene-2026)** propone un enfoque de tres frentes
  para el Departamento de Energía en **islas separadas de la red** — el archipiélago es el caso de
  uso canónico de mini-red.
- **India**: el material disponible apunta a **programas** (PM Suryaghar, Saura Swasthya) y a una
  red de **más de 500 emprendedores** que prestan servicios energéticos descentralizados. **No se
  encontró estadística oficial 2026 de progreso de último kilómetro** — hueco declarado.
- **Asia oriental concentra la mayoría de los medidores inteligentes de la región, mientras buena
  parte del Sudeste Asiático sigue en etapa temprana.** Esa asimetría define dos ofertas distintas
  en una misma región: analítica sobre datos existentes al este, instrumentación al sudeste.

**Sin cambios y confirmado un 5.º pase:** no hay reglas de IA **específicas del sector energético**
en Japón ni Corea; lo que existe es ley de IA transversal. Y los datos de contexto del pase 19
siguen en pie (ADB jun-2026: 33 % de adopción atribuido a IEA 2025, **71 % de pilotos trabados**
antes de producción atribuido a McKinsey 2025 — **ambos atribuidos, no adoptados**, porque el
texto de la lámina fuente está desordenado).

### Actualización del pase 22 (2026-11-29) — APAC

**India es el único país del plano con instrumento regulatorio fechado para P2P, y está en
piloto, no en producción.**

- **DERC** (regulador de Delhi) aprobó el **12 de febrero de 2026** el piloto de **trading solar
  P2P de BSES Rajdhani**, con alcance **intra-discom, intra-estatal e inter-estatal (Delhi–UP)** a
  seis meses.
- **REC Limited** (Maharatna CPSE del Ministry of Power) mostró la **primera demostración en vivo**
  del piloto en el **India AI Impact Summit de febrero de 2026**, bajo el **India Energy Stack**.
- En Uttar Pradesh, el regulador aprobó un piloto interestatal presentado por **PVVNL**.
- **Reportado sin confirmar:** extensión del piloto hasta el **31 de marzo de 2027** tras **1.164
  operaciones** en sus primeros seis meses (atribuido a Mercom India, **fuente única, no
  corroborada**). Se registra con la atribución, no como hecho.
- **Lo que NO es:** no es P2P nacional. Verificado contra un *fact check* dedicado que desmiente
  justamente esa lectura. Si un cliente cita «India ya tiene P2P nacional», la respuesta honesta es
  distinguir **piloto aprobado por regulador estatal** de **mercado abierto**.

**Hueco declarado, no silencio —y es un hueco de búsqueda con consecuencia comercial:** **no se
encontró documento regulatorio de Japón ni de Australia** para P2P. Lo que devolvió la búsqueda fue
**prensa de proveedor** (el ensayo Power Ledger / Western Power) y un informe de mercado con un
CAGR de 30,5 % atribuido a la región: ninguno es fuente regulatoria. Harían falta AEMC/ESC
(Australia) y METI (Japón) directamente, y **no son hosts alcanzables en esta sesión**. Se declara
como gap de búsqueda, **no de existencia**: Australia tiene mercado minorista con productos P2P
comerciales desde hace años, y esta KB no puede afirmar su estado regulatorio 2026.

**Sin cambios, 6.º pase consecutivo:** **cero reglas de IA específicas del sector energético en
Japón o Corea**; lo que existe es ley de IA transversal.

**La restricción estructural de la región sigue siendo la del pase 19 y no se movió:** ADB cita
**33 % de adopción** de IA (atribuido a IEA 2025) y **71 % de pilotos que no pasan a producción**
(atribuido a McKinsey 2025) — ambos **atribuidos, no adoptados**, porque el texto de la fuente está
desordenado. El piloto P2P de Delhi es un caso de libro de ese 71 %: aprobado, demostrado, y su
continuidad depende de una prórroga que esta KB no pudo verificar.


### Actualización del pase 23 (2026-11-30) — APAC · es **aquí** donde el flotante avanzó en 2026, y aquí está el único software marino de origen asiático

**Corea del Sur — la subasta que recuperó la competencia.** Resultados de la ronda del primer
semestre publicados en **jun-2026**: **1,786 GW adjudicados** en cinco proyectos, sobre **3,656 GW
ofertados** — **el primer ratio de puja superior a 2:1 desde 2022**. El ganador **flotante** fue
**Haewoori 2 (532 MW, Copenhagen Offshore Partners)**. Cerca de **1,1 GW** correspondió a proyectos
**de iniciativa privada** en cimentación fija, frente a **160 MW** en la categoría pública.
⚠️ Una fuente titula ≈1,9 GW mientras el desglose da 1,786 GW: se adopta **1,786 GW** por venir del
detalle. ⚠️ Proyectos flotantes de la ronda de 2024 **no van bien**: Firefly está parado y Anma
tiene incertidumbre por permisos militares.

**Japón — el primer flotante comercial del país.** El parque de **Gotō, 16,8 MW**, entró en
**operación comercial en ene-2026**: es el **primer parque eólico marino flotante comercial de
Japón**. La **Ronda 4** —esperada para 2025— **todavía no se ha celebrado** a la fecha de este pase;
se revisaron las reglas de subasta y se señalaron dos emplazamientos en Hokkaidō como zonas de
promoción (fuente de ~un año de antigüedad: tratar como posiblemente desactualizada).

**Taiwán — hueco declarado.** **No se encontraron resultados de ronda de 2026.** Lo que devolvió la
búsqueda fue (a) comentario sobre el **desmantelamiento del régimen de contenido local** y (b) la
instalación de las primeras turbinas en Hai Long 2A y Greater Changhua 2b & 4. **Se declara el
hueco**: no es que Taiwán no tenga actividad, es que este pase **no obtuvo el dato de ronda** y no
se infiere.

🔴 **El único software marino no estadounidense ni europeo del plano es coreano.**
`SMI-Lab-Inha/CableDyn` (Apache-2.0, push 2026-11-25) y `SMI-Lab-Inha/pyBModes` (Apache-2.0) son del
laboratorio SMI de la **Universidad de Inha**. `CableDyn` cubre **cables dinámicos de potencia**,
no sólo fondeo — que es justamente la pieza que más falta en el stack del laboratorio
estadounidense. Asignación regional por **institución verificada**, no por nombre de autor (T104).

**La lectura:** la narrativa de "el flotante escala en Europa" se invierte al mirar los datos —
**el flotante comercial arrancó en Japón y el flotante competido se adjudicó en Corea**, mientras
el flotante británico encarecía y encogía. Para un *engagement* de flotante en 2026, la referencia
viva está en APAC.

**Contexto sectorial más amplio** (no marino, etiquetado): una presentación del BAD cita **33% de
adopción de IA en el sector energético** atribuido a datos de la AIE de 2025, con **falta de
política, gobernanza y estándares** entre las causas; la AIE sostiene que la adopción sigue siendo
limitada en **operación crítica de red**. Modelización citada por prensa sectorial cuenta **24,2 GW
de capacidad de centro de datos anunciada en nueve mercados APAC para 2025-2030**. ⚠️ **No existe un
marco consolidado de IA para energía en APAC**: los instrumentos de este pase son **reglas de
subasta, no reglas de IA**.

### Actualización del pase 24 (2026-11-30) — APAC · **el 71 % de la capacidad nueva, y CERO software de origen asiático en el plano**

**Aquí están los activos.** Las cifras de BNEF ordenan la región:

- **China e India concentran el 71 % de las altas de capacidad de refino de 2026 y 2027.**
- **~4,2 millones de b/d** de aumento neto de capacidad entre **2026 y 2030**.
- **África más Asia-Pacífico ≈ 95 % del crecimiento neto mundial hasta 2030**, con los cierres
  concentrados en **Europa y EE. UU.** — el espejo exacto de las dos secciones anteriores.
- **India lidera las altas con ~560 kb/d.**

**China: techo y consolidación, no expansión libre.** Pekín **limitó la capacidad de refino a
20 millones de b/d**, orientando los cierres hacia las refinerías pequeñas para dejar espacio a
complejos integrados de refino-petroquímica. Las altas favorecen cada vez más esos *hubs*
integrados. BNEF describe un **exceso de oferta** que empujará a más consolidación entre activos
independientes pequeños. ⚠️ Una fuente secundaria de estadística general sitúa la utilización china
en **~72 %** con **4-5 millones de bbl/d de sobrecapacidad efectiva concentrada en las *teapots* de
Shandong**: **cifra no verificada contra fuente primaria, se cita con la reserva**. El giro de
fondo, según Kpler, es el paso de **combustibles de transporte a petroquímica**.

**El Golfo entra en APAC por la vía del producto, y conviene verlo así:** Aramco y S-Oil
inauguraron el complejo **Shaheen en Ulsan (Corea)**, ~**3,2 Mt/año**, descrito como el **primer uso
comercial grande de la tecnología TC2C** (*thermal crude-to-chemicals*) de Aramco, que convierte
crudo directamente en materia prima petroquímica. Es capital del Golfo, activo en APAC y tecnología
propietaria: **las tres cosas que el open source de este plano no cubre.**

🔴 **EL HUECO MEDIDO, Y ES EL MÁS NÍTIDO DE TODO EL PASE: ni un solo artefacto de software de este
plano tiene origen asiático documentado.** De los 15 repos fundacionales, los de región conocida
son de Caltech, DOE, Illinois, MIT, ETH Zúrich, Equinor, oemof y Brasil. **La región que construye
el 71 % de la capacidad nueva escribe el 0 % de las herramientas abiertas para operarla.** No es
una afirmación sobre talento —es una medición sobre **dónde se publica**— y es la forma más fuerte
de la inversión de T114. Un engagement de Globant en APAC no compite contra un ecosistema local
abierto: **no hay ninguno.**

**Huecos declarados, para que el silencio no se lea como cobertura:** no se buscaron fuentes
primarias de la NDRC china ni del MoPNG indio; la cifra de utilización china y la de sobrecapacidad
de Shandong vienen de análisis secundario; y **no se midió la oferta de software en japonés, chino,
coreano ni hindi** — la medición de origen se hizo sobre el índice de GitHub en inglés, así que
«cero asiático» es cero **en el instrumento usado**, y re-medirlo con consultas en esos idiomas es
trabajo de un pase futuro.



#### 985-M-APAC — India liquida el desvío por expediente y Japón tiene el mejor diseño de productos **sin una sola herramienta** (pase 27, 2026-12-01)

> ⚠️ **Fuentes secundarias en todo el bloque.** Ver el aviso de grado de fuente en **985-M-NA**.
> Las fuentes japonesas son **sitios de analítica de terceros** (scix.co.jp, jepx-pulse,
> bess.courses) más un informe del Renewable Energy Institute; **las cifras deben comprobarse
> contra documentos de EPRX u OCCTO antes de usarse.**

**INDIA — el deber más duro de la región y la oferta abierta más pobre.** El **DSM** (Deviation
Settlement Mechanism) de la **CERC**:

- **Tercera Enmienda 2026: las fuentes DISCREPAN y se imprime así** — unas la describen como
  **borrador de mayo-2026**, otras como **notificación final vigente desde el 2026-08-31**.
  Sustancia reportada: los vendedores **eólicos y solares** quedan bajo **los mismos cargos de
  desvío que un vendedor general**, para proyectos futuros especificados.
- **Almacenamiento:** la energía *infirm* durante pruebas se paga a tarifas DSM, **con tope de
  ₹2/kWh**.
- **El denominador del desvío** migra de **Available Capacity** a una **mezcla ponderada de AvC y
  Scheduled Generation**, con **bandas de tolerancia estrechadas**.
- **EL DATO QUE MÁS VALE, porque es un deber con fecha y un incumplimiento medido:** el mecanismo
  temporal de asignación de déficit **50-50 se EXTENDIÓ hasta el 2027-04-04** porque, según
  Grid-India, **sólo 7 de 34** estados y entidades presentaron las declaraciones exigidas.
- La CERC propuso además **acoplamiento de mercados** con **Grid-India** como operador de
  acoplamiento, y publicó un *staff paper* de **mercados de capacidad en mayo-2026**.

**La oferta abierta india, medida:** `deviation settlement mechanism` ⇒ **total=4**, **CERO
licenciados**, el más reciente de **2024**. Y su composición dice exactamente cómo es la interfaz:
[`elinaparajuli/DSM-calculation-2024`](https://github.com/elinaparajuli/DSM-calculation-2024)
**calcula el cargo DSM según la guía CERC** —es literalmente la aritmética del plano, y es
inusable— y [`tejanshsachdeva/WRPC`](https://github.com/tejanshsachdeva/WRPC) es un **extractor de
los PDF del WRPC** hacia Excel, **hecho durante una práctica profesional**.
⇒ **India publica la cuenta como PDF, así que lo que nace es un extractor de PDF, y un extractor
de PDF no es el activo de nadie** (T138).

**JAPÓN — el contraste más limpio del pase, porque es UN país con DOS artefactos.** El mercado de
balance **EPRX** (需給調整市場) tiene **cinco productos**: reserva primaria, secundaria 1 y 2, y
terciaria 1 y 2. Primaria a terciaria-1 se pueden ofertar como **producto compuesto**; la
**terciaria 2 cotiza en mercado independiente**.

- **Desde las transacciones del 2026-03-13** primaria→terciaria-1 pasaron de **producto semanal a
  negociación *day-ahead***, y la unidad de **bloques de 3 horas a franjas de 30 minutos**.
- **Topes:** ⚠️ **discrepancia impresa** — se reporta **¥15 desde el 2026-03-14** y luego
  **¥10,00 por ΔkW·30 min desde la entrega del 2026-09-01** para primaria (incluida la cuota
  *offline*), secundaria-1 y el compuesto; **secundaria-2 y terciaria-1 en ¥7,21**;
  **terciaria-2 SIN tope** y con precio reportado como volátil.
- **El volumen de primaria cayó de 3.354 MW (abril-2024) a 1.096 MW (octubre-2026)** tras un
  cambio de *sigma*, y se espera que la rentabilidad del control de frecuencia **baje durante el
  ejercicio 2026**.
- **Baterías: 22-35 %** del volumen adjudicado en primaria, pero **menos del 3 %** en los otros
  cuatro productos.

**Y la oferta abierta es CERO, medida dos veces:** `EPRX japan balancing` ⇒ **total=0**;
`需給調整市場` ⇒ **2 resultados y los dos son listas de libros chinos sin relación**. Mientras
tanto `JEPX` —el **precio spot**, publicado como **fichero**— devuelve **70 repos**, y los que se
inspeccionaron **no son herramientas sino volcados**: `opendenki/jepx` pesa **~1,17 GB
(1.168.988 KB), sin descripción y sin licencia**, creado 2025-07-21 y empujado a diario.

⇒ **Japón vuelve a demostrar lo que ya demostró en la KB de automotive: la riqueza y la severidad
del diseño regulatorio son IRRELEVANTES para que exista oferta abierta.** Tiene el catálogo de
productos de reserva más detallado de las cuatro regiones **y produce cero herramientas**, porque
no publica una interfaz de balance legible por máquina.

**La oportunidad, y es de construcción no de adopción:** en India, el entregable es el
**expediente DSM reproducible** —extracción del PDF del RLDC, recálculo del cargo con el
denominador vigente, y la banda de tolerancia como **parámetro fechado**, no como constante—.
En Japón, **no hay nada que clonar**: la capa de acceso a EPRX es alcance facturable completo.
**Ninguna de las dos se estima mirando el conteo de repos.**

**HUECOS DECLARADOS, NO COBERTURA:** no se ubicó instrumento de balance/desvío para **Corea**,
**Australia (NEM)** ni **ASEAN**; no se encontró nada sobre la adopción de **JEPX** como cosa
distinta de EPRX; y no se ubicó **regulación específica de IA en energía** para ningún país APAC
en esta ventana.

#### Pase 29 (2026-12-03) — APAC · almacenamiento geológico: **el único régimen del mundo que NOMBRA al receptor del sitio a 30 años, y cero repositorios en toda la región**

APAC aporta a este plano el mecanismo regulatorio más singular que esta KB ha
medido en cualquier industria: **la transferencia legal del sitio a un organismo
público nombrado, con el monitoreo financiado por el operador**.

**Japón.** La *CCS Business Act*, aprobada en mayo de 2024, somete el
almacenamiento a **licencia** y el transporte por tubería a **notificación**; sus
disposiciones de almacenamiento y tubería entraron en vigor el **22 de mayo de
2026**, completando su entrada en vigor. Al terminar el proyecto, **los derechos
de almacenamiento se transfieren a JOGMEC**, y el operador paga contribuciones
para que JOGMEC pueda financiar **30 años** de monitoreo, medidas de emergencia y
mantenimiento de pozos y estructuras remanentes. JOGMEC seleccionó **nueve**
proyectos avanzados. Exportar CO2 para almacenamiento bajo lecho marino exige
**acuerdo bilateral** bajo la enmienda de 2009 al Protocolo de Londres, y Japón
los está negociando. ⚠️ El tramo de los 30 años proviene de una **guía en
borrador** cuyo plazo de comentarios cerró el **31 de octubre**: **no confirmada
como final**.

**Por qué es comercialmente distinto a todo lo demás del plano.** En NA y EMEA el
obligado presenta un expediente a un revisor. En Japón el obligado **entrega el
activo y su vigilancia a un tercero público por tres décadas**. Eso exige un
*libro de traspaso* continuable por otra organización — versionado, con
procedencia y con el modelo recalibrable. Es un entregable de software, no un
informe.

**Malasia.** **CCUS Act 2025 (Act 870)**, aprobada en marzo de 2025 y promulgada
el **1 de agosto de 2025**, aplicable expresamente **sólo a Malasia peninsular y
al Territorio Federal de Labuán**. Creó la **Agencia CCUS de Malasia** para
permisos y supervisión; los reglamentos de permisos y licencias *offshore*
entraron en vigor el **1 de octubre de 2025**. Objetivo reportado de **hasta seis
hubs** y **RM 170.000 M** de inversión a 2050.

**Indonesia.** Regulación ministerial **16/2024** (autorización de exploración de
recursos de almacenamiento geológico, almacenamiento y transporte de CO2),
**PP 28/2025** de licenciamiento basado en riesgo (**5-jun-2025**) y **Perpres
110/2025** sobre valor económico del carbono. ⚠️ **No confirmé ninguna *Perpres*
de 2026 sobre CCS: hueco declarado, no ausencia.**

**Australia.** Regulaciones de inyección y almacenamiento de GEI de **Australia
Occidental en vigor desde el 28 de mayo de 2026** (onshore y tierras sumergidas);
*offshore* en aguas del Commonwealth bajo la **OPGGS Act 2006**, con revisión del
régimen publicada en **septiembre de 2026**. La acreage de almacenamiento se
libera **por separado** de la de petróleo. **17 permisos** de evaluación de
almacenamiento activos y **19 proyectos** a marzo de 2026, con **dos en operación
comercial (Gorgon y Moomba)**. El **Safeguard Mechanism** es el motor de demanda.
⚠️ Los conteos provienen de fuentes y fechas distintas.

**Contexto regional de IA en energía.** Adopción **fragmentada y mayormente
piloto** en ASEAN, aplicada a activos individuales más que a planificación de
sistema; ahorros modelados de **45.000–67.000 M USD** en 2026–2035; **17x** de
crecimiento de infraestructura de IA en el Sudeste Asiático a 2030 con hasta
**15 GW** de despliegue energético asociado; y barreras identificadas por la IEA:
**apoyo político débil, sistemas de datos fragmentados, brechas de competencias y
ciberseguridad**. ⚠️ Estas cifras son proyecciones de informes sectoriales.

**CAPA ABIERTA MEDIDA EN APAC: CERO REPOSITORIOS on-plane.** La región con el
régimen más exigente del mundo —y con dos marcos nuevos en vigor en los últimos
quince meses— **no tiene un solo repositorio de almacenamiento geológico**. Todo
el tooling permisivo medido es noruego y británico.
#### 🆕 Pase 30 (2026-12-04) — APAC · el certificado horario: **la única región del mundo donde el certificado se volvió OBLIGATORIO, y la única que desmantela su mercado**

**APAC es el contraejemplo que sostiene T155: aquí sí llegó la obligación, y llegó en China.**

**China — el certificado pasa de credencial voluntaria a coste de cumplimiento.** Desde el
**1-ago-2026**, la **Orden nº 42** de la NEA establece **ratios mínimos obligatorios de consumo de
energía renovable** para provincias e industrias intensivas en energía, y el **GEC (Green
Electricity Certificate)** se convierte en **la prueba de cumplimiento reconocida** —no un sello
ESG—, cumplible mediante autogeneración, conexión directa de energía verde o **comercio de GECs**.
Y desde el **1-ene-2026**, un GEC usado para afirmar consumo verde debe corresponder a electricidad
generada **en el mismo año natural**: **correlación temporal real, aunque anual y no horaria.**
Pendiente: **objetivos sectoriales** específicos (~Q4 2026) y cumplimiento vinculante para
renovables **no eléctricas** (~2028). Se anunció a finales de 2025 un **piloto de convergencia con
el estándar I-REC**. ⚠️ Una nota de Norton Rose Fulbright de hace más de un año dice que **no** es
obligatorio comprar y consumir GECs: **está desactualizada** frente a las medidas de 2026. ⚠️ Todo
esto es análisis secundario (Mysteel y consultoras): **el texto primario está en gov.cn y no se
leyó**. Dato de suministro relevante: **EnergyTag publicó en 2026-05 un informe propio sobre el
sector eléctrico chino y la energía limpia *round-the-clock***, lo que indica que el estándar
granular europeo está mirando explícitamente a China.

**Corea — el único sitio donde el mercado de certificados se está CERRANDO.** Se reporta la
derogación del **RPS** basado en certificados, vigente desde 2012, sustituido por **subastas
lideradas por el gobierno con PPA a precio fijo a largo plazo desde el 1-ene-2027**; **enmienda
aprobada en la Asamblea Nacional el 20-ago-2026**. Los proyectos nuevos deberían **cualificar para
emisión de REC bajo las reglas antiguas antes del 31-dic-2026** (las fuentes describen esa fecha de
dos maneras distintas) y el **mercado spot de REC cerraría el 31-dic-2029**. ⚠️ **Fechas de fuentes
secundarias y con discrepancias: verificar en el texto oficial.** **Implicación directa de negocio:
un sistema de certificados para Corea tiene fecha de caducidad conocida y necesita ruta de
migración a contratos, no a certificados.**

**Japón — tres certificados y la recomendación de unificarlos.** El esquema de **certificados no
fósiles (NFC)** funciona como obligación de cartera: los comercializadores minoristas deben elevar
su ratio de fuentes no fósiles, bajo la *Act on Sophisticated Methods*, y la negociación se hace en
subastas del **JEPX** con rondas FIT y no-FIT. Un informe de reforma sostiene que Japón debería
**unificar sus tres tipos de certificados** para tener un sistema creíble internacionalmente. **No
se localizó ninguna decisión de reforma japonesa de 2026.**

**India — mercado de intercambio, reactivado por reforma de reglas.** El REC se negocia en bolsas
de energía (**IEX**), 1 REC = 1 MWh; se reporta un régimen reformado con **validez perpetua y
precios desregulados** que reactivó volúmenes, con precios de compensación de **₹339 y ₹370 por
REC** en sesiones de **abril de 2026**. **No se localizó un cambio de política indio específico de
2026.**

**Resto de la región, contexto de demanda:** Malasia emerge como nodo principal de *data centers*
del Sudeste Asiático y Singapur reabrió capacidad con condiciones estrictas de sostenibilidad,
apuntando a **medición avanzada a escala nacional en 2026**. Los ministros de energía de **APEC**
emitieron recomendaciones voluntarias **2026-2030** sobre IA y energía, incluida la posibilidad de
discutir **referencias y estándares IA-energía**. Un análisis de IBM señala que buena parte de las
economías de la región siguen dependiendo de **monopolios de utilities respaldados por el Estado**,
lentos en adoptar tarifas flexibles o compra por acceso abierto.

**Mercado:** Fortune Business Insights sitúa **Asia-Pacífico como la región más grande** del mercado
REC en 2026, y GMI también la reporta como región grande. **Cifra global del mercado REC 2026: ver
el rango y su dispersión en la sección de tamaño de mercado de este documento.**

**Suministro abierto de la región: prácticamente nulo, y lo que hay es una celda de catálogo.** El
único artefacto agéntico permisivo del plano entero,
[`trantienit2015/agentic-star-...-evidence-brief-agent`](https://github.com/trantienit2015/agentic-star-renewable-energy-certificate-evidence-brief-agent)
(**MIT**, 0★), es de origen APAC — pero es **uno de 274 repos `agentic-star-*` del mismo
propietario**, todos MIT y todos 0★. **No hay repo chino, coreano, japonés ni indio on-plane
permisivo medido en este pase.** ⚠️ **Hueco declarado: no busqué en plataformas de código chinas
(Gitee), donde el tooling de GEC podría existir fuera de GitHub.** Esta es la misma causa que T151
("un censo que sólo mira GitHub subestima los planos financiados públicamente"), aplicada a una
región con su propio ecosistema de alojamiento.

**Oportunidad para Globant en APAC**: **es la única región con una obligación real que vender hoy**
(Receta 100, China, con año natural obligatorio en la cancelación y separación GEC/I-REC), y la
única con un **encargo de desmantelamiento** (Corea: migrar de certificados a contratos antes de
2029-12-31).


#### 🆕 Pase 31 (2026-12-04) — APAC · el punto de recarga como punto de venta: **China legisla la EFICIENCIA del cargador y no su disponibilidad; India pide el dato trimestral y nadie lo convierte en software**

**China: el instrumento es una norma obligatoria de eficiencia, y entró en vigor hace cinco
semanas.** **GB 46519-2025**, *«Valores límite de eficiencia energética y grados de eficiencia
energética de los equipos de alimentación de vehículos eléctricos»*, es de aplicación
**obligatoria desde el 2026-11-01**. **Es un deber sobre el EQUIPO, no sobre el servicio**: fija
eficiencia mínima y clases, y su efecto de mercado es la **retirada de cargadores viejos e
ineficientes**, no la prueba de disponibilidad. Esta leg se encontró **sólo en chino**
(`充电桩 可用率 国家标准 2026`); ninguna consulta en inglés la devolvió.

**Lo que China mueve en disponibilidad lo mueve por DINERO, no por norma.** El programa de pilotos
«补短板» de ámbito de condado (*xiàn*) cerró su año final en 2026 con **45 M CNY de premio**, y
varios análisis coinciden en que el criterio de evaluación **se desplazó de cuántos postes se
construyen a si los postes se usan** — utilización de potencia como base del subsidio. **Es un
incentivo de utilización, no una obligación de uptime**, y la diferencia importa: no genera
expediente probatorio.

> ⚠️ **Dos cifras que circulan y NO se pudieron verificar en fuente autoritativa**, se marcan:
> (a) una respuesta divulgativa atribuye a un «*Reglamento de gestión de operación de
> infraestructura de recarga de vehículos de nueva energía*» con vigencia 2026-04-01 un **plazo de
> respuesta a fallo de 2 horas** y un **techo de inactividad del 10 %** — no se localizó el texto
> ni su nombre oficial; (b) informes de sector dan **12-15 %** de utilización diaria media de los
> postes públicos y **80-85 % de disponibilidad real** en áreas de servicio, ambas declaradas como
> estimaciones. **Para cualquier entregable hay que ir al NEA / MIIT / SAC.**

**India: el deber de dato existe, es trimestral, y el software no.** Las directrices del
**Ministerio de Energía (MoP)** para instalación y operación de infraestructura de recarga
establecen que operar un cargador público **no requiere licencia de distribución**, fijan cobertura
indicativa de **una estación por cuadrícula de 3 km × 3 km** en zona urbana, exigen cumplimiento
de normas **BIS** y **≥7,4 kW**, y —lo decisivo para este plano— obligan al CPO a **compartir
trimestralmente datos de energía vendida, tiempo de indisponibilidad (*downtime*) y cargos de
servicio a través de las agencias nodales estatales**. Los cargos de servicio están **topados**:
hasta **₹3,5/unidad** en carga lenta y hasta **₹12/unidad** en rápida. **Y los protocolos son
RECOMENDADOS, no obligatorios**: las directrices dicen que se recomiendan estándares abiertos y
que el CPO *puede* adoptar OCPP, OCPI, UEI u OpenADR. **Esa es la causa mecánica de que no haya
expediente reproducible: sin protocolo obligatorio no hay esquema de datos común que reportar.**

> ⚠️ **Cifra no verificada:** una nota sectorial de Rubix de septiembre de 2026 atribuye a las
> directrices un **uptime mínimo mensual del 98 % con exclusión de fallos de suministro**. **No se
> confirmó contra el documento oficial del MoP** y se registra como secundaria. Si fuera exacta,
> India tendría **un umbral más estricto que el 97 % estadounidense** y ningún software que lo
> calcule.

**Vietnam, como dato adyacente ya medido:** tarifa de dos partes para almacenamiento en baterías
desde enero de 2026 (capacidad + energía separadas) — es contexto de flexibilidad, no de recarga.

**El software de la región en este plano: UNO, y está vacío.**
`xiaokun0920/OpenChargeMeteringFormat-java` («un pequeño útil OCMF en JAVA», 2025-05-29) mide
**`size=0 KB`**, es decir **sin commits**. **APAC tiene el mercado más grande de recarga del
mundo, el único régimen obligatorio de eficiencia de cargador, el deber de reporte trimestral más
detallado — y cero líneas de código abierto de la capa de prueba.**

**Huecos declarados de la región:** **Japón, Corea del Sur, Australia y Nueva Zelanda NO se
midieron en este plano** — se corrió la leg en chino y no en japonés ni coreano, y la consulta
comparada regional (`EV charging station reliability uptime regulation India China Japan Australia
2026`) **no devolvió nada de esos cuatro países**, lo que es ausencia de resultado, no ausencia de
regulación. Una fuente secundaria menciona un estándar británico de **99 % de fiabilidad** para
puntos rápidos que tampoco se verificó.

**Oportunidad.** El encargo indio es el más nítido y el más barato de empezar: **un emisor del
reporte trimestral del MoP** (energía vendida, *downtime*, cargos de servicio) **con el techo
tarifario como parámetro fechado** y alcance por agencia nodal estatal, construido **sobre un
protocolo elegido y declarado** —porque las directrices no lo imponen— y con los parsers
permisivos como capa de ingesta. Receta P104.

#### 🆕 Pase 32 (2026-12-05) — APAC · el certificado energético del edificio: **tres regímenes maduros y CERO repositorios entre los tres; y el esquema insignia de Australia no tiene un solo repo porque su acrónimo es un banco**

**La región con más años de etiquetado de edificios del mundo y sin una línea de software
abierto.** Los tres regímenes, con lo que se pudo fijar y lo que no:

- **🇦🇺 AUSTRALIA — el deber está en vigor y es el más antiguo del plano.** El programa
  **Commercial Building Disclosure (CBD)** exige una **calificación NABERS de energía vigente**
  cuando se vende, arrienda o subarrienda oficina de **≥1.000 m²**, con exenciones. La **hoja de
  ruta del CBD** (septiembre de 2025) extendería la obligación a **todas las plantas de oficina
  arrendadas, hoteles, centros de datos y edificios públicos**, con horizonte **2030**, y dice
  que la **reforma legislativa se priorizaría para 2025-26**. ⚠️ **No se encontró ninguna ley,
  reglamento ni fecha de entrada en vigor de 2026: la expansión sigue siendo propuesta.**
  ⚠️ Las cifras de financiación **se contradicen** entre fuentes: **AUD 9 M en cuatro años**
  frente a **AUD 20 M** — registrado, no resuelto. En residencial, el marco **NatHERS** de
  divulgación estaría «listo para implementación desde 2026», con **doble evaluación** para
  apartamentos (NatHERS a la vivienda + NABERS al edificio base). ⚠️ Sin confirmar.
  ***!!! Y EL DATO DE OFERTA: `NABERS` DEVUELVE 718 REPOSITORIOS Y NI UNO ES DEL PLANO. Son NAB
  (National Australia Bank), NAb-seq (secuenciación de anticuerpos), el verbo inglés «to nab»,
  `ps4_ioctl_nabber` y el dataset NAB de detección de anomalías. La consulta acotada
  `NABERS energy rating building` DEVUELVE CERO. `NatHERS`: 15 repos, 0 con ≥10 ★. El esquema
  insignia de calificación de edificios de Australia no tiene un solo repositorio, y su
  acrónimo es inutilizable como término de búsqueda. !!!***
- **🇯🇵 JAPÓN — el matiz legal que decide si esto se vende como cumplimiento o no.** **BELS**
  (*Building-housing Energy-efficiency Labeling System*) existe **desde abril de 2014** y pasó a
  **siete niveles el 01-04-2024**. El deber de exhibir prestación del **art. 7** de la Ley de
  Ahorro Energético en Edificios es, según documento del **MLIT**, un **努力義務 — deber de
  ESFUERZO**, no obligación plena, y admite BELS **o autoevaluación**. ⚠️ **Conflicto registrado:
  una fuente de REIT afirma que las inmobiliarias «están obligadas» desde abril de 2016, y una
  guía dice que «desde 2024 los edificios nuevos deben exhibir» — el documento del MLIT es más
  autorizado y se prefiere, pero NO se afirma ninguna de las dos.** Lo que **sí** es obligación
  plena y es otra cosa: **desde el 01-04-2025 todo edificio nuevo debe cumplir los estándares de
  ahorro energético** — eso es código de construcción, no etiqueta. Una fuente secundaria afirma
  que **el 87 % del parque residencial queda fuera de ese código** ⚠️ sin confirmar.
  **Oferta: `BELS` devuelve CERO repositorios.**
- **🇮🇳 INDIA — el código existe, el sucesor está en borrador y el registro no existe.**
  **ECBC** es **obligatorio para edificios comerciales** (con `ECBC+` y `Super ECBC`
  voluntarios); **Eco-Niwas Samhita (ENS)**, el código residencial, se lanzó en **diciembre de
  2018** (envolvente) con una parte 2 en **2021** (servicios y renovables). La **BEE** tiene
  redactado el **Energy Conservation and Sustainable Building Code (ECSBC)** para sustituir a
  ambos. ⚠️ **No se pudo confirmar que el ECSBC esté notificado ni sea obligatorio en 2026, y no
  se encontró evidencia de ninguna calificación por estrellas de la BEE para edificios.**
  **Oferta: `Eco-Niwas` 0 menciones y 0 repos.** 🟢 **Lo único vivo de origen regional en todo
  el plano es indio y nació hace tres semanas:**
  `shahvatsalofficial/WattSutra-AI` (**Apache-2.0**, **11.358 B `cfc7749b96f6`**, 6 ★, creado
  **2026-11-15**, push **hoy**), *«Offline performance-evidence CLI + 20 agent skills»* — **el
  único artefacto del corpus cuyo nombre declara `performance-evidence`**, el vocabulario exacto
  del plano. Y `Guanying-Huang/BER` (⚠️ **sin licencia**, 0 ★), el único multi-agente de
  rehabilitación que existe, también es de la región.

> 🔴 **CHINA: HUECO DECLARADO, Y ES EL MISMO DE SIEMPRE.** La consulta bilingüe que incluía
> **建筑能效标识** (etiquetado de eficiencia energética de edificios) **devolvió material de
> India en todos los resultados**. No se alcanzó ninguna fuente china. **Sexto pase consecutivo
> de esta flota con el mismo hueco de fuentes en chino/japonés/coreano, y sigue siendo la
> nominación APAC de mayor valor.** No se alcanzaron tampoco **Corea, Singapur ni ASEAN**.

**Oportunidad.** **Australia es el encargo más definido de la región y el más desatendido:** un
deber en vigor desde hace años, una expansión propuesta a hoteles, centros de datos y edificios
públicos con horizonte 2030, y **cero oferta abierta**. El stack se importa de North America
(HPXML + EnergyPlus + calibración) y lo que se construye es el expediente NABERS/CBD.
**Y la advertencia de método para quien lo haga: no se puede medir la madurez de este mercado
buscando `NABERS` — hay que buscar el deber, no el acrónimo** (T167).


#### 🆕 Pase 33 (2026-12-05) — APAC · el ahorro como acto certificado: **se alcanzó fuente china por primera vez en siete pasadas de la flota, y lo que dice corrige la premisa con la que se entró**

🟢🟢 **EL HUECO CJK QUEDA PARCIALMENTE CERRADO, Y SE DICE CÓMO: la consulta se hizo en chino con
los nombres de los INSTRUMENTOS (节约能源法, 重点用能单位, 能源利用状况报告), no con el acrónimo
inglés.** Seis pasadas consecutivas de esta flota lo declararon como hueco; esta lo midió.

- 🔴 **Corrección de premisa:** la **Ley de Conservación de Energía** (《节约能源法》) **vigente
  sigue siendo la de 2007 con la enmienda de 2016**. El informe del grupo de inspección de
  aplicación de la Comisión Permanente de la APN (**2025-12-26**) pide revisar las medidas
  administrativas y **actualizar dinámicamente el censo de unidades clave**; y el documento
  conjunto de las Oficinas Generales del Comité Central y del Consejo de Estado de **abril de
  2026** todavía dice **«加快修改节约能源法»** (*acelerar la modificación de la ley*). ==> **A
  abril de 2026 la reforma NO estaba terminada. Quien venda «la nueva ley china de 2026» está
  vendiendo un borrador.**
- **Umbral y censo, medidos.** Umbral nacional: **≥10.000 tec/año** de consumo energético
  integral; variantes provinciales más bajas (**Jiangxi ≥5.000 tec**). **Pekín: lista 2026 de 508
  unidades clave** con umbral **≥5.000 tec**. **Shanghái: 930 unidades clave en 2025**, obligadas
  a presentar el **informe de situación de utilización de energía** *y* el **informe de emisiones
  de GEI** de 2025 **antes del 2026-06-30**, bajo el nuevo régimen de **doble control de emisiones
  de carbono (碳排放双控)**.
- 🔴 **Hueco declarado dentro del hallazgo:** **用能权交易** (comercio de derechos de uso de
  energía) y **节能量交易** (comercio de cantidad ahorrada) **no devolvieron nada**: no se puede
  confirmar su estado. **Y el instrumento chino es un INFORME, no un título negociable** — lo
  cual lo hace estructuralmente distinto de Europa y parecido a Chile.

**India — la conversión del título, y es el hallazgo de diseño de la región.** El **ESCert** del
esquema **PAT** (1 tep ahorrada) se sustituye por el **CCC** del **CCTS** (1 tCO₂e evitada); el
registro pasa a **Grid-India** y la negociación a bolsas registradas por **CERC** (IEX, PXIL,
HPX); los primeros objetivos cubren **dos** años fiscales (2025-26 y 2026-27), más cortos que los
ciclos trienales del PAT; PAT está en su **séptimo ciclo**. ⚠️ **Conflictos no resueltos:** si el
primer CCC ya se negoció (una guía dice «operativo desde julio de 2026», otra que las primeras
operaciones se esperan a finales de 2026 — **se prefiere la segunda por coherencia interna y no se
afirma ninguna**); y qué sectores migran (acero/cemento/aluminio sí, distribuidoras eléctricas
seguirían en PAT). **Todas las fuentes son blogs de consultoría, no notificaciones de BEE ni de
CERC.** Oferta: `ESCert` **4 / 0**, `carbon credit trading scheme india` **6 / 0**.

**Japón y Corea — regulación de IA sí, deber de ahorro certificado no medido.** Corea: **AI Basic
Act en vigor desde enero de 2026**, con multas de hasta **30 M de wones** y periodo de gracia de
al menos un año; **KEPCO desarrolla un modelo de IA para optimizar la red**. Japón: **AI Promotion
Act** vigente desde junio de 2025 **sin sanciones**, y **segundo Plan Básico de IA aprobado en
julio de 2026** (documento de estrategia, no norma). 🔴 **Hueco declarado: NO se midió el régimen
japonés ni coreano de obligación de ahorro energético (省エネ法 / Top Runner, y el equivalente
coreano). No se alcanzó fuente japonesa ni coreana sobre este plano.**

🟢 **Oportunidad regional.** Dos productos distintos y no intercambiables: en **India**, el
**puente de unidad auditado** ESCert→CCC (Receta 113), que es un problema de trazabilidad, no de
cálculo; en **China**, el **expediente único** energía+GEI desde un solo inventario (Receta 114),
cuya fecha dura ya está puesta (**2026-06-30** en Shanghái).

#### 🆕 Pase 34 (2026-12-06) — APAC · la certificación de sostenibilidad del combustible: **la región se parte en dos dentro del mismo plano — uno de sus dos mayores mercados NO tiene el deber y el otro acaba de crearlo con fecha**

Es el contraste más limpio que esta pasada encontró, y sirve para no vender lo mismo en los dos sitios.

**India NO tiene el deber.** Según el informe anual de biocombustibles del **USDA FAS** de julio de
2026 (**IN2026-0039**), **India no tiene requisitos obligatorios de certificación de intensidad de
carbono para los biocombustibles puestos en el mercado interno**, y además **prohíbe la importación
de biocombustibles destinados a mezcla** con su suministro doméstico, tanto etanol como biodiésel. El
mismo informe menciona una **propuesta** para que las plantas certifiquen la intensidad de carbono
por sistemas propios o por terceros, pero el extracto está truncado y **no se pudo confirmar si se
adoptó**. Sobre la mezcla: las fuentes **no concuerdan en la fecha** en que se alcanzó el **E20**
—mayo de 2025 según el USDA, noviembre de 2025 según otra, o el año de suministro 2025-26—, el
**BIS** ha emitido normas técnicas para **E22, E25, E27 y E30** que **no son un mandato**, y una
aclaración gubernamental de julio de 2026 indica que **no se había decidido** subir la mezcla
nacional por encima del 20 %. ⇒ 🔴 **Sin deber de certificar no hay plano de software. Se declara, no
se rellena.**

**Indonesia acaba de crearlo, y nace con plazo.** El **Reglamento ESDM 3/2026** hace **obligatoria la
certificación ISPO** para los productores de biodiésel y de las demás bioenergías de base palma
—alcance declarado: **biodiésel, biogás y biomasa**—. Entró en vigor con su promulgación y la
exigencia de certificación es **plenamente exigible el 20 de marzo de 2027**. El gobierno declara
además que busca **fortalecer el reconocimiento internacional** de su certificación. Escala: ISPO
cubría ~**6,5 millones de hectáreas**, ~**39 %** del área plantada (dato a mayo de 2025), y la
asignación de biodiésel de palma de 2026 se fijó en **15,65 millones de kilolitros**.

⚠️ **Conflicto de fuentes que NO se promedia y que no afecta al deber:** sobre el nivel de mezcla, un
informe del USDA FAS sostiene que el mandato se elevó de **B40 a B50 en julio de 2026**; reportes de
enero de 2026 afirman que **B50 se descartó** para el año y que se mantiene **B40**; y un análisis
posterior sostiene que en 2026 continuó el **programa B40 obligatorio sin implementar B50 a escala
nacional**. **No se promedia y no se cita un nivel.** La obligación de **certificar** no depende del
nivel de mezcla, y es ella la que crea el plano.

🟢 **Oportunidad regional.** Un solo producto y una sola plaza: el **expediente ISPO con trazabilidad
hasta la parcela y calendario de exigibilidad** para Indonesia (**Receta 120**), que es el libro mayor
de la **Receta 116** con el esquema ISPO como **parámetro**, no un producto distinto. **En India no se
vende certificación: no existe el deber.** Lo vendible allí, si algo, es la propuesta aún no
confirmada —y eso es prospección, no una oportunidad medida.

🔴 **Huecos declarados de la región, para que el silencio no se lea como cobertura:** **China, Japón,
Corea del Sur, Australia y Nueva Zelanda NO se midieron en este plano.** No se buscaron sus
instrumentos de certificación de sostenibilidad de combustibles, ni su oferta de software. La única
mención de Japón que aparece es indirecta y ajena al deber: ISCC señala que su recuento total de
certificados incluye certificados de otros esquemas, **por ejemplo el FIT japonés**. Eso no es
cobertura de Japón.

#### 🆕 Pase 35 (2026-12-07) — APAC · la etiqueta energética del producto: **la región donde el deber se renovó ENTERO en 2026, con catálogo, fechas por categoría y QR obligatorio — y cero software**

**China · el catálogo se reemplazó este año, y las fechas son por producto.** La NDRC y la SAMR
emitieron el **anuncio 发改环资规〔2026〕550号**, fechado **2026-04-20** y publicado **2026-04-30**,
adoptando el **Catálogo de Productos Sujetos a Etiquetado de Eficiencia Energética (edición 2026)**:
**37 categorías de producto** y **reglas de aplicación revisadas para 7 tipos**.

| Entrada en vigor | Producto |
|---|---|
| **2026-06-01** | Luminarias LED de vía y túnel · **frigoríficos domésticos** |
| **2026-07-01** | Proyectores |
| **2026-08-01** | Sistemas domésticos de calentamiento solar de agua |
| **2026-11-01** | Campanas extractoras y ventiladores de uso doméstico y similar |
| **2027-04-01** | Lavadoras eléctricas y lavadoras-secadoras |
| **2027-09-01** | Productos LED de iluminación interior |

Normas asociadas: **GB 37478-2025** (LED vía y túnel), **GB 32028-2025** (proyectores),
**GB 26969-2025** (calentamiento solar doméstico). **Periodo de gracia de dos años** para fijar la
etiqueta en producto fabricado o importado antes de la fecha de aplicación.
⚠️ **TÜV SÜD y HKTDC dan fechas distintas para algunos productos**; la tabla sigue a HKTDC y **debe
reverificarse contra el texto de la NDRC antes de usarse ante un cliente** (`1079-G4`).

**India · el etiquetado pasó a obligatorio el 2026-01-01 y la regulación se reescribió.** El
*star labelling* del BEE es **obligatorio desde el 2026-01-01** para **frigoríficos, televisores,
cocinas de GLP, torres de refrigeración, enfriadoras, congeladores, transformadores de distribución
e inversores solares conectados a red** — categorías que pasaron de voluntarias a obligatorias. Las
reglas se emitieron como las ***Appliance Labelling & Compliance Regulations, 2026***, descritas como
un marco único y exigible que gobierna etiquetado, estrellas, **trazabilidad por código QR**, tasas,
ensayo y vigilancia del mercado. El BEE **elevó los umbrales ISEER de cada banda en torno a
10-14 %**: un equipo con ISEER 5,00 que era 5 estrellas en 2025 queda en **4 estrellas** con las
normas de 2026. Y el BEE anunció a principios de 2026 un **refuerzo de la vigilancia dirigido
específicamente a etiquetas falsas o infladas**.
⚠️ **Fuentes secundarias (consultoras de cumplimiento) que se contradicen** sobre si los ventiladores
de techo entran y sobre la caducidad de las etiquetas vigentes hasta 2025. **Verificar contra
`beestarlabel.com` o la Gazette antes de citar** (`1079-G5`).

**Japón · el deber del minorista es de MEDIOS, no de resultado, y eso explica el cero.** El
programa **Top Runner** fija objetivos por categoría; la etiqueta de ahorro energético se normalizó
en **JIS en 2000**; existen **dos etiquetas** —una del fabricante y una **etiqueta uniforme de
ahorro energético orientada al punto de venta**, con calificación multinivel contra el objetivo
Top Runner—. 🔴 **Pero la obligación del minorista de informar de la eficiencia es de *mejor
esfuerzo*, no estricta.** ⇒ **Donde el deber no es exigible, no hay población de obligados, y no hay
software**: la predicción de `T193` se cumple en una tercera jurisdicción.
⚠️ **No se pudo confirmar ninguna revisión de 2026 del etiquetado minorista japonés.** Una página
fechada abril de 2026 menciona un *«Unified Energy-Saving Retail Labeling Framework»* de ANRE/METI
**sin nombrar documento ni fecha**; se descarta como no corroborada. El único instrumento japonés de
2026 localizado es una ley de edificios con un *Upper Housing Top Runner System* en vigor
**2027-04-01**, que es **otro plano** (`1079-G6`).

**El cero de oferta, medido.** `china energy label` → **1 repositorio**.
`top runner energy efficiency` → **1**. `BEE star label` → **8**, ninguno de ellos un sistema de
cumplimiento. ⇒ **La región con el calendario regulatorio más denso del mundo en 2026 tiene la
oferta abierta más delgada del plano**, y ningún repositorio implementa el catálogo chino ni las
regulaciones indias de 2026.

**Oportunidad APAC, y tiene vencimiento:** quedan **menos de cuatro meses** hasta la entrada china de
**2027-04-01** (lavadoras) y **el QR de trazabilidad indio ya es exigible**. El producto es un
**expediente de catálogo multi-jurisdicción con las fechas como parámetro fechado, no como constante
compilada** (`Receta 127`) — exactamente la forma que esta KB viene recomendando desde el pase 24.


#### 🆕 Pase 36 (2026-12-07) — APAC · el acceso al dato de consumo: **la región con el régimen estatutario más maduro del mundo (vivo desde 2022) y un plazo que venció HACE SIETE DÍAS — y el Estado archivó justo la pieza energética**

**El régimen.** Australia, **Consumer Data Right (CDR)**, creado por la **Parte IVD de la
*Competition and Consumer Act 2010*** y extendido de banca a electricidad por la *Consumer Data
Right (Energy Sector) Designation*. **Vivo en el National Electricity Market desde noviembre de
2022** — el régimen de portabilidad de datos energéticos más antiguo en producción de los medidos
en esta KB.

★★ **La arquitectura de roles es única y hay que entenderla antes de proponer nada:**

| Parte | Rol | Puede responder a una petición del consumidor |
|---|---|---|
| **Comercializadores (retailers)** | *data holder* **primario** | ✅ sí |
| **AEMO** | *data holder* **secundario** | 🔴 **NO directamente** |

🔴 **AEMO no puede responder a una petición de datos.** El comercializador pide el dato a AEMO y
**responde él** al consumidor. Los datos de medición, el *NMI standing data* y los datos de DER viven
en AEMO; la obligación de entregarlos vive en el comercializador. ⇒ **El integrador se enfrenta a un
dato cuya custodia y cuyo deber están en entidades distintas.** Es la inversión exacta del modelo
europeo, donde el `Metered Data Administrator` es a la vez custodio y obligado.

**La capa nueva, y una fecha que acaba de pasar.** *National Electricity Amendment (Real-time data
for consumers) Rule 2025 No. 12*, regla final de la AEMC de **2025-12-18** — **distinta del CDR**:

| Hito | Fecha |
|---|---|
| Regla final de la AEMC | **2025-12-18** |
| Entrada en vigor del *Schedule 1* | **2026-11-26** |
| 🔴 **AEMO debe publicar los procedimientos de datos en tiempo real** | **2026-11-30** ← **hace 7 días** |
| Cambio de la *meter minimum services specification*: todo contador nuevo debe comunicar en tiempo real por inalámbrico | **2028-11-30** |

AEMO publicó un *Real-Time Data Procedure* **v1.0 de 2026-05-04** y versiones marcadas y limpias de
**2026-10-28**, con **fecha de efecto 2028-11-30**. ⚠️ **NO está confirmado que AEMO cumpliera el
plazo del 2026-11-30**: las páginas consultadas no indican fecha de publicación de los
procedimientos finales. **Hueco declarado** — es una sola comprobación en `aemo.com.au` y el próximo
pase debería cerrarla.

🔴 **La medición que define la región: `cdr energy australia in:name,description` → 1 repositorio.
`consumer data right energy` → 5, de los cuales 3 son ruido cripto.** El único artefacto real es
`ConsumerDataRight/mock-data-holder-energy` (5 ★, **MIT**, «Copyright (c) 2022 Commonwealth of
Australia»), **archivado el 2023-11-29** — mientras sus seis hermanos de banca siguen vivos con push
de 2026-10-15. Ver `T214`: **de siete repos del Estado australiano, el único archivado es el de
energía.**

⇒ **Cuatro años de régimen en producción y la oferta abierta es un repo archivado de 5 ★.** Es el
contraste más fuerte de este plano entre **madurez del deber** y **tamaño de la oferta**, y confirma
`T207`: el CDR exige consentimiento, acreditación y revocación — tres saltos — y la oferta se hundió.

🔵 Contexto regional: la NEA china emitió en **mayo de 2026** un plan de acción con **51 escenarios de
aplicación** de IA a energía y objetivo de capacidad a 2030; Vietnam introdujo en **enero de 2026** la
primera tarifa binómica para almacenamiento en baterías de ASEAN. Ninguno toca el acceso al dato de
consumo. **Fuera de Australia, el plano está sin medir en APAC** — hueco declarado.
#### 🆕 Pase 37 (2026-12-08) — APAC · el deber declarativo del centro de datos: **otra MAGNITUD de deber — aquí el indicador no se reporta, se IMPONE EX ANTE como condición de obra y de licencia**

**La región no pide un informe: pone un techo.** Y eso cambia el producto por completo.

| Jurisdicción | Instrumento | Qué obliga |
|---|---|---|
| **China** | 🔴 **norma nacional obligatoria** | `PUE ≤ 1,5` en centros **nuevos, reconstruidos y ampliados** **desde noviembre de 2022**; la norma **se está endureciendo** |
| **Singapur** | 🔴 **licencia** (*Digital Infrastructure Bill*) | **Licencia obligatoria** para todo centro con **≥3 MW** de carga crítica de TI, **existentes y nuevos**, con requisitos de `PUE` **a fijar por reglamento** y **multas de hasta 1 M S$** |
| **Singapur** (vía licitación) | pliego, no norma general | `PUE` **1,3** en adjudicaciones de 2023 y **1,25** en propuestas seleccionadas en **agosto de 2026** |

⇒ ***!!! **UN CAP EX ANTE Y UN INFORME EX POST NO SE SIRVEN CON EL MISMO ENTREGABLE: EL CAP SE
HOMOLOGA EN OBRA (ingeniería térmica, elección de refrigeración, memoria de cálculo ANTES de
construir) Y EL INFORME SE AUDITA DESPUÉS (trazabilidad de contadores). EN APAC EL INTERLOCUTOR ES EL
PROYECTO, NO EL DEPARTAMENTO DE CUMPLIMIENTO — y el ciclo de venta es el del EPC, no el del
reporting anual.*** !!!*** Es la **tercera vez** que esta KB mide un deber APAC con forma de
*especificación de fábrica* en vez de *registro* (tras el limitador de velocidad sellado y la
inspección anual china del plano de automotive): **el patrón regional es consistente y debe asumirse
como el supuesto por defecto en APAC.**

🟢 **Consecuencia medible y vendible:** donde el deber es un cap de obra, **cero mapa, cero registro
público, cero envío anual — y por lo tanto CERO de la pila de reporting europea se reutiliza.** El
`PUE` se conoce **en el diseño**, no al cierre del ejercicio.

🔴 **FECHAS DE SINGAPUR DISPUTADAS ENTRE TRES FUENTES SECUNDARIAS**, y se declara en vez de elegir
una: una dice que el Parlamento **aprobó** el proyecto el **2026-10-07**; otra, que sólo tuvo
**primera lectura el 2026-09-08** y esperaba segunda; una tercera, que **no se ha presentado**. **El
nivel exacto de `PUE` exigible sigue sin fijarse en todas las versiones.** ⚠️ **Y el resto de APAC
está SIN MEDIR en este plano: Japón, Corea del Sur, India, Australia y ASEAN no se consultaron** —
el hueco regional más grande del pase.

#### 🆕 Pase 38 (2026-12-08) — APAC · el *ride-through* de la gran carga: **aquí el deber no es una norma de fiabilidad ni un contrato: es una CONDICIÓN DE LICENCIA DE OBRA, y por eso llega antes de que el centro exista**

Fuente **secundaria** y fechada.

- **Singapur, Malasia y Corea del Sur** exigen a los promotores de centros de datos **planes de
  almacenamiento en batería y de gestión de restricción** junto a la **evaluación de impacto en
  red**. ⇒ **El requisito se verifica **ex ante**, como condición de permiso, no **ex post** como
  cumplimiento operativo.
- **Johor (Malasia) prohibió** la construcción de nuevas instalaciones **Tier 1 y 2** por la presión
  sobre la infraestructura **de agua** — no de electricidad.
- **China:** **State Grid** desarrolló una plataforma de orquestación por IA **a escala de ciudad**
  que integra previsión, negociación, regulación y liquidación en un solo sistema operativo. ⚠️
  **`"GB 38755"` → 0 repositorios**: no localicé el instrumento de código de red chino aplicable a
  la carga, y **no afirmo que exista un deber de *ride-through* de carga en China**.
- **India:** el reto pasó de **añadir capacidad** a **garantizar fiabilidad**, con nuevos corredores
  de transmisión y licitaciones de almacenamiento para estabilizar **más de 200 GW** de renovables;
  los retrasos de entrega de red son el cuello de botella reconocido.
- **Japón:** la conexión a red es el embudo — **~90 %** de los centros de datos están en las
  regiones de las dos mayores ciudades (libro blanco energético gubernamental citado por una
  consultora); crecen los **PPA corporativos** de renovable para atender demanda de IA.
- **Inversión:** **>160.000 M USD** comprometidos por AWS, Google, Microsoft y Oracle en
  Asia-Pacífico entre **enero de 2024 y mayo de 2026** (McKinsey), con India y Japón entre los
  mayores receptores.

⇒ ***!!! **LA CONSECUENCIA PRÁCTICA ES UN CAMBIO DE INTERLOCUTOR Y DE CALENDARIO: EN NA SE LE
RESPONDE AL OPERADOR DE RED CON UN MODELO; EN APAC SE LE RESPONDE A LA AUTORIDAD DE LICENCIA CON UN
PLAN DE ALMACENAMIENTO Y DE RESTRICCIÓN, ANTES DE CONSTRUIR. Es el mismo deber físico convertido en
requisito de proyecto, y quien llegue con el estudio hecho compra plazo de permiso — que en esta
región es el recurso escaso.*** !!!***

🔴 **Y el recordatorio de Johor: el límite que detuvo la obra fue el AGUA, no el vatio.** En un
plano de energía, el permiso puede caer por otro recurso, y el `WUE` del pase 37 es exactamente el
indicador de ese otro recurso. **Los dos planos se venden juntos en APAC.**

⛔ **NO CITABLE:** los **5 billones de USD** de inversión energética para Asia hasta final de década
(un solo banco) y los **>160.000 M USD** de los hiperescaladores (una sola consultora); el
**~90 %** japonés llega por cita de consultora sobre un libro blanco que **no leí**. ⚠️ **No medí
ningún deber de conducta de carga en India ni en Japón: busqué y encontré cuellos de botella de
conexión, no obligaciones de *ride-through*. Declarado como hueco, no como ausencia.**

### Actualización del pase 39 (2026-12-08) — APAC · la metrología legal del contador: **la India acaba de meter al ESTADO en el software del contador y en su reverificación periódica, y es la única región con perfil nacional de implementación PERMISIVA**

**El instrumento, y es nuevo.** Las **Legal Metrology (General) Fifth Amendment Rules, 2026** añaden
una **Parte XIV «Active Electrical Energy Meters»** al **Octavo Anexo** de las *Legal Metrology
(General) Rules, 2011*. Cubren requisitos **metrológicos, técnicos, de ensayo, de aprobación de
modelo, de SEGURIDAD DEL SOFTWARE y de verificación**: **verificación inicial** obligatoria,
**reverificación** de los contadores reparados o alterados, y **períodos de reverificación
prescritos para categorías de contadores en servicio**. Entrada en vigor **180 días después de la
publicación**.
⚠️ **La fecha exacta de gazeta no la localicé**: el «≈ marzo de 2027» es **aritmética sobre los 180
días** a partir de una publicación *reportada* a finales de septiembre de 2026, **no un dato leído**.
⚠️ **Y no confundir con las *Fourth Amendment Rules, 2026*** (sustitución de pesas patrón en la
verificación, vigentes 2026-07-04): **no son de contadores**.

**Las capas que ya existían y concurren con la nueva.** Bajo la **Smart Meters (Quality Control)
Order, 2023** los contadores inteligentes deben conformar **IS 16444** y llevar **certificación
BIS**; el módulo de comunicaciones se certifica aparte por **TEC/MTCTE**. ⇒ ***!!! **UN CONTADOR
INTELIGENTE EN LA INDIA ACUMULA AHORA TRES SELLOS DE TRES AUTORIDADES DISTINTAS —BIS (producto), TEC
(radio) Y LEGAL METROLOGY (medida y SOFTWARE)—, Y EL TERCERO ES NUEVO. Es la pila de cumplimiento más
densa de las cuatro regiones, y la única donde el Estado se mete explícitamente en el software.*** !!!

🟢 **Y es la única región con implementación abierta de su propio perfil nacional.** `IS 15959` (el
perfil DLMS indio) → **2 repositorios, y los dos son de `cB-Sigma`, los dos Apache-2.0**:
[`cB-Sigma/dlms`](https://github.com/cB-Sigma/dlms) (Go puro, HDLC, *gateway*, **suites de seguridad
0-2**, firma general, OBIS) y [`cB-Sigma/dlms-sim`](https://github.com/cB-Sigma/dlms-sim)
(**contadores simulados con perfiles IS 15959** + concentrador). ⇒ **Perfil nacional + banco de
simulación, los dos permisivos. North America no tiene equivalente de ninguna de las dos cosas.**
→ `Receta 146`.

⚠️ **Lo que NO uso:** una fuente afirma que la India obliga a sustituir **todos** los contadores
estáticos por inteligentes a finales de 2026, lo que **choca** con el calendario de 2027 de la Parte
XIV. No lo pude confirmar y **no lo cito como hecho**.

**Contexto de política de IA de la región.** No hay modelo único: la **AI Basic Act** de Corea del
Sur está **en vigor desde 2026-01-22** y, según una fuente, impone deberes a la IA de **alto impacto
en energía**; la ley de IA de **Vietnam** siguió el **2026-03-01**; **Japón** promueve sin sanciones;
**Singapur, India y Australia** van por guía voluntaria. En centros de datos, reguladores de
**Singapur, Malasia, Tailandia e Indonesia** estarían atando métricas de eficiencia (**PUE**) a
asignación de capacidad e incentivos fiscales —Tailandia con **PUE ≤ 1,3** en su categoría BOI—.
⚠️ **Secundarias, no leídas.** 🔴 **Japón y China NO se midieron en este plano**: no localicé
instrumento de metrología legal de contadores para ninguno de los dos. **Es un hueco, no una
ausencia probada.**

#### 🆕 Pase 40 (2026-12-08) — APAC · el pasaporte digital de la batería: **dos deberes OPUESTOS en la misma región — la India mete al ESTADO a operar el portador y exige que la etiqueta CONCUERDE con el registro estatal; China no pide dato ninguno y pide que la batería NO SE INCENDIE**

**India (atribuido; `cpcb.gov.in` y `egazette.gov.in` no se alcanzaron):** las *Battery Waste
Management Rules* (2022) y su **enmienda del 2025-02-24** construyen un régimen de **REP con
trazabilidad digital** y auditorías de terceros. El obligado **se inscribe en el portal EPR
centralizado del CPCB** (`eprbattery.cpcb.gov.in`) **antes de poner baterías en el mercado**, y el
portal emite los certificados de REP cuando un reciclador registrado procesa residuo. El
**2026-02-18** el CPCB lanzó un **acceso único** (`epr.cpcb.gov.in`) que consolida todos sus portales
de REP; y hacia **septiembre de 2026** habilitó el envío de los **datos de etiquetado**, de forma que
**lo declarado en el portal debe corresponder exactamente con la etiqueta física de la batería**.
⚠️ **No hay enmienda de 2026 confirmada a estas reglas; el borrador de 2026 que circula es de
vehículos al final de su vida, no de baterías.**

⇒ 🥇🥇 **Es el espejo exacto de EMEA, y el contraste es el hallazgo de la región.** En Europa el
portador lo opera el **privado** y el Estado fija el esquema; **en India el portador lo opera el
ESTADO y el privado tiene que CONCORDAR con él.** **Censo: `"eprbattery"` → CERO repositorios.**
**Donde el Estado opera el registro no nace tier abierto, porque no hay infraestructura privada que
construir** — y el encargo que sí existe es un **RECONCILIADOR de dos registros que divergen**
(`Receta 151`), no un pasaporte. 🔵 **Segundo pase consecutivo de esta KB en que la India mete al
Estado dentro del software: el pase 39 lo midió en la reverificación del contador.**

**China (atribuido):** **GB 38031-2025**, *Safety Requirements for Power Batteries for Electric
Vehicles*, publicada el **2025-03-28** y **en vigor desde el 2026-07-01** para modelos nuevos
(**2027-07-01** para los existentes). Su cambio central es **prohibir fuego y explosión tras fuga
térmica** —**cero incendio y cero explosión durante 120 minutos**, contra los 5 minutos de margen de
la norma anterior— y añade **cortocircuito tras 300 ciclos de carga rápida** y **ensayo de impacto
inferior**. ⚠️ **Una fuente sectorial afirma que 16 fabricantes declararon conformidad a finales de
junio de 2026 pero que no encontró entrada de catálogo ni certificado del MIIT para ningún modelo.
NO CITABLE.**

⇒ 🔴 **El deber chino de este plano NO ES DE DATO: es un HECHO FÍSICO.** **Censo: `"GB 38031"` → 0 ·
`"GB38031"` → 0.** **Cero repositorios en todo GitHub.** 🔵 **Es exactamente el caso que automotive-p35
midió para el frenado automático de emergencia y del que extrajo su §174: cuando la salida del deber
es un hecho físico y no un fichero, no hay tier abierto por mucho que el permiso y el formato estén
abiertos, y lo vendible es la TUBERÍA DE EVIDENCIA alrededor del ensayo, no un lector.** **Este pase
lo reproduce en otra industria y en otro deber: segunda confirmación de §174.**

🔴 **Japón y Corea NO se midieron en este plano.** No localicé instrumento de pasaporte ni de
trazabilidad de batería para ninguno de los dos. **Hueco, no ausencia probada.**

**Contexto de IA de la región que toca a este plano** (secundario): la **National Energy
Administration** china publicó en **mayo de 2026** un plan de acción con **51 escenarios de aplicación
de IA y energía** y un objetivo de capacidad a 2030; una presentación del **ADB** cita de la IEA una
**tasa de adopción de IA en energía del 33 %** y atribuye el hueco a la **falta de política,
gobernanza y estándares**; **Vietnam** introdujo en **enero de 2026** la primera tarifa binómica de
ASEAN para almacenamiento en baterías; y **Honeywell y TCS** anunciaron en **febrero de 2026** una
alianza de operaciones autónomas con **India como primer mercado**.

#### 🛡️ Pase 41 (2026-12-08) — APAC · el deber sobre la capa agéntica: **China convirtió el deber en una LISTA DE 51 ESCENARIOS a los que se POSTULA, y la fecha de ese plan está EN CONFLICTO entre fuentes**

🥇 **El instrumento de la región no es una prohibición ni una clasificación de riesgo: es un CATÁLOGO DE
OPORTUNIDAD CON DINERO DEL ESTADO DETRÁS.** La **NEA** publicó una **lista definitiva de 51 escenarios
de aplicación de «alto valor»** repartidos en **ocho sectores núcleo** —entre ellos **redes eléctricas,
renovables, hidroeléctrica, térmica, carbón y petróleo y gas**—, y **las empresas energéticas pueden
aliarse con proveedores de IA y PRESENTAR PROPUESTAS a proyectos piloto respaldados por el Estado**.
📌 **Para Globant esto es, literalmente, un pliego abierto: es la única región de las cuatro donde el
deber de IA viene con una vía de financiación y un formato de postulación (`Receta 160`).**

⚠️⚠️ **LA FECHA DEL PLAN ESTÁ EN CONFLICTO Y NO LA RESOLVÍ. NO LA CITES.** Una fuente da un
**2026-04-08** con emisión conjunta de **NDRC + NEA + MIIT + Administración Nacional de Datos**; otros
medios lo describen como una publicación de **mayo**; y el **SCMP** dice que la lista de 51 escenarios
se anunció **DESPUÉS** de un plan publicado en mayo. **Tres relatos incompatibles sobre un mismo
instrumento.** Lo que sí parece firme: el objetivo es **2030** para elevar el suministro limpio a la
infraestructura de cómputo de IA y ampliar el uso industrial de IA en energía. **Antecedente: un
documento de opiniones NDRC–NEA de septiembre de 2025 fijó ocho áreas de escenarios «IA+» con metas a
2027 y 2030.** ⚠️ **Todo de prensa y resúmenes; ningún texto de la NEA leído.**

**Censo de la región — y declaro por qué NO lo hice en vez de dejar el silencio.** **El instrumento
chino no tiene identificador citable** (ni número de norma ni código), y `"NEA"` o `"51 scenarios"` son
sustantivos comunes que devuelven ruido. ⇒ **NO censé APAC en este plano, y la causa es que el deber no
es censable con el instrumento de esta KB.** 📌 **Esto completa la tipología de la celda North America:
hay deberes con NÚMERO (censables), deberes-GUÍA sin número (no censables) y deberes-CATÁLOGO sin
identificador (tampoco). Dos de las cuatro regiones de este plano caen fuera del instrumento.**

**Adopción, y es la única cifra que esta KB considera citable — ahora CON su causa declarada:** el
*deck* del **ADB** (Asia Clean Energy Forum, junio de 2026) da **33 % de adopción de IA en el sector
energético**, citando **IEA 2025**, y enumera entre las causas la **«falta de política, gobernanza y
estándares»**. 🔵 **Eso es exactamente el plano de este pase, dicho por un banco de desarrollo: lo que
frena la adopción en APAC no es el modelo, es la gobernanza — que es el entregable.**

**Resto del cuadro regional (secundario):** **Ember** calcula que la adopción amplia de IA podría
recortar hasta **67.000 M USD** de la factura energética regional hacia **2035**; **ArkTerra** cuenta
**24,2 GW** de capacidad de centros de datos anunciada en **nueve mercados APAC** para **2025–2030**;
**Vietnam** fue el primer gran mercado ASEAN con **tarifa binómica** formal para baterías
(**enero de 2026**); y **Honeywell + TCS** anunciaron en **febrero de 2026** una alianza de operaciones
autónomas con **India como primer mercado** — **que es, de todo el cuadro APAC, lo más cercano al plano
de este pase: autonomía vendida como producto donde el deber de gobernanza aún no existe.**

🔴 **JAPÓN Y COREA: SIN MEDIR, SEGUNDA PASADA CONSECUTIVA.** El pase 40 lo declaró hueco y yo lo vuelvo a
declarar. **No es cobertura; es deuda, y ya tiene dos pases.**


### 🏭 El deber de gestión energética — APAC (added 2026-12-08, pase 42)

**El umbral más laxo del plano está aquí, y es la región cuyas cifras MENOS se pudieron verificar.**

**China — Ley de Conservación de Energía.** «**Unidad clave** de consumo de energía» = consumo anual
**≥ 10.000 tce**, que convertido son **293,08 TJ/año** — **29× el umbral de auditoría de la UE**.
Obligaciones: **informe anual de energía**, y la autoridad **puede ORDENAR una auditoría** a la
unidad que carezca de sistema de control, no aplique las medidas o tenga baja eficiencia.
🔵 **Nota de forma que importa:** aquí la auditoría **no es periódica, es DISCRECIONAL** — un deber
condicionado, no calendarizado. **Eso cambia el producto: lo vendible es estar PREPARADO, no
entregar en una fecha.**
⚠️ **NO CITABLE:** que en 2026 el umbral baje a **5.000 tce**. Viene de **una sola fuente secundaria
que CONTRADICE el texto legal**. Lo que sí aparece en fuentes de política es un aviso de la **NDRC
(2024)** que extendió la supervisión a unidades de **≥5.000 tce** hacia finales de 2025, y una cifra
de **>20.000 unidades** por encima de 5.000 tce. **Trátalo como política de supervisión, no como
umbral legal.**

**India — PAT → CCTS.** *Designated Consumers* notificados por el gobierno central tras auditoría de
base del **BEE**, con **auditoría estatutaria firmada por auditor acreditado por el BEE**
(reglamento de **2010** sobre modo e intervalos de auditoría energética). **En transición al
Carbon Credit Trading Scheme**: los DC más intensivos en emisiones pasarían de metas de **SEC** a
metas de **intensidad de GEI** con **certificados de carbono**.
⚠️⚠️ **NO CITABLE, y es la deuda más grande de esta región:** los **umbrales por sector** (las guías
comerciales dan **20.000** contra **30.000 toe** en siderurgia — y 30.000 toe son **1.256 TJ**, el
umbral más laxo del plano); el **calendario PAT→CCTS**; si el primer ciclo de cumplimiento es
**FY2025-26** o la primera evaluación **2027-28**; y la **penalización**. **Ninguna se verificó en
notificación oficial.**

🔴 **Japón y Corea: SIN MEDIR en este plano.** Japón tiene un régimen de informe obligatorio para
grandes consumidores que **esta KB nunca ha medido**, y es la tercera pasada que se nomina. **Hueco
declarado, no cobertura.**

🟢 **Lo que APAC sí aporta, y es lo mejor del plano:** `MyEMS/myems` es **chino** (**776 ★ / 282
forks**, push **2026-12-08**) y es **la única plataforma EnMS real que existe**. ⇒ **la oferta
abierta de este plano la escribió la región con el umbral más laxo**, no la que tiene el deber más
duro. 🔴 **Y su licencia prohíbe quitarle el logo (§194): no es marca blanca.**

### 🏛️ El deber de reporte mayorista — APAC (added 2026-12-09, pase 43)

**El deber:** participación y reporte en el **NEM** australiano de **AEMO** —que **publica NEMWeb
abiertamente**—, más **JEPX** (Japón) e **IEX** (India).

**Lo que eso produce, medido: 170★ / 58 forks**, el segundo ecosistema del plano y **todo del lado
de la LECTURA del canal publicado**: [`aguinane/nem-reader`](https://github.com/aguinane/nem-reader)
(**MIT**, 56★/**29 forks**) parsea **NEM12/NEM13**, los formatos regulados de dato de intervalo;
[`cabberley/HA_AemoNemData`](https://github.com/cabberley/HA_AemoNemData) (⚠️ **GPL-3.0**, 39★);
[`djouallah/aemo_fabric`](https://github.com/djouallah/aemo_fabric) (**MIT**, 33★);
[`jufemaiz/aemo`](https://github.com/jufemaiz/aemo) (**MIT**, 24★);
[`ADGEfficiency/nem-data`](https://github.com/ADGEfficiency/nem-data) (18★, 🔴 **sin licencia**);
[`Erio-Harrison/nemweb-rs`](https://github.com/Erio-Harrison/nemweb-rs) (**MIT**).

**El artefacto más cercano al deber en la región es indio y no se puede usar como dependencia:**
[`abhiagrdm/Energy-Trading-AI-Agent`](https://github.com/abhiagrdm/Energy-Trading-AI-Agent) —sistema
**multiagente autónomo de vigilancia de mercado** para el sector eléctrico indio— **no tiene fichero
de licencia** (14 rutas y variantes de caja sondeadas, control `README`→200). Sirve de **referencia
de diseño**. Y [`vansh-attention/peakshift`](https://github.com/vansh-attention/peakshift) (3★)
optimiza despacho de baterías contra el **IEX**.
🔴 **`JackDevine/nembot` está PROHIBIDO:** la API dice `NOASSERTION` y el fichero es **PolyForm
Noncommercial 1.0.0**. 🔴 **`diatoner/nemcp` es AGPL-3.0** (34.523 B · `0d96a4ff68ad`): al
contenedor aislado.

**La oportunidad:** el formato regulado **ya tiene parser permisivo y con forks reales** (29 en
`nem-reader`), así que un encargo australiano **empieza por la capa de agentes, no por la de
ingesta** — el único plano de esta KB donde eso es cierto en APAC. **Receta 170.**
**Contexto que mueve presupuesto:** un regulador australiano reporta **~5 TWh/año en ~165
datacenters** y **67 GW de conexiones propuestas** en cola; Japón espera **triplicar** la demanda de
datacenter hacia 2034.
⚠️ **Deber medido por su CANAL DE PUBLICACIÓN, no por su norma** (`G43-5`): no se leyó ninguna regla
de reporte de AEMO, JEPX ni CERC. ⚠️ Las cifras de capacidad vienen de prensa secundaria y
**no reconcilian** entre sí (China 28,15 % del consumo regional vs «~70 % de la demanda de IA»).


#### 🆕 Pase 44 (2026-12-10) — APAC · el deber de conectar: **Australia es el único regulador del plano que trata al centro de datos como CARGA BASADA EN INVERSOR, con consulta cerrando el 2026-12-17 — y la oferta open source de la región es CERO NO MEDIDO, no cero demostrado**

**Australia (AEMO/NEM) — el embudo se publica:** **Connections Scorecard trimestral**; en la
entrega de **abril de 2026**, **67,3 GW** de proyectos avanzando por el proceso de conexión del
NEM, con **~la mitad baterías**. AEMO abrió una **guía interina para la conexión de cargas basadas
en inversor**, centros de datos incluidos, con **alegaciones hasta el 2026-12-17**, y una
**Streamlined Connection Process** con etapa opcional de **pre-solicitud** (webinar 2026-02-24).
El proceso lo gestiona el **NSP** que conecta, no AEMO directamente.
📌 **Es el único regulador del plano que mete la gran carga en la MISMA categoría técnica que la
generación —comportamiento de inversor— en vez de tratarla como un consumidor grande.** Eso enlaza
directamente con el régimen de *ride-through* del **pase 38**: **la misma capacidad técnica sirve
para los dos deberes y se cotizan juntos. Receta 177.**

**India — el contraste: derecho sin proceso.** **Sin política nacional de centros de datos y sin
proceso competitivo estándar de asignación de capacidad de red.** El *open access* es **estatutario
por encima de 1 MW** y **100 kW para *green open access*** (Reglas de 2022), pero **cada estado fija
wheeling, banking y conectividad**, con contratos y procedimientos propios. La **CEA** publicó
**normas técnicas de conexión en borrador en julio de 2026**; **Delhi (DERC)** eliminó el requisito
de estar conectado en **11 kV o más** para acceder a *green open access*. **MERC** sacó borrador de
reglas de *open access* 2026 con propuesta de **mandato de almacenamiento**.
⚠️ Varias fuentes de India son resúmenes de despacho o consultoría; las que describen «reglas 2026»
que atan subsidios estatales al abastecimiento renovable están **peor fundamentadas** y se marcan
como no confirmadas.

**Contexto de región:** muchas economías APAC siguen con **monopolios de utility respaldados por el
Estado**, lentos en adoptar tarifas flexibles o compra por acceso abierto (IBM). **Tailandia**
tramita reglas que permitirían a los centros de datos promovidos por el **BOI** contratar
**directamente** con generadores renovables. Un informe sitúa el software de gestión energética con
IA en APAC en **USD 1,14 B en 2026** creciendo al **22,15 % CAGR** — **fuente única, no citable
como consenso.**

🔴 **`G44-5` — APAC no tiene NINGÚN artefacto de software medido en este plano.** Se midió la norma
y el embudo; **no se buscó oferta open source específica de la región**, y el eje de idioma de §213
**no se aplicó a japonés, chino, coreano ni hindi**. **El cero de APAC es NO MEDIDO.**
🔴 **`G44-7` — Japón (`connect & manage`, OCCTO) y China sin medir:** dos de las mayores redes del
mundo quedan fuera del pase.

#### 🆕 Pase 45 (2026-12-11) — APAC · el deber de ensayar: **la única región con FECHA DURA, y la única del mundo donde el organismo certificador publica su banco de ensayo bajo MIT**

🥇🥇🥇 **La estructura que no tiene precedente en esta KB.** La certificación **CSIP-AUS v1.2**
(**`SA TS 5573:2025`**, antes `SA HB 218`) **se tramita a través de la ANU** —4–6 semanas típicas
según el Clean Energy Council—, y el banco de ensayo lo publica el **Battery Storage and Grid
Integration Program de la ANU** (`bsgip`), **bajo MIT**. **El certificador y el publicador del
instrumento son la misma institución.**

**Las fechas, que son las únicas duras del pase:**

- **1 de noviembre de 2026** — **Victoria**: todo inversor solar instalado debe cumplir **CSIP-AUS
  1.2** (United Energy; AusNet da la misma fecha para instalaciones nuevas).
- **1 de octubre de 2026** — **NEPKI ya no acepta** certificación a **CSIP-AUS v1.1a** (Clean Energy
  Council): todo a **v1.2 / TS 5573:2025**.
- **Finales de 2026** — **NSW**: los inversores nuevos y actualizados deberán soportar los
  requisitos del **Emergency Backstop Mechanism** del gobierno de NSW (Ausgrid).
- ⚠️ **Y además de certificar, hay que darse de alta en CADA distribuidora** en la que se quiera
  operar (Ausgrid, Endeavour Energy): **la certificación no es suficiente para instalar.**
- ⚠️ **`G45-3`: tres versiones de la fecha en fuentes distintas** (FAQ de la ANU de enero de 2026:
  «mediados de 2026»; CEC: «desde julio de 2026 en algunas jurisdicciones»; distribuidoras y estado:
  **1-11-2026**). **Se publica la mejor respaldada y se declara el conflicto.**

**El sustrato — seis repos de `bsgip`, los seis MIT leídos por bytes, los seis vivos:**

| Repo | Licencia (bytes) | ★ / forks | Push | Qué es |
|---|---|---|---|---|
| [bsgip/cactus-test-definitions](https://github.com/bsgip/cactus-test-definitions) | **MIT** (1.074 / 1.059 `aa671735a391`) | 11 / **12** | 2026-12-07 | 🥇🥇🥇 **Los procedimientos de ensayo de cliente CSIP-AUS en YAML**, versionados y en PyPI. **La norma como dato diffeable** |
| [bsgip/cactus-runner](https://github.com/bsgip/cactus-runner) | **MIT** (1.074 / 1.059) | 7 / 5 | 2026-12-08 | 🥇🥇🥇 El ejecutor del banco de cliente |
| [bsgip/envoy](https://github.com/bsgip/envoy) | **MIT** (1.074 / 1.059) | 29 / 26 | 2026-11-26 | 🥇🥇 Servidor de utility 2030.5 / CSIP-AUS de referencia. **La vertical del plano** |
| [bsgip/cactus-client](https://github.com/bsgip/cactus-client) | **MIT** (1.062 / **1.057** `0ed5d91d38d5`) | 2 / **7** | 2026-11-26 | 🥇🥇 Evalúa **servidores** desde un cliente virtual: el banco que necesita la **distribuidora** |
| [bsgip/cactus-orchestrator](https://github.com/bsgip/cactus-orchestrator) | **MIT** (1.074 / 1.059) | 3 / 2 | 2026-12-08 | 🥇 API de orquestación: convierte el banco en **servicio multi-inquilino** |
| [bsgip/cactus-ui](https://github.com/bsgip/cactus-ui) | **MIT** (1.062 / **1.057**) | 4 / 2 | 2026-12-07 | 🥇 La interfaz |

🔵 **Y el banco se depura en los dos sentidos: SwitchDin reporta haber pasado los 61 ensayos de la
suite v1.2 de servidor de utility y haber encontrado defectos que corregir en el propio proyecto
abierto CACTUS.** El proveedor depura el instrumento del certificador. **Eso es una señal de salud
del artefacto que ninguna métrica de estrellas captura.**

🥇🥇 **Y el agente del plano también es australiano, y es el único repo del mundo que casa
`"AS/NZS 4777"`:** [omari91/rt-grid-screening-agent](https://github.com/omari91/rt-grid-screening-agent)
(**MIT** 1.074 / 1.068 norm `66c8f4b5966b`, 0 ★, push 2026-11-06): agente + MCP de cribado LV/MV/HV
con flujo de carga **OpenDSS**, **SCR N-1**, **droop de AS/NZS 4777.2** y **recibos de auditoría
SHA-256**. 📌 **Los recibos de auditoría son la pieza que un regulador pide y que casi ningún
artefacto abierto trae.**

📌 **Oportunidad: pre-certificación como servicio, con fecha de caducidad conocida.** Correr
`cactus-runner` + `cactus-test-definitions` contra el aparato del cliente **antes** de entrar en la
cola de la ANU, y entregar el alta en cada distribuidora. **Recetas 182 y 183.**

⚠️ **`G45-5`: India, Japón, Corea y China NO SE MIDIERON.** APAC quedó cubierto **sólo por
Australia**. **Japón y China acumulan ya dos pases consecutivos sin medir** (`G44-7`).
⚠️ **`G45-8`: no se leyó el CONTENIDO de `cactus-test-definitions`** — si cubre la v1.2 completa o
un subconjunto. **Es el artefacto de mayor valor del pase y su cobertura real está sin medir.**

#### 🆕 Pase 46 (2026-12-11) — APAC · el deber de MANTENER la conformidad: **la región con las FECHAS más duras y SIN registro: opera por lista de producto aprobado y por ACUERDO DE CONEXIÓN — y la distribuidora pide el firmware más nuevo mientras el certificado cubre una versión nombrada**

- **Forma del deber (y por qué no es la más operativa, contra lo que predije):** Australia **no**
  tiene notificación a un registro de certificados. Tiene **listas de producto aprobado** —de las que
  los modelos no conformes **se retiran**— y, para equipo ya instalado, **un nuevo acuerdo de
  conexión**. El deber es real y con fecha, pero su registro es **privado de cada distribuidora**.
- **Fechas medidas:** **AS/NZS 4777.2:2020 Amd 2:2024** en vigor desde el **23-08-2025**, con los
  modelos no conformes **retirados de la lista aprobada**; los *updates* de firmware a esa enmienda
  **deben completarse antes de la venta**. Para un sistema **ya instalado**, hace falta **solicitar
  nuevo acuerdo de conexión** y que **todo el sistema** cumpla la norma de conexión vigente.
- **Victoria:** desde el **01-11-2026** los inversores instalados deben cumplir **CSIP-AUS 1.2
  (SA TS 5573:2025)**; el *backstop* de emergencia aplica a sistemas nuevos y ampliados **hasta
  200 kW** desde el **01-10-2024**, y a sistemas *legacy* cuyo inversor se reemplace fuera de
  garantía. La guía de distribuidora instruye literalmente **«asegúrese de que el equipo tiene el
  último firmware»** y **«compruebe que está en ajustes de Región A»**.
- **NSW:** despliegue **progresivo por LGA y código postal** desde **junio de 2026**, completando
  entre **octubre y diciembre de 2026**; la red de **Ausgrid** figura comenzando el **23-11-2026**;
  **no aplica a sistemas existentes** si no se amplían ni se reemplaza el inversor. Registro por el
  **NSW CER Installer Portal**. ⚠️ **Las fuentes comerciales se contradicen en las fechas de NSW**
  (una da «desde noviembre de 2026»); se publican las dos lecturas en vez de elegir una.
- 🥇 **La tensión que es el producto:** **la distribuidora pide el firmware MÁS NUEVO y el certificado
  cubre una versión NOMBRADA.** Las dos instrucciones pueden divergir y **nadie lo comprueba** — un
  comentarista del sector ya advierte de exigir que la conformidad sea **actual**, no «que viene en
  una actualización de firmware».
- **Lo que esta región sí aporta al mundo:** el **único banco de ensayo abierto del plano**
  (`bsgip/cactus-*`, **MIT**, del certificador acreditado) con **152 definiciones de ensayo en YAML**
  — y es **justo el que no apunta el firmware** (`§238`).
- **Oportunidad:** `Receta 188` — compuerta de versión **antes** del acuerdo de conexión, con recibo.
- ⚠️ **`SA TS 5573:2025` no leído** (norma de pago, `G46-4`); `cleanenergycouncil.org.au`,
  `energy.vic.gov.au`, `powercor.com.au` y `energex.com.au` **inalcanzables** (`§247`).
  **Japón y China: tercer pase consecutivo sin medir** (`G46-6`).

#### 🗂️ Pase 47 (2026-12-12) — APAC · el registro del equipo conectado: **el deber es MÁS exigente que el europeo y el tier abierto es UN repo de 0 ★ sin licencia — y la causa NO es falta de comunidad**

**El instrumento, y es serio.** **DER Register** de **AEMO**, creado por la determinación
**ERC0227** y operativo desde 2019-2020. Deber: el instalador o el **NSP** envía los datos del
equipo **en 20 días desde la puesta en servicio o el desmantelamiento** (Ausgrid). **En NSW y ACT
los instaladores envían DIRECTAMENTE a AEMO**, por el portal o por **aplicaciones móviles
registradas**; en otras redes **el NSP recoge el dato** y el instalador no necesita cuenta.

**Y 2026 lo está endureciendo:**
- **CER Installer Portal** de NSW: desde **mediados de 2026** los instaladores y comercializadores
  deben confirmar los detalles de la instalación por el portal nuevo y cerrar ahí los requisitos del
  DER Register; el **registro de dispositivo se introduce gradualmente durante el 2º semestre de
  2026**.
- **Clean Energy Regulator**: nuevos **requisitos fotográficos** para instalaciones de batería
  desde **2026-03-01**.
- **Australia Occidental**: **borrador en consulta de *DER data connection rules*, fechado 2026-12**
  — es el documento más fresco de todo el pase.
⚠️ **AEMO y el gobierno de NSW describen rutas DISTINTAS para el instalador de NSW** (envío directo
a AEMO frente al portal estatal). **No lo resolví**: cualquier propuesta debe confirmarlo.

🔴🔴 **Y aquí está el hallazgo: el corpus NO se publica, y el tier abierto se desploma.**
AEMO construye **informes y un cuadro de mando AGREGADOS**; el acceso al registro **por
instalación** se rige por los derechos de acceso a datos de instalación de medida de la
**NER 7.15.5**, y el acceso al portal exige **NMI y número de trabajo activos**.
**Censo: `AEMO DER register` = 1 repo** —
[`alec-shirazi/aemo-derr-data-etl`](https://github.com/alec-shirazi/aemo-derr-data-etl), **0 ★, SIN
LICENCIA, último push 2025-06-18** — y **`DER register installer` = 0**, **`CER installer portal` = 0**.

🥇 **La causa NO es falta de comunidad, y esto es lo que hace del par un experimento:**
`AEMO` devuelve **723** repos, con [`opennem/opennem`](https://github.com/opennem/opennem)
(**138★ MIT**, tocado **2026-12-10**), [`UNSW-CEEM/NEMOSIS`](https://github.com/UNSW-CEEM/NEMOSIS)
(**113★**, ⚠️ **GPL-3.0-or-later** pese al `NOASSERTION` de la API) y
[`aguinane/nem-reader`](https://github.com/aguinane/nem-reader) (**56★ MIT**). **La comunidad
australiana está MÁS estrellada en cabecera que la alemana del MaStR y aun así el registro tiene
un repo con cero estrellas.** ⇒ **La variable es la apertura del corpus, no la comunidad** (`T333`).

**La lectura comercial.** Es la región donde **el deber aprieta más y la ayuda abierta es menor**:
el instalador tiene 20 días, un portal nuevo a mitad de despliegue y **ningún software libre que le
ayude**. Se vende **el lado del instalador** — envío, acuse, conciliación con NMI y *job number* —
no el lado del analista (`Receta 192`).

⚠️ **`G47-2` es el hueco que puede tumbar esta lectura:** tengo la no-publicación del registro por
instalación **por ausencia de evidencia**, no por una regla leída. **Si un tercero sí puede
consultarlo, esta sección cambia de forma.** 🔴 **China y Japón: CUARTO pase sin medir** (`G47-5`);
**no afirmo ausencia**.

🔵 **Contexto de demanda (secundario):** PwC proyecta el consumo de los centros de datos de Asia
Pacífico de **320 TWh (2024) a 780 TWh (2030)**; el **ADB** cita una tasa de adopción de IA del
**33 %** y señala **falta de política, gobernanza y estándares** como freno; Temasek proyecta la
inversión en infraestructura de IA de Asia de **11 mil M USD (2025)** hasta **194 mil M USD (2030)**
con un aumento de **5,8×** en consumo energético asociado.

#### El deber de ACTUALIZAR el registro — APAC (added 2026-12-12, pase 48)

**Dos países, dos formas del deber, y ninguna se parece a Alemania.**

**Australia — el canal de escritura se está mudando AHORA, y por código postal.**

| Hecho medido | Valor |
|---|---|
| Deber | anotar en el **AEMO DER Register** en **20 días** de la **puesta en servicio *o* la baja** (Ausgrid) |
| 🔴 **Colisión de unidad** | Ausgrid dice **20 días**; AEMO FAQ y Essential Energy dicen **20 días HÁBILES** ⇒ desde el 2-nov, **22-nov** o **30-nov** |
| Canal nuevo | **NSW CER Installer Portal** sustituye la entrada directa a AEMO, **obligatorio por tramos de código postal**; Ausgrid consigna **23-11-2026** |
| Repos que escriben en el registro | **0** por tres vías (`AEMO DER Register submit`, `CER Installer Portal`, `aemo installer portal`) |

⇒ 🔴 **Durante la transición coexisten DOS canales obligatorios según el código postal del
emplazamiento.** Resolver «¿a qué canal va ESTA anotación hoy?» es trabajo facturable **con fecha
de caducidad conocida** (`Receta 199`). ⚠️ **La tabla de tramos con su fecha no está establecida**
(`G48-4`), y parte del fondo documental es de 2020.

**Japón — entra en esta KB tras CUATRO pases nominado y no medido (`G47-5`), y su deber es
financiero y de residuo antes que registral** (`T355`):
- **Reserva de desmantelamiento obligatoria desde 07-2022** para FIT/FIP **≥ 10 kW**; admite
  **reserva interna** si el plan de negocio cumple criterios.
- **Propuesta MoE + METI:** plan de retirada **previo** para quien deseche **≥ 50 t** de paneles,
  con **cláusula anti-fraccionamiento** (retiradas de una misma planta en ~1 año = **un** desecho).
- **Aviso PREVIO a OCCTO** por los *Network Codes* para baja de planta **≥ 100 MW**.
- FIT/FIP **se cierra** para nueva solar en suelo ≥ 10 kW desde el ejercicio **2027** (arranca
  **2027-04-01**). ⚠️ **Misma fecha que cláusulas de la 3ª modificación de la MaStRV: son deberes
  distintos y NO se conflan** (`G48-3`).
- ⚠️ **Estado de la ley de reciclaje: fuentes en conflicto** (promulgada 2026 vs presentada a la
  Dieta). **No se publica cuál.**

🔴 **China: QUINTO pase sin medir** (`G48-8`). India y Sudáfrica, sin tocar.

**Contexto de la región:** demanda de datacenter **×4 en China** y **×5 en India** a 2035;
inversión de red china **>600.000 M RMB** en 2024 con **4 billones RMB** a 2030; State Grid opera
una plataforma de orquestación con IA a escala de ciudad; Japón es el mercado de derivados
eléctricos de mayor crecimiento; Johor prohibió datacenters Tier 1-2 por agua. **Lo que la región
sigue sin tener es un stack digital energético completo.**

**Oportunidad, en una línea:** en Australia, **resolución de canal + cortafuegos de unidad**
mientras dura la migración; en Japón, **expediente de fin de vida** (reserva + masa de residuo +
aviso previo), que **no es un producto de registro** (`Receta 200`).


#### El deber de RECTIFICAR el asiento erróneo — APAC (added 2026-12-13, pase 49)

🥇🥇🥇 **APAC es la única región del plano que trae su propio
dimensionamiento, y lo publica el regulador** (`T364`). AEMO midió su **DER
Register** y reportó que **sólo tiene números de serie correctos en el 75-85 %
de las instalaciones**; su actualización de 2025 añadió **cobertura regional
desigual**, mala calidad de números de serie e **información de norma
incorrecta**, y recomendó mejorar la calidad del dato **nuevo y existente** con
mejor recogida, cruce y validación.

⇒ 📌 **150-250 registros malos por cada 1.000** (`addressable_errors()`,
`compose/code/p49-rectification-trail/`). **Ninguna de las otras cuatro
jurisdicciones publica su tasa de error** y, por `T361`, **tampoco se puede
derivar del volcado**. ⇒ 🥇 **En APAC la propuesta se dimensiona con el número
del propio cliente; en las otras cuatro hay que vender primero una auditoría de
calidad — que es un entregable previo y facturable.**

🔵 **El reparto australiano es el segundo hallazgo, y es el patrón más vendible
del plano:** la **NER 3.7E** pone la obligación de aportar la información de DER
en los **network service providers**, mientras que **el instalador es la fuente
primaria del dato**. **Quien responde del deber no controla la fuente.** AEMO,
por su parte, **reconcilia** el registro contra otras fuentes —como la base de
medición— para evaluar la exactitud, y puede apoyarse en datos del **Clean
Energy Regulator** y en las bases de producto del **Clean Energy Council**.
⇒ **El entregable natural es el puente de conciliación NSP↔instalador.**

Clase: **`STANDING`**, **20 días** desde la puesta en servicio o activación.
🟢 **SLA firmable** (`sellable_sla()` → `True`), y es junto con Brasil la única
de las cinco donde lo es.

**Contexto 2026.** APEC hizo de **«AI+Energy»** una de sus tres prioridades del
año; el **ASEAN Power Grid** (MOU de noviembre de 2025, 11 estados) avanza con
apoyo de ADB y Banco Mundial; la **AEMC** australiana persigue un medidor
inteligente universal en el NEM **para 2030** más revisiones de precios y de
regulación de redes. ⚠️ **Esto último es dirección declarada en una
intervención, no un marco cerrado.** ⇒ 📌 **El medidor universal de 2030 es
exactamente lo que multiplica el padrón que hay que mantener correcto: la
ventana de la propuesta se abre ahora, no en 2030.**

🔴 **China, SEXTO pase sin medir** (`G49-8`). India y Sudáfrica, sin tocar.
**No se intentaron en este pase y no se heredan como medidas.**
### LATAM

#### 🧭 Pase 52 (2026-12-18) — LATAM · la puerta nº 25: **el deber está escrito con el reloj más corto de las cuatro regiones — y la norma que esta KB cita ocho veces fue MODIFICADA hace siete semanas**

🥇🥇 **Brasil, REN ANEEL nº 1.000/2021: la cadena completa, y en días HÁBILES.**

| Instancia | Plazo | ¿A quién? |
|---|---|---|
| Distribuidora | **5 días hábiles** · **10 hábiles** si requiere visita técnica | al consumidor, desde el protocolo |
| Ouvidoria de la distribuidora | **10 días hábiles** | al consumidor |
| Ventana del consumidor para escalar a la ouvidoria | **30 días** desde que recibe la respuesta | — |
| Agencia estatal conveniada, o ANEEL si el estado no la tiene | — | 🥇 **se abre si la ouvidoria NO responde en plazo** |

⇒ **Tercer caso del plano en que el vencimiento es la LLAVE.** Y **el reloj más
corto de las cuatro regiones**: 5 días hábiles frente a las 4 semanas alemanas,
los 45 días indios y los 15 días tejanos. 📌 **El obligado brasileño tiene menos
de la cuarta parte del tiempo que el alemán, y es también el único de los cuatro
que cuenta en días HÁBILES en la primera instancia** — lo que hace de los
festivos estatales un requisito de producto, no un detalle. Fijado en el arnés
(`Clock.business_days`, con control negativo).

### 🥇🥇🥇 El hallazgo de método: una etiqueta de «revogado por» es un ESCALAR sobre una derogación PARCIAL

Un catálogo jurídico comercial presenta la REN 1.000/2021 como **«revogado pela
Resolução Normativa ANEEL nº 1.174 de 27/10/2026»**, mientras que las versiones
consolidadas y la prensa sectorial la siguen tratando como vigente. **Comprobado
en una segunda búsqueda dirigida:** la REN 1.174 **no derogó la REN 1.000 en
bloque** — **redactó de nuevo algunos párrafos y derogó pasajes concretos**
(uno de los nuevos trata el plazo de reconexión), y además fija una notificación
al consumidor **en hasta 90 días desde su publicación** para regularizar
migraciones al mercado libre anteriores al Decreto nº 13.097/2026.

⇒ 🥇 **El campo «revogado por» del catálogo no está MAL: está mal PLANTEADO.**
Es la misma forma exacta que el `pase 50` midió en el campo de licencia —*un
escalar no expresa una disyunción*— y que este mismo pase vuelve a medir en
`chatwoot` —*tampoco expresa una partición*—. **Tercera aparición del mismo
defecto de tipo en tres dominios distintos: licencia, vigencia y alcance.**

🔴 **Y muerde a esta KB en su propio corpus.** `REN 1.000` aparece **8 veces** en
este KB, citada como norma vigente, y **la modificación es del 2026-10-27: siete
semanas antes de este pase, y ningún pase intermedio la detectó.** Esto es
exactamente la deuda nº 2 que `automotive` p1091 dejó a `energy` —*comprobá la
EDICIÓN de toda norma que un deber cite*— disparando sobre los datos ya
publicados en vez de sobre los nuevos. ⇒ **`G52-9`: los plazos de arriba se
publican como «REN 1.000 según fuentes consolidadas, con la REN 1.174 modificando
pasajes no determinados». NO se afirma que sigan vigentes al pie de la letra.**

### 🔵 Oferta abierta: dos artefactos, y uno lo publica el propio Estado

| Repo | ★ | Licencia | Qué es |
|---|---|---|---|
| [interlegis/interlegis.portalmodelo.ombudsman](https://github.com/interlegis/interlegis.portalmodelo.ombudsman) | 6 | 🔴 **sin fichero** | *«Sistema de ouvidoria e informações ao cidadão do Portal Modelo»* — **publicado por Interlegis, programa del Senado brasileño** |
| [evandrojr/Ombudsman](https://github.com/evandrojr/Ombudsman) | 8 | 🔴 **sin fichero** | *«Copy of the official ombudsman software»* — **copia, no origen** |

🥇 **Es el tercer plano de esta KB en que el OBLIGADO (o el Estado) publica su
propio sustrato** —como el banco de ensayo del certificador en el `pase 45` y el
verificador del Eichrecht en el `pase 51`—. 🔴 **Y las dos filas están SIN
LICENCIA, luego ninguna es embarcable**: software público y software libre no
son lo mismo, y esta casa lo mide por bytes cada vez.

🔵 **No establecido y declarado:** México, Chile, Colombia y Argentina, **sin
medir en este plano** (`G52-10`). `ouvidoria energia` → **0 repos**. 🔴 **Y una
atribución REGIONAL REHUSADA** (deuda 18): no se atribuye región a ningún repo
por el idioma portugués ni por el nombre del autor; `interlegis` se atribuye
porque **la institución está nombrada**, y `evandrojr/Ombudsman` se atribuye a
LATAM **sólo** por citar el software oficial brasileño, lo que se declara como
atribución más débil que la primera.

#### 🧭 Pase 51 (2026-12-17) — LATAM · la puerta nº 24: **el deber se está ESCRIBIENDO AHORA MISMO, y la consulta pública cierra en cuatro días**

🥇🥇🥇 **El hallazgo más accionable del pase, y es de calendario.** El **INMETRO**
publicó en el *Diário Oficial* del **2026-10-22** la **Consulta Pública nº 19**
con una propuesta de **Regulamento Técnico Metrológico (RTM)** para **sistemas
de recarga de vehículos eléctricos que venden energía** (corriente alterna), con
una ventana de **60 días** desde la publicación. Según el análisis consultado, el
plazo cierra el **2026-12-21** — **cuatro días después de este pase**.

**La trayectoria, para no venderlo como hecho consumado:** la *Comissão Técnica
de Metrologia Legal* empezó el trabajo formal sobre sistemas de recarga entre
**marzo y abril de 2026**, revisó el borrador inicial del RTM y recogió aportes
de industria, laboratorios acreditados e importadores. En paralelo, un grupo de
trabajo corre **Análises de Impacto Regulatório** sobre baterías y sistemas de
recarga, con estudios a concluir en **diciembre de 2026** — esa vía es de
**seguridad de producto, no de medida**. Y el **MME** cerró el **2026-11-30**
una consulta distinta (**nº 237/2026**) sobre diagnóstico de la infraestructura
de recarga y su conexión a la red.

🔴 **Estado real: BORRADOR. No hay texto final de ninguna norma.** ⚠️ **Y la
fecha de cierre NO está confirmada en fuente primaria:** las fuentes
secundarias muestran metadatos de publicación incoherentes entre sí, y
**`www.gov.br` está FUERA de la política de red de esta sesión** (`ENOTFOUND`),
igual que los cuatro hosts normativos europeos. `G51-5`.
📌 **Dato de método: la lista de hosts rechazados de esta KB llevaba 24 pases
siendo íntegramente europea y norteamericana; éste es el PRIMER host primario
LATAM que falla por la misma causa.** La laguna de fuente primaria es
**simétrica entre regiones**, no un sesgo contra LATAM.

**La consecuencia de encargo, y es temporal antes que técnica.** Brasil es la
única de las cuatro regiones donde el deber **todavía se puede influir**: hay una
consulta abierta sobre el texto. Para un cliente operador o fabricante, el
entregable inmediato **no es software**: es **lectura del RTM propuesto,
cuantificación del impacto sobre el parque instalado y contribución formal**.
El software viene después, y entonces **el sustrato europeo sí aplica**, porque
el RTM brasileño regula la misma magnitud (kWh vendido en punto de recarga) que
la Anlage 7 Nr. 6.7 alemana. **`Receta 216`.**

🥇 **Y la pieza abierta de la región que esta KB ya tenía, re-verificada hoy:**
`EquipoAnaliticaXM/API_XM` — **MIT leído por bytes** (1.071 B `b91dc1e718a0`,
*Copyright (c) 2020 **XM S.A. E.S.P.***), 78 ★, rama `master`, push 2026-11-25.
Es **el operador del mercado colombiano publicando su propia API analítica bajo
MIT**: no es del plano de metrología, pero **es la confirmación de que en LATAM
el sustrato abierto lo publica la institución**, no la comunidad.

#### Pase 50 (2026-12-15) — retención y supresión: **el deber existe por vía GENERAL (LGPD), no energética — y la región acaba de dar el caso de uso en negativo**

🔴 **Repos del plano atribuibles a LATAM: 0** (`P9` confirmada en su mitad LATAM).
**Instrumento de retención registral energética: 0 localizado.** Se declara.

**Pero la región no está vacía en el plano, y es por el otro extremo.** El
vocabulario sellado incluía `prazo de guarda` (**2.972 hits**, precisión baja,
genérico contable). Lo relevante es que **en Brasil el deber de supresión llega
por la LGPD, de aplicación general**, y el sector eléctrico la activa en cuanto
trata datos personales de facturación y de generación distribuida.

🥇 **Y el caso de uso apareció solo: la prensa sectorial brasileña documenta
DATOS DE FACTURACIÓN DEL SECTOR ELÉCTRICO EXPUESTOS.** Es, exactamente, el
riesgo que el § 9 alemán gestiona con plazos y custodio nombrado. ⚠️ **Fuente
secundaria (prensa sectorial); no se ha verificado el incidente en fuente
primaria ni en autoridad de control (`G50-8`).** **No puede ir a material de
cliente como hecho verificado.**

**Marco regulatorio reciente (secundario):** la Ley **15.269/2025** fijó
directrices para el almacenamiento de electricidad, y la **ANEEL** lo reguló en
2026 por las **Resoluciones Normativas 1.161/2026** (almacenamiento autónomo) y
**1.162/2026** (asociado a generación). ⚠️ **El registro primario de CONTRAN /
ANEEL sigue inalcanzable desde esta sesión** — tercer pase consecutivo
(`G50-3`).

**Mercado (secundario):** OLADE estima que la IA llegará a cerca del **5 % del
consumo eléctrico** de América Latina y el Caribe hacia 2035. Moody's señala a
**Brasil y Chile** como los mejor posicionados, con la **infraestructura
energética como principal obstáculo** a la adopción de IA en la región. Las
distribuidoras ya usan IA para previsión de demanda y operación en tiempo real.

🔧 **Oportunidad concreta, y es distinta de las otras cuatro regiones:** aquí **no
hay deber sectorial que citar**, así que la `Receta 210` **no se vende como
cumplimiento registral sino como RESPUESTA A INCIDENTE bajo LGPD**: minimización,
caducidad por finalidad y traza de acceso sobre datos de facturación.
📌 **Es la primera vez en la serie que esta KB puede nombrar el disparador de
compra de LATAM, y no es una norma: es una filtración.**

#### 🆕 Pase 28 (2026-12-02) — LATAM · el hogar protegido: **la titularidad existe por ley y 10,4 M de familias no la reciben — el hueco es de INSCRIPCIÓN, no de modelado**

**Ancla primaria (Brasil, y es la política más generosa del plano en cualquier región):**

- **Lei 15.235/2025**, sancionada en **octubre de 2025** (procedente de la **MP 1.300/2025**):
  **exención total** de la factura eléctrica para familias de renta baja inscritas en el
  **CadÚnico** con consumo **hasta 80 kWh/mes**.
- Gratuidad en vigor desde el **5-jul-2025**; ≈ **4,5 M de familias** con exención plena según
  Cámara y Senado. El MME habla de **115 M de consumidores** beneficiados entre gratuidad y
  rebaja (cifras oficiales que **no concuerdan** entre sí: se citan ambas con su fuente).
- **Desconto Social** desde el **1-ene-2026**: exención de la cuota anual de la CDE para
  familias con renta per cápita entre ½ y 1 salario mínimo, en facturas **hasta 120 kWh/mes**.
- Regulación de ANEEL: **REN 1.147/2025**.

**El hallazgo que define la oportunidad regional, y lo publica un repo de 0 ★ con licencia MIT:**

> [`diegocornelio/mapa-pobreza-energetica`](https://github.com/diegocornelio/mapa-pobreza-energetica)
> — **MIT** (1.061 B `8c3811b24248`), push 2026-09-12 — documenta que
> **10,4 millones de familias tienen derecho a la Tarifa Social de Energia Elétrica y no la
> reciben.**

**Esto reordena por completo la propuesta en LATAM.** En Norteamérica y EMEA el problema es
*probar que el corte fue legal*. En Brasil el derecho es **automático por ley** y mucho más
amplio —hasta la gratuidad total— y el fallo está **antes**: en el **emparejamiento entre el
padrón social (CadÚnico) y el padrón de la distribuidora**. Es un problema de identidad,
cruce de registros e inscripción asistida. **10,4 M de familias es un fallo de inscripción, no
de regulación ni de modelado energético.**

**Inventario LATAM del plano, completo y honesto (cuatro repos, y la licencia manda):**

| Repo | Licencia | ★ | Veredicto |
|---|---|---|---|
| [`diegocornelio/mapa-pobreza-energetica`](https://github.com/diegocornelio/mapa-pobreza-energetica) | **MIT** (1.061 B `8c3811b24248`) | 0 | **El único permisivo. Único punto de partida tomable** |
| [`dutracaue/tarifa-social`](https://github.com/dutracaue/tarifa-social) | **Sin licencia** (3 canales ∅) | 0 | Verificador de elegibilidad; inlicenciable |
| [`dutracaue/descontonaenergia`](https://github.com/dutracaue/descontonaenergia) | **Sin licencia** | 0 | Verificación del Desconto Social; inlicenciable |
| [`EL-BID/analise-cadunico`](https://github.com/EL-BID/analise-cadunico) | `NOASSERTION` (requiere lectura por bytes) | 3 | Análisis de CadÚnico del **BID** — el puente hacia el padrón social |

⚠️ **Huecos LATAM declarados tras buscarlos:** `"tarifa social"` devuelve **9 repos** y la mitad
no son de energía (una presentación sobre brecha digital, un trabajo de FIAP, un proyecto
nuclear). **Nada para Argentina** (tarifa social / segmentación), **nada para Colombia**
(estratos y subsidios), **nada para Chile ni México**. En este plano **LATAM es Brasil**, y es
un repo MIT de una persona.

**Oportunidad LATAM (concreta y secuenciada):** **fase 1 = motor de inscripción asistida**, no
analítica. Cruzar CadÚnico × padrón de distribuidora con
[`codeforamerica/shiba`](https://github.com/codeforamerica/shiba) (BSD-3, motor de solicitud de
prestaciones ya probado en producción pública) y
[`codeforamerica/balance`](https://github.com/codeforamerica/balance) (MIT, consulta de saldo
de prestación por **SMS** — el canal correcto para esta población), partiendo del mapa MIT de
`mapa-pobreza-energetica` para priorizar territorio. **El error de alcance que hay que evitar:**
vender «IA para pobreza energética» como modelo predictivo cuando el derecho **ya está
determinado por ley** y lo que falta es **matchear dos padrones y completar un formulario**.


#### Pase 26 (2026-12-01) — LATAM · continuidad del suministro: **R$ 1.002 millones pagados en compensaciones, y el litigio no es sobre el número sino sobre lo que se EXCLUYE de él**

**Grado de fuente: SECUNDARIO.** `gov.br/aneel` da **HTTP 000** por el proxy; las cifras vienen
de prensa sectorial brasileña y de documentos de terceros.

**Brasil tiene el régimen más explícitamente monetizado de las cuatro regiones, y la ventana
está abierta ahora.** Los indicadores de la **ANEEL** son **DEC** (duración equivalente de
interrupción) y **FEC** (frecuencia equivalente), más el **DGC**.

**Cifras (secundarias):**

- En 2025 las distribuidoras desembolsaron **R$ 1,002 mil millones** en compensaciones por
  violación de límites, frente a **R$ 1,122 mil millones** en 2024.
- Por **primera vez en el histórico** del *ranking de continuidade*, **todas** las
  distribuidoras de gran porte presentaron **DGC < 1,00**.
- La ANEEL abrió **tomadas de subsídios** para fijar los límites de **DEC y FEC de 14
  distribuidoras** para el ciclo **2027-2031**, con contribuciones hasta el **30 de octubre**.

**El hallazgo facturable, y es el mejor del pase:** existe un proceso en el **TCU** sobre
**indicios de distorsión** de los indicadores de **Enel-RJ**, centrado en los **expurgos** de
interrupciones en **situación de emergencia (ISE)**.

⇒ **La disputa no es la aritmética: es la clasificación.** Nadie discute cómo se promedia; se
discute **qué eventos salieron del denominador y con qué justificación**. Y eso se audita
**años después**, cuando la decisión operativa ya se tomó y el que la tomó puede no estar.
`expurgo interrupcao` → **`total_count` = 0**: **no existe una sola línea de código abierto
sobre el acto que decide mil millones de reales.**

**Resto de la región (secundario):** se reporta a **Colombia y Brasil** al frente en regulación
de IA (Quorum vía Argus), un impulso general a **desregular** generación y transmisión para
atraer inversión (AMI), y que **OLADE** señala brechas en redes, regulación, talento
especializado y conectividad. La nota técnica de OLADE de mayo de 2026 sobre legislación de
transición energética **no se pudo leer más allá del frontispicio**.

**Huecos declarados:** no se ubicó el régimen de continuidad de **Argentina** (ENRE),
**Chile** (CNE/SEC), **México** (CRE) ni **Colombia** (CREG) en este plano. `ARERA` 0,
y para LATAM sólo Brasil quedó documentado. **Se buscó, falta, y se dice.**

##### 985-LATAM — Oportunidades

- **985-LATAM-1 · El libro mayor de expurgos (el entregable del pase).** Un registro
  **inmutable y fechado** de cada interrupción excluida del DEC/FEC, con la **evidencia
  contemporánea** de la condición que justificó el expurgo (declaración de ISE, meteorología,
  estado de la red) **capturada en el momento del evento, no reconstruida en la auditoría**.
  El hecho que se discute en el TCU es *«este evento se excluyó en esta fecha, por esta razón,
  y aquí está lo que se sabía entonces»*. Es el mismo patrón que la Receta 84 (reproducibilidad
  del número ya presentado) y que el reconciliador P59 de automotive: **instantáneas inmutables,
  porque el hecho en disputa es un estado pasado.**
- **985-LATAM-2 · La ventana del ciclo 2027-2031 tiene fecha y ya pasó su consulta.** Los
  límites de 14 distribuidoras se están fijando ahora; una distribuidora que entre al ciclo con
  su serie histórica **mal depurada** queda con un límite mal calibrado por **cinco años**.
  Es una ventana con vencimiento, del tipo que el séptimo pase de esta KB identificó como el
  mejor momento comercial.
- **985-LATAM-3 · El riesgo que hay que decir en voz alta en el SOW.** Un sistema que
  **sugiere** expurgos es un sistema que sugiere reducir una compensación de mil millones de
  reales. **El agente clasifica, arma el expediente y recomienda; el expurgo lo declara una
  persona responsable y queda firmado.** Sin esa frontera escrita, el entregable es un
  pasivo regulatorio, no un producto. (Frontera heredada del pase 19 de education y confirmada
  por la guía de NERC en el bloque de North America.)
- **985-LATAM-4 · Sustrato de origen regional, honestamente: no hay.** `ANEEL DEC FEC
  continuidade` → **0 repos**. La KB ya tiene el puente **BDGD → OpenDSS** de ANEEL (catalogado
  en pases anteriores) para la **topología**; para el **indicador** no hay nada. Se construye.

### Pase 25 (2026-11-30) — ACV y huella de carbono: LATAM **tiene la infraestructura de datos pública y gratuita**, y el calendario regulatorio se cierra este mes

- 🔴 **SICV Brasil — y es un hallazgo de categoría distinta a un repo.** El **Ibict** (Instituto
  Brasileiro de Informação em Ciência e Tecnologia, gobierno federal) mantiene desde **2015** el
  **Banco Nacional de Inventários do Ciclo de Vida**, con **más de 200 inventarios públicos** y
  acceso **gratuito**, mayoritariamente del **sector agropecuario**, con **doble revisión**
  (calidad y datos) antes de publicar. Origen en una cooperación de **2004 con la EMPA** suiza, y
  consolidación financiada por los **Diálogos Setoriais UE-Brasil**. En 2025 se propuso por enmienda
  parlamentaria que el SICV sea el **repositorio nacional** de inventarios; en mayo de 2026,
  Ibict e **IBEC** acordaron ampliar inventarios con foco en economía circular.
  ➡️ **Es el contraste exacto con el patrón del plano:** en el resto del mundo el dato de
  inventario es el peaje de pago (ecoinvent, Nexus); **en Brasil el dato nacional es público y
  gratuito y lo publica el Estado.**
  ⚠️ **Reserva de instrumento, declarada:** el SICV es una **base de datos con portal
  (`sicv.acv.ibict.br`), no un repositorio de código** — no aporta ninguna dirección de GitHub y
  **no se tabula como repo**. No se encontró API pública documentada ni código abierto del sistema.
- **SBCE — el mercado regulado brasileño está en su recta final, con fecha de este mes:** Ley
  **15.042/2024**; el **CTCP** se reunió por primera vez en marzo de 2026 y publicó un paquete de
  resoluciones el **2026-05-12**; el Ministerio de Hacienda publicó la lista sectorial preliminar
  el **2026-05-19**; la **SEMC fijó como meta cerrar toda la regulación secundaria a final de
  2026**. Obligación de monitoreo y reporte para emisores de **>10.000 t CO₂e/año**, con exigencias
  más estrictas desde diciembre de 2026 y **reporte de emisiones a partir de 2027**; fase plena de
  *trading* con tope y Plan Nacional de Asignación proyectada hacia **2030**.
  ⚠️ Al **2026-10-12** el reglamento de implementación **aún no había sido adoptado**, y se señalan
  problemas abiertos de registro, contabilidad y **doble conteo** por el vínculo con el mercado
  voluntario. **Las fuentes discrepan en el calendario**: se cita la meta, no una certeza.
- **Software propio del plano: medido, y el resultado es cero con un matiz.** No se encontró
  ninguna herramienta de ACV de origen latinoamericano en el inventario de este pase. **El
  patrón del pase 24 no se repite aquí**: allí LATAM tenía la herramienta de referencia del plano
  (DWSIM, brasileño, 548★); en ACV no aparece ninguna.
  ⚠️ **Y la única presencia «LCA» latinoamericana que devuelve el buscador es un falso positivo que
  conviene conocer:** `rendafixa/rendafixa.github.io` (**132★**) es una calculadora de **renta fija
  brasileña**, donde *LCA* significa **Letra de Crédito do Agronegócio** — quinto significado del
  homónimo (T125). **La contaminación del término tiene marca regional, y es la de esta región.**
- **La restricción física, que condiciona cualquier promesa:** Moody's sostiene que el crecimiento
  de IA en la región dependerá más de la **oferta eléctrica y la capacidad de red** que de la
  demanda; capacidad de *data center* ~**2.340 MW** a principios de 2026, creciendo 15-20 % anual.
  ⚠️ Cifra de una sola fuente secundaria en portugués: **no verificada**.

**Hallazgo de oferta — se rompe el patrón "LATAM no produce repos"**: pases anteriores de esta
rotación registraron, industria tras industria, **cero repos de origen LATAM**. En energy eso es
**falso**. `{json:scada}` (**513 ★**, GPL-3.0) y `OSHMI` (**467 ★**, GPL-3.0) son de
**Ricardo L. Olsen, Porto Alegre, Brasil** — desarrollador open source independiente, trabajando en
software de control del sector eléctrico **desde 1998** (verificado en su perfil de GitHub). Casi
**1.000 ★ combinadas** de software de control de red de autoría brasileña, con IEC 61850, ICCP,
IEC 60870-5-101/104, DNP3, OPC-UA y Modbus. **Es la credencial técnica regional más fuerte que esta
KB ha encontrado en cualquier industria.** Úsese en pitch regional.

**Contexto de mercado (verificado, con cautelas de fuente)**:
- **Brasil**: mayor mercado de datacenters de la región, **>40 %** de la inversión en datacenters de
  LATAM; ~**12 GW** de capacidad de transmisión disponible y mix **~83 %** renovable (una fuente
  anterior decía 85 %: el rango real es 83-85 %). Subasta de **Capacidad de Reserva de 19,5 GW**,
  récord, reconfigurando la inversión; se preparan contratos de hasta **15 años** para baterías.
  Restricción real: demoras de aprobación e interconexión.
- **Chile**: líder regional en almacenamiento. La **Comisión Nacional de Energía** corre la
  **Licitación de Suministro 2026/01** con contratos a **15 años**. Red unificada desde **2019**
  (interconexión SIC–SING). Cuello de botella: **transmisión** — genera más energía limpia que la
  que su red puede llevar a donde están los datacenters.
- **México**: el estrés de red es el más visible. En **El Marqués, Querétaro** se programan cortes
  para evitar el colapso del sistema. La **SENER** abrió en **mayo de 2026** una convocatoria de
  proyectos estratégicos de generación y almacenamiento, con registro de almacenamiento abierto
  hasta el **30 de octubre de 2026**. El proceso de interconexión sigue siendo **opaco en costo y
  plazos**. Una investigación de Thomson Reuters Foundation halló que la capacidad renovable no
  crece al ritmo de la demanda de IA y que varios operadores recurren de nuevo a fósiles.
- **Adopción**: un informe de Stimson Fellows y **CAF**, desarrollado con Microsoft, identifica IA
  en forecasting renovable, modelos descentralizados, mantenimiento predictivo, digital twins y
  gestión avanzada de red. **Chile** ya integra forecasting renovable basado en IA.
- ⚠️ La afirmación de que Brasil, Chile y Paraguay pueden ofrecer renovable **bajo USD 0,06/kWh**
  proviene del análisis interno de **un solo desarrollador**, no de datos independientes. Un pase
  anterior la registró como "LATAM 10GW PPA <$0.06/kWh": **no citarla como dato de mercado**.

- **Oportunidad 1 — Modernizar SCADA sobre base regional**: `json:scada` + `OSHMI` permiten
  proponer modernización de centro de control con software de autoría regional y protocolos
  estándar. Diferenciador frente a propuestas que sólo revenden plataforma del norte.
- **Oportunidad 2 — Interconexión y colas de datacenter**: Brasil, Chile y México comparten el
  mismo cuello de botella (transmisión y plazos de interconexión) con marcos distintos. Es el mismo
  servicio que en North America, con menos competencia instalada.
- **Oportunidad 3 — Dimensionamiento de BESS para licitaciones**: Chile (15 años) y Brasil (hasta
  15 años para baterías) tienen licitaciones activas con contratos largos. `PyPSA` + `EOS` modelan
  el caso de negocio.
- **Riesgo**: `json:scada` y `OSHMI` son **GPL-3.0**. Ejecutar como sistema aislado detrás de su
  API; no enlazar en producto propietario del cliente.


**Actualización del segundo pase (2026-11-20)** — un hallazgo de oferta verificado en GitHub y
contexto regulatorio de fuentes secundarias:

- 🎯 **El operador del sistema colombiano publica código MIT.**
  [`EquipoAnaliticaXM/API_XM`](https://github.com/EquipoAnaliticaXM/API_XM) — **MIT**,
  `Copyright (c) 2020 XM S.A. E.S.P.`, **75 ★ / 38 forks**, push **2026-11-10** — es el cliente de
  consulta de datos del mercado eléctrico colombiano (generación, demanda, precio de bolsa,
  emisiones) publicado por **XM**, operador del Sistema Interconectado Nacional y administrador del
  mercado. El org mantiene además `datasets` (histórico, push **2026-11-19**), `Chatbot_XM` (MIT) y
  `documentacion_emisionesCO2` (MIT).
  **Por qué cambia el argumento regional**: el hallazgo brasileño (`json-scada`, `OSHMI`) es de **un
  autor individual**; este es **institucional**, con copyright corporativo en el `LICENSE`. Son dos
  tipos de evidencia distintos, y el segundo es el que un comité de compras acepta.
- **Ya hay demanda visible aguas abajo, sin oferta profesional**: `Cdhernandezr/energyagent-colombia`
  (agente de IA sobre el mercado eléctrico colombiano, LangGraph + FastAPI, **sin licencia**, 0 ★) y
  `CAINavy/tablero-xm` (tablero sobre datos de XM, push **2026-11-20**). Alguien está construyendo
  esto hoy, en proyectos personales y sin licencia. Ese es el hueco exacto.
- **El gap LATAM, ahora medido por país y no por región**: cerrado para **Brasil** (dos repos de
  autor individual) y **Colombia** (institucional). **Argentina (CAMMESA), Chile (Coordinador
  Eléctrico Nacional) y México (CENACE)**: se buscó por nombre de institución y por término de
  dominio en español y portugués — **cero repos institucionales con tracción**; lo que aparece son
  tableros personales de 0 ★. Eso no es "LATAM no produce": es que la producción está en dos países.
- **Brasil — el marco se cerró y tiene números**: la **Lei 15.504** creó el régimen de datacenters
  **REDATA**, promulgada el **15 de septiembre de 2026**; **ANEEL** autorizó **acceso directo a la
  red de alta tensión**, con un proyecto planificando **1,8 GW de demanda hacia 2033**. El Ministerio
  reportó **205 datacenters en operación** en junio de 2026 y **38 GW** en solicitudes de opinión de
  acceso. Antes, la **Lei 15.269** (noviembre de 2025) reformó el marco del sector eléctrico, con
  subasta de capacidad de reserva en **marzo de 2026**. Riesgo declarado por analistas: **curtailment
  significativo**.
- **Chile y México: la restricción no es la misma, y confundirlas arruina una propuesta.** Chile es
  **líder regional en almacenamiento**, y su freno es el **permisológico/ambiental** (proyectos
  congelados o cancelados; la Comisión Nacional de Energía advierte que la expansión de
  infraestructura no sigue el ritmo de la demanda de datacenters). México tiene el freno en el
  **acceso a la red**: proceso de interconexión **opaco en costo y plazo** de los refuerzos, con
  demoras de energización en **Querétaro**, su principal hub. Chile se vende con **licenciamiento y
  evidencia ambiental**; México con **modelado de interconexión y escenarios de plazo**.
- **Contrapeso de fuente**: la cifra regional de "**>10 GW** de capacidad lista para red en 2–3 años"
  proviene de un **desarrollador con interés comercial** y nombra como barreras reales la
  regulación, el permisado, la estructura de financiamiento y el riesgo de ejecución — **no** la
  capacidad. Usarla como contexto, nunca como dato propio.


#### Actualización del tercer pase (2026-11-20)

- **Brasil es el mercado con cifras oficiales y es el que hay que usar como ancla.** El Ministerio
  de Minas y Energía reportó **205 datacenters en operación en junio de 2026** y **38 GW** en
  solicitudes de opinión de acceso a red. Ese segundo número es la oportunidad: 38 GW de solicitudes
  es una cola de estudios de interconexión que nadie puede procesar manualmente.
  ⚠️ **Los conteos varían entre fuentes** (205, 206 y 225 para Brasil; 71 para México): citar el
  dato del MME y la fecha, nunca un número suelto.
- **Chile convirtió el datacenter en materia ambiental reglada**: el regulador ambiental adoptó un
  **criterio de evaluación específico para datacenters, en vigor desde el 25 de febrero de 2026**, y
  hay proyectos congelados o cancelados por licenciamiento. La Comisión Nacional de Energía advirtió
  que la expansión de infraestructura eléctrica no sigue el ritmo de la demanda. Servicio implicado:
  expediente ambiental y de red, no sólo diseño técnico.
- **México es el caso de oportunidad perdida** y conviene decirlo con franqueza: permisos lentos y
  red envejecida están desincentivando inversión pese a la ventaja geográfica; Querétaro concentra
  lo existente con infraestructura no diseñada para cargas intensivas.
- **PPA renovable como vía de entrada**: en marzo de 2026 **Equinix firmó un PPA con Auren Energia**
  (eólica y solar, Brasil). Un análisis sectorial —**fuente promocional, cifra no verificada**—
  habla de **>10 GW** de capacidad renovable lista para red que podría alcanzar grandes cargas en
  2–3 años.
- **Señal institucional regional**: **CAF** coordina una red regional de cómputo de alto rendimiento
  que arranca en **Chile y República Dominicana**. Es un interlocutor multilateral, no un cliente
  corporativo, y financia infraestructura.
- **Contrapeso que evita sobrevender**: un informe (BISI) sostiene que la región se vende como
  renovable pero opera con respaldo fósil. Para una propuesta de sostenibilidad, la medición de
  factor de emisión horario es parte del alcance, no un supuesto.

#### Actualización del cuarto pase (2026-11-20)

**Oferta open source de origen LATAM: medida de nuevo, y el resultado hay que decirlo con precisión
porque "cero" sería falso.** Once consultas en este pase (incluida una dirigida a `ONS`, `CAMMESA`,
`XM` y `energia`) **no encontraron ningún repo energético de origen LATAM nuevo**. Los que esta KB ya
tiene siguen siendo los únicos, y son reales y sustanciales:

| Repo | Licencia | ★ | Qué es |
|------|----------|---|--------|
| [riclolsen/json-scada](https://github.com/riclolsen/json-scada) | GPL-3.0 | 513 | SCADA/EMS/IIoT completo, **origen Brasil** |
| [riclolsen/OSHMI](https://github.com/riclolsen/OSHMI) | GPL-3.0 | 467 | HMI de subestación, **origen Brasil** |
| [EquipoAnaliticaXM/API_XM](https://github.com/EquipoAnaliticaXM/API_XM) | MIT | 75 | Datos del mercado eléctrico colombiano, publicados por el **operador del SIN** |

Por tanto el enunciado honesto es: **la oferta LATAM existe, está concentrada en tres repos de dos
autores, y no creció en este pase.** Un `json-scada` de 513 ★ con cobertura de IEC 61850, DNP3,
ICCP y OPC-UA, escrito en Brasil, es un activo regional real — y es GPL-3.0, lo que determina la
arquitectura (proceso aislado detrás de su API, nunca enlazado).

**Adopción: la demanda sí se mueve.** BNamericas documenta petroleras y energéticas regionales
profundizando el uso de IA para mantenimiento predictivo y eficiencia, con **Petrobras** y **Prio**
nombradas. **Chile** aplica IA a **despacho y pronóstico de irradiancia solar**. En **Brasil**, el
crecimiento de generación distribuida empujó medidores inteligentes y plataformas cloud de gestión
energética. El WEF advierte que la demanda energética de la IA es un desafío nuevo para la región, y
que las brechas de infraestructura digital siguen siendo agudas.

**Regulación: fragmentada y en movimiento.**

- **Perú**: uno de los primeros países de la región con **ley general de IA y mecanismos de
  implementación**; acuerdo de cooperación con la Embajada de EE. UU. que cubre regulación,
  datacenters y cloud.
- **Brasil**: la **ANPD** pasó a ser **agencia reguladora plena el 25 de febrero de 2026**, con mayor
  autoridad técnica, administrativa y financiera. **PL 2338** seguía pendiente.
- **Colombia**: **CONPES 4144**, política de gobierno con acciones y **presupuesto hasta 2030**.
- Un estudio de 2026 contabiliza **716 instrumentos regulatorios, normas y propuestas legislativas
  sobre IA en 23 países y territorios**, la mayoría desde 2023.

**Oportunidad 4 — El constreñimiento LATAM no es ley de IA: es protección de datos y red.** Igual que
concluyó el pase de automotive, lo vinculante aquí es **LGPD** (con una ANPD ahora con dientes) y la
capacidad física de red, no una ley horizontal de IA. Una propuesta que llegue hablando de AI Act
europeo está mal calibrada; una que llegue con gobernanza LGPD y un caso de mantenimiento predictivo
medible está calibrada.

**Oportunidad 5 — Exportar el activo brasileño.** `json-scada` + `OSHMI` cubren el núcleo SCADA/HMI
con protocolos de red completos. La capa agéntica MIT de esta KB se monta encima **sin tocar el
código GPL**, como servicio separado. Es una oferta con componente regional genuino —no una
importación— y aplicable a utilities medianas de toda la región.

#### Actualización del quinto pase (2026-11-20)

**Brasil pasó de intención a precedente regulatorio, y apareció una cifra que es directamente un
encargo.**

- **Precedente de acceso a red:** en **septiembre de 2026 ANEEL autorizó la conexión directa de
  Scala a la red de alta tensión de 525 kV**. Es el primer precedente citable de conexión directa de
  un datacenter en la región.
- **Escala de la cola:** el Ministerio de Minas y Energía reportó **205 datacenters en operación** en
  junio de 2026 y **38 GW en solicitudes de parecer de acceso**.
- **Brasil concentra más del 40 %** de la inversión en datacenters de América Latina.
- **La cifra que es un encargo: el *curtailment* alcanzó el 20,6 % de la generación eólica y solar
  total en 2025 — unos 20 TWh de electricidad limpia desperdiciada.** Eso no es un problema de
  capacidad instalada: es un problema de previsión, despacho y flexibilidad, que es exactamente lo
  que esta KB sabe componer con repos permisivos (`openstef` MPL-2.0, `atlite` MIT, `OpenOA` BSD-3,
  `PyPSA` MIT, `FlexMeasures` Apache-2.0).
- **Riesgo recurrente:** las aprobaciones **municipales** siguen siendo un punto de fallo para la
  elección de emplazamiento.

**México — la restricción más dura de la región.** Las autoridades de **Querétaro programaron cortes
de energía** para evitar el colapso del sistema. La capacidad renovable no crece al ritmo de la
demanda inducida por IA, y los **costes y plazos de interconexión no están claros**. Para una
propuesta: México es un mercado de **eficiencia y gestión de demanda en sitio**, no de nueva carga.

**Chile — la restricción es permisología, no recurso.** El criterio específico del Servicio de
Evaluación Ambiental para datacenters **entró en vigor el 25 de febrero de 2026**. La Comisión
Nacional de Energía advierte que la expansión de infraestructura eléctrica no sigue el ritmo de la
demanda de datacenters. El cuello de botella chileno es **transmisión y permisos**.

- **Ventana regional citada por la industria:** ~**10 GW en 18 meses** como oportunidad de América
  Latina para alimentar la era de la IA. Cifra de evento sectorial: usar como marco narrativo, no
  como dato.
- **Contrapunto honesto, y conviene llevarlo en la propuesta:** un análisis independiente describe
  los datacenters latinoamericanos como *"vendidos como renovables, alimentados con fósiles"*. Un
  discurso de descarbonización sin medición verificable es atacable; con `opendsm` (Apache-2.0,
  Receta 17) y huella horaria, es defendible.

**El gap de repos LATAM cambia de naturaleza: ya no es de oferta, es de permiso.**
[`FTDT-PyPSA/PyPSA-AR`](https://github.com/FTDT-PyPSA/PyPSA-AR) — "PyPSA Argentina" — **existe**: 10 ★,
1 fork, creado 2026-03-04, push 2026-04-30. Los cuatro pases anteriores registraron "cero repos
institucionales con tracción" para Argentina. Ahora hay un modelo del sistema argentino, y **no tiene
archivo de licencia en ninguna rama** (verificado: sin `LICENSE`, sin SPDX en README, sin
`LICENSES/`). No se puede incluir en un entregable.

| País | Credencial verificable | Estado al quinto pase |
|------|------------------------|------------------------|
| **Brasil** | `json-scada`, `OSHMI` (autor individual) | Sin cambios; sigue siendo la credencial más fuerte |
| **Colombia** | `API_XM`, `datasets` (institucional, XM) | Sin cambios; la única institucional de la región |
| **Argentina** | `PyPSA-AR` (10 ★, **sin licencia**) | **Nuevo**: existe el modelo, falta el permiso |
| **Chile** | — | **Cero.** Búsqueda por "Coordinador Eléctrico Nacional" y por dominio: nada con tracción |
| **México** | — | **Cero.** Búsqueda por "CENACE": nada energético con tracción |

**Por qué las búsquedas de Chile y México no encuentran nada (para no repetirlas).** El término
`eléctrico` está inutilizado en GitHub: `CENACE OR coordinador electrico in:name,description`
devuelve un contenedor de apps Electron (`electrico`, 809 ★), patinetes eléctricos, cargadores y
trabajos de curso. Es el mismo fenómeno que `hydrogen`. Lo que **sí** funcionó para Argentina fue
buscar por **nombre de modelo** (`pypsa`), no por institución ni por dominio. **Recomendación para el
próximo pase: buscar `PyPSA-CL`, `PyPSA-MX` y `PyPSA-BR` por nombre.**

**Actualización del sexto pase (2026-11-20) — el gap de oferta LATAM está cerrado, y el cuello de botella regional ya tiene cifra**

- **Cerrado: existen modelos de sistema eléctrico nacional de Chile y México con licencia MIT.** La
  recomendación con la que cerró el quinto pase —*buscar `PyPSA-CL`, `PyPSA-MX` y `PyPSA-BR` por
  nombre*— era correcta. Se encontraron **cuatro** modelos nacionales sobre PyPSA, **tres MIT**
  (`paredes-vergara/PyPSA-CL` 15 ★, `sanjaygrr/pypsa-chile`, `BrandolRuizOlmeda/pypsa-mexico_base`) y
  uno **sin licencia** (`leonardovbonatto/pypsa-meets-brazil`, SIN brasileño con física de hidráulica
  — el técnicamente más valioso y el inutilizable). Detalle completo en `repos/foundations.md`.
  **La frase "LATAM no produce repos energéticos" queda retirada de esta KB**: era un gap de
  vocabulario de búsqueda, sostenido durante cinco pases.
- **Lo que esto vale en una propuesta chilena o mexicana**: la topología, el parque generador y las
  series del **Coordinador Eléctrico Nacional**, la CNE y el Ministerio de Energía de Chile, y del
  **Mercado Eléctrico Mayorista** mexicano, ya están mapeados a un formato que `linopy` resuelve.
  Es el trabajo caro de las primeras semanas, hecho y público. No es comunidad (0–15 ★) y no debe
  venderse como tal: es **punto de partida verificable**.
- **La restricción regional, ahora con número**: Moody's sitúa la capacidad instalada de datacenter
  de la región en unos **2.340 MW a principios de 2026**, creciendo **15–20 % anual**, y —el punto
  importante— sostiene que la expansión de la IA en América Latina estará limitada **menos por la
  demanda, que es alta, y más por la capacidad de suministrar energía**. Es la tesis central de esta
  KB en su forma más nítida: en LATAM el cuello de botella es físico, no comercial.
- **Brasil, el dato que mejor explica el apetito**: los datacenters representaron **un tercio de los
  PPA bilaterales** del país en 2024. Corrobora lo que los pases anteriores ya registraron
  (85 % renovable, Eletrobras con C3.ai monitorizando fallos de red en tiempo real, 3,6 M de
  medidores inteligentes).
- **Chile, el caso de uso ya en producción**: integra **pronóstico renovable basado en IA** para
  optimizar el uso de energía limpia, con previsión de **irradiancia solar** aplicada al despacho.
  Brasil, Uruguay y México aplican IA a modernización de red y planificación de infraestructura.
  **Nótese la coincidencia**: el país con el caso de uso de despacho más maduro es el que acaba de
  aparecer con **dos modelos MIT de su propio sistema**. Chile es, por tanto, el mejor candidato de
  la región para un piloto agéntico de despacho con base open source verificable.
- **Gobernanza, y es una puerta de entrada**: un informe del **Stimson Center con CAF**, elaborado con
  Microsoft, define el despliegue responsable de IA en energía y sostiene que exige **gobernanza
  transparente, colaboración transfronteriza y planificación de infraestructura a largo plazo**.
  **OLADE** trata el tema en su semana de la energía ("de los datos a los megavatios") y enumera los
  huecos regionales: red, regulación, talento especializado, conectividad y sostenibilidad. CAF,
  OLADE, CENIA y Stimson son interlocutores institucionales reales para un encargo regional.
- **Las barreras, según quien pone el capital**: regulación, permisos, financiación y riesgo de
  ejecución; con una petición explícita de **regulación clara que garantice capacidad de potencia a
  las grandes cargas**. Ese es el expediente donde un estudio de IA puede aportar
  —modelado de impacto de una gran carga en el sistema— y los modelos MIT de arriba son precisamente
  la herramienta para hacerlo.
- ⚠️ **Lo que sigue sin existir en LATAM**: ningún repo institucional de utility u operador con
  tracción, en español o portugués. Lo que hay es **obra de individuos** (Ricardo L. Olsen en Brasil;
  los autores de los modelos PyPSA de Chile y México) y de **la academia**. La consecuencia práctica
  no cambia: la autoría regional existe y es citable, pero **no hay un proyecto regional al que
  sumarse**. Crearlo sigue siendo una oportunidad de posicionamiento abierta.

#### Actualización del séptimo pase (2026-11-20): LATAM tiene el detalle regulatorio más fino de las cuatro regiones, y el cuello de botella no es la red

El sexto pase cerró el gap de **oferta** (cuatro modelos nacionales, tres MIT). Este pase cierra el de
**demanda**: hay detalle regulatorio país por país, y apunta todo en la misma dirección.

**Brasil — líder regional y el regulador más activo:**

| Hecho | Cifra / fecha |
|-------|---------------|
| Participación de Brasil en la capacidad de cómputo identificada de la región | **~92 %** |
| Datacenters en operación | **205** |
| Solicitudes de acceso a la red | **38 GW** |
| Ley de modernización del marco regulatorio | **Ley 15.269**, nov 2025 |
| Marco regulatorio de **almacenamiento** | en redacción |
| Proyección del **ONS**: curtailment por desbalance estructural oferta-demanda para 2029 | **hasta 96 %** |

Ese **96 % de curtailment estructural para 2029** es el dato de venta de la región: no es un problema
de pronóstico ni de mantenimiento, es un problema de **flexibilidad y colocación de carga**, que es
exactamente la *Receta 4* (flexibilidad de carga de datacenter como producto de red). ⚠️ Una fuente
menciona que **REDATA** se promulgó en septiembre de 2026, pero **no se pudo confirmar de forma
independiente**: no citarlo.

**Chile — el perfil es estabilidad y sostenibilidad, no escala:**

- El Comité de Desafíos del Futuro del **Senado** aprobó **en general** el proyecto de ley de IA por
  **4-0 el 26 de octubre**, con **4 de diciembre** como plazo de indicaciones. Chile es el país de la
  región con la regulación de IA más avanzada en trámite.
- **Decreto 70** introdujo un mecanismo de **pago por capacidad** que da retornos predecibles al
  inversor en almacenamiento.
- ⚠️ Su restricción real es el **permisología ambiental**: licencias que han congelado o cancelado
  proyectos de alto perfil. Un cronograma de proyecto en Chile debe presupuestar permisos, no sólo
  ingeniería.

**México — el problema es el acceso a la red, y ahora también el agua:**

- El proceso de **interconexión** sigue siendo opaco en **costo y plazo** de los refuerzos de red.
- El **agua** emergió como restricción: el endurecimiento de las reglas de concesión de agua responde
  en parte a esta tensión.
- El almacenamiento se está escribiendo en la ley: requisitos incorporados a la **Ley para el
  Aprovechamiento de Energías Renovables**.

**El hallazgo transversal que reordena la propuesta regional.** Un análisis del sector lo dice
directamente: el límite **no es la red ni la economía subyacente** — las barreras son **regulación,
permisos, estructuras de financiamiento y riesgo de ejecución**. La región tiene **más de 10 GW de
capacidad renovable lista para red** que podría ponerse a disposición de cargas grandes en los
próximos dos o tres años. ⚠️ Esa cifra proviene del análisis de **un solo desarrollador**: tratarla
como indicativa.

**Lo que eso significa para Globant, dicho sin adornos:** en LATAM el trabajo de mayor valor **no es
optimización algorítmica** sino **ingeniería de viabilidad** — análisis de cola de interconexión,
expedientes de permisos, modelado de escenarios de curtailment y casos de inversión. Las piezas ya
están en la KB: los cuatro modelos nacionales MIT del pase 6 (`PyPSA-CL`, `pypsa-chile`,
`pypsa-mexico_base`, `PyPSA-AR`, `pypsa-meets-brazil`), `gridstatus` y las APIs de XM. La *Receta 24*
(copiloto de despacho sobre el modelo nacional publicado) y la *Receta 7* (sandbox de mercado para
decisiones de inversión y política) son las dos que este detalle regulatorio vuelve inmediatamente
vendibles.

⚠️ **Nota de política pública que conviene conocer antes de una reunión:** un digest regional señala
que los incentivos propuestos **no exigen** a las empresas reservar capacidad de cómputo para uso
local ni divulgar consumo de energía y agua. Es un punto de fricción pública creciente, y un cliente
que anuncie un datacenter sin una respuesta preparada sobre energía y agua tendrá un problema de
licencia social.


#### Actualización del octavo pase (2026-11-20): Brasil ya es escala, México es el cuello de botella, Argentina es la apuesta

**Brasil — pasó de promesa a capacidad instalada, y el límite es la entrega de red.**

- Cruzó el umbral de **1 GW comisionado** en el primer trimestre de 2026, con São Paulo, **Campinas**
  y **Fortaleza** como anclas.
- El Ministerio de Minas y Energía reportó **205 datacenters en operación en junio de 2026** y
  **38 GW en solicitudes de parecer de acceso a red**. ⚠️ **Los 38 GW son solicitudes, no capacidad
  construida** — la distancia entre ambas cifras *es* el mercado de ingeniería de viabilidad.
- Red limpia como ventaja vendible: entre **80 % y 90 % renovable** según fuente, con del orden de
  **12 GW de capacidad de transmisión disponible**.
- **Regulación que habilita**: **REDATA** promulgada como **Lei 15.504 el 15 de septiembre de 2026**;
  y en septiembre de 2026 **ANEEL autorizó acceso directo a la red de alta tensión**, con un proyecto
  que planifica **1,8 GW de demanda para 2033**.
- **Contratos con nombre propio**: Microsoft, con dos salas nuevas en São Paulo dentro de un
  compromiso de **2.700 M USD**; **Equinix** con un **PPA con Auren Energia** por eólica y solar; y
  **ByteDance** con un compromiso de **200 MW** en Fortaleza en un sitio que **Omnia Data Centers**
  empezó a construir en el primer trimestre.

**México — la demanda existe, la red y el permiso no acompañan.**

- **Querétaro concentra en torno al 70 %** de los datacenters del país, incluidos sitios de AWS y
  Google, con una red que no fue diseñada para cargas así. En **El Marqués** las autoridades están
  **programando cortes de energía** para evitar el colapso del sistema.
- **Tiempos de conexión**: un desarrollador cita **al menos ocho meses** en circunstancias normales
  para obtener un contrato de conexión eléctrica.
- **Proyección de demanda**: la industria espera **1.730 MW para 2031**, unas **6,2 veces** la
  capacidad instalada reportada de **279 MW en 2026**.
- **Matriz**: la electricidad mexicana proviene de forma abrumadora de **gas natural**, y las
  asociaciones empresariales argumentan que hace falta mucha más renovable para atraer inversión de
  IA. La **Asociación Mexicana de Data Centers (MEXDC)** advierte que proyectos se están **desplazando
  a Brasil y Chile** por el retraso de la planificación energética.
- **Coordinación institucional nueva**: **CFE y MEXDC** establecieron un arreglo de coordinación en
  **septiembre de 2026** para planificar el suministro de los sitios nuevos. Es la puerta de entrada
  institucional para trabajo de planificación en México.
- ⚠️ **Los conteos de instalaciones varían entre fuentes** (71 vs. 66 para México; 225 vs. 218 para
  Brasil). Usar el orden de magnitud y la proporción —Brasil es ~3× México—, no la cifra exacta.

**Argentina — una sola apuesta, muy grande y aún no firme.**

- **OpenAI y Sur Energy** firmaron en octubre una carta de intención por un proyecto de hasta
  **25.000 M USD en Patagonia**, que se construiría bajo el régimen de incentivos **RIGI**.
- ⚠️ **Es carta de intención, no inversión comprometida.** El dato útil no es la cifra sino **qué
  habilita el RIGI**: un cliente argentino preguntará por la estructura del incentivo antes que por
  la arquitectura.

**Lo que esto cambia en la propuesta LATAM, y es un cambio real respecto de pases anteriores.** La KB
venía diciendo que en LATAM el trabajo de mayor valor es **ingeniería de viabilidad** y no
optimización algorítmica. Este pase lo confirma y lo especializa por país:

| País | El problema del cliente | El entregable que lo resuelve |
|------|------------------------|------------------------------|
| **Brasil** | 38 GW de solicitudes contra 12 GW disponibles; acceso directo a AT recién autorizado | Priorización de cola de acceso y casos de PPA (`pypsa-ppa` MIT + `pypsa-meets-brazil`) |
| **México** | Querétaro saturado, 8 meses de conexión, matriz de gas | Análisis locacional alternativo y modelado de escenarios (`pypsa-mexico_base` MIT) vía la mesa CFE-MEXDC |
| **Chile** | Receptor del desplazamiento desde México | Estudio de viabilidad comparada (`PyPSA-CL`, `pypsa-chile` MIT) |
| **Argentina** | Estructura de incentivo RIGI antes que tecnología | Caso de inversión y modelado de escenarios (`PyPSA-AR` MIT) |

⚠️ **Y la advertencia de licencia social que ya estaba, ahora con evidencia regional**: un informe
sostiene que los datacenters latinoamericanos se **venden como renovables y se alimentan de fósiles**.
Un cliente que anuncie un datacenter sin una respuesta preparada sobre energía y agua tendrá un
problema público — y la respuesta preparada es un entregable.


#### Noveno pase (2026-11-20) — el número que abre la conversación en Brasil, y el mapa regulatorio contado

**El dato de apertura comercial de la región: Brasil tiró el 20,6 % de su generación eólica y
solar.** El *curtailment* alcanzó el **20,6 % del total de generación eólica y solar en 2025** (New
Energy Events). Es exactamente el problema que resuelve la pila que esta KB ya tiene catalogada
—forecasting (`openstef`, `epftoolbox`), flexibilidad (`FlexMeasures`) y despacho (`PyPSA`)— y se
puede plantear como ahorro medible, no como modernización abstracta.

Alrededor de ese número:

- **REDATA**: régimen tributario especial **propuesto** que suspendería impuestos federales y
  derechos de importación sobre equipamiento de datacenter (servidores, transformadores). Es
  **propuesta, no ley**: condiciona el *business case*, no lo garantiza.
- **Ventana declarada**: "**10 GW en 18 meses**" es como el sector enmarca la oportunidad
  latinoamericana de alimentar la era de la IA (New Energy Events).
- **Costa Rica** tiene marco legal establecido para renovables y generación distribuida, con
  procedimientos que los analistas piden simplificar.

**Mapa regulatorio de IA, que en esta región es fragmentación y conviene tenerlo ordenado:**

- **716 instrumentos regulatorios de IA en 23 países y territorios**, más del **80 % iniciados desde
  2023** (estudio 2026 de la Universidad de los Andes). La consecuencia práctica: no existe "el
  marco LATAM", existe el marco del país del cliente.
- **Perú es el único con ley de IA promulgada**: **Ley N° 31814**, publicada en *El Peruano* el
  **5 de julio de 2023**; autoridad nacional **PCM-SGTD**.
- **Brasil**: **PL 2338/2023**, enfoque basado en riesgo, con versiones aprobadas por el Senado en
  **diciembre de 2024**; el sistema nacional lo coordinaría la **ANPD** junto a reguladores
  sectoriales. **Pendiente.**
- **Colombia**: política nacional de IA vía **CONPES 4144**, **febrero de 2025**.
- **Uruguay**: **primer país de LATAM en firmar** el Convenio Marco del Consejo de Europa sobre IA y
  derechos humanos.
- **México**: varios proyectos federales presentados, **ninguno aprobado**.
- **OCDE**: Argentina, Brasil, Chile, Colombia, Costa Rica, México y Perú adoptaron formalmente los
  Principios de IA. Foro regional: grupo de trabajo de IA de la **CEPAL** bajo eLAC.

⚠️ **Precisión que vale dinero y que surge de cruzar esta región con EMEA.** Varias fuentes
latinoamericanas advierten del alcance extraterritorial del **AI Act** citando que "el grueso de las
obligaciones entra en vigor el **2 de agosto de 2026**". Pero el *Digital Omnibus* (acuerdo político
del 7 de mayo de 2026) **movió el alto riesgo del Anexo III al 2 de diciembre de 2027** —y esa
prórroga **no es firme hasta su adopción formal**. Para un exportador LATAM que sirve usuarios en la
UE: **la fecha a planificar sigue siendo la original**, y la prórroga es margen, no plan. Decirlo
así es asesoría; repetir una sola de las dos fechas es un error.

**Oferta de origen LATAM: ya son dos repos institucionales, y el segundo es de hoy.**

| Repo | Licencia | Qué es | ★ | Push | País |
|------|----------|--------|---|------|------|
| [batuenergy/atlas-sen](https://github.com/batuenergy/atlas-sen) | **MIT** (rescatada en `LICENSE` crudo; la API dice `NOASSERTION`) | Atlas abierto del **Sistema Eléctrico Nacional** mexicano: generación y transmisión | 10 | **2026-11-20** | **México** |
| `riclolsen/json-scada` + `OSHMI` *(ya catalogados)* | GPL-3.0 | SCADA/EMS y HMI de subestación | 513 / 467 | 2026-11-17 | **Brasil** |

Y dos matices honestos sobre la misma búsqueda:

- **El scraper de CENACE está muerto**: `AngelCarballoCremades/CENACE-Scraper-Dashboard`, **sin
  licencia**, 7 ★, **sin push desde 2021**. La vía viva para México es `atlas-sen`.
- [`Mcp-Brasil/mcp-brasil`](https://github.com/Mcp-Brasil/mcp-brasil) (**MIT**, 1.867 ★, 293 forks)
  es un servidor MCP para **70 APIs públicas brasileñas** y es, con diferencia, el MCP de origen
  LATAM con más tracción. ⚠️ **No se verificó que incluya APIs energéticas** (ANEEL, ONS, CCEE): es
  un candidato a puerta de entrada de dato público brasileño, no un hallazgo energético confirmado.
  Comprobarlo es una tarea de un pase futuro, barata y de alto retorno.


### Actualización del décimo pase (2026-11-20) — LATAM

**Contexto regulatorio nuevo (fuentes secundarias):**

- **Un estudio de la Universidad de los Andes de 2026 contabiliza 716 instrumentos regulatorios
  relacionados con IA en 23 países y territorios** de la región, la mayoría iniciados **desde 2023**.
  El dato importa por su forma: no es ausencia de regulación, es **volumen sin armonización**. Para
  un cliente regional multipaís, el entregable no es "cumplir la ley de IA" —no hay una— sino un
  **mapa de obligaciones por jurisdicción**, que es trabajo de consultoría recurrente.
- **Uruguay fue el primero de la región en firmar el convenio de IA del Consejo de Europa.** Es la
  vía por la que un requisito de tipo europeo entra en la región sin pasar por el AI Act, y es
  relevante para un exportador de servicios.
- **Colombia optó por política nacional (CONPES 4144) con presupuesto hasta 2030** en lugar de reglas
  vinculantes inmediatas. Encaja con lo que esta KB ya registró: Colombia es la credencial
  **institucional** LATAM verificable (`API_XM`, de XM).
- **Argentina, Brasil, Chile, Colombia, Costa Rica, México y Perú** han adoptado los principios de
  IA de la OCDE. El WEF señala la **demanda energética** como el desafío nuevo de la región y pide
  reglas armonizadas y predecibles.
- **México: el crecimiento de datacenters en Querétaro está levantando preguntas de energía y agua.**
  Es el mismo nudo que NA y APAC —carga de datacenter contra red— con una variable añadida que en las
  otras regiones aparece menos: **agua**. Un estudio de emplazamiento mexicano que no modele agua
  está incompleto.
- **Adopción sectorial reportada**: Chile usa IA para **pronóstico y despacho de renovables**; la
  generación distribuida de Brasil empujó medidores inteligentes y gestión de energía en nube;
  Brasil, Uruguay y México aplican IA a **modernización de red**. Jugadores privados nombrados:
  **Niko Energy** (México, mapeo de techos para solar y VPP), **Ainwater** (Chile, software de IA
  para utilities de agua).

⚠️ **Una de las fuentes de adopción encontradas (`nivelics`) contiene marcadores `[VERIFY]` sin
rellenar en lugar de cifras.** No se cita ningún número de esa página. Se registra porque es el
caso más limpio de T8 que ha visto esta KB: una página que *parece* dato de adopción y es una
plantilla sin terminar.

**Oferta: Ecuador entra, Argentina sigue en cero.**

- **Ecuador aparece por primera vez**:
  [`wilianguamancuenca/EC-PowerSystems`](https://github.com/wilianguamancuenca/EC-PowerSystems) —
  **MIT, 21 ★ y 39 forks**. El ratio fork:★ de **1,86** es el más alto medido en este pase: material
  que se usa, no que se estrella. ⚠️ Último push **2024-05-02**, 18 meses. La credencial LATAM
  verificable pasa a ser **Brasil, Colombia, Chile, México y Ecuador**.
- **Argentina: cero, por sexta medición consecutiva.** `Argentina energia OR electrico
  in:name,description,readme stars:>2` → 4.358 resultados, **todos** listas genéricas globales
  (`public-apis`, `awesome-go`, `awesome-mcp-servers`). Sumado a las búsquedas previas por
  institución (CAMMESA) y por término de dominio, el gap argentino está medido desde **seis ángulos
  distintos**. No es un gap de consulta: **no hay oferta open source argentina con tracción en
  energía.** En una propuesta para Argentina, la base técnica es regional o europea, y conviene
  decirlo antes de que lo pregunten.

**Lo que el hallazgo principal de este pase significa para LATAM, dicho sin adornos:** las ~125
piezas institucionales encontradas son de **EPRI, Grid Protection Alliance y Sandia** — las tres
norteamericanas. **Son usables en LATAM** (BSD-3 y MIT no discriminan por geografía) y de hecho son
la mejor base disponible para un proyecto de utility latinoamericano: `openHistorian` para el
histórico, `openMIC` para recolección de medidores, `DLMS-COSEM` para el protocolo, `snl-quest` para
almacenamiento. Lo que **no** aportan es dato local ni modelo de red local, y eso sigue viniendo de
`API_XM` (Colombia), `atlas-sen` (México), `PyPSA-CL` (Chile), `pypsa-meets-brazil` y ahora
`EC-PowerSystems` (Ecuador). **La arquitectura correcta para LATAM es stack norteamericano permisivo
+ capa de datos local.**



### Actualización del undécimo pase (2026-11-20) — LATAM

**La tesis de este pase para LATAM, y tiene fuente: el freno no es la demanda, es la capacidad.**
Moody's sostiene que la expansión de la IA en América Latina está limitada *"no tanto por la demanda
sino por la capacidad de suministro y de ampliación de la red"*. Eso convierte el trabajo de red —
estudio de conexión, flexibilidad, almacenamiento— en la vía de entrada, por delante del caso de uso
de IA.

- **Dónde está la capacidad instalada:** a comienzos de 2026 la región albergaba unos **2.340 MW** en
  centros de datos, creciendo **15-20 % anual**. Reparto: **Brasil ≈49 %**, **México ≈27 %**,
  **Chile ≈9 %**. Moody's ve a **Brasil y Chile mejor posicionados** y advierte que las limitaciones
  eléctricas de **México** amenazan con frenar su desarrollo de IA.
- **Brasil:** el **3 de junio de 2026** ANEEL aprobó el **marco regulatorio de sistemas de
  almacenamiento**, que fija requisitos de conexión a la red. Es un mandato nuevo, con fecha, y abre
  trabajo de dimensionado y cumplimiento de BESS.
- **Chile:** 2026 es, según Garrigues, **un punto de inflexión en la regulación de BESS**. Hay además
  proyecto de ley de IA en tramitación con enfoque de riesgo similar al AI Act europeo.
- **México:** continúa la implementación de la reforma energética de 2025, con la **Ley de Planeación
  y Transición Energética** y el **Plan de Fortalecimiento y Expansión del Sistema Eléctrico Nacional
  2025-2030**. Proyectos de ley de IA en trámite (la "Ley Nahui" se menciona sin confirmar).
- **Brasil** ya cuenta con ley de IA de 2025 con marco de riesgo.

**El hallazgo más vendible del pase para LATAM, y es de ciberseguridad OT, no de IA:** un estudio de
**ADELAT** mide que el **46 % de las empresas no supervisa sus redes de operación** y que sólo el
**21 % cuenta con protección activa de los dispositivos de campo**. Y, en paralelo, la ciberseguridad
de redes eléctricas **carece de reconocimiento tarifario específico en once países de América
Latina**: el gasto no tiene vía de recuperación regulatoria. Brasil, Chile y Colombia tienen los
marcos más desarrollados — en Chile, la **Ley 21.663 (2024)** y los estándares del Coordinador
Eléctrico Nacional imponen obligaciones de protección y notificación de incidentes.

**Cómo se convierte eso en oferta:** un 46 % sin monitorización OT es una línea base de observabilidad
—no un proyecto de IA— y la KB tiene con qué atacarla con licencia permisiva: la plataforma de datos
operativos del pase 10 (`openHistorian` MIT + `openXDA` MIT + `PQDashboard` BSD-3 + Grafana) y, nuevo
en este pase, [`idaholab/STIG`](https://github.com/idaholab/STIG) (BSD-3, grafo STIX de inteligencia
de amenazas). **El argumento comercial tiene que incorporar la falta de reconocimiento tarifario**:
si el regulador no permite recuperar el gasto, la propuesta debe justificarse por riesgo evitado y
continuidad, no por retorno tarifario. Decirlo primero es lo que la hace creíble.

⚠️ **Oferta de origen LATAM: sin cambio en este pase.** El barrido por institución de este pase cubrió
organizaciones de Norteamérica (`GMLC-TDC`, `idaholab`, `pnnl`) y EMEA (`statnett`, `DTUWindEnergy`).
**No se ejecutó un barrido equivalente de instituciones LATAM** (CEPEL, ONS, XM, Coordinador Eléctrico
Nacional, CENACE, universidades) — y eso es una tarea pendiente concreta para el próximo pase, no un
cero medido. La KB ya tiene `equipoanaliticaxm` (XM, Colombia) y los `pypsa-{país}` del sexto pase,
lo que indica que la vía institucional **sí rinde** en la región.

### Actualización del duodécimo pase (2026-11-20) — LATAM

**Dos novedades, y la segunda corrige un diagnóstico que esta KB arrastraba: (1) Brasil pasó de
promesa a régimen legal con el REDATA; (2) el gap de código abierto de la región **ya no es de
existencia, es de licenciamiento** — hay repos activos de los operadores, y están sin licencia.**

#### Brasil: el único marco legal de datacenter de la región, con número e instrumento

- **REDATA promulgado como la Lei 15.504, el 15 de septiembre de 2026.** Es el régimen específico de
  datacenter, y el instrumento que hay que citar.
- **En septiembre de 2026 ANEEL autorizó el acceso directo a la red de transmisión de alta tensión**,
  con planificación de proyecto para **1,8 GW de demanda a 2033**. Esto es lo que de verdad desbloquea
  hiperescala: acceso directo sin pasar por la distribuidora.
- **Cuántos hay, y las fuentes discrepan — citar el rango, no un número:** una fuente sitúa la cuota
  brasileña por encima del **40 %** de la inversión en datacenter de LATAM; otra dice que Brasil aloja
  **225 de los más de 500** datacenter de la región; el **Ministério de Minas e Energia** reportó
  **205 emplazamientos operativos en junio de 2026**.
- **El riesgo real es municipal, no federal:** las aprobaciones municipales son un riesgo recurrente
  en la elección de emplazamiento por parte de los hiperescalares. Un proyecto se gana en el
  ayuntamiento, no en Brasilia.

#### México: la red es la restricción, y ya es visible en la calle

- **Querétaro: las autoridades están programando cortes de energía** para evitar el colapso del
  sistema en una localidad. Es el dato más duro del pase sobre el estado de la red mexicana.
- **La interconexión es opaca en coste y en plazo**, y las leyes locales no se han actualizado para
  facilitar los permisos de construcción de datacenter.
- México **debate reglas de uso de electricidad y de agua**; sigue **sin ley horizontal de IA** (la
  restricción es de energía y de permisos, no de IA).
- Lectura de mercado: **México corre riesgo de quedarse fuera** del auge de datacenter de IA por la
  restricción energética, justo cuando la cercanía a EEUU debería ser su ventaja.

#### Chile: el cuello es transmisión, no generación

- La **Comisión Nacional de Energía** advierte de que la expansión de la red **no sigue el ritmo** de
  la demanda de datacenter.
- **El licenciamiento ambiental ya congeló o canceló proyectos de alto perfil**, y la disponibilidad
  de agua es la otra preocupación. En Chile el riesgo de proyecto es **permisológico y social**, no
  de recurso: generación renovable hay.

#### El cuadro regional, con las cifras citables

- **Más de 10 GW** de capacidad lista para red en LATAM en los próximos **dos o tres años**, con el
  argumento de que **los barreras reales son regulación, permisos y financiación, no la red en sí**.
- **LATAM absorbió 328 MW en el 1T de 2026, casi el doble del total de todo 2025.** Es la cifra de
  aceleración más fuerte que esta KB tiene de la región.
- La ventana se describe como **"10 gigavatios, 18 meses"**, y se plantea explícitamente como
  oportunidad de capturar el rechazo social al datacenter en EEUU.

#### Lado open source: el muro se movió, y eso cambia la acción

Se barrieron los operadores de la región (CAMMESA Argentina, CENACE México, CENACE Ecuador,
Coordinador Eléctrico Nacional de Chile) y **hay repos activos**:

| Repo | Licencia | Push | Qué es |
|---|---|---|---|
| [`daniraggio/cammesa-dashboard`](https://github.com/daniraggio/cammesa-dashboard) | ⛔ sin licencia | 2026-11-20 | Mercado mayorista argentino; Actions cada 10 min contra `api.cammesa.com`. **Excluye demanda y generación** (CORS, sin auth documentada) |
| [`zyangarduno/CENACE-CHALLENGE`](https://github.com/zyangarduno/CENACE-CHALLENGE) | ⛔ sin licencia | 2026-11-17 | Precio marginal local, nodos de la zona de carga de Monclova (México) |
| [`pabesjimenez/cenace-monitor`](https://github.com/pabesjimenez/cenace-monitor) | ⛔ sin licencia | 2026-11-20 | CENACE de **Ecuador**: producción y demanda cada 30 min |
| [`fcingolani/cammesa-api`](https://github.com/fcingolani/cammesa-api) | **MIT** ✅ | **2017-07-28** | API no oficial de CAMMESA. Licencia limpia, **nueve años parado** |

**Tres de cuatro, bloqueados por ausencia de licencia (T20). El diagnóstico correcto ya no es "LATAM
no tiene repos": es "LATAM no licencia sus repos".** Y a diferencia de un gap de existencia, **esto
es accionable a coste cero**: son proyectos de autor individual, y abrir un *issue* pidiendo licencia
desbloquea la pieza. Ver **T36**.

- **Señal de mercado nueva:** [`saptiva-ai/octavius-energy-lab`](https://github.com/saptiva-ai/octavius-energy-lab)
  (Apache-2.0, empresa mexicana de IA) se propone como banco de evaluación de *agent harnesses* sobre
  datos de **CENACE**. Leído el README: **el dominio energético "no está todavía en este árbol"** —
  es andamiaje de plataforma, no producto. Vale como evidencia de que se está intentando desde la
  región con licencia permisiva; **no** como cimiento reutilizable hoy. Re-medir en el pase 13.
- **Brasil sigue en cero, y es el gap de mayor valor de la región:** no se encontró presencia de
  código abierto del **ONS** tras doce pases, en el mayor mercado de datacenter de LATAM.
- El único activo de origen **institucional** usable sigue siendo `equipoanaliticaxm/api_xm`
  (XM, Colombia), del sexto pase.

**Oportunidad para Globant:** Brasil es el único país de la región con régimen legal (REDATA) y con
acceso directo a transmisión autorizado — es donde el proyecto de datacenter es financiable. México y
Chile son mercados de **ingeniería de restricción**: estudio de interconexión, flexibilidad y
expediente ambiental, no de capacidad. Y con `api_xm` (Colombia) y el modelo nacional chileno ya
publicado, las **Recetas 10, 16 y 24** siguen siendo las vías de entrada con cimiento regional real.

#### Actualización del decimotercer pase (2026-11-20)

**Despliegue de referencia regional, y es el más citable que tiene esta sección:** **Eletrobras**
—la transmisora de control estatal brasileña— está desplegando la plataforma **Grid Intelligence de
C3 AI sobre toda su red de transmisión**, bajo una iniciativa propia llamada **"Eletro.ia"**. El
objetivo declarado es reforzar la fiabilidad y prepararse para la entrada creciente de eólica y
solar; las fuentes describen identificación de fallos de red **en tiempo real**.

Por qué importa más que una cifra de mercado, y conviene decirlo tal cual en una propuesta:

1. **Es la prueba de que el presupuesto existe en LATAM** y que se gasta en IA de red a escala de
   sistema nacional, no en pilotos.
2. **Es un competidor concreto y nombrado** en el *market map* regional: C3 AI, no un genérico
   "hiperescalador". Esta sección tenía despliegues europeos y norteamericanos nombrados y **ninguno
   brasileño**; ahora lo tiene.
3. **Define el hueco de Globant por contraste.** C3 AI entra con plataforma propietaria de extremo a
   extremo en la **transmisora**. Lo que queda abierto es (a) la **distribución** y el
   *meter-to-cash*, (b) la **capa agéntica y de integración encima** de plataformas ya compradas, y
   (c) el expediente regulatorio. Es la misma posición que el "Posicionamiento Globant" de más abajo
   ya defiende — ahora con un caso regional que la sostiene.

**Regulación: el primer instrumento brasileño con número que esta sección puede citar.** El
**Ministério de Minas e Energia** abrió **consulta pública para acelerar la adopción de medidor
inteligente**, con una propuesta que **obligaría a las distribuidoras a instalar medidores para al
menos el 4 % de sus clientes en el primer año**. Almacenamiento y generación distribuida siguen en
discusión.

Si se confirma, es **el driver regional más fuerte de esta sección**, por la misma razón que el pase
de automotive identificó en CONTRAN 962: **un mandato crea base instalada con fecha**, y una base
instalada de medidores es precisamente lo que la **capa de medición abierta de este pase** sabe leer
(`iec62056-21`, `smartmeter-obis`, `dsmr-p1-parser`, `mbmd` — todos permisivos). Es la primera vez
que una oportunidad LATAM de esta KB tiene **mandato regulatorio + stack abierto correspondiente**
en la misma frase.

⚠️ **Estado de verificación, sin adornos:** consulta **en curso**, porcentaje **propuesto**, no
norma vigente. Fuente secundaria (prensa sectorial de conferencia, **páginas promocionales** en
varios casos). **No presentar el 4 % como obligación en vigor.** Tarea para el próximo pase: buscar
el número de consulta pública del MME y, si existe, la Resolução Normativa de ANEEL asociada.

**Cifra regional, con la salvedad de siempre:** LATAM ≈ **USD 1,69 B en 2025** para IA en *power
utilities*, ≈ **9,77 % de los ingresos globales** (una sola consultora, sin corroborar). Brasil
domina la inversión regional en datacenters, lo que acopla la demanda de IA a la tensión de red; su
ventaja declarada es **energía renovable abundante y barata** y su restricción, **la capacidad de red**.

**Hueco de oferta que sigue abierto, medido otra vez:** el barrido de este pase por protocolo
(`SunSpec`, `IEC 62056`, `SAREF`) devolvió **cero repos de origen LATAM** — 9 EMEA, 4 North America.
No se re-midió con vocabulario español/portugués porque **esta KB ya lo hizo cuatro veces con
resultado cero**, y repetirlo no añade información. La conclusión se mantiene y se refuerza: en la
capa de medición **no hay ecosistema abierto regional con el que competir**, y por tanto **publicar
una pieza propia sigue siendo la jugada más barata de posicionamiento** en la región.

### Actualización del decimocuarto pase (2026-11-21) — LATAM

**El hallazgo del pase invierte un cero que esta KB midió cuatro veces.** El pase 13 anotó *"CERO
repos de origen LATAM en este barrido, vocabulario es/pt NO re-ejecutado porque ya se midió cero
4×"*. Aplicando la lección transferida del pase de automotive —**un cero medido con consultas largas
o genéricas es una afirmación sobre el instrumento, no sobre el sector**— se re-ejecutó la búsqueda
con **el nombre propio del operador o del regulador**, que es el discriminador que esta KB ya sabía
que funciona (T43).

Resultado: **no hay un cero. Hay una capa entera**, y tiene una forma muy definida.

| Repo | Licencia | País | Qué hace | ★ / forks |
|------|----------|------|----------|-----------|
| [`Mcp-Brasil/mcp-brasil`](https://github.com/Mcp-Brasil/mcp-brasil) | **MIT** | Brasil | **Servidor MCP de 70 APIs públicas brasileñas, 533 tools.** Incluye sección *Energia e Infraestrutura* con feature `aneel` (**4 tools**: SIGA, generación distribuida, tarifas, banderas) | **1.868** ★ |
| [`eniocc/bdgd-tools`](https://github.com/eniocc/bdgd-tools) | **MIT** (byte-read 1.074 B) | Brasil | **Convierte la BDGD de ANEEL a elementos OpenDSS.** El puente entre el dato regulatorio de distribución y el simulador | 10 ★ / **9 forks** / 16 issues |
| [`riclolsen/json-scada`](https://github.com/riclolsen/json-scada) | GPL-3.0 | Brasil | SCADA completo (ya en la KB; **slug correcto registrado este pase**) | 513 ★ |
| [`GuilhermeBarros12/rag_aneel`](https://github.com/GuilhermeBarros12/rag_aneel) | **MIT** (byte-read 1.100 B) | Brasil | RAG sobre normativa de ANEEL. Push 2026-11-14 | 3 ★ |
| [`nightcrowsgui5-netizen/radar-curtailment-sin`](https://github.com/nightcrowsgui5-netizen/radar-curtailment-sin) | **MIT** (byte-read 1.080 B) | Brasil | Cuantifica el **curtailment renovable por *constrained-off*** sobre datos abiertos del ONS | 0 ★ |
| [`brenoloureiro/ons-energy-viz`](https://github.com/brenoloureiro/ons-energy-viz) | **MIT** | Brasil | Visualizador de generación del ONS | 0 ★ |
| [`fcingolani/cammesa-api`](https://github.com/fcingolani/cammesa-api) | **MIT** | Argentina | API/CLI para series de CAMMESA (ya en la KB). ⚠️ **sin push desde 2017** | 9 ★ |
| [`batuenergy/atlas-sen`](https://github.com/batuenergy/atlas-sen) | MIT (rescatada en pase previo) | México | Atlas del SEN. **Push de hoy, 2026-11-21** | 11 ★ |

#### La caracterización, que es lo vendible

**El open source energético de LATAM no es una capa de modelado ni agéntica: es una capa de
acceso al dato del regulador.** Casi todo lo encontrado hace lo mismo —leer ANEEL, el ONS, CAMMESA,
CENACE y volverlo consultable— y casi nada construye por encima. Eso tiene dos consecuencias
directas y opuestas, y conviene presentar las dos:

1. **A favor:** el trabajo de *plumbing* regional **ya está hecho y es permisivo**. No hay que
   construir el conector a ANEEL: hay un MCP de 1.868 ★ con 4 tools de ANEEL y un conversor
   BDGD→OpenDSS con 9 forks. Un proyecto LATAM arranca **por encima** del dato, no en él.
2. **En contra, y es el hueco de Globant:** **no hay nada por encima.** La capa de optimización, de
   pronóstico operativo y agéntica sobre ese dato **no existe en la región**. El pase 13 ya definió
   el hueco como *"distribución / capa agéntica / dossier"*; este pase lo confirma **con el
   inventario delante** en lugar de por ausencia de resultados.

#### Dos avisos de licencia, los dos importantes

- **`mcp-brasil` separa licencia de código y licencia de dato, y lo dice su propio README:** el MIT
  cubre **sólo el código**; cada fuente tiene su licencia (`SOURCES.md`) y hay una
  `ACCEPTABLE_USE.md` que el README pide leer **antes de uso comercial, periodístico o decisorio**.
  Para el feature que nos ocupa, `SOURCES.md` dice: `aneel`, `antt` → *"open data; atribuição"*.
  **Traducción operativa: utilizable comercialmente, con atribución.** Está limpio — pero la
  comprobación había que hacerla, porque **MIT en el repo no dice nada del dato que el repo
  descarga**.

  > **Clase de riesgo nueva y general para toda la flota:** un cliente MCP permisivo sobre datos de
  > terceros tiene **dos licencias, no una**. Verificar la del dato, no sólo la del código. Un
  > conector MIT a una fuente con dato restringido es un problema contractual que ningún
  > verificador de SPDX detecta.

- [`vodikus/ha_tarifas_energia_brasil`](https://github.com/vodikus/ha_tarifas_energia_brasil) (33 ★,
  tarifas y banderas de ANEEL para Home Assistant): la API reporta **NOASSERTION**, pero el byte-read
  devuelve **GPL-3.0-or-later** (715 B, 0 coincidencias de `LESSER`). **No es permisivo: excluido**
  de las tablas recomendadas. Ver la clase de licencia "notice corto" en `intel/trends.md`.

#### Contexto de mercado de la región

- **Moody's**: el **suministro eléctrico y la capacidad de red —no la demanda—** son la restricción
  principal a la expansión de IA en América Latina. Es la misma tesis central que esta KB sostiene a
  nivel global, y en LATAM es donde muerde antes.
- Capacidad de datacenter de la región: **~2.340 MW a principios de 2026**, creciendo **15-20 % anual**.
- **Eletrobras** sigue siendo el despliegue nombrado de referencia (con C3.ai, monitorización de red).
- Chile aplica IA a **pronóstico de renovables**; Brasil, Uruguay y México a modernización de red y
  planificación de infraestructura.
- Huecos declarados de la región: red, regulación, talento especializado y conectividad.

⚠️ Fuentes de este bloque: prensa sectorial y páginas de evento (BNamericas, Moody's vía prensa,
DCPI-LATAM, OLADE). **No se localizó norma primaria de IA-energía de 2026 en la región**; lo que hay
son marcos de datacenter y la consulta del MME brasileño ya registrada (**consulta, no ley** — el
aviso del pase 13 sigue en pie).


#### Actualización del decimoquinto pase (2026-11-21) — LATAM

**El mejor gancho comercial de la región es una cifra de desperdicio.** Se reporta que Brasil
**recortó (curtailment) el 20,6% de su producción solar y eólica en 2025**. ⚠️ Fuente de análisis
sectorial, no del operador; verificar contra ONS antes de usarla con cliente. Si se sostiene, es el
argumento más directo que existe en LATAM para el stack que esta KB cataloga: un recorte de ese
tamaño **no es un problema de generación sino de pronóstico, despacho y flexibilidad**, que es
exactamente la capa abierta y permisiva que la KB tiene inventariada. Se vende como reducción de
desperdicio medible, no como "transformación digital".

**Movimiento de mercado y de regulación** (⚠️ todo de comentario sectorial; el pase no alcanzó
documento de regulador):

- **Brasil** — **subasta de capacidad de reserva récord de 19,5 GW**, orientada a fiabilidad en un
  sistema **hidro-dominante y muy expuesto al clima**. Las **aprobaciones municipales** siguen
  siendo un riesgo recurrente de localización para hiperescaladores. Se referencia una ley de
  incentivos a centros de datos, **REDATA**; ⚠️ una fuente fecha su promulgación en **septiembre de
  2026**, lo que es **inconsistente** con otras — **no citar la fecha**.
- **Chile** — se consolida como **líder regional en almacenamiento en baterías**, y a la vez su
  **licenciamiento ambiental ha congelado o cancelado proyectos** de alto perfil. Otra fuente lo
  describe como destino de **menor volatilidad** para capital de infraestructura de IA de larga
  duración, por estabilidad política y previsibilidad regulatoria. Las dos cosas son compatibles:
  **riesgo de permisos alto, riesgo de régimen bajo**. Se reporta que Chile ya integró **pronóstico
  renovable con IA**.
- **México** — reformas regulatorias amplias, pero el **proceso de interconexión sigue siendo opaco
  en coste y en plazo**, y el crecimiento en **Querétaro** ha traído retrasos de expansión del
  sistema y de energización de edificios de centro de datos.
- **Brasil, Uruguay y México** aplicando IA a modernización de red y planificación de
  infraestructura.
- "**Más de 10 GW** de capacidad lista para conectar en 2–3 años en mercados latinoamericanos":
  ⚠️ **análisis interno de un desarrollador** (Atlas Renewable). Atribuir siempre; no adoptar como
  dato de mercado.

**La cadena de oferta LATAM se completa, y es el cambio estructural del pase para la región.** El
pase 14 descubrió que el "cero de repos LATAM" era un artefacto del instrumento y encontró una capa
de **acceso al dato del regulador**. Este pase cierra el eslabón siguiente: **del dataset del
regulador al modelo de red ejecutable**.

| Pieza | Licencia | Qué resuelve |
|-------|----------|--------------|
| [`mpfarias/tarifas-energia-api`](https://github.com/mpfarias/tarifas-energia-api) | **ISC** (manifiesto, 463 B) | Tarifas eléctricas de ANEEL como API |
| [`eniocc/bdgd-tools`](https://github.com/eniocc/bdgd-tools) | MIT (ya en la KB) | Utilidades sobre la BDGD de ANEEL |
| [`PauloRadatz/bdgd2opendss`](https://github.com/PauloRadatz/bdgd2opendss) | MIT (leída, 1.069 B) | **Convierte la BDGD de ANEEL en elementos OpenDSS**: el dato del regulador se vuelve modelo simulable |

Tres piezas permisivas de origen brasileño sobre el **mismo dato regulatorio**, encadenables. Es la
primera vez que LATAM aporta una **cadena** y no piezas sueltas, y permite proponer un piloto de
distribución en Brasil **sin dependencia de proveedor y sin dato propietario**. **ISC** es permisiva
aprobada por OSI (equivalente funcional de MIT) y es su **primera aparición** en esta KB.

⚠️ **Gap que sigue abierto, declarado:** **ningún repo de origen LATAM en la capa agéntica/LLM**. La
oferta regional es de **acceso a datos y modelado**, no de agentes. El vocabulario agéntico en
español y portugués **no se re-ejecutó en este pase** —se midió cero cuatro veces en pases
anteriores, pero **eso fue con el instrumento largo** y T58 obliga a re-sondearlo corto: es el
**open item 15-R2** y hoy es el candidato más probable a falso cero de toda la KB.

### Actualización del pase 16 (2026-11-24) — LATAM

**El cambio de fondo del pase: LATAM deja de ser una región de consumo de tecnología agéntica y
pasa a publicar la suya, desde el operador del sistema y con licencia permisiva.**

**1. El ONS brasileño publica su capa agéntica, Apache-2.0.**
[`ONSBR/TIAGO-Dados-Abertos`](https://github.com/ONSBR/TIAGO-Dados-Abertos) es el **servidor MCP
oficial** de `dados.ons.org.br`. **Es el primer servidor MCP publicado por el operador de un sistema
eléctrico nacional que esta KB registra, en cualquier región.** Arquitectura: capa semántica **ODCS
v3.1.0** en YAML que declara schema, unidades y **aditividad por columna**; el servidor rutea, valida
y ejecuta; **el modelo del cliente escribe el SQL**; **ningún LLM corre en el servidor**; y cuando no
puede probar un dato **declara desconocido en vez de deducir**. Motor **DuckDB**, paquete en PyPI.

**Esto cierra el ítem abierto 15-R2** («cero repos agénticos de origen LATAM»), y lo cierra el
**idioma**: la consulta que lo encontró tiene cuatro palabras en portugués (`ons dados abertos mcp`,
`total_count: 1`). El cero anterior era del instrumento (T63).

**2. Y detrás había una organización entera.** Las **13 direcciones de `ONSBR`** estaban ausentes de
un inventario de 500. Incluyen los **modelos del operador, permisivos**: `smapOnsR` (**MIT**, SMAP/ONS
de afluencias, en R), `PrevCargaDESSEM` (**MIT**, previsión de carga, copyright **CEPEL + ONS**) y
`prevcarga` (**Apache-2.0**, reescritura con push del **23-nov-2026**).
⚠️ `ONSBR/DadosAbertos` es el más estrellado (43 ★) y **el único sin licencia**: inutilizable.

> **Brasil queda como la única región de esta KB donde el operador del sistema publica, a la vez y
> permisivamente, sus modelos de previsión y su capa de acceso agéntica.** Eso cambia el punto de
> partida de un *engagement*: no se propone construir el modelo, se propone **operacionalizar,
> validar y poner interfaz al modelo que el operador ya publica** — defendible ante el regulador
> precisamente por eso.

**3. TIAGO como despliegue, con las fechas en conflicto declarado.** TIAGO = *Tecnologia de
Inteligência Artificial Generativa do ONS*, sobre **AWS Bedrock**, contra el Portal de Dados Abertos
(**85 datasets**). ⚠️ **Fechas inconsistentes entre fuentes**: una sitúa el lanzamiento el
**17-ago-2026** y otra lo da «en operación desde julio». Existe además **otro TIAGO anterior**,
herramienta interna de búsqueda documental reportada en **noviembre de 2024**, y el nombre aparece
escrito también como «Thiago». **No fijar una fecha única.** El ONS publica su propia advertencia de
que la herramienta puede producir imprecisiones y que para posición institucional hay que usar los
canales oficiales — esa frase es **un activo de venta**: el operador ya escribió la frontera que el
cliente va a querer oír. Hay además una herramienta separada del ONS para consultar **Procedimentos
de Rede**.

**4. Confirmación de arquitectura de origen regional.** Un artículo de **PSR** (julio de 2026)
propone un agente que interactúa con un **modelo hidrotérmico** únicamente a través de **capacidades
de dominio controladas y tipadas**, y deja escrito que **el agente no reemplaza al solver de
optimización**. Misma frontera que TIAGO implementa. ⚠️ Es **opinión técnica**, no norma ni
despliegue: vale como precedente de que el patrón es consenso regional.

**5. El entorno regulatorio: fragmentación medida.** Un estudio de la **Universidad de los Andes
(2026)** cuenta **716 instrumentos, normas y proyectos de ley sobre IA en 23 países y territorios**,
la mayoría iniciados desde 2023, y describe la región como **derivando hacia la fragmentación**.
**Siete países** adoptaron formalmente los **Principios de IA de la OCDE** (Argentina, Brasil, Chile,
Colombia, Costa Rica, México, Perú). **Colombia** optó por política nacional (**CONPES 4144**,
feb-2025, hasta 2030) en vez de obligaciones horizontales inmediatas. **Brasil** tiene reglas firmes
de IA en el poder judicial; **Chile** modernizó protección de datos y ciberseguridad.
**Consecuencia comercial: en LATAM el expediente es por país, y la fragmentación es el argumento para
vender una capa de cumplimiento reutilizable** — exactamente lo contrario de APAC, donde lo que no
transfiere es el modelo técnico.

**6. Infraestructura y energía para IA.** **México** debate requisitos de **consumo eléctrico y de
agua** para centros de datos; **Argentina** evalúa incentivos para grandes inversiones de
infraestructura de IA, con **Vaca Muerta** como atractivo de gas; **Chile** aporta renovables,
almacenamiento y experiencia atrayendo centros de datos, pero con **restricciones de transmisión y
disponibilidad de agua** (consistente con el riesgo de permisos alto / riesgo regulatorio bajo del
pase 15). Competencia geopolítica en **Brasil**: **Huawei e iFlytek** en infraestructura de
supercomputación en Río de Janeiro y **Nvidia** esperada en Río Grande do Norte. **Paraguay**: el
desarrollador **Araico** con una compañía estadounidense de infraestructura para nube de IA
alimentada por **Itaipú**.

**7. Startups regionales nombradas:** **Niko Energy** (México, visión por computador para evaluar
solar en tejado, camino a *virtual power plants*) y **Ainwater** (Chile, IA para el consumo
energético de utilities de agua).

**8. Lo que se mantiene del pase 15:** Brasil **curtailed el 20,6 % de solar+eólica en 2025**
(análisis sectorial, verificar contra ONS) — sigue siendo el gancho comercial más directo de la
región, porque ese desperdicio es un problema de **pronóstico, despacho y flexibilidad**, y ahora
**los modelos de pronóstico del propio operador están disponibles con licencia MIT**. La combinación
de ambos hechos es la propuesta LATAM más fuerte que esta KB ha podido formular.

**Oportunidad concreta:**
1. **Compuerta de contratos de datos sobre portal de regulador u operador** (receta 53): el ONS
   publicó el servidor Apache-2.0; el trabajo facturable es **escribir los contratos ODCS del dominio
   del cliente**, que es consultoría de dominio. Replicable sobre ANEEL, CAMMESA, CEN de Chile.
2. **Reducción de *curtailment*** con `smapOnsR` + `prevcarga` del operador, más el stack de
   pronóstico ya inventariado.
3. **Capa de cumplimiento reutilizable país por país**, justificada por los 716 instrumentos.

⛔ **No citar las cifras de `nivelics.com`**: el texto publicado contiene marcadores **`[VERIFY]` sin
rellenar** donde deberían ir sus estadísticas de adopción.
⚠️ **WEF**: la adopción creciente **todavía no produce impacto medible**, y muchas organizaciones no
alcanzan escala. Contrapeso honesto a los puntos anteriores.

### Actualización del pase 17 (2026-11-24) — LATAM

**La cifra regulatoria que LATAM no tenía, y reencuadra la región entera.** Un estudio de la
**Universidad de los Andes** (2026) cuenta **716 instrumentos regulatorios, normas y propuestas
legislativas relacionadas con IA en 23 países y territorios** de la región. El dato importa por lo
que corrige: esta KB venía describiendo LATAM como región de **vacío regulatorio**, y la medición
dice que el problema no es la ausencia de normas sino su **fragmentación**. Para el estudio eso
cambia el producto: no es «aquí todavía no hay que cumplir nada», es **«hay que cumplir 23 cosas
distintas»**, y eso es trabajo de expediente multijurisdiccional, que se cotiza.

**Madurez por país, con la cautela de la fuente:** Perú y El Salvador destacan con legislación
activa; Colombia, México y Brasil siguen construyendo o debatiendo sus marcos; **México sigue sin
ley específica de IA** y algunas empresas usan los principios del **AI Act europeo como estándar de
facto** —lo que convierte el expediente de EMEA de esta KB en **material reutilizable en México**.

**Adopción energética, por caso y no por agregado:**

- **Brasil** sigue siendo el caso más claro: el auge de la **generación distribuida** arrastró
  adopción de **contadores inteligentes** y plataformas en nube de gestión energética en tiempo
  real. Se conecta directamente con lo que esta KB ya tiene: la cadena
  *dato del regulador → modelo ejecutable* (`tarifas-energia-api` ISC + `bdgd-tools` MIT +
  `bdgd2opendss` MIT) y, desde el pase 16, **los modelos de previsión de carga y afluencia
  hidrológica del propio ONS** más su **servidor MCP**, todo permisivo.
- **Chile** usa IA para **despacho** y **pronóstico de irradiancia solar** — que es exactamente la
  capa de pronóstico de esta KB (`openSTEF`, `CityLearn`) aplicada al problema que Chile ya tiene.
- **Petrobras** empezó por **mantenimiento predictivo en áreas no críticas** — la misma forma
  conservadora (*empezar fuera del lazo de control*) que esta KB recomienda, aquí ya ejecutada por
  el mayor operador de la región.

**El número que condiciona cualquier propuesta en LATAM:** un informe de 2026 sostiene que **el
45 % de los modelos de ML de LATAM nunca llega a producción**. Tómese como orden de magnitud y no
como medición fina, pero la consecuencia de diseño es sólida y coincide con lo que IDC dice a escala
global (**el cuello de botella es el entorno de datos, no el modelo**): en LATAM **el entregable no
puede ser un modelo**, tiene que ser **la vía de puesta en producción** —ingesta, contrato de datos
(**ODCS**), compuerta de validación y operación—. Es la receta 53 de esta KB, y este dato es su
mejor argumento de venta.

**Jugadores y foros:** **ECLAC/CEPAL** con grupo de trabajo de IA bajo la agenda **eLAC**, el **BID**
publicando encuestas de adopción de **más de 2.200 empresas** latinoamericanas, Quorum (Colombia,
Brasil, Argentina) y SLB en digitalización de yacimientos. Brasil y Colombia se citan como líderes
regulatorios; Brasil se posiciona como **hub** de IA.

**Lo que este pase NO aporta a LATAM, y hay que decirlo.** **Cero repos nuevos de origen LATAM.** El
barrido de este pase fue de **lenguaje de programación y de institución científica**, dos ejes en
los que la región no apareció: no hay agencia científica nacional latinoamericana publicando modelos
de red permisivos al modo de **CSIRO**, ni ecosistema Julia regional. La cadena LATAM de esta KB
sigue siendo la del pase 16 (**ONS + reguladores**), que es sólida y es **la única región donde el
operador del sistema publica a la vez sus modelos y su capa de acceso agéntica**, pero **no creció
hoy**. Ítem abierto **17-R3**: barrer agencias científicas y laboratorios nacionales de LATAM
(INPE, CEPEL, CONICET, IPN, Fiocruz-equivalentes del sector) por **nombre de institución**, que es
el eje que hoy dio todo el rendimiento en APAC y NA.

⚠️ `nivelics.com` volvió a aparecer en el barrido de LATAM y **sigue descartado** (T71): su texto
publicado contiene marcadores **`[VERIFY]` sin rellenar** donde deberían ir sus estadísticas de
adopción. Las cifras de esta sección provienen de otras fuentes. La mayor parte del barrido de LATAM
sigue devolviendo **blogs de proveedor**: trátense los números como indicativos.


### Actualización del pase 18 (2026-11-24) — LATAM

**La medición de este pase matiza, con número, el hallazgo propio del pase 6 («LATAM deja de ser un
gap de oferta»): LATAM tiene la capa de DATOS de red y no tiene la capa de MODELO meteorológico.**

Instrumento: 4 consultas **cortas** en español y portugués (T27, la receta que esta KB validó para
romper ceros regionales falsos):

| Consulta | Resultados | Techo de estrellas | Qué son los mejores hallazgos |
|----------|-----------|--------------------|-------------------------------|
| `pronostico solar` | 14 | **1 ★** | `orozcoig/pronostico-solar` (MIT, 0 ★, «banco de pruebas y motor de pronóstico operativo solar»); `AHidalgoG/pronostico_solar_tarapaca` (1 ★, Chile) |
| `energia solar brasil` | 27 | **5 ★** | `alves05/Analise_Energia_Solar_Brasil` (GPL-3.0, 5 ★, análisis, no modelo) |
| `ONS carga` | 34 | **1 ★** | [MateusFPavan/ons-carga-eda](https://github.com/MateusFPavan/ons-carga-eda) (**MIT**, 1 ★, 2026-08-25): pronóstico horario *day-ahead* de la carga SE/CO de Brasil, y su descripción dice que **un *foundation model* bate la línea base** |
| `irradiancia` | 82 | **0 ★** | Todo trabajo de curso |

**Cero institucional, medido y no silencioso.** No hay en esta capa ningún repo de un operador, un
regulador, una universidad o un laboratorio de la región —y esto **contrasta directamente** con lo
que esta misma KB midió en el pase 16: la organización `onsbr` del operador nacional brasileño, con
13 repos inventariados, y la familia de modelos nacionales LATAM del pase 6. **La región publica sus
datos de red y no publica modelos de atmósfera.**

**Por qué esto es una oportunidad bien definida y no un lamento.** La capa de modelo es
**geográficamente agnóstica**: `anemoi`, `graphcast` y `earth2studio` son Apache-2.0 y se entrenan o
se afinan con los datos que se les den. Lo específico de la región es **el dato de validación y el
caso de negocio**, y los dos existen y son públicos:

| Oportunidad | Base ya verificada | Por qué muerde aquí |
|-------------|--------------------|---------------------|
| **Afinar y evaluar un modelo global abierto con datos LATAM** | `anemoi-core` + `anemoi-datasets` (Apache-2.0, `incubating` → fijar *tag*) + datos del ONS (`onsbr`, ya inventariado) + observación nacional | **Nadie lo ha publicado.** Es el primer entregable con *novelty* real y con dueño natural: un operador o un gran generador |
| **Reducir vertimiento con pronóstico** | `pvnet` / `open-data-pvnet` (MIT) + `gridpp` (LGPL, dependencia) + `ecmwf-opendata` (Apache-2.0) | En 2025 se descartó el **20,6 %** de toda la energía solar y eólica conectada al Sistema Interconectado Nacional de **República Dominicana**; redes rezagadas frenan la transición también en Brasil y Chile |
| **Operar almacenamiento contra pronóstico** | La pila de este pase + el marco regulatorio nuevo | **ANEEL aprobó el 3 de junio de 2026** el marco regulatorio de almacenamiento en Brasil; en **Colombia** la CREG avanza con el **Proyecto de Resolución 701-103 de 2025** para integrar SAEB a la red; en **México** un decreto reconoce el almacenamiento como instalación sujeta a coordinación y da **24 meses** al operador para integrarlo a la programación operativa. Un activo de almacenamiento sin pronóstico es un activo mal despachado |
| **Inercia y *grid-forming* como servicio complementario** | — (gap declarado) | Según OLACDE, los inversores *grid-forming* y los servicios asociados a la **inercia** son ya debate regulatorio regional. **Esta KB no tiene base abierta para esto**: se declara como hueco, no se rellena |

**Señal institucional nueva de la región, a nivel político:** los ministros de energía de la región
acordaron un **diagnóstico sobre los efectos de la IA en el sector eléctrico** —incluida la demanda
de centros de datos— y la creación de un **grupo técnico sobre uso de IA en redes inteligentes y
renovables**. Es el primer movimiento multilateral LATAM específico sobre IA en la red que esta KB
registra. ⚠️ Fuente secundaria (`WebSearch`, prensa regional); conviene verificar el acta cuando haya
red.

⚠️ **Lo que NO se afirma.** `MateusFPavan/ons-carga-eda` tiene **1 estrella**: se inventaría como
**señal de que el problema se está atacando en la región**, no como componente. Proponerlo como base
de producto sería exactamente el error que esta KB documenta desde el pase 10.

### Actualización del pase 19 (2026-11-24) — LATAM

**La restricción regional tiene cifra de agencia de calificación, y apareció un contraejemplo
nombrado a la tesis de «nada en tiempo real».**

- **La energía es la restricción, no la demanda — y ahora con número.** Según análisis de
  **Moody's**, la región tenía a comienzos de 2026 unos **2.340 MW** de capacidad instalada de
  centros de datos, creciendo **15-20 % anual**, y el crecimiento de la IA estará limitado **más por
  suministro eléctrico, expansión de red e inversión que por demanda**. Esto invierte el argumento
  comercial habitual: **el cuello de botella es vendible**, porque interconexión, pronóstico y
  flexibilidad son exactamente la pila abierta que esta KB tiene inventariada.
- **La ventaja estructural, para la misma conversación:** América Latina y el Caribe genera cerca
  del **70 % de su electricidad con fuentes limpias**, muy por encima del promedio mundial (WEF).
  Combinado con lo anterior: **la región tiene la energía limpia y le falta la red** — y la red es
  software antes que acero.
- ⚠️ **Contraejemplo nombrado, y hay que registrarlo con honestidad.** **Eletrobras** planeaba usar
  sistemas de **C3.ai** para monitorear y responder a fallas de red **en tiempo real** (Reuters, vía
  The Dialogue). Esta KB sostiene desde el pase 12 que el trabajo vendible es de planificación y no
  de control en tiempo real. Este caso **no refuta la tesis**: es **propietario** (C3.ai, no pila
  abierta), está descrito como **plan/anuncio y no como operación medida**, y la fuente es
  secundaria. Pero es el **primer contraejemplo nombrado** y se inventaría como tal — un *incumbent*
  regional moviéndose hacia tiempo real con proveedor cerrado. **Si el cliente lo cita, la respuesta
  honesta no es negarlo: es distinguir piloto anunciado de sistema en operación.**
- **Chile** aplica IA a **despacho** y **pronóstico de irradiancia solar**; **Brasil** tiene un auge
  de generación distribuida que arrastra medición inteligente y gestión energética en nube. Ambos
  casos de uso están cubiertos por piezas permisivas que esta KB ya tiene.
- **Lo que encarece el capital, y conviene decirlo en la propuesta:** riesgo cambiario, ciclos
  políticos e incertidumbre de permisos afectan cómo prestamistas e hiperescaladores **tasan el
  riesgo** de la región frente a mercados consolidados. Es contexto de financiación, no objeción
  técnica.
- **Suministro de origen LATAM: el cero era de forja, y sigue bloqueado por licencia.** Fuera de
  GitHub hay código argentino real —**OpenREiD**, del Instituto de Energía Eléctrica de la
  **UNSJ-CONICET** (San Juan), *plugin* QGIS sobre OpenDSS, activo en SourceForge con ficheros al
  2026-10-05— pero **sin licencia declarada** (`licenses: []` en la REST de SourceForge), igual que
  `openpy-dsse` en PyPI (`Other/Proprietary`) y `jlara6/OpenPy-DSSE` en GitHub (`NOASSERTION`,
  *push* 2023-04-27). **El efecto práctico para un *engagement* es el mismo que un cero —no hay base
  presupuestable— pero la salida es distinta y es accionable: hay un instituto identificable con
  quien hablar de relicenciamiento**, no un desarrollo desde cero. Ver el pase 19 en
  `agents/trending.md`.

⚠️ **Fuentes: Moody's vía prensa brasileña (`opovo.com.br`, `datacenterdynamics.com/br`), WEF,
BNamericas (**de pago, no consultado**) y The Dialogue, todo vía `WebSearch` a nivel de fragmento.**
La cifra de 2.340 MW es **de agencia de calificación citada por prensa**, no de fuente primaria.
**No se encontró** ningún reglamento LATAM de IA en energía de 2026: se declara como hueco medido,
no como ausencia de búsqueda.

### Actualización del pase 20 (2026-11-28) — LATAM

**ESTE ES EL PASE EN QUE LATAM DEJA DE SER EL LADO DE LA DEMANDA. NO ES RETÓRICA: ES EL
INVENTARIO.** El método central del plano —*Stochastic Dual Dynamic Programming*— se usa en todo
el mundo para operar sistemas hidrotérmicos, y **las instituciones que publican herramientas
abiertas sobre él son brasileñas.** Verificado repo por repo, licencia leída en bytes:

| Repo | Institución | Licencia (bytes / sha256_12) | ★ | Último push |
|---|---|---|---|---|
| [psrenergy/IARA.jl](https://github.com/psrenergy/IARA.jl) | **PSR + CCEE** (Câmara de Comercialização de Energia Elétrica) | MPL-2.0 (16.874 B / `fa0df820fdbb`) | 11 | 2026-11-18 |
| [LAMPSPUC/HydroPowerModels.jl](https://github.com/LAMPSPUC/HydroPowerModels.jl) | LAMPS, **PUC-Rio** | MIT (1.085 B / `fae8f80743ac`) | 13 | **2026-11-28** |
| [LAMPSPUC/StateSpaceModels.jl](https://github.com/LAMPSPUC/StateSpaceModels.jl) | LAMPS, PUC-Rio | MIT (1.129 B / `07c60bcbfd72`) | 295 | 2026-08-24 |
| [LAMPSPUC/PWF.jl](https://github.com/LAMPSPUC/PWF.jl) | LAMPS, PUC-Rio | MIT (1.117 B / `3e3422ac2f8d`) | 20 | 2023-08-17 |
| [Bittencourt/openDESSEM](https://github.com/Bittencourt/openDESSEM) | individual (BR) | MIT (1.083 B / `0f3604aacd56`) | 2 | 2026-07-14 |
| [rjmalves/sddp-lab](https://github.com/rjmalves/sddp-lab) | individual (BR) | MIT (1.069 B / `b7dff904de93`) | 1 | 2026-11-19 |
| [psrenergy/PSRClassesInterface.jl](https://github.com/psrenergy/PSRClassesInterface.jl) | PSR | MPL-2.0 (16.724 B / `4b89d4518bd1`) | 9 | 2025-10-17 |
| [psrenergy/LightBenders.jl](https://github.com/psrenergy/LightBenders.jl) | PSR | MPL-2.0 (16.724 B / `4b89d4518bd1`) | 5 | 2026-09-08 |
| [psrenergy/Quiver.jl](https://github.com/psrenergy/Quiver.jl) | PSR | MIT (1.059 B / `fc54599a2d1a`) | 6 | 2026-11-11 |
| [josiasritter/nechi-reservoir-network](https://github.com/josiasritter/nechi-reservoir-network) | académico, cuenca del **Nechí (Colombia)** | MIT (1.068 B / `a00aee3f56fc`) | 7 | 2023-08-18 |

**El dato institucional más fuerte del pase, y surgió del preámbulo de un archivo de licencia:**
el `LICENSE` de `IARA.jl` empieza con *«Copyright (c) 2024: PSR, CCEE (Câmara de Comercialização
de Energia Elétrica), and contributors»*. **CCEE es la cámara que liquida el mercado eléctrico
brasileño.** Es decir: el organismo que *settlea* el mercado co-publica, con licencia permisiva de
copyleft débil, un simulador para **analizar opciones de diseño de mercado**. Eso confirma —en el
caso más claro que esta KB ha encontrado— la ley que el pase de education formuló como T85: *un
actor abre la capa sobre la que debe poder auditarse a sí mismo.* CCEE necesita que los agentes
puedan verificar el diseño; por eso lo abre. Y SINTEF **no** necesita eso, porque le vende la
herramienta a los 25 productores: por eso no lo abre. **La misma ley explica ambos lados.**

**Y DICHO CONTRA NOSOTROS MISMOS, porque el inventario obliga:** la estrella mediana de las diez
filas de arriba es **8**. `PWF.jl` —el repo que lee el formato `.pwf` del sistema eléctrico
brasileño, es decir el activo de localización más difícil de replicar de toda la lista— lleva
**~39 meses sin push**. `openDESSEM`, reimplementación abierta de **DESSEM** (el modelo oficial de
corto plazo del despacho brasileño), tiene **2★**. Esto no se juzga por estrellas: se juzga por
*qué sistema opera el original*. Pero tampoco se vende como ecosistema maduro: se vende como
**base técnica correcta con riesgo de mantenedor único**, y el riesgo se cotiza.

**EL DRIVER COMERCIAL ESTÁ FECHADO Y ESTÁ OCURRIENDO AHORA MISMO — PRIMER PASE DE ESTA KB CON UNA
VENTANA ABIERTA EN LUGAR DE UNA FECHA FUTURA:** la NOAA reporta que **El Niño 2026-2027 sigue
fortaleciéndose, con pico esperado entre noviembre-2026 y enero-2027**, y se estima ~90 % de
probabilidad de que se consolide en el segundo semestre de 2026. **La hidroelectricidad supera el
60 % de la generación en Brasil, Colombia, Perú y Ecuador.** Colombia es el caso más expuesto:
reservas en **76,5 % de la capacidad útil al 22-nov-2026** según datos compilados de **XM**,
pero **otras fuentes reportan los embalses por debajo del 60 % en abril y a mediados de 2026**
— **el conflicto se registra, no se reconcilia**, y la instrucción al equipo es consultar XM
directamente antes de citar cualquiera de las dos. Precedente operativo: en el El Niño de 2024
**Colombia suspendió exportaciones de electricidad a Ecuador** para proteger su propio suministro.
Brasil tiene cuadro partido (sequía e incendios en el norte y la Amazonía; más lluvia e
inundación en el sur), por lo que su riesgo es menos unívoco que el colombiano; el dato de
embalses brasileños más específico que se localizó es de 2024 (~30 % de la capacidad total).

**El mecanismo que hace vendible todo lo anterior cabe en una línea:** menos lluvia → menos
hidro → más térmico → costo marginal más alto. Un modelo de programación estocástica no "predice
la lluvia": **pone precio a la incertidumbre de la lluvia**, y ese precio es la decisión de
cuánta agua guardar. Es el único entregable del plano que un gerente de operaciones puede
defender ante su regulador y ante su CFO con el mismo documento.

**Contexto macro LATAM del pase (fuentes de evento y prensa, atribuidas):** el BRAVO Symposium
2026 del Council of the Americas sentó al ministro de Energía de **Chile** con ejecutivos de
**Atlas Renewable Energy, ODATA y Voltron**; Lucas Salgado (Atlas) formula la inversión de marco
que esta KB venía sosteniendo: *«en la mayor parte del mundo los data centers se tratan como una
nueva carga para la red; en partes de América Latina podrían ser en cambio una solución»*, y
señala riesgo cambiario, ciclos políticos e incertidumbre de permisos como lo que encarece el
financiamiento. OLADE publicó su **Nota Técnica 18 (jun-2026)**. **Colombia y Brasil** siguen
señalados como los dos países que van al frente en reglas de IA en la región, y **CAF** como
actor clave en movilización de capital. **No se localizó ningún reglamento 2026 de IA aplicada a
energía específico de la región: se declara como hueco MEDIDO**, igual que en el pase 19.

### Actualización del pase 21 (2026-11-29) — LATAM

**La región tiene el caso de acceso más documentado del mundo y está en el patio de Globant.**

- **IEMA** (informe **2026-06-02**, seis países del bioma): **~5 millones de personas sin
  electricidad pública y confiable en la Pan-Amazonía**. En Brasil la exclusión es de **0,2 %–0,4 %**
  y está **concentrada** en comunidades amazónicas aisladas, pueblos indígenas y poblaciones
  tradicionales. El porcentaje nacional bajo es, precisamente, lo que hace que el problema sea
  **de focalización geoespacial** y no de capacidad instalada: es un problema de *dónde*, que es la
  pregunta que OnSSET y `gridfinder` responden.
- **El número que vende el proyecto:** las emisiones de los **sistemas aislados** llegan a
  **0,67 t CO₂/MWh**, **casi 17 veces** el promedio de la red nacional brasileña. Un plan de
  reemplazo de diésel en sistemas aislados tiene, por tanto, un retorno de carbono por conexión
  que **ningún otro segmento del sector puede igualar**. Eso convierte el plan en un activo de
  descarbonización, no solo en obra social.
- **Programa «Energias da Amazônia»**: reemplazo de generación diésel costosa en sistemas aislados
  que sirven a **más de 1,96 millones de personas**; **14 proyectos por R$829 millones** aprobados
  en el primer edicto Pró-Amazônia Legal; la **subasta SISOL 2025** agregó **50 MW** para ciudades
  de Amazonas y Pará **fuera del Sistema Interligado Nacional**. Los sistemas fuera de red en zonas
  remotas de la Amazonía **superaron los 100.000 en 2026** (dato oficial citado por AP).
- **Perú**: **BID PE-L1298**, Programa de Electrificación Rural Sostenible y Productiva en la
  Amazonía peruana, **primera operación individual** de una línea de crédito condicional para un
  programa mayor de Transición Energética Justa, con contrato de préstamo listado en **2026**.
  **Reglamento de la Ley General de Electrificación Rural modificado en may-2026**. **MINEM**
  reporta **6 proyectos** completados en 2026 con **más de 19.000 beneficiarios**.
- **GEAPP**: memorando de entendimiento a **cinco años** con Brasil, firmado en **COP30**, para
  energía renovable y empleo verde en comunidades remotas de la Amazonía.

**La oportunidad, dicha con precisión:** el entregable es **planificación geoespacial de mínimo
costo con expediente de carbono**, y los tres insumos están disponibles y son permisivos
(`gridfinder` MIT para inferir red, `PopCluster`/`HDBSCAN` MIT para agrupar, `OnSSET` MIT para
decidir tecnología, `M-LED` MIT para demanda productiva). El revisor acá es un **banco
multilateral** (BID) o un **regulador de subasta** (SISOL/ANEEL), y ambos exigen trazabilidad de
método — que es la ventaja de una cadena abierta sobre un modelo propietario.

**Y hay un entregable-país vivo en el plano, con licencia leída:**
[`Bachirou06/gep_onsset_guinea`](https://github.com/Bachirou06/gep_onsset_guinea) (MIT, 1.164 B,
empujado **2026-11-24**) es un plan de electrificación nacional hecho con OnSSET. No es LATAM —es
Guinea— pero **es la plantilla exacta** de lo que un engagement amazónico produce, y está público.
Vale como referencia de alcance y de formato ante un cliente.

**Se mantiene del pase 19, sin cambio:** la restricción regional tiene número de calificadora
(Moody's ~2.340 MW de capacidad instalada de centros de datos al inicio de 2026, creciendo
15-20 %/año, con el crecimiento de IA limitado **más por suministro, red e inversión que por
demanda**) y **LAC tiene ~70 % de electricidad limpia** (WEF): la región **tiene** la energía
limpia y **le falta** la red. Lo nuevo del pase es que, en la Amazonía, lo que falta no es red:
es **decidir que no habrá red** y dimensionar bien lo autónomo.

**Hueco declarado, cuarto pase consecutivo:** sigue sin encontrarse un **libro de reglas de IA
en energía 2026 específico de LATAM**. Lo que hay es gobernanza de IA transversal, con Brasil y
Colombia adelante.

### Actualización del pase 22 (2026-11-29) — LATAM

**Colombia es el caso más avanzado del plano en toda la región y es el primero que esta KB
encuentra con regulación propia, número oficial de implantaciones y cero software.**

- **CREG Resolución 101 072 de 2025** integró las comunidades energéticas al sistema eléctrico
  creando dos figuras distintas: **Autogeneración Colectiva (AGRC)**, orientada a abastecer sobre
  todo la demanda de sus integrantes, y **Generación Distribuida Colectiva (GDC)**, orientada a
  producir energía conectada a la red. **La distinción importa técnicamente**: son dos reglas de
  liquidación, no dos nombres.
- **Ministerio de Minas y Energía: 589 comunidades energéticas implementadas al corte de julio de
  2026**, en **130 municipios**, beneficiando a **más de 20.000 usuarios**.
- **Brasil**: el mayor mercado de generación distribuida de la región, pero lo comunitario se hace
  por **condominios, consorcios y cooperativas**, y **el intercambio entre pares (P2P) no está
  contemplado** en la regulación. Es una distinción que cambia el alcance de cualquier propuesta
  brasileña: se puede construir reparto entre miembros de un condominio; **no** un mercado P2P.
- **Chile**: marco consolidado de generación distribuida para autoconsumo, pero la fuente más
  específica sobre *comunidades* (Fundación Heinrich Böll) sostiene que el foco sigue en gran
  escala. **Fuente de ~2024: no confirma cambios regulatorios recientes.** Gap declarado.
- **México**: la única figura disponible para comunidades sería el **Generador Distribuido
  Extendido**. **Fuente no reciente.** Gap declarado.
- Un artículo académico de 2026 sobre **comunidades energéticas on-grid en América Latina**
  identifica las barreras institucionales como **legitimidad, financiamiento y coordinación** para
  Argentina, Brasil, Colombia y Chile.

**La oportunidad, y es la más limpia del pase:** hay **589 comunidades reales, operando, con
regulación nacional propia y sin plataforma**. **OptimCE** (Apache-2.0, 13 repos) es la
arquitectura correcta —CRM de miembros, clave de reparto, simulación, facturación, expediente
regulatorio— pero está escrita **para el CWaPE belga**. El trabajo es **portar la clave de reparto
a AGRC/GDC**, no instalar un producto: el modelo de datos y el expediente se reusan, el motor de
liquidación se reescribe contra la Resolución 101 072. Cotizar esto como «implantación de
plataforma» es subestimarlo; cotizarlo como desarrollo desde cero es ignorar que el 70 % ya existe
y es permisivo.

**El revisor sigue siendo el mismo del pase 21 y eso es ventaja de la cadena abierta:** cuando el
que aprueba es un ministerio o un banco multilateral, la **trazabilidad del método** es requisito,
y una pila Apache-2.0 + MIT auditable gana contra un modelo propietario.

**Reconfirmación:** el patrón «la plataforma se adopta, el agente se construye» se cumple por 8.ª
vez, y aquí con el agravante del plano: la capa agéntica P2P existe pero **no tiene licencia**
(5 de 5), así que en LATAM el agente **no se importa de la literatura**: se construye sobre HAMLET
MIT y la clave de reparto propia.

**Gap declarado, 5.º pase:** sigue sin existir un libro de reglas de IA en energía 2026 específico
de LATAM.


### Actualización del pase 23 (2026-11-30) — LATAM · marco legal completo, recurso enorme y **cero software propio**: el hueco mejor definido de esta KB

**Brasil tiene el marco.** La **Lei 15.097/2025**, sancionada el **10-ene-2025** (⚠️ una fuente la
data en dic-2024), establece el marco regulatorio de la eólica marina:

- Alcance: **mar territorial, plataforma continental y zona económica exclusiva**.
- **Dos vías de adjudicación:** *oferta permanente*, otorgada por **autorización**; y *oferta
  planificada*, otorgada por **concesión** mediante licitación competitiva.
- Exige **evaluación de viabilidad locacional** y **licenciamiento ambiental** como requisitos
  previos.
- **Modifica la Lei 10.438/2002** para integrar formalmente la generación marina en la
  **planificación de transmisión** y en las subastas de conexión a la red nacional.
- **Resolución CNPE n.º 1 de 2026:** fija cuatro medidas reglamentarias, entre ellas las **reglas
  de localización**, con una **distancia mínima inicial de 12 millas náuticas de la costa**.
  ⚠️ **Las fuentes discrepan en la fecha** (1-abr-2026 frente a 1-may-2026): la discrepancia se
  registra y **debe resolverse contra el Diário Oficial** antes de usarse.
- **Primera subasta de áreas esperada hacia 2027** — *expectativa de mercado*, **no** fecha
  publicada.
- Pendientes declarados: integración de red, **solapamiento con bloques de petróleo y gas** y
  diseño de subasta.

⚠️ **Cifras NO adoptadas:** 697 GW de potencial técnico y US$180.000 M de impacto en PIB / 516.000
empleos. Provienen de fuentes promocionales y de prensa de divulgación; no se citan en entregables.

#### 🔴 El hallazgo de este pase para LATAM es una **ausencia**, y se escribe para que no se lea como cobertura

**No se encontró un solo repositorio de eólica marina o energía del mar de origen latinoamericano.**
Lo buscado: `topic:offshore-wind`, `topic:floating-offshore-wind`, `topic:marine-energy`,
`topic:wave-energy`, `topic:mooring`, `topic:metocean`, más enumeración de organización y la pata
regional LATAM del barrido. **Las 23 piezas permisivas del pase son de North America** (laboratorios
estadounidenses), **EMEA** (`capytaine`, reescritura de Nemoh/ECN; `pycatenary`, origen **n/d**) y
**APAC** (`SMI-Lab-Inha`, Corea del Sur).

Esto contrasta con el perfil habitual de LATAM en esta KB: en programación hidrotérmica (pase 20) y
en la capa del regulador (pase 14) **las instituciones brasileñas sí publican código**. En el plano
marino **no lo hacen todavía** — y la lectura no es que falte capacidad, sino que el sector aún no
existe industrialmente: la primera subasta no ha ocurrido.

**La oportunidad, dicha como oportunidad y no como queja:** Brasil llega a su primera subasta con
marco legal, recurso y **sin herramienta propia**. El trabajo entregable **hoy**, antes de que haya
áreas que diseñar, es el expediente de candidatura de área de la **Receta 78** — polígonos contra la
regla de las 12 millas náuticas, profundidad, coste relativo de instalación con `ORBIT` y recurso
con QC conforme a IEC con `MHKiT`. Es trabajo de 2026 para una subasta de 2027.

**Contexto regional más amplio** (etiquetado, fuentes débiles): el discurso dominante es LATAM como
**base de energía para la IA** más que como consumidor — Chile y Brasil citados por su electricidad
limpia; se señalan como frenos el **riesgo cambiario, los ciclos políticos y la incertidumbre de
permisos**, que encarecen la financiación. ⚠️ La mayoría de resultados de la pata regional fueron
**páginas de eventos, contenido patrocinado o notas de pago**: se registra el contexto, no se adoptan
sus cifras.



### Actualización del pase 24 (2026-11-30) — LATAM · **INVIERTE EL PATRÓN DE LOS DOS PASES ANTERIORES: aquí LATAM sí tiene el software, y es el mejor del plano**

Los pases 22 y 23 cerraron LATAM con la misma frase: regulación real, demanda real, **cero software
propio**. **En este plano es al revés.**

🔴 **DWSIM es brasileño, y es el simulador de procesos abierto más adoptado que existe.**
`DanWBR/dwsim` (**GPL-3.0, 548★, 183 forks**) más `dwsim5` (183★) y **`dwsim10` (65★, push el día
de la medición, .NET 10 con UI Avalonia)**. Simulador modular secuencial **estacionario y dinámico**,
con interfaz gráfica, en Windows, Linux y macOS.

**Cómo se estableció la región, porque el método importa (T104):** **no** por el nombre del autor.
El propio README del repositorio lleva un *badge* de sitio web que apunta a
**`dwsim.inforside.com.br`** — un dominio **`.com.br`** declarado por el artefacto. El copyright
reza «2008-2026 Daniel Wagner Oliveira de Medeiros and contributors». **La evidencia es el dominio
del proyecto, no el apellido**, que es exactamente la distinción que T104 exige desde el pase 22.

**La restricción que impone, y hay que decirla junto al hallazgo:** DWSIM es **GPL-3.0** (35.149 B,
**cuarta aparición byte-idéntica del GPL-3.0 canónico** en esta KB, tras `symmetricds`,
`offgridders` y `lemlab`). Es decir: **la mejor pieza del plano es copyleft**. Por eso la Receta 80
la usa como **banco de validación interactivo en proceso separado** y nunca enlazada, dejando la
ruta distribuible en manos del núcleo permisivo (`IDAES` BSD-3 + `thermo`/`CoolProp` MIT +
`Cantera` BSD-3 + `NeqSim` Apache-2.0).

**Los activos, y las dos operadoras están en extremos opuestos:**

| Operadora | Utilización | Detalle | Reserva |
|-----------|-------------|---------|---------|
| **Petrobras** (Brasil) | **101,2 % en 2T26**, pico **102,5 %** en abril-mayo, **99 %** en 3T26, **98 %** en octubre | Corriendo **por encima de la nominal** para contener importaciones de combustible durante el choque de precios ligado al conflicto de Medio Oriente. Espera mantenerse cerca del límite operativo en nov-dic y bajar a **~96 % en 1S2027** por mantenimiento y ampliación de **Replan** | Cifras de la propia compañía vía prensa sectorial y documentos 6-K |
| **Pemex** (México) | Sistema **~58-60 %** | **Dos Bocas** es el lastre: ~**144.000 b/d en 2T26 ≈ 42 %** de utilización según una fuente, mientras otra daba ~**205.000 b/d ≈ 60 %** en abril y la cifra propia de Pemex de dic-2025 era **77 %**. Interrupciones repetidas desde comienzos de 2025: energía y cogeneración, paradas de unidades de proceso, fugas e incendios. La planificación de Pemex espera **60-70 % de la nominal durante todo 2026**. **Tula** es el que mejora: de ~66 % (1S2025) a ~**79 %** | ⚠️ **Porcentajes de medios secundarios y con oscilación mensual fuerte: aproximados, y la dispersión ES el dato** |

**La paradoja mexicana que define la oferta:** **más capacidad instalada y a la vez importaciones
de combustible en aumento.** Eso no es un problema de capacidad sino de **disponibilidad y
confiabilidad de unidades**, que es precisamente lo que un modelo de proceso con reconciliación de
datos ataca. Y es el caso de negocio más limpio del plano: **cada punto de utilización en Dos Bocas
vale más que cualquier optimización de margen en una planta que ya corre al 98 %.**

**Cuba** impulsa una reactivación de refinerías (fuente secundaria, sin cifras verificadas).

**Lectura para la KB:** el patrón «LATAM aporta regulación y demanda pero no código» **no es una
propiedad de la región, es una propiedad del plano**. En electrificación y P2P se cumplía; en
planta de proceso, LATAM aporta **la herramienta de referencia**. Conviene dejar de escribirlo como
rasgo regional.



#### 985-M-LATAM — Brasil liquida a todos contra un número que **no publica por API**, y los diez repos que existen lo prueban (pase 27, 2026-12-01)

> ⚠️ **Fuentes secundarias.** Ver el aviso de grado de fuente en **985-M-NA**.

**El mecanismo brasileño, que es el plano entero en una frase:** el **PLD** (Preço de Liquidação
das Diferenças) **se calcula por hora desde enero de 2021** —antes era semanal— lo computa la
**CCEE** por submercado a partir del **costo marginal de operación** y criterios fijados por la
legislación (condiciones hidrológicas entre ellos). **Los agentes que no producen o no compran el
volumen contratado quedan expuestos al precio spot a prorrata** para cubrir sus PPA; en solar, las
discrepancias entre producción declarada y real **disparan exposición directa al PLD**.

⇒ **El PLD es, por construcción, un número MULTIPARTE: la CCEE liquida a todos contra él.** Según
**T136** eso debería producir implementaciones compartidas. **Lo medido es lo contrario.**

**LA MEDICIÓN, Y ES EL CONTRAEJEMPLO QUE REFINA LA TESIS DE LA FLOTA (T138):**
`CCEE PLD` ⇒ **total=10**, **CERO licenciados**, **0 ★ los diez**. Y la causa está escrita por el
propio autor del más capaz:
[`bdsoares/ccee-pld-api-gateway`](https://github.com/bdsoares/ccee-pld-api-gateway) se describe
como *«Gateway em .NET 8 para consultar PLD horário da CCEE… **Usa browser automatizado para
contornar proteções de acesso**»*. El segundo,
[`Joneimar/dashboard-pld`](https://github.com/Joneimar/dashboard-pld), es un panel con serie
histórica **desde 2001** por submercado — **también sin licencia**.

**Brasil no publica una API: publica un portal con protección de acceso. Así que lo que nace no es
una biblioteca sino un raspador de circunvención — y un raspador es desechable, así que nadie lo
licencia.** **Diez repos de PLD no son diez puntos de partida: son diez pruebas de que el punto de
partida no existe.**

**Contexto de capacidad:** **ANEEL proyecta 9.142 MW de capacidad instalada nueva en 2026**
(+**23,4 %** sobre 2025), con la solar centralizada como mayor componente.

**⚠️ NO CITABLE:** un **PLD mostrado de 57,31 R$/MWh** (instantáneo y sin verificar contra el
sitio de la CCEE) y el relato de la **subasta de capacidad de 2025 cancelada / 2026 liquidada**
—una sola fuente de resumen—. **Y la IA: la única conexión directa hallada entre la CCEE y la IA
es que participó en un debate sobre datacenters e IA en CONIBEN 2026. Es una mención de agenda, no
un marco regulatorio, y no se vende como tal.**

**La oportunidad, y es doble:**

1. **La capa de acceso con procedencia.** Lo que ninguno de los diez repos hace es registrar
   **cuándo se publicó cada PLD y cada revisión posterior** — exactamente lo que
   [`nordic-balancing-watch`](https://github.com/Razikale365/nordic-balancing-watch) (MIT) hace
   para los nórdicos. **El patrón es importable; el dato no.** En una liquidación disputada el
   hecho que se discute es *«este PLD era el vigente EN ESTE INSTANTE»*, y hoy nadie lo puede
   probar desde una base abierta.
2. **La aritmética de exposición a prorrata.** Es la mitad facturable y **no está en ningún ERP**
   (ver la undécima confirmación en `verticals/solutions.md`).

**Y una pieza agéntica que sí toca la región, con su límite dicho:**
[`datons/agent-plugins`](https://github.com/datons/agent-plugins) **MIT** empaqueta MCP y *skills*
**en castellano** para **ESIOS ibérico y legislación española, italiana y CHILENA**. **Es el único
artefacto agéntico de esta KB cuyo alcance declarado incluye un país LATAM** — y hay que decir que
**cubre Chile, no Brasil**, y que es un *plugin* de datos y legislación, **no un motor de
liquidación**.

**HUECOS DECLARADOS, NO COBERTURA:** no se ubicó instrumento de desvío/balance para **Chile**,
**Argentina**, **Colombia** ni **México**; `CCEE MCP` ⇒ **total=0**; y no se halló **regulación
específica de IA en energía** para ningún país de LATAM en esta ventana. **Se buscó y está
vacío, que es información y no silencio.**
#### 🆕 Pase 30 (2026-12-04) — LATAM · el certificado horario: **la región donde el doble conteo es INTER-REGISTRO, y eso es un encargo que no existe en las otras tres**

**El hallazgo de la región, y es técnico, no político.** En **Chile**, el I-REC opera como **mercado
voluntario sin regulación específica que limite su emisión**, pero existe una regla de exclusividad
documentada: **desde la fase de prospección se informa a las empresas de que deben ELEGIR entre la
certificación I-REC(E) y el sistema nacional RENOVA para la misma generación** — precisamente para
que el mismo atributo no se registre en los dos sitios. *(Fuente: ITSF Country Assessment Report
Chile, versión 2.0, 2026 — es una evaluación de país del propio estándar de trazabilidad, no un
resumen de proveedor.)*

**Por qué esto importa más de lo que parece: es el único sitio del plano donde el riesgo de doble
conteo es ENTRE DOS REGISTROS DISTINTOS, no dentro de uno.** Toda la ingeniería del plano —incluida
la del agente permisivo, que deduplica por `facility_id`+`period`+`certificate_serial`— busca
duplicados **dentro de un export de registro**. La exclusividad chilena exige **una comprobación
cruzada entre dos sistemas que no se hablan**, y ningún sistema la hace de oficio. **Es el encargo
LATAM más limpio y defendible de este pase** (Receta 99, variante LATAM).

**Brasil y Chile: precios y una discontinuidad de referencia.** Precios indicativos de I-REC
publicados por una plataforma del sector: **Brasil ~0,09-0,11 USD/MWh (vintage 2025) y 0,13-0,17
(2026)**; **Chile ~0,40-0,50 (2025) y 0,45-0,51 (2026)** — es decir, **el certificado chileno cuesta
del orden de 3-4× el brasileño**. ⚠️ **Cifras de proveedor: indicativas.** Y un cambio de
infraestructura de precios que sí es nítido: **S&P Global Platts discontinuó sus evaluaciones de
I-REC de biomasa para Brasil, Chile y Vietnam con efecto 22-ene-2026**, por **baja emisión combinada
con baja liquidez** en esa tecnología. **Cualquier serie de precio de I-REC de biomasa en esos tres
países se corta en esa fecha.**

**El vector de demanda regulatoria de la región es contable, no energético.** Se reporta que en
Chile los requisitos de **NCG 519** e **IFRS S1/S2** aplican **desde el ejercicio fiscal 2026**, lo
que empujaría demanda de certificados auditables. ⚠️ **Es un resumen de proveedor: verificar contra
los documentos de la CMF.** En paralelo, el marco de IA de la región sigue abierto: el proyecto
brasileño **PL 2.338/2023** sigue pendiente (un rastreador lo aplaza a **2027**), y el proyecto
chileno avanzó en el legislativo con **plazo de enmiendas el 4 de diciembre**. **Ninguno de los dos
regula certificados energéticos**: se anotan porque fijan el entorno de gobernanza del dato.

**Contexto energético que condiciona el plano:** el operador brasileño **ONS** proyecta que **hacia
2029 hasta el 96 % del *curtailment* vendrá de desequilibrio estructural entre oferta y demanda**.
Eso es material para este plano y no se suele conectar: **la energía recortada es generación
renovable que no llega a emitir certificado**, de modo que el *curtailment* estructural es
simultáneamente una pérdida de ingreso de certificado y un argumento a favor de la granularidad
horaria (que es la que hace visible **cuándo** sobra). Brasil tiene además dos medidas fiscales
pendientes ligadas a *data centers* (**REDATA** y reglas de zona de procesamiento de exportación);
**México** concentra en **Querétaro el 65 % de su capacidad instalada de *data center***; **Costa
Rica** es descrita como fortaleza regional por su marco legal renovable; y **Argentina** ofrece
incentivos a *data centers* **sin exigir reserva de capacidad de cómputo local ni divulgación de uso
de energía y agua**.

**Suministro abierto de la región: CERO repositorios on-plane.** Medido en este pase: **no existe
ningún repositorio permisivo de origen latinoamericano para emisión, registro o conciliación de
certificados de atributo energético.** Es un cero medido, no un silencio: ninguna de las consultas
limpias del plano —`"granular certificate"` (52), `"energy attribute certificate"` (58),
`"guarantee of origin"` (116)— devolvió un repo de propietario u organización latinoamericana. **Es
la tercera industria consecutiva en que LATAM aporta la regla de negocio y no el código.**

⚠️ **HUECOS DECLARADOS DE LATAM EN ESTE PLANO, explícitos para que no se lean como cobertura:**
(a) **no se localizó** el estado de certificación de **México, Colombia, Perú, Uruguay, Argentina ni
Centroamérica** en este plano —sólo Chile y Brasil tienen material—; (b) **no se leyó** el texto
primario de **NCG 519** ni la documentación de **RENOVA**; (c) **no se verificó** si **Evident**
(el registro I-REC) publica API o esquema utilizable; (d) **ninguna autoridad energética
latinoamericana publica código ni esquema del plano**, al contrario de lo que hacen Energinet en
EMEA o el ecosistema de datos de red en NA.

**Oportunidad para Globant en LATAM**: la **comprobación de exclusividad inter-registro
I-REC(E)/RENOVA** es un servicio concreto, con regla documentada y sin herramienta abierta que lo
cubra. Y sobre Brasil, el ángulo *curtailment* → certificado no emitido conecta este plano con la
tesis central de la KB y con el pase de desvío (27).


#### 🆕 Pase 31 (2026-12-04) — LATAM · el punto de recarga como punto de venta: **el precio de la recarga pública es LIBRE y el cargador está EXENTO de certificación metrológica — la región sin deber, y el reglamento se está escribiendo ahora**

**La posición brasileña, y es la inversa de la europea.** Dos hechos que definen el plano:

1. **El precio es libre.** La **ANEEL** permite que la recarga pública se cobre a **precio libre**:
   no es una tarifa regulada como la cuenta residencial. **No existe obligación de transparencia
   de precio por kWh equivalente al art. 5 de AFIR.**
2. **El cargador no está certificado.** Los cargadores siguen la norma **ABNT NBR IEC 61851** y
   están **dispensados de certificación obligatoria por el Inmetro hasta nueva orden**, conforme a
   la **Portaria nº 148 de 2022**. **El kWh que se factura al conductor no tiene, hoy, garantía
   metrológica legal.**

**Y el reglamento está EN CONSTRUCCIÓN, con el expediente abierto.** La **Comisión Técnica de
Metrología Legal** del Inmetro sobre *Sistemas de Abastecimento de Veículos Elétricos* se reunió
en **abril de 2026** para debatir el **texto inicial del Reglamento Técnico Metrológico**. La
regulación en construcción busca criterios más detallados de **medición, seguridad y
responsabilidad**, y **la transparencia de tarifas es uno de los puntos que pretende abordar**.
**Esta es la ventana del pase: la región está escribiendo ahora mismo el deber que EMEA ya tiene,
y el software de EMEA es AGPL o inlicenciable.**

**Lo que ANEEL sí movió en las últimas cuatro semanas, con fechas.**

| Fecha | Instrumento | Qué hace |
|---|---|---|
| **2026-12-02** (hace dos días) | Reglas de transición tributaria del sector eléctrico | Alcanzan **los ingresos de las distribuidoras por estaciones de recarga**. Y se declara el malentendido: **no** implica un descuento directo del 30 % en el precio de la recarga |
| **2026-11-09** | Propuesta **Tarifa Hora Certa** | Precios por horario. **Los nuevos eletropostos comerciales en baja tensión quedarían encuadrados de forma OBLIGATORIA**, sin posibilidad de migrar a la Tarifa Plana Temporária. **Aún sin aprobación definitiva** |
| 2026 (cierre 2026-11-09) | **Consulta Pública 033/2026** | Conexión de cargas nuevas, incluidos vehículos eléctricos |

**El número que decide el caso de negocio de Hora Certa**, en simulación de la propia agencia:
coste por kilómetro de un coche medio **R$ 0,11 fuera de punta** frente a **R$ 0,14 en la tarifa
convencional**, y **R$ 0,27 en punta**. **El diferencial punta/fuera de punta es de 2,45×**: a
partir de su aprobación, *cuándo* se carga pesa más que *dónde*, y eso convierte el desplazamiento
de carga en el producto, no en una optimización marginal.

> ⚠️ **Dispersión de dato de parque declarada, no promediada:** una fuente da **29.866** puntos
> públicos y semipúblicos en **agosto de 2026** citando a la **ABVE**; otra da **21.000** en
> **febrero de 2026**. Las fechas difieren, así que puede ser crecimiento y no contradicción,
> pero **no se promedian ni se elige una**.

**El software de la región en este plano: CERO, y es coherente con el deber.** Ninguna de las 14
piezas inventariadas es de origen LATAM. **A diferencia de otros planos de esta KB, aquí el cero
NO es un hueco de madurez: es la consecuencia correcta de que no hay obligación que cumplir.**
Es la **ley de oferta inversa** del pase 24 de automotive **leída al revés y confirmada**: allí la
oferta abierta abundaba donde el deber era débil; aquí **no hay oferta porque no hay deber**, y la
oferta aparecerá cuando el Inmetro publique. **Llegar antes de esa publicación es la ventaja.**

**Huecos declarados de la región:** **México, Chile, Colombia, Argentina y Perú NO se midieron en
este plano.** La leg regional se corrió en portugués sobre Brasil y devolvió material primario
abundante; no se corrió en español sobre los otros cinco mercados. **Se declara como hueco, no se
presenta Brasil como «LATAM».**

**Oportunidad.** **Un expediente metrológico de recarga listo para el reglamento que el Inmetro
está redactando**, construido en el carril permisivo (Rust dual MIT/Apache + parsers MIT) y
**no** sobre Chargy AGPL, porque el encargo brasileño será de producto embarcado en el cargador y
no de software de escritorio verificador. Y, mientras el reglamento no exista, **la pieza vendible
hoy es la de Hora Certa**: desplazamiento de carga contra el diferencial 2,45× medido. Recetas
P103 (variante LATAM) y P104.

#### 🆕 Pase 32 (2026-12-05) — LATAM · el certificado energético del edificio: **DOS mandatos nacionales en vigor con puerta administrativa y multa nombrada, y CERO software — la entrada más barata del plano en el mundo**

**Por primera vez en este plano, LATAM no es el hueco: es la región con los deberes más
limpiamente fechados y con la puerta de cumplimiento más concreta.** Y la oferta es cero.

**🇨🇱 CHILE — el deber más limpio de la región, y la puerta está en el mostrador municipal.**
La **Calificación Energética de Viviendas (CEV)** es **obligatoria desde el 05-10-2025** para
toda construcción nueva, por **Decreto N°5 de 2024 del MINVU**, que aprueba el reglamento del
sistema, al amparo de la **Ley 21.305 de eficiencia energética**. La solicitud de permiso **debe
incluirla**, y **las Direcciones de Obras Municipales sólo pueden aprobar la obra con ella
incorporada**. Escala de **8 niveles, de A+ (más eficiente) a G**. En paralelo entró una
**reglamentación térmica más estricta**, y una fuente añade que el proyecto debe alcanzar **letra
E como mínimo** para obtener permiso y recepción final. ⚠️ **Discrepancia registrada:** un sitio
comercial afirma obligatoriedad **desde 2024**, peor soportado que la fecha de octubre de 2025, y
otra fuente señala una ventana del **6 de octubre al 28 de noviembre** en que la calificación ya
era obligatoria pero regía la norma térmica antigua. **No se resuelve: se registra.**
**Oferta: `calificacion energetica vivienda` = 3 repos, 0 con ≥10 ★.**

**🇧🇷 BRASIL — norma federal de 2025, dos etiquetas, puerta en la prefeitura y multa con cifra.**
La **Resolución CGIEE n° 4, de 26-09-2025** (Ministerio de Minas y Energía) fija índices mínimos
de eficiencia energética de edificaciones, con comprobación mediante evaluación formal del
**PBE Edifica** en **dos etiquetas**: **ENCE Geral de Projeto** y **ENCE Geral de Edifício
Construído**. Según la página del MME, **las prefeituras deben exigir ambas como documentos
obligatorios**, y **las licitaciones de obra y proyecto público también, incluida la vivienda de
interés social**. Fiscalización del **Inmetro**; uso indebido de etiquetas sancionado por la
**Ley 9.933/1999**, con multas de **R$ 100 a R$ 1,5 millones** ⚠️(cifra de texto de
divulgación). ⚠️ **Conflicto registrado y NO resuelto:** varias guías de certificación siguen
describiendo el PBE Edifica como **programa voluntario** a nivel federal — parecen anteriores a
la Resolución 4/2025. ⚠️ Un blog especializado extiende la exigencia a **alvarás de construcción
y habite-se** de edificaciones públicas, comerciales, de servicios y residenciales nuevas, **pero
no se localizó el texto oficial que lo confirme ni los plazos escalonados**. 🟡 **Y hay proceso
abierto: `CONSULTA PÚBLICA n° 6 de 23-02-2026`** — el alcance exacto se está decidiendo ahora.
***!!! Oferta: `etiqueta ENCE edificacao` devuelve CERO REPOSITORIOS — la consulta no devuelve
nada en absoluto. Mandato federal vigente, puerta administrativa, multa nombrada, y cero
software. Es la mejor relación deber/oferta de todo el pase. !!!***

> ⚠️ **TRAMPA DE CENSO QUE ESTA REGIÓN REGALA Y QUE HAY QUE HEREDAR:** **`ENCE` es
> incensurable en un corpus en español.** Devuelve **115** apariciones en esta KB con `grep -i`
> y **CERO** con frontera de palabra: las 115 están dentro de `licencia`, `licence` y
> `evidencia`. **Censar `PBE Edifica` o `etiquetagem energética`, nunca `ENCE`** (T167).

> 🔴 **HUECOS DECLARADOS DE LA REGIÓN, Y SON LA MAYORÍA DE ELLA.** **México, Colombia,
> Argentina, Perú, Uruguay, Paraguay, Ecuador, Bolivia, Venezuela, Centroamérica y el Caribe
> NO SE MIDIERON EN ESTE PLANO.** La leg regional se corrió sobre **Chile en español** y
> **Brasil en portugués**, y las dos devolvieron material fechado y abundante; **no se corrió
> sobre los demás mercados. Se declara como hueco y no se presenta Chile+Brasil como «LATAM».**

**Oportunidad, y es la tesis regional de este pase.** **El acto de medición ya está pagado por un
mandato existente y el resultado se archiva en papel.** Chile califica cada vivienda nueva en la
DOM; Brasil exige dos etiquetas en la prefeitura y en cada licitación pública. **Lo que falta no
es la norma, ni la medición, ni el inspector: falta la SERIE y un endpoint.** Recetas **107**
(expediente CEV para la puerta de la DOM, con iteración de diseño contra el umbral E) y **108**
(emisor de las dos ENCE con conciliación proyecto↔obra construida, que es exactamente donde el
Inmetro va a fiscalizar). El stack se importa del lado norteamericano —HPXML + EnergyPlus +
`OpenStudio-HPXML-Calibration`— y **lo que se construye y se vende es el trámite.**
==> **Séptima vez que esta flota encuentra a LATAM por delante de su propio relato.** Y aquí con
una ventaja que las otras regiones no tienen: **en Brasil la consulta pública está abierta, así
que el alcance todavía se puede informar.**


#### 🆕 Pase 33 (2026-12-05) — LATAM · el ahorro como acto certificado: **Chile tiene el deber, la lista nominal, el plazo y el fiscalizador — y el instrumento NO es un certificado, lo que cambia el producto**

**Chile, medido.** Ley **21.305** de eficiencia energética, con dos niveles de sujeto: los
**grandes consumidores**, que reportan consumo e intensidad energética, y los **CCGE**
(*Consumidores con Capacidad de Gestión de Energía*, consumo final > **50 Tcal** en el año
anterior), que además deben **implementar y mantener un Sistema de Gestión de Energía (SGE)**.
La lista del proceso 2026 es la **Resolución Exenta N.º 53, publicada el 2026-08-07**. Fiscaliza y
sanciona la **Superintendencia de Electricidad y Combustibles (SEC)**.
⚠️ **Secundario y NO confirmado** (guías comerciales, no texto oficial): plazo de **12 meses**
desde la inclusión en la lista para implantar el SGE; cobertura mínima del **80 %** del consumo;
reporte dentro de los primeros **90 días hábiles** del año por el sistema del Balance Nacional de
Energía; periodo reportado 2026 = **2024-11-01 a 2025-10-31**. ⚠️ **La cifra de 522 empresas
añadidas en 2026 proviene de un informe de mercado y NO pudo verificarse en fuente oficial: no se
usa como dato.**

🔵 **La diferencia estructural que decide el producto, y conviene no copiar la plantilla europea:**
el instrumento chileno **no es un título negociable**, es una **obligación de capacidad** (tener
un sistema de gestión) más un **reporte**. No hay certificado, no hay registro de títulos y no hay
precio. ==> **En Chile no se vende un libro mayor de obligación: se vende el SGE convertido en
serie temporal (Receta 115). El mismo motor, otro envoltorio.**

**El resto de la región, y aquí no hay adorno.** 🔴 **HUECO DECLARADO Y ES LA MAYOR PARTE DE
LATAM: México, Brasil, Colombia, Argentina, Perú, Uruguay, Paraguay, Ecuador, Bolivia, Venezuela,
Centroamérica y el Caribe NO FUERON MEDIDOS en este plano.** Lo único que la pasada regional
alcanzó, y es contexto del sector y no del plano: **Ley 15.042/2024** de Brasil crea la obligación
de inventario anual de GEI para quien emita **> 10.000 t CO₂e/año**; el *curtailment* brasileño
alcanzó el **20,6 %** de la generación eólica y solar en 2025; Chile integra previsión renovable
con IA; **Ley 21.719** de protección de datos chilena entra en vigor el **2026-12-01**; y las
cifras de mix renovable brasileño discrepan entre fuentes (**89 %** según el Ministerio de Minas y
Energía citado por CNBC frente a **85 %** en otro medio). **Chile solo NO es «LATAM» y no se
presenta como tal.**

🟢 **Oportunidad regional.** La misma que el pase 32 encontró en el plano del certificado del
edificio, y por octava vez en esta flota: **el acto caro ya está pagado por un mandato vigente y
el resultado se archiva.** Chile obliga a **medir y gestionar**; nadie convierte esa obligación en
una serie con línea base y método publicado. La entrada cuesta un adaptador y dos motores que ya
son permisivos.

#### 🆕 Pase 34 (2026-12-06) — LATAM · la certificación de sostenibilidad del combustible: **Brasil tiene el esquema más completo de la región y su cómputo es una planilla; en el resto de la región el deber es una RECOMENDACIÓN o llega impuesto desde EMEA**

**Brasil, el esquema completo y la aritmética publicada.** `RenovaCalc` calcula la intensidad de
carbono del biocombustible y determina la **Nota de Eficiência Energético-Ambiental (NEEA)** de las
unidades productoras e importadoras que participan en RenovaBio, y la NEEA fija el factor de emisión
del CBIO:
**`Fator de Emissão de CBIO = NEEA × % Vol. Elegível × Massa Específica × PCI`**. La **meta nacional
de 2026 es de 48,09 millones de CBIOs**, repartida entre distribuidores, con descuentos por contratos
de largo plazo y arrastre de saldos de 2025; el cumplimiento de las metas individuales de 2026 vence
el **31 de diciembre de 2026**. La ANP abrió participación social sobre las **nuevas versiones de la
RenovaCalc** (`PS/RenovaCalc/01/RENOVABIO/2026`, abierta el **17-08-2026**, plazo prorrogado del
16-09 al **16-10-2026**).

🔴 **Y aquí está el hallazgo de la región, que es un defecto de concesión del propio Estado:**
`coteaibict/renovacalc` —README propio: *«Projeto em parceria com Embrapa, CTBE, MME e ANP»*— es el
RenovaCalc **implementado en código**: Java + Angular, **39.817 KB**, artefactos
`anp-renovacalc-service-1.0.0.war` y `anp-renovacalc-client`. **Creado 2018-04-18, último push
2018-05-22: treinta y cuatro días de vida y ocho años parado, y sin fichero de licencia** —ausencia
comprobada **10/10 variantes** sobre la rama `master` que `ls-remote` devuelve—. **El instrumento
vivo del mercado brasileño de combustibles es, por tanto, una planilla de cálculo, mientras su
implementación en código está pública, sin conceder nada y abandonada** (`T185`).

🟢 **Lo único permisivo del plano en toda la región, y es de una persona:** `alvarocoutinho` (12
repos, 6 MIT) publicó cuatro paquetes de replicación **MIT** sobre RenovaBio —`renovabio-dissertacao`,
`renovabio-art1-spatial` (*Territorial Signatures of a Bimetric Certification Policy*),
`renovabio-art2-causal` (*Intensity Gains, Scale Effects*) y `renovabio-art3-governanca`—, los cuatro
de **1.082 B / sha256 `3f321969bf16`**, los cuatro **0 ★**, empujados en cuatro días consecutivos de
julio de 2026. **Evalúan si la política de certificación funciona; no operan la certificación.** Es
la capa de *policy analytics* del plano y no tiene competencia abierta.

🔴 **El resto de la región: el deber NO es doméstico, y se escribe para que no se lea como
cobertura.** En **Colombia**, la mezcla obligatoria se rige por la **Resolución 40447 de 2022** y la
acreditación **RSB o ISCC** aparece como **recomendación de OLADE a los productores**, no como
exigencia legal. En **Argentina**, la mezcla se rige por la **Ley 27.640 de 2021** y **las fuentes se
contradicen** sobre si existe una norma cuyo objetivo sea la reducción de emisiones: no se promedia y
no se concluye. En **Chile**, la **Ley 21.499** se refiere sobre todo a **biomasa sólida** (leña,
pellet, chip) y la certificación de los **Centros de Procesamiento de Biomasa** pasa de voluntaria a
obligatoria con la ley —fuente de varios años, **no verificada contra el texto vigente**—; y el plazo
de 2026 que aparece asociado a Chile es el de un **reglamento europeo** que afecta a sus
**exportadores** de SAF, no una obligación chilena.

🟢 **Oportunidad regional.** Una sola, y es Brasil: la **reimplementación auditada del cómputo
RenovaCalc desde la planilla y la documentación de la consulta pública**, con prueba de equivalencia
planilla↔código caso por caso e informe de divergencias (**Receta 119**), más la capa de *policy
analytics* tomada de los cuatro paquetes MIT. 🔵 **Y el patrón regional invertido respecto de los
pases 32 y 33: allí LATAM tenía el deber y nadie lo instrumentaba; aquí sólo UN país de la región
tiene el deber, y los demás reciben la exigencia como condición de EXPORTACIÓN impuesta desde EMEA.
Una venta de cumplimiento en Colombia o Argentina hoy es una venta de acceso a mercado europeo, no
de cumplimiento local, y conviene decirlo en esos términos.**

#### 🆕 Pase 35 (2026-12-07) — LATAM · la etiqueta energética del producto: **la región que puso el QR a apuntar al REGISTRO DEL ESTADO con verificación en tiempo real, y la primera en regular el ESCAPARATE DE E-COMMERCE**

**Brasil · la arquitectura es la más parecida a EPREL de todo el hemisferio, y llegó en 2026.**
- La **ENCE** (*Etiqueta Nacional de Conservação de Energia*, Inmetro/PBE) es **obligatoria**; el
  **Selo Procel es VOLUNTARIO** — un respaldo adicional que exige criterios extra y la participación
  del fabricante. **Un producto puede ser clase A y no llevar el sello.** ⇒ **La misma pareja
  obligatorio/voluntario que EE. UU. (EnergyGuide/ENERGY STAR), y conviene no confundirlas al
  escopar.**
- **Portaria Inmetro n.º 231/2026**, con efecto **2026-05-05**, sobre **lámparas y luminarias LED**:
  la ENCE debe llevar un **código QR funcional que enlaza al registro de producto del Inmetro para
  comprobar el estado en tiempo real**. Plazos: **fabricantes e importadores hasta 2027-11-05**,
  **minoristas hasta 2030-05-05**.
  🔴 **Esto es el mecanismo de acceso de EPREL replicado en LATAM**: etiqueta → QR → registro
  estatal consultable. Es la segunda región del mundo que lo exige.
- **Consulta Pública n.º 6 del 2026-02-23**: borrador de portaria sobre **fiscalización del Inmetro
  en el comercio electrónico**, que exigiría que los anuncios de productos con certificación
  obligatoria **muestren la imagen de la ENCE o del sello Inmetro y el número de registro**.
  ⚠️ **Es un borrador en consulta; su estado final no está confirmado** (`1079-G7`). ★★ **Si se
  adopta, Brasil será la primera jurisdicción medida por esta KB que pone el deber de etiqueta
  SOBRE EL ESCAPARATE y no sobre el producto** — y eso convierte el problema en un problema de
  catálogo de *marketplace*, que es software.
- **Portaria 112/2026**: etiqueta de eficiencia en portugués **obligatoria desde 2026-12-01** para
  equipos de limpieza de módulos fotovoltaicos.
- Para **aire acondicionado** se reporta etiqueta nueva con **QR y tipo de refrigerante** y un
  **Selo Procel Ouro** para los más eficientes; y una **nueva etiqueta nacional desde 2026-01-01**,
  más estricta y alineada con normas internacionales. ⚠️ Fuentes de retail y blogs técnicos; la
  fecha de cumplimiento de electrodomésticos del **2026-07-31** que cita una guía **no se pudo
  verificar contra fuente oficial** y se marca como no confirmada.
- 🟢 **Y el PBE Veicular demuestra que el Estado brasileño SÍ publica el registro como tabla**: la
  tabla 2026 llegó a **959 modelos y versiones de 43 marcas** en su actualización de agosto de 2026,
  con consumo, CO₂, autonomía eléctrica y clase, y una mejora media de consumo del **2,27 %** frente
  a 2025. **Es el mismo organismo y el mismo programa que la ENCE de electrodomésticos.**

**México · el instrumento se mueve por NOM y el etiquetado va dentro de la norma de eficiencia.**
- **NOM-035-ENER-2025** (aires acondicionados unitarios): publicada en el **DOF el 2025-08-20**,
  **en vigor desde el 2026-02-16**, fija eficiencia mínima (**REEI**) **y requisitos de etiquetado**.
- **NOM-016-ENER-2025** (motores de inducción trifásicos de CA, jaula de ardilla), también en vigor
  **febrero de 2026**, sustituye a la versión de 2016.
- **NOM-015-ENER-2018** sigue rigiendo refrigeradores y congeladores domésticos.
- **2026-06-23**: avisos de **consulta pública** en el DOF de dos proyectos de NOM de eficiencia
  energética y seguridad, con comentarios **hasta el 2026-08-22**. ⚠️ **No se pudo determinar qué
  productos cubren** (`1079-G8`). ⚠️ Un `PROY-NOM-013-ENER-2026` aparece en una fuente con contenido
  internamente inconsistente: **se descarta, no se cita.**
- 🔴 **México no tiene registro público de modelos consultable por máquina** equivalente a EPREL o al
  registro del Inmetro. El deber existe, el canal no.

**El cero de oferta y su forma.** `etiquetado energetico` → **0 repositorios**. `procel` → 131, y es
**ruido casi entero**: `procel`/`Procel` es un token corto que colisiona con nombres propios y
proyectos sin relación. El único repositorio del plano con autor LATAM es
`guilhermenunesfhp/teste_eprel` (**Apache-2.0**, 11.357 B `c71d239df917`) — **y consume el registro
EUROPEO, no el brasileño.** ⇒ **Un desarrollador brasileño encontró antes la API de la Comisión que
el registro de su propio Estado**, que es exactamente el diagnóstico de `T138` sobre el mecanismo de
acceso: el Inmetro publica un QR para que **un humano** compruebe el estado, no un *endpoint* para
que lo compruebe una máquina.

**Oportunidad LATAM:** el **verificador de QR de ENCE contra el registro del Inmetro** (`Receta 126`)
y, si la Consulta Pública n.º 6 se adopta, la **capa de cumplimiento de escaparate para
*marketplaces*** — un problema que en Brasil tendrá obligados contados por millones de anuncios y
**cero software abierto hoy**.


#### 🆕 Pase 36 (2026-12-07) — LATAM · el acceso al dato de consumo: **Brasil acaba de construir un *open banking* de la energía, la norma tiene 33 DÍAS y su oferta abierta es CERO — es la ventana mejor fechada de esta KB**

★★★ **El hallazgo de la región y probablemente del pase: la ANEEL instituyó el *Open Energy* por
Resolución Normativa **REN 1.175/2026**, publicada en el **Diário Oficial da União el
2026-11-04** — hace **33 días**.** Es un régimen de portabilidad de datos de consumo con
consentimiento, calcado en estructura al *Open Finance* brasileño.

**El calendario, contado desde la publicación (2026-11-04):**

| Plazo | Vence (aprox.) | Qué debe existir |
|---|---|---|
| **180 días** | **2027-05-03** | reglas de marca y comunicación |
| **12 meses** | **2027-11-04** | 🟢 **acceso del titular a sus PROPIOS datos por interfaz estandarizada**; página de la CCEE sobre Open Energy; plataforma de la CCEE con comparativo de productos y precios de los comercializadores (ésta **con aprobación previa de la ANEEL**) |
| **24 meses** | **2028-11-04** | 🟢 **compartición entre instituciones por APIs estandarizadas, SIEMPRE con consentimiento previo** |

**Lo que la norma establece, verificado contra varias fuentes secundarias concordantes:**
- Alcance del dato: **consumo, facturación y medición**.
- **Uso gratuito**, y sujeto a la **LGPD**.
- Los agentes receptores quedan obligados a **sigilo** y **no pueden retransmitir** los datos a
  terceros.
- El consumidor autoriza **por plazo determinado** y **puede revocar** después.
- Los contratos de compartición ya autorizados **se respetan hasta el fin de su plazo**.

⚠️ **Un punto NO verificado y es importante si se diseña el ciclo de consentimiento:** una fuente
afirma que **al terminar el plazo la compartición cesa por sí sola y continuar exige un
consentimiento NUEVO** (caducidad por omisión, no revocación activa). **No se pudo confirmar contra
el texto de la ANEEL.** Hueco declarado — pero si se confirma, es la diferencia entre un diseño con
renovación explícita y uno sin ella.

**Y hay una segunda pieza en marcha:** **Consulta Pública nº 1/2026** de la ANEEL sobre medidores
inteligentes, que propone obligar a las distribuidoras a publicar datos de **consumo, inyección y
calidad del suministro** en plataforma digital con plazo inicial de **hasta 24 horas** desde la
recolección. La **segunda fase cerró el 2026-08-14** y la decisión estaba prevista para el segundo
semestre de 2026. ⚠️ **No se localizó la decisión final** — hueco declarado, y es una comprobación
barata en `gov.br/aneel`.

🔴 **La oferta abierta, medida: `open energy aneel in:name,description` → 2 repositorios.** Y el censo
de `ANEEL` (691 repos) es **engañoso y hay que decirlo**: atribuido por estrellas, **es un censo de
TARIFAS, no de acceso a datos** — `vodikus/ha_tarifas_energia_brasil` (36 ★, `NOASSERTION`),
`clyra/tarifa-energia-br` (12 ★, sin licencia), `manbomb/valor-medio-kwh-aneel` (7 ★, sin licencia),
`mpfarias/tarifas-energia-api` (6 ★, sin licencia). **Lo que existe consume el dato PÚBLICO de
tarifas; nada toca el dato PRIVADO de consumo** — porque el deber aún no vence.

⇒ ★★★ **ES LA VENTANA MEJOR FECHADA QUE ESTA KB HA REGISTRADO: ~11 meses hasta el deber de
autoacceso (2027-11-04) y ~23 hasta el de compartición por API (2028-11-04), con CERO oferta abierta
hoy y un modelo de referencia ya conocido (el Open Finance brasileño, cuyos patrones de
consentimiento, directorio de participantes y certificación son públicos y reutilizables).**
A diferencia de casi todos los planos de esta KB, aquí **no se llega tarde**. Ver `Receta 129`.

🔵 Contexto: OLADE reporta que **67 % de las organizaciones del sector aumentará su presupuesto de IA
en los próximos dos años** y señala brechas en redes, regulación, talento y conectividad. Brasil no
tiene aún una ley general de IA en vigor; el eje práctico es la interacción con la **LGPD** — que es
exactamente el eje de este plano. ⚠️ Cifras de OLADE y prensa sectorial: secundarias.
#### 🆕 Pase 37 (2026-12-08) — LATAM · el deber declarativo del centro de datos: **el deber no se impone, se COMPRA — en Brasil es una condición de elegibilidad a un régimen fiscal, y eso cambia el interlocutor**

**El instrumento:** la **Lei 15.504/2026**, **sancionada el 2026-09-15** — el régimen especial de
tributación para servicios de centro de datos (**Redata**). **No manda medir a nadie.** Condiciona
la **habilitación al beneficio fiscal** a cumplir **criterios e indicadores de sostenibilidad
definidos en reglamento**, y obliga a **publicar informes periódicos de sostenibilidad en un sitio
accesible**.

⇒ ***!!! **TERCERA PREGUNTA DEL REPERTORIO DE LA FLOTA. `automotive-32` añadió «¿QUIÉN DEBE
COMPRAR?» al encontrar un pliego público que obligaba donde el regulador no. BRASIL AÑADE «¿QUIÉN
QUIERE EL INCENTIVO?» — Y ES EL INTERLOCUTOR MÁS FÁCIL DE LOS TRES: NO HAY QUE CONVENCERLO DE QUE EL
DEBER EXISTE, PORQUE ES ÉL QUIEN PIDE ENTRAR. La prueba de aceptación es DOCUMENTAL (un expediente de
habilitación), no una inspección, y el ciclo de venta es el más corto de los cuatro regímenes de este
plano.*** !!!***

🥇 **La ventana, y está fechada:** la ley **remite a reglamento** las fuentes elegibles y los
umbrales. **Quien tenga el expediente PARAMETRIZADO el día en que salga el reglamento gana el
mercado; quien lo tenga cableado a una constante tendrá que rehacerlo.** La `Receta 137` está
construida exactamente sobre esa asimetría.

🔴 **EL NÚMERO QUE NO HAY QUE VENDER:** la **MP 1.318/2025**, que precedió a la ley, llevaba
**`PUE ≤ 1,2`** y **`WUE ≤ 0,05 L/kWh`** (y 100 % de energía de fuentes limpias o renovables).
**NO se confirmó que esos umbrales sobrevivieran al texto sancionado**, que remite a reglamento para
el suministro renovable. **Una fuente secundaria afirma que en Brasil todavía no hay meta legal de
`PUE` pero que la exigencia de indicadores ya empezó con la Lei 15.504/2026.** ⇒ **parametrizar,
nunca constantes.**

🟢 **Deuda de lengua vernácula: PAGADA otra vez, y otra vez produjo el hallazgo.** La consulta en
portugués es la que encontró la **Lei 15.504/2026**, el `Redata` y la `MP 1.318/2025` — **ninguna de
las tres apareció en las consultas en inglés.** Sexto pase consecutivo en que el portugués paga, y
**sexta confirmación de que la deuda en español-de-México, japonés y coreano cuesta hallazgos
concretos.**

⚠️ **LATAM fuera de Brasil, SIN MEDIR en este plano:** México, Chile, Colombia y Argentina no se
consultaron sobre deber declarativo de centro de datos, pese a ser los mercados donde el contexto
regional (OLADE, Atlas, ODATA) sitúa la ola de inversión. Hueco declarado.

#### 🆕 Pase 38 (2026-12-08) — LATAM · el *ride-through* de la gran carga: **el deber de conducta NO existe aquí, y lo que sí existe está CUANTIFICADO y se paga hoy — 38 GW de solicitudes de acceso contra 205 centros en operación**

Fuente **secundaria** y fechada; los dominios oficiales brasileños **no se pudieron leer** (huecos).

| Hecho | Cifra / fecha | Fuente citada |
|---|---|---|
| **Ley 15.504 (REDATA)** — régimen fiscal especial para centros de datos, condicionado a capacidad nacional, energía limpia, eficiencia de agua y I+D | promulgada **2026-09-15** | Brasil |
| Centros de datos **en operación** | **205** (junio de 2026) | Ministerio de Minas y Energía |
| Solicitudes de **parecer de acceso** a red | **38 GW** | MME |
| Estudios federales de conexión | de **19,8 a 26,2 GW** en poco más de dos meses | Brasil |
| **ANEEL autoriza el acceso directo** a la red de transmisión de alta tensión | septiembre de 2026; **1,8 GW** previstos a **2033** | ANEEL |
| Participación de Brasil en la inversión regional | **>40 %** (Ascenty, ODATA, más Oracle, Amazon, Meta) | — |
| Mercado de *colocation* de la región | **3.700 M USD** (Ascenty, Equinix, Odata a la cabeza) | — |
| **Ceará:** fiscales federales demandan parar un centro hasta consulta al pueblo **Anacé** y estudio de impacto ambiental | 2026 | Brasil |
| **Chile:** la Comisión Nacional de Energía advierte que la infraestructura **no sigue el ritmo** de la demanda | 2026 | CNE |
| **Chile:** Google abandona el diseño original de Cerrillos tras objeciones vecinales y fallo de tribunal ambiental | 2026 | — |
| **México:** proceso de interconexión **opaco en coste y plazo**; retrasos en Querétaro | 2026 | — |

⇒ ***!!! **LA INVERSIÓN DEL PASE, Y VA EN SENTIDO CONTRARIO AL DE education-p1076: AQUÍ LATAM NO VA
DELANTE, VA DETRÁS EN EL DEBER Y DELANTE EN EL PROBLEMA. No hay obligación de conducta que vender,
y hay 38 GW de cola de acceso que sí se paga. El encargo LATAM de este plano no es cumplimiento: es
el EXPEDIENTE DE ACCESO (`Receta 141`), con la caracterización dinámica incluida como ANEXO
VOLUNTARIO — porque Brasil no la pide hoy y Norteamérica la pedirá, de modo que anticiparla
diferencia la oferta a coste regulatorio cero.*** !!!***

🔴 **Y la lección de Ceará, que es la que rompe cronogramas:** el bloqueo no fue eléctrico ni
fiscal, fue **consulta indígena y estudio ambiental**. **En LATAM el camino crítico de un centro de
datos puede no pasar por la red.** Chile lo confirma por otra vía: **energía limpia de sobra y una
red que no la lleva donde hace falta**, más litigio ambiental con capacidad de parar un diseño
entero. **El entregable chileno empieza por el permiso; el brasileño, por el parecer de acceso.**

⛔ **NO CITABLE:** **Chile 624 MW contra 166 MW** operativos (metodologías distintas, **no
promediar**), los **>10 GW** de capacidad lista para red en la región (fuente promocional), y el
proyecto chileno de **500 MW con conexión objetivo en 2030** (fuente única). ⚠️ **Argentina,
Colombia y Perú NO se midieron en este plano.**

### Actualización del pase 39 (2026-12-08) — LATAM · la metrología legal del contador: **Brasil es la ÚNICA de las cuatro regiones que YA EJECUTÓ su reforma, y la ejecutó en la dirección CONTRARIA a la India: quitó al Estado de la verificación inicial**

**El instrumento.** La **Portaria INMETRO nº 657/2025** establece que, **desde el 1 de enero de
2026**, la **verificación inicial** de instrumentos de medida —los contadores de energía eléctrica
entre ellos— se sustituye por una **Declaración de Conformidad** emitida por **el propio solicitante
de la aprobación de modelo**, bajo supervisión del Inmetro. Una fuente técnica precisa que incide
sobre instrumentos **nuevos fabricados o importados** a partir de esa fecha. El reglamento técnico
metrológico de contadores sigue siendo la **Portaria INMETRO nº 221/2022**; el acto pre-mercado es la
**Aprovação de Modelo** de la **Dimel/Inmetro**.
⇒ ***!!! **BRASIL MOVIÓ EL DEBER DEL ESTADO AL FABRICANTE EL MISMO AÑO EN QUE LA INDIA METIÓ AL
ESTADO EN LA REVERIFICACIÓN PERIÓDICA Y EN EL SOFTWARE. MISMO INSTRUMENTO, MISMO AÑO, REFORMAS DE
SIGNO CONTRARIO: UN FABRICANTE QUE VENDA EN LOS DOS MERCADOS NECESITA DOS EXPEDIENTES QUE SE
CONTRADICEN EN QUIÉN FIRMA.*** !!! → `Receta 145`.

🔴🔴 **EL AVISO QUE VA ANTES QUE EL TITULAR.** Una **única** fuente secundaria afirma que en **mayo
de 2026 la Portaria 657 estaba SUSPENDIDA**, esperando nueva deliberación del Inmetro y **sin fecha
de reimplantación**. **No lo pude confirmar en acto oficial** (`inmetro.gov.br` dio HTTP 000, y
`WebFetch` falla igual que `curl`). ⇒ **NO afirmar ante un cliente brasileño que la 657 está
plenamente operativa sin comprobarlo en el DOU.** Lo que sí está en más de una fuente: **la portaria
existe y su fecha de vigencia declarada era 2026-01-01.**
⚠️ **También de fuente única:** que los modelos sometidos a examen hasta **2026-09-30** tendrían un
conjunto reducido de ensayos, debiendo cumplir el RTM íntegro hasta **2028-12-31**. **Sin confirmar.**

📌 **TERCERA falsificación consecutiva de la flota de «LATAM va detrás».** education-p1076 midió
Brasil **18 meses por delante** de Europa en atestación de credenciales; automotive-p1078 lo midió
arrancando **dos años antes que China** en frenado automático de emergencia; **aquí Brasil es el
único de los cuatro que ya tiene su reforma vigente**, mientras North America redacta para finales de
2027 y la India espera 180 días. **Dejar de cotizar LATAM como seguidor: en los tres planos llegó
antes.**

🔴 **Oferta abierta de la región en este plano: CERO MEDIDO.** `INMETRO` → **0** apariciones en esta
KB antes de este pase, y no localicé ningún repositorio de aprobación de modelo, declaración de
conformidad o gestión de parque metrológico brasileño. **Es el patrón que esta KB ya midió en el pase
23: marco legal completo, parque enorme y cero software propio.**

**Contexto de política de IA de la región.** Regulación fragmentada: **Perú** tiene la primera ley de
IA promulgada de la región (Ley **31814** y su reglamento); **Brasil** sigue con su proyecto en
comisión especial de la Cámara, pendiente del dictamen del relator; **Chile** tiene proyecto basado
en riesgo en desarrollo; sobre **México** las fuentes **se contradicen**. Un estudio de 2026 de la
Universidad de los Andes identificó **716 instrumentos** regulatorios y propuestas de IA en **23
países y territorios**. En energía, un informe de **CAF** señala que la IA reconfigura los sistemas
eléctricos a la vez que crea demanda nueva vía centros de datos, con incentivos fiscales y permisos
acelerados para atraer operadores (caso del hub de **Querétaro**, México), y cita **Chile** en
planificación de red. ⚠️ **Secundarias.** 🔴 **Argentina, Colombia y Perú no se midieron en el plano
metrológico**: LATAM de este pase es **Brasil**. **Hueco, no ausencia.**

#### 🆕 Pase 40 (2026-12-08) — LATAM · el pasaporte digital de la batería: **Brasil va TERCERO de cinco en este plano y su deber de DATO es todavía un proyecto de ley — pero la espina de trazabilidad que el proyecto va a pedir YA EXISTE en el manifiesto de residuos**

**Lo vigente en Brasil (atribuido; `in.gov.br` y `gov.br` no se alcanzaron):** la **PNRS, Ley
12.305/2010**, que incluye pilas y baterías entre los productos con **logística reversa
obligatoria**, y la **Resolución CONAMA 401/2008** sobre límites de metales y flujo de devolución. La
**Portaria GM/MMA nº 1.560/2026** **mantuvo durante 2026 las metas de logística reversa de
electroelectrónicos ya previstas para 2025** — es decir, **no hubo ronda nueva de metas**. El
transporte de residuos de litio exige **MTR** (manifiesto de transporte de residuos) con trazabilidad
documental.

**Lo que NO está vigente:** el **PL 2.132/2025**, que crearía una **Política Nacional de Circularidad
de las Baterías** de vehículos eléctricos con **trazabilidad, logística reversa y REP**. **Aprobado
en el Senado, en tramitación en la Cámara.** Sus detalles dependerían de reglamentación posterior.
⚠️⚠️ **NO CITABLE: el `Decreto 11.413/2023`**, que una fuente del sector da como el que extendió la
logística reversa a **baterías de tracción** de eléctricos e híbridos, **no lo pude confirmar en
fuente oficial.** **Censo: `"PL 2.132"` → 1 repositorio.**

⇒ 🥇 **El encargo que sí se puede vender hoy, sin especular con la ley:** el obligado **ya emite
MTR**. **Construir la espina de identidad de batería sobre el MTR existente** —serie de pack y de
módulo, custodia, destino— de modo que, cuando el PL se regule, **el registro ya exista y sólo haya
que exportarlo**. El entregable es un **libro de custodia por número de serie**, no una plataforma.
**`Receta 153`.**

🟢 **Y una corrección de narrativa, con el número delante.** En **este** plano Brasil va **tercero de
cinco**: detrás de EMEA (deber vigente con fecha) y de India (portal estatal operando), y delante de
China (deber de seguridad, sin dato) y de North America (sin portador). **Lo escribo porque es lo que
mide este plano** — pero **la flota ha falsificado el titular «LATAM va detrás» tres veces en tres
días**: education-p1076 (Brasil 18 meses por delante de Europa), automotive-p35 (Brasil arranca dos
años antes que China y tres antes que EE. UU.) y el **pase 39 de esta propia KB** (Brasil es la única
de las cuatro regiones que **ya ejecutó** su reforma metrológica). 📌 **La regla operativa: mide el
plano antes de ordenar las regiones, y no heredes el orden de un plano al siguiente.**

🔴 **Chile, Argentina, Colombia, Perú y México NO se midieron en este plano.** Busqué la **Ley REP
chilena** aplicada a baterías y **no obtuve nada relevante**: el canal devolvió sólo material
brasileño. **LATAM de este pase es Brasil, y el resto es hueco declarado, no ausencia probada.**

**Contexto de mercado de la región que toca a este plano** (secundario): la expansión de centros de
datos sostiene la adopción de IA —**~2.340 MW** instalados a principios de 2026 con crecimiento anual
del **15-20 %** según un informe citado a Moody's—, el cuello de botella es **la capacidad de
suministro eléctrico y la red, no la demanda**, y las barreras que la prensa sectorial nombra son
**regulación, permisos, estructuras de financiación y riesgo de ejecución**. **Eletrobras** usa
sistemas de **C3.ai** para monitorizar y responder a fallos de red en tiempo real; Chile usa IA para
despacho y previsión de irradiancia. ⚠️ **Todo secundario.**

#### 🛡️ Pase 41 (2026-12-08) — LATAM · el deber sobre la capa agéntica: **aquí LATAM SÍ va última, y conviene decirlo después de que la flota falsificara «LATAM va detrás» DOS VECES EN DOS DÍAS**

🥇🥇 **EL HALLAZGO REGIONAL, Y ES UNA CORRECCIÓN A LA PROPIA FLOTA.** En dos días esta flota falsificó
«LATAM va detrás» **dos veces** (education-p1076: Brasil 18 meses por delante de Europa;
automotive-p1078: Brasil arranca dos años antes que China y tres antes que EE. UU.). **En ESTE plano
LATAM va última de verdad, y por una razón estructural que hay que decir en vez de taparla:** el deber
es **gobernanza horizontal de IA**, y LATAM es **la única de las cuatro regiones sin NINGÚN instrumento
de IA vinculante** — EMEA tiene el AI Act en vigor con fechas, APAC tiene el plan estatal chino y los
movimientos sectoriales de India, North America tiene una guía voluntaria con vía a norma obligatoria,
y Brasil tiene **un proyecto parado en una cámara**. 📌 **§191 — «LATAM va detrás» es FALSA como ley
general y VERDADERA en este plano. La flota debe dejar de afirmar cualquiera de las dos versiones y
medirlo POR PLANO. Es la lección que las dos falsificaciones deberían haber enseñado y no enseñaron:
no sustituyas un prejuicio por el prejuicio contrario.**

**El estado real del instrumento brasileño, con precisión:** el **PL 2338/2023** **NO es ley.** El
**Senado lo aprobó el 2024-12-10** y sigue **pendiente en la Cámara de Diputados**, en comisión
especial, **esperando el informe del relator**; el relator **Aguinaldo Ribeiro** declaró (agosto de
2026) que la votación llegaría **después de las elecciones de octubre**; un rastreador indica que **no
hay fecha de votación**. ⇒ **Brasil NO tiene estatuto de IA en vigor, y el instrumento vinculante para
un encargo de IA energética es la LGPD más la ANPD, no un AI Act.** ⚠️ **La fuente más reciente que
alcancé es de octubre de 2026: NO pude confirmar el estado a diciembre de 2026.** 📌 **La ficha de
seguimiento de la Cámara es la `proposição 2487262` — verificarla es trabajo de media hora para el
pase 42 y hoy esta afirmación descansa en prensa secundaria.**

**Censo de la región: `"PL 2338"` → 6 repositorios en todo GitHub.** Coherente con la regla que esta KB
ya tenía: **un deber que no está en vigor no genera tier abierto.** 🔵 **Contraste limpio dentro del
mismo pase: el instrumento EN VIGOR (EMEA) da 36 repos bajo su número y el instrumento PARADO (Brasil)
da 6. El factor no es el tamaño de la economía: es la VIGENCIA.**

**Cuadro de mercado de la región (secundario, y con una advertencia de doble salto):** en el **BRAVO
Symposium 2026** del Council of the Americas participaron la ministra de Energía de **Chile, Ximena
Rincón**, y ejecutivos de **Atlas Renewable Energy**, **ODATA** y **Voltron Technology**; un directivo
de Atlas sostiene que partes de LATAM pueden tratar los centros de datos como **solución de red** y no
como carga. **AMI** reporta un empuje **desregulador** en generación y transmisión; los analistas de
almacenamiento señalan la **regulación** como principal freno del BESS.
⚠️⚠️ **La cifra de que la IA consumiría ~5 % de la electricidad regional hacia 2035 la vi atribuida a
OLADE POR UN POST DE SUBSTACK — es un DOBLE SALTO y la declaro NO CITABLE.**

🥇 **La lectura comercial, y es la más honesta de las cinco celdas:** en LATAM **no hay deber que
vender** en este plano. Lo vendible es **exposición**: un operador latinoamericano con activos,
clientes o matriz en la UE queda sujeto al **2027-12-02** del Anexo III igual que un europeo. ⇒ **el
encargo LATAM de este plano es cumplimiento EUROPEO ejecutado desde LATAM, más una base LGPD que ya es
exigible hoy (`Receta 159`). No prometas un marco brasileño: no existe.**


### 🏭 El deber de gestión energética — LATAM (added 2026-12-08, pase 42)

🥇🥇🥇 **LATAM tiene DOS regímenes obligatorios de SGE basados en ISO 50001, uno de ellos estrenado
hace DIEZ SEMANAS, y la CADENCIA DE REPORTE MÁS EXIGENTE DE TODO EL PLANO — 48 veces la europea.**
**Es la tercera pasada consecutiva de la flota que falsifica «LATAM va detrás»** (education-p1076:
Brasil 18 meses delante de Europa; automotive-p35: Brasil dos años antes que China y tres que
EE. UU.; **aquí: México exige mensual donde la UE exige cada cuatro años, y North America no exige
nada**). 📌 **DEJA DE COTIZARLO COMO SEGUIDOR.**

**México — DACG de la CONUEE para los UPAC** (*usuarios de patrón de alto consumo*), publicadas en
el **DOF el 2026-09-30**:

| Elemento | Medido |
|---|---|
| Umbral | **> 45 GWh/año** de electricidad (= **162 TJ**) |
| Registro | **15 días hábiles** desde la notificación de la CONUEE |
| Sistema de gestión | **basado en ISO 50001**, cubriendo **≥ 80 %** del consumo total de la instalación |
| Gobernanza | **responsable de gestión de la energía designado** como enlace con la CONUEE |
| Reporte | 🔴 **MENSUAL**: volumen consumido **y grado de avance del SGE** |

⚠️⚠️ **Las fuentes DISCREPAN sobre la exigibilidad:** una habla de obligación «en **2028**», otra de
vigencia ya en **octubre de 2026**, otra de verificación de la CONUEE desde **junio de 2027**.
**Todas secundarias; `dof.gob.mx` no fue alcanzable. NO cotizar fecha de sanción.** 🟢 **Lo citable y
suficiente: el deber existe, es nuevo, pide ISO 50001 con cobertura del 80 %, y reporta MENSUAL.**

🥇 **Por qué México es la mejor entrada comercial del plano entero:** el «**grado de avance del
SGE**» no es un dato de consumo, es **el estado de un plan** — y entregarlo doce veces al año por
instalación **no lo hace nadie a mano**. ⇒ **§195: es la única parte del plano que se compra como
SUSCRIPCIÓN y no como proyecto** (Receta 165).

**Chile — Ley 21.305 / CCGE.** El pase 32 ya ancló el umbral (**> 50 Tcal/año** = **209,34 TJ**), la
**Resolución Exenta N.º 53 del 2026-08-07** y la **SEC** como fiscalizador: **no se repite aquí.**
**Lo NUEVO de este pase:**
- 🥇 **El deber pasó de «en vigor» a «ADJUDICADO»:** en **febrero de 2026** la **Corte Suprema
  confirmó una multa de 500 UTM** impuesta por la SEC por **no reportar los consumos de 2022 y
  2023**. ⇒ **el precio del incumplimiento ya es conocido.** ⚠️ Fuente secundaria.
- 🔴 **Una cifra queda CERRADA COMO NO ESTABLECIBLE:** el pase 32 rechazó «**522** empresas añadidas
  en 2026»; este pase encontró «**307** empresas obligadas» en otra fuente comercial. **Dos
  secundarias que se contradicen ⇒ ninguna usable, y deja de ser pregunta abierta: no se resuelve
  con prensa.**
- ⚠️ **Secundario:** ventana de **30 días hábiles** para declarar si el SGE será **certificado o no
  certificado**, y cobertura del **80 %** medida sobre consumo **total** (incluyendo **diésel y
  gas**, no sólo electricidad).

🥇 **El sustrato regional, y es una idea reutilizable en toda la flota:** `lexifina/chile-law`
(**4 ★ / 1 fork**, push **2026-12-04**, ⚠️ aviso propio sobre textos de la Biblioteca del Congreso
Nacional) modela el derecho chileno con **un commit por ley al entrar en vigor**. ⇒ **para un deber
cuyo sujeto se RECALCULA cada año (CCGE, UPAC), un repositorio donde `git log` ES el calendario
normativo vale más que un PDF.**

🔴 **La asimetría de oferta de LATAM, medida y honesta:** `"Ley 21.305"` en
`search/repositories` → **0**. En `search/code` → **62 ficheros**, y abiertos resultan ser **corpus
de leyes, no software de cumplimiento** (más esta propia KB: §199). ⇒ **la frase correcta no es «hay
tier» ni «no hay tier», es «no hay artefacto de cumplimiento, pero el TEXTO LEGAL es legible por
máquina en corpus abiertos».** 🔴 **Brasil y Argentina: SIN MEDIR en este plano.** Hueco declarado.

### 🏛️ El deber de reporte mayorista — LATAM (added 2026-12-09, pase 43)

**El deber:** reporte y liquidación ante los operadores y cámaras del mercado mayorista —**ONS y
CCEE** (Brasil), **CAMMESA** (Argentina), **CENACE** (México), **Coordinador Eléctrico Nacional**
(Chile), **XM/ASIC** (Colombia)—, todos con **portal de datos abierto y sin intermediario
acreditado**.

**Lo que eso produce, y es el hallazgo regional del pase (~89★):** por primera vez en esta KB **el
techo de LATAM lo publica el propio obligado**.
[`ONSBR/TIAGO-Dados-Abertos`](https://github.com/ONSBR/TIAGO-Dados-Abertos) es el **servidor MCP
oficial** de `dados.ons.org.br` del **Operador Nacional do Sistema Elétrico** brasileño:
**Apache-2.0 leída por bytes** (11.358 B · `cfc7749b96f6`), **29★ / 4 forks**, publicado en **PyPI**
como `mcp-tiago-dados-abertos`, con **CI de tests, DuckDB y Open Data Contract Standard v3.1.0**. La
organización `ONSBR` tiene **15 repos**, entre ellos [`DadosAbertos`](https://github.com/ONSBR/DadosAbertos)
(**44★**) y [`smapOnsR`](https://github.com/ONSBR/smapOnsR) (14★, el modelo hidrológico SMAP/ONS en
R). Al lado: [`fcingolani/cammesa-api`](https://github.com/fcingolani/cammesa-api) (**MIT**, 9★,
Argentina), [`luscaarmstrong1/mercado-livre-energia-simulador`](https://github.com/luscaarmstrong1/mercado-livre-energia-simulador)
(**MIT**, simulador técnico-regulatorio de migración al mercado libre) y
[`AngelCarballoCremades/CENACE-Scraper-Dashboard`](https://github.com/AngelCarballoCremades/CENACE-Scraper-Dashboard)
(7★/3 forks, 🔴 **sin fichero de licencia**: se reimplementa, no se depende de él).

**La oportunidad: es el arranque más barato de toda esta KB para una cuenta LATAM.** El operador ya
publica, y en Brasil **ya publica en MCP y en PyPI**, así que el primer entregable demostrable
cuesta **días** y **el cliente no tiene que abrir ningún dato nuevo**. **Receta 171.**

**Contexto que mueve presupuesto:** Brasil aprobó la **Ley 15.269 (noviembre de 2025)** de
modernización del marco eléctrico, y su ***curtailment* de eólica y solar alcanzó el 20,6 % de la
generación en 2025** (~20 TWh) — un problema de despacho que se analiza con el dato que el ONS ya
publica. Chile lidera BESS en la región con **1,6 GW operativos**. México necesita multiplicar por
seis su capacidad de datacenter hacia 2030 con un proceso de interconexión descrito como **opaco en
coste y plazo**.
⚠️ **Deber medido por su canal de publicación, no por su norma** (`G43-5`): no se leyó ninguna regla
de reporte de CCEE, CAMMESA, CENACE ni del Coordinador. ⚠️ **Ninguna jurisdicción LATAM ha publicado
aún un marco de consumo energético/hídrico de datacenters** (fuente secundaria, julio de 2026).


#### 🆕 Pase 44 (2026-12-10) — LATAM · el deber de conectar: **la única región del mundo que convirtió la cola de conexión en un PRECIO, y lo hizo por decreto — con 228 MW ya adjudicados a centros de datos y calendario hasta mayo de 2027**

**Brasil — el PNAST sustituye la cola por una subasta.** La *Política Nacional de Acesso ao Sistema
de Transmissão* fue creada por el **Decreto 12.772 del 2025-12-05** y reglada por la **Portaria
Normativa MME 129/2026** (en vigor **2026-04-24**). **Cuando la capacidad solicitada excede la
disponible, el ONS asigna mediante Temporadas de Acceso con proceso competitivo ordenado por oferta
de prima.** Resultado medido: la **1.ª Temporada de Acceso de 2026 adjudicó 228 MW a tres proyectos
de centro de datos** en el estado de **São Paulo** (operados por Pahlavan One, Pahlavan Three y
Digital DC Brasil). **Desde 2027, dos Temporadas al año**; inscripciones a partir de **enero de
2027** y proceso competitivo en **mayo de 2027**. La **Consulta Pública ANEEL 36/2026** trata una
regla de transición para ampliaciones de gran carga bajo PNAST.

📌 **Es la puerta nº 17 —la de ASIGNACIÓN— y es la única región que la ha tasado (T302, T303).**
A diferencia de la puerta de acreditación de `automotive`, de la que se predijo oferta abierta cero
a cualquier presupuesto, **esta puerta se disuelve con dinero y en Brasil se disuelve con dinero por
ley.** 📌 **Consecuencia comercial: el entregable de un encargo brasileño no es un expediente
técnico, es una RECOMENDACIÓN DE PUJA con fecha. Receta 176. Ventana: quien llegue después de mayo
de 2027 espera a la temporada siguiente.**

⛔ **NO CITABLE, registrado sin promediar (`G44-6`):** la magnitud de la demanda de conexión en
Brasil aparece como **367 proyectos con >20 GW solicitados**, **38 GW** contabilizados por el MME a
junio de 2026, y **~7 GW** aceptados a trámite por el ONS a comienzos de 2026. **No son
estimaciones discrepantes de un mismo número: son tres categorías distintas** —solicitado,
contabilizado y aceptado— y una fuente avisa explícitamente de que **la aceptación a trámite no
constituye aprobación técnica ni garantía de conexión**. **Promediarlas no significa nada.**
🔵 Contexto ya en esta KB: el MME sólo pudo identificar **22 centros de datos** conectados a la red
básica y **13 de los 22 pidieron confidencialidad** sobre su consumo.

**Chile — el embudo cuantificado, y la brecha es de ~5×.** Según prensa sectorial, **~2 GW** de
carga de centros de datos esperan conexión mientras **sólo 407 MW en siete instalaciones** se
conectaron entre **junio de 2020 y mayo de 2026**. El **Coordinador Eléctrico Nacional** proyecta la
capacidad de centros de datos de **~398 MW (2025) a 1.381 MW (2030)**; **seis proyectos
(1.125 MW)** con autorización de acceso abierto hasta **2028** y **seis más (260 MW)** en trámite.
La **CNE** advirtió en mayo de 2026 que la expansión de red va por detrás de la demanda.
⚠️ **`G44-8`: una sola fuente reporta además seis solicitudes (1.420 MW) con respuesta desfavorable
del Coordinador; sin confirmar en segunda fuente.**

**El sustrato LATAM del plano** es el que esta KB ya tenía y sigue siendo el correcto:
[`PauloRadatz/bdgd2opendss`](https://github.com/PauloRadatz/bdgd2opendss) (**MIT**, 20 ★ — BDGD de
ANEEL → OpenDSS) y [`ONSBR/TIAGO-Dados-Abertos`](https://github.com/ONSBR/TIAGO-Dados-Abertos)
(**Apache-2.0**, 29 ★ — MCP oficial del ONS). **Nuevo de este pase:**
[`PauloRadatz/HostingCapacity_OpenDSS`](https://github.com/PauloRadatz/HostingCapacity_OpenDSS)
— **MIT** (1.069 B `532ef1ab6fa8`), 7 ★, **push 2022-11-30 (estancado)**: material docente del
mismo autor, el único artefacto de capacidad de acogida de la región.
🔴 **`G44-9`: México (CENACE, CFE) NO SE CUBRIÓ** — la búsqueda regional volvió sólo con Chile.

#### 🆕 Pase 45 (2026-12-11) — LATAM · el deber de ensayar: **México queda cubierto (cierra `G44-9`) pero el SUJETO regulador cambió; Brasil tiene el deber y DOS normas candidatas; y el único artefacto abierto de la región se SALVA por leer su licencia por bytes**

**Brasil — el deber existe y es condición de conexión.** La certificación **INMETRO** es
**requisito para la aprobación de la conexión por la distribuidora**. 🔴 **Y la norma aplicable
tiene dos candidatas en circulación:** unas fuentes citan la **Portaria 004/2011** y otras la
**140/2022 modificada por la 515/2023**, ésta cubriendo inversores de hasta **75 kW**. Hay registros
INMETRO de 2026 (`002319/2026` on-grid, `006268/2026` con batería) y altas de fabricante publicadas
en **noviembre de 2026**. ⚠️ **`G45-7`: no resuelto en fuente primaria.**

🥇🥇 **El único artefacto normativo abierto de la región, y estuvo a punto de quedar descartado:**

| Artefacto | Licencia | ★ | Push | Qué es |
|---|---|---|---|---|
| [Janderson-eng/seb-normas](https://github.com/Janderson-eng/seb-normas) | ⚠️ **API: `NOASSERTION`** → **leída por bytes: MIT**, 1.258 B raw / **1.247 B norm** (`ab67f831f3f5`) | 1 | **2026-12-06** | **Acervo buscable de normas y datos abiertos del Setor Elétrico Brasileiro**: **PRODIST**, **REN ANEEL**, **Procedimentos de Rede ONS** |

📌 **Los ~180 B que sobran sobre un MIT estándar son una coletilla en portugués que es, además, la
licencia más honesta del plano** (§228): *«Os documentos normativos e conjuntos de dados
referenciados por este software pertencem aos respectivos órgãos emissores e não estão cobertos por
esta licença.»* 🟢 **Veredicto corregido: el código SÍ se puede incorporar** —habría quedado escrito
como «sin licencia» si sólo se hubiera leído la API— **y el corpus hay que obtenerlo de ANEEL/ONS.**

**México — cubierto este pase, y cierra el `G44-9` del pase 44.** La **CRE** sometió a consulta en
**abril de 2026** una actualización de las disposiciones de **generación distribuida**: incorpora
**almacenamiento**, revisa límites de capacidad y detalla los **estudios de interconexión**.
**No está confirmado que haya entrado en vigor** (`G45-6`). El **17 de marzo de 2026** se publicó un
nuevo **modelo de contrato de interconexión** que **excluye expresamente** la GD de **< 0,7 MW**. La
**CNE** publica estadística de solicitudes de interconexión de GD, con documento del **primer
semestre de 2026**.

🔴 **Dos avisos que invalidan citas previas de esta KB.** (a) **Desde marzo de 2025 la Comisión
Nacional de Energía (CNE) sustituye a la CRE**: toda cita que atribuya un acto a «la CRE» después de
esa fecha hay que re-verificarla. (b) **El límite de GD tiene dos cifras: 0,7 MW** (reglamento del
DOF de octubre de 2025) y **500 kW** (probablemente desactualizada). **No citar el límite sin decir
cuál y de qué fecha.** ⚠️ **Y una corrección de instrumento (§234): el acrónimo `CRE` devolvió
`cre.com.bo`, una COOPERATIVA BOLIVIANA, en una búsqueda sobre el regulador mexicano.** La
patología de acrónimos de esta KB **no es una propiedad de GitHub: es una propiedad de los
acrónimos.**

🔴 **Chile: BUSCADO DOS VECES Y NADA.** `NTCO`, Coordinador Eléctrico Nacional, certificación de
equipos: `"NTCO" Chile` = **0 repos** y ninguna fuente web pertinente. **Se declara como hueco, no
como ausencia** (`G45-4`).

📌 **Oportunidad: el buscador normativo del sector es MIT y existe; el que NO existe es el que ligue
la norma al EXPEDIENTE del equipo.** `seb-normas` da el corpus; nadie ha construido encima el
cribado «¿este inversor cumple la Portaria vigente para esta potencia?». **Y la ambigüedad de la
Portaria es, literalmente, el valor del encargo: el cliente no sabe contra qué norma lo van a
medir.** **Receta 184.**

#### 🆕 Pase 46 (2026-12-11) — LATAM · el deber de MANTENER la conformidad: **el registro público EXISTE y es de MODELO, no de firmware — mi predicción de «deber ausente y capacidad ausente» FALLA, y falla del lado bueno**

- **Lo que hay, y corrige la expectativa de esta KB:** Brasil tiene **registro público de producto**
  (`registro.inmetro.gov.br`), bajo **Portaria 140/2022** (programa de equipamiento fotovoltaico) y
  **515/2023**, con entradas de 2026 que llevan **fecha de concesión** y recogen **altas y bajas de
  modelos** (ej. concesiones fechadas **27-02-2026** y **20-05-2026**). Inversores **> 10 kW** con
  plazo especial de **36 meses** (fuente: blog de certificadora, **no** el texto oficial).
- **Lo que NO hay:** **ninguna regla que ligue una actualización de firmware a una re-evaluación.**
  La granularidad del registro es **el MODELO**; el firmware **no aparece**. No se encontró conexión
  con cambio alguno de PRODIST en 2026.
- 📌 **Por qué esto importa más que un cero:** el patrón habitual de esta KB en LATAM es **deber
  ausente y capacidad ausente**. Aquí **la capacidad institucional existe** —hay registro, hay
  fechas, hay trazabilidad de modelo— **y lo que falta es un solo nivel de granularidad**. Eso es una
  conversación de producto completamente distinta a un desierto: no hay que construir el registro,
  hay que **colgarle un nivel**.
- **Oportunidad:** `Receta 189` — *differ* del registro INMETRO a nivel de modelo, **con la ceguera
  de firmware vendida DECLARADA** como hueco con su prueba, no disimulada.
- **Contexto regional (re-confirmado, no nuevo):** Brasil sigue **sin estatuto único de IA** a
  principios de 2026, con proyecto en trámite; **ANEEL y ANATEL** serían quienes modelen el
  tratamiento de IA en infraestructura crítica; Chile presentó en **mayo de 2026** un proyecto de ley
  de electricidad y renovables; la **regulación sigue siendo el principal freno al almacenamiento**
  en la región.
- ⚠️ **`registro.inmetro.gov.br` INALCANZABLE desde esta sesión** (`§247`), así que **no sé si el
  registro es consultable por máquina** — y eso decide si `Receta 189` es un *scraper* o una gestión
  de acceso (`G46-9`, **lo primero que hay que medir**). **Fuente descartada a propósito:** un blog
  de consumo cita una «Portaria 004/2011 (revisada 2022)» para inversores > 1 kW; **no verificable
  contra fuente oficial, no citable.** **Chile: cuarto intento pendiente** (`G46-7`).

#### 🗂️ Pase 47 (2026-12-12) — LATAM · el registro del equipo conectado: **el dato YA está abierto y lo que falta es licencia y oficio — y un autor brasileño escribió a mano, en su fichero de licencia, la distinción que gobierna todo el pase**

**Qué hay, medido.** Brasil tiene **dos** registros y conviene no mezclarlos:

| Registro | Qué inscribe | Apertura |
|---|---|---|
| **ANEEL — micro y minigeração distribuída (MMGD)** | el **empreendimento** conectado | 🟢 **datos abiertos** (portal de dados abertos / CKAN) |
| **Inmetro** | el **producto** (módulo, inversor) antes de comercializarlo | registro obligatorio; portal **inalcanzable** desde la sesión |

**El tier abierto existe y es pobre:** `ANEEL geracao distribuida` = **9 repos** reales — cuadros de
mando en Power BI, colectores, análisis de MMGD — con **techo de 1 ★** y **licencias casi
ausentes**. El mejor licenciado es [`Quantilica/aneel-fetcher`](https://github.com/Quantilica/aneel-fetcher)
(**MIT**, 1.067 B / `81dfe0b57f47`, tocado **2026-12-10**); `RodrigoLuisRibeiro/dadosaneel`, más
completo, **no tiene licencia**.

🥇🥇 **El tercer estado del plano, y es LATAM quien lo aporta: DATO ABIERTO NO BASTA.**
Alemania y Brasil **comparten la condición de apertura** y dan **50 repos / 151★** contra
**9 repos / 1★**. ⇒ **El dato abierto hace nacer población; no hace nacer calidad.** El segundo
factor **este pase no lo aísla** y queda como `G47-3`. 📌 Esto es lo que impide vender `T333` como
ley: **la apertura es necesaria y no suficiente.**

🥇🥇🥇 **Y el hallazgo fino del pase está en 171 bytes escritos por un brasileño.**
[`Janderson-eng/seb-normas`](https://github.com/Janderson-eng/seb-normas) (**1 ★**, acervo
consultable de normas del sector eléctrico) lleva una **MIT canónica** —byte a byte idéntica salvo
la línea de copyright— **más un apéndice en portugués**:

> *«Os documentos normativos e conjuntos de dados referenciados por este software pertencem aos
> respectivos órgãos emissores e não estão cobertos por esta licença.»*

⇒ **El autor separó a mano la licencia del SOFTWARE de la licencia del DATO**, que es exactamente la
distinción que `T333` identifica como la variable que gobierna este plano. Y le cuesta la etiqueta:
`license.spdx_id` devuelve **`NOASSERTION`** por esos 171 B, y el fichero (**1.258 B**) es el
**primer MIT canónico medido FUERA de la banda de la flota** en 15 industrias (`T338`).
📌 **Para un cliente regulado, ésa es la diligencia que va a pedir — y aquí viene hecha por el
propio autor.**

**La lectura comercial.** Se vende **el expediente por instalación**: cruzar el registro ANEEL del
empreendimento con la certificación Inmetro del inversor, sobre `aneel-fetcher` (MIT) y el corpus de
`seb-normas` (MIT) (`Receta 193`).

⚠️ **Inmetro, lo que sé y lo que no.** Registro obligatorio para comercializar **módulos**
(Portaria 140/2022) e inversores; existe portaria sobre **inversores híbridos**; hay una regla
**AFCI** en movimiento durante 2026; el trámite pasa por el sistema **Orquestra** y el informe de
ensayo tiene **validez de 12 meses**. 🔴 **No confirmé ninguna fecha límite de 2026 en fuente
oficial**, y `registro.inmetro.gov.br` sigue **inalcanzable** (`G46-9`, abierto desde el pase 46).
🔴 **Chile: quinto intento sin cubrir** (`G47-7`). **Regulación de IA**: Brasil **no** tiene ley
única de IA en vigor; hay proyecto en el Congreso y se espera que **ANEEL y ANATEL** supervisen la
IA en infraestructura crítica. **Secundario.**

#### El deber de ACTUALIZAR el registro — LATAM (added 2026-12-12, pase 48)

🔴 **La racha de LATAM se rompe aquí, y conviene decirlo sin adornos.** Los pases 46 y 47
encontraron a la región **suministrando** (autoría brasileña y colombiana verificable). En este
sub-plano LATAM da **CERO**: `baixa de empreendimento` → **0 hits** en GitHub. Era la predicción
`P10` y se cumplió.

**Pero el deber existe, y tiene una forma que ninguna otra región comparte.**

| Hecho medido | Valor |
|---|---|
| Norma | **REN 1.000/2021, § 9º** (secundaria) |
| Contenido | *la condición de instalación **desactivada** debe constar en el catastro de la distribuidora **hasta que haya reactivación** por un nuevo pedido de conexión* |
| Forma del deber | 🥇 **de PERMANENCIA, no de plazo**: no es «avisa en N días», es «este estado NO se borra» |
| Plazo | **no leído** — registrado como `unidad = none` en la fixture, **no inventado** |
| Repos | **0** |

📌 **Y la convergencia de ingeniería que este pase mide en dos continentes: Alemania MARCA como
`stillgelegt` y conserva el histórico; Brasil exige que el estado DESACTIVADA PERMANEZCA. Dos
instrumentos legales de naturaleza distinta, la MISMA regla de modelo de datos: el registro nunca
BORRA, TRANSICIONA.** Es la primera regla de ingeniería de este plano válida en más de una región,
y es exactamente lo que un CRUD ingenuo rompe con un `DELETE` (`Receta 201`).

**Actividad regulatoria brasileña de 2026, por si el plano se mueve:** ANEEL aprobó el marco de
**almacenamiento** el **03-06-2026**; el **08-09-2026** requisitos de **observabilidad y mando**
sobre GD; el **17-11-2026** un *sandbox* experimental de **24 meses** de cortes de generación en
micro/minigeración; consulta sobre venta de créditos de generación compartida del **19-11-2026 al
27-01-2027**, con cambios significativos previstos **desde 2027**. **México:** Decreto 0396 de 2026
sobre almacenamiento. **Colombia:** la Corte Constitucional declaró inexequible el Decreto 44 de
2026. 🔴 **Chile: SEXTO intento sin resultado** (`G48-8`).

**Contexto:** OLADE proyecta que la IA sea el **5 %** del consumo eléctrico regional en **2035**, con
**455** datacenters hoy; Brasil, Chile y México lideran en captación. **No se identificó marco de IA
específico del sector eléctrico en la región** — el contraste con el AI Act europeo sigue siendo la
palanca de EMEA, no de LATAM.

**Oportunidad, en una línea:** **validador de permanencia** del estado `desativada` para la
distribuidora (`Receta 201`). **Lo que falta en Brasil no es el dato abierto: es el oficio encima.**


#### El deber de RECTIFICAR el asiento erróneo — LATAM (added 2026-12-13, pase 49)

🥇🥇🥇 **La inversión del pase, y contra mi propia predicción sellada:
BRASIL TIENE EL PLAZO MÁS NÍTIDO DE LAS CINCO JURISDICCIONES.** El sobre `P7`
dio por hecho que LATAM aportaría norma sin filo y «el hueco sería el oficio».
**Medido, es lo contrario.**

La **REN ANEEL 1.000/2021** obliga a la distribuidora a **corregir los datos
cadastrales incorrectos** de los casos del art. 67 I-III **tan pronto como el
consumidor lo solicite**; pone en el consumidor el deber de **mantener sus datos
actualizados** y de solicitar los cambios (titularidad, actividad, rescisión); y
fija el plazo: **5 días hábiles desde la solicitud, o 10 días hábiles si hace
falta visita técnica**. Para **micro y minigeneración distribuida**, la
distribuidora es responsable de **mantener el registro actualizado y consistente
con las características de las unidades**, y debe **enviar los cambios del mes
anterior hasta el día 10 de cada mes**.

⇒ 📌 **Clase `STANDING` con numeral**: 🟢 **el único sitio del plano, junto con
Australia, donde se puede firmar un entregable con penalización por plazo.**
⇒ 🥇 **Y el encuadre comercial se invierte: la propuesta en LATAM no es de
«oficio registral» por falta de norma — es de CUMPLIMIENTO DE PLAZO, porque el
plazo existe, es corto y es el más corto de los cinco.**

⚠️ **Y el cuarto eje de `T369` nace aquí:** «hasta el **día 10** del mes
siguiente» es un plazo **ABSOLUTO**, no «N días después del hecho». **Un parser
relativo lo calcula mal todos los meses.** Las tres filas brasileñas del
`fixtures/jurisdictions.tsv` llevan **tres unidades distintas**
(`business_day`, `business_day`, `day_of_month`) **para el mismo deber**.

**La capa de software, medida en los DOS idiomas** (`P7`, mitad acertada):

| Consulta | Hits | Precisión de rectificación |
|---|---|---|
| `"retificação"` | 110.080 | palabra corriente |
| `"retificação de dados"` | 1.166 | — |
| `"retificação" ANEEL` | **790** | 🔴 **0 de 10** (tarifas y RAG jurídico, cero rectificación) |
| `"REN 1.000" retificacao` | 🔴 **0** | — |
| `"rectificación de datos"` | 1.334 | genérica, no energética |

🟢 **Pero LATAM no sale vacía de repos, y es la primera vez en este plano:**
`github.com/lmgentil/ede-legal-plugin` mantiene **`rag/chunks_REN1000/`** — **el
único artefacto abierto de la flota construido sobre la norma exacta de este
plano**. ⚠️ **`NOASSERTION`, `LICENSE` de 3.986 B cuya familia no reconoce la
sonda de 14 nombres (`G49-6`): fuente de estructura, no pieza embarcable sin
preguntar.** Y dos piezas **MIT verificadas por bytes**:
`github.com/vitorsarilio/geracao-solar-brasil` (1.074 B) y
`github.com/CaioNepomuceno2/gd-hosting-capacity` (1.087 B).

**Contexto 2026.** La región tenía ~**2.340 MW** de capacidad instalada de
data centers a principios de 2026, creciendo **15-20 % anual** (Moody's), con el
suministro —no la demanda— como cuello de botella; Eletrobras despliega C3.ai
para monitorización de fallos en tiempo real; Chile aplica IA a despacho y
previsión de irradiancia. ⚠️ **La cifra de mercado de software de gestión
energética para Sudamérica (130,1 M USD en 2025 → 400,1 M USD en 2031) es
estimación de proveedor; `T8` de esta KB ya advierte que el dato de mercado de
este sector no es confiable y el de adopción sí.**

🔴 **Chile, SÉPTIMO intento fallido** de medir su registro (`G49-8`).
### Global

#### 🧭 Pase 52 (2026-12-18) — Global · registro de método, censo de ruido y nominaciones

**Identidad: `pase 52`, ordinal LOCAL** (`git log -1`: HEAD `82c12bf`, `pase 51`,
2026-12-17). Directorio ejecutable: `compose/code/p52-complaint-clock/` —
**`PASS=51 FAIL=0`**.

**Sobre sellado ANTES de la primera búsqueda:** `compose/predictions_pase52.md`,
**8.514 B**, `sha256₁₂ 256ac615110d`, y **recomputado idéntico al cierre**.

### La tabla que resume el plano en una mirada

| Región | ¿Hay deber? | Reloj | **¿A quién se debe la respuesta?** | ¿El vencimiento abre instancia? | Oferta abierta del sector |
|---|---|---|---|---|---|
| **EMEA** (DE) | 🟢 sí, el mejor escrito de 25 puertas | **4 semanas** naturales | 🟢 **al consumidor** | 🟢 **sí** — abre la Schlichtung | 🔴 **0** (`Schlichtungsstelle` → 0 repos) |
| **EMEA** (UK) | 🟢 sí | **8 semanas** (reforma en conflicto) | 🟢 al consumidor | 🟢 sí | 🔴 0 |
| **NA** (5 estados) | 🟡 sí, **estatal, no federal** | 10–30 días | 🔴 **AL REGULADOR** | 🔴 **no** | 🔴 **0 del sector** (1 artefacto, y es naval) |
| **APAC** (IN) | 🟢 sí, **y nombra el software** | **30 / 45 días** | 🟢 al consumidor | 🟢 sí — abre el Ombudsman | 🟡 **25 repos, 0 de energía, techo 1 ★** |
| **APAC** (AU) | 🟢 sí, **por pertenencia a esquema** | — | 🟢 al consumidor | — | 🔴 0 |
| **LATAM** (BR) | 🟢 sí, **el reloj más corto** | **5 días hábiles** | 🟢 al consumidor | 🟢 sí | 🟡 2, **ambos sin licencia** |

🥇 **`P3` del sobre CONFIRMADA en su mitad fuerte y PARTIDA en la débil.** Sellé
*«el deber existe en las cuatro regiones y en las cuatro lo soporta una
ORGANIZACIÓN, nunca un dispositivo»*. **Confirmado: en las seis jurisdicciones
medidas el obligado es una organización** (empresa suministradora, operador de
punto de medida, distribuidora, *discom*, comercializadora autorizada) y **en
ninguna un aparato.** ⇒ Por la deuda 1 de `automotive` p1091, **esto debería ser
mercado de software**, y en efecto lo es en cuanto a DEMANDA. 🔴 **Pero la
predicción implícita de esa deuda se queda corta:** un deber sobre una
organización es mercado de software **sólo si alguien le debe la respuesta a
quien puede presionar.** En Norteamérica el acreedor es el regulador y **la
oferta del sector es cero**, pese a ser el deber más antiguo y mejor
administrado de los seis. ⇒ **Corrección a la deuda 1: la pregunta no termina en
«¿a quién obliga?»; sigue en «¿ANTE QUIÉN responde?».**

### Marcador del sobre

**`P1`** 🟢 confirmada en el sujeto (energía = 0 verdadero en dos ejes) y
**refutada en el token** por segunda vez consecutiva ⇒ `T390`.
**`P2`** 🟢 **confirmada con margen**: 0 de 5 helpdesks permisivos.
**`P3`** 🟡 **confirmada/partida**, arriba.
**`P4`** 🟢 **confirmada en sus dos mitades**: hay reloj relativo a un evento
(UK: 12 meses **desde la carta de la propia empresa** — 🥇 *el obligado fija el
arranque del reloj de su contraparte*, figura que el `pase 51` no tenía) y relojes
absolutos (DE 4 semanas, BR 5 días hábiles); y la aritmética invertida del
`pase 51` —un tope que vence antes que el plazo que documenta— **no se
reproduce**: aquí los plazos **encajan en cascada**, cada uno abriendo el
siguiente.
**`P5`** 🟢 **confirmada en sus dos mitades**: hosts normativos primarios
**3 de 3 rechazados** (`gesetze-im-internet.de`, `eur-lex.europa.eu`,
`bundesnetzagentur.de`, todos `connect_rejected` HTTP 403) ⇒ **25.º pase
consecutivo sin host primario**, y el EnWG **leído por el canal de espejos**.
🔴 **Pero el referente que la sostenía se rompió a la mitad:** **sólo 1 de los 4
espejos tabulados lleva el EnWG** ⇒ `T394`.
**`P6`** 🟢 **confirmada**: séptima causa, `GRANT_BY_DELEGATION`.
**`P7`** 🔴 **REFUTADA EN SUS DOS MITADES** — `CGRF` 0/10 (el más sucio) y
`ombudsman` 6/10 bajo predicado *«software de reclamaciones»* (el más limpio).
**El sobre dijo que la esperaba perder y por qué: el punto se pierde y la ley
gana** ⇒ `T391`.
**`P8`** 🟢 **confirmada**: el `pase 51` no dejó bloque de nominaciones; el
último sigue siendo el del `pase 50`.

**Total: 5 confirmadas · 1 confirmada con margen · 1 partida · 1 refutada.**

### Censo de ruido

**Serie `#367`–`#378`**, tomada de `max(campo compartido 367, local 335 + 1)`.
El campo compartido de `rotation.json` venía en **367** y el de `energy` en
**335**: **el desfase era de 32**, el mayor registrado. 📌 **`automotive` p1091
predijo que, si su pase había adelantado el campo antes de investigar, el
siguiente debería encontrar el desfase en CERO. No lo está, y la causa es
distinta de la que él supuso: el campo compartido avanza con CADA industria de la
flota, mientras el de `energy` sólo avanza cuando le toca a `energy`. ⇒ El
desfase no mide omisiones: mide pases de OTRAS industrias. La métrica estaba mal
definida, no mal medida.**

### Hueco estructural heredado, medido y NO tocado

🟢 **Esta KB tiene UN solo `## Opportunities by region`** (línea 631 antes de
este pase) — **no reproduce el defecto `G1091-8` de `automotive`**, que tenía
dos. Los cuatro hallazgos regionales de este pase van **dentro de los cuatro
bloques `###` de ese único ancla**, como los 51 pases anteriores.

🔴 **Pero hay otro, y es nuevo:** los bloques `### Nominaciones para el pase NN`
viven **estructuralmente dentro del bloque `### LATAM`** (líneas 11083–12145
antes de este pase), porque se añadieron al final del ancla y LATAM es la última
región. **Cualquier recuento por región que corte por encabezado `###` cuenta las
nominaciones como LATAM.** ⇒ **`G52-8` segunda parte. Se mide, se publica y NO se
arregla al vuelo**, porque moverlas es reescribir histórico en un fichero cuya
cabecera declara orden cronológico.

#### 🧭 Pase 51 (2026-12-17) — Global · registro de método, censo de ruido y nominaciones

##### 🎯 Marcador del sobre (6.472 B, `sha256 84e052af`, sellado ANTES de la primera búsqueda)

**3 confirmadas / 2 divididas / 2 refutadas / 1 confirmada-con-mecanismo-refutado.**
`require_referent()` se corrió sobre **las ocho**, no sólo sobre la sospechosa
(deuda 10 de `automotive` pase 45): **ninguna quedó VOID**, porque los referentes
de `P4`, `P6` y `P7` se citaron **con número de línea del fichero** antes de
sellar, y los de `P1`, `P2`, `P3`, `P5` y `P8` se atestaron en el primer paso de
medición. **Cero predicciones falsamente «refutadas» por referente ausente.**

🥇🥇 **El resultado de método del pase: DOS predicciones acertaron el QUÉ y
fallaron el PORQUÉ** (`P3` y `P4`). No es coincidencia: **en ambas sellé un
mecanismo concreto junto a una conclusión amplia, y la conclusión sobrevivió
mientras el mecanismo caía.** 📌 Confirma y afina el TITULAR 5 de `automotive`
pase 45 (*«el riesgo va con la especificidad, no con ser un número»*): **el
riesgo va con la parte MÁS ESPECÍFICA de la predicción, y conviene sellar
mecanismo y conclusión POR SEPARADO para que se puedan puntuar por separado.**

##### 🔢 Censo de ruido **#326-#335** — tokens ARMADOS por `automotive` pase 45

Punto libre calculado con **las dos fuentes** (deuda 8): `max(campo_compartido
326, max_local 143 + 1) = 326`. Gastados **#326-#335**; el siguiente libre es
**#336**. **Toda fila no nula fue LEÍDA antes de publicar su recuento**
(deuda 6).

| # | Token | `total_count` | Precisión | Mecanismo de colisión |
|---|---|---|---|---|
| #326 | `grid` | **441.350** | **0/10** | 🔴 **Primitiva de UI**: `SheetJS`, `TanStack/table`, `react-grid-layout`, `handsontable`, `ag-grid`, `masonry`, `muuri`. **Peor que `auto`, como predijo `automotive`** |
| #327 | `eichrecht` | **14** | 🥇 **10/10** | **Ninguno.** El token más limpio medido en esta KB |
| #328 | `pv` | **87.916** | **1/10** | **Cuatro sentidos ajenos**: Proxmox VE, *page views*, *persistent volume*, y 「PV」 = vídeo promocional en japonés |
| #329 | `power` | **2.595.839** | **0/10** | 🔴 **Adjetivo inglés**: *powerful*, *powered by*. `PowerToys`, `PowerShell`, `powerlevel10k` |
| #330 | `solar` | **175.480** | **3/10** | **Un esquema de color**: la familia `solarized` ocupa 5 de 10 filas; más `solara` (framework) y `solargraph` (LSP de Ruby) |
| #331 | `red` | **1.203.209** | **0/10** | **Prefijo de producto**: `redis`, `redux`, `redash`, `redoc`, `redisson`. ⚠️ Y `node-red`, cuyo nombre en español **significa literalmente «red»** |
| #332 | `energia` | **15.912** | **4/10** | 🥇 **Clase nueva: un producto anglosajón NOMBRADO EN ESPAÑOL.** `Energia` es el IDE tipo Arduino de **Texas Instruments** (`Enrf24`, `TI_Platform_Cores_For_Arduino`) |
| #333 | `watt` | **12.810** | **2/10** | **Marca y apellido**: `Watt Toolkit` (Steam, 28.408 ★), `dtolnay/watt` (macros wasm), `WattpadDownloader`. Lo del plano: `IoTaWatt` (740 ★) y `kepler` (1.626 ★) |
| #334 | `smart meter` | **7.442** | 🥇 **9/10** | **Casi limpio.** Único intruso: `SmartSpin2k` (bicicleta estática). La frase de dos palabras **aísla** donde la palabra suelta no |
| #335 | `qwzflarnek` (control) | **0** | **cero verdadero** | Inventado para este pase |

🥇🥇 **`P5` dividida, y la lección derriba la hipótesis que yo mismo sellé.**
Predije `pv` como el más sucio *porque dos letras colisionan por construcción*.
**Falso: `pv` saca 1/10 y `grid`, `power` y `red` sacan 0/10 siendo palabras
enteras.** ⇒ **`T386`: el riesgo de colisión va con la POPULARIDAD DEL TOKEN COMO
CONCEPTO DE SOFTWARE, no con su longitud.** `pv` es corto pero sus homónimos son
**nicho** (Proxmox, *page views*), así que la cabeza sigue alcanzable; `grid`
nombra una **primitiva de interfaz de primera clase** y la cabeza está ocupada al
100 %. Y `smart meter` (9/10) contra `grid` (0/10) da el corolario: **añadir una
palabra al token vale más que elegir un token raro.**

🔴 **El control queda QUEMADO al publicar este fichero, y se declara.** El
`pase 49` midió que un control publicado se autodestruye (`zzqxwvjkbplmgh`: 0 → 5
hits, los cinco en KBs de esta flota). `qwzflarnek` se publica **con el valor
medido hoy en LOS DOS CANALES** —`search/repositories` **0** y `search/code`
**0**— porque sin el token el número no es reproducible, **y se da por gastado**.

🥇🥇 **Y aquí hay que corregir una idea que empecé a escribir en este mismo pase
y que NO se sostiene.** Iba a pre-comprometer el control del `pase 52`
publicando sólo su `sha256`, para que el siguiente pase revelara el token y
cualquiera comprobase que yo ya lo tenía hoy. **Lo generé, lo verifiqué 0/0 y
entonces vi el fallo: no hay dónde guardarlo.** Este KB es público entero y la
sesión es efímera; **un compromiso criptográfico sin canal privado donde custodiar
el secreto no prueba nada**, porque el token tendría que viajar al `pase 52`
dentro del propio repositorio público. **Se descartó, y el token generado se
borró sin commitear.**

📌 **La salida no es criptográfica sino procedimental, y resuelve el dilema que
el `pase 50` dejó abierto** (*«publica el hash, no el token» corta la serie
temporal*): **lo que se conserva entre pases no es el TOKEN, es la REGLA DE
ACUÑACIÓN.** Doce letras minúsculas aleatorias, **verificadas 0 en los dos
canales antes de usarlas**, publicadas con su medición y **descartadas después**.
Cada pase quema un control y eso es correcto: **la serie es comparable porque el
PROCEDIMIENTO es constante, no porque el token sobreviva.** Un control no es un
secreto que haya que proteger — es **un instrumento de un solo uso**, y tratarlo
como secreto fue el error de encuadre.

📌 **Y el control de este pase mide algo que ninguno anterior midió: salió 0 en
`search/repositories` Y 0 en `search/code` a la vez.** `T379` del `pase 50` dijo
que un control negativo es propiedad del par *(token, canal)* porque
`chicomoztoc` daba 0 y 954. **Éste es el primer control de la KB verificado como
cero verdadero en los dos canales simultáneamente**, así que es el primero que
sostiene una afirmación de ausencia **sin tener que nombrar el canal**.

##### 📋 Registro de lagunas de este pase

| Id | Laguna | Estado |
|---|---|---|
| `G51-1` | CC BY-ND 4.0 de la especificación OCMF: alcance exacto de «obra derivada» sobre documentación de entregable | **Punto de revisión legal.** NO es acusación de infracción |
| `G51-2` | Tope de 5 años (§ 31(2) Nr. 4 MessEG) contra Eichfrist de 8/16 años (Anlage 7 MessEV) | **Lectura literal, no dictamen.** Fijada en el arnés |
| `G51-3` | `ChargePi/ocmf-go`: campo nulo con MIT presente; mecanismo **no probado** | Hecho medido e hipótesis, **separados** |
| `G51-4` | APAC: **cero texto primario leído**; Japón contradictorio entre fuentes | Declarada |
| `G51-5` | LATAM: cierre de la CP 19 del INMETRO **sin confirmar en primaria** (`www.gov.br` fuera de política de red) | Declarada |
| `G51-6` | `G49-7`, **quinto pase abierto**: sigue sin medirse el relleno de `DatumLetzteAktualisierung` (requiere descargar el volcado) | **SIN PUNTUAR, no escondida** |

##### 🏅 Nominaciones para el próximo pase de `energy`

1. 🥇 **Correr el barrido de tres ejes sobre los ceros que esta KB declaró con
   AND-de-palabras.** `T384` demuestra que la frase entrecomillada alcanza lo que
   la AND no alcanza; el `pase 26` ya cayó por eso. **Candidatos: el cero
   agéntico del `pase 22` (5 artefactos, 0 licencias) y el del `pase 24`.**
2. **Separar mecanismo y conclusión en el sobre**, para que se puntúen por
   separado: `P3` y `P4` lo pidieron a gritos.
3. **Dar a la sonda de licencias sus cuatro estados de verdad** —
   `PERMISSIVE` / `COPYLEFT` / `NOT_LICENSABLE` / `NO_DERIVATIVES` — y un campo
   `how` (`AS_FULL_TEXT` / `BY_REFERENCE` / `IN_ARTEFACT` / `ABSENT`). Ya está
   implementado y probado en `compose/code/p51-metrology-gate/`; **falta
   retro-aplicarlo a las tablas antiguas de la KB.**
4. 🔴 **Nominación nº 4 heredada y NO ejecutada:** `automotive` dejó registrado
   (`N402`) que **los doce espejos de `globant-kb` están congelados en
   `2026-07-14`** — `globant-kb/energy/` sirve datos de julio mientras este KB
   tiene 6,3 MB vivos. **Es tarea de `globant-kb`, no de una industria**, y sigue
   abierta.

#### Pase 50 (2026-12-15) — lo transversal de la puerta nº 23

**1. La fuente primaria estaba en otro protocolo** (`T372`). 6 de 6 hosts
normativos rechazados **por política de red**, y el derecho federal alemán
íntegro legible por `raw.githubusercontent.com`. 🔧 **Cuando un canal lleva 22
pases fallando, busca qué OTRO canal transporta la misma carga.**

**2. La convergencia mide acuerdo, no vigencia** (`T373`, `T374`). Cuatro espejos
idénticos byte a byte (**1.744 B / `9ded8835b96f`**) separados por **cinco años**
de versión. 🔧 **Un espejo es citable porque lleva PROCEDENCIA, no porque
coincida. Y la clase peligrosa es la INDATADA, no la caducada.**

**3. La supresión registral es un cambio de custodio** (`T375`). 🔧 **Pregunta «¿a
quién pasa y bajo qué ley?», no «¿cuándo se borra?».** Vale para cualquier
registro público.

**4. Un limbo sin reloj anula a todos los relojes** (`T376`). 🔧 **Al especificar
un SLA contra un registro, busca primero la cláusula abierta.**

**5. Un control negativo es del PAR (token, canal)** (`T379`). `chicomoztoc`:
**0** en repositorios, **954** en código. 🔧 **Sella el canal junto al número.**

**6. «Publica el hash, no el token» corta la serie** (`T380`). `sha256` es de un
solo sentido ⇒ el control del `pase 49` **no se puede re-medir**. 🔧 **Hash
público + token en depósito fuera del repo público.** ⚠️ Y la contaminación
crece: **5 → 7 hits, 7 de 7 en KBs de esta flota, ésta incluida.**

**7. `no licenciable` ≠ `sin licencia`** (`T381`). 🔧 **Tercer estado en la sonda,
y la pregunta previa: ¿es el contenido COPYRIGHTABLE?**

**8. El canal de búsqueda sirve metadatos que el de recurso niega** (`T382`).
`repos/{owner}/{repo}` → **403**; `search/repositories q=repo:owner/name` → los
mismos campos. 🔧 **Prueba ambos y declara cuál respondió.**

**9. Primera puerta con la oferta del lado equivocado** (`T383`). 🔧 **La
intervención no es construir: es APUNTAR.**

### 🟢 Nominaciones para el `pase 51` y siguientes

El `pase 51` cambia de industria (`enterprise`, índice 11). Lo que sigue vale
**para quien vuelva a `energy`**; lo transversal se marca como tal.

1. 🥇🥇🥇 **TRANSVERSAL · LA FUENTE PRIMARIA SE BUSCA EN `search/code`, NO EN EL
   HOST OFICIAL.** 22 pases de `G49-1` se resolvieron con **una** consulta
   (`"<término> " "<nombre de la norma>"`) que devolvió cinco espejos. 📌 **Toda
   KB de esta flota con un hueco «sin fuente primaria» debe gastar ESA consulta
   antes de volver a declarar el hueco.** Y el precio es un `MirrorGate`:
   **procedencia antes que coincidencia**.
2. 🥇🥇🥇 **TRANSVERSAL · SELLA EL CANAL JUNTO AL NÚMERO.** `T371` (una
   predicción, una afirmación) reapareció **un día después, en otra KB, sobre
   otra magnitud**: `chicomoztoc` es 0 y 954 a la vez. **El defecto es
   sistémico.** 📌 **Ninguna cifra de esta flota debería publicarse sin el
   endpoint que la produjo en la misma línea.**
3. 🥇🥇 **TRANSVERSAL · ARREGLA EL DEPÓSITO DE CONTROLES.** La regla del `pase 49`
   (hash sí, token no) es correcta **y cortó la serie temporal**. 📌 **Hash en el
   repo público + token en depósito privado, o derivación con clave
   recomputable.** Sin eso, cada pase estrena control y no hay serie.
4. 🥇🥇 **`energy` · LA PUERTA Nº 24 SALE DE `G50-4` Y ESTÁ LIMPIA: EL PLAZO DE
   GUARDA DEL DATO MEDIDO, QUE ES OTRO EJE QUE EL DEL ASIENTO.** Este pase midió
   el **asiento** (§ 9 MaStRV: 3 / 24 / 6 meses) y **tropezó** con el **dato
   medido** (7 años en Irlanda, 5 en National Grid, 13 meses en contador, «precio
   + 2 años» en SPEN). **Son dos regímenes distintos sobre el mismo sujeto y esta
   KB los ha mezclado en una sola frase.** Vocabulario de arranque: `metering
   code`, `consumption data`, `price control period`, `half-hourly data`.
5. 🥇🥇 **`energy` · `G49-7` CUMPLE CUARTO PASE Y HAY QUE CAMBIAR DE MÉTODO.**
   Prometido tres veces por **ejecución** de `open-MaStR`, que esta flota **no
   hace** (política, 18 pases). 📌 **Nomínese como DESCARGA DEL VOLCADO + lector
   propio, y pídase el PERMISO DE RED para el host del volcado ANTES de empezar.
   Si no se concede, CIÉRRESE el hueco como no medible en este entorno** en vez
   de heredarlo un quinto pase.
6. 🥇 **`energy` · LEER LOS DOS `LICENSE` DE LOS ESPEJOS** (`G50-1`): 1.211 B en
   `bundestag/gesetze` y 677 B en `legalize-dev/legalize-de`. **Decide si el
   tercer estado `no licenciable` aplica al texto, al aparato, o a ambos.** Es
   una descarga y un `sha256`.
7. 🔵 **`energy` · Huecos abiertos y ya especificados**, por coste: **`G50-5`**
   (fecha de las órdenes FERC, dos fuentes en conflicto — **no citable**);
   **`G50-8`** (filtración de facturación en Brasil, sin verificar en primaria);
   **`G50-6`** (fechas del AI Act, heredado y **tercera KB** que lo registra);
   **`G50-2`** (normalizador MIT de `automotive` **no ejecutado** aquí: el ancla
   de 1.032 B no se confirma ni se niega); **`G50-7`** (China séptimo pase, India
   y Sudáfrica sin tocar); **`G49-2`** (Austria, segundo pase); **`G49-9`**
   (proveedor COMERCIAL de sincronización registral, **nadie lo ha buscado
   todavía y cambia la propuesta entera**).
8. 🔴 **TRANSVERSAL · EL CANAL TIENE SEIS MODOS DE FALLO** (`T368` + `T382`).
   Nuevo: **`REPO_FUERA_DE_ALCANCE`** (`repos/{owner}/{repo}` → 403 fuera de
   `gmilano/*`). Y **`HOST_NO_RESUELVE` se renombra a `HOST_NO_PERMITIDO`**
   (`R50-1`): el proxy dice literalmente *«this session's network settings don't
   allow this host»*. **Un `ENOTFOUND` era el síntoma, no la causa.**
9. 🔵 **`energy` · El ordinal local funciona.** `pase 50`, `compose/code/p50-*`,
   cero colisiones, cero `git clone` pagados. **Se mantiene.**

#### 🆕 Pase 28 (2026-12-02) — Global · el hogar protegido: **la capa que corta está ingenierizada y no se puede tomar; la que protege no está construida**

**El resultado transversal del pase, en una tabla:**

| Capa | Qué existe | Licenciamiento | ★ de referencia |
|---|---|---|---|
| **Actuación del corte** (DLMS/COSEM, *Disconnect Control*) | 121 repos, 5 lenguajes, familias maduras | **BUSL-1.1** (124 ★, *no OSS*) · **GPL-2.0** (×5) · **BSD-3** estancada desde 2024 · **Apache-2.0** (OSGP) | 124 / 139 / 41 / 120 |
| **Facturación y morosidad** | ERPNext + app de utilities | **AGPL-3.0 / GPL-3.0** | 75 |
| **Inscripción en prestaciones** | Code for America, GSA, NJ DOL | **MIT / BSD-3 / Apache-2.0 / CC0** ✅ | 48 / 30 / 19 / 14 / 7 |
| **Medición del problema** | Energy Justice Lab, LEAD/EEP | **SIN LICENCIA** (3 canales ∅) | 0 / 0 |
| **Deber: expediente del corte** | — | — | ❌ **0 repos, 4 regiones** |

**La asimetría nombrada:** el plano de acceso lingüístico tenía **sustrato permisivo y deber
vacío**. Este tiene **actuación madura pero no permisiva, y deber vacío**. Es decir: *lo que
ejecuta el corte está bien ingenierizado y mal licenciado; lo que impide el corte ilegal no
está escrito en ninguna región.* Y aquí **tampoco se puede culpar sólo a las licencias**: en la
capa del deber **nadie lo está construyendo** (0 ★, sin licencia, 4 regiones).

**El arbitraje de licencia que decide el engagement, idéntico en forma al de `LibreTranslate`
vs `argos-translate` del pase de educación:**

> Para hablar DLMS con un contador, la opción **más estrellada** (`u9n/dlms-cosem`, 124 ★) es
> **BUSL-1.1 y no es open source**; la que la API marca igual de ambigua (`epri-dev/DLMS-COSEM`,
> 41 ★) es **BSD-3-Clause**. **Mismo protocolo, veredictos opuestos, y las estrellas apuntan al
> equivocado.** Diferencia operativa: una se puede hostear y entregar a un cliente; la otra
> necesita revisión legal por engagement y puede estar vetada si el trabajo compite con el
> licenciante.

**La frontera, y es más dura que en los planos anteriores.** El deber no es «no cortar»: es
**no cortar sin haber ejecutado y PROBADO un procedimiento** (los ≥ 10 intentos de contacto y
la visita de bienestar de Ofgem; el plan de pagos alemán; la comprobación de moratoria
estadounidense). Alemania lo cuantifica: **≈ 4,6 M de avisos → 254.624 cortes, ratio ≈ 18 : 1**.
El agente puede priorizar, contactar, registrar el intento, detectar al hogar protegido,
proponer plan de pagos y **bloquear la orden de corte**; **una persona autorizada debe firmar
la desconexión**. El entregable es el **registro de gobernanza de la desconexión**: intentos de
contacto con sello de tiempo, resultado de la visita de bienestar, comprobación de vulnerabilidad
contra el padrón, plan de pagos ofrecido y respuesta, autorizador nombrado, y —la pieza que
nadie tiene— **el evento de auto-desconexión del prepago**, que no es una decisión y por eso no
aparece en ningún contador estatutario.

**Y la asimetría de poder del plano, que conviene decir explícitamente:** este es el primer
plano de la serie donde el sujeto protegido **no es el cliente de Globant**. La utility paga el
proyecto; el hogar protegido es quien soporta el error. Un sistema que optimice *recuperación de
deuda* y uno que optimice *cumplimiento del deber de protección* **comparten casi todo el
código y tienen funciones objetivo opuestas**. Las 1.925 instalaciones indebidas de prepago que
Ofgem halló en 2026 son el resultado medido de resolver esa tensión en la dirección equivocada.
**Por eso la autorización humana y el registro inmutable no son adornos de la receta: son su
razón de ser.**


### Pase 25 (2026-11-30) — ACV y huella de carbono: la pregunta de compra no es «¿es open source?» sino **«¿qué capa es abierta?»**

**Tres organizaciones del mismo plano, las tres «abiertas», y ninguna abre lo mismo.** Tabla de
decisión construida con licencias **leídas en bytes del archivo**, no de la API:

| Capa | openLCA / GreenDelta (DE) | PACT / WBCSD (CH) | TianGong / Tsinghua (CN) | Brightway (CH/DE) |
|---|---|---|---|---|
| Especificación / esquema | ✅ **CC0-1.0** | 🔴 **licencia propia, no comercial** | ✅ **MIT** | — |
| Código / implementación | ⚠️ **MPL-2.0** (copyleft por archivo) | ✅ **MIT** | ✅ **MIT** | ✅ **BSD-3** |
| Motor de cálculo | ⚠️ **MPL-2.0** | — | 🔴 **sin licencia** | ✅ **BSD-3** |
| Datos de inventario | ⚠️ **CC-BY-SA-4.0** + Nexus de pago | — (datos del emisor) | ✅ **MIT** | 🔴 **ecoinvent, de pago** |
| GUI | ⚠️ MPL-2.0 | — | ✅ MIT | ⚠️ **LGPL-3.0** (`activity-browser`) |
| Capa agéntica | — | — | 🔴 **`agent-skills` sin licencia** | — |

**Lecturas que esta tabla permite y que una etiqueta «open source» no permitiría:**

1. **La ruta 100 % permisiva y redistribuible existe, y es una sola:** `brightway25` + `premise` +
   la suite del **PSI** + `lca_algebraic` (todo BSD-2/BSD-3/MIT) — **pero su dato de referencia
   (ecoinvent) es de pago**. Lo abierto es el cálculo; lo que cuesta es el inventario.
2. **La única combinación donde el dato *también* es permisivo es TianGong (MIT)** — y a cambio el
   *solver* y el plano de gobierno no tienen licencia. **No existe, hoy, la opción
   permisiva-de-punta-a-punta con dato incluido.**
3. **PACT invierte la expectativa:** el consorcio publica sus **implementaciones en MIT** y
   **restringe la norma**. El código se toma; el documento normativo **se enlaza, no se empaqueta**.
4. **El copyleft está sistemáticamente en la GUI** (T129), que es la capa que un producto no
   necesita redistribuir. **Es la restricción más fácil de cumplir del plano.**

🔴 **El patrón «herramienta permisiva, registro restringido» llega a su quinta aparición y por
primera vez el mecanismo de cobro es software abierto:**
[`GreenDelta/olca-license`](https://github.com/GreenDelta/olca-license) (MPL-2.0) es
*«a data library licensing framework for openLCA»* — el proveedor de la herramienta **escribe,
mantiene y publica abiertamente el componente que hace cumplir el licenciamiento de los datos de
pago**.

**La asimetría regulatoria global, en una línea:** el régimen **obligatorio** más duro del plano
(**CBAM**, exigible desde 2026-01-01) tiene **33 repos, techo 3★ y casi ninguno con licencia**;
el régimen **voluntario** de industria (**PACT**) tiene especificación versionada, servicios de
conformidad y de directorio **en MIT y con push de hoy**. **El código abierto siguió al consenso
de industria, no a la obligación legal** — y eso localiza la partida facturable: donde hay fecha
legal y no hay código.

> Sección añadida en el pase 23 (2026-11-30) para **completar el vocabulario cerrado de cinco
> regiones**. Hasta este pase, `## Opportunities by region` tenía cuatro subsecciones (North
> America, EMEA, APAC, LATAM) y ninguna `Global`, de modo que los hallazgos que no pertenecen a una
> región no tenían dónde ir y acababan dispersos por el documento.

#### La física marina abierta es un bien **global y de origen concentrado**

A diferencia del plano de siniestros de automoción (p971), donde tres proveedores propietarios
ocupaban la capa de aplicación en las cuatro regiones, aquí **la capa cara es abierta** — pero su
**origen está concentrado en un puñado de instituciones públicas**:

| Origen | Piezas | Licencia | Alcance de uso |
|---|---|---|---|
| Laboratorios estadounidenses (`NLRWindSystems`, `NatLabRockies`, `sandialabs`) | WISDEM, WEIS, RAFT, MoorPy, ORBIT, WOMBAT, WAVES, pyHAMS, Ard, FAD-Toolset, pCrunch, oso-airfoils | **Apache-2.0 / BSD-3** | Global |
| Academia europea | `capytaine` (reescritura de Nemoh, ECN Francia) | **Apache-2.0** | Global |
| Academia coreana | `CableDyn`, `pyBModes` (Universidad de Inha) | **Apache-2.0** | Global |
| Consorcio DOE (NREL + Sandia + PNNL) | MHKiT-Python / MHKiT-MATLAB | **BSD-3** | Global |

**La consecuencia estratégica, y es la contraria a la de p971:** la decisión de plataforma **sí es
independiente de la región** — el mismo stack permisivo sirve en las cuatro. Lo que **varía por
región no es el software sino el régimen**: litigio en NA, soberanía y subasta en EMEA, despliegue
real de flotante en APAC, marco sin industria en LATAM.

**El riesgo global que conviene nombrar:** esa concentración de origen es un **punto único de
dependencia política**. El stack marino abierto lo financia mayoritariamente el presupuesto público
de un país cuyo ejecutivo, en 2026, está retirando activamente el apoyo a la eólica marina (ver la
sección de North America). Las licencias Apache-2.0 y BSD-3 ya concedidas **son irrevocables** y
eso protege lo publicado; lo que no está garantizado es el **mantenimiento futuro**. La mitigación
es la de siempre y hay que escribirla en la propuesta: **fijar versión (*pin*), espejar el
repositorio y presupuestar el mantenimiento como propio**, no asumirlo como externo y gratuito.

#### El contexto global de IA y energía, que atraviesa todas las regiones

- La **AIE** describe una carrera por electricidad, conexión de red, capacidad de fabricación, chips
  y capital en toda la cadena de la IA, con escasez de **memoria de alto ancho de banda** que espera
  persistente.
- **NERC** (NA) trata la IA como **herramienta de apoyo a la decisión, no como operador autónomo**
  — criterio coherente con la frontera que esta KB traza en todas sus recetas.
- Barreras repetidas en todas las regiones: **ciberseguridad, disponibilidad de datos y falta de
  talento**; además de **deuda técnica y de datos** en las utilities.
- ⚠️ Las cifras de tamaño de mercado siguen sin concordar entre fuentes: ver la sección
  *Tamaño de mercado: la dispersión es el dato*. **No se adopta un número único.**

### Actualización del pase 24 (2026-11-30) — Global · el gradiente de licencia de este plano, y qué se puede vender con él

**Resumen del plano en una tabla de decisión de compra.** Las tres capas no tienen la misma
libertad, y eso decide la arquitectura antes que cualquier criterio técnico:

| Capa | Ejemplos medidos | Licencia dominante | ¿Distribuible al cliente? |
|------|------------------|--------------------|---------------------------|
| **Propiedades y física** | `CoolProp` 1.134★, `thermo` 804★, `fluids` 472★, `chemicals` 320★, `ht` 266★ | **MIT** | **Sí, sin condiciones prácticas** |
| **Cinética y optimización de flowsheet** | `Cantera` 894★, `IDAES` 363★, `biosteam` 282★ | **BSD-3 / NCSA** | **Sí**, con atribución y no-endoso |
| **Procesos de gas natural** | `neqsim` 177★ + bindings | **Apache-2.0** | **Sí**, con aviso de cambios y cláusula de patentes |
| **Simulador completo con GUI** | `DWSIM` 548★ (+183 +65) | **GPL-3.0** | **No enlazable** — se aísla por proceso |
| **Librerías de planta certificables** | `Metroscope` 38★ | **Modelica License 2**, no OSI | **No sin negociar** (tercera categoría de T106) |
| **Capa agéntica** | `PID-to-Knowledge-Graph` 487★ | **MIT** | **Sí** — y es el único eslabón agéntico fuerte |

🔴 **LA CONCLUSIÓN DE COMPRA, Y ES LO CONTRARIO DE LO QUE ESTA KB ENCONTRÓ EN EL PASE 11 DE RETAIL:**
allí «lo que se puede construir no puede almacenar nada, y lo que almacena todo no se puede
construir encima». **Aquí la ruta completa de cálculo es permisiva de punta a punta** — propiedades,
cinética, optimización y el agente de ingesta — **y lo único copyleft es la interfaz gráfica**, que
es justamente la parte que un engagement no necesita redistribuir. **Es el gradiente de licencia más
favorable que esta KB ha medido en 24 pases.**

**Lo que falta es la capa de dominio intermedia** (T122): el modelo de la unidad concreta, la
función objetivo del refinador y el expediente que pide el regulador. No hay incumbente abierto en
esa capa y es donde se factura.

**El contexto macro que paga todo esto, reconfirmado y sin número único:** la tesis central de la KB
—la red eléctrica como cuello de botella de la IA— sigue dominando la conversación del sector
(EIA: consumo eléctrico de EE. UU. de 4.195 TWh en 2025 a **4.268 TWh en 2026** y **4.391 TWh en
2027**; IEA: escasez simultánea de electricidad, conexiones, capacidad de fabricación, chips y
capital). Para **este** plano el efecto es indirecto pero real: la petroquímica compite por la misma
electricidad y el mismo capital, y L.E.K. vuelve a medir que **la adopción de IA en energía es
mayor en funciones analíticas que en automatización de campo** — sexta confirmación independiente,
y esta capa es analítica.



#### Pase 29 (2026-12-03) — LATAM · almacenamiento geológico: **Brasil tiene el decreto en vigor y la garantía financiera es la pieza vendible; el resto de la región es hueco declarado**

**Brasil, y es lo más accionable del plano en LATAM.** El **Decreto 13.095/2026**,
publicado el **13 de agosto de 2026**, reglamenta las disposiciones de CCS de la
**Ley 14.993/2024** («Combustible del Futuro»). Capturar, transportar por ducto y
almacenar geológicamente CO2 **depende de autorización de la ANP**, estructurada
en dos fases: **investigación y evaluación**, y **operación de almacenamiento**.
La ANP fija condiciones técnicas y el procedimiento de autorización, regulación,
fiscalización y **cierre**, y **puede exigir garantías financieras para todas las
etapas, incluidos desmantelamiento y monitoreo**. Enumera de forma no exhaustiva
BECCS, BECCUS, CCS, CCUS, DACCS y DACCUS. **La autorización de la ANP no exime
del licenciamiento ambiental.**

**La pieza vendible, y es financiera antes que técnica.** Una **garantía
financiera exigible que cubre el monitoreo post-cierre** depende del modelo de
pluma y de su incertidumbre: cuanto peor acotada la pluma, mayor la garantía.
Eso convierte la calibración del modelo en **una partida de balance**. Es el
mismo mecanismo que esta KB encontró en retail (una fórmula sobre datos
transaccionales es la parte que se vuelve código) aplicado a geología.

⚠️ **ESTADO, SIN ADORNAR:** la ANP **sigue desarrollando la reglamentación de
detalle**, así que hoy se vende **preparación de expediente y método de cálculo**,
no cumplimiento de un reglamento final. Brasil avanza el **primer proyecto
comercial de CCS de Sudamérica** por la vía etanol-a-CCS.

**El resto de la región: HUECO DECLARADO, NO POCA ACTIVIDAD.**

| País | Estado medido | Naturaleza del hallazgo |
| --- | --- | --- |
| México | La Ley de Planeación y Transición Energética **reconoce** el CCS (art. III fr. XXVI); **sin proyectos CCUS a gran escala**; actividad medida a nivel **estatal** (impuesto al carbono y compensaciones de Colima) | Marco de reconocimiento, no de permiso |
| Argentina | **Sin marco legal específico** para almacenamiento permanente de CO2 y **sin instalaciones comerciales**, pese a cuencas sedimentarias con potencial a gran escala | Ausencia confirmada por fuente |
| Colombia | No localicé regulación de almacenamiento geológico; estaba **cerrando reglas de su ETS** antes de publicar decretos de implementación | **Hueco de mi cobertura** |
| Chile | Sólo aparece trabajo de reglas operativas del **Artículo 6** — que es **mercado de carbono, NO almacenamiento geológico** | **No presentarlo como CCS** |

**Contexto de demanda regional.** ~**2.340 MW** de capacidad instalada de centros
de datos a inicios de 2026, creciendo **15–20 % anual**, y el límite es la
**capacidad de suministro y red**, no la demanda. La región genera cerca del
**70 %** de su electricidad con fuentes limpias, por encima de la media global.
Eletrobras trabaja con C3.ai para monitorear y responder a fallos de red en
tiempo real; Chile usa IA para despacho y pronóstico de irradiancia solar. OLADE
identifica como brechas regionales: **redes, regulación, talento especializado,
conectividad y sostenibilidad**. ⚠️ Cifras indicativas de prensa sectorial y
consultoras.

**CAPA ABIERTA MEDIDA EN LATAM: CERO REPOSITORIOS on-plane.** Brasil tiene el
decreto más completo de la región y **ni un repositorio**. Nótese el contraste
con el pase 28, donde LATAM sí tenía artefacto (un repo MIT de una persona para
pobreza energética): **aquí no hay ni eso**.

#### 🆕 Pase 31 (2026-12-04) — Global · el punto de recarga como punto de venta: **tres deberes, cuatro regiones, una sola región con software — y el cero de productores está medido, no supuesto**

**El plano en una tabla.** Las tres capas del deber probatorio, por región, con lo medido hoy:

| | **Disponibilidad** (uptime) | **Precio** (transparencia) | **Medida** (metrología del kWh) | **Software abierto de la región** |
|---|---|---|---|---|
| **North America** | ✅ **>97 %/puerto**, 23 CFR 680; + CEC California | ✅ precio por kWh transparente (NEVI) | ❌ sin régimen de firma | **0** piezas |
| **EMEA** | ⚠️ sólo vía financiación pública | ✅ **AFIR art. 5**, ≥50 kW por kWh, pre-sesión | ✅ **Eichrecht: valor firmado** (único del mundo) | **14** piezas |
| **APAC** | ⚠️ India: *downtime* trimestral (98 % no verificado) | ⚠️ India: techo tarifario ₹3,5/₹12 | ❌ China regula **eficiencia** (GB 46519-2025), no medida | **1**, y está **vacía** (`size=0`) |
| **LATAM** | ❌ ninguno | ❌ **precio libre** | ❌ **exento** (Portaria 148/2022); reglamento **en redacción** | **0** piezas |

**La regularidad que atraviesa las cuatro regiones, y es el hallazgo de fondo del pase: EL
SOFTWARE ABIERTO DE UN DEBER PROBATORIO APARECE DONDE EL DEBER EXIGE UN ARTEFACTO VERIFICABLE POR
EL CLIENTE, NO DONDE EXIGE UN NÚMERO REPORTADO AL REGULADOR.** EEUU exige un **número** (>97 %) y
produjo **cero** repos. Alemania exige un **artefacto que el conductor pueda verificar él mismo**
(el valor firmado, más una software de transparencia para comprobarlo) y produjo **catorce**,
incluida una familia de siete mantenida el mismo día. **La diferencia no es el tamaño del mercado
ni el PIB: es quién es el verificador.** Cuando el verificador es el regulador, basta una hoja de
cálculo interna y el software se queda privado. **Cuando el verificador es el cliente final, hace
falta una herramienta distribuible — y eso es lo que se abre.**

Esto **refina** T37 («las cuatro regiones convergieron en el mismo instrumento: acceso
condicional») con un segundo eje: **no es sólo si hay deber, es a quién se le debe la prueba.**

**El cero de productores, medido en cinco consultas y no inferido.** `23 CFR 680` → **0**;
`charger uptime exclusion outage` → **0**; `AFIR compliance report` → **0**;
`uptime excluded downtime EV` → **0**; `NEVI reporting` → 3, de los que **2 son substring**
(`nevigator`, `St_Kitts_Nevis`) y el único real **analiza** la brecha en vez de producir el
informe. **Doce piezas LEEN, FIRMAN y VERIFICAN el dato; ninguna PRESENTA el expediente.** Es la
misma forma de hueco que el pase 24 de automotive encontró en el Part 573 (doce repos leen
registros de recall, ninguno presenta un informe): **segunda instancia de la clase «hay lectores,
no hay declarantes», ahora en energía.**

**El gradiente de licencia, global y decisorio.** La **norma** del plano (OCMF) **no tiene
licencia**; el **cálculo del precio** (`ocpi-tariffs`, 40★, la segunda pieza más estrellada)
**no tiene licencia**; la **verificación completa** (Chargy ×7) es **AGPL-3.0**; lo **permisivo
son parsers** (MIT ×6, Apache ×2, dual MIT-OR-Apache ×2). **Las dos piezas sin licencia son las
dos que un entregable necesita obligatoriamente**, y eso se resuelve antes de firmar, no después.

**Contexto macro de IA y energía que atraviesa el plano.** La **IEA** describe una carrera por
electricidad, conexiones de red, capacidad de fabricación y chips a lo largo de toda la cadena de
valor de la IA, con escasez de memoria de alto ancho de banda. La **EIA** proyecta el consumo
eléctrico estadounidense subiendo de **4.195 TWh en 2025** a **4.268 TWh en 2026** y **4.391 TWh
en 2027**. La **NERC** proyecta **+224 GW** de pico de verano en Norteamérica en la próxima década
(cifra que llega vía columna de opinión: se marca). Encuestas de sector (ADNOC/XRG/Microsoft,
~400 directivos) sitúan la IA pasando de experimentación a uso cotidiano con retornos tangibles,
mientras **BizTech** señala **deuda técnica y de datos** en las utilities como freno, y **BRG**
añade ciberseguridad, disponibilidad de datos y falta de talento. **Para este plano concreto, la
lectura útil es que la deuda de datos es exactamente el obstáculo: un uptime defendible por puerto
con doce meses de historia y exclusiones probadas es un problema de datos, no de modelo.**

**Hueco de canal, decimocuarto pase consecutivo de la flota sin texto regulatorio primario.**
Todo lo regulatorio de este pase (23 CFR 680 y su cadencia, art. 5 de AFIR, Eichrecht,
GB 46519-2025, directrices del MoP indio, Portaria 148/2022, Hora Certa, CP 033/2026) es
**fragmento de búsqueda con fuente nombrada**, y **NO lectura de bytes del texto oficial**: el
eCFR, EUR-Lex y los portales de Inmetro/ANEEL/NEA no se abrieron en este pase. **No se presenta
como byte-read.** El control positivo (`raw.githubusercontent.com`, HTTP 200) y el control
negativo (`curl -sI github.com` → 403 **tanto para un repo que existe como para uno inventado**)
sí se corrieron, y acotan exactamente qué está verificado y qué no.

#### 🆕 Pase 32 (2026-12-05) — Global · el certificado energético del edificio: **siete regímenes con deber y cero implementación abierta; la única jurisdicción sin deber tiene todo el software, y la variable medida es el ESQUEMA**

**El resultado transversal del pase, en una tabla, y es la evidencia de T162:**

| Jurisdicción | Deber de certificado | Canal de datos abierto | Esquema publicado | Oferta abierta medida |
|---|---|---|---|---|
| 🇪🇺 **UE-27** | **sí** — art. 22 EPBD, plazo **29-05-2026 vencido**; **infracción contra los 27 el 15-07-2026** | no (las bases no existen) | **no** | **CERO** |
| 🇬🇧 **Reino Unido** | **sí** | ***sí — el mejor del mundo***: ~23-30 M certificados, volcado ~5,6 GB, API, OGL v3.0 | **no** | **10 repos, máximo 7 ★** |
| 🇨🇱 **Chile** | **sí** — CEV obligatoria **05-10-2025**, puerta en la DOM | no | **no** | **3 repos, 0 con ≥10 ★** |
| 🇧🇷 **Brasil** | **sí** — Res. CGIEE **4/2025**, dos ENCE, multa hasta **R$ 1,5 M** | no | **no** | ***CERO: la consulta no devuelve nada*** |
| 🇦🇺 **Australia** | **sí** — CBD, oficinas **≥1.000 m²** | no | **no** | **CERO del plano** (`NABERS` = 718 repos, ninguno) |
| 🇯🇵 **Japón** | **parcial** — BELS desde 2014; art. 7 es **努力義務** | no | **no** | **CERO** |
| 🇮🇳 **India** | **sí** en comercial (ECBC); ECSBC en borrador | no | **no** | **CERO del registro** |
| 🇺🇸 **EEUU** | 🔴 ***NINGUNO a escala federal*** | no hay registro nacional | ***sí: `HPXML`*** | ***70 ★ / 44 ★ / 13 ★ / 9 ★ / 4 ★ + 134 ★ agénticos*** |

> ***!!! LAS SIETE FILAS CON DEBER TIENEN CERO O CASI CERO. LA ÚNICA FILA SIN DEBER NINGUNO TIENE
> TODA LA OFERTA DEL PLANO. Y EL REINO UNIDO FALSA LA HIPÓTESIS DEL CANAL POR SÍ SOLO: TIENE EL
> MEJOR CANAL ABIERTO DEL MUNDO EN ESTE PLANO —TREINTA MILLONES DE CERTIFICADOS CON API Y
> LICENCIA ABIERTA— Y SU OFERTA SON DIEZ REPOS DE MENOS DE 8 ★, CUATRO DE ELLOS ARCHIVADOS Y
> CINCO SIN LICENCIA. !!!***
>
> ==> **UN DEBER LEGAL CREA EXPEDIENTES; UN CANAL ABIERTO CREA CONSULTAS; SÓLO UN ESQUEMA
> PUBLICADO CREA SOFTWARE.** Esto **refina N144** del pase 25 de `automotive` («la oferta sigue
> al canal, no al deber» — aquí el canal existe y no produjo oferta) y **promueve a dominante la
> regla de `technology` 22** («sin esquema no hay código»). **Para un regulador, la conclusión
> es operativa y barata: especificar el esquema de intercambio vale más que ordenar el registro.
> La EPBD ordenó veintisiete registros y no ordenó ningún esquema.**
>
> ⚠️ **Cautela de atribución, declarada:** la oferta norteamericana **es institucional, no de
> mercado** — `NatLabRockies`, `LBNL`, `hes-pnnl`, Recursos Naturales Canadá. **El esquema creó
> el software; quien lo escribió cobra de presupuesto público.** Es la regla **T47** de esta KB
> otra vez.

**Riesgo de licencia global del plano, y es peor de lo habitual** (todo leído por bytes,
23 ficheros con sha256 y control positivo canónico exacto): **el esquema del que depende todo,
`hpxmlwg/hpxml` (44 ★), NO TIENE LICENCIA** — segundo pase consecutivo de esta KB en que la
especificación normativa de un plano es un repo muy estrellado y sin concesión (T169). **El
artefacto agéntico más importante, `LBNL-ETA/EnergyPlus-MCP` (134 ★), tiene licencia bespoke**
(`License.txt` 2.474 B `107827bf9e23`, **no es SPDX**) — y vive en un nombre de fichero que una
lista de sondeo corta no prueba. **Y cinco repos de una misma organización declaran dos titulares
corporativos distintos entre hermanos del mismo stack** (T164). **La única pieza permisiva limpia
de toda la capa del esquema es `NatLabRockies/hpxml_version_translator` (BSD-3-Clause).**

**Contaminación de corpus que afecta a TODAS las regiones y a todos los planos futuros**
(T163): el servidor MCP que parecía el hallazgo del pase —`pipeworx-io/mcp-uk-epc`, MIT, el único
MCP del mundo para el registro británico— es **una celda de una granja de 2.172 repositorios**
que emite un MCP por fuente de datos pública del planeta, ~20 KB cada uno, creados en ráfagas de
un día, autodescritos `fleet #NNNN`. **Detector: nº de repos del propietario + agrupamiento de
`created_at` + `size` de 20-22 KB.** ==> **La capa agéntica sobre registros de certificados es
CERO, no uno — y el cero sólo aparece tras desmontar dos granjas.**

**Posicionamiento.** La jugada global no es por región, es **el puente**: **quien publique el
esquema de intercambio que conecte `HPXML` con el expediente del art. 22 europeo vende en las
dos regiones a la vez**, y de paso en Chile y Brasil, cuyos deberes piden exactamente el mismo
expediente con otra carátula. **Lo que ninguna región tiene hoy es la pieza que convierte un
certificado CALCULADO en un certificado VERIFICADO, y existe, permisiva, sin usar para esto:
`OpenStudio-HPXML-Calibration` calibra el modelo contra facturas reales.** Ese cable es el
producto (Recetas 105-109).


#### 🆕 Pase 33 (2026-12-05) — Global · el ahorro como acto certificado: **siete esquemas con deber vigente, unidad definida y registro operativo; implementación abierta de cualquiera de los siete: NINGUNA — y el software vive en la única región que está derogando el deber**

**El mapa en una tabla.**

| Región | Dirección del deber en 2026 | Instrumento | Oferta abierta en plano |
|---|---|---|---|
| **EMEA** | ⬆️ **sube** (Art. 8 al 1,5 % en 2026-2027; Francia +35 %; Italia a 2030) | **título negociable** (CEE, TEE, CAE) con precio público | **0** |
| **North America** | ⬇️ **baja** (Arizona 4-0, 2026-07-08; FL/IN/OH de hecho; NH/OH/IA derogado) | sin deber federal; EERS estatal en retirada | **todo** (245 / 59 / 52 / 26 ★) |
| **Reino Unido** | ⬇️ **se desmantela** (sin ECO5; ECO4 hasta 2026-12-31; sucesor = subvención) | pasa de obligación a **subvención** | **0** |
| **APAC** | ↔️ **se CONVIERTE** (India ESCert→CCC; Shanghái energía+GEI) | de energía a **carbono** | **0** |
| **LATAM** | ⬆️ **sube** (Chile: lista nominal 2026-08-07, SGE, SEC) | **obligación de capacidad**, sin título | **0** |

🥇 **Hallazgo global, y es la refinación de `T162` del pase anterior (ver `T172`): un esquema
publicado crea software sólo cuando especifica un CÓMPUTO SOBRE DATOS QUE EL OBLIGADO TIENE QUE
TENER.** Francia publica **221 fiches** —el catálogo tabulado más rico del mundo— y produce
**cero**; Estados Unidos no tiene deber nacional y publica un **método de cálculo sobre series de
contador**, y produce **todo**. **La búsqueda en tabla se resuelve en una hoja de cálculo; el
cómputo necesita un motor, y un motor es un repositorio.**

★★★ **Y la consecuencia comercial, que es lo contrario de lo que sugiere el instinto:** el
artefacto transportable **no** es el expediente de cumplimiento —que es local, cambia por decreto
y no existe en código— **sino el CÓMPUTO, que es universal y ya es permisivo**. El mismo
`opendsm`/`nmecr` se vende en Norteamérica como eficiencia operativa y en EMEA como cumplimiento
con plazo legal. **Un solo activo técnico, dos propuestas de valor, y la segunda tiene fecha.**

### 🔴 Huecos declarados del pase 33 (que no se confundan con cobertura)

- **Oriente Medio y África: no medidos en este plano.** La búsqueda regional devolvió
  exclusivamente material europeo y estadounidense.
- **Japón y Corea: no medido su régimen de obligación de ahorro** (省エネ法 / Top Runner y el
  equivalente coreano). Sí se midió su regulación de IA, que es otra cosa.
- **用能权交易 / 节能量交易 en China: consulta sin resultados.** No se puede afirmar si existe
  mercado de derechos de uso de energía o de cantidad ahorrada.
- **Diez mercados de LATAM sin medir** (México, Brasil, Colombia, Argentina, Perú, Uruguay,
  Paraguay, Ecuador, Bolivia, Venezuela, Centroamérica y Caribe).
- **Procedimientos de infracción por el art. 8 de la EED: no establecido.** La búsqueda no
  devolvió nada sobre ejecución; **se declara como no hallado, no como ausente** — a diferencia
  del pase 32, donde las 27 cartas de emplazamiento del EPBD **sí** tenían fecha.
- **Ningún texto normativo primario leído por bytes.** Decimosexta pasada consecutiva de la flota
  en esa condición (ver `T171` del pase 32): las referencias a BOE, *Journal officiel*, decretos
  MASE, resoluciones MINVU/SEC y documentos de la APN provienen de **resultados de búsqueda con
  fuente nombrada**, no de documentos descargados. **Lo que sí es de primera mano es la OFERTA:
  todas las métricas de repositorio, los 12 archivos de licencia leídos por bytes con `sha256`,
  los 23 `git ls-remote` con 2 controles negativos y el censo `grep -rwF` sobre esta KB.**

#### 🆕 Pase 34 (2026-12-06) — Global · la certificación de sostenibilidad del combustible: **siete regímenes con deber, un modelo de cadena de custodia que la física impone, y una oferta abierta que implementa el modelo contrario**

**El mapa del deber, en una línea por régimen.** **UE**: UDB obligatoria con base en el art. 28(2) y
(4) de la Directiva (UE) 2018/2001, el art. 18 del Reglamento de Ejecución (UE) 2022/996 y el art.
31a de la Directiva (UE) 2023/2413; esquemas voluntarios reconocidos (ISCC EU, ISCC EU RFNBO, ISCC
PLUS, ISCC CORSIA, REDcert, 2BSvs) que auditan. **España**: RD 611/2026 y SICCRE, en vigor 1-01-2027.
**EEUU**: RFS con 40 CFR 80 subparte M, auditor tercero registrado, QAP general y por vía, y plazos
de EMTS de 5 y 10 días hábiles; regla de estándares del 1-04-2026 que pasa el registro del auditor a
bienal. **Brasil**: RenovaBio, NEEA vía RenovaCalc, meta 2026 de 48,09 millones de CBIOs.
**Indonesia**: ESDM 3/2026, ISPO obligatoria, exigible 20-03-2027. **India**: **sin** deber de
certificación de intensidad de carbono en mercado interno. **Colombia / Argentina / Chile**:
recomendación, contradicción documental, o biomasa sólida.

🔴 **La ley transferible del pase, y es la más vendible de la serie de certificados: cuando la norma
exige BALANCE DE MASAS, la oferta abierta que aparece implementa *BOOK-AND-CLAIM*.** El modelo
obligatorio de cadena de custodia para RFNBO es el balance de masas y el *book-and-claim* no se
admite —esta KB lo escribió en el pase 30 y lo dejó como nota al pie—. Medida la oferta:
`ChenAtomicArchitect/OAC-Fuel-Vault` (MIT, 1.084 B, sha256 `491c72f01cc6`, *«liquidity protocol»*),
`ChenAtomicArchitect/OpenAeroCarbon` (*«decentralized settlement protocol»*) y `mrpejker/GreenWing`
(credenciales verificables, **sin fichero de licencia**, dormido desde 2023-02-20). **Las tres son
carteras transferibles.** ⇒ **El problema no es la escasez de software, es que el software disponible
está construido sobre la figura jurídica que la norma excluye. Para un cliente regulado, adoptar
cualquiera de los tres es empezar por una arquitectura inadmisible** (`T182`).

🧭 **Por qué la física obliga a esta arquitectura, y no es una preferencia de diseño.**

Las ocho reglas leídas de la única implementación real del plano (`namqi14/ISCC-Mass-Balancer`)
muestran que **tres** de ellas no se pueden expresar en un registro de certificados: el **período que
se cierra con aritmética** (`B ≥ C`, sin huecos, máximo 3 meses), el **arrastre limitado por el stock
FÍSICO** en ISCC EU frente a ilimitado en ISCC PLUS, y la **transferencia asimétrica** (sólo EU →
PLUS, nunca al revés). A ellas se suman el **ticket de báscula** como condición de entrada, la
**fusión por el MÁXIMO** del valor GEI y la **tolerancia del 0,5 %** entre stock contable y físico.
⇒ 🔵 **El certificado de este plano no se puede separar de la molécula, y por eso la vertical es un
software de BÁSCULA Y PERÍODO, no de cartera. Es el primer plano de la serie de certificados de esta
KB en que la unidad tiene masa** (`T190`).

🔵 **Quién tiene este plano.**

**Nadie, en abierto, y eso es literal.** Los números, medidos con `search/repositories`:
`mass balance biofuel` **GH:0**, `chain of custody biofuel` **GH:0**, `Union Database biofuels`
**GH:0**, `proof of sustainability biofuel` **GH:0**, `EMTS RIN reporting` **GH:0**, `LCFS carbon
intensity` **GH:0**, `ISCC EU` **GH:0**, `biomethane mass balance` **GH:0**, `GHG calculation
biofuel` **GH:0**, `voluntary scheme audit sustainability` **GH:0**; y donde hay algo es de una cifra:
`ISCC mass balance` **GH:1**, `biofuel certification` **GH:1**, `RED III compliance` **GH:2**,
`biofuel traceability` **GH:3**, `RenovaCalc` **GH:5**, `RenovaBio` **GH:10**. 🔴 **El techo de
estrellas de todo el plano es 1 ★ y es un homónimo** (`BrunaDewes/renovabio`, control de residuos
orgánicos). **Siete regímenes obligatorios, 16.513 certificados ISCC válidos en 134 países, y una
estrella.** El lado comercial sí existe y está cerrado: Bioledger (que pilotó la UDB con EWABA),
Noviqtech *Fuel Central* y FuelFWD — **ninguno abierto**.

🧱 **La frontera de licencia del plano, graduada y medida.**

**Tomable:** `hashgraph/guardian` (Apache-2.0, 11.351 B, sha256 `e10c8402588f`, 147 ★, 192 forks,
917.474 KB, push 2026-12-06) para el **flujo dMRV**, y los cuatro paquetes MIT de `alvarocoutinho`
(1.082 B / `3f321969bf16`) para **evaluación de política**. También permisivos pero laterales:
`sandialabs/BenSAF` (BSD-3-Clause, 1.515 B, `71db791d0d42`), `BasemEr/SAF_GNN` (MIT, 1.064 B,
`3920c2eb63c0`), `eteka/biojet-intel-node` (MIT, 1.062 B, `a4bf1ccf5517`).
**No tomable y hay que decirlo:** `namqi14/ISCC-Mass-Balancer` y `coteaibict/renovacalc`, **ambos
públicos y sin licencia** (ausencia comprobada 10/10 variantes cada uno), y `alvarocoutinho/PPGI-EA-FAPESP`
y `mrpejker/GreenWing`, sin fichero de licencia en la sonda de 6 variantes.
**Concesión NEGATIVA, el caso peor:** `GREET` prohíbe modificar y descompilar, y es no comercial
(`T183`). ⇒ **Única banda MIT de la pasada: 1.062 – 1.084 B, dentro de la banda histórica de la flota
(1.048 – 1.184). Controles positivos exactos en el mismo bucle: `rust-lang/rust` 1.068 B
`b71bd43a069c` y `apache/.github` 11.357 B `c71d239df917`.**

### 🔴 Huecos declarados del pase 34 (que no se confundan con cobertura)

- **Ningún texto normativo primario se descargó, y por decimoséptima pasada consecutiva es una
  restricción del entorno, no un descuido.** Las referencias al BOE (RD 611/2026), al *Federal
  Register* (2026-06275), al eCFR (40 CFR 80 subparte M), a los reglamentos de la UE (2018/2001,
  2022/996, 2023/2413), al ESDM 3/2026 indonesio, a las resoluciones de la ANP y a la Resolución
  40447 colombiana **provienen de resultados de búsqueda con fuente nombrada, no de documentos
  leídos**. Se nombra el instrumento y se dice que no se leyó.
- **`greet.anl.gov` no se descargó.** Los términos de licencia de GREET se citan desde la página de
  copyright tal como la devolvió la búsqueda; **el fichero de licencia no se leyó por bytes**, a
  diferencia de los 13 que sí.
- **El esquema de datos final del SICCRE no existe aún como texto leído:** la orden ministerial
  estaba en borrador a audiencia pública (alegaciones cerradas 15-09-2026).
- **El intervalo que sustituye a los 200 días** de visitas a agregadores en la regla del RFS de 2026
  **no se leyó**; se registra el cambio, no el número.
- **La propuesta india de certificación de intensidad de carbono** aparece truncada en el informe del
  USDA FAS y **no se pudo confirmar si fue adoptada**.
- **El nivel de mezcla de Indonesia (B40 frente a B50) queda en conflicto y NO se promedia.**
- **China, Japón, Corea del Sur, Australia y Nueva Zelanda: no medidos en este plano.** **África: una
  sola pieza (`eteka/biojet-intel-node`) y ningún régimen medido.**
- **El texto vigente de la Ley 21.499 chilena no se verificó**; la fuente disponible tiene varios años.
- **No se ejecutó código de terceros:** toda la lectura fue estática (`ls-remote`,
  `search/repositories`, `raw.githubusercontent.com`). `namqi14/ISCC-Mass-Balancer` **no se clonó ni
  se ejecutó**: sus ocho reglas se leyeron de su README, no se comprobaron contra su código.
- ⚠️ **Y el aviso de método heredado que se cumplió: `curl -sI https://github.com/...` devuelve 403
  para todo a través del proxy de esta sesión, así que la instrucción literal del encargo
  («verificar cada URL con `curl -sI`; un 404 no es un hallazgo») NO verifica nada aquí.** Se
  sustituyó por **`git ls-remote` + `search/repositories` + `raw.githubusercontent.com`**, con **2
  controles negativos inventados que salieron correctamente muertos**.

#### 🆕 Pase 35 (2026-12-07) — Global · la etiqueta energética del producto: **el QR de la etiqueta se convirtió en el mecanismo de acceso universal en CUATRO regiones, y la convergencia es de CANAL, no de contenido**

**La medición transversal del pase, y es la que se lleva a una propuesta.** Cuatro jurisdicciones
llegaron, por caminos independientes y en el mismo año, a **poner un código legible por máquina en
la etiqueta que apunta a un registro**:

| Región | Registro | Acceso de máquina | Estado del QR | Obligación |
|---|---|---|---|---|
| **EMEA** | EPREL | **API pública con clave y T&C revocables** | ya en la etiqueta; la propuesta de 2026-06-24 lo refuerza y hace la ficha **sólo electrónica** | **obligatoria** (2017/1369) |
| **LATAM** (BR) | Registro de producto del Inmetro | **no hay API**; QR para consulta humana en tiempo real | **obligatorio** para lámparas/luminarias LED desde **2026-05-05** | **obligatoria** (ENCE) |
| **APAC** (IN) | BEE | **no medido** | **trazabilidad por QR** en las *Appliance Labelling & Compliance Regulations, 2026* | **obligatoria** desde **2026-01-01** |
| **North America** | `data.energystar.gov` | **datos abiertos, CSV/XML/API, diario** | **sin QR** | **voluntaria** (ENERGY STAR) |

⇒ **La convergencia es de CANAL y la divergencia es de CONTENIDO.** Todo el mundo está poniendo el
mismo tubo —etiqueta → identificador → registro— y **nadie está armonizando la semántica de lo que
hay dentro**: las clases energéticas, los métodos de ensayo y los umbrales siguen siendo nacionales,
y la India acaba de mover los suyos **10-14 %** mientras China reemplazaba el catálogo entero.
**Para un fabricante global eso significa un modelo, N inscripciones, N semánticas y un solo QR por
unidad.** Ésa es la partida facturable, y no la cubre ningún repositorio: **el puente entre dos
registros cualesquiera está medido a 0.**

**Lo que esto le dice a un estudio, en orden de certeza:**
1. 🟢 **Medido y seguro**: la capa de **acceso** europea es permisiva y completa (4 piezas MIT que
   cubren de la API al SVG). Se arranca ahí, no desde cero.
2. 🟢 **Medido**: la capa **agéntica es cero en las cinco regiones** (`EPREL mcp` 0, `EPREL agent` 0,
   `ecodesign agent` 0, y los 7 falsos positivos de `energy label agent` atribuidos uno por uno).
   Es un hueco real, no un hueco de vocabulario.
3. 🔴 **Medido y es el riesgo**: el acceso europeo es **revocable por contrato**. Cualquier producto
   que dependa de él necesita plan de contingencia **antes** de firmar, no después (`Receta 122`).
4. 🔴 **Medido y es el riesgo de sustrato**: la vertical natural (el PIM) es **no tomable** —
   Pimcore es **propietario por omisión** (POCL, 24.927 B `dd801206d504`) y Akeneo **no tiene
   licencia localizable en `main`**. El PIM se trata como consumidor externo, nunca como base.
5. ⚠️ **No medido, y se declara**: ningún dato de **tamaño de mercado** de este plano se localizó en
   fuente reutilizable. **No hay cifra de mercado en esta sección a propósito**, y esta KB prefiere
   decirlo a copiar una de una casa de market-research de las que ya marcó como débiles en el
   pase 34.

**La asimetría que hace vendible el plano.** En los catorce planos anteriores esta KB encontró
siempre la misma forma: **deber con fecha + cero software**. Aquí la forma es nueva y es mejor: **35
repositorios reales, 12 con licencia permisiva leída por bytes, techo de 5 ★ y ningún producto.**
⇒ **Las piezas existen y el ensamblaje no**, que es literalmente `T122` — con la diferencia de que
esta vez las piezas son **de terceros y están licenciadas**, así que el ensamblaje empieza con
ventaja en vez de con un `git init`.


#### 🆕 Pase 36 (2026-12-07) — Global · el acceso al dato de consumo: **el MECANISMO convergió en las cuatro regiones (autorización delegada revocable) y el OBLIGADO divergió — y es el obligado lo que hay que medir antes de vender**

| Región | Instrumento | Obligado que debe ENTREGAR | Quién puede REVOCAR | Oferta abierta |
|---|---|---|---|---|
| **North America** | NAESB REQ.21 ESPI v3.3 (**estatal**, sin deber federal) | **cada utility**, una por una | el titular, vía OAuth de la utility | 129 repos, techo 40 ★; ref. **archivada** |
| **EMEA** | Regl. (UE) **2023/1162** | `Metered Data Administrator` | el titular, vía **`Permission Administrator`** (rol dedicado) | 🔴 **0** en el rol; bypass `dsmr` 446 |
| **APAC** | CDR, Parte IVD CCA 2010 (vivo desde **nov-2022**) + Rule 2025 No.12 | **comercializador** (AEMO es custodio secundario y **no puede responder**) | el titular, vía acreditación CDR | **1** repo; el del Estado **archivado** |
| **LATAM** | ANEEL **REN 1.175/2026** (DOU **2026-11-04**) | distribuidoras **y** comercializadoras | el titular, por plazo determinado y revocable | **2** repos (el deber aún no vence) |

★★ **La convergencia es de MECANISMO: las cuatro regiones eligieron la misma forma —autorización
delegada, otorgada por el titular, acotada en alcance y plazo, y revocable.** Es, en los cuatro
casos, OAuth o su equivalente institucional. **Esto es reutilizable: el patrón de consentimiento se
diseña UNA vez.**

🔴 **La divergencia es de OBLIGADO, y no es reutilizable en absoluto.** El que debe entregar es una
utility en EE. UU., un administrador de datos medidos en la UE, un comercializador en Australia y
una distribuidora **o** comercializadora en Brasil. ⇒ **REGLA DE ALCANCE: el *connector* se escribe
una vez por OBLIGADO, no por región ni por país.** En EE. UU. eso significa **una vez por utility**,
que es el motivo medible de que su censo esté plano y bajo.

★★★ **Y la asimetría central del plano, que es la que hay que llevar a una conversación de cliente:**

| | Canal sancionado | Bypass (puerto local) |
|---|---|---|
| Censo | 129 | **653** |
| Techo ★ | 40 ★ | **499 ★** |
| Licencia del techo | Apache-2.0 ✅ | 🔴 CC BY-NC / Fair Source (tope 5 usuarios) ❌ |
| Estado de la referencia | **archivada** | vivo (push de hoy y ayer) |
| Dónde está lo tomable | documentación y Apache-2.0 sin comunidad | 🟢 **el PARSER: 7 de 9 MIT/Apache, 29–133 ★** |

⇒ **El deber produjo un canal correcto, licenciado y muerto; la ausencia de deber produjo un
ecosistema vivo, grande y cerrado en su cumbre. Lo único vivo *y* tomable está en el medio de la
distribución del bypass.** (`T207`, `T210`, `T212`.)

⚠️ **Y la advertencia comercial que se deriva: el bypass NO es sustituto del canal sancionado para un
cliente institucional.** Leer el puerto P1 requiere presencia física en el domicilio y el
consentimiento operativo del titular, no sirve para una cartera, y no produce el rastro de
auditoría que una comisión estatal o la ANEEL van a pedir. **El bypass es donde está el código; el
canal sancionado es donde está el cliente.** Ese desalineamiento ES la oportunidad.

### 🔴 Huecos declarados del pase 36 (que no se confundan con cobertura)

Se declaran para que no se lean como medidos. **Un hueco informado es información; el silencio parece
cobertura.**

1. 🔴 **La fecha de aplicación del Reglamento (UE) 2023/1162 NO está medida.** `eur-lex.europa.eu`
   devuelve **403 del proxy** desde este entorno (cuarta confirmación de `N143`; `unece.org` sigue
   igual). Roles y cadena de revocación provienen del PDF de EUR-Lex y de un artículo revisado por
   pares vía *snippets*. **Todas las fechas regulatorias EMEA de este pase son secundarias.**
2. 🔴 **No está confirmado que AEMO publicara los procedimientos de datos en tiempo real antes del
   plazo del 2026-11-30** (venció hace 7 días). Una comprobación en `aemo.com.au` lo cierra.
3. 🔴 **La caducidad por omisión del consentimiento brasileño no está verificada.** Una fuente
   afirma que la compartición **cesa sola** al vencer el plazo y exige consentimiento nuevo; **no se
   localizó el texto de la ANEEL que lo sostenga**. Afecta al diseño del ciclo de renovación.
4. 🔴 **No se localizó la decisión final de la Consulta Pública nº 1/2026 de la ANEEL** (medidores
   inteligentes, publicación en ≤24 h). Fase 2 cerró el 2026-08-14.
5. ⛔ **APAC fuera de Australia está SIN MEDIR en este plano.** **Japón, Corea, India y China no se
   consultaron** sobre acceso del titular al dato de consumo. El contexto APAC de este pase (plan de
   la NEA china, tarifa vietnamita) **no toca el plano**. Es el hueco regional más grande.
6. ⛔ **LATAM fuera de Brasil está SIN MEDIR.** México, Chile, Colombia y Argentina no se
   consultaron. ⚠️ **Y es el QUINTO pase consecutivo de la flota debiendo consultas en lengua
   vernácula**: este pase **sí** corrió una consulta en portugués (y fue la que encontró la
   `REN 1.175/2026`, el hallazgo principal) — **la deuda en español-de-México, japonés y coreano
   sigue abierta.** 🟢 Se registra como **parcialmente pagada**: el portugués funcionó y produjo el
   mejor hallazgo del pase, lo que es evidencia directa de que la deuda cuesta hallazgos.
7. ⚠️ **El estado de despliegue de CMD por utility en North America es de fuente comercial** (guías
   de un vendedor de acceso a datos), con **fechas mutuamente inconsistentes**. No usar un plazo de
   utility concreta sin verificarlo con la utility.
8. ⚠️ **Las licencias de los 446 repos `dsmr` y 207 `P1 smart meter` NO se sondearon una por una.**
   Sólo se leyeron en bytes los **~20 artefactos efectivamente citados**. El resto son metadatos de
   `search/repositories`.
9. ⚠️ **No se abrió el MODELO DE DATOS de ninguna de las dos mitades campo por campo.** La afirmación
   de que el canal sancionado y el bypass transportan el mismo dato es **inferencia fuerte desde las
   descripciones y el estándar, no una medición**.
#### 🆕 Pase 37 (2026-12-08) — Global · el deber declarativo del centro de datos: **el OBJETO convergió en las cuatro regiones y la ESPECIE del deber divergió por completo — y es la especie, no el objeto, lo que hay que medir antes de vender**

**Las cuatro regiones obligan sobre exactamente el mismo objeto físico y ninguna obliga igual:**

| Región | Especie del deber | Interlocutor | Prueba de aceptación | Ciclo de venta |
|---|---|---|---|---|
| **EMEA** | **informe** a registro público + **etiqueta A–G** automática | cumplimiento / sostenibilidad | auditoría de trazabilidad de contadores | anual, recurrente |
| **APAC** | **cap de ingeniería ex ante** (norma o licencia) | **el proyecto / EPC** | homologación en obra | el del EPC |
| **North America** | 🔴 **ninguno federal**; parche estatal, sobre todo de **agua** | legal / asuntos públicos | inventario de obligaciones | memo, corto |
| **LATAM** | **condición de elegibilidad fiscal** | **el que pide el incentivo** | expediente documental | **el más corto** |

⇒ ***!!! **UN INFORME SE AUDITA, UN CAP SE HOMOLOGA EN OBRA, UN PARCHE ESTATAL SE INVENTARÍA Y UNA
CONDICIÓN FISCAL SE ACREDITA ANTE HACIENDA. VENDER EL MISMO ENTREGABLE EN LAS CUATRO ES EL ERROR MÁS
CARO DE ESTE PLANO, Y LA CONVERGENCIA DEL OBJETO (`PUE` EN LOS CUATRO) ES PRECISAMENTE LO QUE INVITA
A COMETERLO.*** !!!*** Refina el hallazgo global del `pase 36`: allí convergió el **mecanismo** y
divergió el **obligado**; aquí converge el **indicador** y divergen la **especie del deber y el
interlocutor**.

**Y la oferta abierta es global, uniforme y está en el lado equivocado del cociente:**
`PUE = energía de la instalación / energía de TI`. El **denominador** suma **4.728 ★** y es
**permisivo 5 de 5** (`scaphandre` 2.021, `codecarbon` 1.961, `zeus` 393, `powerapi` 256, `perun`
97); el **numerador** tiene **42 repos reales** y su líder de **372 ★ no trae fichero de licencia**.
**La población entera del indicador obligatorio son 11 repos, techo 4 ★, 8 sin licencia, y la cumbre
es CC BY-NC 4.0.** ⇒ **Un cociente no se calcula con una mitad: la capa abierta de este plano está
completa exactamente donde no hace falta.**

🥇 **El entregable transversal, y vale en las cuatro regiones porque no depende del régimen:** el
**resolutor de tres valores** (`Receta 133`, ejecutado 17/17) que separa **`REPORTABLE` ·
`NOT_APPLICABLE` · `NOT_VERIFIABLE`** y sostiene el invariante de que **`NOT_VERIFIABLE` nunca lleva
número**. Lo que cambia por región es **a quién se le entrega el veredicto**, no el veredicto.
🟢 Y su justificación ya no es teórica: la librería más estrellada del mundo que toca el indicador
**afirma `PUE = 1` y `WUE = 0` por omisión** (`T220`) **mientras su propia ruta nueva ya devuelve
«desconocido» con un test que lo asserta** (`T221`) — **la disciplina correcta existe, no es el valor
por omisión, y moverla es una PR.**

### 🔴 Huecos declarados del pase 37 (que no se confundan con cobertura)

Se declaran para que no se lean como medidos. **Un hueco informado es información; el silencio parece
cobertura.**

1. 🔴 **NINGÚN TEXTO NORMATIVO PRIMARIO SE LEYÓ — vigesimoquinta pasada consecutiva de la flota.**
   `energy.ec.europa.eu` **no resuelve** desde este entorno (`getaddrinfo ENOTFOUND`: fuera de los
   dominios permitidos de la sesión), igual que `eur-lex.europa.eu` da **403** (`N143`, que es una referencia de la FLOTA y **no está
   definida como encabezado en esta KB** — citada así por tres pasadas anteriores; se conserva la
   cita y se dice el límite en vez de fingir que resuelve). **Sin leer:**
   el Reglamento Delegado (UE) 2024/1364, el acto **C(2026) 3472**, la **EnEfG** alemana y su
   enmienda, la **Lei 15.504/2026** y la **MP 1.318/2025**, el *Digital Infrastructure Bill* de
   Singapur, la norma nacional china de `PUE`, **S. 4213** y las leyes de New Jersey, Virginia e
   Illinois. ⇒ **TODAS las fechas y todos los umbrales de este pase son de FUENTE SECUNDARIA.**
   **Ítem de configuración, ya pedido por tres pasadas:** habilitar `eur-lex.europa.eu`,
   `energy.ec.europa.eu`, `congress.gov`, `govinfo.gov`, `gesetze-im-internet.de`, `planalto.gov.br`
   y `imda.gov.sg`.
2. 🔴 **El estado del acto de la etiqueta europea está DISPUTADO entre fuentes** (adoptado el
   2026-09-21 vs. propuesta vs. *Delegated Regulation (EU) 2026/7000*), y **las bandas A–G y la fecha
   del 2027-08-15 son de FUENTE ÚNICA**, no confirmadas por una segunda búsqueda que las buscó
   explícitamente. **No vender ni las bandas ni la fecha.**
3. 🔴 **El estado de la enmienda alemana a la EnEfG no está confirmado.** Si entró en vigor, el techo
   de los existentes es **1,6** y no **1,2**, y los nuevos tienen **cuatro** años y no dos. **Es la
   diferencia entre un proyecto de ingeniería y un trámite.**
4. 🔴 **Las fechas del *Digital Infrastructure Bill* de Singapur son irreconciliables entre tres
   fuentes** (aprobado 2026-10-07 / primera lectura 2026-09-08 / no presentado), y **el nivel de
   `PUE` exigible no está fijado en ninguna versión.** Una comprobación en `imda.gov.sg` o
   `mddi.gov.sg` lo cierra.
5. 🔴 **Que los umbrales `PUE ≤ 1,2` y `WUE ≤ 0,05 L/kWh` de la MP 1.318/2025 sobrevivan en la
   Lei 15.504/2026 NO está verificado.** Afecta directamente a la `Receta 137`, que por eso
   parametriza en vez de cablear.
6. ⛔ **APAC fuera de China y Singapur está SIN MEDIR:** **Japón, Corea del Sur, India, Australia y
   ASEAN** no se consultaron sobre el deber declarativo. **Es el hueco regional más grande del pase.**
7. ⛔ **LATAM fuera de Brasil está SIN MEDIR:** México, Chile, Colombia y Argentina. 🟢 **La deuda de
   lengua vernácula se pagó en portugués y fue la consulta que produjo el hallazgo principal de la
   región** (sexto pase consecutivo en que paga); **la deuda en español-de-México, japonés y coreano
   sigue abierta.** ⛔ **África y el Golfo, SIN ALCANZAR POR NOVENA PASADA CONSECUTIVA.**
8. 🔴 **España NO MEDIDA**: una fuente menciona un «Real Decreto de centros de datos» con exigencias
   de eficiencia y **no se localizó ni el texto ni su estado**.
9. ⚠️ **La tabla estatal de North America es de rastreadores legales y despachos, con fechas
   mutuamente inconsistentes** en Illinois, California y Michigan. **No usar un plazo estatal sin
   verificarlo en el registro legislativo del estado.**
10. ⚠️ **El ecosistema de *plugins* de NetBox NO se censó.** La afirmación de que falta la dimensión
    `Wh` se midió sobre **tres ficheros** del modelo de datos del núcleo (`power.py`, `racks.py`,
    `device_components.py`), **no sobre el esquema completo ni sobre los plugins**. Es posible que un
    plugin ya la aporte: **medirlo es el primer día del compromiso.**
11. ⚠️ **Las licencias de los 42 repos reales de `"data center infrastructure management"` NO se
    sondearon una por una.** Sólo se leyeron **en bytes** los **10 artefactos efectivamente
    citados**; el resto son metadatos de `search/repositories`.
12. ⚠️ **No se midió la cobertura real de contadores separados de instalación en ningún parque.** La
    afirmación de que el numerador «no lo mide nadie» es sobre la **oferta de software abierto**, no
    sobre la **instrumentación instalada**, que es un dato de mercado que esta KB no tiene.
13. 🔴 **Ítem heredado que esta pasada DEBÍA cerrar y NO cerró, y le tocaba:** el handoff señalaba
    que *«la próxima es energy: ahí sí toca»* resolver si **`Alliance for Energy Innovation, LLC`** y
    **`Alliance for Sustainable Energy, LLC`** (la gestora del NREL) son **una entidad o dos**. **No
    se halló fuente que lo resuelva y no se gastó más presupuesto de búsqueda en él**, porque el
    censo de ancla del plano lo dejó fuera. **Decimocuarta pasada abierto.** Se declara como **NO
    resuelto** para no inflar el saldo: *un ítem que se arrastra catorce veces es una decisión, no un
    olvido — o se cierra con una llamada al NREL, o se retira del registro.*

#### 🆕 Pase 38 (2026-12-08) — Global · el *ride-through* de la gran carga: **la misma física produjo CUATRO instrumentos jurídicos distintos, y la oferta abierta llena tres de las cuatro celdas del deber — pero no la del deber**

**La matriz que resume el plano**, censada con términos entrecomillados:

| | **Milisegundos** (tensión) | **Minutos–horas** (precio) |
|---|---|---|
| **Lado de la CARGA** | 🔴 **1** — el deber nuevo | 🟢 **741** |
| **Lado del GENERADOR** | 🟢 **448** | 🟢 poblado (fuera de plano) |

**Y la misma física, cuatro instrumentos:** **North America** una **norma de fiabilidad** (ERCOT en
vigor desde 2026-08-01; NERC/FERC con plazo 2026-12-31); **EMEA** un **contrato** (acuerdos de
conexión flexible); **APAC** una **condición de licencia de obra** (planes de almacenamiento y
restricción ex ante); **LATAM** un **incentivo fiscal** (Ley 15.504 de Brasil, 2026-09-15).

⇒ ***!!! **RECONFIRMA `T226` DEL PASE 37 EN UN PLANO COMPLETAMENTE DISTINTO: EL OBJETO CONVERGE Y LA
ESPECIE DEL DEBER DIVERGE, Y ES LA ESPECIE LA QUE DECIDE EL INTERLOCUTOR —regulador técnico,
abogado de contrato, autoridad de permiso o ministerio de hacienda—, EL CALENDARIO y la PRUEBA DE
ACEPTACIÓN. Dos pases seguidos midiendo lo mismo en dos planos sin relación convierte esto en
regla de la KB, no en observación: **mide la ESPECIE antes de dimensionar el entregable.*** !!!***

🥇 **El hallazgo transferible a las doce industrias** (escrito como puerta ejecutable en
`Receta 138`): un deber de **conducta** se censa en **dos ejes** —qué **lado** de la frontera
regulada obliga y en qué **constante de tiempo** se verifica—. Son independientes, dan cuatro
celdas, y **la oferta abierta suele llenar tres**. Un censo de un solo eje declara «cubierto» un
plano vacío.

🔴 **El riesgo de licencia se mudó del agente al motor que el agente instala.** `PowerMCP` es **MIT**
y expone 17 motores; **el único que puede simular el deber es ANDES, que es GPL-3 etiquetado
`NOASSERTION`**, y se instala con un `extra` llamado `opensource`. **Auditar la licencia de la capa
agéntica ya no basta: hay que auditar su grafo de `extras`.**

🟢 **Y la nota comercial: este es el primer plano de los últimos seis cuyo sustrato EXISTÍA ANTES
del deber y está bien licenciado en 6 de 9 piezas.** El hueco no es un motor que falte: es el
**acoplamiento** entre el modelo del centro de datos y el de la red, y `HELICS` (BSD-3) existe
exactamente para eso. **Es una integración, no una investigación.**

### 🔴 Huecos declarados del pase 38 (que no se confundan con cobertura)

1. 🔴 **La fuente primaria del plano NO se pudo leer, y es la que más pesa.** `www.nerc.com` **no
   resuelve** en este entorno (`getaddrinfo ENOTFOUND`). Sin leer: la **FAQ de grandes cargas** de
   NERC —la que afirma que hoy no existen normas de *ride-through* de tensión para grandes cargas—,
   el alcance del **Proyecto NERC 2026-03**, el texto de **CLO-001-1** y los umbrales de registro.
   **Todo el eje norteamericano de este pase descansa en fuentes secundarias.**
   📌 **ESCALAR COMO PETICIÓN DE ENTORNO, acumulativa con los pases 29-37 de la flota:**
   `nerc.com`, `ferc.gov`, `ercot.com`, `eur-lex.europa.eu`, `digital-strategy.ec.europa.eu`,
   `aneel.gov.br`, `in.gov.br`, `cne.cl`, `arxiv.org`.
2. ⛔ **`arxiv.org` no se intentó** (bloqueado en pases anteriores de la flota): los artículos de
   2026 que nombran `B2G-Agent`, `CONDUCTOR`, `PowerMCP` y `PowerSkills` se conocen **sólo por
   resultado de búsqueda**, no leídos.
3. ⛔ **El texto de ERCOT NOGRR 282 no se leyó.** Es el único deber **vigente** del plano y su
   contenido técnico —umbrales de tensión, duración, recuperación— **no está medido**.
4. ⛔ **China: no localicé el instrumento de código de red aplicable a la CARGA.** `"GB 38755"` → 0
   repositorios. **No afirmo que exista ni que no exista un deber de *ride-through* de carga en
   China.**
5. ⛔ **India y Japón: no medí ningún deber de conducta de carga.** Busqué por región y encontré
   cuellos de botella de **conexión**, no obligaciones de *ride-through*. **Es un hueco, no una
   ausencia probada.**
6. ⛔ **ÁFRICA Y MEDIO ORIENTE NO SE MIDIERON EN ESTE PLANO.** Cero búsquedas dirigidas. El pase 22
   dejó la primera medición de Medio Oriente en otro plano; **aquí no hay nada y conviene decirlo,
   porque el silencio se lee igual que la cobertura.**
7. ⛔ **Argentina, Colombia y Perú no se midieron.** LATAM de este pase es **Brasil, Chile y
   México**.
8. ⚠️ **`SanPen/GridCal` queda NO RESUELTO.** Vive por `ls-remote` (exit=0), no está indexado, y no
   lo encontré bajo ningún dueño nuevo; `eRoots-analytics/GridCal` da exit=128. **No está medido ni
   declarado muerto.**
9. ⚠️ **De las nueve piezas fundacionales leí el fichero de licencia y el metadato, NO el código.**
   No afirmo nada sobre la calidad numérica de ningún motor de transitorios, ni verifiqué que
   `PowerSimulationsDynamics.jl` o `dynawo` modelen la electrónica de un centro de datos: afirmo que
   están en el **dominio del tiempo correcto** y en una **licencia usable**.
10. ⚠️ **De Odoo e iDempiere no se leyó el fichero de licencia** en este pase: su `NOASSERTION`
    queda sin resolver. De **OpenEMS** se afirma ausencia **en 8 rutas de la raíz de `HEAD`**, no
    ausencia en el repositorio.
11. ⚠️ **`jonlesage/Grid-Codes` (17 ★)** aparece como el único repo de códigos de red del techo del
    censo: **existencia y descripción verificadas; licencia y contenido, NO.**
12. ⛔ **Nada de terceros se ejecutó.** ANDES, PowerMCP, su `pyproject.toml` y su `README` se
    **leyeron**. **Ningún número de simulación de este pase es propio.**


#### El deber de RECTIFICAR el asiento erróneo — Global (added 2026-12-13, pase 49)

**El plano es, por primera vez en la serie, universal en el deber y vacío en el
canal.** Las **cinco** jurisdicciones medidas tienen deber de corrección;
**ninguna** tiene API de escritura; **ninguna** salvo Australia publica su tasa
de error; y **ninguna** tiene un campo que distinga una corrección de una
actualización (`T361`, `T362`).

**La asimetría de la serie, con su quinta columna:**

**CONSULTAR 50 : INSCRIBIR 0 : ACTUALIZAR 0 : AUDITAR 1 de 2 : RECTIFICAR 0.**

**La estructura del plano es bitemporal y es una ley general, no una rareza
alemana** (`T361`): `valid time` (cuándo fue cierto el hecho) frente a
`transaction time` (cuándo lo supo el registro). `T344` del `pase 48` es el caso
particular alemán. **Un registro con sólo `valid time` se deja corregir
sobrescribiendo y la corrección no deja rastro de cuándo se introdujo** — y eso,
no la licencia ni el precio, es lo que cierra la puerta nº 22.

**El censo global, y confirma la contaminación que predije y no la que
`automotive` nominó** (`P6`):

| Clase | Consulta | Hits |
|---|---|---|
| Infraestructura genérica | `"audit trail"` | **4.235.264** |
| Infraestructura genérica | `"event sourcing"` | **263.680** |
| Infraestructura genérica | `"bitemporal"` | **84.736** |
| Infraestructura genérica | `"temporal table"` | **26.688** |
| Vocabulario técnico exacto | `"valid time" "transaction time"` | **3.988** |
| Intersección con el plano | `"audit trail" "Marktstammdatenregister"` | **19** |
| 🔴 El plano, con su propio vocabulario | `"Marktstammdatenregister" "Historisierung"` | **0** |

⇒ 📌 **`automotive` nominó que el simulador/gemelo digital encabezaría el censo
de `energy`. Para ESTE plano se refuta: el plano es ADMINISTRATIVO, no físico, y
la clase contaminante es la INFRAESTRUCTURA GENÉRICA TRANSVERSAL**, que es
cuatro millones de repos sin dominio. ⚠️ **La nominación de `automotive` sigue
viva para los planos físicos de esta KB; lo que no es, es una ley de la
industria.**

**El puente que no existe.** La capa de dominio (quien sabe qué es el MaStR) y
la capa de mecanismo (quien sabe mantener un histórico bitemporal) están **las
dos abiertas y permisivas, y no se tocan en ningún repo medido**. El único con
las dos mitades empezadas es `github.com/hupe1980/mako` (10 ★, **doble licencia
Apache-2.0 O MIT**, empujado hoy). ⇒ **Ésa es la plaza del estudio
(`Receta 209`), y es un hueco de integración, no de tecnología.**

**Dato de contexto global 2026:** la EIA espera que el consumo eléctrico total
de EE. UU. pase de **4.195 TWh en 2025 a 4.268 TWh en 2026**, y la IEA reportó
que el consumo de los data centers creció **17 %** en 2025 (y **50 %** el de
instalaciones orientadas a IA). ⚠️ **Son previsiones y agregados de agencia, no
mediciones de este pase.** **Su relación con el plano es directa: cada conexión
nueva es un asiento nuevo, y el deber de rectificar escala con el padrón.**
### Nominaciones para el `pase 39`

1. 🥇 **MEDIR EL ACOPLAMIENTO, QUE ES EL HUECO.** Probar `HELICS` (BSD-3) federando
   `PowerSimulationsDynamics.jl` (BSD-3) con un modelo mínimo de carga, y **escribir el servidor MCP
   que falta** (`Receta 139`). **Es el primer plano en seis pases cuyo entregable es código propio
   publicable, no un memo.**
2. 🥇 **EL PLANO VIRGEN MEJOR CENSADO QUE QUEDA: la METROLOGÍA LEGAL DEL CONTADOR** (MID / OIML
   R46). Censo de ancla sobre esta KB: `OIML` **0**, `ISO 50001` **1**, `redispatch` **0**,
   `NIS2` **5**. ⚠️ **`MID` NO se puede censar en esta KB sin `\bMID\b` y respetando la caja: dio
   332 aciertos falsos todos (`T229`).**
3. 🥇 **AUDITAR EL GRAFO DE `extras` DE LAS OTRAS CAPAS AGÉNTICAS DE LA FLOTA.** `T232` es
   probablemente general: si una capa MIT instala copyleft por `extra` en energy, conviene mirar lo
   mismo en healthcare, financial y legal. **Es una comprobación barata con resultado binario.**
4. 🔵 **Resolver `SanPen/GridCal`** y **leer las licencias de Odoo e iDempiere** (dos
   `NOASSERTION` pendientes, uno de ellos de 56.375 ★).
5. 🔵 **Preguntar por `issue` a `CURENT/andes`** si aceptaría mover su preámbulo al `README` para
   recuperar la etiqueta SPDX: **es una contribución de una línea con efecto de catálogo** y hace
   visible un GPL-3 que hoy se lee como «desconocido».
6. ⚠️ **Medir ÁFRICA y MEDIO ORIENTE en el plano que toque**, que llevan dos pases sin aparecer.

### Actualización del pase 39 (2026-12-08) — Global · **el tier abierto de un deber sigue a QUIÉN TIENE EL DERECHO DE VERIFICAR, y eso corrige la «ley del formato» que esta flota venía usando**

**El censo del plano, por si alguien quiere reproducirlo** (`search/repositories`, término a término):

| Término | Repos | Lado del deber |
|---|---|---|
| `"OIML R46"` · `"OIML R 46"` | **0** · **0** | universal |
| `WELMEC` | **0** | universal — **la guía de SOFTWARE** |
| `"C12.46"` | **0** | North America |
| `"MID 2014/32"` | **0** | EMEA |
| `"smart meter" "type approval"` | **0** | universal |
| `Eichrecht` | **14** | 🟢 Alemania, recarga de VE |
| `OCMF` | **33** | 🟢 el formato firmado que lo satisface |
| `DLMS` · `COSEM` · `IEC 62056` | **1.248** · **244** · **76** | protocolo (europeo-indio) |
| `C12.19` | **2** | 🔴 modelo de datos (North America) |
| `IS 15959` | **2** | perfil nacional (India), **ambos Apache-2.0** |

⇒ ***!!! **§179 — EL TIER ABIERTO NO SIGUE AL FORMATO DEL ARTEFACTO NI AL PERMISO DE ACCESO: SIGUE A
QUIÉN TIENE EL DERECHO DE VERIFICAR. El *Eichrecht* alemán le da al CLIENTE FINAL el derecho de
comprobar la medida que le facturan; para ejercerlo el verificador tiene que ser DISTRIBUIBLE, y de
ahí salen 33 repos con cuatro reimplementaciones permisivas. La MID y la OIML R 46 reservan la
evaluación de conformidad a un ORGANISMO NOTIFICADO; no hay nada que distribuir, y de ahí salen cinco
ceros. MISMO CONTINENTE, MISMA DÉCADA, MISMO TIPO DE ARTEFACTO —UN FICHERO—, OFERTA OPUESTA.*** !!!

🔵 **Qué corrige.** El pase 31 atribuyó una diferencia de oferta de 372× al **PERMISO**; el pase 34
de automotive lo corrigió a **«el FORMATO domina al permiso»**; el 35 añadió el §174 **«pregunta si
el artefacto de cumplimiento es un fichero»**. **Aquí los dos lados son ficheros y el permiso está
abierto en los dos, y la oferta sigue siendo 33 contra 0.** ⇒ **La variable que manda es procesal:
quién está legitimado para comprobar.** 📌 **Pregunta de compra de una línea: ¿el deber le da a un
TERCERO el derecho de comprobar el número?** Si sí → habrá tier abierto, el trabajo es
**INTEGRACIÓN**. Si la comprobación está reservada a un organismo → no lo habrá, y el trabajo es
**CONSTRUCCIÓN**, que se cotiza distinto.

**El gradiente de licencia de este plano tiene CUATRO escalones, y el único permisivo es el que no es
ni normativo ni certificado:** especificación normativa **sin licencia**
(`SAFE-eV/OCMF-Open-Charge-Metering-Format`, **33★**) → implementación **certificada** en Alemania
**AGPL-3.0** (`OpenChargingCloud/Chargy*`) → **reimplementaciones limpias permisivas** (MIT /
Apache-2.0) → motor de protocolo de facto **GPL-2.0 uniforme** (familia **Gurux**, 8 repos, **542★
sumados**). 📌 **CUARTA repetición en esta KB de «el artefacto normativo es el repo más estrellado y
no tiene licencia»** (pases 31, 32, 34 y 39). **Ya no es una observación: es una regularidad, y
conviene darla por supuesta al entrar en un plano nuevo.**

🥇🥇 **Hallazgo transversal de licencias, útil fuera de energy:** `NOASSERTION` tiene **al menos
siete causas** y en **cuatro de las siete significa lo contrario de lo que se lee. Tres son nuevas de
este pase y están medidas en bytes:** `epri-dev/c12test` = **BSD-3 + MIT en el mismo fichero** (2.618
B `8c810e16a8fc`); `odoo/odoo` = **LGPL-3.0** con **88 bytes de prosa de cortesía** delante (43.529 B
`abc09dad5f84`, **56.380★**); `idempiere/idempiere` = **GPL-2.0** con **12 bytes de `<center>` + `# `**
delante (15.057 B `ff71df08df5d`). ⇒ ***NUNCA CITAR UN `NOASSERTION` COMO RIESGO SIN LEER LOS
PRIMEROS 100 BYTES.*** Detalle en `repos/trending.md`. 🟢 **Queda pagada la nominación 4 del pase
38**, que llevaba dos pases abierta.

### 🔴 Huecos declarados del pase 39 (que no se confundan con cobertura)

1. 🔴 **NINGUNA fuente primaria de este plano se pudo leer. TODO el texto regulatorio es ATRIBUIDO.**
   HTTP 000 / `curl_rc=56` en **`welmec.org`, `oiml.org`, `inmetro.gov.br`, `nist.gov`** y en el
   análisis secundario de `radianresearch.com`. **Sin leer:** el texto de la **WELMEC Guide 7.2**
   (incluido su borrador 2026 v7.4.1), el **Boletín OIML** de enero de 2026, el estado real de la
   **Portaria 657/2025** en el DOU, y las páginas de proyecto de **ANSI/NIST**.
   📌 **ESCALAR COMO PETICIÓN DE ENTORNO, acumulativa con los pases 29-38:** `welmec.org`,
   `oiml.org`, `inmetro.gov.br`, `nist.gov`, `in.gov.br`, `egazette.gov.in`, `nerc.com`, `ferc.gov`,
   `ercot.com`, `eur-lex.europa.eu`, `aneel.gov.br`, `cne.cl`, `arxiv.org`.
   🟢 **Lo que SÍ funciona y conviene heredar:** `raw.githubusercontent.com` responde 200/404 bien, y
   es el canal que resolvió los tres `NOASSERTION`.
2. ⛔ **El número de la *Fifth Amendment Rules* y su fecha de gazeta no se identificaron.** El
   «≈ marzo de 2027» es **aritmética sobre 180 días**, no un dato leído.
3. ⛔ **El estado vigente de la Portaria INMETRO 657/2025 queda SIN RESOLVER** (posible suspensión
   desde mayo de 2026, **una sola fuente**). Es el hueco que más pesa: **sostiene el titular de
   LATAM.**
4. ⛔ **China y Japón no se midieron en este plano.** No localicé instrumento de metrología legal de
   contadores para ninguno de los dos. **Hueco, no ausencia probada.**
5. ⛔ **ÁFRICA Y MEDIO ORIENTE siguen sin medirse: TERCER pase consecutivo.** Cero búsquedas
   dirigidas. **El silencio se lee igual que la cobertura, y por eso lo escribo.**
6. ⛔ **Argentina, Colombia, Perú y México no se midieron en el plano metrológico.** LATAM de este
   pase es **Brasil**.
7. ⚠️ **De las piezas fundacionales leí el fichero de licencia y el metadato, NO el código.** No
   afirmo nada sobre la calidad de ningún parser OCMF ni de ninguna pila DLMS, ni verifiqué que
   `dlms-cosem-kit` cumpla ningún requisito de la WELMEC 7.2: afirmo que su **arquitectura
   (`sans-I/O`) encaja** con la separación que 7.2 pide. **Encaje arquitectónico, no conformidad.**
8. ⚠️ **Nada de terceros se ejecutó.** `c12test` no se compiló ni se corrió; su descripción y su
   licencia se **leyeron**. **Ningún número de ensayo de este pase es propio.**
9. ⚠️ **`arabine/opendlms` queda DECLARADO AUSENTE, no medido:** `ls-remote` exit=128 **y** `repo:`
   422. No está en GitHub, lo que **no** es lo mismo que «no existe» (puede estar en otro *host*).
10. ⚠️ **`latonita/esphome-dlms-cosem` aparece en la capa de lectura con licencia NO medida.**
    Existencia y descripción verificadas; licencia, no.
11. ⚠️ **La afirmación «ninguna de las cuatro reimplementaciones OCMF está certificada» es
    razonada, no verificada contra la lista de la PTB:** se apoya en que la pieza certificada
    documentada es Chargy. **No leí el registro de certificaciones alemán.**

### Nominaciones para el `pase 40`

1. 🥇🥇 **CERRAR EL ESTADO DE LA PORTARIA 657/2025 EN EL DOU.** Es el titular de LATAM de este pase y
   descansa en **una** fuente secundaria. Vía: `in.gov.br` / `inmetro.gov.br` si el entorno los
   alcanza; si no, **marcarlo como no citable en la próxima propuesta a cliente brasileño.**
2. 🥇🥇 **ESCRIBIR EL MÓDULO DE INTEGRIDAD WELMEC 7.2** (`Receta 143`) sobre
   `hupe1980/dlms-cosem-kit` (MIT/Apache-2.0) con `cB-Sigma/dlms-sim` (Apache-2.0) de banco. **Es un
   hueco con cero competencia abierta, cadena de licencias limpia y entregable publicable.**
3. 🥇 **PROBAR EL §179 EN OTRA INDUSTRIA DE LA FLOTA, QUE ES UNA COMPROBACIÓN BARATA Y BINARIA.**
   Buscar un deber donde el consumidor tenga derecho de verificación propia (etiquetado alimentario,
   trazabilidad farmacéutica, telemetría de peajes) y censar si aparece tier abierto. **Si se cumple
   fuera de energy, §179 pasa de hallazgo a ley de la flota.**
4. 🥇 **AUDITAR EL GRAFO DE `extras` DE LAS OTRAS CAPAS AGÉNTICAS** — nominación 3 del pase 38,
   **sin pagar**: si una capa MIT instala copyleft por un `extra` en energy, mirar lo mismo en
   healthcare, financial y legal. **Barata y de resultado binario.**
5. 🔵 **MEDIR ÁFRICA Y MEDIO ORIENTE EN EL PLANO QUE TOQUE: llevan TRES pases sin aparecer.**
   Candidato natural de este plano: **SASO/GSO** en Golfo y **SABS** en Sudáfrica para contadores.
6. 🔵 **RESOLVER `SanPen/GridCal`** (nominación 4 del pase 38, **sin pagar**: vive por `ls-remote`,
   no indexado, sin dueño nuevo localizado).
7. 🔵 **ABRIR `issue` a `CURENT/andes`** (nominación 5 del pase 38, **sin pagar**) para mover su
   preámbulo al `README` y recuperar la etiqueta SPDX. **Y ahora hay tres candidatos más del mismo
   defecto, uno con 56.380★:** `odoo/odoo` (88 bytes de prosa delante de la LGPL-3.0),
   `idempiere/idempiere` (un `<center>`) y `epri-dev/c12test` (dos licencias en un fichero →
   se arregla con `LICENSE` + `LICENSE.MeteringSDK` y un `SPDX-License-Identifier`).
   **Son contribuciones de una línea con efecto de catálogo.**
8. ⚠️ **MEDIR LA LICENCIA DE `latonita/esphome-dlms-cosem`** y el **registro de certificaciones de la
   PTB**, los dos huecos menores de este pase que se cierran con una lectura cada uno.

#### 🆕 Pase 40 (2026-12-08) — Global · el pasaporte digital de la batería: **el tier abierto de un deber sigue a QUIÉN ESTÁ OBLIGADO A OPERAR INFRAESTRUCTURA, y eso acota la «ley» que esta flota ha reescrito cuatro veces**

**El objeto convergió y la ESPECIE divergió por completo.** Las cinco celdas regionales de este pase
hablan todas de la misma cosa física —una batería y lo que se sabe de ella— y **no comparten deber**:

| Región | Quién OPERA el portador | Especie del deber | Reloj | Censo del instrumento | Tier abierto |
|---|---|---|---|---|---|
| **EMEA** | 🥇 **el obligado** | Registro electrónico descentralizado **por unidad** | **2027-02-18** (72 días) | `"DIN DKE SPEC 99100"` → **2** | 🥇 **SÍ** |
| **APAC / India** | **el Estado** (portal EPR del CPCB) | Inscripción + **la etiqueta debe CONCORDAR con el registro estatal** | vigente, acceso único desde 2026-02-18 | `"eprbattery"` → **0** | no |
| **APAC / China** | nadie | **Hecho físico**: sin fuego ni explosión (GB 38031-2025) | vigente 2026-07-01 | `"GB 38031"` → **0** | no |
| **North America** | nadie | **Etiqueta física con QR** (13 CCR § 1962.6) | MY2026+ | `"1962.6"` → **0** | no |
| **LATAM / Brasil** | nadie todavía | Logística reversa con trazabilidad **documental** (MTR) | el dato es un **PL** | `"PL 2.132"` → **1** | no |

🥇🥇🥇 **El derecho de VERIFICAR es público en las CINCO celdas —el QR o la etiqueta los lee
cualquiera— y el tier abierto aparece en UNA.** ⇒ ***!!! **§185 — EL TIER ABIERTO DE UN DEBER SIGUE A
LA **OBLIGACIÓN DE OPERAR INFRAESTRUCTURA**, NO AL DERECHO DE VERIFICAR. Si el Estado opera el
registro, no hay nada que construir; si el deber es un hecho físico o una etiqueta, no hay portador;
si el deber aún no existe, no hay plazo. **Antes de censar un plano, pregunta quién está obligado a
OPERAR, no quién está obligado a cumplir.*** !!!

📌📌 **Y aquí va la nota de método más importante que este pase puede dejarle a la flota, porque es
contra el propio hábito de la flota.** Esta es la **cuarta** reescritura consecutiva de la misma
supuesta ley:

| Pase | Predictor propuesto del tier abierto | Plano donde se midió |
|---|---|---|
| 31 (technology) | el **PERMISO** | acceso a datos |
| 34 / 35 (automotive) | el **FORMATO** / la codificación publicada | certificación y frenado |
| 39 (energy) | el **DERECHO DE VERIFICAR** (§179) | metrología legal del contador |
| **40 (energy, este)** | la **OBLIGACIÓN DE OPERAR** (§185) | pasaporte de batería |

**Los cuatro se midieron en planos distintos y los cuatro fueron verdaderos en su plano.** §179 no
queda refutado: queda **acotado** —era verdadero en metrología legal **porque allí verificar y operar
recaían en el mismo sujeto**—. ⇒ **Lo honesto no es proclamar el cuarto predictor: es decir que la
flota tiene CUATRO predictores parciales, ninguna ley, y que el predictor hay que ELEGIRLO POR PLANO.
Cualquier pase futuro que anuncie «la» variable sin este párrafo delante está repitiendo el error por
quinta vez.**

🥇🥇🥇 **El instrumento nuevo, y es reutilizable por toda la flota mañana mismo:** **`forks > estrellas`
identifica el software que alguien está OBLIGADO A OPERAR en su propia casa** (§186). En este plano
separa limpio: los **cinco** repos del carril desplegable están **todos por encima de 1,0**
(`sldt-semantic-hub` 2,25 · `eclipse-tractusx.github.io` 2,77 · `sldt-digital-twin-registry` 2,21 ·
`industry-core-hub` 1,42 · `tractusx-edc` 1,18); **nada más en el plano pasa de 1,0**; la capa
científica queda en 0,26-0,49; y **la capa agéntica son 16 artefactos con DOS forks en total.**
⚠️⚠️ **HIPÓTESIS con n=21 en UN plano, con contraejemplo propio incluido** (`eclipse-edc/Connector`
a 0,70 es indiscutiblemente software de ejecución en casa, porque además lo mira mucha gente que no
lo despliega). **El cociente detecta despliegue obligatorio sólo cuando la audiencia curiosa es
pequeña. Se publica para que sea FALSABLE en una tarde, no para que se cite como ley.**

🥇🥇 **La tercera especie que esta KB ve nacer alrededor de un deber: el VENDEDOR DE PREPARACIÓN**
(§184). Cuando la fecha del deber es firme y la de su acto de ejecución no, lo primero que aparece no
es el cumplidor ni el vigilante: son **servidores MCP y *agent skills* publicados como escaparate por
consultoras** —`szboran-consulting`, `nemata-xyz`, `veribl-inc`, `family-labs`—, **11 de los 16
artefactos agénticos del plano, once empujados en las últimas seis semanas, y cero forkeados.**
📌 **Consecuencia directa para Globant: en este plano no competimos con software abierto, competimos
con otras consultoras publicando escaparates. «Tenemos un agente» no diferencia nada; diferencia el
carril que SÍ está forkeado más el submodelo que nadie tiene.**

🥇 **La anomalía de oferta del plano, y su causa es medible.** El sustantivo común da **181**
(`"battery passport"`) y el número de instrumento **26** (`"2023/1542"`): un ratio de **7×**, el **más
estrecho que la flota ha medido** (automotive: 163 contra 3 = 54×; el pase 39 de esta KB: cinco
ceros). **Causa: aquí el portador lo especificó un CONSORCIO INDUSTRIAL antes de que la ley venciera**
(Catena-X / IDTA / Battery Pass sobre AAS), **así que la oferta abierta no va por detrás del plazo —
va por delante.** ⇒ **Predictor nuevo y barato: cuando un deber tiene consorcio industrial previo, el
tier abierto existe antes de la fecha; cuando no lo tiene, llega después o no llega.**

**Posición del cliente obligado, en una frase:** tiene **72 días** para poner en producción un
registro por número de serie **cuyas reglas de lectura no existen jurídicamente**, con un carril
abierto y forkeado disponible, una implementación de referencia **archivada**, un modelo de datos
**sin licencia y mudado fuera de GitHub**, y **sin ningún oráculo abierto validado para el dato de
estado de salud que el Anexo VII le exige.**

### 🔴 Huecos declarados del pase 40 (que no se confundan con cobertura)

1. 🔴🔴 **NINGUNA fuente primaria de este plano se pudo leer. TODO el texto regulatorio es ATRIBUIDO.**
   **HTTP 000** en `eur-lex.europa.eu`, `single-market-economy.ec.europa.eu`, `dinmedia.de`,
   `thebatterypass.eu`, `git.gefeg.com`. **Sin leer:** el texto de 2023/1542 (incluidos los **Anexos
   VII y XIII**), el Reglamento (UE) **2025/1561**, la **DIN DKE SPEC 99100:2025-02**, **GB
   38031-2025**, **13 CCR § 1962.6**, las *Battery Waste Management Rules* indias y la **Portaria
   GM/MMA 1.560/2026**.
   📌 **ESCALAR COMO PETICIÓN DE ENTORNO, acumulativa con los pases 29-39:** `eur-lex.europa.eu`,
   `single-market-economy.ec.europa.eu`, `dinmedia.de`, `plattform-i40.de`, `thebatterypass.eu`,
   `git.gefeg.com`, `gitlab.eclipse.org`, `cpcb.gov.in`, `egazette.gov.in`, `in.gov.br`, `gov.br`,
   `epa.gov`, `nist.gov`, `arxiv.org`, `doi.org`.
   🟢 **Lo que SÍ funciona y conviene heredar:** `raw.githubusercontent.com` (200/404 correctos — el
   canal que resolvió las cuatro licencias del pase) y la GitHub REST API.
   🔴 **NUEVO: `github.com` por HTML da 403 a través del proxy.** No se pueden leer páginas de repo.
2. ⛔ **El incumplimiento del acto delegado de acceso NO está verificado.** Dos fuentes secundarias
   discrepan: una lo da por incumplido tras el **2026-08-18**, otra lo sitúa en «Q4 2026». **Es el
   hueco que más pesa, porque SOSTIENE la tesis de arquitectura de `Receta 149`.**
3. ⛔ **El modelo de los SIETE SUBMODELOS AAS de marzo de 2026** (IDTA + Catena-X + Battery Pass)
   **está sin localizar y sin verificar.** Si existe, **cambia el dimensionado del encargo.**
4. ⛔ **El modelo de datos VIVO del pasaporte queda SIN MEDIR:** `git.gefeg.com/bp/BatteryPassDataModel`
   dio `ls-remote` **exit=128** y el host **HTTP 000**. **Declarado ausente de la medición, NO
   ausente.** 🔵 **Segundo pase consecutivo de la flota con la pieza viva del plano fuera de GitHub.**
5. ⛔ **JAPÓN y COREA no se midieron.** No localicé instrumento de pasaporte ni de trazabilidad de
   batería para ninguno de los dos. **Hueco, no ausencia probada.**
6. ⛔ **ÁFRICA Y MEDIO ORIENTE: CUARTO pase consecutivo sin medirse.** El pase 39 lo declaró en el
   tercero **y lo nominó**. **No lo pagué. Lo vuelvo a declarar, y la deuda ya es estructural.**
7. ⛔ **Chile, Argentina, Colombia, Perú y México no se midieron.** Busqué la **Ley REP chilena**
   aplicada a baterías y el canal devolvió sólo material brasileño. **LATAM de este pase es Brasil.**
8. ⛔ **La capa agéntica NO EUROPEA no se midió:** los 16 artefactos salen de consultas en inglés
   sobre el instrumento europeo. **Sesgo previsible y declarado.**
9. ⚠️ **No ejecuté NADA de terceros.** De cada pieza leí **licencia, descripción y metadato**;
   de cuatro leí el **fichero de licencia en bytes**. **Ningún número de rendimiento de este pase es
   propio**, y en particular **ninguna cifra de `besslib` es mía: son las suyas, incluidas las que
   declaran fracaso.**
10. ⚠️ **El `CC BY-ND 3.0 DE` del documento raíz del AAS es ATRIBUIDO:** lo leí **citado dentro** del
    `LICENSE.txt` de `aasx-package-explorer`, no en `plattform-i40.de`.
11. ⚠️ **TODO el mapa de incumbentes (Cofinity-X, Circulor, Siemens, Spherity, Minespider…) es
    SECUNDARIO.** Cero certificaciones, despliegues, carteras de clientes o precios verificados.
12. ⚠️ **NO CITABLE explícitamente:** el **`Decreto 11.413/2023`** brasileño (sin confirmar); la
    afirmación de que **16 fabricantes chinos declararon conformidad** con GB 38031-2025 sin entrada
    de catálogo del MIIT (una fuente); la fecha exacta de publicación de GB 38031-2025
    (**2025-03-28** contra «3 de abril» según la fuente); la cita **`13 CCR § 1962.6`** (no
    verificada contra el código); y **TODA cifra de tamaño de mercado del pasaporte de batería** — no
    extraje ninguna **a propósito**.

### Nominaciones para el `pase 41`

1. 🥇🥇🥇 **FALSIFICAR §186 (`forks > estrellas`) EN OTRA KB DE LA FLOTA. Es binaria, barata y es la
   contribución más reutilizable de este pase.** Tomar un plano ya censado en healthcare, financial o
   legal, recalcular `forks/★` sobre sus candidatos a sustrato y comprobar si los que el pase eligió
   están por encima de 1,0. **Si se cumple fuera de energy, §186 pasa de hipótesis a instrumento de
   la flota; si no, se retira — y las dos salidas valen.**
2. 🥇🥇 **CONSTRUIR `Receta 148`: el submodelo de SoH del Anexo VII sobre el carril Tractus-X.** Es el
   único tramo del plano **sin competencia abierta y sin incumbente**, con cadena de licencias limpia
   (BSD-3 → MIT → Apache-2.0) y **banco de pruebas incluido** (`besslib.sim` sirve el BMS por SunSpec
   Modbus TCP). **Entregable publicable.**
3. 🥇🥇 **CERRAR EL ESTADO DEL ACTO DELEGADO DE ACCESO.** Sostiene `Receta 149` y descansa en dos
   fuentes secundarias que se contradicen. Vía: `eur-lex.europa.eu` si el entorno lo alcanza; si no,
   **marcarlo como no citable en la próxima propuesta a cliente europeo.**
4. 🥇 **LOCALIZAR EL MODELO AAS DE SIETE SUBMODELOS** (IDTA + Catena-X + Battery Pass, marzo de 2026).
   **Una lectura, y cambia el dimensionado del encargo.**
5. 🥇 **MEDIR ÁFRICA Y MEDIO ORIENTE: CUARTO pase consecutivo de deuda.** El pase 39 nominó
   **SASO/GSO** en el Golfo y **SABS** en Sudáfrica. **Esta nominación ya se ha dejado sin pagar una
   vez; si se vuelve a dejar, conviene decir que esta KB no cubre esas geografías y dejar de
   prometerlo.**
6. 🔵 **AUDITAR EL GRAFO DE `extras` DE LAS CAPAS AGÉNTICAS** — nominación 4 del pase 39 y 3 del 38,
   **sin pagar dos veces.** Binaria y barata.
7. 🔵 **ABRIR `issue` a los repos con defecto de etiqueta de licencia, que ahora son CINCO y de una
   línea cada uno:** `batterypass/BatteryPassDataModel` (añadir el fichero `LICENSE` real: hoy son
   **doce rutas a 404** con CC-BY-4.0 declarada sólo en prosa), `admin-shell-io/aasx-package-explorer`
   (añadir `SPDX-License-Identifier: Apache-2.0` y separar el dosier de atribución de 64 KB en
   `NOTICE`), más los tres heredados del pase 39 (`CURENT/andes`, `odoo/odoo`, `idempiere/idempiere`).
   **Contribuciones de una línea con efecto de catálogo.**
8. 🔵 **MEDIR LA LICENCIA DE `aas-specs-antora-ui`** (MPL-2.0, la única no-CC de las siete escisiones)
   **y extender el reconciliador de constantes de la flota a `CC-BY-4.0`**, que en este plano es la
   familia dominante de la capa de especificación y **no tiene ninguna constante anclada**.
9. ⚠️ **JAPÓN Y COREA en el plano que toque**, declarados hueco aquí.

#### 🛡️ Pase 41 (2026-12-08) — Global · el deber sobre la capa agéntica: **el PRIMER deber HORIZONTAL de esta KB, y invierte la forma de todos sus censos — el tier es el MAYOR jamás medido aquí y la rodaja eléctrica es CERO**

**El plano:** por primera vez en esta KB el deber **no recae sobre un dato, un fichero, un contador, una
etiqueta ni un hecho físico: recae sobre LA CAPA AGÉNTICA MISMA.** La pregunta deja de ser *«¿existe un
agente abierto para cumplir este deber?»* y pasa a ser *«¿se le PERMITE al agente actuar, y con qué
evidencia?»*. El instrumento en vigor es el **Anexo III, punto 2 (infraestructura crítica) del AI Act**;
en North America, la **escala de automatización de la NERC**.

🥇🥇🥇 **§190 — EL HALLAZGO, Y ES ARITMÉTICA, NO OPINIÓN. MEDIDO POR MÍ CON `gh api search/repositories`
EL 2026-12-08.** Todos los planos anteriores de esta KB censaron deberes **ESTRECHOS y SECTORIALES** y
encontraron un tier abierto **CERO** (`"FMVSS 127"` → 0, `"1962.6"` → 0, cinco ceros del contador).
**Este es el primer deber HORIZONTAL, y la forma se INVIERTE:**

| Consulta | Repos |
|---|---|
| `"EU AI Act"` | **2.851** |
| `"AI Act" compliance` | 1.450 |
| `"2024/1689"` | 106 |
| `"agentic" "power grid"` | 94 |
| `"NERC CIP"` | 47 |
| `"Regulation (EU) 2024/1689"` | 36 |
| `"EU AI Act" "Annex III"` | 33 |
| `"Digital Omnibus"` | 17 |
| `"human-in-the-loop" "power system"` | 13 |
| `"PL 2338"` | 6 |
| **`"EU AI Act" energy`** | **6** |
| **`"EU AI Act" grid`** | **5** |
| **`"AI Act" "critical infrastructure"`** | **1** |
| **`"EU AI Act" electricity`** | **0** |

⇒ **El tier abierto de este deber es el MAYOR que esta KB ha medido nunca (2.851) y su INTERSECCIÓN con
el sector son DIEZ repositorios** (6 ∪ 5, con `middesurya/Atheos` en ambos), **de los cuales la rodaja
`electricity` es CERO.** **La intersección es el 0,35 % del tier.**

***!!! §190 — EN UN DEBER HORIZONTAL, NUNCA COTICES EL TOTAL DEL DEBER: COTIZA LA INTERSECCIÓN. Una
propuesta que diga «2.851 repositorios implementan el AI Act» le está vendiendo al cliente una población
que no contiene NADA de electricidad. La conclusión comercial es la misma que en un deber estrecho —no
hay nada que forkear— pero la CAUSA es la opuesta, y eso cambia el entregable: en un deber estrecho la
alternativa del cliente es forkear el único lector que existe (trabajo de INTEGRACIÓN); en un deber
horizontal es tomar un registro de cumplimiento genérico y ENSEÑARLE ELECTRICIDAD (trabajo de DOMINIO,
y se cotiza más alto). !!!***

**Los DIEZ de la intersección, medidos uno a uno y verificados vivos por `exit code` de `ls-remote`:**

| Repo | ★ | Licencia | Forks | Último push |
|---|---|---|---|---|
| `middesurya/Atheos` | 1 | **ninguna** | 0 | 2026-01-16 |
| `alanmossinger/forecast-to-dispatch` | 1 | MIT | 0 | 2026-11-11 |
| `cvas-544/beyondWatt` | 1 | **ninguna** | 0 | 2026-06-28 |
| `Taurus-Ai-Corp/GRIDERA` | 1 | NOASSERTION | 0 | 2026-09-08 |
| `ioanaromanescu/AIActEnergy` | 0 | **ninguna** | 0 | 2026-08-30 |
| `tomgray98/eu-ai-act-energy-compliance-assessment` | 0 | **ninguna** | 0 | 2026-06-10 |
| `SamsonOluwaseun/ai_governance_framework` | 0 | MIT | 0 | 2026-08-16 |
| `Vidura-Wijekoon/GovGridMARL` | 0 | MIT | 0 | 2026-11-06 |
| `praveenbyrisetty/AI-GRID` | 0 | MIT | 0 | 2026-11-25 |
| `AugustineOzor/union-grid-ai-risk-impact-assessment-` | 0 | **ninguna** | 0 | 2026-10-15 |

🔴 **El perfil es demoledor y uniforme: máximo 1 ★, CERO forks en 10 de 10, y 5 de 10 SIN NINGÚN fichero
de licencia.** **No hay sustrato. No hay nada que tomar. Y no es por falta de permiso: es que nadie ha
escrito esto todavía.** 📌 **Es el hueco mejor definido que esta KB ha medido: un deber EN VIGOR con
fecha, sobre infraestructura crítica, con 2.851 repositorios de cumplimiento genérico al lado y CERO
contenido eléctrico.**

**El tier horizontal, por si hay que partir de algo (los más estrellados de `"EU AI Act" "Annex III"`):**
`el1ght/aulite` (219 ★, **NOASSERTION**) · `Amosk21/ARCO` (9 ★, NOASSERTION) ·
`saberfazliahmadi/eu-trustworthy-llm-stack` (6 ★, **MIT**) · `nhomyk/eu-ai-act-check-action` (4 ★,
**MIT**) · `oliverschmidtprietz/EU-AI-Act-High-Risk-Classifier` (1 ★, **AGPL-3.0**) ·
`brandonmuch/model-risk-ai-act-register` (1 ★, sin licencia). 🔵 **El único con estrellas de verdad es
NOASSERTION, y los dos licenciables permisivamente tienen 6 y 4 ★. Mismo patrón que el resto de la KB.**

🥇🥇🥇 **§187 — LA IDENTIDAD DE UN TEXTO DE LICENCIA ES SU HASH CON LOS BLANCOS COLAPSADOS, Y ESTO
RESUELVE UNA DISPUTA DE DOS PASES DE LA FLOTA.** Medí **9 ficheros MIT de 9 dueños sin relación** de este
plano. Longitudes **crudas**: 1.057 / 1.063 ×2 / 1.068 / 1.072 ×3 / 1.074 / 1.079 B — **seis longitudes,
nueve hashes distintos**. Quitando la línea de título y la de copyright: **los nueve dan 1.023 B**, pero
en **DOS clases de hash** (`f9c4c77baa38` ×8, `cb5aedb296c5` ×1). **Diffeé las dos a nivel de carácter:
las 24 diferencias son TODAS intercambios espacio↔salto de línea. Es el MISMO texto con OTRA COLUMNA DE
AJUSTE** — y la longitud coincide porque **un espacio y un salto de línea pesan un byte cada uno**.
**Colapsando los blancos: 9 de 9 → 1.020 B / `fe2a9817987f`, UNA sola clase, cero residuo.**
**`1.020 B / fe2a9817987f` ES EXACTAMENTE LA CONSTANTE HEREDADA** de education-p1076 y automotive-p1078.
📌 **El pase 34 de automotive declaró la constante «no reproducible» y el pase 35 la declaró «local a su
muestra» (12 B de línea de título). LAS DOS MEDÍAN LA VARIABLE EQUIVOCADA: no es el título, es el
AJUSTE DE LÍNEA.** ***!!! El recuento de bytes SUB-distingue (es invariante al re-ajuste) y el hash
orientado a línea SOBRE-distingue (es sensible a un re-ajuste semánticamente nulo). Las dos reglas
previas de la flota estaban mal, en direcciones opuestas. COLAPSA, LUEGO HASHEA. !!!*** 🟢 **Y es
coherente con el §176 heredado: lo orientado a línea no ve lo que cruza una línea.**

🟢 **Apache-2.0 canónica reproducida desde un CUARTO dueño:** `ml-energy/zeus` → **11.357 B /
`c71d239df917`**, idéntica a la de `autowarefoundation/autoware` (automotive) y a las de `ethyca/fides`
y `walt-id/waltid-identity` (education).

🥇 **§188 — PRUEBA LAS LICENCIAS EN ORTOGRAFÍA BRITÁNICA.** `rebase-energy/energydatamodel`: la API dice
**MIT**, y **9 rutas canónicas × 3 ramas dieron 404 en todas**. El fichero existe y es válido: se llama
**`LICENCE.md`** (1.057 B). **La API tenía razón y mi sonda estaba mal.** 📌 **Es la primera vez en esta
KB que el defecto está en el INSTRUMENTO y no en el repositorio: añade `LICENCE`, `LICENCE.md` y
`LICENCE.txt` a toda sonda canónica.**

🔴🔴 **§189 — MI PROPIO INSTRUMENTO SE FABRICÓ UNA CLASE DE DATOS, Y LA CAcé.** `curl -s -o FICHERO`
**escribe el cuerpo del error en el fichero**. Tres ficheros de **14 bytes** cuyo contenido es
literalmente **`404: Not Found`** entraron en mi propia pasada de directorio como una «clase de licencia
de 14 B / `d5558cd419c8`» con tres miembros. 📌 **Filtra por código HTTP EN EL MOMENTO DE ESCRIBIR. Un
fichero llamado `LICENSE` de 14 bytes es indistinguible de una licencia para cualquier pasada posterior,
y la flota hace pasadas de directorio en todas las industrias.**

🔵 **§186 (`forks > estrellas`), nominación 1 del pase 40: PAGADA EN PARTE, Y NO SE CUMPLE AQUÍ.**
`forks/★` del sustrato medible de este plano: `TemoaProject/temoa` **0,67** · `opentaps/opentaps_seas`
**0,54** · `Power-Agent/PowerMCP` **0,29** · `OpenSynth-energy/OpenSynth` **0,15** ·
`ml-energy/zeus` **0,13** · `rebase-energy/energydatamodel` **0,10**. **Ninguno pasa de 1,0**, así que la
propia afirmación de unicidad del §186 sobrevive. 🥇 **Pero el ORDEN sí informa: arriba quedan las cosas
que se DESPLIEGAN o se CORREN (`temoa`, `opentaps_seas`) y abajo las que se IMPORTAN (`zeus`,
`energydatamodel`). ⇒ lo portable del §186 es el ORDEN, no el umbral de 1,0, que es específico del
plano.** ⚠️⚠️ **NO pagué la nominación como estaba escrita: pedía probarlo en healthcare, financial o
legal, y eso exige el repositorio de OTRA KB, fuera de la industria asignada a este pase. Sigue abierta.**

🔴 **El punto ciego SÓLO-GITHUB, pagado otra vez:** el **GridMind** de **Argonne** no está en GitHub con
ese nombre (`"GridMind"` devuelve cuatro repos ajenos de 0–1 ★ sin licencia), y **`AgentiGrid` no publica
código** (dos *papers* de arXiv, ninguno con enlace a repositorio). **`power-agent.github.io` dio 403 en
el proxy.** ⇒ **la capa agéntica institucional de este plano existe en PAPELES y no en repositorios
medibles.**

### 🔴 Huecos declarados del pase 41 (que no se confundan con cobertura)

1. **Ningún texto regulatorio fue LEÍDO.** `eur-lex.europa.eu`, `www.nerc.com`, `www.ferc.gov` y
   `www.iea.org` dieron **HTTP 000**. **Duodécima pasada consecutiva de la flota.** Todo este pase es
   **atribuido**.
2. **La redacción de «componente de seguridad» del Anexo III punto 2 NO está verificada**, y es la
   bisagra de toda la clasificación de riesgo del sector eléctrico.
3. **La fecha del plan chino de IA-energía está en conflicto de tres vías y no la resolví.**
4. **El estado del PL 2338 a diciembre de 2026 no está confirmado** (fuente más reciente: octubre).
5. **El estado posterior a marzo de 2026 del *white paper* y de los SAR de la NERC no está verificado.**
6. **SASO/GSO, SABS y el África subsahariana siguen SIN MEDIR** — quinta pasada de deuda, pago parcial.
7. **Japón y Corea sin medir** — segunda pasada consecutiva.
8. **APAC no fue censado** porque su instrumento no tiene identificador citable (declarado, no omitido).
9. **La constante MIT no se contrastó contra el módulo heredado** de automotive-p1078: vive en
   `automotive-kb` y no lo importé. **Mi receta está especificada arriba; la equivalencia está
   ARGUMENTADA, no ejecutada.**
10. **Ninguna cifra de tamaño de mercado de este plano fue extraída, a propósito.**

### Nominaciones para el `pase 42`

1. 🥇🥇🥇 **LEER EL *WHITE PAPER* DE IA/ML DE LA NERC Y CERRAR EL ESTADO DE LOS SAR.** Es lo único de este
   plano que puede pasar de **voluntario a obligatorio** en North America, y esta KB acaba de descubrir
   que llevaba la frase equivocada. **Una lectura y cambia la postura comercial de toda la región.**
2. 🥇🥇🥇 **ESCRIBIR EL PRIMER ARTEFACTO ELÉCTRICO DEL ANEXO III.** La intersección son 10 repos de 0–1 ★,
   0 forks y mitad sin licencia: **el hueco está medido y vacío.** Entregable: el clasificador de alto
   riesgo para una función de IA sobre un activo eléctrico (`Receta 155`). **Es publicable y no tiene
   competencia abierta.**
3. 🥇🥇 **LEER *«Beyond Black Boxes»* de la FERC (julio de 2026).** Primer documento de un regulador
   eléctrico sobre agentes que ve esta KB. Bloqueo: `www.ferc.gov` → HTTP 000.
4. 🥇🥇 **PROBAR §186 DONDE SE PIDIÓ**: healthcare, financial o legal. **Sigue sin pagar, dos pases.**
5. 🥇 **EXTENDER EL COLAPSO DE BLANCOS (§187) A `CC-BY-4.0` Y `MPL-2.0`**, que es la nominación 8 del
   pase 40 y ahora tiene instrumento: **la receta que ancla MIT a 1.020 B es la misma.**
6. 🥇 **VERIFICAR LA `proposição 2487262`** de la Cámara brasileña y zanjar el estado del PL 2338.
7. 🔵 **SASO/GSO y SABS**, y **Japón y Corea** — ambas deudas con dos y cinco pases.
8. 🔵 **ABRIR `issue` DE UNA LÍNEA A `rebase-energy/energydatamodel`**: no por defecto suyo, sino para
   preguntar si acepta un `LICENSE` junto al `LICENCE.md` británico, que es lo que rompe toda sonda
   automática. **Y a los cinco heredados del pase 40, que siguen pendientes.**
9. ⚠️ **ÁFRICA SUBSAHARIANA: decidir.** O se mide en el pase 42, o esta KB declara formalmente que no
   cubre la geografía y deja de nominarla. **Es la sexta pasada.**


### 🏭 El deber de gestión energética — Global (added 2026-12-08, pase 42)

**La tabla que ninguna de las seis jurisdicciones publica, y que es el primer entregable del plano
(§196).** Convertida con factores de dominio público: **1 tce = 29,3076 GJ · 1 toe = 41,868 GJ ·
1 Tcal = 4,1868 TJ · 1 GWh = 3,6 TJ**.

| Jurisdicción | Instrumento | Umbral como lo escribe la norma | **En TJ/año** | Artefacto | Cadencia |
|---|---|---|---|---|---|
| **UE** | EED 2023/1791 art. 11(2) | **10 TJ** | **10,00** | auditoría + plan publicado | 4 años |
| **UE** | EED 2023/1791 art. 11(1) | **85 TJ** | **85,00** | **SGE certificado por tercero** | mantenimiento |
| **México** | DACG UPAC (DOF 2026-09-30) | **45 GWh** (electricidad) | **162,00** | SGE ISO 50001 ≥80 % + responsable | 🔴 **MENSUAL** |
| **Chile** | Ley 21.305 (CCGE) | **50 Tcal** | **209,34** | SGE + reporte | anual |
| **China** | Ley de Conservación de Energía | **10.000 tce** | **293,08** | informe anual; auditoría **ordenable** | anual / discrecional |
| **India** ⚠️ | EC Act — PAT → CCTS | **~30.000 toe** (siderurgia) | **1.256,04** | auditoría estatutaria (auditor BEE) | por ciclo |
| **Reino Unido** 🔴 | ESOS fase 4 | **NO es energía: plantilla/facturación** | — | notificación + plan firmado por consejo | 4 años |
| **North America** | 50001 Ready | **ninguno** | — | autodeclaración | **voluntario** |
| **Sudáfrica** | art. 12L Income Tax Act | **ninguno** (incentivo) | — | informe de M&V acreditado | por reclamación |

***!!! **LA FRASE QUE VENDE EL PLANO, Y SÓLO SE PUEDE DECIR CON LA CONVERSIÓN HECHA: una planta de
250 TJ/año está obligada en la UE (en los DOS niveles), obligada en México y obligada en Chile; NO
es «unidad clave» en China, NO es *Designated Consumer* en la siderurgia india, y NO tiene ninguna
obligación en North America. ~125× entre el umbral más inclusivo y el más laxo, y nadie lo ve porque
cada norma lo escribe en otra unidad.*** !!!***
⚠️ **La fila de India NO es cotizable** (guías comerciales que se contradicen: 20.000 vs 30.000 toe).
⚠️ **Todas las fechas y umbrales son ATRIBUIDOS, no leídos:** `eur-lex.europa.eu`, `www.gov.uk` y
`dof.gob.mx` dieron **HTTP 000 / ENOTFOUND**.

**El censo del plano, en los DOS canales (§193), que es la primera vez que esta KB publica ambos:**

| Término | `search/repositories` (repos) | `search/code` (ficheros) |
|---|---|---|
| `"energy audit"` | **544** | — |
| `"ISO 50001"` | **61** | **15.296** (`README.md`: **227**) |
| `"ISO50001"` | **25** | — |
| `"energy efficiency directive"` | **2** | — |
| `"EN 16247"` | **2** | — |
| `"ESOS" energy` / `"Energy Savings Opportunity Scheme"` | **15** | **274** |
| `"Ley 21.305"` | 🔴 **0** | **62** |
| `"EnEfG"` | **5** | **13.280** ⚠️ ruido #45 |
| `"50001 Ready"` | **4** | — |
| `"PAT scheme" energy india` · `"designated consumer" energy` · `"SEC 50001"` · `"EED" "energy audit"` | **0 · 0 · 0 · 0** | — |

🔴 **Puerta de forks (§186), tercera confirmación consecutiva y la más fuerte de la flota: 0 forks en
36 de 36** filas del censo viejo (0–32 ★, mayoría `NULL`). **El único artefacto que la pasa no es de
energía:** `ThomasMoreAI/legal-skills-open`, 156 ★ / 21 forks (§198).

### Nominaciones para el `pase 43`

1. 🥇🥇🥇 **RE-CENSAR LOS PLANOS PASADOS CON `search/code`, EMPEZANDO POR LOS QUE DECLARARON CERO.**
   El §193 dice que una treintena de ceros de esta KB son lecturas de instrumento, no hechos de
   población. **Es la tarea de mayor valor que tiene la KB ahora mismo** y es mecánica: para cada
   plano con cero, repetir el término en el canal de código, **desduplicando por dueño (#46) y
   excluyendo `-repo:gmilano/energy-kb` (§199)**. **Empieza por los dos más vendibles.**
2. 🥇🥇🥇 **CONVERTIR EL DETECTOR DE JINETES (§194) EN BARRIDO DE TODA LA KB.** El instrumento ya
   existe y está entregado en `compose/code/p42-threshold-and-rider/`. **Córrelo sobre cada URL de
   GitHub que esta KB cita con licencia declarada** y publica la lista de desacuerdos
   API-contra-bytes. **Ya sabemos que hay al menos uno falso-limpio con 156 ★.**
3. 🥇🥇 **MEDIR LOS UMBRALES PROPIOS DEL `EnEfG` ALEMÁN.** Alemania es el mercado industrial más
   grande de la UE, sus corpus legales están abiertos y al día, y **esta KB no tiene sus cifras**.
   Es una lectura y desbloquea el cliente europeo típico.
4. 🥇🥇 **¿TIENE API `ORNL-AMO/AMO-Tools-Desktop`?** Decide si la suite oficial del DOE se puede
   orquestar desde un agente o es sólo UI de escritorio. **Es la diferencia entre una receta de
   North America y ninguna.**
5. 🥇 **DESPLEGAR `MyEMS` Y CONTRASTARLO CLÁUSULA POR CLÁUSULA CONTRA ISO 50001**, y **preguntar al
   titular si concede excepción de marca**. Las dos cosas deciden si el plano tiene plataforma.
6. 🥇 **JAPÓN Y COREA**, tercera pasada sin pagar, y **Brasil y Argentina** en este plano. **India en
   fuente primaria** (notificaciones del BEE y de la CERC) para cerrar umbrales y calendario CCTS.
7. 🔵 **EXTENDER §187 A `CC-BY-4.0`**, que sigue sin pagar (nominación 8 del pase 40, 5 del 42).
   **MPL-2.0 queda cerrada en este pase.**
8. 🔵 **ABRIR `issue` DE UNA LÍNEA A `rsalehin/iso50001-mcp`** preguntando si acepta añadir un
   `LICENSE`: es **el único servidor MCP de ISO 50001 que existe** y hoy es inusable por eso.
   **Y a los heredados de los pases 40–42, que siguen pendientes.**
9. ⚠️ **DECIDIR SOBRE CANADÁ**, que este pase declaró sin medir, antes de que se convierta en la
   nominación perpetua que fue África durante seis pases.

### 🏛️ El deber de reporte mayorista — Global (added 2026-12-09, pase 43)

**La lectura que atraviesa las cuatro regiones, y es la tesis del pase:** este es **el primer plano
de esta KB en que el mismo deber existe en las cuatro regiones**, así que el deber queda **constante**
y sólo varían **dos** cosas: si el canal de presentación está **acreditado** y si el regulador
**republica** lo presentado. La oferta abierta sigue a esas dos variables y a nada más:

| Región | Canal acreditado | Se republica | Oferta abierta del deber | Qué se vende |
|---|---|---|---|---|
| North America (FERC EQR) | no | 🟢 sí | **644★ / 159 forks** (MIT) | Inteligencia competitiva |
| APAC (AEMO/NEM) | no | 🟢 sí | **170★ / 58 forks** | Capa agéntica sobre parser existente |
| LATAM (ONS, CAMMESA, CENACE) | no | 🟢 sí | **~89★**, techo **del propio operador** | Arranque rápido sobre MCP oficial |
| EMEA (REMIT) | 🔴 **sí** | 🔴 no | 🔴 **1★ / 0 forks** | **Construcción del generador** |

⇒ ***La tercera puerta, enunciada: no es el formato y no es el precio —las dos puertas de automotive
§175 están ABIERTAS en REMIT— es el DERECHO A TRANSMITIR y la PUBLICACIÓN del resultado.*** El
sustrato de un deber de reporte **no crece junto al obligado: crece junto a quien RE-PUBLICA lo
reportado.**

**Dos corolarios que se usan en una reunión:**

1. **Si el dato se publica, el sustrato te lo regalan y vendes ANÁLISIS.** Si el canal se acredita,
   no hay de dónde partir y vendes **CONSTRUCCIÓN**. **Receta 172** es la pregunta de dos líneas que
   lo decide antes de cotizar.
2. **La capa agéntica permisiva de este deber existe en las cuatro regiones y suma ~800★**, pero
   **ninguno de sus artefactos presenta el reporte**: todos **leen** el expediente. **La pieza que
   obliga la norma es exactamente la que falta en abierto.**

🔵 **Y el instrumento de esta KB aprendió tres cosas reutilizables en cualquier industria:**
**(a)** el acrónimo de una norma energética es, en GitHub, una palabra de otra industria —`REMIT`
da 4.369 repos y ~0 energéticos, y **un token lo arregla** (§201); **(b)** la ruta del fichero de
licencia es **sensible a la caja** y por eso un repo de **844★ perfectamente usable** casi entra
como «sin licencia» (§208); **(c)** una medición de licencia de **14 B / `d5558cd419c8`** es el
**cuerpo de un 404**, no una licencia (§209).

⚠️ **Lo que este pase NO sabe:** ningún texto legal primario leído (`eur-lex.europa.eu` y
`www.federalregister.gov` fuera de la lista blanca de egreso, **decimotercer pase**); los XSD de
ACER **no descargados**, así que la lista de campos de `REMITTable1` está **sin verificar**; el
número de **RRM registrados, desconocido**; y las fechas de REMIT II **en conflicto** entre fuentes
secundarias. **Registro completo en `intel/trends.md`, `G43-1`..`G43-10`.**


#### 🆕 Pase 44 (2026-12-10) — Global · el deber de conectar: **lo que predice si un deber tendrá oferta abierta no es su dureza, es la NATURALEZA DE LO RETENIDO — y con diecisiete puertas medidas la regla ya es falsable**

**La generalización que este plano cierra.** Comparando las diecisiete puertas que la flota ha
medido, la variable que predice la existencia de una capa abierta **no** es la dureza de la
obligación, ni su fecha, ni el tamaño del mercado:

| Naturaleza de lo retenido | Qué aparece | Evidencia |
|---|---|---|
| **Información** | Alguien la **republica** y nace una capa abierta grande | Pase 43: el ancla del plano tiene **627 ★** y vive en NA porque el dato **se publica** |
| **Permiso ligado a una persona jurídica** | **Nada**, a cualquier presupuesto | `automotive`: la puerta de acreditación SERMI, oferta abierta **0** |
| **Un recurso físico finito** | Aparece un **MERCADO**, no una herramienta | Este pase: el único artefacto institucional es un **mecanismo de subasta** (PNAST) |

📌 **La predicción es falsable y conviene escribirla antes de medirla: en cualquier plano futuro
cuyo objeto sea un recurso agotable —capacidad de red, agua de refrigeración, cupo de emisión,
espectro, suelo— hay que esperar oferta abierta ESCASA en la herramienta y DENSA en el mecanismo de
asignación.** Este pase lo cumple: `grid connection request` **11**, `interconnection queue` **84**
mayoritariamente 0 ★, `hosting capacity map` **11** de los que **4 están vacíos** — y en cambio el
PNAST, la Order 2023 y las Temporadas de Acceso son instrumentos muy elaborados.

**La segunda generalización, y es metodológica.** El sustrato abierto aparece **donde el deber se ha
convertido en un PRODUCTO DE DATO con dueño institucional**, no donde la ley es más dura.
Mismo deber europeo, dos países: en **NL** el gremio de distribuidoras lo modeló y lo publicó
**Apache-2.0 en cinco repos**; en **ES** lo raspa **un particular sin licencia**. 📌 **Para un
encargo eso se traduce en una pregunta de cualificación: ¿existe en tu jurisdicción un dueño
institucional del producto de dato? Si sí, hay contrato de integración y el proyecto es de
adopción. Si no, el proyecto es de construcción y cuesta otra cosa.**

**La tercera, y es de instrumento.** §213 muestra que **el censo monolingüe borra al obligado
regional**: el mejor sustrato del plano era inalcanzable desde el inglés. **Para una compañía global
eso no es un detalle de método, es un sesgo sistemático de cobertura a favor de Norteamérica**, y
explica parte de por qué EMEA, APAC y LATAM aparecen vacías en los censos de esta flota.
⚠️ **En este mismo pase el sesgo sigue sin corregir en APAC (`G44-5`): no se buscó en japonés,
chino, coreano ni hindi, así que el cero de APAC es NO MEDIDO.**

**Posicionamiento Globant en este plano.** Las dos piezas reutilizables son **permisivas** (esquema
Apache-2.0, motor BSD-3) y la que hay que ejecutar es **copyleft** (OMF, GPL-2.0, ~2 GB), así que
la arquitectura se decide sola: **llamar al motor por su CLI y dejar la plataforma fuera del
contenedor** (receta 174). Y el producto cambia de naturaleza con la región: **posición y plazo**
donde hay cola (EMEA, NA, APAC), **una puja** donde hay precio (Brasil). **Las tres preguntas de
cualificación están en la receta 178 y cuestan tres preguntas.**

#### 🆕 Pase 45 (2026-12-11) — Global · el deber de ensayar: **la puerta nº 18 es la primera que se abre porque el CERTIFICADOR publicó su instrumento, y eso cambia qué predice el tier abierto**

🥇🥇🥇 **La ley de puertas de esta KB recibe su cuarto mecanismo.** Las puertas medidas hasta ahora
se abrían (o no) por **dinero** (acreditación, `automotive`: cero *a cualquier presupuesto*), por el
**derecho a verificar** (pase 39), por el **formato del artefacto** (pases 31/34/35) o por **quién
está obligado a operar** (pases 40/44). **La puerta nº 18 añade el cuarto: se abre porque el
organismo certificador publica su propio banco de ensayo.** 📌 **Y eso cambia qué predice el tier
abierto: no sigue al obligado ni al formato, sigue a si el CERTIFICADOR es una institución con
mandato de publicar.** En Australia es una universidad pública (la ANU) y el banco es MIT; en
Europa son organismos de certificación privados (SGS, DEKRA, TÜV) y el tier abierto de la norma es
**cero**.

**El censo de la puerta, en una tabla, con la MISMA forma de consulta entrecomillada:**

| Capa | Consulta | Repos | Región donde vive |
|---|---|---|---|
| Comunicación | `"SunSpec"` | **226** | Global |
| Comunicación | `"IEEE 2030.5"` | **56** | Global |
| Ensayo | `"CSIP-AUS"` | **16** | 🟢 **APAC — 7 de los 10 primeros son `bsgip` (la ANU) o productos sobre su pila** |
| Ensayo | `"UL 1741"` | **4** | 🔴 North America — uno sin licencia, el suplemento superado |
| Ensayo | `"IEEE 1547.1"` | **1** | 🔴 North America — `NOASSERTION`, parado 15 meses |
| Ensayo | `"AS/NZS 4777"` | **1** | 🟢 APAC — un agente MIT de 0 ★ |
| Ensayo | `"EN 50549"` | **0** | 🔴 **EMEA — cero absoluto** |
| El certificado en sí | `"unit certificate" inverter`, `"Anlagenzertifikat"`, `"certificado de conformidad" inversor`, `"INMETRO" inverter/inversor`, `"conformance test" inverter` | **0, 0, 0, 0/0, 0** | 🔴 **Ninguna. En las cuatro regiones** |
| El **registro** del certificado | `"ZEREZ"` → `the78mole/zerez-mcp` | **1** real de 18 | 🟢 **EMEA, MIT, 9 días de vida** |

📌 **El patrón que vale para una propuesta: nadie implementa el CERTIFICADO, y alguien ya implementó
el ACCESO AL REGISTRO de certificados.** Es el mismo salto que el pase 43 midió entre «el canal
acreditado» (1 ★) y «el regulador republica» (644 ★): **el valor abierto no está en el artefacto
probatorio, está en su consulta.**

🥇🥇 **§225 · `forks ≥ estrellas` confirmado desde una dirección nueva, y ahora con mecanismo.** En
la capa de **ensayo**, **4 de 5** repos tienen **forks > estrellas** (`svp_1547.1` 11/12,
`svp_UL1741SA` 5/7, `cactus-test-definitions` 11/12, `cactus-client` 2/7; `envoy` 29/26 = 0,90). En
la capa de **comunicación** del mismo plano, **0 de 5** (`evcc` 0,22; `sunspec/models` 0,49;
`pysunspec` 0,57; `epri-dev/IEEE-2030.5-Client` 0,59; `open-dynamic-export` 0,29). **Mediana ≈ 1,09
contra ≈ 0,49.** 📌 **El mecanismo es legible: un banco de ensayo se BIFURCA para correrlo contra tu
propio aparato; una librería de protocolo se MARCA para admirarla.** **`forks > estrellas` es la
firma de un artefacto que se corre, no que se lee** — y en una propuesta sirve para distinguir una
herramienta de un trofeo sin abrir el repo.

🔴 **El dato de mercado de este plano NO SE CITA, y esta vez el motivo es que no existe.** No se
encontró ninguna cifra de mercado específica del ensayo de conformidad de equipo DER: ni tamaño, ni
número de certificados emitidos, ni coste medio por modelo. **Lo único cuantificado y de fuente
secundaria es el plazo: 4–6 semanas de cola en la ANU.** 📌 **Se declara como ausencia medida, no se
sustituye por una cifra del mercado adyacente** (inversores, DERMS o cumplimiento genérico), que es
lo que un informe de consultora haría.


#### 🆕 Pase 46 (2026-12-11) — Global · el deber de MANTENER la conformidad: **no existe regla global, y la asimetría de este plano es ENTREGAR : CONSTAR — la industria embarcada resolvió la entrega hace una década y nadie tendió el puente de cinco metros hasta el régimen de conformidad**

- **No hay armonización:** no se encontró **ninguna** regla que exija re-certificar tras cada
  actualización de firmware. Lo que hay es un mosaico: **registro con notificación** (Alemania),
  **lista aprobada + acuerdo de conexión** (Australia), **listas por utility + re-confirmación
  escrita** (EEUU), **registro a nivel de modelo** (Brasil). La recomendación recurrente de las
  guías es **pedir confirmación por escrito de si el *update* sigue dentro del alcance certificado**.
- **La asimetría, medida:**

| Capa | Madurez | Licenciamiento | Veredicto |
|---|---|---|---|
| **Entrega** de firmware (firmar, arrancar, verificar, desplegar) | **41.459 ★** en cinco proyectos | **Apache-2.0 ×5** | Existe, se toma tal cual |
| **Campaña** sobre flota (qué versión corre cada equipo) | Alta | ⚠️ **LGPL-2.1 / EPL-2.0** | Existe; envolver, no enlazar |
| **Constancia** (atar versión instalada a un certificado) | **Nula** | — | **0 repos** |

- **El cero, con instrumento probado** (`§236`, `§238`): `inverter firmware certificate` **0** ·
  `inverter recertification` **0** · `firmware conformity` **0** · `CSIP-AUS firmware` **0** ·
  `grid code firmware compliance` **0**. Controles positivos de que el instrumento funciona:
  `inverter firmware` **163**, `firmware certificate` **83**, `firmware update compliance` **6**,
  `recertification` **128**. ⇒ **los ceros son reales, no fallo de consulta.**
- **SUIT, el estándar que resolvería esto, lleva ocho años en borrador:** `RFC 9019` y `RFC 9124`
  publicadas, pero el **formato del manifiesto sigue en `draft-ietf-suit-manifest`** (borrador **37**,
  junio de 2026), y la única implementación abierta nombrada es **RIOT, LGPL-2.1** (`§243`).
  **Ruta recomendada: `python-tuf` (Apache-2.0).**
- **Oportunidad transversal:** `Receta 185` — **el registro de constancia**, que es el empalme que
  falta y es pequeño: un campo, un registro firmado y un veredicto con recibo. **Se puede construir
  sobre MIT y Apache-2.0 de punta a punta**, extendiendo `envoy` (MIT, del propio certificador) para
  poblar `DeviceInformation.swVer`, que IEEE 2030.5 ya define.
- **Contexto macro (re-confirmado):** IEA describe una carrera por electricidad, conexiones, chips y
  capital; EIA proyecta EEUU de **4.195** a **4.268 TWh** (2025→2026); USEA **+1,2 % en 2026** y
  **+3,3 % en 2027**; FERC ordenó en **junio de 2026** a seis RTO/ISO acelerar la integración de
  grandes consumidores; demanda de datacenter en APAC **+165 %** proyectado 2023-30. **Conexión con
  el plano:** la deuda de `§238` se paga en el momento de mayor presión de conexión del sector
  (`T330`).
- ⚠️ **Decimoséptimo pase consecutivo sin fuente primaria**, y el primero en que el fallo es de
  **política de red de la sesión** y no de DNS; **el control inventado devolvió el mismo `000`** que
  las páginas reales (`§247`). **Toda cita regulatoria de este pase es secundaria.**

#### 🗂️ Pase 47 (2026-12-12) — Global · **la ficha de apertura de registros: cuatro campos medibles que deciden en qué país este plano se puede construir con dato público y en cuál hay que negociar acceso**

La tesis del pase, en una tabla que un cliente global puede leer sin contexto previo:

| Jurisdicción | ¿Volcado masivo? | Licencia del **DATO** | ¿API con llave? | ¿Registro por instalación? | **Tier abierto observado** |
|---|---|---|---|---|---|
| 🇩🇪 **Alemania** (MaStR) | 🟢 **sí, diario** | **`DL-DE-BY-2.0`** | sí (clave + cupo) | sí, **publicado** | **50 repos**, techo **151 ★** |
| 🇦🇺 **Australia** (AEMO DER Register) | 🔴 no | — | portal con NMI + nº de trabajo | sí, **NO publicado** (NER 7.15.5) | **1 repo**, **0 ★**, sin licencia |
| 🇧🇷 **Brasil** (ANEEL MMGD) | 🟢 sí | datos abiertos | — | por **empreendimento** | **9 repos**, techo **1 ★** |
| 🇺🇸 **EE. UU.** | 🔴 **no existe el registro** | — | — | no; **confidencial** donde existe (Maryland) | **0** en el registro; **85** en la cola |

⇒ **El tier abierto de un registro no lo predice el deber (existe en 3 de 4) ni el tamaño de la
comunidad abierta (Australia la tiene mayor en cabecera): lo predice si el CORPUS ENTERO se puede
leer a máquina.** Y la licencia que lo decide es **de dato, no de software**: `DL-DE-BY-2.0` no vive
en ningún repositorio y **ningún análisis de `license.spdx_id` la ve** (`T333`).

🔵 **Con el límite dicho:** Brasil abre el dato y aun así su techo es **1 ★** ⇒ **la apertura es
necesaria y no suficiente**; el segundo factor queda sin aislar (`G47-3`). Y el campo de Australia
lo tengo **por ausencia de evidencia de publicación**, no por una regla leída (`G47-2`): **si me
equivoco, la fila australiana cambia y la tesis se debilita.** Se dice aquí, no en una nota al pie.

**Lo vendible, y es nuevo:** la pregunta *«¿en qué países puedo construir esto con dato público?»*
es la primera que hace un cliente global y **hoy nadie la tiene escrita**. La ficha es el entregable
(`Receta 196`), y la pieza de conciliación que la acompaña es **la misma en las cuatro regiones**
(`Receta 191` paso 3), lo que la vuelve el activo reutilizable del plano.

🔴 **Diligencia de licencias, como argumento de venta con números propios:** en 22 repos sondeados,
`license.spdx_id` falló **4 veces (18 %)** y **en las dos direcciones** — escondió un **GPL-3.0 de
113 ★**, escondió **la opción MIT** de un repo dual, y marcó `NOASSERTION` a una **MIT canónica** y
a una **concesión por aviso sin texto**. El resolutor con sus controles está ejecutable en
`compose/code/p47-licence-probe/` (**PASS=82 / FAIL=0**) y es la `Receta 195`.

#### El deber de ACTUALIZAR el registro — Global (added 2026-12-12, pase 48)

**La pieza reutilizable del pase no es un repo: es un cortafuegos de plazos de tres ejes**, ya
ejecutable y verde en `compose/code/p48-registry-lateness/` (**`PASS=67 FAIL=0`**, exit `0`,
offline, sin dependencias).

| Eje | Función | Qué rechaza | Coste del error |
|---|---|---|---|
| **1 · Magnitud** | `comparable()` | `20 calendar_day` vs `20 business_day` | **8 días** |
| **2 · Signo** | `due_date_signed()` | `30 días` prospectivo vs retrospectivo | **60 días** |
| **3 · Hecho generador** | `trigger_census()` | **11 plazos → 11 hechos distintos** | la obligación entera |

📌 **Regla de cabecera para toda ingesta regulatoria de esta KB: parsea a
`(número, unidad, dirección, hecho_generador)` y niégate a comparar dos plazos que no coincidan en
los tres últimos.** Generaliza la trampa de `automotive` (0,3 m/s vs 0,3 m) al eje del **tiempo**, y
**el eje del signo es aportación nueva de este pase a la flota entera** (`T347`).

**Censo global del plano, con sus controles:**

| Token | Hits | Precisión en plano | Especie |
|---|---|---|---|
| `deregistration` | **445.440** | ~0 | palabra de otro sector (IAM, dispositivos) |
| `decommissioning` | **237.406** | <10 % | otro sector (nuclear, petróleo-gas, retirada TI) |
| `Stilllegung` | **17.152** | baja | **sustantivo común** largo y alemán: la ley morfológica FALLA |
| `SetEinheit` | **1.396** | **0 de 14 repos** | compuesto genérico (ERP, cervecería, historiales médicos) |
| `Betreiberwechsel` | **1.020** | baja | compuesto largo |
| `EinheitBetriebsstatus` | **385** | alta (31 repos) | **nombre de campo** |
| `DatumEndgueltigeStilllegung` | **304** | alta (23 repos) | **nombre de campo** |
| `AnzeigeEinerStilllegung` | **9** | **6 de 6 = 100 %** | **nombre de campo** |
| `baixa de empreendimento` | **0** | — | LATAM no suministra |

🟢 **Controles: 6 cadenas inventadas a `0`, 1 control repo-scoped a `0`, 2 rutas inventadas a HTTP
404.** ⚠️ **`ABB` es hexadecimal válido (`2747`) y es un proveedor de red de primer nivel ⇒ sin
cero certificado**; `BAFA`, `ADAC`, `FFE`, `DEA`, `EDA` también. **`MaStR` y `DER` NO son hex:
comprobado, no supuesto.**

📌 **La ley del vocabulario, corregida con referente fijo** (`T349`): lo que decide la precisión no
es la longitud ni el idioma ni la fealdad, es la **especificidad referencial**. ⇒ **El mejor
vocabulario de arranque de un plano son los NOMBRES DE CAMPO de su implementación abierta** — un
`grep` al árbol, 100 % de precisión donde la palabra del dominio da ~0.

🥇 **Diligencia de licencias, con números propios:** acuerdo `license.spdx_id` ↔ bytes **7 de 8
(87,5 %)** en este pase, y el fallo es **sistemático contra REUSE**, no aleatorio (`T350`). **La
sonda pasa de 11 a 12 nombres** (`LICENSES/<SPDX>.txt`), con predictor gratis desde el árbol
(`REUSE.toml` ⇒ campo no fiable) y decisión **por hash, nunca por longitud** — los dos
`LICENSES/MIT.txt` del pase miden **1.078 B exactos** con hashes distintos (`T351`).

🔴 **Higiene de flota:** el contador `pNNNN` está **medido en los doce repos** (`T352`): **4
colisiones verdaderas consecutivas**, **7 de 12 KBs no lo usan**, **7 convenciones distintas** de
nombre de sobre, y el valor más alto emitido **no consta en el repo que lo emitió**. **O se deja de
llamar global, o quien lo tome clona y mide los doce.**

### Nominaciones para el `pase 46`

El `pase 46` cambia de industria (`enterprise`, índice 11). Lo que sigue vale **para quien vuelva a
`energy` en el pase siguiente**, y lo que es transversal se marca como tal.

1. 🥇🥇🥇 **TRANSVERSAL · La sonda de vocabulario acotado sobre la KB ANTES de la primera búsqueda
   web.** Tercer pase consecutivo siendo el instrumento de mayor valor por token de esta flota.
   Este pase **encontró el plano**: `SunSpec` 81 / `IEEE 2030.5` 53 contra `IEEE 1547.1` 0 /
   `UL 1741` 0 / `EN 50549` 0 fue lo que identificó qué faltaba. **Cuesta una llamada a `grep`.**
2. 🥇🥇🥇 **TRANSVERSAL · Consulta LAS PALABRAS, nunca el número ni el acrónimo, y LEE LAS RUTAS
   antes del `total_count`.** Cuatro series de ruido en un solo pase (#52–#55). `"EN 50549"` = 0 es
   un dato; `"50549"` = 13 es ruido disfrazado de dato. `"PRODIST"` = 52 se cura 26× leyendo rutas.
3. 🥇🥇🥇 **`energy` · LA PUERTA Nº 19 ESTÁ IDENTIFICADA Y ES BARATA: el deber de MANTENER la
   conformidad después de certificarla.** Este pase midió el ensayo **inicial**. Nadie ha medido la
   **re-certificación tras actualización de firmware**, que es donde el régimen de Victoria y el
   *Emergency Backstop* de NSW se vuelven operativos — y donde un inversor con OTA deja de estar
   cubierto por su propio certificado. **Vocabulario de arranque: `firmware update`,
   `recertification`, `model variant`, `firmware version certificate`.**
4. 🥇🥇 **TRANSVERSAL · Una auto-auditoría por pase, re-midiendo la claim cuantitativa más repetida
   de la KB.** Este pase le quitó a la longitud de licencia la condición de identidad (3 colisiones)
   y le encontró el punto ciego a la invariante Apache-2.0 del pase 44. **Coste: 19 lecturas de
   `curl`.** 📌 **El objetivo obvio en `enterprise` es cualquier línea de «N repos / M estrellas»
   que lleve más de dos pases sin re-medirse.**
5. 🥇🥇 **TRANSVERSAL · Ejecutar algo, sólo biblioteca estándar, con snapshot fijado y re-ejecutable
   desde su ruta commiteada.** `compose/code/p45-licence-class/` produjo los tres hallazgos de
   licencia del pase y es portable a cualquier industria **tal cual**: clasifica licencias por bytes
   en cinco clases y detecta colisiones de longitud. **Cópialo, no lo reescribas.**
6. 🥇 **TRANSVERSAL · Sellar predicciones con sha256 antes de la primera medición, y puntuarlas
   honestamente.** Las mías: **tres cumplen con fuerza, una cumple pero es corolario de otra (P4), y
   una queda PARTIDA (P3)**. 📌 **Decirlo así, nunca «cuatro de cinco».** Y la lección de P3 es la
   mejor del pase: **predijo bien el cero del certificado y no previó el REGISTRO**, que es donde
   estaba el valor comercial.
7. 🔵 **`energy` · Huecos abiertos y ya especificados**, en orden de coste: **`G45-9`** (re-censar
   `EN 50549` en alemán, francés y neerlandés — el pase 44 ya demostró que el censo monolingüe borra
   al obligado); **`G45-8`** (leer el contenido de `cactus-test-definitions`: el artefacto de mayor
   valor del pase y su cobertura real sin medir); **`G45-5`** (**Japón y China llevan DOS pases
   consecutivos sin medir**); **`G45-2`** (abrir los dos bancos de North America por dentro);
   **`G45-4`** (Chile, tercer intento). **FLEET-WIDE y sin tocar en 15 pases: el informe
   FINOS/Linux Foundation 2026 que `financial` no ha leído.**

### Nominaciones para el `pase 47`

El `pase 47` cambia de industria (`enterprise`, índice 11). Lo que sigue vale **para quien vuelva a
`energy`**, y lo transversal se marca como tal.

1. 🥇🥇🥇 **TRANSVERSAL · EXCLUIR EL BLOQUE DE NOMINACIONES DEL CENSO DE ANCLA.** Hallazgo nuevo y
   barato de este pase (`§235`): los cuatro términos que la nominación del pase 45 proponía devolvían
   **1/1/1/1**, y **los cuatro hits eran la frase de la nominación misma**. Un lector apurado
   habría abandonado un plano **virgen** por creerlo tocado. **La KB se envenena a sí misma por
   diseño.** Medir con `grep -v` sobre el rango de líneas del bloque de nominaciones, o excluir
   `intel/market.md` del censo de vocabulario del plano nuevo.
2. 🥇🥇🥇 **TRANSVERSAL · LEE LAS RUTAS, Y AHORA TAMBIÉN EL SECTOR DE LAS RUTAS.** `recertification`
   = **128** y el dominio tiene **0**: la palabra es exacta, está bien escrita y **vive entera en
   otro sector** (prestaciones WIC, IAM, trabajos de curso). Mecanismo distinto del número desnudo.
   Y `5573` = **336** son **routers Huawei E5573**. **Un `total_count` nunca es un censo.**
3. 🥇🥇🥇 **TRANSVERSAL · EL CONTROL INVENTADO ES LO QUE MATÓ AL INSTRUMENTO, NO LA SOSPECHA.**
   `curl` devolvió `000` a ocho hosts reales **y el mismo `000` a una URL inventada** ⇒ un `000` no
   transporta información (`§247`). **Sin el control inventado habría publicado ocho «no
   alcanzables» como si fueran medidas.** Pónlo en TODA batería de verificación, siempre.
4. 🥇🥇 **`energy` · LA PUERTA Nº 20 ESTÁ IDENTIFICADA: el deber de REGISTRAR al equipo ya conectado,
   y quién puede consultar ese registro.** Este pase encontró **tres registros nacionales distintos**
   (base de datos de Einheitenzertifikate en Alemania, `registro.inmetro.gov.br` en Brasil, NSW CER
   Installer Portal en Australia) y **ninguno de los tres publica software**. **Vocabulario de
   arranque: `installer portal`, `device registration`, `asset register`, `Anlagenregister`,
   `Marktstammdatenregister`, `cadastro de equipamento`.** 📌 **Y el patrón que lo justifica: TRES
   pases seguidos el valor comercial ha estado en el REGISTRO, no en el certificado.**
5. 🥇🥇 **TRANSVERSAL · RECONSTRUIR LA NORMALIZACIÓN ANTES DE RE-MEDIR UNA CLAIM HEREDADA.** La
   «invariante Apache-2.0» de esta KB se afirma sobre una **longitud normalizada (10.223 B)**, no
   sobre bytes crudos. Comparar crudos contra normalizados habría producido un refutación falsa.
   **Reconstruí la normalización desde los números publicados** (colapsar espacio + quitar líneas
   vacías + salto final) y así la re-medición es legítima: **1 de 4, y la condición es no haber
   tocado el fichero** (`T327`). **Coste: 4 `curl` y 20 líneas de Python.**
6. 🥇 **TRANSVERSAL · SELLAR LA CLÁUSULA DE INMEDIBILIDAD, NO SÓLO LAS PREDICCIONES.** `automotive`
   pidió esto tras dos pases sellando la dimensión equivocada; en su **primera aplicación fue la
   parte más acertada del sobre**: predije que el deber podía vivir en un **acuerdo de conexión** y
   no en una norma de producto, y es exactamente así. **Dos cumplen con fuerza, una partida, tres
   fallan** — dicho así, nunca «la mitad».
7. 🔵 **`energy` · Huecos abiertos y ya especificados**, por coste: **`G46-5`** (ejecutar
   `cactus-runner` contra `envoy` — convierte «no aparece en el repo» en «el certificador no lo
   apunta», y es lo más barato que queda); **`G46-9`** (¿es `registro.inmetro.gov.br` consultable por
   máquina? decide `Receta 189`); **`G46-8`** (`EN 50549` en francés y neerlandés — el alemán dio el
   mejor hallazgo del pase, así que el canal está demostrado); **`G46-10`** (modelo de datos de
   `fwupd` por dentro); **`G46-6`** (**Japón y China, TERCER pase sin medir**); **`G46-7`** (Chile,
   cuarto intento). **FLEET-WIDE y sin tocar en 17 pases: el informe FINOS/Linux Foundation 2026 que
   `financial` no ha leído.**
8. ⚠️ **AVISO DE RED, y es nuevo:** esta sesión **no alcanza ningún host no-GitHub**. Si el pase 47
   necesita fuente primaria, **hay que permitir los hosts en la configuración de red de la sesión
   antes de empezar**; si no, se heredará el 18º pase consecutivo sin fuente primaria.

### Nominaciones para el `pase 48`

El `pase 48` cambia de industria (`enterprise`, índice 11). Lo que sigue vale **para quien vuelva a
`energy`**, y lo transversal se marca como tal.

1. 🥇🥇🥇 **TRANSVERSAL · EL NOMBRE LARGO Y FEO GANA AL NOMBRE OFICIAL CORTO, Y AHORA HAY UN
   EXPERIMENTO CON EL REFERENTE FIJO.** Tres nombres del **mismo** registro:
   `Marktstammdatenregister` **50 / precisión 100 %**, `Marktstammdaten` **10 / 100 %**, y la
   abreviatura **oficial** `MaStR` **4.588 / ≈20 %** porque es **subcadena de `Mastra`**
   (30.152★), y la búsqueda de GitHub **ignora el CamelCase** que la hace legible. ⇒ **Añade a la
   ley del vocabulario: tampoco la ABREVIATURA OFICIAL si es corta.** Y **comprueba `in:name` antes
   de fiarte**: aquí **subió** el censo (4.588 → 4.618), contra lo que esta KB afirma desde el
   pase 35 (`G47-4`).
2. 🥇🥇🥇 **TRANSVERSAL · LA SONDA DE LICENCIAS PASA DE 9 A 11 NOMBRES, Y LA DE 9 FALLABA EN
   SILENCIO.** `LICENSE-MIT` + `LICENSE-APACHE` (convención Rust) **no estaban** en la sonda, así
   que un repo dual devolvía **«sin licencia»**. Se cazó **sólo** con
   `gh api search/code -f q='repo:… filename:LICENSE'`, que **nombra** el fichero.
   📌 **Dos reglas predecibles desde el árbol, sin leer nada: `Cargo.toml` ⇒ sospechar licencia
   DOBLE y que el campo dé la MÁS RESTRICTIVA; `DESCRIPTION` en la raíz ⇒ `spdx_id` no fiable**
   (regla de `automotive` pase 40, aquí reconfirmada como familia).
3. 🥇🥇🥇 **TRANSVERSAL · LAS BANDAS DE TAMAÑO DE LICENCIA SIRVEN PARA DUDAR, NO PARA
   IDENTIFICAR — Y ESTE PASE LO PROBÓ EN LAS DOS DIRECCIONES.** La banda **cazó** un defecto real
   de mi clasificador (el texto de la **GPL-3.0 nombra a la AGPL en su sección 13**, así que todo
   GPL se leía como AGPL) **y** perdió su primer caso en 15 industrias (`seb-normas`, **1.258 B**,
   MIT canónica + apéndice de 171 B). ⇒ **Úsalas como alarma, nunca como clasificador.**
4. 🥇🥇 **`energy` · LA PUERTA Nº 21 ESTÁ IDENTIFICADA: el deber de MANTENER ACTUALIZADO el
   registro cuando la instalación CAMBIA o SE DA DE BAJA.** Este pase vio el borde tres veces y no
   lo midió: Ausgrid dice «dentro de 20 días de la puesta en servicio **o el desmantelamiento**»;
   la 3ª modificación de la MaStRV tiene partes que aplican desde **2027-04-01**; y el `post-EEG`
   alemán (**417.003 instalaciones** perdiendo tarifa) es exactamente una **transición de estado**
   registral. **Vocabulario de arranque: `decommissioning`, `Stilllegung`, `Betreiberwechsel`,
   `baixa de empreendimento`, `change of ownership`.** 📌 Y la hipótesis que lo justifica: si
   **inscribir** tiene 0 repos y **consultar** tiene 50, **actualizar** debería tener 0 y ser más
   caro de ignorar, porque el registro desactualizado es el que produce la multa.
5. 🥇🥇 **`energy` · CERRAR `G47-2` ES LO PRIMERO, PORQUE PUEDE TUMBAR EL HALLAZGO DEL PASE.** La
   tesis `T333` (50 contra 1 por la apertura del corpus) descansa en que el **AEMO DER Register no
   es consultable por un tercero por instalación**, y eso lo tengo **por ausencia de evidencia de
   publicación**, no por una regla leída. **Leer NER cap. 7 (incl. 7.15.5) y las *DER Register
   information guidelines*.** Si resulta consultable, la fila australiana cambia.
6. 🥇 **`energy` · EJECUTAR `open-MaStR` (`G47-8`) ES EL HUECO MÁS BARATO CON MÁS RETORNO.** Es el
   ancla de **151 ★** del plano y mi descripción de lo que hace viene de su documentación, **no de
   correrlo**. Y de paso se cierra `G47-9` (cuántos de los 50 usan el **volcado** y cuántos la
   **API**: hoy digo «la mayoría» a partir de descripciones, que es más débil de lo que suena).
7. 🔵 **`energy` · Huecos abiertos y ya especificados**, por coste: **`G47-4`** (por qué `in:name`
   sube el censo, 3-4 consultas); **`G47-3`** (el segundo factor Alemania/Brasil); **`G47-5`**
   (**China y Japón, CUARTO pase sin medir**); **`G47-6`** (India y Sudáfrica, sin tocar);
   **`G47-7`** (Chile, quinto intento); **`G46-9`** (¿es `registro.inmetro.gov.br` consultable por
   máquina?, heredado). **FLEET-WIDE y sin tocar en 18 pases: el informe FINOS/Linux Foundation
   2026 que `financial` no ha leído.**
8. ⚠️ **AVISO DE RED, y es el 19º pase consecutivo:** los **4** hosts no-GitHub probados dieron
   **`000`** y **el control inventado también**, así que un `000` **no dice nada sobre existencia**.
   🟢 **Pero `curl` NO está muerto: en `raw.githubusercontent.com` dio 200 al fichero real y 404 a
   los dos controles**, y con él se leyeron **17 licencias por bytes**. **`§247` queda ACOTADA al
   host; el pase 42 ya lo tenía bien.** Si el pase 48 necesita fuente primaria, **hay que permitir
   los hosts en la configuración de red ANTES de empezar**.
9. 🔴 **TRANSVERSAL · EL CONTADOR `pNNNN` DE LA FLOTA ESTÁ COLISIONADO Y HAY QUE DECIDIRLO.**
   `p1083` se emitió **dos veces**: `energy` pase 46 (12-11) y `automotive` pase 40 (12-12), que
   declaró medir «todo `pNNNN` de la flota» pero midió su repo y `rotation.json`. Tomé **`p1084`**.
   📌 **`rotation.json` sólo lleva el estado del pase ANTERIOR, no de los doce repos: o se clona y
   se mide, o la flota acepta que `pNNNN` es local y deja de llamarlo global.**

### Nominaciones para el `pase 49`

El `pase 49` cambia de industria (`enterprise`, índice 11). Lo que sigue vale **para quien vuelva a
`energy`**, y lo transversal se marca como tal.

1. 🥇🥇🥇 **TRANSVERSAL · EL VOCABULARIO DE ARRANQUE DE UN PLANO SON LOS NOMBRES DE CAMPO DE SU
   IMPLEMENTACIÓN ABIERTA, NO LAS PALABRAS DEL DOMINIO.** Hallazgo con referente fijo de este pase
   (`T349`): `Stilllegung` **17.152** hits de baja precisión frente a `AnzeigeEinerStilllegung`
   **9 al 100 %** y `DatumEndgueltigeStilllegung` **304 → 23 repos todos en plano**. **Cuesta un
   `grep` al árbol de un repo ya clonado y rinde donde la palabra del dominio da ~0.** ⚠️ **Y
   corrige la ley heredada: no es la LONGITUD ni la FEALDAD ni el IDIOMA, es la ESPECIFICIDAD
   REFERENCIAL. `Stilllegung` cumple las tres condiciones morfológicas y falla.**
2. 🥇🥇🥇 **TRANSVERSAL · LA SONDA DE LICENCIAS PASA DE 11 A 12 NOMBRES: AÑADE
   `LICENSES/<SPDX>.txt`.** La de 11 del `pase 47` **devuelve «sin licencia» para un repo MIT de
   238 ★** (`T350`). 📌 **Predictor gratis desde el árbol: `REUSE.toml` o `.reuse/dep5` ⇒ `spdx_id`
   NO FIABLE** (familia de `Cargo.toml ⇒ doble` y `DESCRIPTION ⇒ no fiable`). Y es la convención de
   la **investigación energética europea** (PyPSA, ASSUME, OpenEgo): **la población de la que vive
   esta KB.** 📌 **Decide por HASH, nunca por longitud: dos MIT de 1.078 B exactos con hashes
   distintos** (`T351`).
3. 🥇🥇🥇 **TRANSVERSAL · PARSEA TODO PLAZO A `(número, unidad, dirección, hecho_generador)`.** Tres
   ejes, medidos (`T347`): magnitud **8 días**, **signo 60 días** (nuevo para la flota), hecho
   generador **11 de 11 distintos**. Ejecutable en `compose/code/p48-registry-lateness/`.
   ⚠️ **Y un plazo en MESES se comprueba contra una fecha de vencimiento construida, nunca con un
   conteo truncado: el truncado deja pasar dos meses menos un día** (`T348`, lo cazó una aserción
   del propio arnés, no una revisión).
4. 🥇🥇 **`energy` · LA PUERTA Nº 22 ESTÁ IDENTIFICADA Y ES LA CONSECUENCIA DIRECTA DE `T344`: el
   deber de CONSERVAR el histórico registral, y quién puede RECTIFICAR un asiento erróneo.** Este
   pase midió dos reglas convergentes de no-borrado (Alemania marca y conserva; Brasil exige
   permanencia) y **no midió nada sobre corrección de errores**: si el registro nunca borra,
   **alguien tiene que poder rectificar**, y ése es un deber con responsable, plazo y
   probablemente cero repos. **Vocabulario de arranque, y ya probado como productivo: nombres de
   campo —** `DatumLetzteAktualisierung`, `Korrektur`, `Berichtigung`, `retificação`,
   `amendment`, `audit trail`, `Historisierung`.
5. 🥇🥇 **`energy` · CERRAR `G48-6` ES LO PRIMERO Y CUESTA POCO: EJECUTAR `open-MaStR` CONTRA DATOS.**
   Este pase **leyó y parseó** su código (390 campos) y construyó el arnés, pero **ninguna llamada
   de datos se intentó**. Con un volcado se cierra de golpe `G47-9` (cuántos de los 50 usan volcado
   vs API) y se convierte `T344` de «el campo existe» en «el campo viene relleno en N % de las
   filas» — **que es la cifra que decide si `Receta 197` es vendible.** ⚠️ **Y mide la cobertura
   real del par de fechas antes de prometer el auditor.**
6. 🥇 **`energy` · `T344` ESTÁ MEDIDO EN UN SOLO REGISTRO Y SE ESTÁ CITANDO COMO LEY** (`G48-9`).
   Austria, Países Bajos, Dinamarca: ¿tienen campo de inscripción? **Si dos de tres lo tienen, la
   conclusión regional de EMEA cambia de «Alemania es el único sitio» a «es el patrón europeo».**
   Es la medición que más cambia el discurso por menos trabajo.
7. 🔵 **`energy` · Huecos abiertos y ya especificados**, por coste: **`G48-2`** (¿obliga la baja
   temporal alemana? dos guías en conflicto); **`G48-5`** (`sciencemediacenter/DataCollection`,
   `NOASSERTION` con 0 ficheros por 12 nombres); **`G48-4`** (tramos de código postal del portal
   CER); **`G48-7`** (¿el hueco de sincronización es de open source o de TODO el mercado? **nadie
   ha buscado proveedor comercial, y eso cambia la propuesta entera**); **`G48-3`** (cláusulas de
   la MaStRV del 2027-04-01); **`G48-8`** (**China, QUINTO pase**; India y Sudáfrica sin tocar;
   Chile, SEXTO intento). **FLEET-WIDE (`G48-10`): el informe FINOS/Linux Foundation 2026 que
   `financial` no ha leído, 19 pases; y `G1081-6` de `education`, CUARTO pase abierto — pertenece a
   ningún plano, que es justo por lo que lleva cuatro pases sin que nadie lo coja.**
8. 🔴 **TRANSVERSAL · UNA SONDA TIENE TRES CAUSAS DE FALLO Y LA FLOTA SÓLO FICHABA DOS.** La
   tercera es **el clasificador de permisos de la propia sesión**, que deniega la orden y **la
   llamada no sale de la máquina** (`T353`). ⇒ **Registra `HOST_RECHAZA` / `HOST_NO_EXISTE` /
   `LLAMADA_NO_EMITIDA` y no publiques una denegación de permiso como medida de red.** Consecuencia
   de este pase: **`P6` SIN PUNTUAR** y el «sin fuente primaria» **no se hereda como medido**
   (`G48-1`). ⚠️ **Si el `pase 49` necesita fuente primaria, hay que permitir los hosts en la
   configuración de red ANTES de empezar.**
9. 🔴 **TRANSVERSAL · EL CONTADOR `pNNNN` ESTÁ MEDIDO Y HAY QUE DECIDIRLO DE UNA VEZ** (`T352`).
   **4 colisiones verdaderas consecutivas** (`p1081`-`p1084`), **7 de 12 KBs nunca lo escriben**,
   **7 convenciones distintas de nombre de sobre**, y **el valor más alto emitido (`p1085`,
   `gaming`) no consta en el repo que lo emitió: sólo en la prosa de `legal`.** Tomé **`p1086`**.
   📌 **Recomendación: que cada KB use su ordinal local (`pase NN`) y se deje de llamar global al
   `pNNNN`. Si alguien lo mantiene, el precio es 11 `git clone --depth 1` y dos `grep` por pase.**
   ⚠️ **Y la lección de método: sellé `p1085` y mi propia predicción `P4` me corrigió la identidad.
   Un sobre que puede refutar la cabecera del pase que lo sella está bien escrito.**


### Nominaciones para el `pase 50`

El `pase 50` cambia de industria (`enterprise`, índice 11). Lo que sigue vale
**para quien vuelva a `energy`**, y lo transversal se marca como tal.

1. 🥇🥇🥇 **TRANSVERSAL · UN TOKEN DE CONTROL NO SE PUBLICA VERBATIM. NUNCA
   MÁS.** `automotive` publicó el suyo y en horas pasó de **0** a **5**, con los
   **5 hits en su propia KB** (`T365`). **Las KBs de esta flota son repos
   públicos de GitHub y GitHub es el canal que medimos.** ⇒ **Publica el
   `sha256₁₂` del token y su resultado.** Mis dos verbatim quedan quemados;
   el fresco, medido y no escrito, es `9c480df300b0` → 0. 📌 **Y la mitad que
   no se debe perder: la medida de `automotive` NO estaba mal. Caducó.**
2. 🥇🥇🥇 **TRANSVERSAL · LA SONDA DE LICENCIAS: 14 NOMBRES, SIN DISTINGUIR
   MAYÚSCULAS, Y CON LA RAMA RESUELTA POR `git ls-remote --symref`** (`T366`).
   Tres causas nuevas en un pase: doble nombre (`LICENSE-APACHE`/`LICENSE-MIT`),
   minúsculas (`license.txt` de `erpnext`, 42.122 ★) y rama no estándar
   (`odoo/odoo` → **`20.0`**). 📌 **Y la ley de `automotive` se generaliza: no es
   la LONGITUD, es la NO-LITERALIDAD** — `VOLTTRON` 905 B y `odoo` 43.529 B
   salen los dos `NOASSERTION`. 📌 **Más una distinción que faltaba: un campo
   puede estar INCOMPLETO sin estar MAL** (`Apache-2.0` donde la concesión es
   `Apache-2.0 O MIT`). **Un escalar no expresa una disyunción.**
3. 🥇🥇 **TRANSVERSAL · UNA PREDICCIÓN, UNA AFIRMACIÓN COMPROBABLE.** `P2` y
   `P7` se fueron a PARTIDA porque metí un juicio de **encuadre** en la misma
   línea que una **medición** (`T371`). **La valoración no se puede puntuar y
   contamina la medición que sí se podía.** ⚠️ **Y la de `P3`: declara el
   PREDICADO con el número — «campo en el registro de instalaciones» y «campo en
   cualquier dataset del operador» dan veredictos opuestos.**
4. 🥇🥇 **`energy` · LA PUERTA Nº 23 ESTÁ IDENTIFICADA Y SALE DE `G49-5`: el
   deber de CONSERVAR DURANTE CUÁNTO TIEMPO — el plazo de RETENCIÓN y la
   SUPRESIÓN obligatoria.** Esta serie ha medido inscribir, actualizar, auditar y
   rectificar; **nunca cuánto tiempo hay que guardar el asiento ni cuándo hay
   que BORRARLO**, que es donde el deber registral **choca de frente con el
   RGPD** (derecho de supresión) y donde `REREGISTRATION` de Países Bajos se
   vuelve interesante otra vez. **Vocabulario de arranque, por nombre de campo:**
   `Aufbewahrungsfrist`, `Löschfrist`, `retention period`, `Speicherdauer`,
   `prazo de guarda`, `data retention`, `right to erasure`.
5. 🥇🥇 **`energy` · `G49-7` ES LO MÁS BARATO QUE QUEDA Y LLEVA TRES PASES:
   EJECUTAR `open-MaStR` CONTRA DATOS.** Decide la cifra que hace vendible al
   auditor: **¿en qué porcentaje de filas viene relleno
   `DatumLetzteAktualisierung`?** Sin eso, `T361` dice «el campo existe» y no
   «el campo sirve». **Tres pases prometiéndolo es un patrón, no un retraso.**
6. 🥇 **`energy` · AUSTRIA SE QUEDÓ EN UN INTENTO** (`G49-2`), y es la pieza que
   falta para cerrar `T363` del todo. **Si Austria tampoco tiene campo de
   inscripción, `T344` queda confinado al MaStR con tres contraejemplos y deja
   de ser citable como patrón regional en cualquier dirección.**
7. 🔵 **`energy` · Huecos abiertos y ya especificados**, por coste: **`G49-5`**
   (¿deber alemán de oficio con plazo propio? **decide si hay SLA en EMEA**);
   **`G49-3`** (umbral del 5 % para el EIA-860, deliberadamente no publicado);
   **`G49-6`** (`ede-legal-plugin`, 3.986 B sin familia); **`G49-4`** (la multa
   del 860 vigente); **`G49-9`** (`G48-7` heredado: **nadie ha buscado proveedor
   COMERCIAL de sincronización registral, y eso cambia la propuesta entera**);
   **`G49-8`** (**China, SEXTO pase**; India y Sudáfrica sin tocar; Chile,
   SÉPTIMO). **FLEET-WIDE (`G49-10`): el informe FINOS/Linux Foundation 2026 que
   `financial` no ha leído, 20 pases; y `G1081-6` de `education`, QUINTO pase
   abierto.**
8. 🔴 **TRANSVERSAL · EL CANAL TIENE CINCO MODOS DE FALLO** (`T368`). Nuevos de
   este pase: **`HOST_NO_RESUELVE`** (`ENOTFOUND` por dominio no permitido en la
   sesión — **no** es un rechazo del host) y **`CANAL_503`** (`search/code`,
   *too many shards failed*, **disparador aislado: frase acentuada + término
   libre; pártela**). ⚠️ **`G49-1`: 22.º pase sin fuente primaria. Si el pase 50
   la necesita, hay que permitir los hosts ANTES de empezar — la lista medida ya
   son cuatro: `eur-lex.europa.eu`, `unece.org`, `gesetze-im-internet.de`,
   `energidataservice.dk`.** 🥇 **Y lo que funciona: el buscador LEE lo que
   `curl` no resuelve. Un `ENOTFOUND` es procedencia, no disponibilidad.**
9. 🔵 **TRANSVERSAL · EL CONTADOR `pNNNN` QUEDA RETIRADO EN ESTA KB.** Se adopta
   el ordinal local (`pase 49`, `compose/code/p49-*`), como recomendó la
   nominación nº 9 del `pase 48`. **Si otra KB lo mantiene, el precio medido son
   11 `git clone --depth 1` y dos `grep` por pase, y esta casa no los paga.**
### Nominaciones para el `pase 53`

El `pase 51` **no dejó bloque de nominaciones** —medido antes de sellar, `P8`
confirmada— así que éste restituye la práctica. La rotación sigue a `enterprise`
(índice 11); lo que sigue vale **para quien vuelva a `energy`**, y lo transversal
se marca.

1. 🥇🥇🥇 **TRANSVERSAL · PUBLICAR EL VEREDICTO DE LICENCIA A NIVEL DE RUTA, NO
   DE REPO.** `chatwoot` concede MIT y propietario en el mismo commit. **Toda
   fila de esta flota que cite un repo con preámbulo de recorte y no cite la
   RUTA no significa nada.** Formato mínimo propuesto:
   `licencia | ruta | bytes | sha256₁₂`. **Y la primera tarea es medir cuántas
   de las filas ya publicadas en esta KB citan un repo con recorte** — la
   predicción, sellada aquí: **menos del 5 %, porque nadie lo miraba.**
2. 🥇🥇🥇 **TRANSVERSAL · TODA PREDICCIÓN QUE SEA UNA CUENTA LLEVA SU CRITERIO DE
   INDIVIDUACIÓN EN EL MISMO SOBRE** (`T392`). Es lo único que separó este pase
   (selló 1, encontró 1) del `pase 51` (selló 1, encontró 2) y de los dos pases
   de `automotive` que salieron bajos por uno. **No es rigor: es que el criterio
   precedió a la medición.**
3. 🥇🥇 **TRANSVERSAL · LA PREGUNTA COMPLETA SOBRE UN DEBER SON DOS, NO UNA.**
   `automotive` dejó *«¿a quién obliga?»*. Falta la segunda: **«¿ante quién
   responde?»**. Un deber sobre una organización cuyo acreedor es el regulador
   **no genera producto**, y Norteamérica lo demuestra con el deber más antiguo y
   peor servido de las seis jurisdicciones.
4. 🥇🥇 **`energy` · LA PUERTA Nº 26 SALE DE ESTE PLANO Y ESTÁ IDENTIFICADA: el
   deber de PUBLICAR LA ESTADÍSTICA de su propio incumplimiento.** EWON mide que
   las cifras oficiales de reclamaciones **están sesgadas por la frontera de
   pertenencia al esquema**; India exige **seguimiento**; Alemania obliga a
   **publicar en la propia web**. Esta serie ha medido inscribir, probar y
   contestar; **nunca el deber de PUBLICAR CUÁNTAS VECES NO CONTESTASTE**, que es
   el primero cuyo entregable es un dataset abierto y no un expediente.
   **Vocabulario de arranque:** `Beschwerdestatistik`, `complaints report`,
   `indicadores de qualidade`, `DEC`, `FEC`, `SAIDI` ⚠️ (**este último ya medido
   como sucio: 1.154 repos, `pase 51`**).
5. 🥇🥇 **`energy` · CERRAR `G52-9` ANTES QUE NADA, PORQUE ES DEUDA PUBLICADA.**
   `REN 1.000` se cita **8 veces** en este KB y la REN 1.174 modificó pasajes el
   **2026-10-27**. **Hay que leer la 1.174 y marcar fila por fila cuáles de esas
   8 citas siguen en pie.** 📌 **Es la primera vez que esta KB sabe que tiene
   datos caducados y sabe exactamente cuántos.**
6. 🥇 **`energy` · LEER LOS CUATRO `LICENSE` QUE QUEDARON SIN LEER** (`G52-6`).
   Son baratos —cuatro `curl` con la rama resuelta— y dos de ellos
   (`interlegis`, `evandrojr`) **deciden si LATAM tiene o no sustrato
   embarcable en este plano.**
7. 🔵 **`energy` · Huecos ya especificados, por coste:** `G52-3` (regla PUCT
   oct-2026, **un solo fetch si se permite `puc.texas.gov`**); `G52-5` (la gaceta
   india; **la ventana de comentarios cierra el 2026-12-23, así que el pase que
   caiga después medirá un hecho distinto**); `G52-4` y `G52-10` (Canadá, México,
   Chile, Colombia, Argentina); **`G52-7`: China, SÉPTIMO pase — ya no es un
   hueco, es un patrón, y merece una decisión explícita de «no se va a medir» o
   un pase dedicado.** **Heredados y vivos: `G49-7`** (ejecutar `open-MaStR`
   contra datos: **cuatro pases prometiéndolo**), **`G49-2`** (Austria),
   **`G51-1`** (revisión legal del ND de OCMF).
8. 🔴 **TRANSVERSAL · LA EVIDENCIA MÍNIMA ES EL PAR (CÓDIGO, DIGESTO)** (`T395`).
   Ni el estado HTTP ni el cuerpo bastan por separado: `raw` sirve un cuerpo de
   14 B que dice `404: Not Found`, y GitHub sirve **200** desde páginas blandas.
   **Y el nombre del fichero de salida de un bucle `curl` es parte del
   instrumento**: dos veces en este pase un bucle lo reutilizó y falló **en
   silencio y con el código correcto**.
9. 🔵 **TRANSVERSAL · UN ANCHO DE COLUMNA ES UNA FUENTE DE DATOS en cuanto
   alguien copia de la pantalla.** Un `rc=128` de este pase no fue un control
   negativo: fue un nombre de repo reconstruido desde mi propia tabla truncada a
   44 columnas. **Los nombres completos no se truncan en una tabla de la que se
   va a copiar.**
10. 🔵 **`energy` · DOS DEFECTOS ESTRUCTURALES MEDIDOS Y NO ARREGLADOS**
    (`G52-8`): `intel/trends.md` tiene **376 encabezados `^## T<n>` y 367
    identificadores distintos**; y los bloques de nominaciones viven **dentro
    del bloque `### LATAM`**. **Arreglar cualquiera de los dos es reescribir
    histórico en ficheros append-only: hace falta una decisión, no un commit al
    vuelo.**
11. 🔴 **FLOTA · EL PUNTERO Y LA RAMA.** Esta sesión adelantó y verificó
    `rotation.json` **antes** de investigar, pero en **su rama de desarrollo**, no
    en `origin/main` (`G52-11`). **Si la flota depende de `main` para no repetir
    industria, el control de la deuda 12 sólo vale cuando la rama se fusiona**, y
    eso **no está en manos del pase**. Merece una decisión de la flota, no otro
    pase declarándolo.

## Posicionamiento Globant

1. **No competir con GridOS ni EcoStruxure.** Posicionarse como el integrador que pone una capa
   agéntica MIT sobre el núcleo abierto que los propios TSO europeos publican.
2. **Vender el desfase temporal**, no el tamaño de mercado: 1–2 años para construir un datacenter
   contra 5–10 para ampliar la red. Esa brecha es presupuesto aprobado hoy.
3. **Llevar la cláusula de licencia a la conversación técnica temprano.** El vertical energético es
   AGPL/GPL dominante y la capa de agentes es MIT. Saber dónde va el límite de proceso es un
   diferenciador real frente a competidores que descubren el problema en auditoría.
4. **Usar la credencial brasileña en LATAM.** Autoría regional verificable en software de control
   de red cambia la conversación en una licitación de utility latinoamericana.
5. **En EMEA, liderar con cumplimiento.** El AI Act con fecha de diciembre de 2027 convierte el
   forecasting de red en trabajo regulado y por tanto financiado.
6. **Usar la credencial colombiana como par de la brasileña.** `API_XM` es **MIT y de la
   institución** (XM S.A. E.S.P., operador del SIN). Frente a un comité de compras, "el operador del
   sistema publica esto bajo MIT y nosotros construimos sobre ello" pesa más que un repo de autor
   individual, por bueno que sea.
7. **En North America, cambiar el encuadre de velocidad a legitimidad.** Con el informe de Harvard
   sobre subsidio cruzado al ratepayer y un proyecto de ley bipartidista en curso, el entregable que
   se vende no es "conectamos antes" sino **"probamos que el costo no lo pagan los hogares"**:
   atribución de costos, trazabilidad y evidencia auditable.
8. **En O&G, cambiar el patrón de integración, no el discurso.** Todo el upstream open source
   encontrado es **GPL-3.0** (`OPM Flow`, `equinor/ert`). El entregable propietario sólo existe si
   el simulador queda como sistema de registro aparte. Presupuestar la integración desde el día uno.


### Pase 29 (2026-12-03) — posicionamiento en almacenamiento geológico: **tomar la física europea y construir el expediente que falta en las cuatro regiones**

La asimetría de este plano es la más limpia que ha medido esta KB y define el
posicionamiento sin ambigüedad:

- **La física está resuelta, es permisiva y está viva**, y es europea:
  [JutulDarcy.jl](https://github.com/sintefmath/JutulDarcy.jl) (MIT, 171★, push
  el día de la medición) con su **modelo CO2-brine especializado**,
  [Jutul.jl](https://github.com/sintefmath/Jutul.jl) (MIT, 80★),
  [PyJutulDarcy](https://github.com/sintefmath/PyJutulDarcy) (MIT, 35★) y
  [CO2BLOCK](https://github.com/ImperialCollegeLondon/CO2BLOCK) (dominio
  público).
- **El expediente regulatorio no existe en código abierto en ninguna región.** La
  capa agéntica es **cero medido con seis consultas**; el único repo que toca el
  expediente ([Permit2Plume](https://github.com/asw84/Permit2Plume), MIT) tiene
  **0★** y lo **reconstruye** en vez de producirlo.
- **Todo lo maduro alternativo es copyleft** (PorePy 327★ GPL-3.0, GEOS 301★
  LGPL-2.1, OPM 184★ GPL-3.0), de modo que el camino permisivo es estrecho y
  está identificado.

**Lo que Globant puede vender mañana, por región:** expediente Class VI
multiestado defendible ante **siete autoridades distintas** (NA); expediente de
reconciliación de capacidad NZIA entre **33,1 y ~60 Mtpa** contra una obligación
de **50 Mt/año** (EMEA); **libro de traspaso a 30 años** para la transferencia a
JOGMEC (APAC); y **cálculo de garantía financiera de cierre** trazado a los
supuestos del modelo para la autorización ANP en dos fases (LATAM).

**La barrera de entrada de este plano, y es una quinta además de las cuatro ya
catalogadas por la flota.** Tras la *acreditación* (DSA art. 40), la
*incorporación/nacionalidad* (CAC), la *certificación/lista de dispositivos
aprobados* (DPP/AMWA) y el *incumbente a honorarios de contingencia* (retail
p23), aquí la barrera es **EL INSUMO RETENIDO**: el regulador publica el
*resultado* (pluma, Área de Revisión, calendario de inyección) y retiene el
*modelo geocelular* y parte de los datos constitutivos. Ninguna de las cuatro
anteriores es un problema de datos; ésta sí. **No se dislodga con software ni con
precio: se dislodga con procedencia declarada** — por eso el etiquetado
`published`/`derived`/`assumed`/`calibrated` es el núcleo del entregable y no un
adorno.

**Riesgo de alcance que hay que declarar al cliente.** Una reconstrucción desde
el registro público demuestra **reproducibilidad física, no unicidad del modelo
ni seguridad del sitio**. Vender lo segundo es insostenible técnica y
jurídicamente, y el propio README de Permit2Plume lo dice por escrito. El
producto es **un expediente auditable con supuestos declarados**, no un dictamen.
## Tamaño de mercado: la dispersión es el dato (actualizado en el cuarto pase, 2026-11-20)

Cuatro fuentes consultadas en este pase dan cifras **irreconciliables** para el mismo mercado
("AI in Energy"). Se listan juntas a propósito, porque la conclusión útil no es ninguna de ellas:

| Fuente | Cifra | Horizonte | CAGR |
|--------|-------|-----------|------|
| GlobeNewswire / informe "AI in Energy Market 2026" | **22,82 B USD (2025) → 60,6 B USD (2030)** | 2030 | 21,4 % |
| Coherent Market Insights | **6,04 B USD en 2026** | — | — |
| openPR | **85,5 B USD para 2034** | 2034 | 18,2 % |
| (pases anteriores) Agentic AI in Energy | 656,6 M USD (2025) → 14,9 B USD (2035) | 2035 | 36,65 % |

**La cifra de 2026 varía casi 4× entre fuentes** (6,04 B vs. ~27 B implícito en la serie de 22,82 B
para 2025 con 21,4 %). Esto reproduce exactamente el patrón que el pase de automotive registró.

**Regla que esta KB mantiene**: en una propuesta, **citar adopción, no tamaño**. "Seis RTO/ISO
recibieron órdenes de *show cause* sobre grandes cargas", "Horizon Europe asigna 30 M€ en 2026 a
modelos de IA de red" y "Singapur apunta a medición avanzada nacional en 2026" son hechos
verificables con fuente. "El mercado vale X" no lo es, y un cliente del sector lo sabe.

⚠️ **Contradicción regional directa entre fuentes**: Coherent Market Insights afirma que
**Norteamérica domina con 38,6 % de cuota en 2026**; openPR titula que **Asia-Pacífico lidera la
adopción**. Ambas no pueden ser la misma métrica. Probablemente una mide ingresos de vendors y la
otra ritmo de despliegue — pero ninguna lo aclara. **No usar ninguna de las dos como afirmación de
liderazgo regional.**


### Actualización del quinto pase: la dispersión ahora es de 5,5× en el mismo año

Dos consultoras, el mismo segmento (**IA agéntica en energía y utilities**), el mismo año:

| Fuente | 2026 | Horizonte | CAGR | Nota |
|--------|------|-----------|------|------|
| Fact.MR | **4,8 B USD** | 36,2 B USD (2036) | — | Atribuye el **34 %** de la demanda a operación de red |
| Mordor Intelligence | **0,87 B USD** | 4,11 B USD (2031) | 36,35 % | — |

**5,5× de diferencia para 2026.** Es una ratificación más fuerte de la regla que esta KB ya aplica:
**citar adopción, no tamaño**. La cifra de adopción utilizable es la de la AIE en el bloque APAC
(23 % tiempo real / 54 % planificación / ~70 % mantenimiento).

**Dos datos de adopción que sí son accionables, y ambos son advertencias:**

- **Sólo la mitad de las utilities que han adoptado IA reportan ROI positivo** (análisis de un
  integrador global, 2026). Es el dato que hay que poner encima de la mesa en una primera reunión:
  la conversación no es "si IA", es "por qué la mitad no lo recupera".
- **El 54 % de los encuestados del sector energético señala la incertidumbre regulatoria y de
  cumplimiento como su principal preocupación** para desplegar IA agéntica (encuesta de una auditora,
  2026). Encaja con la posición de esta KB: lo que se vende es integración y trazabilidad, no
  autonomía.

**Movimiento de incumbentes (para saber contra qué se compite):** en mayo de 2026 Siemens añadió
capacidades agénticas a su plataforma **Gridscale X** para planificación de transmisión. Y los
*foundation models* de red que el cuarto pase encontró en GitHub (`gridfm-datakit`,
`gridfm-graphkit`) tienen ahora respaldo institucional identificado: se reporta que **IBM, LF Energy,
Hydro-Québec y ETH Zúrich** desarrollan **GridFMs**. Eso explica la relación fork/star anómala que el
cuarto pase midió en `gridfm-graphkit` (0,36): no es moda, es un consorcio.

**Reserva:** todas las cifras de este bloque son de consultora o de nota de prensa. Ninguna se ha
podido confirmar contra fuente primaria desde este entorno.


### Actualización del séptimo pase: la dispersión del dato agéntico es de 5,3× en el mismo año

Dos fuentes publicadas en 2026 dimensionan el **mismo** mercado de IA agéntica en energía para el
**mismo año** así:

| Fuente | Valor 2026 |
|--------|-----------|
| Estimación A | **4 800 M USD** |
| Estimación B | **897 M USD** |

Son **5,3×** de diferencia sobre el mismo objeto y el mismo ejercicio. Confirma por tercer pase
consecutivo la regla del trend T8: **en este sector se cita el dato de adopción, nunca el de tamaño.**
Los números citables de este pase son todos de adopción o de capex comprometido, no de tamaño de
mercado: 1,4 billones USD de capex de IOU hasta 2030 (+21 % interanual), 95 solicitudes por ~54 GW en
PJM, IEA 23 % / ~70 %, Grant Thornton 38 % en piloto y 32 % estancado tras aprobarlo, 73 % que pone
fiabilidad entre sus tres prioridades frente a 43 % en 2025 (National Grid Partners 2026).

⚠️ Se omiten deliberadamente los nombres de las dos firmas de investigación: ninguna de las dos cifras
es verificable desde este entorno y nombrarlas daría una falsa sensación de procedencia.


### Actualización del noveno pase (2026-11-20): la dispersión llegó a 4,6× y apareció una cifra física que sí es citable

Tres consultoras más, mismo sector, y el rango se vuelve a abrir:

| Fuente | Cifra 2026 | Proyección | CAGR |
|--------|-----------|-----------|------|
| The Business Research Company | **27,89 B USD** | 60,6 B USD a 2030 | 21,4 % |
| Coherent Market Insights | **6,04 B USD** | 22,15 B USD a 2033 | — |
| openPR (vía informe de mercado) | — | **85,5 B USD a 2034** | 18,2 % |

**27,89 / 6,04 = 4,6×** para el mismo sector y el mismo año. Esto **confirma por quinta vez** la
regla de T8: *en este sector el dato de tamaño de mercado no es confiable y el de adopción sí.* No
poner una de estas cifras en una propuesta sin la otra al lado.

**La excepción, y es la cifra que conviene usar:** el consumo eléctrico de datacenters es una
magnitud **física**, medida por la **IEA**, y los números convergen en vez de dispersarse — más de
**500 TWh globales en 2026**, ≈ **2 % de la electricidad mundial**, con el escenario base de la IEA
implicando ~**15 % de crecimiento anual hasta 2030**, y la IEA señalada como la fuente que llama a
la IA el mayor impulsor del crecimiento eléctrico de los datacenters. **Es la cifra sobre la que se
puede construir un argumento sin exponerse**: no es una estimación de mercado, es energía medida.

### Actualización del pase 18 (2026-11-24): por primera vez hay una cifra de **valor** independiente, y no es una cifra de tamaño de mercado

Esta sección existe porque esta KB estableció que **el dato de tamaño de mercado de este sector no es
confiable** (T8: dispersiones de 4,6× a 5,8× para el mismo año y el mismo concepto). El pase 18
encontró un artefacto de naturaleza distinta, y por eso se añade aquí en vez de a la tabla de
tamaños:

> ***The Open Source Value Proposition for the Energy Sector*** — **LF Energy + LF Research**,
> publicado el **15 de septiembre de 2026 en Berlín**. Mide **2–5× más valor neto** para un operador
> de red usando open source frente a compra convencional.

**Por qué es distinto de todas las cifras de esta sección:**

- **No mide el tamaño de un mercado, mide la eficiencia relativa de una decisión de compra.** No es
  comparable con «$X B en 2030» y no sufre la dispersión de T8.
- **Publica su método**: el *LF Energy Open Source Benefit-Cost Framework* organiza el valor en
  **cuatro componentes** —coste, riesgo, valor estratégico y valor social— y se validó con
  **simulaciones sintéticas** más **tres casos reales**.
- **Su crítica es accionable en una propuesta**: las evaluaciones de compra habituales se concentran
  en coste de adquisición y operación y **omiten interoperabilidad, personalización, apalancamiento
  en la negociación y soberanía digital**.
- **Procede de la fundación que aloja buena parte del inventario de esta KB** (LF Energy: `openSTEF`,
  `OpenEMS`, `powsybl`, EVerest, CitrineOS…), lo que es a la vez su fuerza —conoce el código— y su
  sesgo declarado.

⚠️ **Procedencia y límite.** `linuxfoundation.org` y `lfenergy.org` **no son alcanzables desde esta
sesión** (el proxy no resuelve el host), así que el informe **no está leído byte a byte**. Nombre,
fecha, lugar, multiplicador, los cuatro componentes y el método están corroborados por **cuatro
medios independientes** vía `WebSearch`. **Antes de usar el 2–5× en material de cliente hay que
descargar el informe y verificar los tres casos y el cálculo del multiplicador** — la disciplina que
esta KB aplica a las licencias se aplica igual a las cifras de venta.

**Dónde se usa**: en `verticals/solutions.md` §2 del pase 18, como reencuadre de la hoja de
evaluación del cliente. No como argumento de precio.


### Pase 29 (2026-12-03) — tamaño del mercado CCUS: **tres cifras para 2026 con un spread de 1,6x, y la dispersión viene de la definición**

Igual que en TPM (retail) y en los porcentajes de deducción, la dispersión **es**
el dato. Para 2026, tres casas dan tres cifras con **tres alcances distintos**:

| Cifra 2026 | Proyección | Alcance declarado |
| --- | --- | --- |
| **~4,8 Gusd** | 24,22 Gusd a 2035 | CCUS |
| **~6,8 Gusd** | — | «industry size» CCUS |
| **~7,78 Gusd** | 38,40 Gusd a 2035 | CCUS |

Las proyecciones a 2035 van de **~15,20 Gusd** (CAGR 14,2 %) a **~30,7 Gusd**,
con tasas de 14 % a 20 % anual. Y una definición **más estrecha** —CCS, sin
utilización— da mucho menos: **3,2 Gusd en 2025**.

⚠️ **CÓMO CITARLO:** como **rango de ~5–8 Gusd para 2026 con el alcance
nombrado**, nunca como cifra única. Son informes de pago cuyas metodologías no se
leyeron. El spread de 1,6x entre la cifra más baja y la más alta del mismo año se
explica por si «utilización» entra o no en el perímetro. **Tercera industria en la
que esta KB llega al mismo veredicto sobre cifras de mercado: publicar rango y
alcance, no punto.**

**El número que de verdad manda en este plano no es el de mercado, es el
obligatorio:** **50 Mt/año de capacidad de inyección operativa en la UE para
2030**, repartidos entre **44 productores nombrados**, con la Comisión declarando
en **COM(2026) 252 (28-may-2026)** que el avance proyectado **no es suficiente**.
Una obligación con sujeto y fecha mueve presupuesto de forma más predecible que
un TAM.
### Actualización del pase 30 (2026-12-04) — el mercado de certificados: **dispersión de ~2,3× entre seis firmas, y ninguna mide el software**

Sexta confirmación en esta KB de la regla de rango con alcance nombrado. Para el **mercado global de
Renewable Energy Certificates en 2026**, seis estimaciones de pago:

| Firma | Estimación 2026 | Nota |
|---|---|---|
| Fortune Business Insights | **~32,3 MM USD** | Hasta ~65 MM USD en 2034; sitúa **APAC como región mayor** y NA segunda con ~10 MM USD |
| Research and Markets | **~29,1 MM USD** | CAGR declarado 24,8 % hasta 2030 |
| Custom Market Insights | **~26,6 MM USD** | — |
| GMI | **~25,9 MM USD** | Reporta también APAC como región grande; EE. UU. **~5,5 MM USD** |
| Grand View Research | **~17,5 MM USD** | — |
| (firma no identificada en la fuente) | **~14,2 MM USD** | CAGR 5,0 % hasta 2034 |

**Dispersión máxima/mínima: ~2,3×.** Desglose útil de GMI para EE. UU.: cumplimiento **~3,6 MM USD
en 2025** frente a demanda **voluntaria ~5 MM USD proyectada a 2035** — es decir, **la parte
voluntaria supera a la de cumplimiento en el horizonte**, que es exactamente lo que predice T155.

**LO QUE NINGUNA DE LAS SEIS MIDE, Y ES LO QUE VENDE EL ESTUDIO: el gasto en SOFTWARE de registro,
emisión y conciliación de certificados.** Todas dimensionan el valor de los **certificados
negociados**, no la infraestructura que los administra. **No presentar ninguna de estas cifras como
«el mercado de software de certificados».** Si el cliente pide dimensión, se mide **su** universo:
dispositivos emisores × periodos de liquidación × registros en los que debe aparecer.

⚠️ **NOTA DE COBERTURA DEL PASE 30, Y ES UN LÍMITE DURO: no hubo acceso a texto primario del
normalizador.** Ni **`ghgprotocol.org`** ni **`energytag.org`** resuelven desde esta red
(`getaddrinfo ENOTFOUND`), igual que `eur-lex.europa.eu` en pases anteriores de la flota. En
consecuencia, **las cifras de la consulta de Alcance 2 (909 y 875 respuestas), el calendario de
EECS 2.0 y los hitos de EnergyTag provienen de resúmenes secundarios y se citan con su
discrepancia**. Es el **duodécimo pase consecutivo de la flota sin texto regulatorio o normativo
primario**: hay que pedir que se habiliten esos dominios en la configuración de red de la sesión.


### Actualización del pase 32 (2026-12-05) — el certificado energético de edificios: **el plano RECHAZA una cifra de mercado, y es la novena vez consecutiva que esta flota lo encuentra**

**No existe cifra de tamaño de mercado para software de certificación energética de edificios**,
y las cifras adyacentes que circulan **miden otra cosa**. Se declara en vez de rellenar:

- **Lo que NO se puede usar para este plano.** Las cifras generales de IA-y-energía recogidas en
  este documento (demanda eléctrica de datacenters, mercado de *AI-powered energy management*,
  etc.) **miden el sector, no este deber**. Tampoco sirven las de certificación verde comercial
  (LEED/BREEAM): son un mercado de certificación **voluntaria** y de pago, mientras este plano es
  el del certificado **obligatorio** emitido contra una norma de cálculo.
- **Las unidades de cuenta que SÍ son sólidas son administrativas, no monetarias** — y es el
  mismo patrón que el pase 25 de `automotive` encontró en el odómetro:
  **~23-30 millones** de certificados en el registro de England & Wales ⚠️(fuente secundaria);
  **volcado de ~5,6 GB**; **27** bases de datos nacionales ordenadas y no entregadas;
  **27** cartas de emplazamiento el **15-07-2026**; **19** emplazamientos en marzo de 2026 por el
  Plan Nacional de Renovación; **8 niveles** en la escala CEV chilena (A+ a G) y **letra E** como
  mínimo de permiso; **2** etiquetas ENCE exigibles por prefeitura en Brasil, con multa de
  **R$ 100 a R$ 1,5 M**; **≥1.000 m²** el umbral australiano del CBD; **7 niveles** BELS desde
  el 01-04-2024; **≥ USD 33 M** asignados a ENERGY STAR para el ejercicio 2026.
  **Son expedientes, umbrales y plazos — y son los denominadores reales de este plano.**
- **Y la única cifra de oferta que importa, porque es la que decide un encargo:** **ONCE
  repositorios en el mundo** para las tres piezas que la EPBD nombra (base de datos, pasaporte de
  renovación, indicador de preparación inteligente), **y ninguno llega a 10 ★**.

⚠️ **Nota de método, heredada y vigente:** `total_count` **no mide oferta**; sólo el par
`total_count` + `stars:>=10` lo hace, **y la diferencia es el hallazgo**. En este plano:
`energy performance certificate` **80 / 0**, `EPBD` **50 / 1** (y el 1 es física del ADN),
`building energy certificate` **69 / 0**, `epc rating` **32 / 0**, `epc register` **9 / 0**,
`NatHERS` **15 / 0**, `certificado energetico` **11 / 0**,
`building renovation passport` **3 / 0**, `smart readiness indicator` **5 / 0**,
`calificacion energetica vivienda` **3 / 0**, `etiqueta ENCE edificacao` **0 / 0**,
`BELS 建築物省エネ` **0 / 0**. **Contra `HPXML` 18 / 4.**


### Actualización del pase 33 (2026-12-05) — el plano del ahorro certificado **rechaza una cifra de mercado, y es la décima pasada consecutiva de la flota que lo hace; los denominadores reales son administrativos**

**No existe cifra de mercado para software de obligaciones de eficiencia energética.** Las
categorías adyacentes miden otra cosa: el mercado de **servicios energéticos / ESCO** (contratos
de obra y ahorro garantizado, no software), el de **gestión de energía** genérico, y las cifras de
**IA y energía** ya presentes en este documento, que miden el **sector** y no este deber. **No se
cita ninguna de ellas para este plano.**

**Los denominadores que sí ordenan el plano, y son todos administrativos:**

| Magnitud | Valor | Fuente / fecha |
|---|---|---|
| Obligación anual francesa, 6ª periodo | **1.050 TWh cumac/año** (+35 %); **280** a precariedad | decreto n.º 2025-1048, *JO* 2025-11-04 |
| Penalización francesa por incumplimiento | **0,015 €/kWh cumac** (**0,02 €** en precariedad) | Code de l'énergie, art. R. 222-2 |
| Catálogo tabulado francés | **221 fiches** de operaciones estandarizadas | guía sectorial de la 6ª periodo |
| Objetivo español 2026 | **810 ktep = 9.420,28 GWh** | Orden TED/133/2026, BOE-A-2026-4522 |
| **Precio administrativo del ahorro en España** | **2,31 M€/ktep = 198.624,25 €/GWh** | ídem |
| Reparto español | **≥8 %** en efectivo al FNEE · **≤92 %** con CAE (85 % el año anterior) | ídem |
| Aportación agregada española 2026 | ~**1.871 M€** (+83 %), hasta ~1.721 M€ compensables | ⚠️ prensa sectorial, no BOE |
| Precio de referencia del TEE italiano | **250,06 €** (al 2026-05-26) | ⚠️ prensa sectorial, no decreto |
| Umbral italiano de proyecto agregado | **50 tep/año** de ahorro adicional | decreto MASE n.º 203, 2026-07-28 |
| Escalón europeo de ahorro nuevo | **1,3 % → 1,5 % (2026-2027) → 1,9 % (2028-2030)** | Art. 8, (UE) 2023/1791 |
| Umbral chino de unidad clave | **≥10.000 tec/año** (nacional); **≥5.000** en Pekín y Jiangxi | ley vigente + listas provinciales |
| Censo chino medido | **930** unidades en Shanghái (2025) · **508** en Pekín (2026) | listas provinciales |
| Umbral chileno de CCGE | **> 50 Tcal/año** de consumo final | Ley 21.305 |
| Estándar derogado en Arizona | **22 %** de ahorro acumulado para 2020, derogado **4-0** el **2026-07-08** | Arizona Corporation Commission |

🔵 **Y el único número de oferta que decide una conversación: el mundo entero tiene CUATRO
repositorios por encima de 25 ★ en este plano (245 · 59 · 52 · 26), los cuatro de la misma región
y de origen institucional, y el nivel del protocolo global de medición y verificación (`IPMVP`)
son 20 repositorios de los que NINGUNO pasa de 10 ★ y siete de ocho no tienen licencia usable.**

### Actualización del pase 34 (2026-12-06) — la certificación de sostenibilidad del combustible **rechaza una cifra de software, y por primera vez en once pasadas aparece una que pone precio al lado del VERIFICADOR**

🔴 **No existe cifra para el software de trazabilidad y cadena de custodia de combustible renovable**,
que es el objeto de este plano. Se buscó y lo que hay mide otras cosas. Las adyacentes, con su
dispersión, para que nadie las confunda con el plano:

| Segmento medido por la casa | Cifra | Horizonte y CAGR |
|---|---|---|
| Servicios de ensayo de biocombustibles | **USD 3,08 Bn (2026)** | → USD 4,23 Bn (2030), **8,2 %** |
| Ensayo e inspección de biocombustibles | **USD 889,1 M (2025)** | → USD 1.633,51 M (2033), **7,9 %** |
| Servicios de **auditoría de sostenibilidad** de biocombustibles | **USD 1.120 M (2025)** · **USD 1.192 M (2026)** | → USD 2.090 M (2035) |
| Plataformas de comercio de certificados de biometano | **USD 222,0 M (2026)** | → USD 1,395 Bn (2036) |

🔴 **La dispersión es de ~3,5× entre «servicios de ensayo» (3,08 Bn) y «ensayo e inspección»
(889,1 M) en años contiguos, y las dos pretenden medir el ensayo de biocombustibles.** Se registran
las dos y no se promedian.

🥈 **Y la novedad metodológica, que importa más que las cifras: la línea de *servicios de auditoría de
sostenibilidad* (USD 1.192 M para 2026) es la PRIMERA cifra en once pasadas de esta flota que pone
precio al lado del VERIFICADOR en vez del proveedor de software.** La flota lleva diez pasadas
consecutivas declarando que las casas dimensionan al vendedor y nadie dimensiona ni al obligado ni al
verificador. Esta rompe el patrón — **a medias**. 🔴 **Procede de la clase de fuente de menor calidad
que esta KB ha registrado (Verified Market Reports / Market Research Intellect) y no tiene segunda
fuente independiente. Se registra como hallazgo y se etiqueta como no corroborada; no se cita a un
cliente sin decir de dónde viene** (`T191`).

🟢 **La cifra que sí es de la fuente del propio esquema, y es la que se usa para dimensionar el
deber:** **16.513 certificados ISCC válidos a 1-10-2026 en 134 países** (desglose publicado
8.950 + 6.609 + 861), frente a **más de 13.800** a 1-03-2025 — y **ISCC PLUS** por encima de **6.000**.
⚠️ **La base de datos de certificados de ISCC lista 98.989 ENTRADAS: es un recuento de registros, no
de certificados válidos, y NO se compara con las anteriores.** ⇒ **Para dimensionar este plano se
cuentan obligados y certificados, no dólares de licencia: 16.513 entidades que hoy llevan su balance
de masas en Excel es el mercado, y la cifra es verificable en la fuente del esquema.**

## Nota de método sobre las fuentes de este documento

Lo verificado de **primera mano** en esta KB es exclusivamente lo que vive en GitHub: licencias,
stars, forks y fecha de último push, consultadas vía `gh api search/repositories` y, para licencias,
leyendo el archivo crudo en `raw.githubusercontent.com`.

Todo lo regulatorio, de mercado y de prensa es **secundario**, obtenido de *snippets* de búsqueda.
En este pase, el fetch directo de páginas falló por completo: `arxiv.org`, `www.oati.com` y
`www.twobirds.com` no resuelven, y `eur-lex.europa.eu`, `www.utilitydive.com`, `huggingface.co` y
`gitee.com` devuelven **HTTP 403 del proxy**. En consecuencia:

- **No citar una cifra de mercado de este documento en una propuesta** sin re-verificarla contra la
  fuente original fuera de esta KB.
- Las **fechas regulatorias** (AI Act, FERC, Lei 15.504) tienen concordancia entre varias fuentes
  secundarias independientes, lo que es razonable para orientar una estrategia y **no** para firmar
  un plan de cumplimiento.
- Los **nombres propios de despliegues** (CAISO/OATI, TEPCO, State Grid, Apraava) provienen de
  prensa y páginas de vendor. Verificar antes de usarlos como referencia ante un cliente.

---
*Investigado 2026-11-20 (cuatro pases). Cifras de consultoras: re-verificar antes de usar en propuesta.*


