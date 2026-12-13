# `p49-rectification-trail` — la puerta nº 22, ejecutable

**Plano:** el deber de **CONSERVAR el histórico registral** y la facultad de
**RECTIFICAR un asiento erróneo**. Nominado por el `pase 48` (nominación nº 4)
como consecuencia directa de `T344`: *si el registro nunca borra, alguien tiene
que poder rectificar.*

```
python3 -I rectification_trail_test.py     # PASS=40 FAIL=0, exit 0
```

Offline. Sin red. Sin dependencias. ⚠️ **`python3 -I` quita del `sys.path` el
directorio del propio script**, así que el arnés de dos ficheros necesita el
`sys.path.insert` que ya usaban `p47` y `p48`. No es una licencia para pasar a
un solo fichero: es la razón por la que esos dos pases lo escribieron así.

## Lo que modela, y por qué no es una tabla de plazos más

El `pase 48` encontró dentro del Marktstammdatenregister «fechas de HECHO» (4)
frente a «fechas de INSCRIPCIÓN» (0 para la baja, 1 para el cambio de operador)
y lo trató como una rareza de ese registro. **No lo es: son los dos ejes
canónicos `valid time` / `transaction time`**, y la puerta nº 22 es exactamente
su separación:

| eje | pregunta | sin él |
|---|---|---|
| `valid time` | ¿cuándo fue cierto el hecho? | no se puede corregir el pasado |
| `transaction time` | ¿cuándo lo supo el registro? | **se puede corregir, pero NO auditar** |

Un registro con sólo `valid time` **se deja rectificar sobrescribiendo**, y la
corrección no deja rastro de cuándo se introdujo. Ésa es la puerta entera.

## El defecto que cazó el arnés a su propio autor

`rectify()` cerraba el intervalo de transacción de **toda** fila cuyo intervalo
de validez *solapara* la corrección, y asertaba sólo la ventana corregida.
Con una corrección **parcial** (corregir junio de un asiento que cubre el año)
eso **destruye en silencio** enero-junio y julio-diciembre: `as_of()` devolvía
`None` para un periodo que nadie corrigió nunca.

⇒ 📌 **Una corrección retroactiva parcial tiene que PARTIR la fila superada y
volver a asertar el remanente no corregido.** Dos aserciones en rojo lo
dijeron; ninguna revisión lo habría visto, porque el código «funcionaba» en el
caso total, que es el único que se prueba a mano.
🔴 **Y el modo de fallo es el peor posible: no lanza, devuelve `None`.** Un
`None` se lee aguas abajo como «no hay dato», no como «te borré el dato».

**Convención de intervalos: semiabiertos `[inicio, fin)`.** Comparar en cerrado
reporta un falso solape de exactamente un día **en cada adyacencia**, y una
adyacencia es lo normal en una serie registral. Las dos mutaciones están
comprobadas: revertir la partición pone 2 aserciones en rojo; pasar a cerrado
pone otras 2. **Una mutación que no aterriza es indistinguible de un test que
no mira.**

## Las cinco clases de deber, y por qué la clase decide la propuesta

`duty_class()` no devuelve «existe / no existe». Devuelve el **disparador**,
porque es lo que decide si se puede firmar un SLA:

| clase | jurisdicción medida | ¿SLA con plazo? | ¿conserva histórico? |
|---|---|---|---|
| `STANDING` | BR, US, AU | 🟢 sí | 🟢 sí |
| `ORDER_ACTIVATED` | DE (§ 10 MaStRV) | 🔴 no: duerme hasta la orden | 🟢 sí |
| `REREGISTRATION` | NL (CertiQ) | 🔴 no | 🔴 **no: rompe la continuidad** |
| `CONTRACTUAL` | — (sin registro) | 🔴 no | ⚪ n/d |
| `UNKNOWN` | registro sin plazo hallado | 🔴 no | ⚪ n/d |

`duty_class()` **lanza** ante dos combinaciones contradictorias en vez de
elegir una: un deber no puede activarse por orden *y* llevar plazo propio, ni
activarse por orden *y* prohibir la corrección. **Preferible un `raise` a un
dato plausible.**

## Los ejes del plazo: `T347` necesita un cuarto

`fixtures/jurisdictions.tsv` — 7 filas, **7 hechos generadores distintos de 7**
(el `pase 48` midió 11 de 11; se reproduce la ley). **Y aparecen dos unidades
que los tres ejes del `pase 48` no pueden expresar:**

- `day_of_month` (BR: *«hasta el día 10 del mes siguiente»*) — **absoluta, no
  relativa**: no hay «N unidades después del hecho».
- `as_soon_as_practical` (US) — **un deber SIN NUMERAL**. No es un plazo largo:
  es la ausencia de plazo con la obligación intacta.

⇒ 📌 **Cuarto eje: `RELATIVO | ABSOLUTO | SIN NUMERAL`.** Un parser que asume
`(número, unidad, dirección, hecho)` mete `0` en el numeral de EE. UU. y
produce «plazo inmediato», que es lo contrario de lo que dice la norma.

## El dimensionamiento, que es la parte vendible

`addressable_errors()` convierte una tasa de acierto publicada en un volumen de
remediación. **AEMO publicó la de su propio registro: números de serie
correctos en el 75-85 % de las instalaciones** ⇒ **150-250 registros malos por
cada 1.000**. Exige fracciones y **lanza si le pasan porcentajes**, porque un
`75` por un `0,75` multiplica la banda por cien y el resultado sigue pareciendo
una cifra.

`ratio()` devuelve una **cadena** con denominador cero. `inf` ya se ha leído dos
veces en esta flota como si fuera una medición.
