# Sobre sellado — `pase 65` (energy) · **puerta nº 38**

**Sellado ANTES de la primera `WebSearch`, del primer `gh api search/*` y del primer
`git ls-remote` contra un nombre de tercero.** Antes de sellar sólo se leyó el corpus
local versionado de `energy-kb` (árboles `d8285e2` y `bfd2569`) y `rotation.json` de
`globant-kb`. Año de trabajo **2026**, calculado con `date -u +%Y`, no escrito a mano.

**Plano heredado:** nominación nº 1 del `pase 64` — **el DEBER DE PUBLICAR EL PADRÓN DE
AGENTES ANTE EL CLIENTE.** Hueco dejado por la puerta nº 37: las cuatro regiones obligan a
**probar** la condición de agente ante quien está delante, y **ninguna obliga al principal
a publicar una lista consultable** con la que el cliente lo compruebe por su cuenta.
Nigeria tiene el dato (padrón del súper-agente), la India tiene el portal (IBA), y la
nominación afirma que **nadie lo abre al cliente**. Eso es la HIPÓTESIS a medir, no un hecho.

## Censo de virginidad — corrido ANTES de sellar, contra el ÁRBOL ANTERIOR A LA NOMINACIÓN, por SHA

Árbol pre-nominación **`d8285e2`** (`pase 63`); la nominación la escribió el `pase 64`
(**`bfd2569`**). Sonda: `git grep -iowF -e TOKEN <sha> -- '*.md'`. **Unidad: LÍNEAS
coincidentes, no ocurrencias** (`64-L12` — sellar la unidad junto con la cifra).

| Token | `d8285e2` (pre-nom.) | `bfd2569` (HEAD) | Lectura |
|---|---|---|---|
| `agent directory` | **0** | 1 | virgen; la aparición es la nota de nominación |
| `agent lookup` | **0** | 1 | virgen; ídem |
| `public register` | **0** | 1 | virgen; ídem |
| `padrón público` | **0** | 1 | virgen; ídem |
| `verify my agent` | **0** | 1 | virgen; ídem |
| `agent finder` | **0** | 1 | virgen; ídem |
| `branch locator` | **0** | **0** | virgen, pero el 0 de HEAD es FALSO — ver abajo |
| `tenant directory` | **0** | 1 | virgen; ídem |

**8 de 8 vírgenes en el árbol pre-nominación.** El plano se abre limpio.

### Controles positivos — `64-L0`, y uno de los cinco estaba MAL ELEGIDO

| Control | pre `d8285e2` | HEAD `bfd2569` | Veredicto |
|---|---|---|---|
| `energy` | 1.459 | 1.467 | ✅ dispara |
| `Nigeria` | 35 | 44 | ✅ dispara |
| `padrón` | 27 | 47 | ✅ dispara |
| `agente` | 609 | 698 | ✅ dispara |
| `BVN` | **0** | 26 | ❌ **control INVÁLIDO, y el defecto es MÍO** |

🔴 **`BVN` no es un control positivo: es un token DEL PLANO DEL PASE 64, así que por
construcción vale 0 en el árbol del `pase 63`.** No prueba que la sonda esté rota; prueba
que elegí mal. 📌 **`65-L0` ex ante: un control positivo debe PREDATAR el árbol contra el
que se corre. Tomarlo del plano del pase que escribió la nominación garantiza una falsa
alarma.** Los cuatro válidos disparan, y la forma MULTIPALABRA se validó aparte contra el
árbol pre-nominación: `North America` 509, `open source` 264, `smart meter` 41 — **3 de 3**,
de modo que un 0 multipalabra es un cero medido y no un artefacto de la sonda.

### 🥇 Hallazgo ya pagado ANTES de sellar: un salto de línea dentro del backtick produce un CERO FALSO

`branch locator` vale **0 incluso en HEAD**, donde la nota de nominación lo nombra. La causa
está medida con `cat -A`: la nota lo parte en `\`branch<EOL>   locator\``. **Una sonda
orientada a LÍNEAS no puede ver un token que el propio corpus partió en dos.**
📌 **`65-L1` ex ante: es el espejo de `64-L4` trasladado del DIGEST a la SONDA — allí un
salto de línea partía un digest (16.724 vs 16.725 B), aquí parte el token. El cero de un
censo de virginidad y el cero de un token partido son INDISTINGUIBLES sin `cat -A`.**

## Predicciones falsables — cada una con su UNIDAD (`64-L12`)

- **`65-P1`** · De las **4** regiones canónicas, **como mucho 2** tendrán un deber
  VINCULANTE que obligue al principal a publicar una lista consultable POR EL CLIENTE.
  *Unidad: regiones sobre 4.* Falsa si ≥3 lo tienen.
- **`65-P2`** · La capa agéntica **on-function** de este plano (un directorio de agentes
  consultable por el cliente, específico del sector) valdrá **0 repos** con licencia
  permisiva (MIT/Apache-2.0/BSD) **y ≥1 ★**. *Unidad: repos.* Falsa si ≥1.
- **`65-P3`** · El sustrato que SÍ exista será **genérico** (store/branch locator, mapa de
  puntos, directorio LDAP), no sectorial: **≥3 repos** del censo serán localizadores
  genéricos sin una línea que sepa qué es un agente regulado. *Unidad: repos.*
- **`65-P4`** · En **Nigeria** el deber será de REPORTE AL REGULADOR y no de PUBLICACIÓN
  AL CLIENTE. *Unidad: veredicto binario sobre el instrumento citado.*
- **`65-P5`** · El censo de ruido `#417`–`#426` encontrará **≥1 colisión** entre el dominio
  del plano y el METALENGUAJE del método — concretamente `agent directory` contra
  LDAP/Active Directory. *Unidad: colisiones.* (`64-L6` aplicada ex ante.)
- **`65-P6`** · Las cuatro consultas genéricas del encargo devolverán **0 altas
  adoptables** por **54ª** vez consecutiva, y se puntuará **POR NOMBRE contra el corpus**,
  no por impresión. *Unidad: altas adoptables.*
- **`65-P7`** · Al menos **1** veredicto de licencia cambiaría si se adjudicase por NOMBRE
  (`grep MIT`) en vez de por FRASE DE CONCESIÓN con `-w`. *Unidad: fichas.* (Deuda
  `G1147-3` heredada de `education`, aquí puesta a prueba.)

### Declaradas PERDIBLES ex ante (nombrarlas es parte del método)

**`65-P5`** y **`65-P7`** son las dos que espero perder: la primera porque una colisión
concreta con LDAP puede sencillamente no aparecer en el muestreo, la segunda porque exige
que exista una ficha cuya concesión y cuyo nombre discrepen, y puede no haberla.
**`65-P2`** es la tercera candidata: siete puertas seguidas dieron 0, pero el `pase 64`
rompió la sequía con 13 agentes on-function, así que el 0 ya no es el resultado por defecto.
