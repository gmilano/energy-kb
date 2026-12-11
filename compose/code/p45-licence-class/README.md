# `p45-licence-class` — clasificador de licencias por BYTES (pase 45, 2026-12-11)

**Plano:** el deber de **ENSAYAR el equipo antes de conectarlo** (puerta nº 18, la
puerta de ENSAYO: IEEE 1547.1 / UL 1741 · EN 50549 + NC RfG · AS/NZS 4777.2 +
CSIP-AUS · INMETRO-PRODIST).

## Qué es

Un clasificador de **19 ficheros de licencia leídos por bytes** el 2026-12-11 desde
`raw.githubusercontent.com`, contra la etiqueta `license.spdx_id` que devuelve
`search/repositories`. Sólo biblioteca estándar. El snapshot está **fijado** en
`snapshot.tsv`, así que el resultado es reproducible sin red.

## Cómo re-ejecutarlo

```bash
python3 -I compose/code/p45-licence-class/licence_class.py
```

Desde la raíz del repo o desde cualquier sitio: el script resuelve `snapshot.tsv`
contra su **propia** ruta, no contra el directorio de trabajo.

## Qué demuestra (medido, no inferido)

1. **La API discrepa del fichero en 3 de 19 (16 %)**, y en los tres el fichero es
   legible y **no ambiguo**. Las tres discrepancias son `NOASSERTION` contra un
   fichero que nombra su licencia en la primera línea.
2. **La longitud normalizada NO identifica una licencia.** Hay **3 colisiones**
   (misma longitud normalizada, sha distinto) sobre 11 longitudes distintas:
   **1.059 B**, **1.062 B** y **1.068 B**. Esta KB cita longitudes como identidad
   («MIT (1.069 B)») en decenas de sitios: la longitud es un **componente de
   huella**, nunca una identidad.
3. **La invariante Apache-2.0 de la flota (10.223 B normalizados, 9/9 en el pase
   44) tiene un punto ciego.** `sandialabs/svp_1547.1` **es** Apache-2.0 —lo dice
   su propio `LICENSE`— y mide **714 B**: la invariante lo **rechaza**. La
   invariante prueba «el texto legal está intacto»; **no** prueba «este repo es
   Apache-2.0».
4. **Veredicto de construibilidad: 17 de 19.** Los dos que no: `sunspec/svp_UL1741SA`
   (**sin ningún fichero de licencia**, 404 en las siete rutas candidatas) y
   `Linker-Technology-GmbH/eu-ci-bess-grid-reference` (**CC BY 4.0**: licencia de
   contenido, utilizable como **dato con atribución**, no como código).

## Las cinco clases

| Clase | Qué es | Instancias |
|---|---|---|
| `TEXTO_COMPLETO` | El texto legal estándar, íntegro | 15 |
| `POR_REFERENCIA` | Nombra la licencia y la apunta por URL, **sin** el texto legal | 1 |
| `RECORTADA` | Texto estándar **+ prosa que acota el alcance** | 1 |
| `LICENCIA_DE_CONTENIDO` | CC BY 4.0 u otra licencia de obra, no de software | 1 |
| `ABSENTE` | No hay fichero de licencia en ninguna ruta candidata | 1 |

## Advertencias

- `snapshot.tsv` es una **foto del 2026-12-11**. Las licencias cambian; re-leer por
  bytes antes de citar.
- `norm_bytes` = longitud tras colapsar `\s+` a un espacio, que es la regla de
  normalización de esta KB. **No** es insensible a cambios de contenido.
- La clase `POR_REFERENCIA` se decide con un umbral (`< invariante/4`), no con un
  parser de SPDX. Con un solo caso en el snapshot, el umbral está **ajustado a ese
  caso** y debe re-validarse en cuanto haya un segundo.
