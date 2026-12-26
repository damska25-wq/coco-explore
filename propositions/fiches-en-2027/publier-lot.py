#!/usr/bin/env python3
"""Publie un lot de fiches EN du stock : copie dans src/en/fiches/ et ajoute altLangUrl à la fiche FR.
Usage : python3 propositions/fiches-en-2027/publier-lot.py <liste « fichier EN|fichier FR »> [racine du site]"""
import sys, os, re, shutil
liste, root = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else '.')
n = 0
for line in open(liste):
    line = line.strip()
    if not line: continue
    en, fr = line.split('|')[:2]
    en_src = os.path.join('.', en); fr_path = os.path.join(root, fr)
    dest = os.path.join(root, 'src/en/fiches', os.path.basename(en))
    s = open(en_src).read()
    m = re.search(r'^permalinkPath: "?(en/[^"\n]+?)(\.html)?"?$', s, re.M)
    if not m: print('permalinkPath EN introuvable :', en); continue
    alt = m.group(1)
    f = open(fr_path).read()
    if re.search(r'^altLangUrl:', f, re.M):
        print('altLangUrl déjà présent :', fr); continue
    f = re.sub(r'^(permalinkPath: .*)$', r'\1\naltLangUrl: "' + alt + '"', f, count=1, flags=re.M)
    open(fr_path, 'w').write(f)
    shutil.copy(en_src, dest); n += 1
print(n, 'fiches EN publiées')
