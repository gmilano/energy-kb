# `p52-complaint-clock` — la puerta nº 25, ejecutable

```
python3 -I complaint_clock_test.py     # PASS=51 FAIL=0
```

Hereda el `p51-metrology-gate` **sin reescribirlo** (deuda 14): los veredictos
`PERMISSIVE`, `COPYLEFT`, `NOT_LICENSABLE`, `NO_DERIVATIVES`, `NO_GRANT` y las
notaciones `AS_FULL_TEXT`, `BY_REFERENCE`, `IN_ARTEFACT`, `ABSENT` entran tal
cual. Este módulo añade **dos cosas y sólo dos**:

| Añadido | Qué es | Por qué |
|---|---|---|
| `BY_DELEGATION` (**causa nº 7**) | el `LICENSE` delega la licencia de una PARTE a otra RUTA del repo | `chatwoot/chatwoot` delega `enterprise/` a `enterprise/LICENSE`, *«if that directory exists»* |
| `PROPRIETARY` | hay concesión completa y exige contrato de asientos | el fichero delegado son 2.207 B de licencia comercial |

Y un **atributo**, no una causa: `DELEGATION_CIRCULAR`, cuando el destino de la
delegación es el propio fichero o el repo entero (`Peppermint-Lab/peppermint`).
⚠️ **El criterio de recuento está escrito en el docstring y se declara en el
corpus**: una causa nueva exige un MECANISMO nuevo; aquí el mecanismo es el
mismo (la concesión vive detrás de un puntero) y lo que cambia es si el puntero
resuelve. **No se cuenta como nº 8.**

## La tesis, en una línea

El `pase 51` fijó: *un veredicto de licencia no es propiedad del repo, es
propiedad del PAR (repo, uso pretendido).* Este pase mide que **se quedó corta
por un eje**:

> **El veredicto es propiedad del PAR (RUTA, uso). La unidad de licenciamiento
> es el DIRECTORIO, no el repositorio.**

`Repo.verdict_for_path()` lo ejecuta: en `chatwoot/chatwoot`, un fichero bajo
`app/` es MIT y uno bajo `enterprise/` es propietario, **en el mismo commit**.
`Repo.is_uniform()` responde la pregunta que el campo de la API no puede:
*¿puede un escalar describir este repo?* Extiende la distinción del `pase 50`
(un escalar no expresa una **disyunción**) con una segunda: **tampoco expresa
una PARTICIÓN.**

## La segunda mitad: el reloj y su DESTINATARIO

`CLOCKS` trae los ocho relojes medidos, cada uno con su cita. `Clock.deliverable()`
y `addressee_decides_deliverable()` fijan el hallazgo comercial del plano:

* **Norteamérica, las cuatro jurisdicciones medidas, responden A LA COMISIÓN.**
* **EMEA, APAC y LATAM responden A LA PERSONA.**

Un SLA contra el regulador es un **informe**. Un SLA contra el consumidor es un
**expediente con acuse**. El arnés comprueba que ninguna región mezcla
destinatarios y que **NA entero cae del mismo lado**.

`silence_opens_next_instance()` fija el tercer eje: en DE, UK, IN y BR **el
vencimiento del plazo es la LLAVE de la instancia siguiente**; en NA el silencio
no abre nada. Control negativo explícito para que el modelo no sea un «sí»
constante.

## Lo que el arnés caza y la sonda sola no cazaría

`is_raw_404_body()` compara el **digesto** del cuerpo (`d5558cd419c8`, 14 B sin
salto final), no su longitud. 🔴 **Dos veces en este mismo pase un bucle de
`curl` reutilizó el fichero de salida y dejó ese cuerpo donde debía ir una
licencia; las dos veces lo cazó el CONTEO DE BYTES y no el código HTTP.** El
control negativo (`b"Copyright 2026"`, también 14 B) impide que la comprobación
degenere en «14 B ⇒ 404».

## Fixtures (procedencia por bytes, deuda 3)

| Fichero | Bytes | `sha256₁₂` |
|---|---|---|
| `chatwoot_LICENSE_mit_with_carveout.txt` | 1.581 | `602d38a80831` |
| `chatwoot_enterprise_LICENSE_proprietary.txt` | 2.207 | `4c7b8e19559f` |
| `peppermint_license_circular_carveout_head.txt` | 868 | `9b8f23aa90b2` |
| `opencomplaintnetwork_LICENSE_mit_master.txt` | 1.074 | `59a578736b59` |
| `sambodhan_LICENSE_mit_variant_title.txt` | 1.083 | `491fb631e19c` |
| `raw_404_body_control.txt` | 14 | `d5558cd419c8` |

⚠️ **`peppermint_license_circular_carveout_head.txt` es un EXTRACTO de cabecera
(14 líneas de 35.094 B), y se declara**: la primera versión eran 8 líneas y
cortaba *antes* del encabezado AGPL, de modo que el arnés devolvía `NO_GRANT`
para un fichero que concede AGPLv3. **El fallo era del fixture, no del módulo, y
se corrigió el fixture.** Las demás son el fichero íntegro.

## Correcciones del instrumento hechas ANTES que el corpus

1. `notation()` devolvía `ABSENT` para `enterprise/LICENSE` — 2.207 B de
   licencia propietaria **completa**. 📌 **Una concesión es `AS_FULL_TEXT`
   porque el texto ESTÁ, no porque sea abierta.** El sesgo estaba en haber
   escrito la notación mirando sólo las familias abiertas, que es exactamente el
   sesgo que esta casa mide en los catálogos ajenos.
2. El fixture de `peppermint`, arriba.

**Apartado de apportionment (deuda 9):** de los **2** fallos del primer arnés
completo, **1 era del módulo y 1 del fixture — 50 %/50 %.** `automotive` p1091
midió 15,3 % de instrumento y los dos pases anteriores 100 %. **Tres valores
distintos en cuatro pases: la proporción no es una constante de la flota y no
debe citarse como tal.**
