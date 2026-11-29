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

## Estado (pase 22 — 2026-11-29)

- **746 direcciones** inventariadas (**método**: `grep -rhoE '(github\.com|gitlab\.com|sourceforge\.net|pypi\.org)/[A-Za-z0-9._/-]+'` sobre `*.md`, `sort -u`). Nuevas de este pase: **23**,
  medidas por `comm -13` contra `HEAD`, **no por aritmética**; **pérdidas: 0**. Cobertura por
  forja: 733 `github.com`, 10 `gitlab.com`, 2 `pypi.org`, 1 `sourceforge.net`. **Este plano es
  100 % GitHub** (22 de 23 + 1 PyPI), y se midió (T83). *El número sólo es comparable con su
  regex: el del pase 21 (703) se midió con otro.*
- Último pase: **comunidades energéticas y mercados locales P2P / de flexibilidad** — plano virgen
  confirmado con **43 sondas de control en español** antes de buscar (`P2P` 0, `peer-to-peer` 0,
  `energy community` 0, `comunidad energética` 0, `clave de reparto` 0, `flexibility market` 0,
  `aggregator` 0, `transactive` 0, `blockchain` 0). **Dos contadores altos eran subcadena y se
  midieron:** `LEM` 341 → **0** con límite de palabra (era `problema`, `implementación`,
  `Alemania`) y `DSM` 67 → **0** (era `opendsm`, `dsmr`).
- **EL HALLAZGO DEL PASE INVIERTE SIETE PASES DE MEDICIÓN AGÉNTICA — leer `intel/trends.md` T105
  antes de reportar otro «cero agéntico»:** en este plano la capa agéntica **existe** (cinco
  artefactos de 2026 con LLM en el lazo: puja estratégica en subasta doble, *fairness shaping*
  sobre MARL, workflow experto con LangGraph, arbitraje con 21 agentes MAPPO) y es **proponible en
  cero**: cuatro repos **sin archivo de licencia** (404 en `LICENSE`/`LICENSE.txt`/`LICENSE.md`/
  `COPYING`, los cuatro) y uno **inobtenible**. **«Existe» y «se puede usar» son dos mediciones
  distintas, y esta KB sólo hacía la primera.** Un cero de existencia se investiga; un cero de
  licencia se negocia o se reimplementa (Receta 74).
- **HALLAZGO DE VERTICAL, y matiza una conclusión de diez pases:** **OptimCE** — **13 repos
  Apache-2.0** (11.337 B cada uno, push 2026-11-28) con **CRM de miembros, generación y simulación
  de claves de reparto, facturación, y generación del expediente regulatorio ante el CWaPE**
  (Locomotrice / Win2Wal, **Université de Liège** BEMS + CECOTEPE, Bélgica). «No hay ERP/CRM de
  **utility** abierto» **sigue siendo cierto**; «no hay CRM de **comunidad energética** abierto»
  **ya no lo es**. Y el **expediente** que esta KB identificó cuatro veces como el entregable real
  ya tiene implementación de referencia: `administrative-document`. Ver `verticals/solutions.md`.
- **Antes de aceptar un veredicto de licencia, dos vueltas de tuerca nuevas:**
  **T102** — `NOASSERTION` fue **verdadero 4 de 4** acá, contra **falso 6 de 6** en los dos planos
  previos, y la causa **separa las dos poblaciones**: el falso negativo pertenece a repos
  **institucionales que sí tienen archivo**; el verdadero, a **suplementos académicos individuales
  que no lo tienen**. No inferir «NOASSERTION ⇒ permisivo institucional»: acá habría tabulado cinco
  repos sin derechos como proponibles. **T106** — **la licencia que bloquea no siempre es
  copyleft:** `nrgise-open` (59★, el repo **más estrellado y más nuevo del plano**, trending) es
  **CC BY-NC-SA 4.0** (20.848 B). El `NC` es **prohibición de finalidad, no obligación de
  distribución**, así que la regla de arquitectura de esta KB —aislar el copyleft por proceso— **no
  lo levanta**. El triaje necesita **tres** categorías: permisiva / copyleft aislable / **no
  utilizable**.
