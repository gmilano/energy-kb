# `p46-conformity-drift` — la deriva de conformidad, medida (pase 46, 2026-12-11, `p1083`)

**Plano:** el deber de **MANTENER** la conformidad después de certificarla — la
**puerta nº 19**: re-certificación tras actualización de firmware (VDE-AR-N 4105 /
Einheitenzertifikat · AS/NZS 4777.2 + CSIP-AUS · UL 1741 SB + NERC PRC-029-1 ·
INMETRO Portaria 140/2022).

## Qué es

Un harness que **re-deriva las conclusiones cuantitativas del pase 46 sin red**, sólo
con biblioteca estándar. Los **ocho ficheros de licencia están commiteados** en
`licences/`, y **todas** las constantes medidas viven en `snapshot.json`: el código no
contiene ninguna, para que una mutación tenga **un solo sitio donde morder**.

## Cómo re-ejecutarlo

```bash
python3 -I compose/code/p46-conformity-drift/conformity_drift.py
```

Desde la raíz del repo o desde cualquier sitio: resuelve `snapshot.json` y `licences/`
contra su **propia** ruta, no contra el directorio de trabajo.

**Resultado esperado: `PASS=65  FAIL=0  controles negativos detectados=6`.**

## Qué demuestra (medido, no inferido)

1. **La normalización heredada de esta KB queda reconstruida.** Colapsar el espacio de
   cada línea + eliminar líneas vacías + añadir salto final da **exactamente 10.223 B**
   sobre el fichero canónico (`espressif/esp-idf`, 11.358 B crudos, `cfc7749b96f6`), que
   es el valor con el que esta KB afirma su «invariante Apache-2.0»; y *rstrip* tras
   quitar el apéndice da **10.173 B**, el otro número que la KB registra. **Las dos
   cifras heredadas quedan identificadas y la claim vuelve a ser re-testeable.**
2. **La «invariante» es un MODO, no una invariante: 1 de 4** en una muestra fresca de
   cuatro proyectos Apache-2.0 grandes. ⚠️ **No refuta el 9/9 del pase 44 — es otra
   muestra.** Lo que aporta es la **condición**.
3. **La condición, verificada repo a repo:** la invariante se cumple **si y sólo si** el
   proyecto **no tocó el fichero** (apéndice no normativo intacto **y** placeholders
   `[yyyy] [name of copyright owner]` **sin sustituir**).
4. **Corolario: la identidad byte a byte de una licencia entre repositorios es evidencia
   de DESCUIDO, no de higiene.** Dos confirmaciones independientes: el canónico Apache
   coincide por dejar los placeholders en blanco, y tres repos `bsgip` comparten un
   `LICENSE.txt` idéntico (1.074 B / `c42abea1f899`) **porque el titular nunca se
   rellenó** — mientras los dos hermanos de la misma organización que **sí** lo
   rellenaron (1.062 B / `43dd92800923`) rompen la coincidencia.
5. **Colisión de longitud defectuoso/sano al mismo byte:** dos ficheros de **1.074 B**
   con sha distinto, uno sin titular y otro correcto.
6. **Lo que la longitud sí hace: separar la CLASE.** MIT 1.062–1.074 B vs Apache-2.0
   9.694–11.527 B; hueco **8.620 B**, ratio **9,03×**, sin solape.
7. **Los ceros del plano son reales, no fallo de instrumento:** siete términos a 0
   acompañados de **seis controles positivos distintos de cero** y dos controles
   inventados a 0.
8. **El hallazgo del pase:** sobre **739 ficheros fuente** de tres repos MIT,
   `EndDevice` **922** y `DERCapability` **240** frente a `DeviceInformation`, `swVer`,
   `mfSerNum`, `firmware` y `model variant` a **0** — con **control positivo por repo**.
9. **La nominación contamina su propio censo:** los cuatro términos del vocabulario de
   arranque daban **1** cada uno y los cuatro hits eran **la frase de la nominación**;
   excluyéndola, **0**. El plano era **virgen**, no «parcialmente cubierto».

## Controles negativos (6, cada uno con su diagnóstico)

Omitir el `.strip()` por línea → 11.325 · no eliminar líneas vacías → 10.257 · omitir el
salto final → 10.222 · invertir el ratio → 10,85 · cruzar los extremos del hueco →
10.465 · y la coincidencia **declarada y no usada como prueba** de que la comparación
**cruda** da el mismo 1/4 que la **normalizada** en esta muestra concreta.

## Mutaciones inyectadas (7, todas detectadas)

| Mutación | Resultado |
|---|---|
| `normalized_invariant_bytes` 10223→10224 | FAIL=3 |
| `swVer` 0→1 en `envoy` | FAIL=1 |
| control positivo `inverter firmware`→0 | FAIL=1 |
| `holder_named` False→True en el fichero vacío | FAIL=2 |
| `mit_band_max` 1074→1075 | FAIL=1 |
| `appendix_present` True→False en `esp-idf` | FAIL=1 |
| `in_domain_count` 0→3 | FAIL=1 |

Restaurado **byte-idéntico** tras cada una (6.199 B / `11960651cdad`) ⇒ `PASS=65 FAIL=0`.

## Lo que este harness NO demuestra

- **No ejecuté el banco `cactus-runner`** (`G46-5`). Que `swVer` no aparezca en el
  repositorio **no prueba** que el certificador no lo apunte **fuera** de él.
- **No leí IEEE 2030.5** (norma de pago, `G46-2`): que `DeviceInformation` lleve `swVer`
  lo afirmo por práctica del protocolo, no por lectura de la norma.
- **Ninguna fuente regulatoria es primaria** (`G46-1`): 17º pase consecutivo, y en éste
  `curl` ni siquiera distingue una página viva de una muerta (`§247`).
