const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const k=process.argv[2];const T=JSON.parse(fs.readFileSync(k+'.json')).T;const only=process.argv[3]?process.argv[3].split(',').map(Number):null;
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+process.cwd()+'/'+k+'.html');await p.waitForLoadState('networkidle');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);
const out='fr_'+k;fs.mkdirSync(out,{recursive:true});let n=0;
for(let f=0;f<Math.round(T*30);f++){if(only&&!only.includes(f))continue;await p.evaluate(t=>render(t),f/30);await p.screenshot({path:`${out}/f${String(f).padStart(4,'0')}.jpg`,type:'jpeg',quality:90});n++}
console.log(k,n);await b.close()})();
