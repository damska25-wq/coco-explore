#!/bin/bash
# Usage : propositions/tutoiement/check-lots.sh 00 01 02 ...
cd /home/user/coco-explore
for n in "$@"; do cat propositions/tutoiement/lots/tu-lot-$n.txt; done > /tmp/tu-files.txt
for f in $(cat /tmp/tu-files.txt); do node propositions/pilote-sur-place/yamlcheck.mjs $f || echo "YAML KO $f"; done
python3 - <<'PY'
import re,subprocess
fs=open('/tmp/tu-files.txt').read().split()
def clean(s):
    t=re.sub(r'<h3>Sources</h3>.*?</div>','',s,flags=re.S); t=re.sub(r'https?://\S+','',t); t=re.sub(r'href="[^"]*"','',t); t=re.sub(r'«[^»]*»','',t); t=re.sub(r'“[^”]*”','',t)
    t=re.sub(r'(?i)rendez-vous|Vos 4 pattes|Animaux et Vous|vous deux|l\'un de vous','',t)
    return re.sub(r'^\s*-?\s*label:.*$','',t,flags=re.M)
rest=0;changed=0;bad=[]
for f in fs:
    t=clean(open(f).read())
    for m in re.finditer(r"[^.>\n]{0,60}\b(vous|votre|vos)\b[^.<\n]{0,30}",t,flags=re.I):
        rest+=1; print('RESTE',f.split('/')[-1][:45],'|',m.group(0).strip()[:110])
    d=subprocess.run(['git','diff','--numstat','--',f],capture_output=True,text=True).stdout.split()
    if d: changed+=1
    # lignes supprimées sans vouvoiement = modification suspecte
    diff=subprocess.run(['git','diff','-U0','--',f],capture_output=True,text=True).stdout
    for l in diff.splitlines():
        if l.startswith('-') and not l.startswith('---') and not re.search(r'(?i)\b(vous|votre|vos)\b|ez\b',l): bad.append((f,l[:120]))
print('fiches modifiées',changed,'/',len(fs),'; restes',rest,'; lignes suspectes',len(bad))
for f,l in bad[:20]: print('SUSPECT',f.split('/')[-1][:45],'|',l)
PY
