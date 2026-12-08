---
industry: energy
region: Global
updated: 2026-12-08
---

# `p42-threshold-and-rider` — dos instrumentos del pase 42

Ejecutable, stdlib, sin dependencias. **`python3 -I threshold_and_rider.py`** → **31 invariantes,
exit 0**. Cada número que imprime se vuelve a afirmar como invariante: si un dato se edita sin
medirlo, el programa falla.

## A) Normalizador de umbrales (§196)

Seis jurisdicciones escriben **el mismo umbral** del deber de gestión energética en **cinco unidades
físicas distintas**, y dos usan un eje que no es energía. El normalizador convierte todo a TJ/año y
contesta *«¿esta instalación está obligada, y dónde?»*.

Factores usados — **definiciones de dominio público, no estimaciones**:
`1 tce = 29,3076 GJ` · `1 toe = 41,868 GJ` · `1 Tcal = 4,1868 TJ` · `1 GWh = 3,6 TJ`.

**Resultado medido: dispersión de 125,6×** entre el umbral más inclusivo (UE, 10 TJ) y el más laxo
(India siderurgia, 1.256 TJ). Y la frase que vende el plano, afirmada como invariante:

> una planta de **250 TJ/año** está obligada en la **UE** (en los dos niveles), en **México** y en
> **Chile**; **no** es «unidad clave» en **China**, **no** es *Designated Consumer* en la siderurgia
> **india**, y **no** tiene obligación alguna en **North America**.

⚠️ **La fila de India NO es cotizable** y el programa lo imprime: las guías comerciales se
contradicen (20.000 contra 30.000 toe). ⚠️ **Reino Unido (ESOS) cualifica por plantilla/facturación**
— el programa lo marca `NOT-APPLICABLE (non-energy axis)` en vez de inventar una conversión.

## B) Detector de jinetes de licencia (§194)

La flota lleva cinco pases anclando constantes de licencia en bytes. Hasta este pase cada medición
sólo servía para **confirmar la constante**. Esto la convierte en **detector**: colapsar blancos
(§187, pase 41), comparar con la constante de la familia y **reportar el residuo**.

Los dos casos reales, medidos el **2026-12-08** desde `raw.githubusercontent.com`:

| Repo | ★/forks | API | Bytes | Veredicto del detector |
|---|---|---|---|---|
| `MyEMS/myems` | 776 / 282 | `NOASSERTION` ✅ | 1.158 crudos; núcleo → **1.020 B `fe2a9817987f`** | **CANONICAL + APPENDED RIDER**, residuo de **96 B** que **prohíbe quitar el logo** |
| `ThomasMoreAI/legal-skills-open` | 156 / 21 | `Apache-2.0` 🔴 | **11.314** contra **11.357** canónicos | **TEXT DELETED**: −43 B en la **cláusula 6**, faltan `reasonable and customary use in` |

⇒ **el campo `license` falla en las DOS direcciones, y el fallo peligroso es el silencioso:** una
cláusula **añadida** cambia el SPDX a `NOASSERTION` y al menos grita; una **resta dentro** de una
cláusula **conserva** el SPDX y todo escáner la reporta limpia.

⚠️⚠️ **El detector señala, no dictamina.** No sé si el borrado de los 43 B es deliberado, un borrador
antiguo o un accidente de copiado, y **no evalué su efecto jurídico**. Lo medido es que **el fichero
no es la canónica y la API dice que sí**. La lectura legal es trabajo de abogado.

## Constantes que usa

Están en `constants.tsv`, con el pase y el dueño desde el que se midió cada una. **MPL-2.0 queda
cerrada en este pase** (nominación 5 del pase 42): reproducida desde un **tercer** dueño, en una
**segunda** industria, con una **tercera** longitud cruda. **`CC-BY-4.0` sigue sin pagar.**

## Reproducir las mediciones crudas

`curl -sI` **no está muerto** (corrección de nueve pases): coincide con `curl -s -o` en 5 de 6 hosts.
El 403 es de **`github.com`**, no del método. El canal de ficheros es **`raw.githubusercontent.com`**:

```sh
curl -s -o LICENSE.bin -w '%{http_code}' \
  https://raw.githubusercontent.com/MyEMS/myems/master/LICENSE
```

⚠️ **Haz `rm -f LICENSE.bin` ANTES de cada descarga.** En un `000` curl **no crea el fichero**, y
entonces se mide **el cuerpo de la URL anterior** atribuido a esta. Reproduje ese falso positivo en
mi primer intento (736 B del 403 de `github.com` atribuidos a `www.iea.org`).
