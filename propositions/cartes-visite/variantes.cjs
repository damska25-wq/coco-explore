const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const html=fs.readFileSync('carte.html','utf8');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:344,height:231},deviceScaleFactor:2});
for(const v of ['A-sentier','B-rochers-maures','C-galets-voilier','D-criques-escalet']){
 fs.writeFileSync('tmp-var.html',html.replace('url(coco-recto.jpg)',`url(recto-${v}.jpg)`));
 await p.goto('file://'+path.resolve('tmp-var.html'));await p.waitForTimeout(400);
 await (await p.$('.page')).screenshot({path:`/tmp/claude-0/s/135656689010/scratchpad/var-${v}.png`});}
fs.unlinkSync('tmp-var.html');await b.close();})();
