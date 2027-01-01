# Recherche des établissements fermés dans le registre (recherche-entreprises.api.gouv.fr)
# Usage : python3 registre.py [limite]   -> écrit resultats.jsonl (reprise automatique)
import glob,re,json,sys,time,urllib.request,urllib.parse,unicodedata,os
D='propositions/fermetures-registre-2026-12/'
OUT=os.environ.get('OUT') or D+'resultats.jsonl'
done=set()
for P in {OUT, D+'resultats.jsonl'}:
    if os.path.exists(P):
        for l in open(P): done.add(json.loads(l)['fiche'])
def norm(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if unicodedata.category(c)!='Mn')
    return re.sub(r'[^a-z0-9]+',' ',s).strip()
STOP=set('le la les l de du des d et a au aux sur en chez hotel hôtel restaurant camping gite chambre chambres hotes pension canine toiletteur toilettage dogwash garde chien chiens pet sitter sarl sas spa'.split())
def name_of(title,tag):
    t=title.replace('&amp;','&')
    if ':' in t and re.match(r'(Toiletteur|Dogwash|Pension canine|Garde de chien|Pet-sitter)',t):
        n=t.split(':',1)[1].split(',')[0]
    else:
        n=t.split(',')[0].split(':')[0]
    n=re.sub(r'\(.*?\)','',n)
    return n.strip()
def api(q,dep):
    url='https://recherche-entreprises.api.gouv.fr/search?'+urllib.parse.urlencode({'q':q,'departement':dep,'per_page':5})
    for i in range(8):
        try:
            with urllib.request.urlopen(url,timeout=25) as r: return json.load(r)
        except Exception as e:
            time.sleep(15+i*15)
    return None
CATS=os.environ.get('CATS') or r'Restaurant|Hébergement|Hôtel|Camping|Gîte|Chambre|Toilet|Pension|Garde|Pet-sitter|Dogwash|Activit|Éducation|Club'
files=sorted(glob.glob('src/fiches/*.njk'))
lim=int(sys.argv[1]) if len(sys.argv)>1 else 10**9
n=0
with open(OUT,'a') as out:
    for f in files:
        if f in done: continue
        s=open(f).read()
        tag=(re.search(r'^tag: "?([^"\n]+)',s,re.M) or [None,''])[1]
        if not re.search(CATS,tag): continue
        title=(re.search(r'^title: ["\']?(.*?)["\']?$',s,re.M) or [None,''])[1]
        dep=(re.search(r'^departement: \["?(\w+)',s,re.M) or [None,''])[1]
        lieu=(re.search(r'^lieu: ["\']?([^"\'\n]+)',s,re.M) or [None,''])[1]
        if not dep or dep.startswith('97'): 
            if not dep: continue
        nm=name_of(title,tag)
        toks=[w for w in norm(nm).split() if w not in STOP and len(w)>2]
        if not toks: continue
        d=api(nm,dep); time.sleep(float(os.environ.get('PAUSE','6')))
        rec={'fiche':f,'nom':nm,'dep':dep,'lieu':lieu,'tag':tag}
        if d is None: rec['err']=1
        else:
            hits=[]
            for r in d.get('results',[]):
                full=norm(r.get('nom_complet','')+' '+' '.join(r.get('siege',{}).get('liste_enseignes') or []))
                if not all(t in full for t in toks): continue
                ets=r.get('matching_etablissements') or []
                com=norm(lieu.split('(')[0].split(',')[0])
                loc=[e for e in ets if com and com.split()[0] in norm(e.get('libelle_commune') or '')]
                hits.append({'nom':r.get('nom_complet'),'siren':r.get('siren'),'etat':r.get('etat_administratif'),
                  'loc':[(e.get('siret'),e.get('etat_administratif'),e.get('adresse'),e.get('date_fermeture')) for e in loc][:4],
                  'date_fermeture':r.get('date_fermeture')})
            rec['hits']=hits
        out.write(json.dumps(rec,ensure_ascii=False)+'\n'); out.flush()
        n+=1
        if n>=lim: break
print(n)
