# `p64-agent-attestation` — la puerta nº 37

Instrumento del `pase 64`. **Hereda C14–C22 por `import` desde `p63-cascade-commission`
(deuda 14: heredar, nunca reescribir)** y añade **C23**.

## C23 — TOKEN SIN REGISTRO

> Toda línea que escriba un **token de registro ambiguo** (`liveness`, `attestation`,
> `dormancy`) **en contexto de MEDIDA** debe **calificar el registro en la misma línea**
> — o declarar que el registro no se determinó.

**Por qué existe.** El censo de virginidad de este pase, corrido **antes de sellar el
sobre**, midió `liveness` = **41 líneas** en el árbol pre-nominación `3a0aa76`, y
**ninguna de las 41 es de identidad**: en esta KB `liveness` significa «el nombre resuelve
por `git ls-remote`» (deuda 7). En el plano de la puerta nº 37 significaría «prueba de vida
del agente ante la cámara». **Dos registros del mismo token, y el corpus no los
distinguía.**

Es la **tercera instancia** de la *colisión de registro* que esta KB ya tenía nombrada como
especie (`matriz`, `float`) y la **primera contra el vocabulario metodológico de la propia
casa**. Hubo una **cuarta** en el mismo pase y le tocó al **instrumento**: al sondear
`licen[cs]e` en el README de `FaceOnLive/IDV-Agent` para resolver su concesión, los
aciertos fueron **permisos de conducir** — los documentos que el artefacto lee. Y una
**quinta**: `badge` en este corpus es el distintivo de *shields.io*, mientras el
instrumento entero de North America **es una insignia de identificación con fotografía**.

C19 pide identificador de evidencia a una celda de MEDIDA. C20, evidencia intra-artefacto a
una de REGIÓN. C21, veredicto de ALCANCE a una de LICENCIA. C22, PROFUNDIDAD como número a
una de FORMA. **Ninguno pregunta en qué ACEPCIÓN está escrito el token que mide.**

## Por qué el control se engancha al REGISTRO y no al TOKEN

`P11` del sobre **selló la cifra antes de que el control existiera**: enganchado al token
desnudo, C23 dispararía **≈43** veces y las 43 serían falsos positivos, porque las 43 son el
registro metodológico legítimo de la casa. Enganchado al registro, el volumen cae a la cola.

**Medido al cierre: 8 disparos sobre el corpus histórico, 0 sobre el texto nuevo de este
pase.** 🔴 **`P11` predijo ≤ 5: REFUTADA por 3.** Y dejó al descubierto un defecto peor que
el error: **sellé «43» contando OCURRENCIAS (`grep -o`) y el control cuenta LÍNEAS (39)**.
⇒ **`64-L12`: una cifra sellada sin UNIDAD sellada no es falsable.**

## Lo que C23 no puede

- 🔴 No sabe en qué acepción está escrito el token: sabe si la línea **dice** en cuál.
- 🔴 No detecta un registro **mal** declarado: un `liveness(repo)` puesto sobre una prueba
  biométrica le parece conforme.
- 🔴 Es un control de **LÍNEA** sobre prosa **ajustada a 90 columnas**: un calificador que
  cae en la línea siguiente le parece ausente. **Seis de los disparos sobre el texto de
  este pase eran exactamente eso**, y se arreglaron moviendo el calificador, no relajando
  el control.

## Dos defectos del propio instrumento, medidos por la puerta y publicados

1. **La poda de identificadores borraba los calificadores.** Un token dentro de un
   identificador entrecomillado (`agent-dormancy-clock`, `p64-agent-attestation`) es un
   **nombre**, no una medida, y se poda antes de detectar. La primera versión podaba **la
   línea entera**, y con ello borraba calificadores que viven dentro de comillas invertidas
   (`` `git ls-remote` ``): **el recuento subió de 12 a 23**. La poda se aplica ahora
   **sólo a la detección**; el calificador se busca en la línea entera.
2. **El control se medía a sí mismo.** La puerta 7 leía `'C23: N'` con `grep` y casaba
   **dos** números, porque el corpus ahora **contiene** esa cadena. Se cuentan las líneas
   de disparo, que es el único recuento que no puede aparecer dentro del texto medido.

## `auditoria.sh` — la puerta de pre-commit, 10 puertas

Corre **después** de escribir la prosa y **antes** de confirmarla (`51-L5` de
`automotive`). En este pase **corrigió el texto del propio pase**: seis líneas de prosa,
el orden interno de la serie `T` (estaba **ascendente** donde este fichero la escribe
**descendente**) y los dos defectos del instrumento de arriba. También corrigió **tres
defectos de sí misma**: medía una fecha de la prosa en un fichero cuya serie no lleva
fecha, marcaba como dato las **etiquetas de fila** de tablas clave-valor (los 6 de 6 falsos
positivos que `automotive` ya había medido) y fijaba una constante donde el invariante es
un **descenso**.

Uso: `python3 -I agent_attestation.py [--autotest]` · `./auditoria.sh`
