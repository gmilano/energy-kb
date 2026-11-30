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

## Estado (pase 24 — 2026-11-30)

- **807 direcciones** inventariadas (**método**: `grep -rhoE '(github\.com|gitlab\.com|sourceforge\.net|pypi\.org)/[A-Za-z0-9._/-]+'` sobre `*.md`, `sort -u`). Nuevas de este pase: **26**,
  medidas por `comm -13` contra `HEAD`, **no por aritmética**; **pérdidas: 0** (verificado por
  `comm -23`, salida vacía). Cobertura por forja: 794 `github.com`, 10 `gitlab.com`, 2 `pypi.org`,
  1 `sourceforge.net`. **Este plano es 100 % GitHub** y se midió (T83).
  *El número sólo es comparable con su regex.*
- ⚠️ **El pase 23 actualizó los ocho ficheros de contenido pero no este README** (su frontmatter
  quedó en `2026-11-29` mientras el resto decía `2026-11-30`, y el bloque de estado seguía en el
  pase 22). Corregido en este pase; **el bloque del pase 23 se resume abajo para no perder la
  serie.**
- **Pase 23 (eólica marina y energía del mar):** 23 repos permisivos nuevos; hallazgo de
  instrumento = la organización `WISDEM` **se mudó a `NLRWindSystems`** y la KB tenía corregido el
  renombre a nivel de institución pero **cero de la sub-organización**, donde vivía todo el stack
  marino. T107-T113 y Recetas 76-78.
- **Último pase: downstream y planta de proceso** — refino, petroquímica, simulación de flowsheet y
  propiedades termofísicas. Plano virgen verificado por **grep de control sobre el corpus clonado
  antes de buscar**: `refinery` 0, `refino` 0, `petrochemical` 0, `crude` 0, `distillation` 0,
  `midstream` 0, `flaring` 0, `pipeline integrity` 0, y del lado del tooling `IDAES` 0, `NeqSim` 0,
  `Cantera` 0, `CoolProp` 0, `DWSIM` 0, `flowsheet` 0, `process simulation` 0.
  ⚠️ **Corrección a la nota del pase 21**, que leyó «`upstream` 24» como cobertura de petróleo:
  **ese contador es mayoritariamente el sentido *git* de upstream** (fork upstream). Lo que sí
  prueba que el upstream de O&G está cubierto es `O&G` 21 + `Equinor` 38 + una sección explícita.
  **Un término que es a la vez de dominio y de herramienta está contaminado en las dos
  direcciones.**
- 🔴 **EL HALLAZGO DEL PASE ES GEOGRÁFICO Y ESTÁ INVERTIDO RESPECTO DE LOS 23 ANTERIORES (T114):**
  **los activos están en APAC y el Golfo** (BNEF: China + India = **71 % de las altas de capacidad
  2026-2027**; África + Asia-Pacífico ≈ **95 % del crecimiento neto hasta 2030**; Medio Oriente
  **>40 %** del polietileno nuevo de 2026), **la regulación está en EMEA** (Reglamento de Metano de
  la UE: puerta de **MRV equivalente el 2027-01-01** sobre el **importador**), y **el software lo
  escriben NA, Europa y Brasil** — Caltech, DOE, Illinois, MIT, ETH Zúrich, Equinor, oemof y DWSIM.
  **Cero artefactos de origen asiático o del Golfo.** La región que construye el 71 % de la
  capacidad nueva escribe el 0 % de las herramientas abiertas para operarla. *(Reserva de
  instrumento: medido sobre el índice de GitHub **en inglés**.)*
- 🔴 **LATAM INVIERTE SU PATRÓN DE LOS DOS PASES ANTERIORES.** Los pases 22 y 23 cerraron LATAM con
  «regulación y demanda reales, cero software propio». Aquí **LATAM tiene la herramienta de
  referencia**: **DWSIM** (`DanWBR/dwsim` GPL-3.0 **548★** + `dwsim5` 183★ + `dwsim10` 65★ con push
  el día de la medición), el simulador de procesos abierto más adoptado del plano. **Región
  establecida por evidencia del artefacto, no por el apellido del autor (T104): el badge del propio
  README apunta a `dwsim.inforside.com.br`.** El patrón «LATAM no aporta código» **es propiedad del
  plano, no de la región.**
