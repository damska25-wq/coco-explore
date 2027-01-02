// Fabrique les motifs PNG transparents (impression) et les aperçus sur t-shirt.
const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:2400,height:2400},deviceScaleFactor:2});
await p.goto('file://'+path.resolve('modele.html'));await p.waitForTimeout(500);
for(const kind of ['coeur','dos']) for(const tone of ['clair','fonce']){
 await p.evaluate(([k,t])=>build(k,t),[kind,tone]);await p.waitForTimeout(200);
 await (await p.$('#out')).screenshot({path:`motif-${kind}-tshirt-${tone}.png`,omitBackground:true});}
await b.close();})();
