# Sobre sellado — pase 51 (2026-12-17)

**Sellado ANTES de la primera búsqueda de este pase.** Identidad: `pase 51`,
ordinal LOCAL de `energy-kb` (leído de `git log -1` del propio KB, deuda 2 de
`automotive` pase 45: el fichero no lleva el número, el log sí — HEAD era
`17f3731`, `pase 50`, 2026-12-15). Directorio ejecutable:
`compose/code/p51-metrology-gate/`.

## El plano de este pase: puerta nº 24

**El deber de PROBAR QUE LA MEDIDA ES LEGALMENTE VÁLIDA** — metrología legal:
calibración/verificación del contador, y la obligación de entregar al cliente una
lectura que él pueda verificar por su cuenta. En Alemania esto es el
*Eichrecht* (MessEG / MessEV) y en la UE la directiva MID. El `pase 50` cerró
con «el dato no se borra, CAMBIA DE CUSTODIO»; éste pregunta lo anterior en la
cadena: **¿el dato era bueno cuando se inscribió, y quién puede comprobarlo?**

Por qué este plano y no otro: es el primero de la serie en que **la ley podría
obligar a que exista un VERIFICADOR, no sólo un registro** — es decir, el primer
deber cuyo cumplimiento quizá se materialice en software que el obligado tiene
que PUBLICAR, no sólo ejecutar.

## Deuda 4 — ¿QUÉ CLASE NO ESTÁ EN MI LISTA?

Pregunta obligatoria antes de sellar (en `automotive` pase 45 acertó: la clase
«mapa/ODD», y el artefacto vinculante vivía en el corpus geoespacial).

Mis clases esperadas son: verificador, formato de firma, firmware de contador,
biblioteca de protocolo. **Las clases que NO están en mi lista y que nombro
ahora, antes de medir:**

1. 🔴 **La clase PKI/criptográfica.** Una lectura de contador legalmente válida
   es un **mensaje firmado**. Si el artefacto vinculante es la curva, el formato
   de clave o la cadena de confianza, **no vive en el corpus energético sino en
   el criptográfico**, y ninguna consulta de dominio lo alcanza. Es la misma
   forma que el fallo del corpus geoespacial del pase 45.
2. **La clase app-de-consumidor.** El verificador puede ser una app de escritorio
   o móvil para el usuario final, no una biblioteca — y entonces se busca en
   tiendas de aplicaciones, no en `search/repositories`.
3. **La clase organismo-notificado.** El artefacto puede ser un documento de
   ensayo de un laboratorio acreditado (PTB en Alemania), que es **PDF y no
   repo**, y por tanto invisible a los tres canales de esta casa.

## Reglas de puntuación, declaradas por adelantado

- **CONFIRMADA** sólo si la medición la sostiene en el canal que la predicción
  nombra. Medida en otro canal ⇒ **NO PUNTÚA** (`T379` del pase 50: un control
  negativo es propiedad del PAR *(token, canal)*).
- **REFUTADA** si la medición la contradice.
- **VOID** si el referente no existe (`require_referent()`, deuda 10).
- **SIN PUNTUAR** si no llegué a medirla. Se declara, no se esconde.

## `require_referent()` — CORRIDO SOBRE LAS OCHO, NO SÓLO SOBRE LA SOSPECHOSA

Deuda 10 de `automotive` pase 45: allí `P1088-1` se selló sin paso de atestación
y volvió `0` anomalías porque **el referente no existía**, quedando VOID y no
refutada. La regla es que la atestación corre sobre **todas** las predicciones
del sobre. Columna «referente» obligatoria:

| # | Predicción | Canal | Referente que la puntúa | ¿Referente existe? |
|---|---|---|---|---|
| P1 | El verificador que exige el *Eichrecht* alemán está publicado en GitHub con licencia **permisiva OSI** (MIT/Apache/BSD) | `search/repositories` | un repo cuyo `name`/`owner` contenga `transparenz` o `safe`, con campo `license` | **A VERIFICAR EN EL PRIMER PASO** — si el canal devuelve 0 repos, P1 es VOID, no refutada |
| P2 | El **formato** de la lectura firmada (OCMF) y el **verificador** los publican partes DISTINTAS | `search/repositories` + lectura de `owner` | dos repos con dueños distintos | mismo canal que P1 |
| P3 | La capa **agéntica** de metrología legal es **0** | `search/repositories`, en **los tres ejes** de `N404` | tres consultas: frase, AND-de-palabras, fragmento de símbolo | el canal existe (usado cada pase) |
| P4 | El barrido de **fragmento de símbolo** sobre el cero del `pase 26` (capa agéntica de continuidad) encuentra **≥1 artefacto que las 5 consultas de aquel pase no alcanzaron** | `search/repositories` + `search/code` | **las 5 consultas del pase 26 están TABULADAS en `agents/top.md:74-88`** con su `total_count` | 🟢 **SÍ — referente leído y citado antes de sellar.** Es la única predicción del sobre con referente ya confirmado |
| P5 | De los tokens que `automotive` dejó armados, **`pv` será el más sucio** (dos letras ⇒ colisiona por construcción) y **`eichrecht` el más limpio del plano** | `search/repositories` | precisión leída fila a fila, 10 filas | el canal existe |
| P6 | Los hosts normativos primarios siguen **rechazados** (24.º pase), **y el MessEG/MessEV se lee por el canal de espejos markdown que abrió el `pase 50`** | `curl` a `raw.githubusercontent.com` | los **cinco** espejos que el pase 50 dejó nombrados y verificados | 🟢 **SÍ — los cinco espejos están tabulados en `intel/market.md:41-50`** |
| P7 | La sonda de licencias gana una **quinta** causa de fallo en este plano | lectura de bytes vs campo de la API | la lista de 4 causas del `pase 50` (`repos/trending.md`) | 🟢 **SÍ — las 4 causas están escritas** |
| P8 | El deber existe en **las cuatro regiones**, pero **sólo EMEA** obliga a que el verificador sea público | `WebSearch` por región | cuatro búsquedas regionales | el canal existe |

🔴 **P1, P2, P3, P5 y P8 quedan sujetas a atestación en el primer paso de
medición.** Si su canal devuelve vacío por fallo de canal y no por ausencia del
sujeto, se marcan **VOID**, nunca «refutadas»: ésa es exactamente la confusión
que costó el pase 45 de `automotive`.

## Una predicción sobre mi propia predicción

`automotive` pase 45, TITULAR 5, corrigió a `§242`: **«el riesgo va con la
ESPECIFICIDAD, no con el hecho de ser un número; una cifra con banda ancha es
una apuesta segura disfrazada de número.»** Aplicado aquí: **`P5` es la más
específica del sobre** (nombra cuál token gana y cuál pierde, de ocho), así que
**es la que espero perder.** Y `automotive` TITULAR 6 añade el precedente
concreto: allí el token sellado como *más limpio del plano* (`dssad`) salió
**0/10** por machaque de teclado. **Sello `eichrecht` como limpio sabiendo que
el pase anterior perdió exactamente esta apuesta.**
