---
industry: energy
region: Global
updated: 2026-11-30
---

# ⚡ Energy KB

> Knowledge base de la industria **Energy** para Globant AI Studios.
> Smart grid, renewable optimization, demand forecasting, ESG reporting agents

## Estructura

```
energy-kb/
├── agents/        # Agentes AI open source de la industria
├── repos/         # Repos MIT/Apache como punto de partida
├── verticals/     # Plataformas verticales customizables con AI
├── intel/         # Mercado, players, tendencias
├── compose/       # Recetas: cómo componer soluciones
└── ingest/        # Scripts de actualización automática
```

## Uso

1. **Nuevo engagement**: leer `intel/market.md` + `repos/foundations.md`
2. **Proponer solución AI**: `agents/top.md` + `compose/patterns.md`
3. **Mantenerse al día**: correr `ingest/update.sh` semanalmente

## Estado (pase 25 — 2026-11-30)

- **870 direcciones** inventariadas (**método**: `grep -rhoE '(github\.com|gitlab\.com|sourceforge\.net|pypi\.org)/[A-Za-z0-9._/-]+'` sobre `*.md`, `sort -u`). Nuevas de este pase: **63**,
  medidas por `comm -13` contra `HEAD`, **no por aritmética**; **pérdidas: 0** (verificado por
  `comm -23`, salida vacía). Cobertura por forja: 857 `github.com`, 10 `gitlab.com`, 2 `pypi.org`,
  1 `sourceforge.net`. **Este plano es 100 % GitHub** y se midió: las 63 nuevas son todas de GitHub
  y los otros tres contadores no se movieron (T83).
  *El número sólo es comparable con su regex.*
- **Último pase: Análisis de Ciclo de Vida (ACV), huella de carbono de producto y reporte ESG.**
  Plano virgen verificado por **grep de control sobre el corpus clonado antes de buscar**, en los
  dos idiomas: **41 de 44 términos en cero** (`Brightway` 0, `openLCA` 0, `ecoinvent` 0,
  `activity-browser` 0, `carbon footprint` 0, `CBAM` 0, `Scope 3` 0, `GHG Protocol` 0, `CSRD` 0,
  `ESRS` 0, `EPD` 0, `PACT` 0, `WBCSD` 0, `emission factor` 0, `ACV` 0…). Los 3 contadores no nulos
  se abrieron uno por uno y **son contaminación**: las 11 apariciones de `ciclo de vida` son el
  sentido **de ingeniería** (O&M marítimo), `premise` 1 es `on-premise`, y la única `huella de
  carbono` es **intensidad horaria de red**, que es otra magnitud (T121 aplicado al grep de
  control, no sólo al buscador).
- 🔴 **EL HALLAZGO QUE ELIGIÓ EL PLANO NO ESTABA EN EL DOMINIO, ESTABA EN LA PORTADA (T123):**
  **`ESG` aparecía UNA vez en 20.568 líneas**, mientras este `README` lleva 25 pases anunciando
  «ESG reporting agents» en su propia descripción. No era un plano olvidado: era **el plano
  prometido en la portada y nunca inventariado**. Primera vez que el grep de control se corre
  contra la descripción del propio repositorio — **la comprobación más barata que existe (un grep,
  cero red), y 24 pases no la hicieron.** Trasladable a toda la flota.
- 🔴 **T114, PUBLICADO EN EL PASE ANTERIOR, QUEDA REVERTIDO (T131).** El pase 24 cerró con «cero
  artefactos de origen asiático o del Golfo». **`tiangong-lca` son 21 repos, 17 con push en los
  últimos 6 días**, con el stack ACV completo de la **Universidad de Tsinghua**: especificación
  **TIDAS**, base de inventario **ILCD de procesos unitarios de China**, plataforma, CLI, SDKs y
  **servidor MCP**, con el núcleo **MIT leído byte a byte** (banda 1.063-1.077 B). Región por
  **evidencia del artefacto (T104)**: `tsinghua.edu.cn`, `docs.tiangong.earth`, *Journal of
  Industrial Ecology* (2026). **La causa del error no era el idioma del índice** (sus descripciones
  están en inglés) **sino la falta del plano**: al no existir el vocabulario ACV en la KB, faltaba
  la región que lo lidera. **Una afirmación «la región X no produce software» es casi siempre «mi
  corpus no tiene el plano en el que X produce software».**
