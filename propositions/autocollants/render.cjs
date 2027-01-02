// Fabrique les PDF d'impression (un par modèle), les PDF avec repères et les aperçus PNG.
const {chromium}=require('playwright');const path=require('path');
const M={A:['64mm','64mm','rond-logo'],B:['64mm','64mm','rond-photo-coco'],C:['84mm','44mm','rectangle-voiture']};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:360,height:900},deviceScaleFactor:3});
const f='file://'+path.resolve('modele.html');
for(const [id,[w,h,n]] of Object.entries(M)){
 for(const [cls,suf] of [['','impression'],['guides','reperes']]){
  await p.goto(f);
  await p.evaluate(([id,cls])=>{document.body.className=cls;document.querySelectorAll('.s').forEach(e=>{if(e.id!==id)e.remove();else e.style.margin='0'});},[id,cls]);
  await p.waitForTimeout(400);
  await p.pdf({path:`autocollant-${n}-${suf}.pdf`,width:w,height:h,printBackground:true,pageRanges:'1'});}
 await p.goto(f);await p.waitForTimeout(400);
 await (await p.$('#'+id)).screenshot({path:`apercu-${n}.png`,omitBackground:true});}
await b.close();})();
