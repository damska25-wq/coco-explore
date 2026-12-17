#!/bin/bash
# Usage : save-lots.sh NNN [NNN…] — contrôle YAML des fiches modifiées, commit [skip netlify], push
cd /home/user/coco-explore
M=$(git status --porcelain src | awk '{print $2}' | grep '\.njk$')
[ -n "$M" ] && { node propositions/pilote-sur-place/yamlcheck.mjs $M || exit 1; }
git add -A src propositions/affiliation-camping-and-co
git commit -qm "Camping and Co : boutons de réservation, lots $* [skip netlify]

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01CNDRKCRP5U5g7nFZ1PTf7j" && git push -q origin claude/github-connexion-otichf && echo "saved $*"
