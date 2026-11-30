#!/bin/bash
# Usage : save-lots.sh 000 001 ... — enregistre (commit [skip netlify] + push) les fiches modifiées des lots donnés.
cd /home/user/coco-explore
files=""
for n in "$@"; do
  for s in $(cat propositions/pilote-sur-place/lots/sur-place-lot-$n.txt); do
    for f in src/fiches/$s.njk src/en/fiches/$s-en.njk; do
      [ -f "$f" ] || continue
      git diff --quiet -- "$f" || files="$files $f"
    done
  done
done
[ -z "$files" ] && { echo "rien à enregistrer"; exit 0; }
bad=0
for f in $files; do python3 -c "import yaml,sys;yaml.safe_load(open(sys.argv[1]).read().split('---')[1])" "$f" 2>/dev/null || { echo "YAML KO $f"; bad=1; }; done
[ $bad = 1 ] && exit 1
git add $files && git commit -q -m "Sur place : lots $* [skip netlify]

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01CNDRKCRP5U5g7nFZ1PTf7j" && git push -q origin claude/github-connexion-otichf 2>&1 | tail -1
echo "enregistré : $(echo $files | wc -w) fichiers"
