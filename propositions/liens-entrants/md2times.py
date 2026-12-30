#!/usr/bin/env python3
"""Fabrique la page « mail en Times » à partir d'un fichier A-COPIER-*.md.
Usage : python3 md2times.py <fichier.md> <sortie.html> "<titre>"
Chaque section « ## » donne un mail ; chaque bloc ``` donne une case avec
un bouton « Copier » qui colle le texte en police Times (texte/html + texte brut).
Les libellés « Adresse : », « Objet : », « Texte : », « Numéro : » juste avant
un bloc servent de titre de case (sinon : Adresse, Objet, Texte dans l'ordre)."""
import sys, re, html
src, out, title = sys.argv[1], sys.argv[2], sys.argv[3]
md = open(src, encoding="utf-8").read()
secs = re.split(r"(?m)^## ", md)
mails = []
for sec in secs[1:]:
    head, _, body = sec.partition("\n")
    boxes = []; label = None; lines = body.split("\n"); i = 0
    while i < len(lines):
        l = lines[i]
        m = re.match(r"^\s*(Adresse|Objet|Texte|Numéro|Message)\s*:\s*$", l)
        if m: label = m.group(1); i += 1; continue
        if l.strip().startswith("```"):
            j = i + 1; buf = []
            while j < len(lines) and not lines[j].strip().startswith("```"): buf.append(lines[j]); j += 1
            default = ["Adresse", "Objet", "Texte"][len(boxes)] if len(boxes) < 3 else "Texte"
            boxes.append((label or default, "\n".join(buf))); label = None; i = j + 1; continue
        i += 1
    if boxes: mails.append((head.strip(), boxes))
def para(t):
    return "".join("<p>" + "<br>".join(html.escape(x) for x in p.split("\n")) + "</p>" for p in re.split(r"\n\s*\n", t.strip()))
parts = []
n = 0
for h, boxes in mails:
    parts.append(f'<section class="mail"><h2>{html.escape(h)}</h2>')
    for lab, t in boxes:
        n += 1
        parts.append(f'<div class="case"><div class="top"><span class="lab">{html.escape(lab)}</span><button data-i="{n}">Copier</button></div><div class="txt" id="t{n}">{para(t)}</div></div>')
    parts.append("</section>")
page = f'''<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title>
<style>
:root{{color-scheme:light}}body{{background:#f4f1ea;color:#000;margin:0;font-family:-apple-system,system-ui,sans-serif}}
main{{max-width:720px;margin:0 auto;padding:18px}}h1{{font-size:20px;margin:6px 0 14px}}h2{{font-size:16px;margin:22px 0 8px;color:#7a3a24}}
.case{{background:#fff;border:1px solid #ddd;border-radius:12px;margin:0 0 12px;overflow:hidden}}
.top{{display:flex;justify-content:space-between;align-items:center;padding:8px 12px;background:#faf7f2;border-bottom:1px solid #eee}}
.lab{{font-weight:700;font-size:14px;color:#555}}button{{background:#BE5B3B;color:#fff;border:0;border-radius:20px;padding:8px 16px;font-size:15px;font-weight:700}}
button.ok{{background:#3c5943}}.txt{{font-family:"Times New Roman",Times,serif;font-size:16px;line-height:1.4;padding:12px 14px;white-space:normal}}.txt p{{margin:0 0 1em}}.txt p:last-child{{margin:0}}
</style></head><body><main><h1>{html.escape(title)}</h1>
{"".join(parts)}
</main><script>
document.querySelectorAll('button[data-i]').forEach(b=>b.addEventListener('click',async()=>{{
 const el=document.getElementById('t'+b.dataset.i);
 const h='<div style="font-family:Times New Roman,Times,serif;font-size:16px">'+el.innerHTML+'</div>';
 const t=el.innerText;
 try{{await navigator.clipboard.write([new ClipboardItem({{'text/html':new Blob([h],{{type:'text/html'}}),'text/plain':new Blob([t],{{type:'text/plain'}})}})]);}}
 catch(e){{try{{await navigator.clipboard.writeText(t)}}catch(e2){{const r=document.createRange();r.selectNodeContents(el);const s=getSelection();s.removeAllRanges();s.addRange(r);document.execCommand('copy');s.removeAllRanges()}}}}
 b.textContent='Copié !';b.classList.add('ok');setTimeout(()=>{{b.textContent='Copier';b.classList.remove('ok')}},1800);
}}));
</script></body></html>'''
open(out, "w", encoding="utf-8").write(page)
print(n, "cases")
