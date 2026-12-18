# `p57-credit-refund` — el gate del pase 57 (puerta nº 30)

**Plano:** el deber de **devolver el saldo no consumido** al cliente de prepago que
se marcha.

## Qué hace

`scan_p57.py` **hereda sin reescribir** (deuda 14) los dos checks del
`pase 56` y añade uno:

| check | origen | qué dispara |
|---|---|---|
| `C14` | **heredado** del `pase 56`, textual | una línea que AFIRMA una ausencia sin traer en la misma línea lista de rutas ni de idiomas |
| `C15` | **heredado** del `pase 56`, textual | una cantidad de crédito/importe/tope que no nombra a su AUTOR |
| `C16` | **nuevo en el pase 57** | un veredicto de ausencia *«en N rutas sobre la rama R»* con **R VACÍA** |

## Por qué existe `C16`

Medido en este mismo pase: `laporte-0/EV_Charging_RAG_Assistant` responde
`git ls-remote` con **rc=0 y CERO refs** — un repositorio **vivo y vacío**. La
sonda de 8 rutas construyó entonces ocho URL con la rama vacía y emitió un
`NO_GRANT` **que no vale**. 🥇 **`rc=0` significa ALCANZABLE, no «tiene
contenido».** La fila se retiró en vez de publicarse.

## La corrección que el propio check obligó a hacer

`C16` disparó **dos veces y las dos dentro del texto del pase**, sobre la prosa que
**narra** el fallo entre guillemets, y **cero** veces sobre un veredicto que lo
cometiera. 📌 **No distinguía una CITA de una AFIRMACIÓN.** Se corrigió el
instrumento antes que el corpus (deuda 9): ignora las líneas con guillemets, y sus
dos controles negativos nuevos **son literalmente las dos líneas que mordió**.

## Uso

```sh
python3 -I scan_p57.py --autotest   # 9 controles: 4 FIRE, 5 SILENCIO, 0 fallos
python3 -I scan_p57.py              # barrido sobre los 8 ficheros de contenido
```

**El barrido se niega a informar si el control positivo no dispara** (nominación 4
del `pase 56`: *todo cero se publica con un disparo demostrado del mismo
instrumento*). Un cero por error de ruta es indistinguible de un corpus limpio.

## Estado al cierre del pase 57

`C14` **458** · `C15` **19** · `C16` **0** · `total_defectos = 477`.
Apartamiento declarado: **196 de 479 = 40,9 %** del instrumento; **8 de 479 = 1,7 %**
dentro de las secciones nuevas, **apartados 8 de 8**.
