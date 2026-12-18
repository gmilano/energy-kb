---
industry: energy
region: Global
updated: 2026-12-18
---

# `p62-merchant-account` — instrumento del pase 62 (puerta nº 35)

**Plano:** el deber de **modelar al comercio redentor como contraparte con cuenta propia**.
**Sobre sellado:** `compose/predictions_pase62.md`, **6.012 B**, `sha256₁₂ cc77361c7c70`
— sellado antes de la primera `WebSearch` y **recomputado byte a byte al cierre**.

## Qué añade

`scan_p62.py` **hereda C14–C20 por `import`** desde `p61-double-charge` (deuda 14: se
hereda, no se reescribe) y añade **C21**:

> **Toda fila que publique un VEREDICTO DE LICENCIA sobre un artefacto debe publicar
> también, en la misma fila, un VEREDICTO DE ALCANCE — o declarar explícitamente que no
> se leyó reserva alguna.**

Es la **nominación nº 3 del `pase 61`** convertida en medida. Nació de una derrota: `P7`
cayó porque el método heredado —partir el fichero de licencia por el primer filete y leer
la mitad del alcance— **no puede encontrar una restricción que no está dentro del
fichero**. *«Educational material only»* vivía en el README.

C19 pide evidencia a una celda de MEDIDA; C20, a una celda de REGIÓN. **Ninguno mira la
celda de LICENCIA, que es justo la que decide si Globant puede embarcar el artefacto.**

**Ámbito, declarado antes del código:** detección por **celda**, declaración por **fila**.
**Una reserva declarada y una ausencia declarada son ambas conformes**: C21 castiga el
SILENCIO, no el resultado.

**Lo que C21 no puede hacer:** saber si existe una reserva que nadie buscó. Hace algo más
débil y comprobable: exige que la fila **diga si se miró**.

## Resultados de este pase

- `--autotest`: **17 controles, 7 FIRE / 10 SILENT, 0 fallos**.
- Barrido inicial: **2.478** disparos. Apportionados, **79 (3,2 %) eran del PROPIO
  INSTRUMENTO** — filas que sí declaran alcance con vocabulario que esta casa ya usaba y
  el regex no recogía (`MIT + recorte REGULATORIO`, `MIT TRUNCADA`, `PROPIETARIA`,
  `copyleft`). **Instrumento corregido antes del corpus: 2.478 → 2.399.**
- Los **2.399** restantes **no son defectos**: son **desajuste de notación**. El corpus
  histórico promete *procedencia* (`licencia | bytes | digest`, deuda 4); C21 pide
  *alcance*, que nunca prometió.
- **C21 sobre las secciones nuevas de este pase: 0.**

## El caso que lo justifica

[`openfiliate/openfiliate`](https://github.com/openfiliate/openfiliate) publica un
`LICENSE` de 4.286 B que es **Elastic License 2.0 salvo `sdks/` y `cli/openfiliate/`,
que son MIT**. Una celda que dijera sólo «Elastic 2.0» o sólo «MIT» sería **falsa en los
dos sentidos**: la licencia es **función del camino**.
