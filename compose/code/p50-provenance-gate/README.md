# `p50-provenance-gate` — la puerta nº 23, ejecutable

**Plano:** el deber de **CONSERVAR DURANTE CUÁNTO TIEMPO** y la **SUPRESIÓN
obligatoria** del asiento registral. Nominado por el `pase 49` (nominación nº 4)
como salida de `G49-5`.

```
python3 -I provenance_gate_test.py     # PASS=48 FAIL=0, exit 0
```

Offline. Sin red. Sin dependencias. ⚠️ `python3 -I` quita del `sys.path` el
directorio del propio script, de ahí el `sys.path.insert` que ya usaban `p47`,
`p48` y `p49`.

**Los `fixtures/` no son inventados: son el § 9 MaStRV real descargado de cuatro
espejos independientes** (`bundestag/gesetze`, `Gesetze-fuer-KI/bundesrecht`,
`legalize-dev/legalize-de`, `FlorianKirmaier/deutsche-gesetze`). El arnés
reproduce sobre ellos el `sha256₁₂ = 9ded8835b96f` que este pase midió en vivo.

## 1. `MirrorGate` — y la razón de que exista

Este pase descubrió que **el texto normativo primario alemán está íntegro en
GitHub**, legible por `raw.githubusercontent.com`, que es el canal que esta KB
usa desde hace 19 pases para leer bytes de licencia. Eso reencuadra `G49-1` (22
pases «sin fuente primaria»). **Y a los diez minutos descubrió la trampa:**

| | § 9 normalizado | versión de la norma |
|---|---|---|
| `bundestag/gesetze` | **1.744 B · `9ded8835b96f`** | `Art. 9a G v. 16.7.2021` |
| `Gesetze-fuer-KI/bundesrecht` | **1.744 B · `9ded8835b96f`** | `Art. 1 V v. 8.10.2026` |
| `legalize-dev/legalize-de` | **1.744 B · `9ded8835b96f`** | `Art. 1 V v. 8.10.2026` |
| `FlorianKirmaier/deutsche-gesetze` | **1.744 B · `9ded8835b96f`** | `Art. 1 V v. 8.10.2026` |

🔴 **Cuatro espejos convergen BYTE A BYTE estando en DOS VERSIONES distintas de
la norma, separadas por cinco años.** No hay contradicción: **ninguna reforma
entre 2021 y 2026 tocó el § 9**, así que el acuerdo es real y está *acotado a un
parágrafo que nadie enmendó*.

⇒ 📌 **LA CONVERGENCIA MIDE ACUERDO, NO VIGENCIA.** `convergence_implies_currency()`
devuelve `False` y es el invariante central del módulo. Es la corrección a la
lectura ingenua «5 espejos coinciden ⇒ esto es la ley».

⇒ 📌 **Un espejo es citable porque LLEVA PROCEDENCIA (`quelle` / `doknr` /
`stand`), no porque coincida con otros.** Por eso `verdict()` mira **un solo
espejo** y nunca a sus vecinos.

### La clase peligrosa no es la caducada

| veredicto | qué es | se puede descartar |
|---|---|---|
| `CITABLE` | procedencia + sello igual al vigente | — |
| `STALE` | procedencia + sello **distinto** | ✅ sí: **lo dice** |
| `UNDATED` | procedencia pero **sin sello** | 🔴 **no: caducidad indetectable** |
| `NO_PROVENANCE` | no puede señalar al original | ✅ sí |

🥇 **`kmein/gesetze` no trae `quelle`, ni `doknr`, ni `stand`.** Un espejo
caducado que *declara* su versión es inofensivo; uno **sin fecha** no se puede
auditar, y por eso tiene veredicto propio y se reporta en
`undetectably_stale()`.

## 2. `RetentionRegime` — la supresión como CAMBIO DE CUSTODIO

El § 9 MaStRV no tiene **un** plazo: tiene **tres relojes y un limbo sin reloj**.

| limbo | plazo | disparador |
|---|---|---|
| `baja_por_oficio` | **3 meses** | § 9(2) f. 1 — registro de la Stilllegung |
| `baja_tras_oposicion` | **24 meses** | § 9(2) f. 3 — **Widerspruch** del Marktakteur |
| `protokolldaten` | **6 meses** | § 17(4) f. últ. — registros de acceso |
| `necesidad_de_vigilancia` | **ninguno** | § 9(3) — mientras sea necesario |

⇒ 🔴 **`slo_months()` devuelve `None`.** Basta **un** limbo ligado a finalidad
para que el registro **no tenga SLA acotado**, por muchos plazos numéricos que
publique. El arnés comprueba las dos ramas: quitado el limbo abierto, el SLA
aparece y vale 24 meses.

⇒ 🥇 **`destroys_data()` devuelve `False`.** El § 9(5) obliga a **ofrecer copia
íntegra al Bundesarchiv antes de borrar** (§ 5 Abs. 3 S. 5 BArchG). **El dato no
se destruye: cambia de custodio.** Modelar la supresión registral como
destrucción es modelarla mal.

⇒ 🥇 **`objection_extends_retention()` devuelve `True`.** La inversión del
§ 9(2): **oponerse al borrado ALARGA la inscripción de 3 a 24 meses.** La única
palanca del titular del dato lo mantiene en el registro **ocho veces más
tiempo**. El arnés exige **los dos relojes nombrados** para afirmarlo: la
inversión **no se infiere** de un solo plazo.

## 3. Lo que el arnés le cazó al autor

`verdict()` miraba el sello **antes** que la procedencia, y así un espejo sin
`quelle` ni `doknr` pero con el sello correcto salía `CITABLE`. **Un espejo que
no puede señalar al original no es citable por mucho que acierte la fecha**: el
sello es una afirmación *del propio espejo* sobre sí mismo. Orden corregido —
procedencia primero — y fijado con la aserción «sin provenance gana al sello».

## 4. Lo que este módulo NO hace

- **No descarga nada.** Los `fixtures/` se trajeron una vez, a mano, y se
  versionan. El módulo no tiene red por diseño.
- **No valida que `quelle` apunte a donde dice.** No se puede: el host
  (`gesetze-im-internet.de`) está **rechazado por la política de red de esta
  sesión** (`HTTP 403 connect_rejected`), que es exactamente `G49-1`.
  **La procedencia aquí se trata como una ASEVERACIÓN COMPROBABLE POR OTRO, no
  como una verificada.**
- **No decide qué versión es la vigente.** Se la das tú (`current_stand`). Un
  módulo que adivinara la vigencia tendría el mismo defecto que acaba de
  documentar.
