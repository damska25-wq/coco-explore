const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const c=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:2,geolocation:{latitude:43.1375,longitude:6.3700},permissions:['geolocation'],locale:'fr-FR'});
const p=await c.newPage();let n=0;const snap=async(k=1)=>{for(let i=0;i<k;i++)await p.screenshot({path:`site/f${String(n++).padStart(4,'0')}.jpg`,type:'jpeg',quality:88})};
const HIDE='#nl-badge-frame,#cookie-banner,#back-to-top,.cookie-banner{display:none!important}';
await p.goto('https://cocoexplore.com/parc-canin?autour=1',{waitUntil:'networkidle',timeout:60000}).catch(()=>{});
await p.addStyleTag({content:HIDE});await p.waitForTimeout(2500);
await snap(20);
const y=await p.evaluate(()=>{const e=[...document.querySelectorAll('h2')].find(e=>e.textContent.includes('plus proches'));return e?e.getBoundingClientRect().top+scrollY-90:600});
const y0=0;for(let i=1;i<=40;i++){const q=i/40,e=q<.5?2*q*q:1-Math.pow(-2*q+2,2)/2;await p.evaluate(v=>scrollTo(0,v),y0+(y-y0)*e);await snap(1)}
await p.waitForTimeout(1500);await snap(30);
for(let i=1;i<=30;i++){await p.evaluate(v=>scrollBy(0,v),12);await snap(1)}
await snap(20);
console.log('frames',n,'y',y);await b.close()})();
