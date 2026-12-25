const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+process.cwd()+'/reel.html');await p.waitForLoadState('networkidle');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);
const fps=30,T=6*3.2+3.4;let n=0;
for(let t=0;t<T;t+=1/fps){await p.evaluate(t=>render(t),t);await p.screenshot({path:`frames/f${String(n++).padStart(4,'0')}.jpg`,type:'jpeg',quality:92});}
console.log(n);await b.close()})();
