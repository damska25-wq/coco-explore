// Fabrique carte.html (QR code inséré), les PDF d'impression et les aperçus PNG.
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const qr=fs.readFileSync('qr.svg','utf8').replace(/<\?xml[^>]*>/,'').replace(/width="[^"]*" height="[^"]*"/,'');
fs.writeFileSync('carte.html',fs.readFileSync('carte-modele.html','utf8').replace('QRCODE',qr));
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:344,height:231},deviceScaleFactor:3});
const f='file://'+path.resolve('carte.html');
for(const [cls,suf] of [['','impression'],['guides','reperes']]){
 await p.goto(f);await p.evaluate(c=>document.body.className=c,cls);await p.waitForTimeout(500);
 await p.pdf({path:`carte-visite-coco-explore-${suf}.pdf`,width:'91mm',height:'61mm',printBackground:true});}
await p.goto(f);await p.waitForTimeout(500);
const pages=await p.$$('.page');
await pages[0].screenshot({path:'apercu-recto.png'});await pages[1].screenshot({path:'apercu-verso.png'});
await b.close();})();
