#!/bin/bash
# Usage : propositions/pilote-balades/save-lots.sh NNN [NNN...]
cd /home/user/coco-explore || exit 1
F=$(git status --porcelain | awk '{print $2}' | grep -E '\.njk$')
[ -z "$F" ] && { echo "rien à enregistrer"; exit 0; }
node propositions/pilote-sur-place/yamlcheck.mjs $F || { echo "YAML KO"; exit 1; }
git add -A src propositions/pilote-balades && git commit -q -m "Balades, ligne « Sur place » : lots $* [skip netlify]

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01CNDRKCRP5U5g7nFZ1PTf7j" && git push -q origin claude/github-connexion-otichf && echo "enregistré : lots $*"
