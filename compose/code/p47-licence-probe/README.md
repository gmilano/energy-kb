# `p47-licence-probe` — la licencia, leída de los bytes (pase 47, 2026-12-12, `p1084`)

Resolutor de licencias que **no se cree `license.spdx_id`**, con 59 aserciones
sobre los **bytes reales** de ocho ficheros de licencia descargados en este pase
y **ocho controles de mutación**.

```
python3 -I licence_probe.py        # clasifica los 8 ficheros de ./licences
python3 -I licence_probe_test.py   # PASS=82  FAIL=0, 9 controles de mutacion
```

> `python3 -I` quita el directorio del script de `sys.path`; por eso el test hace
> `sys.path.insert(0, dirname(abspath(__file__)))`. Heredado de `automotive` pase 40.

## Por qué existe

En una muestra de **22 repositorios sondeados** (17 con fichero leído por bytes),
`license.spdx_id` falló **4 veces = 18 %**, y en **las dos direcciones opuestas**:

| Repo | ★ | La API dice | Los bytes dicen | Efecto |
|---|---|---|---|---|
| [`UNSW-CEEM/NEMOSIS`](https://github.com/UNSW-CEEM/NEMOSIS) | 113 | `NOASSERTION` | **GPL-3.0-or-later** | **esconde un copyleft fuerte**: se adopta creyéndolo indeterminado |
| [`hupe1980/mastr`](https://github.com/hupe1980/mastr) | 0 | `Apache-2.0` | **MIT OR Apache-2.0** | **esconde la opción permisiva**: colapsa la disyunción al lado MÁS restrictivo |
| [`finnus/ee-status`](https://github.com/finnus/ee-status) | 3 | `NOASSERTION` | **GPL-3.0-or-later** *(notice-only)* | **643 B: el permiso está, el TEXTO no** |
| [`Janderson-eng/seb-normas`](https://github.com/Janderson-eng/seb-normas) | 1 | `NOASSERTION` | **MIT** + apéndice de 171 B | **excluye los DATOS del permiso** |

Las dos últimas aparecieron **después** de que el test ya pasara en verde, y son
**espejo una de la otra en el mismo eje**: `NEMOSIS` lleva aviso **y** texto
(35.957 B); `ee-status` lleva **el mismo permiso y ningún texto** (643 B) — **55×
menos bytes para la misma concesión**. Y `seb-normas` es MIT canónica más
**171 B en portugués que sacan del permiso los documentos normativos y los
datasets**: en un plano que trata de registros, **el propio fichero de licencia
distingue software de dato**, que es la distinción del pase entero.

Las dos fallan de forma **predecible desde el árbol de ficheros**, igual que la
regla CRAN de `automotive` pase 40:

- **`LICENSE` de ~36 KB cuyo título NO empieza en el byte 0** ⇒ hay prosa
  antepuesta ⇒ `NOASSERTION` casi seguro. En NEMOSIS el título está a **808 B**
  del inicio: 17 líneas de declaración del programa. La concesión es
  inequívoca; lo único roto es el clasificador.
- **Un repo Rust (`Cargo.toml`) ⇒ `LICENSE-MIT` + `LICENSE-APACHE`** ⇒ el campo
  dará UNO de los dos. No es garantía: `norman27/mastr-energy-cli` también es
  Rust y trae un `LICENSE` MIT normal.

## La sonda pasa de 9 a 11 nombres, y no es cosmético

`LICENSE-MIT` y `LICENSE-APACHE` **no estaban** en la sonda de 9 nombres que esta
flota venía usando. Un repo con licencia doble devolvía
**«ninguno de los 9 nombres presente» ⇒ "sin licencia"**, en silencio y por
partida doble. El test `[5]` reproduce ese falso `UNLICENSED`.

📌 Y `raw.githubusercontent.com` **es sensible a mayúsculas**: cada variante
(`LICENSE`, `License.txt`, `license.txt`) es un nombre distinto, no un alias.
`curl -sS -f -w '%{http_code}'` comparado con `200` — nunca inferir existencia
de `wc -c`.

## El defecto que este artefacto se pilló a sí mismo

En la **primera** ejecución clasificó NEMOSIS como **AGPL-3.0**. Causa:
**el texto de la GPL-3.0 nombra a la AGPL dentro de sí mismo** (sección 13,
*«Use with the GNU Affero General Public License»*). Buscando el marcador más
específico primero y en cualquier posición, **toda GPL-3.0 se lee como AGPL**.

Lo cazó **la banda de tamaño**, al avisar de `35.957 B fuera de (34.400, 34.700)`.

⇒ **Las bandas de tamaño de esta flota no sirven para identificar una licencia.
Sirven para DUDAR de una clasificación.** Es su uso correcto, y es el que queda
en el código. El arreglo: anclar el título **a su propia línea** y **sin
`IGNORECASE`**. El test `[2]` es la regresión, y `M2` mete una mención inline a
la AGPL dentro de la GPL para comprobar que ya no la mueve.

## El guardia de mutación se pagó solo en su primera ejecución real

`mutate()` exige que el cambio **haya aterrizado** y tiene dos modos de fallo,
los dos probados en `[9]`: **ancla ausente** y **reemplazo sin efecto**.

En la primera ejecución, el ancla de `M2` estaba mal escrita
(`"Copyright (C)  2018"`, dos espacios; los bytes reales llevan uno). Sin el
guardia, `blob.replace()` habría devuelto los bytes **intactos**, el test habría
dado **`ok`** y yo habría publicado «la mención inline no mueve la
clasificación» **sin haber probado nada**. El guardia lo rechazó y paró el test.

📌 **Una mutación que no se aplica es indistinguible de un resolutor que no
mira.** Ésta es la tercera industria de la flota que lo dice y la primera que
puede señalar la línea exacta donde le pasó.

## La banda MIT pierde su primer caso, y lo pierde aquí

`seb-normas` es **MIT canónica** y mide **1.258 B**: el **primer MIT medido FUERA
de la banda 1.048-1.184 B** que esta flota afirmaba 15 industrias seguidas. La
causa es el apéndice de 171 B, y `M9` lo demuestra quitándolo: **vuelve a la
banda**. ⇒ La banda es un **modo**, no una regla — igual que el pase 46 hizo con
la «invariante Apache-2.0». La aserción del test `[10]` **cambió de valor** al
entrar el fichero y **se dejó escrita con el valor medido (4 de 5)**, no con el
heredado.

## `snapshot.tsv`

Los 22 repos con rama por defecto, ★, último push, las **dos** columnas de
licencia y la columna `agree`. Las ramas se resolvieron con
`git ls-remote --symref`: **4 de 22 no son `main`** (`develop`, `master` ×3).