- 🔴 **GRADIENTE DE LICENCIA POR CAPA FUNCIONAL, EJE NUEVO, Y LA PIEZA AGÉNTICA CAE DEL LADO
  CERRADO (T128):** en TianGong es **MIT** todo lo que **declara** el dato (`tidas-spec`,
  `tidas-toolkit`, `tidas-sdks`, `data`, `pcr`) y todo lo que lo **usa** (`platform`, `cli`, `mcp`,
  `foundry`); **sin licencia** todo lo que lo **calcula y gobierna** (`worker` = motor LCIA y
  *solver*, `database` = esquema+RLS, `identity-center`, `release-workflows`, `web-portal`) **y
  `agent-skills`**. Comercialmente es la versión **incómoda**: el motor se reescribe
  (`brightway2-calc` BSD-3 ya lo hace), pero `agent-skills` —7★, el más estrellado de los cinco
  cerrados— es justo la pieza que haría de esto la respuesta agéntica del plano. **«4 de 5 capas
  son MIT» no dice nada si la cerrada es la que se vende.** Las 5 ausencias con **dos oráculos**:
  24 sondas de archivo (3 ramas × 8 grafías) más `search/repositories` en `NOLIC`.
- 🔴 **PRIMER `NOASSERTION` VERDADERO DE ESTA KB, Y EL DISCRIMINADOR PROPIO APUNTABA AL LADO
  EQUIVOCADO (T124).** `wbcsd/data-exchange-protocol` (29★) tiene un `LICENSE.md` de **15.869 B**
  cuya primera línea no vacía es `1  Definitions.` — el perfil exacto de «Apache sin encabezado»
  que otra KB de la flota ya tabuló, y los pases 20/21/24 habían medido `NOASSERTION` **falso**
  3/3, 3/3 y 4/4. **Es verdadero:** cero huellas de `Apache License`, `Grant of Patent License`,
  `Mozilla`, `GNU`, `Redistribution and use in source`, y **`Open Source` 0 veces**. Es una
  licencia **a medida de WBCSD** que concede reproducción **sólo No-Comercialmente** (§2.1(c)) y es
  **non-sublicensable**. **El test correcto no es «¿hay preámbulo institucional?» sino «¿hay un
  cuerpo canónico debajo?», y se contesta con grep de las huellas del cuerpo.** La fila falsa
  habría sido plausible, verificada en bytes y encajada en un patrón ya catalogado: la clase de
  error que nadie vuelve a revisar.
- 🔴 **PACT INVIERTE LA EXPECTATIVA, Y ESO FIJA LA REGLA DE ENTREGA:** el consorcio publica sus
  **implementaciones en MIT** (`pact-directory-service` 1.107 B con push de hoy,
  `pact-conformance-service`) y **restringe la norma**. En un entregable de cliente se **enlaza** la
  especificación y se entrega el código; **no se empaqueta el texto de la norma**.
- 🔴 **ASIMETRÍA REGULATORIA GLOBAL, Y LOCALIZA LA PARTIDA FACTURABLE:** el régimen **obligatorio**
  más duro del plano (**CBAM**, exigible desde **2026-01-01**, primera declaración anual de 2026 que
  vence el **2027-09-30**) tiene **33 repos en total, techo 3★ y casi ninguno con licencia** — el
  único MIT real es `jndunlap/cbam-api` (2★, autor único); mientras el régimen **voluntario** de
  industria (**PACT**) tiene especificación versionada y servicios de conformidad **en MIT con push
  de hoy**. **El código abierto siguió al consenso de industria, no a la obligación legal.**
