#!/usr/bin/env bash
# p65-roster-schema — puerta nº 38. Auditoria del pase 65 (energy).
# Hereda el espiritu de C23 (p64) y anade C24.
# REGLA DE LA CASA (automotive C10, education C10c): toda puerta necesita CONTROL POSITIVO,
# porque una puerta que ya no puede fallar es peor que ninguna puerta.
set -u
cd "$(dirname "$0")/../../.." || exit 2
PASS=0; FAIL=0
ok(){ printf "  ✅ %s\n" "$1"; PASS=$((PASS+1)); }
ko(){ printf "  ❌ %s\n" "$1"; FAIL=$((FAIL+1)); }
FILES="agents/top.md agents/trending.md repos/foundations.md repos/trending.md verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md"
TMP=$(mktemp -d); trap 'rm -rf "$TMP"' EXIT
EX="$TMP/p65.txt"

echo "== C0 EXTRACCION ANCLADA (65-L7) + ASERCION DE TAMANO =="
if python3 -I compose/code/p65-roster-schema/extract_p65.py "$EX"; then
  PASS=$((PASS+14))
else
  ko "extractor fallo -> el resto de la auditoria mediria pases ajenos"; FAIL=$((FAIL+1)); exit 1
fi

echo "== C1 frontmatter: region en VOCABULARIO CERRADO, updated al dia =="
for f in $FILES; do
  r=$(sed -n 's/^region: //p' "$f" | head -1); u=$(sed -n 's/^updated: //p' "$f" | head -1)
  case "$r" in "North America"|"EMEA"|"APAC"|"LATAM"|"Global") : ;; *) ko "$f: region fuera de vocabulario: '$r'"; continue ;; esac
  [ "$u" = "2026-12-23" ] && ok "$f: region='$r' updated=$u" || ko "$f: updated='$u' != 2026-12-23"
done

echo "== C2 market.md: las CINCO regiones canonicas, presentes y unicas =="
for reg in "North America" "EMEA" "APAC" "LATAM" "Global"; do
  n=$(grep -cE "^### ${reg}$" intel/market.md)
  [ "$n" -eq 1 ] && ok "### $reg (1)" || ko "### $reg aparece $n veces"
done
[ "$(grep -cE '^## Opportunities by region$' intel/market.md)" -eq 1 ] && ok "## Opportunities by region unica" || ko "## Opportunities by region no unica"

echo "== C3 cada bloque regional del pase 65 cae DENTRO del span de SU region =="
if python3 - <<'PY'
import io,sys
L=io.open('intel/market.md',encoding='utf-8').read().split('\n')
regs=["North America","EMEA","APAC","LATAM","Global"]
st={r:i for i,l in enumerate(L) for r in regs if l=="### "+r}
order=sorted((st[r],r) for r in regs); bad=0
end_global=next(j for j,l in enumerate(L) if l.startswith('## Posicionamiento Globant'))
for k,(i,r) in enumerate(order):
    e=order[k+1][0] if k+1<len(order) else end_global
    h=[j for j in range(i,e) if L[j].startswith('#### 🆕 Pase 65 (2026-12-23) — '+r+' ·')]
    print("  %s bloque p65 de %-13s %s"%("✅" if len(h)==1 else "❌",r,
          "dentro de su span (L%d en [%d,%d))"%(h[0]+1,i+1,e+1) if len(h)==1 else "%d hits"%len(h)))
    bad+= len(h)!=1
j,e=st['LATAM'],st['Global']
intr=[k for k in range(j,e) if L[k].startswith('#### 🆕 Pase 65 (2026-12-23) — EMEA')]
print("  ✅ control negativo: 0 bloques EMEA en el span LATAM" if not intr else "  ❌ control negativo DISPARA")
sys.exit(1 if bad or intr else 0)
PY
then PASS=$((PASS+6)); else FAIL=$((FAIL+1)); fi

