---
industry: energy
region: Global
updated: 2026-11-29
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

## Estado (pase 21 — 2026-11-29)

- **703 direcciones** inventariadas, licencia leída byte a byte. **Cobertura por forja:**
  692 `github.com`, 9 `gitlab.com`, 1 `sourceforge.net`, 1 PyPI. Direcciones nuevas de este pase:
  **32**, medidas por `comm` contra `HEAD` con el mismo regex, no por aritmética. **Este plano es
  100 % GitHub:** no agregó ninguna dirección de otra forja, y eso se midió (T83).
- Último pase: **la capa geoespacial de acceso a la energía** — plano virgen confirmado con **33
  sondas de control en español** (`OnSSET` 0, `electrification` 0, `off-grid` 0, `least-cost` 0,
  `nightlight` 0, `Banco Mundial` 0). Cinco capas, todas permisivas: `gridfinder` (MIT, 76★,
  red MT desde luces nocturnas), `OnSSET/onsset` (**MIT**, empujado 2026-11-25), `gep-onsset`
  (**MIT**, la versión del Banco Mundial), `PopCluster`/`HDBSCAN` (MIT), `M-LED`/`agrodem` (MIT),
  `GEP explorer` (MIT). Ver `repos/foundations.md` (pase 21).
- **EL HALLAZGO DEL PASE INVALIDA EL MÉTODO DE DESCUBRIMIENTO DE 21 PASES — leer `intel/trends.md`
  T94 antes de declarar que un repo no existe:** `repo:<owner>/<name>` en `search/repositories`
  devuelve **`total=0` para un FORK, sin error** (medido **4 de 4**; `fork:true` devuelve 1). Es el
  espejo exacto de T91 (un renombre devuelve `total=1`). **En este plano el entregable de un país
  *es* un fork**, así que un método ciego a forks borra la capa regional justo donde la colocación
  regional es el producto.
- **Antes de aceptar un veredicto de licencia:** **T95** — `NOASSERTION` fue falso **3 de 3** acá y
  **6 de 6 en dos planos**, con una causa nueva y más limpia que la del pase 20: **la línea de
  copyright que envuelve a una segunda línea** (control limpio: `gridfinder`, 1 línea 1 autor →
  MIT detectado; `onsset`, 2 líneas 6 autores → `NOASSERTION`, cuerpo MIT byte-idéntico). **Y el
  falso negativo se hereda por copia del archivo.** Rango MIT medido: **1.067–1.164 B** (confirma
  T90). **T96:** la **documentación no es un oráculo** — `microgridspy` dice «Apache 2.0» en sus
  docs y el archivo es **EUPL-1.2** (13.827 B), recíproca. **T98:** un fork puede ser **más
  restrictivo** que el upstream (`akorkovelos/PyOnSSET` MIT → `carderne/PyOnSSET` GPL-3.0).
  **T99:** un stack Apache-2.0 puede llevar **GPL-3.0 en el medio** (GroundBolt: 4 de 5
  componentes Apache, `symmetricds` GPL-3.0).
- **Trampa nueva de clase distinta (T97): HOMÓNIMO, no subcadena.** `minigrid` en GitHub devuelve
  el *gridworld* de RL de **Farama**, no electrificación rural: los 5 resultados de
  `minigrid agent LLM` son LLM4Teach/PPO/GRPO. El token está **completo y bien escrito** y denota
  otro dominio, así que **inspeccionar las coincidencias no lo detecta** — se corrige cambiando el
  término. (Y las trampas de subcadena siguen: los **83** falsos de `LCA` = al*ca*nce fueron
  reconfirmados este pase.)
- **Vertical nueva, con sus advertencias en la primera página:** el linaje **SparkMeter** abierto en
  Apache-2.0 — `EarthSpark/thundercloud` (9★, 20 contribuidores, 2026-10-10), un código base con
  tres nombres (`sparkmeter` / **ThunderCloud** en nube / **GroundBolt** en tierra) y
  sincronización bidireccional tierra↔nube. **Arquitectura offline-first**, que contradice el
  supuesto conectado de 20 pases. **Su propio README prohíbe producción** («developer preview… must
  not be deployed to production») y su sync es **GPL-3.0**. Ver `verticals/solutions.md`.
- **La capa agéntica del plano está vacía y el cero está medido en cuatro consultas** —
  predicción falsable **N-acceso-1** en `agents/top.md`. Forma del engagement, séptima vez:
  **la plataforma se adopta, el agente se construye**, y acá con el argumento más fuerte porque el
  motor es MIT, la autoría es KTH + Banco Mundial y el compromiso tiene fecha.
- **Contraste regional del pase: la «A» de EMEA estaba vacía y se midió** — `África` 2, `Africa` 0,
  `subsahariana` 0, `Nigeria`/`Kenia`/`Ghana`/`Eskom` 0 sobre 20 términos. **EMEA significaba
  Europa.** Corregido con **Mission 300** (50 M conexiones anunciadas 2026-06-16, **y la objeción
  de ODI de que no se publicó la línea de base — citar ambas**), el *compact* de **Kenia** que
  prioriza **planificación de mínimo costo** (= el entregable exacto de este plano), y el
  **14 %** de desembolso sobre US$9.100 M que prueba que el cuello de botella es el **expediente**,
  no el capital. **Medio Oriente sigue siendo hueco declarado.**

---
*Red de KBs Globant AI Studios → [globant-kb](../globant-kb/)*