- **Tres regímenes de licencia graduados por tipo de artefacto (openLCA), y familia nueva para esta
  KB:** **MPL-2.0** (copyleft **por archivo**, banda medida **16.725-16.726 B**) en 15+ repos de
  `GreenDelta`, **esquema en CC0-1.0** (dominio público) y **datos LCIA en CC-BY-SA-4.0**
  (share-alike). Y **quinta aparición de «herramienta permisiva, registro restringido», la primera
  con el mecanismo de cobro hecho software abierto:** `GreenDelta/olca-license` (MPL-2.0) es *«a
  data library licensing framework for openLCA»*.
- **El copyleft está en la GUI — segunda confirmación independiente (T129):** pase 24 `CoolProp`
  MIT / `Cantera` BSD-3 con **DWSIM GPL-3.0** de interfaz; pase 25 `brightway2-*` **BSD-3** con
  **`activity-browser` LGPL-3.0** de interfaz. Dos planos y dos comunidades sin relación, **mismo
  reparto**: deja de ser propiedad del plano del refino y pasa a ser regla del tipo de software. Es
  la restricción **más fácil de cumplir**, porque es la capa que un producto no redistribuye.
- ⚠️ **Tres defectos de método cazados, los tres fabricaban datos falsos:**
  **(a) T125 — homónimo en un campo CURADO:** `topic:lca` tiene **cinco** significados (Life Cycle
  Assessment, Lowest Common Ancestor, Latent Class Analysis, Locally Competitive Algorithm y
  **Letra de Crédito do Agronegócio**, renta fija brasileña), **los 2 primeros por estrellas no son
  el buscado** (`taxonkit` 486★, programación competitiva 443★), y el tópico **verboso**
  (`topic:life-cycle-assessment`, 175) está **limpio** mientras el corto (215) está contaminado.
  **Un campo curado no es un campo desambiguado.**
  **(b) T126 — la lectura en bytes tiene éxito en una dirección que ya no existe:** tres
  migraciones cuenta-personal→organización confirmadas por **SHA de `HEAD` idéntico**
  (`romainsacchi/premise`→`polca/premise`, `linancn/*`→`tiangong-lca/*`), y
  `raw.githubusercontent.com` sirve el `LICENSE` de la vieja. Dos lecturas byte-idénticas **parecen
  confirmación independiente y son un repo contado dos veces**. Firma en el índice: **`422`** (ni
  `total=0` de T94 ni `total=1` de T91).
  **(c) T127 — quinta variante de cero silencioso y la primera AUTOINFLIGIDA:**
  `LCA agent LLM life cycle assessment` → **0** mientras `tiangong-lca/mcp` existe con 9★, porque
  el texto libre hace **AND**. **Cuantos más términos «precisos», más seguro el cero.**
- ⚠️ **Y dos defectos de verificación disparados A LA VEZ en un repo de 273★:**
  `GreenDelta/olca-app` guarda su licencia en **`master/LICENSE.txt`** — rama `master` **y** grafía
  `.txt`. Una sonda a `main/LICENSE` da 404 y habría registrado «sin licencia» para el **openLCA**.
  Las dos reglas ya estaban escritas por separado (pase 18 de automotive y T119a): **lo que falla es
  el producto cartesiano, no cada eje.**
- ⚠️ **La banda de bytes NO sirve para LGPL-3.0 (T130):** `activity-browser` 7.651 B y `PELCA`
  42.802 B con **el mismo SPDX ID**, factor **5,6×**, porque hay dos distribuciones legítimas
  (fichero corto de *additional permissions* vs. texto concatenado). **Para esa familia no existe
  banda.** Las que sí se reconfirman: MIT **1.059-1.176 B**, Apache-2.0 **11.336-11.380 B**.