- **El gradiente de licencia es el más favorable que esta KB ha medido**, y es lo contrario del
  pase 11 de retail («lo que se puede construir no puede almacenar nada»): **la ruta completa de
  cálculo es permisiva de punta a punta** —propiedades MIT (`CoolProp` 1.134★, `thermo` 804★),
  cinética y optimización BSD-3 (`Cantera` 894★, `IDAES` 363★), gas natural Apache-2.0 (`neqsim`
  177★) y el agente MIT (`PID-to-Knowledge-Graph` 487★)— **y lo único copyleft es la interfaz
  gráfica** (DWSIM), que es la parte que un engagement no necesita redistribuir. La costura está
  escrita en la Receta 80: DWSIM como banco de validación **en proceso separado**, nunca enlazado.
- **Capa agéntica: existe y es diminuta — 2 artefactos de dominio, 7 de 9 consultas en
  `total_count` 0.** El fuerte, `ScottDuncanAI/PID-to-Knowledge-Graph` (MIT, 487★, push
  2026-11-26), convierte P&ID **escaneados** en grafo de conocimiento y **se distribuye como skill
  de Claude** — primera vez que esta KB tabula un artefacto de dominio cuyo formato de distribución
  es una skill. El otro es `dwsim-mcp` (GPL-3.0, **1★**): se registra, no se propone.
- **Lo que falta es la capa de dominio intermedia, y eso ES la partida facturable (T122):** la
  física de primer nivel está resuelta y permisiva, mientras la aplicación del refino está vacía
  (`refinery optimization linear programming` → 4 repos **todos sin licencia**, techo 1★;
  `digital twin refinery plant` 0; `pipeline integrity` 0; `OGMP methane emissions reporting` 0;
  control avanzado de procesos **0 real**). Es el patrón **inverso** al habitual de esta KB («la
  plataforma se adopta, el agente se construye»).
- **Licencias — tres cosas nuevas.** **T116:** `NOASSERTION` **falso 4 de 4 y los cuatro
  institucionales** (IDAES = BSD-3 con preámbulo de cinco instituciones, 2.877 B; Cantera = BSD-3
  de Caltech, 1.796 B; BioSTEAM = **NCSA**, 3.355 B; RMG-Py = MIT, 1.164 B) → **confirma el
  discriminador de T102 en un cuarto plano**. **T117: familia nueva, NCSA** (University of
  Illinois, permisiva, OSI). **T118 — colisión de banda:** la **Modelica License 2** mide
  **12.104 B** contra la banda Apache de **11.336-11.380 B**, ~750 B de separación, **y ML2 no es
  permisiva ni OSI** → tercera categoría de T106. **Regla: por encima de ~5 KB la banda de bytes
  sólo propone; hay que leer la primera línea del archivo.**
- 🔴 **DOS DEFECTOS DE MI PROPIO VERIFICADOR, LOS DOS FABRICAN UNA AUSENCIA DE LICENCIA (T119):**
  (a) `raw.githubusercontent.com` **distingue mayúsculas** y el archivo de Cantera se llama
  **`License.txt`** — una lista en mayúsculas devolvió «sin licencia» para un repo de 894★ que la
  tiene (tercera grafía vista en la flota, tras `license.txt` en retail); (b) un **`429 Too Many
  Requests` se leyó como ausencia** en `thermo` (804★) y `fluids` (472★), porque el verificador
  sólo aceptaba `200`. **Es el hermano exacto del defecto del pase 21 (el GET por rango devuelve
  206, no 200).** Y el sesgo es peor de lo que parece: **los repos que más se limitan por tasa son
  los más estrellados**, así que el defecto borra preferentemente el software importante.
