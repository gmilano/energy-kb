# `p48-registry-lateness` — ¿deja el deber una MARCA DE TIEMPO?

Arnés del `pase 48` (puerta nº 21: **mantener actualizado el registro cuando la instalación
cambia o se da de baja**). **Offline, sin red, sin dependencias.**

```
python3 registry_lateness_test.py   # PASS=67 FAIL=0, exit 0
```

## Qué decide

Los pases 36-47 preguntaban *«¿existe código abierto para este deber?»*. Este pregunta otra cosa:

> **¿guarda el registro el PAR (fecha del hecho, fecha de su inscripción)?**

Sin el segundo elemento el cumplimiento **no es auditable**, aunque el hecho conste y aunque el
plazo esté publicado. Es la diferencia entre *saber que una planta se dio de baja* y *saber si se
inscribió a tiempo*.

**Medido en el MaStR (11 campos del plano, leídos del código de `open-MaStR`):**

| Transición | Fechas de HECHO | Fechas de INSCRIPCIÓN | ¿Auditable? |
|---|---|---|---|
| `betreiberwechsel` | 1 | **1** | 🟢 **sí** |
| `stilllegung_final` | 1 | 0 | 🔴 no |
| `stilllegung_temporal` | 2 | 0 | 🔴 no |
| `stilllegung_mixta` | 1 | 0 | 🔴 no |

Mismo registro, mismo plazo de **1 mes**, auditabilidad **opuesta**.

## Los tres ejes del plazo

La trampa de este plano es de **tiempo**, y tiene tres ejes independientes. El arnés los separa
porque mezclarlos produce veredictos falsos:

1. **Magnitud** — `20 calendar_day` (Ausgrid) vs `20 business_day` (AEMO/Essential): mismo numeral,
   magnitudes distintas. `comparable()` lo rechaza. Desde el 2-nov: **22-nov vs 30-nov**.
2. **Signo** — `30 calendar_day` *retrospectivo* (Luisiana) vs *prospectivo* (Maryland, RCMU):
   mismo numeral, misma unidad, **60 días de horquilla**.
3. **Hecho generador** — **11 plazos, 11 hechos distintos**: ni uno se repite. Un plazo sin su
   hecho no es una obligación, es un número.

## Por qué NO hay bytes de `open-MaStR` aquí

`OpenEnergyPlatform/open-MaStR` es **AGPL-3.0-or-later** (34.520 B / `sha256₁₂ 76a97c878c9c`,
leído por bytes). `vendorable()` devuelve `False` para AGPL/GPL/LGPL/SSPL/OSL/EUPL, y este
directorio **acata su propia función**: guarda **nombres de campo** (hechos del registro) y no
expresión del programa. Es la disciplina que esta KB vende, aplicada a sí misma.

## Ficheros

| Fichero | Qué es |
|---|---|
| `registry_lateness.py` | el módulo: pares hecho/inscripción, los tres ejes, contagio de licencia |
| `registry_lateness_test.py` | 67 aserciones, 10 secciones, con controles negativos |
| `fixtures/plane_fields.tsv` | los 11 campos del plano, con procedencia declarada |
| `fixtures/deadlines.tsv` | 11 plazos de 9 jurisdicciones, **todos marcados SECUNDARIA** |

## Lo que el arnés le hizo a su autor

La primera versión comprobaba el plazo de un mes **truncando** una diferencia de meses. Pasaba
`15-ene → 1-mar` como cumplido: 1 mes truncado ≤ 1. Un plazo en meses **se comprueba contra una
fecha de vencimiento construida**, no contra un conteo truncado. Lo cazó la aserción, no la
revisión. Publicado como `T348`.