- ⚠️ **Nota de instrumento:** en esta sesión **`curl -sI https://github.com/…` devuelve 403 a través
  del proxy** y por tanto **no sirve como verificador de URL**; `git ls-remote` sí. Y
  **`orgs/<org>/repos` está bloqueado** (403): la enumeración de dueño se hace con
  `search/repositories?q=user:<dueño>+fork:true`.
- **Regiones: las cinco colocadas.** **NA**: SB 253 — reglamento de CARB en vigor **2026-10-12**,
  **primeros informes de Alcance 1 y 2 vencidos el 2026-11-10**, y el **2026-11-09** el Noveno
  Circuito mantuvo Alcance 1 y 2, **devolvió el Alcance 3** (desplazado a 2027) y dejó en pie la
  suspensión de SB 261 ⚠️ (cautelar preliminar, no sentencia de fondo). **EMEA**: CBAM definitivo
  y declarante autorizado obligatorio desde **2026-01-01**; CSRD tras el Ómnibus I —Directiva
  **(UE) 2026/470**, sólo **>1.000 empleados y >450 M€**, aplicable a ejercicios desde
  **2027-01-01**— y ESRS revisadas (**(UE) 2026/1563**) con **−60 %** de puntos obligatorios y sin
  normas sectoriales; ⚠️ **el umbral de 50 t aplicado a electricidad e hidrógeno está en conflicto
  directo entre fuentes y es justo el caso de energy**. **APAC**: ETS chino con generación + acero,
  cemento y aluminio, **3.680 emisores y ~8,3 Gt CO₂ (>65 %)**, umbral 26.000 t, ~**94,40 CNY/t** al
  2026-09-04, petroquímica anunciada el 2026-08-13 ⚠️ (cobertura 60/65/70 % según fuente). **LATAM**:
  **SICV Brasil** del **Ibict** — banco nacional de inventarios **público y gratuito** con **>200
  inventarios** y doble revisión, el contraste exacto del peaje de datos del resto del mundo
  ⚠️ (es una **base de datos con portal, no un repositorio de código**: no aporta direcciones y no
  se tabula como repo); y **SBCE** (Ley 15.042/2024) con meta de cerrar la regulación secundaria a
  **final de 2026** y reporte desde 2027 ⚠️ (sin reglamento adoptado al 2026-10-12). **Global**: la
  tabla de decisión por capa.
- **Recetas 82-84:** descubrir un stack entero con `topic:` verboso → `user:<dueño>`; la tonelada
  de acero chino que debe declararse en **dos regímenes a la vez** (ETS chino + CBAM) con las
  **cuatro negativas** escritas; y reproducibilidad auditable del número que el cliente **ya
  presentó** en California, con la compuerta de **precisión por encima de recall** porque un
  emparejamiento inventado **fabrica una emisión que la empresa declarará a un regulador que ya la
  tiene en su registro**.
- **QA:** 9/9 frontmatter con vocabulario cerrado (`region: Global`, `updated: 2026-11-30`);
  **80 direcciones re-resueltas por `ls-remote` DESPUÉS de escribirlas, 0 muertas**, y el
  verificador validado con un slug de control inexistente que salió DEAD; licencia **leída en
  bytes** en los 40 repos tabulados, con **dos oráculos** en las 8 ausencias; un solo
  `## Opportunities by region` con las **cinco** subsecciones y bloque nuevo dentro de cada una,
  insertado **de abajo arriba** con *assert* de unicidad de encabezado antes de cada inserción;
  ninguna sección exclusiva de LATAM; append-only verificado **por conteo** en ambos logs
  (25→26 secciones cada uno).
- **Defecto preexistente, no introducido por este pase:** `intel/trends.md` tiene **10 números de
  regla duplicados** (T31-T36, T46-T48 y T94). **T123-T131 son únicos** (verificado con
  `grep -rhoE '^#{1,6} *T[0-9]+'` sobre **todos** los niveles de encabezado). No se renumeran: hay
  referencias cruzadas vivas y corregirlo es trabajo de un pase dedicado.

---
*Red de KBs Globant AI Studios → [globant-kb](../globant-kb/)*
