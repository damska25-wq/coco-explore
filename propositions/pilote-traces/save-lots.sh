#!/bin/bash
# usage: save-lots.sh 001 002 003
cd /home/user/coco-explore
FILES=""
for n in "$@"; do for f in $(cat propositions/pilote-traces/lots/tr-lot-$n.txt); do FILES="$FILES $f"; s=$(basename $f .njk); [ -f src/en/fiches/$s-en.njk ] && FILES="$FILES src/en/fiches/$s-en.njk"; done; done
node propositions/pilote-sur-place/yamlcheck.mjs $FILES || exit 1
NODE_OPTIONS=--max-old-space-size=4096 npx @11ty/eleventy --quiet 2>&1 | grep -i error && exit 1
node scripts/check-site.mjs | tail -1 | grep -q "OK" || { node scripts/check-site.mjs | tail -5; exit 1; }
git add $FILES && git commit -qm "Tracés officiels des balades : lots $* [skip netlify]

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01CNDRKCRP5U5g7nFZ1PTf7j" && echo "saved $* ($(git diff HEAD~1 --stat | tail -1))"
