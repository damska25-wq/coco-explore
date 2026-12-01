import fs from 'fs'; import yaml from 'js-yaml';
const files = process.argv.slice(2); let bad = 0;
for (const f of files) { const s = fs.readFileSync(f,'utf8'); const fm = s.split(/^---$/m)[1];
  try { yaml.load(fm); } catch (e) { bad++; console.log('KO', f, e.reason, e.mark && e.mark.line+1); } }
process.exit(bad?1:0);
