# `p54-automatic-compensation` — la puerta nº 27, ejecutable

**Pase 54 (2026-12-18).** Hereda `p53-publication-duty` **sin reescribirlo**
(deuda 14): entran tal cual los seis veredictos, las seis notaciones y la causa
nº 8 `DATABASE_RIGHT`.

🔴 **`P6` de este pase se selló apostando a que NO hay una novena causa** —
criterio escrito antes de contar: *una causa nueva exige un MECANISMO nuevo de
concesión* — y **ganó con cuenta = 0 exacta**. Las 14 lecturas del pase resolvieron
todas a lo ya escrito (MIT en banda ×3, BSD-3 ×1, `ABSENT` ×9). ⚠️ **El cero es
barato y se dice: 9 de 14 lecturas fueron ausencias, y un plano sin licencias no
puede producir una causa de licencia nueva.**

## Lo que añade este módulo

| Pieza | Qué comprueba | Por qué |
|---|---|---|
| `RateRow` · `RateRegistry` | **un importe regulado sin `effective_from` no se paga**; `resolve()` **falla en vez de estimar** | El importe de esta puerta es un **precio regulado que se revaloriza por calendario** (UK 1 de abril por CPIH; Michigan 1 de octubre). El redondeo británico de 2026 —CPIH +3,2 % y **los tramos de £45 sin mover**— prueba que **una regla de indexación no reconstruye la tabla** |
| `RateRow.citation_triple()` | las tres patas (norma, artículo, fecha de consulta) | `GoldRay19/Civic-Help-Setu` lleva **dos** en un campo de datos y le falta **la fecha**, que es la peligrosa porque sus importes son constantes |
| `CompensationDuty.is_of_this_plane` | **automático** y **pagado al cliente** | China tiene deber de indemnizar y **no es de este plano** (contractual, rogado, con prueba de daño): `G53-7` se cierra por **clasificación**, noveno pase |
| `.collapses_onto_gate_26` | si el dinero **no** llega al cliente, es **multa** | Era la clase nº 4 del sobre; queda **descartada en las cuatro regiones** |
| **C10** `code_presence()` | 🥇 **¿el repositorio CONTIENE ALGO?** → `HAS_CODE` / `README_ONLY` / `UNKNOWN` | La sonda que 54 pases no corrieron. **2 de 6 filas del plano son README puro** con los cuatro campos de metadata en verde |
| `SupplyRow.is_ungranted_not_absent` | código presente **y** sin concesión | 🥇 **Lo ausente se construye; lo NO CONCEDIDO se negocia.** Sólo el segundo tiene un titular |
| **C11** `census_is_interpretable()` | un censo cuyas ocurrencias son su propia declaración | El `pase 53` declaró `Guaranteed Standards` 0 y hoy mide **4**: **las doce ocurrencias son esa declaración** |

## `UNKNOWN` es obligatorio

🥇 **C10 no puede afirmar «no hay código» con cobertura insuficiente.** La ausencia
de las rutas que yo probé **no es** la ausencia de código: un repo Elixir no se
detecta con `package.json`. Por eso `code_presence()` exige
`MIN_PROBE_COVERAGE = 4` sondas en 404 **y** un README presente antes de decir
`README_ONLY`, y devuelve `UNKNOWN` en cualquier otro caso. 📌 **Es el mismo error
que esta casa lleva 54 pases corrigiendo en el campo `license.spdx_id`: un
veredicto negativo sin cobertura declarada.**

## Ejecutar

```bash
python3 -I automatic_compensation.py --autotest   # 21 controles: 20 FIRE / 1 SILENT
cd compose/code/p54-automatic-compensation \
  && python3 automatic_compensation_test.py       # 13/13 — regresión contra lo medido
```

⚠️ **El fichero de regresión se ejecuta SIN `-I`, y el motivo se escribe aquí para
que ningún pase lo "arregle" al revés:** `-I` implica `-P`, que quita del
`sys.path` el directorio del script **e ignora `PYTHONPATH`**, así que el `import`
del módulo hermano falla. `-I` es la invocación correcta para leer **datos de
terceros descargados**; estos dos ficheros son de la casa y viven juntos.

**Resultado en este pase: 21/21 correctos**, con **seis** variantes del control
nuevo C10 y **tres** de C11.

🔧 **Y el gate disparó sobre la prosa NUEVA de este pase, no sobre el corpus
viejo:** `repos/foundations.md` decía *«sólo 2 son embarcables»* confundiendo
`is_embarkable` (licencia + código → **3**) con «ser base» (juicio de alcance →
**2**). **La prosa cedió.** 📌 **Primer pase en varios con apartamiento que no es
100 % instrumento: 3 de 6 fallos fueron del instrumento (50 %), 1 fue CORPUS
HEREDADO** —la declaración de virginidad del `pase 53`, falsa al escribirse— **y 2
fueron prosa de este mismo pase**, las dos por el mismo motivo: dos predicados
parecidos colapsados en una frase.

## Lo que este módulo NO hace

- **No ejecuta nada de terceros.** `leco-performance-standards` trae un
  `setup:demo` que levanta Postgres en Docker y **no se corrió**: 0 de 12 repos
  ejecutados. Leer bytes no es correr código.
- **No decide el importe británico.** £95 / £100 / £75 están en conflicto y
  `www.ofgem.gov.uk` fue **rechazado por política de red**; la tabla se publica con
  `status = NOT_ESTABLISHED` y `tiers = ()`. **No se promedia y no se elige.**
