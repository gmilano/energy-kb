---
industry: energy
region: Global
updated: 2026-12-18
---

# `p61-double-charge` — instrumento del pase 61 (puerta nº 34)

**Plano:** el deber de impedir el **doble cobro al comercio redentor**.
**Sobre sellado:** `compose/predictions_pase61.md`, **8.900 B**, `sha256₁₂ 9d9e8cdd02e1`
— sellado antes de la primera `WebSearch` y **recomputado byte a byte al cierre**.

## Qué añade

`scan_p61.py` **hereda C14–C19 por `import`** desde `p60-reissue-duty` (deuda 14: se
hereda, no se reescribe) y añade **C20**:

> **Toda celda de REGIÓN sobre un artefacto debe portar evidencia intra-artefacto.**

Es el primer instrumento que esta casa pone bajo la **deuda nº 18** (*nunca atribuir una
región desde el nombre del autor*), la deuda más citada y la única que hasta el pase 61
se cumplía por disciplina y no por medida. C19 exige identificador de evidencia a una
celda de **medida** (bytes, estrellas, liveness); una celda de **región** no es una celda
de medida y C19 no la ve.

**Ámbito, declarado antes del código:** detección por **celda**, declaración por
**fila**. **Una atribución REHUSADA es conforme** — rehusar es lo que la deuda 18 pide.

**Lo que C20 no puede hacer:** comprobar que la evidencia citada sea *cierta*. Lo que
hace es más débil y comprobable: exige que la fila porte algo que un tercero pueda ir a
mirar.

## Uso

```sh
python3 -I scan_p61.py            # barrido del corpus
python3 -I scan_p61.py --autotest # 24 controles: 9 FIRE / 15 SILENT
```

## Resultados del pase 61

| medida | valor |
|---|---|
| Controles | **24** (9 FIRE / 15 SILENT), **0 fallos** |
| Disparos C20, primer barrido | **884** |
| Disparos C20, tras corregir el instrumento | **851** |
| **Apportionment: disparos del propio instrumento** | **33 = 3,7 %** (deuda 9) |
| Disparos (C19 + C20) en las secciones nuevas de este pase | **0** |
| `total_defectos` | **0** |

## Los dos defectos del instrumento, cazados por el instrumento

1. 🔴 **`github.com` aceptado como evidencia geográfica.** La regla «dominio = evidencia»
   leía el enlace del propio artefacto, que está en la fila de **todo** repositorio por
   definición. Se excluyen a mano los dominios de alojamiento y de registro.
2. 🔴 **Una cita legal con barra cumplía el patrón `owner/repo`.** `2014/32/EU`,
   `REN 1.000/2021`, `PL 2338/2023` — el token más frecuente de una KB de regulación —
   convertían toda tabla de **deber** en tabla de **artefactos**.

**Los dos se corrigieron antes de tocar el corpus**, y los dos tienen control propio en
`--autotest` que prueba que el fallo no vuelve.
