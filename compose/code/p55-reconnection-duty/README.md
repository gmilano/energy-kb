# `p55-reconnection-duty` — la puerta nº 28, ejecutable

**El deber de RECONECTAR el suministro en plazo tras un corte lícito.**

```bash
python3 -I reconnection_duty.py --autotest
# Total: 25 controles · 9 FIRE / 16 SILENT  (0 MISMATCH)
```

## Qué hereda y qué añade

**Hereda `p54-automatic-compensation` por `import`, sin reescribirlo** (deuda 14):
los 6 veredictos, las 6 notaciones, las **8 causas** de licencia, la banda MIT,
el cuerpo de ausencia de 14 B, `RateRow`/`RateRegistry`, `code_presence()` (C10) y
`census_is_interpretable()` (C11). El autotest **verifica que el import funciona**:
si alguien mueve el directorio del pase 54, el gate lo dice en vez de disimularlo.

**Añade dos comprobaciones, con el criterio escrito antes de contar:**

### C12 — `probe_is_declared()`

> **Una afirmación de ausencia mide su propia lista de rutas, no el mundo.**

El `pase 55` lo demostró **tres veces en un solo pase**:

| Sonda | Decía | Había | Ruta que faltaba |
|---|---|---|---|
| licencia | `tinguar/cnel-ficha` sin conceder | **MIT 1.064 B** `dd97a8a9b89f` | **`LICENCE`** (grafía británica) |
| código | 14/23 = **60,9 %** | 23/24 = **95,8 %** | `Project.toml`, `build.gradle`, `pom.xml`, `setup.py`, `.gitignore` |
| README | `open-MaStR` sin README | **`README.rst` 9.384 B** | **`.rst`** |

Por eso una `AbsenceClaim` sin `probe_paths` es un **defecto**, no un hallazgo. Y
una sonda de licencia que no lleve `LICENCE`, o una de README sin `.rst`,
**también dispara**: el fallo concreto que este pase midió queda cerrado por
construcción.

### C13 — `clock_start_is_resolved()` y `resolve_clock_start()`

> **En esta puerta el reloj lo arranca la CONTRAPARTE, y ninguna jurisdicción
> reconoce el acto en el instante crudo del pago.**

| Regla | Jurisdicción | Significado |
|---|---|---|
| `OFFICE_HOURS` | UK | si se paga fuera de horario, arranca **al abrir la siguiente jornada** |
| `NEXT_BUSINESS_0800` | Brasil | hábil 08:00–18:00, o **08:00 del siguiente hábil** |
| `IMMEDIATE` | Brasil (suspensión indebida) | **24/7**, sin importar día ni hora |
| `EARLIER_OF_TWO` | California | **lo primero** entre orden de reconexión y cobro |
| `TWO_ACTS` | Alemania | decae el motivo **y** se reembolsan los costes (§ 19(7)) |
| `REQUEST_DEADLINE` | Texas | el plazo es **de la PETICIÓN**, no de la reconexión |
| `CUSTOMER_WINDOW` | Australia | **ventana de 10 días hábiles sobre el CLIENTE** |

`resolve_clock_start()` **falla en vez de estimar** (`LookupError`) cuando no hay
regla, cuando la regla necesita más de un evento (Texas, Alemania) o cuando la
jurisdicción no está medida (India). **Misma disciplina que el `RateRegistry` del
`pase 54`**: allí no se interpolaba la fecha de vigencia de un importe, aquí no se
interpola la del arranque.

🔴 **`deadline_hours = None` es legítimo** — Alemania dice *«unverzüglich»* y no
pone cifra. **Lo ilegítimo es `recognition = None`.**

## Lo que este módulo NO añade

**Ninguna causa de licencia.** `P6` se selló por segundo pase consecutivo
apostando a que no habría novena causa, con el criterio *una causa nueva exige un
MECANISMO nuevo de concesión*; las 9 licencias leídas resolvieron todas a lo ya
escrito. 🥇 **La grafía `LICENCE` NO es una causa nueva: es el mismo mecanismo
(texto completo en fichero) en una ruta que la sonda no probaba. Por eso entra en
C12 y no en la taxonomía.**
