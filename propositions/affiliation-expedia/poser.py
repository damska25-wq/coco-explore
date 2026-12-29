import sys,re
slug,url,lien=sys.argv[1:4]
p=f'src/fiches/{slug}.njk'; s=open(p).read()
assert '\nreservation:' not in s.split('bodyHtml:')[0], 'déjà un bouton'
block=f'reservation:\n  partenaire: "Expedia"\n  url: "{url}"\n  lien: "{lien}"\n'
s=s.replace('\nbodyHtml: |','\n'+block+'bodyHtml: |',1)
open(p,'w').write(s); print('ok',slug)
