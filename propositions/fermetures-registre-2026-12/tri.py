# Tri des résultats du registre : fiches dont l'entreprise trouvée semble fermée
import json,re,unicodedata
def norm(s):
    s=unicodedata.normalize('NFD',(s or '').lower()); s=''.join(c for c in s if unicodedata.category(c)!='Mn')
    return re.sub(r'[^a-z0-9]+',' ',s).strip()
seen={}
for l in open('propositions/fermetures-registre-2026-12/resultats.jsonl'):
    r=json.loads(l); seen[r['fiche']]=r
out=[]
for f,r in seen.items():
    hits=r.get('hits') or []
    if not hits: continue
    lieu=norm(r.get('lieu'))
    # établissements situés dans la commune de la fiche
    inloc=[]
    for h in hits:
        for siret,etat,adr,df in h.get('loc') or []:
            if lieu and lieu in norm(adr): inloc.append((h,siret,etat,adr,df))
    if not inloc: continue
    if any(e=='A' for _,_,e,_,_ in inloc): continue
    h,siret,etat,adr,df=inloc[0]
    out.append(f"{f.split('/')[-1][:-4]} | {r['nom']} ({r['lieu']}) | registre : {h['nom']} SIREN {h['siren']} entreprise {h['etat']} ; établissement {siret} {etat} {adr} {df or ''}")
print(len(seen),'fiches passées ;',len(out),'alertes')
print('\n'.join(out))
