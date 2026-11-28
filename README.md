---
industry: energy
region: Global
updated: 2026-11-28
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

## Estado (pase 20 — 2026-11-28)

- **674 direcciones** inventariadas, licencia leída byte a byte. **Cobertura por forja, con regex
  consciente de subgrupos:** 663 `github.com`, 9 `gitlab.com`, 1 `sourceforge.net`, 1 PyPI.
  Direcciones nuevas de este pase: **37**, medidas por `comm` contra `HEAD`, no por aritmética.
- Último pase: **la capa de programación hidrotérmica estocástica** — el plano virgen que
  13 términos de control confirmaron ausente (`SDDP`, `hydrothermal`, `NEWAVE`, `DECOMP`,
  `embalse`, `caudal`, `inflow`… = 0) mientras `Sienna` ya aparecía 24 veces. **El motor es
  MPL-2.0, los modelos son MIT y las instituciones son brasileñas:** `odow/SDDP.jl` (362★),
  `psrenergy/IARA.jl` (PSR **+ CCEE**, la cámara que liquida el mercado brasileño),
  `LAMPSPUC/HydroPowerModels.jl` (PUC-Rio), `openDESSEM`, más `neuralhydrology` (598★) y
  `Deltares/Wflow.jl` del lado de las afluencias.
- **La capa agéntica de este plano está vacía y el cero está medido en cuatro consultas:**
  `agent hydropower reservoir LLM` = 0. Ver `agents/top.md` (pase 20) y la predicción falsable
  **N-hidro-1**. Forma del engagement: **la plataforma se adopta, el agente se construye.**
- **Lectura obligatoria antes de aceptar un veredicto de licencia:** `intel/trends.md` **T89** —
  `NOASSERTION` fue falso **3 de 3** en este plano, siempre por **una frase de preámbulo
  institucional sobre el texto canónico**; y **T84**, que un `other`/`NOASSERTION` no informa en
  ninguna de las dos direcciones.
- **Antes de rechazar un archivo de licencia por su tamaño:** `intel/trends.md` **T90** — la
  longitud se descompone en **tres** causas (reflujo de Markdown, texto canónico, preámbulo de
  titular). La «puerta de longitud» de automotive habría rechazado **cuatro concesiones MIT
  válidas** de este pase. El rango MIT medido acá es **1.059–1.176 B** sobre 14 repos.
- **Antes de declarar que algo no existe:** `compose/patterns.md` **Receta 69** (tres llamadas,
  cinco trampas), **T91** (el renombre `NREL-Sienna`→`Sienna-Platform` devuelve `total=1` **sin
  error**) y **T88** (las sondas en inglés contra una KB en español dan falsos huecos).
  Regla de consulta corta, cuarta confirmación: `user:SINTEF hydro power scheduling` = **0**,
  `hydropower` = **830**.
- **Trampa de subcadena, cuarto pase consecutivo:** `ONS` devuelve **981** coincidencias en esta KB
  y son casi todas *cons*umo / resp*ons*e / c*ons*ulta, **no** el operador brasileño. `pipeline`
  devuelve 33 y son *data pipelines*. **Inspeccionar las coincidencias, nunca el contador.**
- **Contraste regional del pase (T92):** Brasil **abre** (CCEE co-publica con licencia permisiva
  lo que debe poder auditar) y Noruega **cierra** (SINTEF vende SHOP como servicio a ~25
  productores que generan ~80 % de la electricidad noruega). **Una sola ley explica los dos lados.**

---
*Red de KBs Globant AI Studios → [globant-kb](../globant-kb/)*
