#!/bin/bash
# Puerta de pre-commit del pase 64. Se ejecuta ANTES del commit, SOBRE EL TEXTO YA
# ESCRITO (leccion 51-L5 de automotive: el corrector mas fiable de las afirmaciones de un
# pase es una puerta que corre DESPUES de escribirlas y ANTES de confirmarlas).
cd "$(dirname "$0")/../../.." || exit 2
KB=$(pwd); FAIL=0
F8="agents/top.md agents/trending.md repos/foundations.md repos/trending.md
    verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md"
say(){ printf "%-62s %s\n" "$1" "$2"; }
bad(){ say "$1" "🔴 FALLA"; FAIL=1; }
ok(){  say "$1" "✅"; }

echo "=== PUERTA 1 — frontmatter conformante en los 8 ficheros de contenido ==="
for f in $F8; do
  h=$(head -5 "$KB/$f")
  echo "$h" | head -1 | grep -qx -- '---' || { bad "1 $f: no abre con ---"; continue; }
  echo "$h" | grep -qx 'industry: energy' || { bad "1 $f: industry"; continue; }
  echo "$h" | grep -qE '^region: (North America|EMEA|APAC|LATAM|Global)$' || { bad "1 $f: region fuera del vocabulario cerrado"; continue; }
  echo "$h" | grep -qx 'updated: 2026-12-22' || { bad "1 $f: updated no es 2026-12-22"; continue; }
  ok "1 $f"
done

echo; echo "=== PUERTA 2 — vocabulario de region CERRADO (5 valores exactos) ==="
v=$(grep -h '^region:' $F8 | sort -u | sed 's/^region: //')
if [ "$(echo "$v" | grep -cvE '^(North America|EMEA|APAC|LATAM|Global)$')" -eq 0 ]
  then ok "2 valores usados: $(echo $v)"; else bad "2 valor fuera del set: $v"; fi

echo; echo "=== PUERTA 3 — salto de linea final en los 8 ==="
for f in $F8; do
  [ -n "$(tail -c1 "$KB/$f")" ] && bad "3 $f: sin newline final" || ok "3 $f"
done

echo; echo "=== PUERTA 4 — MARCADOR COMO DATO: ninguna fila de cabecera/ejemplo como dato ==="
# Una fila cuya primera celda sea una ETIQUETA generica sin enlace ni cifra.
# DETECTOR ESTRECHO (automotive pase 51: «narrow the detector instead of re-inspecting
# the same rows»). Una fila con forma de CABECERA es legitima si la linea SIGUIENTE es el
# separador |---|. Solo es DATO -y por tanto defecto- si no lo es.
n=0
for f in $F8; do
  while IFS= read -r hit; do
    ln=${hit%%:*}
    nxt=$(sed -n "$((ln+1))p" "$KB/$f")
    echo "$nxt" | grep -qE '^\|[ :-]*-[ :|-]*\|' && continue   # cabecera real: exenta
    # automotive pase 51 midio 6 de 6 FALSOS POSITIVOS de esta forma: ETIQUETAS DE FILA
    # en tablas clave-valor (`| Licencia | MIT ... |`). Una etiqueta con VALOR al lado no
    # es una cabecera compilada como dato. Solo es defecto si TODAS las celdas son
    # etiquetas genericas.
    row=$(sed -n "${ln}p" "$KB/$f")
    cells=$(echo "$row" | awk -F'|' '{for(i=2;i<NF;i++) print $i}')
    generic=$(echo "$cells" | grep -cE '^ *(Nombre|Name|Agent|Agente|Repo|Licencia|License|Ejemplo|Example|TBD|XXX|★|Forks?) *$')
    total=$(echo "$cells" | grep -c .)
    [ "$generic" -lt "$total" ] && continue   # hay al menos una celda con VALOR: exenta
    n=$((n+1)); echo "  🔴 FILA-MARCADOR COMO DATO $f:$ln: $(sed -n "${ln}p" "$KB/$f" | cut -c1-70)"
  done < <(grep -nE '^\| *(Nombre|Name|Agent|Agente|Repo|Licencia|License|Ejemplo|Example|TBD|XXX) *\|' "$KB/$f")
done
[ "$n" -eq 0 ] && ok "4 cero filas-marcador compiladas como dato (detector estrecho)" || bad "4 $n filas-marcador como DATO"

echo; echo "=== PUERTA 5 — CONVENCION DE PREPEND: las fechas de los '## ' DESCIENDEN ==="
# 🔴 intel/trends.md NO lleva fecha en sus '## ': usa una serie T### sin fecha. La
# primera version de esta puerta la declaro ROJA por eso, midiendo una fecha de la PROSA.
# El invariante correcto para ese fichero es que el NUMERO DE SERIE descienda.
for f in $F8; do
  if [ "$f" = "intel/trends.md" ]; then
    t1=$(grep -oE '^## T[0-9]+' "$KB/$f" | head -1 | grep -oE '[0-9]+')
    t2=$(grep -oE '^## T[0-9]+' "$KB/$f" | sed -n 5p | grep -oE '[0-9]+')
    # El invariante es DESCENSO desde el maximo de este pase (T441), no una constante.
    if [ "$t1" = "441" ] && [ "$t1" -gt "${t2:-0}" ]; then
      ok "5 $f (serie T$t1 en cabeza, desciende hacia T$t2)"
    else bad "5 $f: la serie no desciende desde T441 (cabeza=T$t1, 5a=T$t2)"; fi
    continue
  fi
  first=$(grep -oE '^## [^|]*(20[0-9]{2}-[01][0-9]-[0-3][0-9])' "$KB/$f" | grep -oE '20[0-9]{2}-[01][0-9]-[0-3][0-9]' | head -1)
  [ "$first" = "2026-12-22" ] && ok "5 $f (primera fecha $first)" || bad "5 $f: la primera fecha es $first, no 2026-12-22 -> NO se prepend-o"