- **Trampa nueva, y es T97 ejecutando código (T100): el homónimo se mudó al índice de paquetes.**
  `pip install hamlet` **no** trae el framework MIT de TUM: trae **v10.0.1 GPLv3,
  *«Building your infrastructure»*** — otro proyecto, otro dominio, otra licencia, contraída en el
  build del cliente. HAMLET se instala **desde el repo** con su `uv.lock`. Y **T101**:
  `license_expression` (PEP 639) es el oráculo que cerraba el caso abierto de T84 — BREOS trae
  `license` **vacío** y `license_expression: BSD-3-Clause`.
- **T103:** un **`422 Validation Failed`** en `search/repositories` **no es `total=0`** — es la
  tercera variante silenciosa junto a T91 (renombre) y T94 (fork), mezcla «no existe» con «no
  tenés permiso», y acá reveló que **un paper publica código inobtenible**. **T104:** la **región
  no se infiere del nombre del autor** — BREOS (autor con apellido lusófono) es **Portugal**, y lo
  dice el preset del README (`--location porto`, `--cost-preset residential-pt`), no el perfil.
- **Huellas de licencia por tamaño (acumuladas):** MIT **1.067–1.176 B** (este plano: 1.073–1.139,
  **confirma T90 en un tercer plano**); GPL-3.0 canónico **35.149 B** (`lemlab` = **tercera**
  aparición byte-idéntica tras `symmetricds` y `offgridders`); Apache-2.0 **11.337–11.380 B**
  (OptimCE aporta la variante de 11.337); BSD-3-Clause **1.526 B**; **CC BY-NC-SA 4.0 20.848 B**.
- **Regiones: el plano colocó las cuatro, y una quinta se midió por primera vez.**
  **EMEA** es el gancho más fechado que esta KB tiene: **Directiva (UE) 2024/1711, nuevo Art. 15a
  de *energy sharing*, plazo 17-jul-2026 vencido**, infracciones abiertas el 25-sep-2026 y **18
  Estados** reportados en falta — **incluida Bélgica, que es donde corre OptimCE** (⚠ fecha, acto y
  lista son de **fuente secundaria**: `energy.ec.europa.eu` y `eur-lex.europa.eu` **no resuelven en
  esta sesión**, así que **no están verificados a nivel de documento**). **LATAM**: Colombia con
  **CREG Res. 101 072 de 2025** (figuras **AGRC** y **GDC**, que son dos reglas de liquidación) y
  **589 comunidades implantadas a julio-2026 en 130 municipios, >20.000 usuarios** — regulación y
  demanda reales, **cero software**; en Brasil **el P2P no está contemplado** (sólo condominios,
  consorcios y cooperativas). **NA**: la comunidad solar es un segmento que esta KB no tenía, y
  **se contrae** (+12 % en 2026 y luego −5 %/año hasta 2030, WoodMac/CCSA; NY+IL = **68 %** de la
  capacidad 2025), con la compensación —**VDER**, virtual net metering, NEM 1.0→2.0— como el
  producto real. **APAC**: India es el único con instrumento fechado (**DERC aprobó el piloto P2P
  de BSES Rajdhani el 12-feb-2026**, Delhi–UP, bajo el India Energy Stack de REC Limited) y **no es
  nacional**; **hueco declarado:** sin documento regulatorio de Japón ni Australia. **Medio Oriente
  medido por primera vez** (era hueco declarado): *Saudi Electricity Company* **se renombró «Saudi
  Energy» en feb-2026** —el renombre exacto que T91 demostró invisible—, 49 subestaciones en
  H1-2026, Masdar US$6.000 M en Abu Dabi, CCG >3 GW de datacenters a cinco años (S&P); **y cero
  marcos regulatorios de IA para utilities encontrados**. El Medio Oriente **no aportó nada a este
  plano**, y se dice para que el silencio no se lea como cobertura.
- **Defecto preexistente registrado, no introducido por este pase:** `intel/trends.md` tiene
  **9 números de regla duplicados** (T31–T36 y T46–T48, cada uno dos veces), heredados de pases
  anteriores. **T100–T106 son únicos.** No se renumeraron porque hay referencias cruzadas vivas:
  corregirlo es trabajo de un pase dedicado, con `grep -nE '^#{1,4} *T[0-9]+'` sobre **todos** los
  niveles de encabezado.

---
*Red de KBs Globant AI Studios → [globant-kb](../globant-kb/)*
