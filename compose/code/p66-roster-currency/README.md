# `p66-roster-currency` — la escalera de licencias POR FAMILIA, y los cuatro defectos que encontró en sí misma

**Pase 66 · puerta nº 39.** Esta carpeta existe porque la escalera de licencias de esta KB
**adjudicó mal 3 de 13 ficheros** en este mismo pase, y los tres fallos fueron **silenciosos**.

## Qué hace

`licladder.sh owner/repo dir` resuelve la concesión de licencia de un repositorio leyendo el
fichero **byte a byte** desde `raw.githubusercontent.com`, y emite:

```
owner/repo|fichero|rama|bytes|sha256(12)|any=N|word=N|grant=0|1|fam=FAMILIA
```

- `any=` → `grep -c 'MIT'` (subcadena, **infla**)
- `word=` → `grep -cw 'MIT'` (palabra)
- `fam=` → familia resuelta por **FRASE DE CONCESIÓN**, nunca por el nombre

## Los cuatro defectos que encontró en sí misma, en orden

1. **`grep -c` + `|| echo 0`.** `grep -c` sale con código 1 cuando cuenta 0, así que el `||`
   disparaba y añadía un segundo `0` **en cada línea**. Salida corrupta en 13 de 13 filas.
2. **Sin peldaño MPL.** `openMF/web-app` y `openMF/mifos-x-field-officer-app` son **MPL-2.0** y
   daban `grant=0`, **indistinguible de «no hay fichero de licencia»**. 🔴 **Éste es el defecto
   que la nominación nº 4 del `pase 65` predijo para el dominio público (CC0 sin peldaño de
   renuncia) y que aquí se reproduce con otra familia. El fallo es SILENCIOSO porque `0`
   significa dos cosas.** Remedio: enumerar familias y devolver **`UNKNOWN-FAMILY`**.
3. **Sólo la voz PASIVA del verbo.** La ASF escribe *«The ASF **licenses this file to you**
   under the Apache License»*; la escalera buscaba *«licensed under the apache license»*.
   **`apache/fineract`, 2.751 ★, se declaraba sin concesión.**
4. **Último-match-gana.** `openMF/web-app` se declaró **GPL-ISH** teniendo por primera línea
   *«Mozilla Public License Version 2.0»*, **porque el texto íntegro de la MPL cita a la GPL**
   en su cláusula de licencia secundaria. 📌 **El ORDEN de los peldaños es una propiedad de
   CORRECCIÓN, no de estilo: las licencias se nombran unas a otras.**

## Control, para que el control controle algo

El defecto nº 4 se verificó **sobre el fichero que lo produjo**, no sobre un sustituto:

```
$ grep -ci 'gnu general public license' bodies/openMF_web-app.license   # 1
$ head -1 bodies/openMF_web-app.license   # Mozilla Public License Version 2.0
```

🔑 **Y el control que lo hace concluyente: el MISMO proyecto, con su *notice* corto de 4.886 B
(`mifos-x-field-officer-app`), se adjudicaba MPL correctamente desde el principio. Misma
licencia, dos formas de fichero, dos veredictos** — que es la prueba de que el defecto estaba
en el orden y no en el texto.

## El peldaño de ORTOGRAFÍA (amplía `65-L3`)

`65-L3` mandó variar MAYÚSCULAS/minúsculas tras encontrar `license.txt`. **Insuficiente:**
`openMF/mifos-x-field-officer-app` tiene el fichero en **`LICENCE`** (grafía británica), y
`LICENSE`, `LICENSE.md`, `LICENSE.txt`, `license`, `license.md`, `license.txt` y `COPYING`
dieron **404 los siete**. La lista de rutas incluye ya, y no hay que redescubrirlos:

```
LICENSE LICENSE.md LICENSE.txt license license.md license.txt
COPYING COPYING.md Licence LICENCE APACHE_LICENSETEXT.md LICENSE-MIT
```

(`APACHE_LICENSETEXT.md` viene de `64-L3`: es donde vive la concesión de `apache/fineract`.)

## Resultado sobre la muestra del pase: 13 ficheros

| Métrica | Valor |
|---|---|
| Ficheros leídos byte a byte | **13** |
| Concordancia con `license.spdx_id` de la API **tras** reparar | **13 / 13 (0 % discrepancia)** |
| Concordancia **antes** de reparar | **10 / 13 (23 % discrepancia)** |
| Filas con `grep -cw 'MIT'` = 0 **y** concesión válida | **8 / 13** |
| Familias presentes | MIT-ISH 6 · APACHE-2 4 · MPL-2 2 · BSD-ISH 1 |

🔴 **`66-L8` — y es una corrección retroactiva a la flota: la «tasa de discrepancia API↔fichero»
mide el INSTRUMENTO tanto como el corpus.** `automotive` publicó 21,4 % y `energy` 6,9 % **como
propiedad de los repositorios**. En esta muestra, **23 de los 23 puntos porcentuales eran
míos**. **No es una tasa del corpus mientras la escalera no esté probada sobre todas las
familias presentes en la muestra.**

## Portadores de la subcadena `MIT`, lista acumulada (no redescubrir)

| Portador | Visto en | Familia |
|---|---|---|
| `LIMITED` | `automotive` (AGPL-3.0, GPL-2.0) · **`energy` p66: `digitalbazaar/vc-revocation-list`** | **AGPL · GPL · BSD** |
| `PERMITTED` | `automotive` (AGPL-3.0, GPL-2.0) | AGPL · GPL |

📌 **`vc-revocation-list` es BSD-3-Clause y marca `any=2 / word=0`: los dos aciertos son
`LIMITED`. Tercera familia con el portador, y `-w` lo rechaza bien en las tres.**

## Lo que esta escalera todavía NO hace

- No lee licencias **duales** ni ficheros con dos concesiones: devuelve la primera que gana.
- No resuelve `NOASSERTION` cuando **no hay fichero** en ninguna de las 12 rutas: devuelve
  `NOFILE`, y eso **no** es «sin licencia» (puede estar en el README — `64-L3`).
- **No se ha corrido sobre las fichas históricas**, que es la nominación nº 1 del `pase 67`.
