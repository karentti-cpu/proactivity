// Renders the kit to one PDF per language and checks layout. node kitrender.js <dir>
const {chromium}=require('playwright'); const D=process.argv[2];
const NAME={he:"raiti-bach-chozka-he",fr:"j-ai-vu-une-force-en-toi-fr",en:"i-spotted-a-strength-en"};
(async()=>{ const b=await chromium.launch(); const p=await b.newPage({viewport:{width:900,height:1200}}); const errs=[]; p.on('pageerror',e=>errs.push(e.message));
for(const l of ['he','fr','en']){
  await p.goto('file://'+D+'/index.html#'+l); await p.evaluate(()=>document.fonts.ready); await p.waitForTimeout(700);
  const r=await p.evaluate(()=>({n:document.querySelectorAll('.page').length,
    over:[...document.querySelectorAll('.page > div')].map((d,i)=>d.scrollHeight>d.clientHeight+2?'p'+(i+1)+' '+d.scrollHeight+'/'+d.clientHeight:'').filter(Boolean),
    card:[...document.querySelectorAll('.card')].filter(c=>{ const t=c.querySelector('.txt'), h=c.querySelector('.hint'), e=c.querySelector('.emo'); return (h && t.getBoundingClientRect().bottom>h.getBoundingClientRect().top-2) || (e && e.getBoundingClientRect().top < c.querySelector('.strip').getBoundingClientRect().bottom) || c.scrollHeight>c.clientHeight+1 || (c.querySelector('.fit') && t.getBoundingClientRect().bottom>c.querySelector('.fit').getBoundingClientRect().top-2); }).map(c=>c.innerText.replace(/\s+/g,' ').slice(0,40)),
    wide:[...document.querySelectorAll('.ver,.mode,.box,.say div,.ob,.when,.strip,.txt,.fit')].filter(e=>e.scrollWidth>e.clientWidth+1).length}));
  console.log(l, 'pages',r.n,'overflow',JSON.stringify(r.over),'cards',JSON.stringify(r.card),'wide',r.wide);
  await p.emulateMedia({media:'print'}); await p.pdf({path:D+'/'+NAME[l]+'.pdf',format:'A4',printBackground:true,preferCSSPageSize:true}); await p.emulateMedia({media:'screen'});
  const pg=await p.$$('.page'); for(const i of [0,1,2,3,4,5,7,8,14]) await pg[i].screenshot({path:D+'/'+l+'-p'+(i+1)+'.png'});
}
console.log('errors',JSON.stringify(errs)); await b.close(); })();
