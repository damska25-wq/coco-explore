const {chromium}=require('playwright');const fs=require('fs');
const HIDE='#nl-badge-frame,#cookie-banner,#back-to-top{display:none!important}';
(async()=>{const b=await chromium.launch();const c=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:2,geolocation:{latitude:43.1375,longitude:6.3700},permissions:['geolocation'],locale:'fr-FR'});
const p=await c.newPage();let dir,n=0;
const scene=s=>{dir='sc/'+s;n=0;fs.mkdirSync(dir,{recursive:true})};
const snap=async(k=1)=>{for(let i=0;i<k;i++)await p.screenshot({path:`${dir}/f${String(n++).padStart(4,'0')}.jpg`,type:'jpeg',quality:90})};
const go=async u=>{await p.goto('https://cocoexplore.com'+u,{waitUntil:'networkidle',timeout:60000}).catch(()=>{});await p.addStyleTag({content:HIDE});await p.waitForTimeout(700)};
const yOf=async txt=>p.evaluate(t=>{const e=[...document.querySelectorAll('h1,h2,h3,summary')].find(e=>e.textContent.trim().startsWith(t));return e?e.getBoundingClientRect().top+scrollY:null},txt);
const glide=async(y,steps=30)=>{const y0=await p.evaluate(()=>scrollY);for(let i=1;i<=steps;i++){const q=i/steps,e=q<.5?2*q*q:1-Math.pow(-2*q+2,2)/2;await p.evaluate(v=>window.scrollTo(0,v),y0+(y-y0)*e);await snap(1)}};
const to=async(txt,off=110,steps=30)=>{const y=await yOf(txt);if(y==null){console.log('MISSING',txt);return}await glide(y-off,steps)};
const clickText=async t=>{const l=p.locator(`button:has-text("${t}")`).first();if(await l.count())await l.click().catch(()=>{});await p.waitForTimeout(2500)};
// R1 plages hiver
scene('r1a');await go('/plage-chien-hiver');await snap(55);await glide(500,25);await snap(20);
scene('r1b');await to('Var');await snap(50);await glide((await p.evaluate(()=>scrollY))+450,25);await snap(25);
const href=await p.evaluate(()=>{const h=[...document.querySelectorAll('h2,h3')].find(e=>e.textContent.trim().startsWith('Var'));let el=h;for(let i=0;i<40&&el;i++){el=el.nextElementSibling||el.parentElement.nextElementSibling;const a=el&&el.querySelector&&el.querySelector('a[href*="fiche"]');if(a)return a.getAttribute('href')}return null});console.log('R1 fiche',href);
scene('r1c');await go(href);await snap(40);await glide(560,30);await snap(45);
// R2 dogwash
scene('r2a');await go('/dogwash-chien');await snap(25);await clickText('Me localiser');await snap(10);await to('Les stations les plus proches',100,25);await snap(55);
scene('r2b');await to('Comment fonctionne un dogwash');await snap(45);await to('Combien coûte un dogwash');await snap(40);
scene('r2c');await go('/fiche-dogwash-washme-cavalaire-83').catch(()=>{});console.log('r2c url',p.url());await snap(35);await glide(560,30);await snap(45);
// R3 ski
scene('r3a');await go('/guide-stations-ski-chien');await snap(50);await glide(520,25);await snap(30);
scene('r3b');await to('Ce qui revient presque partout');await snap(50);await glide((await p.evaluate(()=>scrollY))+500,25);await snap(30);
scene('r3c');await to('Chamonix-Mont-Blanc');await snap(55);await glide((await p.evaluate(()=>scrollY))+450,25);await snap(30);
// R4 train
scene('r4a');await go('/guide-train-chien');await snap(50);await glide(520,25);await snap(30);
scene('r4b');await to('Combien coûte le billet');await snap(50);await glide((await p.evaluate(()=>scrollY))+480,25);await snap(30);
scene('r4c');await to('En TER : chaque région');await snap(50);await glide((await p.evaluate(()=>scrollY))+480,25);await snap(30);
await b.close()})();
