# Classe les fiches d'hébergement par type (hôtel, camping, gîte/chambre d'hôtes, autre)
# et relève les étoiles quand elles sont écrites clairement. Sortie : src/_data/hebFiltres.json
import glob, re, json, collections, os
out = {}; doute = []; c = collections.Counter(); cs = collections.Counter()
W = r"(?:[ée]toiles?)"
NUM = {'une':1,'deux':2,'trois':3,'quatre':4,'cinq':5}
def typ(slug, tag, title, h1):
    txt = ' '.join([tag, title, h1]).lower(); s = slug.lower()
    tg = tag.lower()
    if tg.startswith(('hôtel','hotel')) and not re.search(r"appart|r[ée]sidence", tg): return 'hotel'
    if re.search(r"camping|huttopia|siblu|yelloh|flower|sandaya|capfun|glamping|aire naturelle|camp du domaine", txt) or s.startswith('camping-'):
        return 'camping'
    if re.search(r"g[îi]te|chambres? d.h[ôo]tes?|maison d.h[ôo]tes?|meubl[ée] de tourisme|location saisonni|cabane|roulotte|yourte|chalets?\b|cottage|ferme|appartement|maison de vacances|bungalows?|domaine .* g[îi]tes", txt) or s.startswith(('gite-','chambre-')):
        return 'gite'
    if re.search(r"h[ôo]tel (&|et) r[ée]sidence", txt): return 'hotel'
    if re.search(r"r[ée]sidence|village vacances|club vacances|azureva|vvf|belambra|village de vacances|appart|aparthotel|centre de vacances", txt):
        return 'autre'
    if re.search(r"h[ôo]tel|auberge|logis|relais|ibis|campanile|kyriad|b&b|best western|mercure|novotel|premi[èe]re classe|inn\b|lodge|palace|manoir|ch[âa]teau|cerise|oceania|hostellerie|mama shelter|golden tulip|baumani|ducs de savoie|four seasons|resort|spa\b|h[ôo]tellerie", txt) or s.startswith(('hotel-','brit-hotel','bw-','bb-')):
        return 'hotel'
    return 'autre'
def stars(text):
    vals = set()
    for m in re.finditer(r"(\d)\s*"+W, text): vals.add(int(m.group(1)))
    for m in re.finditer(r"\b(une|deux|trois|quatre|cinq)\s+"+W, text, re.I): vals.add(NUM[m.group(1).lower()])
    for m in re.finditer(r"(\d)\s*\*", text): vals.add(int(m.group(1)))
    for m in re.finditer(r"[A-Za-zÀ-ÿ\)](\*{2,5})(?![*\w])", text): vals.add(len(m.group(1)))
    vals = {v for v in vals if 1 <= v <= 5}
    return vals.pop() if len(vals) == 1 else (None if not vals else 'X')
for f in sorted(glob.glob('src/fiches/*.njk')):
    s = open(f).read()
    if 'breadcrumbCatId: "hebergements"' not in s: continue
    slug = os.path.basename(f)[:-4]
    g = lambda k: (re.search(r'^%s: "(.*)"' % k, s, re.M) or [None, ''])[1]
    t = typ(slug, g('tag'), g('title'), g('h1'))
    head = s.split('bodyHtml:')[0]
    st = None
    if t in ('hotel', 'camping'):
        st = stars(head) or stars(s)
        if st == 'X': doute.append(f"{slug} : étoiles contradictoires"); st = None
    out[slug] = {'t': t} | ({'s': st} if st else {})
    c[t] += 1
    if st: cs[(t, st)] += 1
    if t == 'autre': doute.append(f"{slug} : type non reconnu ({g('tag')} | {g('title')[:80]})")
# Corrections relues à la main (corrections.txt : slug|type|étoiles ; « aucun » = page de synthèse, sans type)
for l in open('propositions/filtres-hebergements/corrections.txt'):
    l = l.strip()
    if not l or l.startswith('#'): continue
    sl, t, st = (l.split('|') + ['', ''])[:3]
    if sl not in out: continue
    if t == 'aucun': out.pop(sl); continue
    out[sl] = {'t': t} | ({'s': int(st)} if st else {})
doute = [d for d in doute if d.split(' : ')[0] not in {l.split('|')[0] for l in open('propositions/filtres-hebergements/corrections.txt') if '|' in l}]
c = collections.Counter(v['t'] for v in out.values()); cs = collections.Counter((v['t'], v.get('s')) for v in out.values() if v.get('s'))
json.dump(out, open('data/hebFiltres.json', 'w'), ensure_ascii=False, separators=(',', ':'))
open('propositions/filtres-hebergements/DOUTES.txt', 'w').write('\n'.join(doute) + '\n')
print(len(out), dict(c)); print(sorted(cs.items())); print(len(doute), 'doutes')
