# `p60-reissue-duty` — gate del pase 60 (puerta nº 33, el DEBER DE REEMITIR)

Hereda **C14, C15, C16, C17** (vía `p58-fund-provenance`) y **C18** (`p59-bearer-voucher`)
**sin reescribir una línea** (deuda 14) y añade **C19**.

## C19 — identificador de evidencia por celda de medida

Pedido por la **nominación nº 1 del `pase 59`**, que además lo pidió **como FALLO y no
como INFO**.

**Qué falló y por qué ningún control de formato lo vio.** El fallo nº1 del `pase 59` fue
escribir «sin fichero (5 sondas)» en dos filas **que no se sondearon**. La celda estaba
perfectamente formada: veredicto, recuento de sondas y rama. `C18` no dispara sobre ella.
**Lo que falla no es la forma: es que la evidencia que la celda invoca no existe.**

**Ámbito, declarado antes del código:**

- **Detección: CELDA.** La medida vive en una celda.
- **Declaración: FILA.** El identificador se declara una vez por fila, casi siempre en
  columna propia (digest, refs, serie de ruido). Exigirlo en la *misma* celda dispararía
  sobre toda tabla bien formada — el error que C17 y C18 ya documentaron dos veces.

**Lo que C19 puede y lo que no.** 🔴 **No** puede verificar que la orden se ejecutó: eso
exige cotejar contra un log de órdenes, y la nominación lo dijo. Lo que hace es más débil
y comprobable: exige que la fila **porte** un identificador de evidencia, de modo que la
afirmación sea **falsable por un tercero**. Una celda sin él no es necesariamente falsa:
es **infalsificable**, que es la propiedad que había que eliminar.

## El veredicto se parte en dos, y eso es el hallazgo

La nominación pidió FALLO. Sobre el corpus histórico C19 dispara **893** veces, en filas
escritas cuando esta casa **no prometía** llevar identificador de evidencia. Declararlas
FALLO no mide el corpus: **mide la antigüedad de la promesa.** Es el desajuste de ámbito
que `automotive` nombró con su C8, ahora en el eje del **tiempo**. Resolución, declarada
en el código y no en la prosa:

| ámbito | veredicto | medido en el `pase 60` |
|---|---|---|
| Secciones **nuevas** de este pase | **FALLO** | 🟢 **0 disparos** |
| Corpus **histórico** | **INFO** | 893 disparos |

## Apportionment en voz alta (deuda 9)

Primer barrido: **944** disparos. Tras corregir el instrumento: **893**. **51 (5,4 %) eran
del propio instrumento**, en tres clases cazadas *aportionando* y no supuestas:

| clase | ejemplo | por qué no es una medida |
|---|---|---|
| **(d) RANGO** | `\| Tracción \| 44–238 ★ \|` | compara dos poblaciones; no hay orden que lo produjera |
| **(e) PREDICCIÓN** | `\| P3 \| ≥1 repo con ≥50 ★ \|` | fija un objetivo; pedirle evidencia a un sobre sellado invierte el tiempo |
| **(f) FILA DE CANAL** | `\| "agent" "utility" \| 1.442 \| …` | **la consulta ES el identificador de evidencia** |

📌 **`P8` sellada en «<50 % del instrumento»: ACCURATE con 5,4 %.** Tercer pase
consecutivo en que la apportionment no es del 100 %, por la misma razón: **C19 pide algo
que el corpus nunca prometió llevar**, mientras que los controles del 100 % pedían algo
que el corpus ya llevaba en otra notación.

## Uso

```sh
python3 -I scan_p60.py --autotest   # 20 controles, 0 fallos, 5 DISPARAN / 15 SILENCIAN
python3 -I scan_p60.py              # barrido: imprime SIEMPRE y PRIMERO los ficheros leidos
```

**C19 cazó un defecto real en la tabla del propio `pase 60`**: una cita cruzada a
`farzadnadiri/DriverStateNet` (`automotive` p1091) llevaba bytes y no llevaba digest. 🥇
**Se corrigió MIDIENDO —1.402 B, `cd2ae37d4180`, rama `main`— y no bajando el control**, y
de paso produjo la primera verificación cruzada entre dos KB de la flota: la cita
sobrevive byte a byte.
