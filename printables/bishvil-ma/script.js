<div class="pages" id="pages"></div>
<script>
{
const QR=QR_JSON, T=T_JSON, SIT=SIT_JSON, PATHS=PATHS_JSON, IND=IND_JSON, EX=EX_JSON;
const LI={he:1,fr:2,en:3};
const root=document.documentElement, BASE=root.dataset.base||'';
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const li=a=>'<ul>'+a.map(x=>'<li>'+esc(x)+'</li>').join('')+'</ul>';
const REQ={he:'/kit/meaning/request/',fr:'/kit/meaning/request/fr/',en:'/kit/meaning/request/en/'};
const page=(inner,no,t,lab)=>'<section class="page">'+inner+(no?'<div class="pgno">'+t.cutPg+' · '+lab+' · '+t.pg+' '+no+'</div>':'')+'</section>';
/* 12 leaves on the crown of the tree, numbered for the Together game */
const LEAVES=[[35,5],[50,3],[65,5],[21,27],[40,25],[60,25],[79,27],[14,50],[32,50],[50,50],[68,50],[86,50]];
function build(l){
  const t=T[l], L=LI[l];
  root.lang=l; root.dir=t.dir; if(!BASE) document.title=t.top;
  document.getElementById('h1').textContent=t.top; document.getElementById('hp').textContent=t.hp;
  ['he','fr','en'].forEach(k=>{ const a=document.getElementById('b-'+k); if(BASE) a.href=BASE+(k==='he'?'':k+'/'); if(k===l) a.setAttribute('aria-current','page'); else a.removeAttribute('aria-current'); });
  if(BASE){
    const acts=document.getElementById('acts'), dl=document.getElementById('dl'), home=document.getElementById('home'), more=document.getElementById('more');
    acts.hidden=false; dl.href=REQ[l]; dl.textContent=t.dl; document.getElementById('pr').textContent=t.pr;
    home.hidden=false; home.href={he:'/',fr:'/fr/',en:'/en/'}[l];
    more.hidden=false; more.innerHTML=esc(t.more)+' '+t.others.map(o=>'<a href="'+o[0]+'">'+esc(o[1])+'</a>').join(' · ');
  }
  const pathBox=(p,big)=>'<div class="pbox" style="--c:'+p[2]+'"><span class="pe">'+p[1]+'</span><b>'+esc(p[3][L-1])+'</b><p>'+esc(p[4][L-1])+'</p></div>';
  let h=page('<div class="cov"><div class="brand">'+t.brand+'</div><div class="wall" aria-hidden="true">🧭</div><h2>'+esc(t.name)+'</h2><p class="sub">'+esc(t.sub)+'</p>'+
    '<h3>'+t.inKit+'</h3>'+li(t.kit)+'<h3>'+t.versT+'</h3><div class="vers">'+t.vers.map((v,i)=>'<div class="ver v'+[1,2,4,5,3][i]+'"><b>'+esc(v[0]).replace(/(\d+–\d+)/,'<span class="nw">$1</span>')+'</b>'+esc(v[1])+'</div>').join('')+'</div>'+
    '<h3>'+t.printT+'</h3>'+li(t.print)+'<p class="foot">'+esc(t.foot)+'</p></div>');
  h+=page('<div class="bd"><h2>'+esc(t.bT)+'</h2><p class="tip">'+esc(t.bTip)+'</p>'+
    '<div class="two slots"><div><h4>'+t.slot1+'</h4><div class="slot"></div></div><div><h4>'+t.slot2+'</h4><div class="slot"></div></div></div>'+
    '<div class="tree"><div class="crown"></div><div class="trunk"></div>'+LEAVES.map((p,i)=>'<span class="leaf" style="inset-inline-start:'+p[0]+'%;top:'+p[1]+'%">'+(i+1)+'</span>').join('')+'</div>'+
    '<h4 class="pt">'+t.pathsT+'</h4><div class="paths">'+PATHS.map(p=>pathBox(p)).join('')+'</div></div>');
  h+=page('<div class="rules"><h2>'+t.how+'</h2><div class="abx" role="note" aria-label="'+esc(t.abT)+'">'+t.ab.map((x,i)=>'<p><b>'+esc(t.abL[i])+'</b> '+esc(x)+'</p>').join('')+'</div><p class="lead">'+esc(t.prep)+'</p><div class="box"><h4>'+t.turnT+'</h4>'+li(t.turn)+'</div>'+
    '<div class="modes">'+t.modes.map((m,i)=>'<div class="mode m'+(i+1)+'"><h4>'+m[0]+'</h4>'+m[1].map(p=>'<p>'+esc(p)+'</p>').join('')+'</div>').join('')+'</div>'+
    '<div class="box"><h4>'+t.allT+'</h4>'+li(t.all)+'</div><div class="two"><div class="box"><h4>'+t.youngT+'</h4>'+esc(t.young)+'</div><div class="box"><h4>'+t.teenT+'</h4>'+esc(t.teen)+'</div></div></div>');
  h+=page('<div class="guide"><h2>'+t.gT+'</h2><p class="lead">'+esc(t.gLead)+'</p><h3>'+t.whyT+'</h3>'+li(t.why)+'<h3>'+t.hardT+'</h3>'+li(t.hard)+
    '<h3>'+t.sayT+'</h3><div class="say">'+t.say.map(s=>'<div>'+esc(s)+'</div>').join('')+'</div><h3>'+t.afterT+'</h3>'+li(t.after)+
    '<div class="q"><svg viewBox="'+QR[l].vb+'" role="img" aria-label="QR">'+QR[l].p+'</svg><p>'+esc(t.qr)+'<br><span dir="ltr">karenmor.com/proacty</span></p></div></div>');
  let pg=4;
  const grid=(cards,lab)=>{ for(let p=0;p*9<cards.length;p++){ pg++; h+=page('<div class="grid">'+cards.slice(p*9,p*9+9).join('')+'</div>',pg,t,lab); } };
  const cards=[];
  for(let r=0;r<3;r++) PATHS.forEach(p=>cards.push('<div class="card pc" style="--c:'+p[2]+'"><div class="strip"><span>'+t.pathL+'</span><span aria-hidden="true">'+p[1]+'</span></div><div class="emo">'+p[1]+'</div><div class="pn">'+esc(p[3][L-1])+'</div><div class="txt">'+esc(p[4][L-1])+'</div><div class="fit"><b>'+t.youngQ+'</b> '+esc(p[5][L-1])+'</div></div>'));
  grid(cards,t.pathsPg);
  const cmp=[]; for(let i=0;i<9;i++) cmp.push('<div class="card cm"><div class="strip"><span>'+t.cmpT+'</span><span aria-hidden="true">🧭</span></div><div class="rows">'+PATHS.map(p=>'<div class="crow" style="--c:'+p[2]+'"><span class="pe2">'+p[1]+'</span><span>'+esc(p[3][L-1])+'</span><i></i></div>').join('')+'</div><div class="tk">'+t.task+'</div><i class="ln"></i><i class="ln"></i><div class="tk">'+t.when+'</div><i class="ln"></i></div>');
  grid(cmp,t.pathsPg);
  for(const k of ['a1','a2','a4','a5','a3']){
    const strip='<div class="strip"><span>'+t.lab[k]+'</span><span aria-hidden="true">🧭</span></div>';
    const cs=SIT[k].map((c,i)=>'<div class="card '+k+'">'+strip+'<div class="emo">'+c[0]+'</div><div class="txt">'+esc(c[L])+'</div>'+(IND.indexOf(k+':'+i)>=0?'<div class="fit ind">'+t.indirect+'</div>':'')+(()=>{ const e=EX[k][i], P=PATHS.find(p=>p[0]===e[0]); return '<div class="exm" style="--c:'+P[2]+'"><b>'+P[1]+' '+t.exL+' · '+esc(P[3][L-1])+'</b>'+esc(e[L])+'</div>'; })()+'</div>');
    for(let i=0;i<3;i++) cs.push('<div class="card blank '+k+'">'+strip+'<div class="txt">'+t.blank+'</div><div class="lines"><i></i><i></i><i></i><i></i></div></div>');
    grid(cs,t.lab[k]);
  }
  document.getElementById('pages').innerHTML=h;
  fit();
}
function fit(){ if(matchMedia('print').matches) return; const w=Math.min(1,(root.clientWidth-24)/794); document.querySelectorAll('.page').forEach(p=>p.style.zoom=w); }
const pick=()=>{ if(root.dataset.def) return root.dataset.def; const h=location.hash.slice(1); return T[h] ? h : 'he'; };
document.getElementById('pr').addEventListener('click',()=>{ try{ window.print(); }catch(e){} });
addEventListener('hashchange',()=>{ if(!root.dataset.def) build(pick()); });
addEventListener('resize',fit);
build(pick());
}
</script>
</body></html>
