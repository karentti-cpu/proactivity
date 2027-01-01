<div class="pages" id="pages"></div>
<script>
{
const QR=QR_JSON, T=T_JSON, Q=Q_JSON, TASK=TASK_JSON;
const LI={he:1,fr:2,en:3};
const root=document.documentElement, BASE=root.dataset.base||'';
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const li=a=>'<ul>'+a.map(x=>'<li>'+esc(x)+'</li>').join('')+'</ul>';
const REQ={he:'/kit/urgent/request/',fr:'/kit/urgent/request/fr/',en:'/kit/urgent/request/en/'};
const page=(inner,no,t,lab)=>'<section class="page">'+inner+(no?'<div class="pgno">'+t.cutPg+' · '+lab+' · '+t.pg+' '+no+'</div>':'')+'</section>';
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
  const qn=(k,i)=>Q[k][i][L-1];   // i: 0 name, 1 what to do, 2 ages 4-7, 3 question
  const QC={now:'#C2473D',plan:'#3D7B5E',short:'#C9821F',later:'#5B6B8C'}, QE={now:'⭐',plan:'📅',short:'⏰',later:'💨'};
  let h=page('<div class="cov"><div class="brand">'+t.brand+'</div><div class="wall" aria-hidden="true">⏳</div><h2>'+esc(t.name)+'</h2><p class="sub">'+esc(t.sub)+'</p>'+
    '<h3>'+t.inKit+'</h3>'+li(t.kit)+'<h3>'+t.versT+'</h3><div class="vers">'+t.vers.map((v,i)=>'<div class="ver v'+[1,2,4,5,3][i]+'"><b>'+esc(v[0]).replace(/(\d+–\d+)/,'<span class="nw">$1</span>')+'</b>'+esc(v[1])+'</div>').join('')+'</div>'+
    '<h3>'+t.printT+'</h3>'+li(t.print)+'<p class="foot">'+esc(t.foot)+'</p></div>');
  const sq=k=>'<div class="sq" style="--c:'+QC[k]+'"><div class="sqh"><span class="sqe" aria-hidden="true">'+QE[k]+'</span><b>'+esc(qn(k,0))+'</b></div><p class="sqd">'+esc(qn(k,1))+'</p><p class="sqq">'+esc(qn(k,3))+'</p><p class="sqy">'+t.youngL+' '+esc(qn(k,2))+'</p></div>';
  h+=page('<div class="bd"><h2>'+esc(t.name)+'</h2><p class="tip">'+esc(t.bTip)+'</p>'+
    '<div class="mx"><i></i><div class="ax">'+esc(t.urg)+'</div><div class="ax">'+esc(t.nurg)+'</div><div class="ay">'+esc(t.imp)+'</div>'+sq('now')+sq('plan')+'<div class="ay">'+esc(t.nimp)+'</div>'+sq('short')+sq('later')+'</div></div>');
  { const u=t.learn;
    h+=page('<div class="rules learn"><h2>'+esc(u.lT)+'</h2><div class="defs"><div class="box"><h3>'+esc(u.imp)+'</h3><p>'+esc(u.impD)+'</p><p class="ex">'+esc(u.impE)+'</p></div><div class="box"><h3>'+esc(u.urg)+'</h3><p>'+esc(u.urgD)+'</p><p class="ex">'+esc(u.urgE)+'</p></div></div><p class="lead">'+esc(u.both)+'</p>'+
      '<h3>'+esc(u.qT)+'</h3><div class="q4">'+['now','plan','short','later'].map(k=>'<div style="--c:'+QC[k]+'"><b>'+QE[k]+' '+esc(Q[k][0][L-1])+'</b><span>'+esc(u.qE[k])+'</span></div>').join('')+'</div>'+
      '<div class="box prac"><h3>'+esc(u.pT)+'</h3><p class="case">'+esc(u.case)+'</p><p>'+esc(u.ask)+'</p><ul>'+u.ans.map(x=>'<li>'+esc(x)+'</li>').join('')+'</ul></div></div>');
  }
  h+=page('<div class="rules"><h2>'+t.how+'</h2><div class="abx" role="note" aria-label="'+esc(t.abT)+'">'+t.ab.map((x,i)=>'<p><b>'+esc(t.abL[i])+'</b> '+esc(x)+'</p>').join('')+'</div><p class="lead">'+esc(t.prep)+'</p><div class="box"><h4>'+t.turnT+'</h4>'+li(t.turn)+'</div>'+
    '<div class="modes">'+t.modes.map((m,i)=>'<div class="mode m'+(i+1)+'"><h4>'+m[0]+'</h4>'+m[1].map(p=>'<p>'+esc(p)+'</p>').join('')+'</div>').join('')+'</div>'+
    '<div class="box"><h4>'+t.allT+'</h4>'+li(t.all)+'</div><div class="two"><div class="box"><h4>'+t.youngT+'</h4>'+esc(t.young)+'</div><div class="box"><h4>'+t.teenT+'</h4>'+esc(t.teen)+'</div></div></div>');
  h+=page('<div class="guide"><h2>'+t.gT+'</h2><p class="lead">'+esc(t.gLead)+'</p><h3>'+t.whyT+'</h3>'+li(t.why)+'<h3>'+t.careT+'</h3>'+li(t.care)+
    '<h3>'+t.sayT+'</h3><div class="say">'+t.say.map(s=>'<div>'+esc(s)+'</div>').join('')+'</div><h3>'+t.afterT+'</h3>'+li(t.after)+
    '<div class="q"><svg viewBox="'+QR[l].vb+'" role="img" aria-label="QR">'+QR[l].p+'</svg><p>'+esc(t.qr)+'<br><span dir="ltr">karenmor.com/proacty</span></p></div></div>');
  let pg=4;
  const grid=(cards,lab)=>{ for(let p=0;p*9<cards.length;p++){ pg++; h+=page('<div class="grid">'+cards.slice(p*9,p*9+9).join('')+'</div>',pg,t,lab); } };
  const when='<div class="card wc"><div class="strip"><span>'+esc(t.whenT.replace('📅 ',''))+'</span><span aria-hidden="true">📅</span></div>'+
    [t.wName,t.wWhat,t.wDay,t.wTime,t.wPlace].map(x=>'<div class="wl"><span>'+esc(x)+'</span><i></i></div>').join('')+'<p class="wt">'+esc(t.wTip)+'</p></div>';
  const vote='<div class="card vc"><div class="strip"><span>'+esc(t.voteT)+'</span><span aria-hidden="true">✂️</span></div><div class="vq">'+
    ['now','plan','short','later'].map(k=>'<div style="--c:'+QC[k]+'"><span aria-hidden="true">'+QE[k]+'</span><b>'+esc(qn(k,0))+'</b><small>'+esc(qn(k,2))+'</small></div>').join('')+'</div></div>';
  grid([vote,vote,vote,vote,vote,vote,when,when,when],t.votePg);
  grid([when,when,when,when,when,when,when,when,when],t.whenPg);
  for(const k of ['a1','a2','a4','a5','a3']){
    const strip='<div class="strip"><span>'+t.lab[k]+'</span><span aria-hidden="true">⏳</span></div>';
    const cs=TASK[k].map(c=>'<div class="card mo tk '+k+'">'+strip+'<div class="ml">'+t.taskL+'</div><div class="emo">'+c[0]+'</div><div class="txt">'+esc(c[L])+'</div></div>');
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
