---
industry: energy
region: Global
updated: 2026-12-12
---

# Predicciones selladas — `pase 47` / `p1084`

> **Plano:** el deber de **REGISTRAR el equipo ya conectado**, y **quién puede consultar ese
> registro** — la **puerta nº 20**, nominada explícitamente por el pase 46 (nominación nº 4).
> Selladas **antes de la primera búsqueda web**.
>
> ⚠️ **Identidad de flota:** tomo **`p1084`**. El pase 46 de esta KB publicó `p1083` el 2026-12-11
> y el **pase 40 de `automotive` publicó TAMBIÉN `p1083`** el 2026-12-12 declarando que era
> «estrictamente mayor que todo `pNNNN` observado en la flota»: midió su propio repo y
> `rotation.json`, **no midió esta KB**. El contador de flota ya está COLISIONADO; `p1084` es el
> primer valor libre. (Detalle en `§248`.)

## Censo de virginidad — y la trampa del pase 46, REPRODUCIDA

Censo hecho sobre **42.342 líneas** del corpus **excluyendo el bloque de nominaciones del
`pase 47`** (`intel/market.md` 10316-10364), tal como pidió `§235`. Y la exclusión **no es
cosmética**: medí las dos cosas y el bloque envenena 6 de 6 términos.

| Término | Censo SIN nominaciones | Censo CON nominaciones | Hits reales |
|---|---|---|---|
| `device registration` | **0** | 1 | ninguno — el único hit ES la nominación |
| `asset register` | **0** | 1 | ninguno — idem |
| `Anlagenregister` | **0** | 1 | ninguno — idem |
| `cadastro de equipamento` | **0** | 1 | ninguno — idem |
| `installer portal` | **1** | 3 | 1 real (prosa del pase 46 sobre NSW) |
| `Marktstammdatenregister` / `MaStR` | **2** | 3 | **2 reales, y son el MISMO repo** |

⇒ **Cobertura previa real del plano: UN repositorio**, `UliRCS/mastr-mcp-server` (MIT, 6 ★,
`br=master`, último push 2026-04-15), ya medido por esta KB y etiquetado EMEA. El plano **no es
virgen**, es **casi** virgen, y tiene un ancla que ya está en la casa. Lo digo antes de buscar para
no poder luego llamar «descubrimiento» a lo que ya estaba escrito.

## P1 — La asimetría del plano será CONSULTAR : INSCRIBIR
Predigo que la capa de **lectura/consulta** del registro existe y es permisiva (**≥1 repo**, y ya
está probado: `mastr-mcp-server`), mientras que la capa de **inscripción** —software abierto que
*dé de alta* un equipo en un registro nacional— será **0 repos permisivos**. Es la misma forma que
`ENTREGAR : CONSTAR` del pase 46 y `EMITIR : CONFORMAR` de los pases 31-35, pero **el eje es nuevo**.
**Puede fallar** contra algo ya publicado: si existe un cliente de alta para MaStR o para NSW, cae.

## P2 — Región operativa: EMEA / Alemania otra vez, y por la MISMA razón que el pase 46
Predigo que **EMEA será la única región con registro operativo, nombrado y con canal de máquina**, y
que la causa será otra vez **«porque hay una base de datos»** (el `Marktstammdatenregister` de la
Bundesnetzagentur). Pase 46 encontró eso mismo con el Einheitenzertifikat: **predigo que se repite
en el plano de al lado**, lo que convierte una observación en un patrón de dos.

## P3 — El artefacto grande del plano será un DATASET, no un agente
Predigo **≥1 repositorio con ≥50 ★** cuya función sea descargar/normalizar el volcado masivo del
registro alemán (candidato nombrado por adelantado: la órbita de la Open Energy Platform / Reiner
Lemoine Institut, algo del tipo `open-MaStR`). **Falsable y nombrada**: si el techo del plano queda
por debajo de 50 ★, la predicción cae.

## P4 — La LEY DEL VOCABULARIO tendrá aquí su caso de «palabra que vive en otro sector»
Predigo que `asset register` y `device registration` devolverán **mucho** (**>100** repos cada uno)
con **0/5 on-plane**, y que el sector que se los come será **la gestión de activos de TI (ITAM/CMDB)
y el IAM de dispositivos**. Es exactamente el mecanismo de la nominación nº 2 (`recertification`
= 128 hits, 0 en el dominio): **predigo que el mecanismo se reproduce, no sólo que hay ruido.**

## P5 — Licencias: `license.spdx_id` volverá a discrepar
De ~10 ficheros de licencia leídos **por bytes**, **≥1 discrepará** de `license.spdx_id`
(tasa pase 45: 3/19 = 16 %; `automotive` pase 40 encontró la causa nº 8, sistémica de CRAN).
📌 Corolario sellado: **si aparece un `DESCRIPTION` en la raíz de algún repo, predigo `NOASSERTION`
antes de leer el fichero** — la regla importada de `automotive` se puede probar aquí.

## P6 — La naturaleza de la puerta nº 20
Predigo que esta puerta **no se abre con dinero ni con acreditación**, sino que es la **primera de
la serie que está ABIERTA POR LEY**: el registro alemán publica volcado masivo gratuito y
reutilizable. Si en cambio exige clave de API, alta previa o contrato, **la predicción cae** y la
puerta es de permiso.

## P7 — Instrumentos (y son predicciones, no quejas)
`curl` seguirá sin distinguir vivo de muerto (**`000` también al control inventado**, `§247`);
`gh api repos/{owner}/{repo}` seguirá dando **403** en repos no adjuntos; y este será el
**19º pase consecutivo sin fuente primaria alcanzable**. Verificaré slugs **sólo** con
`git ls-remote` y **siempre** con un repo inventado como control negativo.

## Qué podría hacer esto NO MEDIBLE (no sólo falso)
Cláusula de inmedibilidad, sellada aparte como pidió la nominación nº 6:
1. **Que el deber de registrar sea un trámite puramente administrativo** (un formulario que rellena
   el instalador a mano) **sin software en ninguno de los dos lados**. Entonces el plano no está
   vacío: está **inmedible**, porque no hay población que censar, y habría que decirlo así.
2. **Que el canal esté en alemán y mi censo en inglés devuelva 0.** El pase 44 ya se comió esto con
   el neerlandés (5 repos Apache-2.0 invisibles en inglés). Mitigación comprometida por adelantado:
   censar `Marktstammdatenregister` y `Anlagenregister` en alemán **antes** de concluir ausencia.
3. **Que `registro` colisione con «registro» de logs/registros contables** en castellano y con
   `registry` de contenedores en inglés, haciendo el censo no limpiable ⇒ declarar `UNMEASURED`.