- **Cuarta variante de cero silencioso (T120):** el **texto libre con nombre de dueño** devuelve
  `total=0` — `CalebBell chemicals` → 0 mientras el repo existe con **320★**, y
  `topic:chemical-engineering` devuelve `thermo` en primera página. **3 de 3.** Se suma a T91
  (renombre → `total=1`), T94 (fork → `total=0`) y T103 (un `422` no es `total=0`). **Para buscar
  por dueño, `user:`/`repo:`; por tema, `topic:`. El nombre de una persona en texto libre es
  ruido.**
- **T121 — un `total=1` puede ser un falso positivo completo:** `advanced process control soft
  sensor industrial` devuelve un único resultado y es **`zszszszsz/.config` (MIT, 373★)**, un
  fichero de configuración de **OpenWrt**. **Un `total=1` es más peligroso que un `total=0`:
  el cero se investiga, el uno se tabula.**
- **Regiones: las cinco colocadas.** **NA**: EIA — capacidad operable **~18,2 M b/cd al
  2026-01-01**, **−250.000 b/cd en 2025**; LyondellBasell Houston (263.776 b/cd, mar-2025) y
  Phillips 66 Los Ángeles (138.700 b/cd, 4T-2025) retiraron ~400.000 b/d; ⚠️ Valero Benicia
  (145.000 b/d) con **estado en conflicto** entre fuentes (cierre completado abr-2026 vs *idled*).
  **EMEA**: la puerta de metano (fechas **secundarias**, `energy.ec.europa.eu` **no resuelve en
  esta sesión**, segunda vez consecutiva) + contracción con cifras en conflicto declaradas
  (~25 % de refinerías / ~10 % de capacidad según la Comisión vs −20 % y 35 cierres según
  Concawe); Wesseling 90.000 b/d cerrada mar-2026, Grangemouth primavera 2026.
  **APAC**: techo chino de **20 M b/d** y consolidación de *teapots*; Shaheen (Ulsan) ~3,2 Mt/año,
  primer uso comercial grande del **TC2C** de Aramco; ⚠️ utilización china ~72 % y 4-5 M bbl/d de
  sobrecapacidad **no verificados**. **LATAM**: Petrobras **101,2 % en 2T26** y 98 % en octubre
  frente a Pemex en **~58-60 %** de sistema y Dos Bocas entre **42 % y 60 %** según fuente (⚠️ la
  dispersión **es** el dato); **más capacidad instalada y a la vez más importación de combustible**
  en México = problema de disponibilidad, no de capacidad, y es el caso de negocio de la Receta 81.
  **Global**: el gradiente de licencia como tabla de decisión de compra.
- **Recetas 79-81:** expediente de equivalencia MRV de metano para importar a la UE (con la
  compuerta de *tags* y **cuatro negativas escritas**, incluida no citar las fechas como
  verificadas); gemelo termodinámico con **ruta de distribución 100 % permisiva** y la costura
  DWSIM-en-proceso-separado; y P&ID escaneado → grafo de activos con **precisión por encima de
  recall**, porque un *tag* inventado **fabrica un activo que el regulador pedirá inspeccionar**.
- **QA:** 9/9 frontmatter con vocabulario cerrado (`region: Global`, `updated: 2026-11-30`);
  **28 direcciones re-resueltas por `ls-remote` DESPUÉS de escribirlas, 0 muertas, y el verificador
  validado con un slug de control inexistente que salió DEAD**; licencia leída en bytes en los 27
  repos tabulados; un solo `Opportunities by region` con las **cinco** subsecciones y bloque nuevo
  dentro de cada una, insertado **de abajo arriba** con *assert* de unicidad de línea antes de cada
  inserción; ninguna sección exclusiva de LATAM.
- **Defecto preexistente, no introducido por este pase:** `intel/trends.md` tiene **10 números de
  regla duplicados** (T31-T36, T46-T48 y ahora también **T94**). **T114-T122 son únicos**
  (verificado con `grep -rhoE '^#{1,6} *T[0-9]+'` sobre **todos** los niveles de encabezado, según
  la lección del pase 21). No se renumeran: hay referencias cruzadas vivas y corregirlo es trabajo
  de un pase dedicado.

---
*Red de KBs Globant AI Studios → [globant-kb](../globant-kb/)*
