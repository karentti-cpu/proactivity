const {chromium}=require('playwright'); const D=process.argv[2];
(async()=>{ const b=await chromium.launch(); const p=await b.newPage({viewport:{width:900,height:1200}}); const errs=[]; p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://'+D+'/index.html'); await p.evaluate(()=>document.fonts.ready); await p.waitForTimeout(800);
console.log('pages', await p.evaluate(()=>document.querySelectorAll('.page').length), 'errors', JSON.stringify(errs));
// overflow check per page and per card text
console.log(await p.evaluate(()=>[...document.querySelectorAll('.page > div')].map((d,i)=>d.scrollHeight>d.clientHeight+2?'page'+(i+1)+' overflow '+d.scrollHeight+'/'+d.clientHeight:'').filter(Boolean).join('; ')||'no page overflow'));
console.log(await p.evaluate(()=>[...document.querySelectorAll('.card')].filter(c=>{ const t=c.querySelector('.txt'), h=c.querySelector('.hint'); return h && t.getBoundingClientRect().bottom > h.getBoundingClientRect().top-2; }).map(c=>c.innerText.slice(0,30)).join(' | ')||'no card overlap'));
await p.emulateMedia({media:'print'}); await p.pdf({path:D+'/bidaim-sheli.pdf',format:'A4',printBackground:true,preferCSSPageSize:true});
await p.emulateMedia({media:'screen'});
const pages=await p.$$('.page'); for(const i of [0,1,2,3,4,6,8]) await pages[i].screenshot({path:D+'/pv'+(i+1)+'.png'});
await b.close(); })();
