# `p59-bearer-voucher` — gate del pase 59 (puerta nº 32)

**Plano:** la reconciliación del **vale al portador** (*Warm Home Discount*, 150 £,
canjeable en Correos o PayPoint).

## Qué hace

`scan_p59.py` **hereda C14, C15, C16 (vía `p57`) y C17 (`p58`) sin reescribirlos**
(deuda 14) y añade **C18**.

### C18 — veredicto de ausencia de licencia que no declara LA RAMA sondeada

**Ámbito, declarado antes del código** (nominación 2 del `pase 58`):

- **Detección: CELDA.** El veredicto vive en una celda de tabla.
- **Declaración: FILA.** La rama se declara una vez, normalmente en columna propia.
- **Exenciones:** celdas que *narran* (guillemets, heredado de C16/C17), filas que
  *cuentan* (`22 de 25`, `33,3 %` — ámbito de FILA) y bloques cercados (ámbito de
  **FICHERO**, aplicado en el barrido).

Mide **NOTACIÓN, no verdad**, como C8 en `automotive` y C17 en el `pase 58`: el
corpus histórico nunca prometió llevar esta declaración. **Resultado INFO** y
**apportion en voz alta** (deuda 9).

## Uso

```sh
python3 -I scan_p59.py --autotest   # 14 controles, 0 fallos
python3 -I scan_p59.py              # barrido; imprime PRIMERO los ficheros leídos
```

## Resultados del pase 59

| Medida | Valor |
|---|---|
| Ficheros leídos | **8 de 8** (impreso siempre y primero, nominación 1) |
| Disparos tras tres correcciones del instrumento | **520 → 197 → 194** |
| Apportion: del propio instrumento | **326 de 520 = 62,7 %** |
| Dentro de las secciones nuevas del `pase 59` | **0 de 194** |
| Del corpus histórico | **194 = 100 %** de los restantes |
| `--autotest` | **14 controles, 0 fallos** |

🥇 **La lección: declarar el ámbito no basta, hay que hacerlo cumplir.** Se declaró
antes de escribir una línea y aun así hubo tres correcciones, cada una en una escala
de ámbito distinta (prosa, fila, fichero).
