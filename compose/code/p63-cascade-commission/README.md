# `p63-cascade-commission` — la puerta nº 36

Instrumento del `pase 63`. **Hereda C14–C21 por `import` desde `p62-merchant-account`
(deuda 14: heredar, nunca reescribir)** y añade **C22**.

## C22 — FORMA SIN PROFUNDIDAD

> Toda fila que publique una **FORMA** de jerarquía (`binary`, `unilevel`, `matrix`,
> `upline`, `downline`, `cascada`, `super-agente`, `sub-agente`…) **sobre un artefacto**
> debe publicar, en la misma fila, una **PROFUNDIDAD o ANCHURA como NÚMERO** — o declarar
> explícitamente que el artefacto no la declara.

**Por qué existe.** Este pase midió que `[0-9]+ (level|tier|generation|nivel)` vale
**0 en 19 de 19 READMEs** del plano, mientras **5 de 19** nombran la forma. Decir que un
artefacto «tiene árbol» no dice nada operativo: un árbol de profundidad 1 sirve al deber
de la India y uno de **profundidad 0** es el único legal en Pensilvania.
**La forma es un adjetivo; la profundidad es el contrato.**

Es la lección de `automotive` —«la magnitud que decide la embarcabilidad es un RECUENTO y
no cabe en un booleano»— aplicada al eje de la JERARQUÍA. C19 pide identificador de
evidencia a una celda de MEDIDA; C20, evidencia intra-artefacto a una de REGIÓN; C21,
veredicto de alcance a una de LICENCIA. **Ninguno mira la celda que dice CUÁNTOS NIVELES.**

## Lo que C22 NO puede

No sabe si la profundidad existe en el artefacto. Sabe si **la fila dice que se miró**.
Misma reducción que C19, C20 y C21. **Una profundidad declarada y una ausencia declarada
son las dos conformes: C22 castiga el SILENCIO, no el resultado.**

## Las tres clases de disparo propio, y cómo se encontraron

| Clase | Qué es | Cómo se encontró |
|---|---|---|
| **(g) COLISIÓN DE REGISTRO** | `matriz`/`matricial` es **álgebra lineal** en un KB de energía (`brightway2-calc`, `tiangong-lca/worker`), no plan matricial de MLM | Barrido histórico: **2 de 4** disparos |
| **(h) CONSULTA CITADA** | `` `downline in:name,description` `` nombra el texto que se tecleó, no la forma de un artefacto | 🔴 **Sólo al barrer las secciones NUEVAS** |
| **(i) NOMBRE DEL REPOSITORIO** | `balkarjun/downline` es un descargador de vídeo de YouTube. **Un nombre no es una función** | 🔴 **Un control que FALLÓ al escribirlo** |

📌 **(h) e (i) no las vio el `--autotest` ni el corpus histórico. El corpus viejo no
contiene las construcciones que el plano nuevo obliga a usar.**

## Uso

```
python3 scan_p63.py --autotest   # 28 controles: 10 FIRE / 18 SILENT, 0 fallos
python3 scan_p63.py              # barrido sobre los 8 ficheros del KB
```

**Resultado del `pase 63`:** 4 disparos históricos → 2 tras corregir (g); 12 sobre lo
nuevo → 0 tras corregir (h), (i) y **ocho filas propias que no declaraban profundidad**.
Apportionación total: **6 de 16 (37,5 %) del instrumento**, 8 defectos reales del corpus.
