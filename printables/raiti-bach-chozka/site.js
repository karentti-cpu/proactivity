// Serves a site folder through Playwright routing and checks the kit pages; also writes the share images.
const {chromium}=require('playwright'); const fs=require('fs'), path=require('path');
const ROOT=process.argv[2], OG=process.argv[3]==='og';
const TYPES={'.html':'text/html; charset=utf-8','.pdf':'application/pdf','.jpg':'image/jpeg','.png':'image/png','.js':'text/javascript'};
(async()=>{ const b=await chromium.launch(); const c=await b.newContext({viewport:{width:390,height:844}});
await c.route('https://www.karenmor.com/**', r=>{ let u=new URL(r.request().url()).pathname; if(u.endsWith('/')) u+='index.html'; const f=path.join(ROOT,u);
  if(fs.existsSync(f)) return r.fulfill({status:200,contentType:TYPES[path.extname(f)]||'application/octet-stream',body:fs.readFileSync(f)}); return r.fulfill({status:404,body:'nf'}); });
const p=await c.newPage(); const errs=[]; p.on('pageerror',e=>errs.push(e.message));
for(const [l,u] of [['he','/kit/strengths/'],['fr','/kit/strengths/fr/'],['en','/kit/strengths/en/']]){
  await p.goto('https://www.karenmor.com'+u); await p.evaluate(()=>document.fonts.ready); await p.waitForTimeout(500);
  const r=await p.evaluate(()=>({lang:document.documentElement.lang, dir:document.dir, title:document.title, h1:document.getElementById('h1').textContent, pages:document.querySelectorAll('.page').length,
    cur:document.querySelector('.langs [aria-current=page]')?.textContent, dl:document.getElementById('dl').getAttribute('href'), og:document.querySelector('meta[property="og:image"]').content,
    wide:document.documentElement.scrollWidth>innerWidth, first:document.querySelector('.page .cov h2').textContent, more:document.getElementById('more').innerHTML, home:document.getElementById('home').getAttribute('href'), langs:[...document.querySelectorAll('.langs a')].map(a=>a.getAttribute('href')).join(' ')}));
  const pdf=await p.evaluate(async u=>{ const x=await fetch(u); return x.status+' '+x.headers.get('content-type'); }, r.dl);
  console.log(l, JSON.stringify(r), 'pdf', pdf);
  if(l==='he') await p.screenshot({path:__dirname+'/phone-he.png'});
}
if(OG){ const q=await b.newPage({viewport:{width:900,height:1200},deviceScaleFactor:1200/794});
  for(const [l,u] of [['he','/kit/strengths/'],['fr','/kit/strengths/fr/'],['en','/kit/strengths/en/']]){
    await q.route('https://www.karenmor.com/**', r=>{ let x=new URL(r.request().url()).pathname; if(x.endsWith('/')) x+='index.html'; const f=path.join(ROOT,x); return fs.existsSync(f)? r.fulfill({status:200,contentType:TYPES[path.extname(f)]||'',body:fs.readFileSync(f)}) : r.fulfill({status:404,body:''}); });
    await q.goto('https://www.karenmor.com'+u); await q.evaluate(()=>document.fonts.ready); await q.waitForTimeout(500);
    await q.evaluate(()=>{ document.querySelector('.top').style.display='none'; document.querySelectorAll('.page').forEach(p=>p.style.zoom=1); document.querySelector('.pages').style.padding='0'; });
    const box=await (await q.$('.page')).boundingBox();
    await q.screenshot({path:ROOT+'/kit/strengths/og-'+l+'.jpg',type:'jpeg',quality:88,clip:{x:box.x,y:box.y+8,width:794,height:418}}); }
}
console.log('errors',JSON.stringify(errs)); await b.close(); })();
