# `p53-publication-duty` — la puerta nº 26, ejecutable

```
python3 -I publication_duty_test.py     # PASS=37 FAIL=0
```

Hereda el `p52-complaint-clock` **sin reescribirlo** (deuda 14): entran tal cual
los veredictos `PERMISSIVE`, `COPYLEFT`, `NOT_LICENSABLE`, `NO_DERIVATIVES`,
`NO_GRANT`, `PROPRIETARY` y las notaciones `AS_FULL_TEXT`, `BY_REFERENCE`,
`IN_ARTEFACT`, `ABSENT`, `BY_DELEGATION`. Este módulo añade **cuatro cosas**:

| Añadido | Qué es | Por qué |
|---|---|---|
| `DATABASE_RIGHT` (**causa nº 8**) | la concesión recae sobre el **derecho de base de datos**, no sobre el copyright del programa | `tarifas-aneel-odbl` sirve 25.278 B de ODbL-1.0, que licencia *«specific rights that cover databases»* |
| `FIELD_ONLY` (**notación**, no causa) | la API afirma un SPDX concreto y **no hay bytes** detrás en ninguna ruta canónica | `OfgemDNOdataX`: `CC0-1.0` en el campo, **5 rutas 404**, `README` sin concesión |
| `licence_units()` | devuelve `REPO` / `DIRECTORY` / `FILE` / `FRAGMENT` | `ckan/ckan` nombra `ckan/lib/pagination.py` y dice *«contains PARTS of»* |
| `CountingRule` / `PublishedSeries` | el reloj y el **criterio de recuento** del dato publicado | la pieza que el plano mide que falta en las cuatro regiones |

🔴 **El criterio de individuación está escrito en el docstring ANTES de contar**
(nominación nº 2 del `pase 52`): **una causa nueva exige un MECANISMO nuevo de
concesión.** Las siete anteriores describen *cómo se expresa* una concesión sobre
el copyright de un programa; ésta cambia **el objeto** de la concesión. Por eso
**CC0 sobre datos es la misma causa, no la nº 9**, y por eso `FIELD_ONLY` es una
notación y no una causa. **Cuenta de causas nuevas: 1, exactamente la sellada.**

## La tesis, en una línea

> **Publicado no es comparable.** `PublishedSeries.is_comparable` es `False`
> siempre que falte el criterio de recuento, y `deliverable()` devuelve entonces
> `COUNTING_RULE` en vez de `DASHBOARD`.

Corrido sobre las siete series medidas: **`addressee_census() == {"REGULATOR": 6}`**
—las seis jurisdicciones vivas le responden **al regulador**, ninguna al
público, lo que **refuta mecánicamente la segunda mitad de `P3`**— y
**`comparable_census() == (0, 6)`**: **cero de seis series publicadas son
comparables.**

## El escalón final de la regresión

`Grant.is_scalar_describable()` responde la pregunta que el campo de la API no
puede. Devuelve `False` si hay carve-out por ruta **o** si el cuerpo contiene
`portions`, `parts of` o `contains`. 🥇 **El `pase 51` midió que un escalar no
expresa una DISYUNCIÓN; el `pase 52`, que tampoco una PARTICIÓN; éste mide que
tampoco expresa una PARTE DE FICHERO.** El descenso termina cuando la concesión
nombra bytes, y *«portions of»* ya está a un paso.

## `ABSENT_BODY_SHA12` — un control, ya no una anécdota

`raw.githubusercontent.com` sirve un cuerpo de **14 B** por una ausencia. Medido
**7 veces en 7 repos distintos** en este pase: siempre `d5558cd419c8`. El
invariante de `Read.__post_init__` **rechaza** una lectura que declare ese digesto
con otro tamaño, y `is_absence` **da precedencia al digesto sobre el código HTTP**,
porque GitHub sirve **200** desde páginas blandas.

## C9 — el control nuevo, y lo que midió

**C9: toda fila que emita un veredicto de licencia debe citar RUTA + bytes +
digesto.** Corrido sobre el corpus: **1.127 de 1.517 filas disparan (74,3 %)**.
Dentro de las secciones nuevas de este pase: **1 de 10**, y es una fila que
**declara en su propio texto** que los bytes no se leyeron
(`frictionless-py`) — o sea un **acierto del control**, no un defecto oculto.

🔧 **Y la primera versión de C9 era defectuosa de la misma forma que todo este
pase: su regex casaba `MIT` dentro de `MITAD`.** Tercera reproducción del mismo
mecanismo en un solo pase —censo de virginidad, numerador de `P8`, y ahora el
propio control— y la única de las tres cuyo coste fue pequeño: **inflaba el
denominador en 1 fila, no en dos órdenes de magnitud.** 📌 **La magnitud del
error de un acrónimo sin frontera de palabra depende del idioma del texto
medido, no del acrónimo: en prosa castellana `DEC` inflaba ×84; en una tabla de
licencias `MIT` infló ×1,0007.**