echo "== C4 CABECERA DE TABLA SIN SEPARADOR (fila de cabecera compilada como DATO) =="
# La regla de la flota NO prohibe cabeceras: prohibe cabeceras que quedan como dato.
# Una cabecera legitima va seguida de una fila separadora |---|---|.
chk_hdr(){ python3 - "$1" <<'PY'
import io,re,sys
L=io.open(sys.argv[1],encoding='utf-8').read().split('\n')
hdr=re.compile(r'^\| *(Nombre|Name|Repo|Licencia|License|Descripci[oó]n|Token|Regi[oó]n) *\|',re.I)
sep=re.compile(r'^\|[\s:|-]+\|$')
bad=[i+1 for i,l in enumerate(L) if hdr.match(l) and not (i+1<len(L) and sep.match(L[i+1]))]
print(len(bad)); print(','.join(map(str,bad[:5])))
PY
}
read -r N LINES <<< "$(chk_hdr "$EX" | tr '\n' ' ')"
[ "$N" -eq 0 ] && ok "C4: 0 cabeceras sin separador en 789 lineas del pase 65" || ko "C4: $N cabeceras sin separador (lineas $LINES)"
printf '| Nombre | Repo | Licencia |\ndato suelto\n' > "$TMP/plant.txt"
read -r P _ <<< "$(chk_hdr "$TMP/plant.txt" | tr '\n' ' ')"
[ "$P" -ge 1 ] && ok "C4b control POSITIVO dispara sobre cabecera plantada sin separador (=$P)" || ko "C4b control POSITIVO NO DISPARA -> C4 no puede fallar"
printf '| Repo | Licencia | ★ |\n|---|---|---|\n| a/b | MIT | 5 |\n' > "$TMP/legit.txt"
read -r Ng _ <<< "$(chk_hdr "$TMP/legit.txt" | tr '\n' ' ')"
[ "$Ng" -eq 0 ] && ok "C4c control NEGATIVO no dispara sobre cabecera CON separador" || ko "C4c control NEGATIVO dispara (falso positivo)"

echo "== C24 (NUEVO) CONCESION SIN ANCLA DE FRASE =="
# Toda fila de tabla de ESTE pase que adjudique una licencia a un REPO (la fila lleva un
# enlace github.com) debe citar el ancla: concesion / frase / RENUNCIA. Nunca el nombre solo.
adj(){ grep -E '^\|.*github\.com.*\*\*(MIT|Apache-2\.0|CC0-1\.0|BSD[- ]3)' "$1" | wc -l; }
anc(){ grep -E '^\|.*github\.com.*\*\*(MIT|Apache-2\.0|CC0-1\.0|BSD[- ]3)' "$1" | grep -ciE 'concesi|frase|RENUNCIA'; }
A=$(adj "$EX"); B=$(anc "$EX")
[ "$A" -gt 0 ] && [ "$A" -eq "$B" ] && ok "C24: $B/$A adjudicaciones sobre repo citan el ancla de frase" || ko "C24: solo $B de $A citan el ancla"
printf '| [x/y](https://github.com/x/y) | **MIT** | 5 | sin ancla |\n' > "$TMP/na.txt"
[ "$(adj "$TMP/na.txt")" -eq 1 ] && [ "$(anc "$TMP/na.txt")" -eq 0 ] && ok "C24b control POSITIVO dispara (adjudica por nombre, 0 anclas)" || ko "C24b control POSITIVO NO DISPARA -> C24 no puede fallar"
printf '| [x/y](https://github.com/x/y) | **MIT** (concesión `1`) | 5 | con ancla |\n' > "$TMP/si.txt"
[ "$(anc "$TMP/si.txt")" -eq 1 ] && ok "C24c control NEGATIVO no dispara sobre fila anclada" || ko "C24c control NEGATIVO dispara"

echo "== C5 series del pase: ruido #417-#426, recetas 251-253, tendencias T442-T451 =="
grep -q '`#417`–`#426`' repos/trending.md && ok "serie de ruido #417-#426 declarada" || ko "serie de ruido ausente"
for n in 251 252 253; do grep -qE "^## Receta $n — " compose/patterns.md && ok "Receta $n" || ko "falta Receta $n"; done
for n in $(seq 442 451); do grep -qE "^## T$n — " intel/trends.md && ok "T$n" || ko "falta T$n"; done
if python3 - <<'PY'
import io,sys
v=[int(l[4:].split(' ')[0]) for l in io.open('intel/trends.md',encoding='utf-8') if l.startswith('## T')]
t=v[:11]; good=all(a>b for a,b in zip(t,t[1:]))
print(("  ✅ bloque de cabeza DESCENDENTE: %s…"%t[:4]) if good else ("  ❌ cabeza NO descendente: %s"%t[:6]))
sys.exit(0 if good else 1)
PY
then PASS=$((PASS+1)); else FAIL=$((FAIL+1)); fi

echo "== C6 toda URL de github.com del pase esta VIVA (doble canal ya corrido) =="
mapfile -t U < <(grep -ohE 'https://github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+' "$EX" | sed 's#https://github.com/##' | sort -u)
for s in "${U[@]}"; do
  git ls-remote "https://github.com/$s" HEAD >/dev/null 2>&1 && ok "viva $s" || ko "MUERTA $s"
done
git ls-remote "https://github.com/gmilano/repo-inventado-control-p65" HEAD >/dev/null 2>&1 \
  && ko "control negativo de URL NO dispara" || ok "control negativo de URL dispara (repo inventado sin HEAD)"

echo
echo "================  VERDE $PASS  ·  ROJO $FAIL  ================"
[ "$FAIL" -eq 0 ] || exit 1
