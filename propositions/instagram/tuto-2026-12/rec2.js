const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+process.cwd()+'/v2.html');await p.waitForLoadState('networkidle');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);
const only=process.argv[2]?process.argv[2].split(',').map(Number):null;
const fps=30,T=48;let n=0;require('fs').mkdirSync('fr2',{recursive:true});
for(let k=0;k<T*fps;k++){const t=k/fps;if(only&&!only.includes(k)){continue}await p.evaluate(t=>render(t),t);await p.screenshot({path:`fr2/f${String(k).padStart(4,'0')}.jpg`,type:'jpeg',quality:90});n++}
console.log(n);await b.close()})();
