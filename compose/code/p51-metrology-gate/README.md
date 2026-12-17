# `p51-metrology-gate` — la puerta nº 24, ejecutable

**Plano:** el deber de **PROBAR QUE LA MEDIDA ES LEGALMENTE VÁLIDA** —
metrología legal del contador y de la lectura entregada al cliente.

```
python3 -I licence_gate_test.py     # PASS=32 FAIL=0, exit 0
```

Offline. Sin red. Sin dependencias. `python3 -I` quita del `sys.path` el
directorio del script, de ahí el `sys.path.insert` que ya usaban `p47`-`p50`.

## Los `fixtures/` son bytes reales, no inventados

| Fichero | Origen | Bytes |
|---|---|---|
| `transparenzsoftware_LICENSE.txt` | `SAFE-eV/transparenzsoftware@main` | **673** |
| `ocmf_spec_license_section.md` | `SAFE-eV/OCMF-…-Format@master`, `OCMF-en.md` §License | 190 |
| `ocmf-kit_LICENSE_apache_canonical.txt` | `BSVKey/ocmf-kit@main` | 11.360 |
| `ocmf-js_LICENSE_mit.txt` | `road-labs/ocmf-js@main` | 1.073 |
| `amsreader_LICENSE_fairsource.txt` | `UtilitechAS/amsreader-firmware@main` | 1.905 |

## Qué añade sobre `p50`

El `pase 50` concluyó que la sonda **necesita un tercer estado**
(`NOT_LICENSABLE`). Medida la puerta 24, hacen falta **dos más**, y el segundo
no es un estado del repo:

1. **`BY_REFERENCE`** — el `LICENSE` del verificador que reconoce el Eichrecht
   alemán no contiene Apache-2.0: la **cita** (cabecera + URL, 673 B). El campo
   de la API dice `NOASSERTION`. 🔴 El arnés **fija** que ninguna normalización
   la rescata: `normalise(cita) != normalise(canónico)` y la cita es más de 4×
   más corta. El `pase 45` de `automotive` tenía el canónico con un título
   delante —recuperable—; **aquí no hay canónico que recuperar.**

2. **`NO_DERIVATIVES`** — la especificación OCMF está bajo **CC BY-ND 4.0** y
   la concesión vive **dentro del documento que el repo publica**, no en un
   fichero de licencia. Hay concesión, es válida, y prohíbe la obra derivada.

## La tesis, y es la que el arnés fija en un solo `check`

```python
check("un byte, dos veredictos",
      (g.may_use(), g.may_adapt_and_redistribute()), (True, False))
```

**Un veredicto de licencia no es propiedad del repo: es propiedad del par
*(repo, uso pretendido)*.** CC BY-ND es **verde** para «implementar el formato»
y **rojo** para «publicar una variante de la especificación». La sonda de dos
estados no puede expresar eso, y por eso leía el caso como ausencia.

## Los relojes cruzados

`retention_binds_before_expiry()` cruza **§ 31(2) Nr. 4 MessEG** (registros de
intervención: hasta 3 meses tras expirar la Eichfrist, **längstens fünf Jahre**)
con **Anlage 7 MessEV** (Eichfrist por tipo de aparato). Para el contador de
punto de recarga (**Nr. 6.7, 8 años**) el tope de 5 años vence **3 años antes**
que el plazo que documenta; para el de inducción (**Nr. 6.1, 16 años**),
**11 años antes**. El arnés fija también el caso en que **NO** muerde
(Nr. 6.4, 4 años), para que el modelo no sea un «sí» constante.

⚠️ **Lectura literal del texto leído del espejo, NO dictamen jurídico.** Se
publica como punto de **revisión legal** (`G51-2`), no como defecto imputado a
nadie.
