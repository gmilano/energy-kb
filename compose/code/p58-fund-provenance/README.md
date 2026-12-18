# `p58-fund-provenance` — puerta nº 31, el deber de IDENTIFICAR LA PROCEDENCIA DEL FONDO

Directorio ejecutable del `pase 58` (2026-12-18). Tres piezas, todas
reproducibles sin credenciales salvo `gh` para los recuentos de índice.

| Fichero | Qué hace |
|---|---|
| `sweep_p58.sh` | Barrido de medición en el ORDEN OBLIGATORIO: (1) liveness por `git ls-remote` **según código de salida y publicando el número de refs**, (2) `default_branch` por `--symref` **antes del primer byte**, (3) licencia por bytes sobre 10 rutas. Toma un fichero de `owner/repo`, uno por línea |
| `relicence_p58.sh` | **Corrección del instrumento de este pase.** Re-sondea una fila sobre **25 rutas** — mayúsculas, minúsculas, mixtas y manifiestos de ecosistema — porque `raw.githubusercontent.com` **es sensible a la caja** |
| `scan_p58.py` | El gate. **HEREDA C14, C15 y C16 importando `scan_p57`, sin reescribirlos** (deuda 14), y añade **C17** |

## C17 — veredicto de ausencia que no declara haber probado variantes de caja

Nació de un fallo **real y medido hoy**: `NYCOpportunity/ACCESS-NYC-Rules` sirve
`readme.md` con **200** y `README.md` con **404**, misma rama, mismo minuto. Toda
sonda de los pases 42–57 probó **sólo mayúsculas**, luego sus `NO_GRANT` no son
prueba de ausencia.

Como C8 en `automotive` p1091, **C17 mide NOTACIÓN, no verdad**: el corpus
histórico nunca prometió llevar esta declaración, y por eso se reporta como
**INFO** y se apportiona en voz alta.

```sh
python3 scan_p58.py --autotest   # 8 controles, 6 variantes de C17
python3 scan_p58.py              # barrido sobre los 8 ficheros de contenido
```

## 🔴 Los dos fallos del instrumento de este pase, y los dos son MÍOS

Se publican porque la deuda 9 obliga a corregir el instrumento antes que el
corpus **y a decir de quién era el fallo**.

1. **Raíz mal resuelta.** `scan_p58.py` arrancó usando `parents[2]`
   (`compose/`) donde el gate heredado del `pase 57` usa correctamente
   `parents[3]` (la raíz del KB). **Resultado: 0 disparos sobre ficheros que no
   existen.** 🔴 **No es un defecto heredado: lo introduje yo al reescribir el
   `main()`, y la tentación de atribuirlo al gate del `pase 57` era exactamente
   el error a evitar.** Un gate que no encuentra nada y un corpus limpio son
   indistinguibles desde la línea de resumen.
2. **Ámbito de LÍNEA donde el corpus escribe en CELDAS.** El supresor de citas de
   C16, heredado tal cual, suprimía el veredicto de una celda porque había
   guillemets en **otra celda de la misma fila**: **17 de 23** apariciones de
   *«ausente en N rutas»* viven en filas así. Corregido a **ámbito de celda**.
   🥇 **Es el mismo error de ámbito que C8 midió en `automotive`, una escala por
   debajo: fichero → fila → CELDA.**

**Tras las dos correcciones:** **20 disparos**, de los cuales **1 (5,0 %) dentro
de las secciones nuevas de este propio pase** y **19 (95,0 %) en el corpus
histórico**. **El disparo propio se REPARÓ antes del cierre** (quedan 19), que es
la métrica que el `pase 57` nominó: **no cuántos disparan dentro del propio texto,
sino cuántos se reparan.**
