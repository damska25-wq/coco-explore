const {chromium}=require('playwright');const fs=require('fs');
const HIDE='#nl-badge-frame,#cookie-banner,#back-to-top{display:none!important}';
(async()=>{const b=await chromium.launch();const c=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:2,geolocation:{latitude:43.1375,longitude:6.3700},permissions:['geolocation'],locale:'fr-FR'});
await c.addInitScript(()=>{try{localStorage.setItem('cookie-consent','refuse');localStorage.setItem('coco-cookies','refuse')}catch(e){}});
const p=await c.newPage();let sc='',n=0;
const scene=s=>{sc=s;n=0;fs.mkdirSync('sc/'+s,{recursive:true})};
const snap=async(k=1)=>{for(let i=0;i<k;i++)await p.screenshot({path:`sc/${sc}/f${String(n++).padStart(4,'0')}.jpg`,type:'jpeg',quality:90})};
const go=async u=>{await p.goto('https://cocoexplore.com'+u,{waitUntil:'networkidle',timeout:60000}).catch(()=>{});await p.addStyleTag({content:HIDE});await p.waitForTimeout(600)};
const scroll=async(px,steps,hold=0)=>{for(let i=0;i<steps;i++){await p.evaluate(d=>window.scrollBy(0,d),px/steps);await snap(1)}await snap(hold)};
const scrollTo=async(sel,off=90)=>{await p.evaluate(([s,o])=>{const e=document.querySelector(s);window.scrollTo(0,e.getBoundingClientRect().top+scrollY-o)},[sel,off])};
// 1 recherche
scene('s1');await go('/');await snap(12);
await p.click('#site-search-input');await snap(4);
for(const ch of 'plage cavalaire'){await p.keyboard.type(ch);await snap(2)}
await p.waitForTimeout(1200);await snap(22);
await p.click('#site-search-results a:has-text("Plage de Bonporteau")').catch(async()=>{await go('/fiche-bonporteau')});
await p.waitForLoadState('networkidle');await p.addStyleTag({content:HIDE});await p.waitForTimeout(800);
// 2 fiche
scene('s2');await snap(18);await scroll(700,40,22);await scroll(650,36,22);
// 3 proximite
scene('s3');await p.evaluate(()=>{const l=[...document.querySelectorAll('*')].find(e=>e.children.length==0&&/Vétérinaire le plus proche/.test(e.textContent));if(l)window.scrollTo(0,l.getBoundingClientRect().top+scrollY-300)});await p.waitForTimeout(300);await snap(30);
await p.evaluate(()=>window.scrollTo(0,0));await p.waitForTimeout(300);await snap(6);await p.click('#fav-toggle').catch(()=>{});await p.waitForTimeout(400);await snap(20);
// 4 autour
scene('s4');await go('/autour-de-moi');await snap(12);await p.click('#autour-btn');await p.waitForTimeout(2500);await snap(6);await scroll(700,30,15);await scroll(800,30,15);
// 5 ville
scene('s5');await go('/le-lavandou-avec-son-chien');await snap(14);await scroll(900,40,14);await scroll(900,40,14);
// 6 guides
scene('s6');await go('/guides');await snap(12);await scroll(1000,45,12);await scroll(1000,45,14);
// 7 favoris + installer
scene('s7');await go('/');await scrollTo('#mes-favoris');await p.waitForTimeout(500);await snap(26);await scrollTo('#installer');await p.waitForTimeout(400);await snap(26);
await b.close();})();
