# `p56-self-disconnection` — la puerta nº 29, ejecutable

**Plano:** el deber hacia el cliente de prepago que se queda sin saldo
(`pase 56`, 2026-12-18). Hereda `p55-reconnection-duty` por `import`, **sin
reescribirlo** (deuda 14).

```
python3 self_disconnection.py --autotest   # 22 controles, 0 fallos
python3 scan_p56.py                        # barrido C14+C15 sobre los 8 ficheros
```

## Qué añade, y por qué se lo ganó

### C14 — una ausencia declara su lista de rutas **Y SU LISTA DE IDIOMAS**

El `pase 55` demostró que una sonda de ausencia mide su propia **lista de rutas**
(le faltaba `LICENCE`). Este pase mide la otra mitad: la nominación que definió
este plano censó **cinco tokens, los cinco en inglés**, y declaró virgen un plano
del que esta KB ya tenía **108 ocurrencias en castellano** (`prepago` 25,
`saldo` 24, `recarga` 59).

`CORPUS_LANGUAGES = ("es", "en", "pt", "de")`. Una `LanguageAwareAbsence` con
tokens y sin `probe_languages`, o con un subconjunto de los idiomas del corpus,
es un **defecto**. Una ausencia de *fichero* (una licencia no se traduce) sólo
necesita `probe_paths` y un idioma.

### C15 — toda cantidad lleva **unidad** y **autor**, y `resolve()` falla antes que estimar

La cantidad que satisface el deber está escrita en cuatro unidades distintas:

| Jurisdicción | Unidad | Autor | Norma |
|---|---|---|---|
| `US-TX` | **moneda con tope** (10 USD) | `REGULATOR` | 16 TAC § 25.498 |
| `AU` | **fórmula** (≈3 días de consumo medio) | `REGULATOR` | NERR Parte 8 |
| `BR` | **energía** (20 kWh) | `REGULATOR` | REN ANEEL 610/2014 |
| `GB` | 🔴 **ninguna** | `OBLIGOR` | SLC 27A (Ofgem no fijó importes) |

`resolve_credit()` **lanza `UnattributedQuantity`** —no devuelve `None` ni
estima— cuando el autor es el obligado, cuando la unidad es una fórmula y cuando
hay un importe monetario sin tarifa. Y **cuantiza a décimas de kWh truncando**,
porque el token STS empaqueta el importe en 16 bits en pasos de 0,1 kWh
(medido en `nxtgrid/nxt-sts`): `_quantise_sts(0,04) == 0,0`, es decir, **el token
no entrega nada**, y eso hay que verlo antes de prometerlo.

## El control positivo, y por qué existe

`scan_p56.py` informó **`total_defectos = 0`** sobre 4,1 MB de corpus porque la
raíz apuntaba un nivel por encima (`parents[2]` en vez de `parents[3]`).
🥇 **Un cero por error de ruta es indistinguible de un corpus limpio.** Desde
este pase el barrido **aborta con código 2** si dos líneas fijas —una que C14
debe marcar y otra que C15 debe marcar— no disparan.

## Lo que este módulo NO añade

**Ninguna causa de licencia nueva** (`P4`, tercer pase consecutivo con cuenta = 0
exacta). Las 17 licencias leídas por bytes resolvieron todas a las 8 causas ya
escritas. El `NOASSERTION` de `ewertzc/MeterPulse` —Apache-2.0 íntegra con el
apéndice **rellenado como el propio texto manda**— es un **modo de fallo del
detector de GitHub**, no un mecanismo de concesión; desde este pase las dos cosas
se cuentan en columnas distintas.