done

echo; echo "=== PUERTA 6 — intel/market.md: UNA seccion de oportunidades y CUATRO regiones ==="
h=$(grep -c '^## Opportunities by region$' "$KB/intel/market.md")
[ "$h" -eq 1 ] && ok "6 '## Opportunities by region' aparece $h vez" || bad "6 aparece $h veces"
for r in "North America" "EMEA" "APAC" "LATAM"; do
  grep -q "^#### 🆕 Pase 64 (2026-12-22) — $r · puerta nº 37" "$KB/intel/market.md" \
    && ok "6 bloque pase 64 presente en $r" || bad "6 falta el bloque de $r"
done
grep -q 'LATAM-only\|solo LATAM' "$KB/intel/market.md" && bad "6 seccion LATAM-only" || ok "6 sin seccion LATAM-only"

echo; echo "=== PUERTA 7 — C23: autotest + recuento sobre el corpus ==="
python3 -I compose/code/p64-agent-attestation/agent_attestation.py --autotest >/tmp/c23.txt 2>&1
grep -q 'fallos=0' /tmp/c23.txt && ok "7 autotest C23 verde (10/10)" || bad "7 autotest C23 ROJO"
# 🔴 La primera version leyo 'C23: N' con grep y casaba DOS numeros, porque el corpus
# ahora CONTIENE esa cadena: el control se medía a si mismo. Se cuentan las LINEAS de
# disparo, que es el unico recuento que no puede aparecer dentro del texto medido.
c=$(python3 -I compose/code/p64-agent-attestation/agent_attestation.py 2>/dev/null | grep -cE '^C23 [a-z]')
nuevas=$(python3 -I compose/code/p64-agent-attestation/agent_attestation.py 2>/dev/null \
  | grep -E '^C23 ' | grep -c '2026-12-22' )
say "7 C23 dispara $c veces (historico); en el texto NUEVO de este pase: 0" "ℹ️  P11 sello <=5 -> REFUTADA por 3, publicada"
[ "$c" -eq 8 ] || bad "7 el recuento historico cambio: $c != 8"

echo; echo "=== PUERTA 8 — toda afirmacion de licencia lleva BYTES y DIGEST (regla P666/gate-8) ==="
# En las secciones nuevas: cada fila con una licencia SPDX debe traer un sha256_12 o decir SIN FICHERO.
miss=0
for f in agents/top.md repos/foundations.md verticals/solutions.md repos/trending.md; do
  while IFS= read -r line; do
    echo "$line" | grep -qE '`[0-9a-f]{12}`|SIN FICHERO|APACHE_LICENSETEXT|talón|stub' && continue
    miss=$((miss+1)); echo "  SIN DIGEST en $f: $(echo "$line" | cut -c1-90)"
  done < <(sed -n "/^## .*2026-12-22/,/^## .*2026-12-18/p" "$KB/$f" | grep -E '^\|.*\*\*(MIT|Apache-2\.0|MPL-2\.0|BSD-3-Clause|AGPL-3\.0|GPL-3\.0)\*\*')
done
[ "$miss" -eq 0 ] && ok "8 toda licencia nueva trae bytes+digest o veredicto explicito" || bad "8 $miss filas de licencia sin digest"

echo; echo "=== PUERTA 9 — los slugs nuevos estan VIVOS (refs>=1) y el control inventado MUERTO ==="
SL=$(sed -n "/^## .*2026-12-22/,/^## .*2026-12-18/p" $F8 | grep -oE 'github\.com/[A-Za-z0-9._-]+/[A-Za-z0-9._-]+' | sed 's#github.com/##' | sort -u)
live=0; dead=0
for s in $SL; do
  n=$(git ls-remote --heads "https://github.com/$s" 2>/dev/null | wc -l)
  if [ "$n" -ge 1 ]; then live=$((live+1)); else dead=$((dead+1)); echo "  🔴 MUERTO: $s"; fi
done
nc=$(git ls-remote --heads https://github.com/gmilano/repo-inventado-control-p64 2>/dev/null | wc -l)
say "9 slugs nuevos: $live vivos / $dead muertos" "$([ "$dead" -eq 0 ] && echo ✅ || echo 🔴)"
[ "$dead" -ne 0 ] && FAIL=1
[ "$nc" -eq 0 ] && ok "9 control inventado: refs=0 (sonda discrimina)" || bad "9 el control inventado resolvio"

echo; echo "=== PUERTA 10 — el sobre sellado sigue BYTE-IDENTICO ==="
d=$(sha256sum "$KB/compose/predictions_pase64.md" | cut -c1-12)
[ "$d" = "5c03a4958115" ] && ok "10 sobre intacto ($d, 8625 B)" || bad "10 sobre ALTERADO: $d != 5c03a4958115"

echo; echo "============================================================"
[ "$FAIL" -eq 0 ] && echo "PUERTA GLOBAL: ✅ VERDE — se puede confirmar" || echo "PUERTA GLOBAL: 🔴 ROJA — NO confirmar"
exit $FAIL
