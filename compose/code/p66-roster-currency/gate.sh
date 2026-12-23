#!/usr/bin/env bash
# Pre-commit gate, pase 66. 64-L13: measuring the convention is not enough, ASSERT it.
cd /tmp/energy-kb; V=0; R=0
ok(){ echo "  VERDE $1"; V=$((V+1)); }
bad(){ echo "  ROJO  $1"; R=$((R+1)); }
FILES="agents/top.md agents/trending.md repos/foundations.md repos/trending.md verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md"

echo "== 1. FRONTMATTER: present, region in CLOSED vocabulary =="
for f in $FILES; do
  head -1 "$f" | grep -q '^---$' && ok "$f frontmatter opens" || bad "$f frontmatter missing"
  reg=$(sed -n '3p' "$f" | sed 's/^region: //')
  case "$reg" in "North America"|EMEA|APAC|LATAM|Global) ok "$f region='$reg' in vocabulary";; *) bad "$f region='$reg' NOT in closed vocabulary";; esac
  sed -n '2p' "$f" | grep -q '^industry: energy$' && ok "$f industry=energy" || bad "$f industry wrong"
done

echo "== 2. PREPEND ORDER, asserted per the convention each file ACTUALLY has =="
for f in agents/top.md agents/trending.md repos/foundations.md repos/trending.md verticals/solutions.md intel/market.md compose/patterns.md; do
  # compare the first SECTION HEADINGS, not any mention in prose
  a=$(grep -nE '^## .*([Pp]ase 66|pase 66)' "$f" | head -1 | cut -d: -f1)
  b=$(grep -nE '^## .*([Pp]ase 65|pase 65)' "$f" | grep -vE "^${a}:" | head -1 | cut -d: -f1)
  if [ -n "$a" ] && [ -n "$b" ] && [ "$a" -lt "$b" ]; then ok "$f heading 66@$a before 65@$b"; else bad "$f ORDER 66@$a 65@$b"; fi
done
# intel/trends.md: convention is the DESCENDING T series, newest at top
first=$(grep -oE '^## T[0-9]+' intel/trends.md | head -1 | grep -oE '[0-9]+')
maxT=$(grep -oE '^## T[0-9]+' intel/trends.md | grep -oE '[0-9]+' | sort -n | tail -1)
if [ "$first" = "461" ] && [ "$maxT" = "461" ]; then ok "intel/trends.md newest T on top and max both = T461"; else bad "intel/trends.md first=T$first max=T$maxT (expected 461/461)"; fi

echo "== 3. NO HEADER/EXAMPLE ROW PUBLISHED AS DATA (table body walk) =="
python3 - <<'PY'
import re,pathlib,sys
bad=0;chk=0
HEADERISH={'nombre','repo','licencia','agente','name','license','description','descripcion','star','estrellas','token','region','pieza','metrica','portador','candidato'}
for f in "agents/top.md agents/trending.md repos/foundations.md repos/trending.md verticals/solutions.md intel/market.md intel/trends.md compose/patterns.md".split():
    lines=pathlib.Path('/tmp/energy-kb/'+f).read_text().split('\n')
    inbody=False
    for i,l in enumerate(lines):
        if re.match(r'^\|[\s:\-|]+\|\s*$',l): inbody=True; continue
        if not l.startswith('|'): inbody=False; continue
        if inbody:
            chk+=1
            cells=[c.strip().strip('*`').lower() for c in l.strip('|').split('|')]
            if cells and all(c in HEADERISH or c=='' for c in cells) and any(c for c in cells):
                print(f"  ROJO  {f}:{i+1} body row looks like a HEADER: {l[:80]}"); bad+=1
print(f"  walked {chk} table body rows; header-shaped body rows: {bad}")
sys.exit(1 if bad else 0)
PY
[ $? -eq 0 ] && ok "no header row published as data" || bad "header row published as data"

echo "== 4. SERIES: duplicates INTRODUCED by this pass (red) vs INHERITED (reported) =="
dupcheck(){ # $1=file $2=regex $3=label $4=lo $5=hi
  intro=""; for n in $(seq "$4" "$5"); do
    pre=$(git show HEAD:"$1" | grep -cE "$(printf "$2" "$n")" || true)
    [ "$pre" != "0" ] && intro="$intro T$n"
  done
  inh=$(grep -ohE "$(printf "$2" '[0-9]+')" "$1" | grep -oE '[0-9]+' | sort | uniq -d | tr '\n' ' ')
  if [ -z "$intro" ]; then ok "$3: 0 duplicates INTRODUCED by pase 66"; else bad "$3: INTRODUCED duplicates:$intro"; fi
  [ -n "$inh" ] && echo "  NOTA  $3 duplicados HEREDADOS, pre-existentes y NO tocados: $inh" || true
}
dupcheck intel/trends.md '^## T%s ' 'T series' 452 461
d=$(grep -ohE '^\| `#[0-9]+`' repos/trending.md | grep -oE '[0-9]+' | sort | uniq -d | tr '\n' ' ')
[ -z "$d" ] && ok "noise series no duplicates (max $(grep -ohE '^\| `#[0-9]+`' repos/trending.md | grep -oE '[0-9]+' | sort -n | tail -1))" || bad "noise duplicates: $d"
d=$(grep -ohE '^## Receta [0-9]+' compose/patterns.md | grep -oE '[0-9]+' | sort | uniq -d | tr '\n' ' ')
[ -z "$d" ] && ok "receta series no duplicates (max $(grep -ohE '^## Receta [0-9]+' compose/patterns.md | grep -oE '[0-9]+'|sort -n|tail -1))" || bad "receta duplicates: $d"

echo "== 5. STRUCTURE: one Opportunities heading, five regional buckets =="
n=$(grep -c '^## Opportunities by region$' intel/market.md)
[ "$n" = "1" ] && ok "exactly 1 '## Opportunities by region'" || bad "found $n"
for r in "North America" "EMEA" "APAC" "LATAM" "Global"; do
  n=$(grep -c "^### $r\$" intel/market.md); [ "$n" = "1" ] && ok "bucket '### $r' x1" || bad "bucket '### $r' x$n"
done

echo "== 6. URL LIVENESS: every github URL in the new blocks was ls-remote verified =="
grep -ohE 'https://github\.com/[A-Za-z0-9._-]+/[A-Za-z0-9._-]+' /tmp/claude-0/-home-user-globant-kb/24d8da65-b542-55a9-b29f-44e5fd2407a7/scratchpad/p66/blocks/*.md \
 | sed 's#https://github.com/##' | sort -u > /tmp/g66_used.txt
sort -u /tmp/claude-0/-home-user-globant-kb/24d8da65-b542-55a9-b29f-44e5fd2407a7/scratchpad/p66/urls.txt > /tmp/g66_ver.txt
miss=$(comm -23 /tmp/g66_used.txt /tmp/g66_ver.txt | tr '\n' ' ')
[ -z "$miss" ] && ok "all $(wc -l < /tmp/g66_used.txt) cited repos are in the verified-alive set" || bad "UNVERIFIED URLs: $miss"

echo "== 7. NO DELETIONS (prepend-only) =="
del=$(git diff --numstat -- $FILES | awk '{s+=$2}END{print s+0}')
[ "$del" = "0" ] && ok "0 lines deleted across the 8 canonical files" || bad "$del lines deleted"

echo; echo "VERDE $V · ROJO $R"; [ "$R" = "0" ] || exit 1
