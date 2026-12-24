import re, subprocess, sys
fails, checks = [], 0
def ck(cond, msg):
    global checks; checks += 1
    if not cond: fails.append(msg)

FILES = ['agents/top.md','agents/trending.md','repos/foundations.md','repos/trending.md',
         'verticals/solutions.md','intel/market.md','intel/trends.md','compose/patterns.md',
         'compose/predictions_pase68.md']
VOCAB = {'North America','EMEA','APAC','LATAM','Global'}
SEP = re.compile(r'^\|[\s\-|:]+\|\s*$')
HEADWORD = {'nombre','name','repo','repositorio','licencia','license','descripcion','descripción',
            'url','stars','★','forks','push','region','región','tbd','xxx','...','—','-'}

for f in FILES:
    L = open(f, encoding='utf-8').read().split('\n')
    ck(L[0] == '---', f'{f}: no abre con frontmatter')
    fm = dict(re.findall(r'^(\w+):\s*(.+)$', '\n'.join(L[1:4]), re.M))
    ck(fm.get('industry') == 'energy', f'{f}: industry={fm.get("industry")!r}')
    ck(fm.get('region') in VOCAB, f'{f}: region {fm.get("region")!r} fuera del vocabulario cerrado')
    ck(fm.get('updated') == '2026-12-24', f'{f}: updated={fm.get("updated")!r}')

    # REGLA REAL: (a) todo separador lleva >=1 fila de datos debajo;
    #             (b) ninguna fila EN POSICION DE DATO es una cabecera repetida.
    for i, l in enumerate(L):
        if not SEP.match(l): continue
        nxt = L[i+1] if i+1 < len(L) else ''
        ck(nxt.startswith('|') and not SEP.match(nxt),
           f'{f}:{i+2} tabla SIN fila de datos bajo el separador')
        j = i + 1
        while j < len(L) and L[j].startswith('|') and not SEP.match(L[j]):
            cells = [c.strip().strip('*`').lower() for c in L[j].strip('|').split('|')]
            cells = [c for c in cells if c]
            ck(not (len(cells) >= 2 and all(c in HEADWORD for c in cells)),
               f'{f}:{j+1} CABECERA publicada como dato: {L[j].strip()[:70]}')
            j += 1

for f, needle in [('agents/trending.md','pase 67'), ('agents/trending.md','pase 63'),
                  ('repos/trending.md','#441'), ('repos/trending.md','Pase 64'),
                  ('intel/trends.md','## T471'), ('intel/trends.md','## T45 '),
                  ('compose/patterns.md','Receta 259'), ('compose/patterns.md','Receta 1 ')]:
    ck(needle in open(f, encoding='utf-8').read(), f'{f}: PERDIO la historia {needle!r}')

def new_section(f, a, b):
    L = open(f, encoding='utf-8').read().split('\n')
    s = next(i for i,l in enumerate(L) if l.startswith(a))
    e = next((i for i,l in enumerate(L[s+1:], s+1) if l.startswith(b)), len(L))
    return L[s:e]
SEC = [('agents/top.md','## Pase 68','## Pase 67'),
       ('agents/trending.md','## 2026-12-24 — pase 68','## 2026-12-24 — pase 67'),
       ('repos/foundations.md','## Pase 68','## Pase 67'),
       ('repos/trending.md','## 🆕 Pase 68','## 🆕 Pase 67'),
       ('verticals/solutions.md','## Pase 68','## Pase 67'),
       ('compose/patterns.md','## Recetas del pase 68','## Recetas del pase 67')]
VERIF = {'diegonerii/Dados-Abertos-Setor-Eletrico-Brasileiro','Quantilica/aneel-fetcher',
 'luscaarmstrong1/mercado-livre-energia-simulador','paulomeneghelli/spirit-energy-platform',
 'alexmotaflows/notebook-pdc-ccee','CaioNepomuceno2/gd-hosting-capacity',
 'apache/ofbiz-framework','eclipse-volttron/volttron-core','TimeCopilot/timecopilot',
 'e2nIEE/pandapower','OpenSTEF/openstef','SuiteCRM/SuiteCRM','jettbrains/-L-'}
for f, a, b in SEC:
    L = new_section(f, a, b)
    slugs = {m.rstrip('/*`') for l in L for m in re.findall(r'https://github\.com/([^\s\)\|]+)', l)}
    if f == 'compose/patterns.md':
        # Las recetas se escriben en viñetas, no en tablas: lo exigible es que
        # NOMBREN piezas reales. (Defecto nº 5 que esta puerta atrapo: exigir
        # tabla a un fichero cuya convencion medida es la lista.)
        ck(len(slugs) >= 3, f'{f}: la seccion nueva nombra menos de 3 repos reales')
    else:
        ck(any(SEP.match(x) for x in L), f'{f}: la seccion nueva no tiene ninguna tabla')
    for l in L:
        for m in re.findall(r'https://github\.com/([^\s\)\|]+)', l):
            ck(m.rstrip('/') in VERIF, f'{f}: slug NO verificado por ls-remote: {m}')

rt = '\n'.join(new_section('repos/trending.md','## 🆕 Pase 68','## 🆕 Pase 67'))
nums = sorted({int(n) for n in re.findall(r'\*\*#(\d+)\*\*', rt)})
ck(nums == list(range(453, 467)), f'serie de ruido incompleta: {nums}')
pt = open('compose/patterns.md', encoding='utf-8').read()
for n in (260, 261, 262): ck(pt.count(f'## Receta {n} ') == 1, f'Receta {n} != 1 vez')
tr = open('intel/trends.md', encoding='utf-8').read()
for n in range(472, 478): ck(tr.count(f'## T{n} ') == 1, f'T{n} != 1 vez')
mk = open('intel/market.md', encoding='utf-8').read()
ck(mk.count('\n## Opportunities by region\n') == 1, 'ancla Opportunities duplicada/perdida')
for r in VOCAB: ck(mk.count(f'\n### {r}\n') == 1, f'### {r} != 1 vez')
ck(mk.count('#### 🆕 Pase 68 (2026-12-24)') == 5, 'faltan secciones de region del pase 68')
ck(subprocess.run(['cmp','-s','compose/predictions_pase68.md',
   '/tmp/claude-0/-home-user-globant-kb/a36b2e3e-2347-55ca-97bc-b8beeb83036b/scratchpad/envelope_pase68_outside_repo.md']).returncode == 0,
   'el sobre NO es identico a la copia fuera del repo')
ck(subprocess.run(['git','diff','--quiet','HEAD','--','compose/predictions_pase68.md']).returncode == 0,
   'el sobre fue modificado despues de sellar')

print(f'{checks} comprobaciones, {len(fails)} fallos')
for x in fails[:40]: print('  🔴', x)
sys.exit(1 if fails else 0)
