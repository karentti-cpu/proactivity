# -*- coding: utf-8 -*-
"""60 seconds of calm: a short game in steps for a stressful moment."""

JS_CALM = r"""
/* ================= 60 seconds of calm =================
   A short game in six steps for a stressful moment: how strong is it (1-5)
   and where in the body; name the feeling (affect labeling); pick a calm
   card; the app guides it for 30-60 seconds, on screen and aloud; how strong
   now; keep what helped in the calm-down box. Thirteen calm cards by sense,
   each with why it helps and the research behind it. The cards that brought
   it down most come first next time, so the game grows personal. */
var C6=[{id:'sigh',e:'🌬️',s:'breath',g:[['1',2,'in'],['2',1,'in2'],['3',6,'out']],r:5,kid:3},
  {id:'slow',e:'🫁',s:'breath',g:[['1',5,'in'],['2',5,'out']],r:5,kid:2},
  {id:'heart',e:'🫶',s:'touch',g:[['1',10],['2',10],['3',10]]},
  {id:'hug',e:'🤗',s:'touch',g:[['1',10],['2',10]]},
  {id:'squeeze',e:'✊',s:'body',g:[['1',5,'sq'],['2',8,'rel'],['3',5,'sq'],['4',8,'rel'],['5',5,'sq'],['6',8,'rel']],kid:4},
  {id:'nature',e:'🌳',s:'sight',g:[['1',15],['2',15],['3',15],['4',15]],scene:1},
  {id:'senses',e:'🖐️',s:'all',taps:[5,4,3,2,1]},
  {id:'song',e:'🎵',s:'hear',g:[['1',20],['2',20],['3',20]]},
  {id:'smell',e:'🍊',s:'smell',g:[['1',12],['2',12],['3',12],['4',12]]},
  {id:'cold',e:'💧',s:'temp',g:[['1',10],['2',15],['3',10]]},
  {id:'label',e:'🏷️',s:'words',g:[['1',10],['2',10],['3',10]]},
  {id:'myname',e:'🗣️',s:'words',g:[['1',10],['2',10],['3',10]]},
  {id:'energy',e:'⚡',s:'words',g:[['1',10],['2',10],['3',10]]}];
var C6_FACES=['🙂','😐','😟','😣','😫'], C6_BODY=['head','jaw','throat','chest','belly','hands','legs'],
    C6_FEELS=['stress','angry','worry','fear','sad','frust','hurt','tired'],
    C6_RHY=[['t1','🌡️'],['name','🏷️'],['card','🎴'],['do','⏱️'],['t2','🌡️'],['keep','🧰']];
function c6Arr(){ return RTL[cur] ? '←' : '→'; }
function c6Card(id){ return C6.filter(function(c){ return c.id===id; })[0]; }
function c6St(){ var st=gmState(); if(!st.c6) st.c6={cards:{}, seen:[]}; return st.c6; }
function c6Rhy(n){ return '<ol class="tb-rhy c6-rhy" aria-label="'+esc(t('c6.rhy'))+'">'+C6_RHY.map(function(r,i){
  return '<li class="'+(i<n?'done':i===n?'on':'')+'"'+(i===n?' aria-current="step"':'')+'><span aria-hidden="true">'+r[1]+'</span><small>'+esc(t('c6.r.'+r[0]))+'</small></li>'; }).join('')+'</ol>'; }
/* the words of one step of a card: the children's words for the first
   steps of some cards, the feeling and the player's name where asked */
function c6Txt(c,k){
  var R=gmRun, kk='c6.'+c.id+'.k.'+k, s=(gmAge()==='k' && c.kid && Number(k)<=c.kid && t(kk)!==kk) ? t(kk) : t('c6.'+c.id+'.'+k);
  var kp=gmKidP(), nm=kp ? kp.name : gmPlayer.k==='guest' ? '' : (P.name||'').trim();
  return s.split('{f}').join(R && R.c6.feel ? R.c6.feel : t('c6.f.x')).split('{n}').join(nm || t('c6.nm.x'));
}
function c6Seq(c){ var out=[]; for(var r=0;r<(c.r||1);r++) c.g.forEach(function(p){ out.push({k:p[0], s:p[1], a:p[2]||''}); }); return out; }
function c6Voice(){ if(!S.pref) S.pref={}; return S.pref.c6v!==false && !!tbVoice(); }
function c6Say(txt){ if(c6Voice()) tbSpeak(txt); }
function c6Hush(){ try{ if('speechSynthesis' in window) speechSynthesis.cancel(); }catch(e){} }
function c6Therm(sel,was){
  return '<div class="c6-therm" role="radiogroup">'+[1,2,3,4,5].map(function(n){
    return '<button type="button" class="c6-tv l'+n+(sel===n?' on':'')+'" data-c6t="'+n+'" role="radio" aria-checked="'+(sel===n)+'">'+
      '<span class="c6-face" aria-hidden="true">'+C6_FACES[n-1]+'</span><b class="numf">'+n+'</b><small>'+esc(t('c6.lv.'+n))+'</small></button>'; }).join('')+'</div>'+
    (was ? '<p class="c6-was">'+esc(t('c6.t2.was',{n:was}))+' '+C6_FACES[was-1]+'</p>' : '');
}
/* the nature picture: sky, sun, drifting clouds, hills, a tree and water */
function c6Scene(){
  return '<svg class="c6-scene" viewBox="0 0 320 180" role="img" aria-label="'+esc(t('c6.nature.t'))+'">'+
    '<defs><linearGradient id="c6sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9FD3F0"/><stop offset="1" stop-color="#E4F4FB"/></linearGradient></defs>'+
    '<rect width="320" height="180" fill="url(#c6sky)"/><circle class="c6-sun" cx="250" cy="42" r="20" fill="#FFD66B"/>'+
    '<g class="c6-cl a"><ellipse cx="70" cy="40" rx="26" ry="10" fill="#fff"/><ellipse cx="88" cy="34" rx="16" ry="10" fill="#fff"/></g>'+
    '<g class="c6-cl b"><ellipse cx="170" cy="60" rx="22" ry="8" fill="#fff" opacity=".9"/><ellipse cx="184" cy="55" rx="12" ry="8" fill="#fff" opacity=".9"/></g>'+
    '<path d="M0 120 Q80 80 160 115 T320 105 V180 H0Z" fill="#8CC48A"/><path d="M0 140 Q100 110 200 138 T320 132 V180 H0Z" fill="#6BAF6E"/>'+
    '<rect class="c6-water" x="0" y="158" width="320" height="22" fill="#7EC3D8"/>'+
    '<g class="c6-tree"><rect x="58" y="104" width="6" height="26" fill="#8A5A2B"/><circle cx="61" cy="98" r="15" fill="#4E9A5B"/><circle cx="52" cy="104" r="9" fill="#5DAA66"/><circle cx="70" cy="104" r="9" fill="#5DAA66"/></g>'+
    '<g class="c6-bird"><path d="M120 50 q6 -6 12 0 q6 -6 12 0" stroke="#4A5A6A" stroke-width="2" fill="none"/></g></svg>';
}
function c6Head(n){
  var kp=gmKidP(), forWho=kp ? '<p class="gm-forwho">'+esc(t('gm.playing',{n:kp.name}))+'</p>' : gmPlayer.k==='guest' ? '<p class="gm-forwho">'+esc(t('gm.playing',{n:t('gm.b.'+(gmPlayer.band||'a'))}))+'</p>' : '';
  return forWho+'<div class="gm-head"><b>🌬️ '+esc(t('gm.c60'))+'</b></div>'+c6Rhy(n);
}
function c6Quit(){ return '<button class="btn btn-quiet btn-sm gm-quit" id="gmQuit">'+esc(t('gm.done'))+'</button>'; }
function c6Render(box){
  var R=gmRun; if(!R.c6) R.c6={step:'t1', body:[], tried:[]};
  var C=R.c6, html='', st=c6St();
  if(C.step!=='do'){ gmStop(); }
  if(C.step==='t1'){
    html=c6Head(0)+'<p class="gm-q">'+esc(t('c6.t1.q'))+'</p><p class="gm-ask">'+esc(t('c6.t1.s'))+'</p>'+c6Therm(C.t1)+
      (C.t1 ? '<div class="c6-body"><p class="c6-sub"><b>'+esc(t('c6.body.q'))+'</b> <small>'+esc(t('c6.body.s'))+'</small></p><div class="pz-chips c6-chips">'+
        C6_BODY.map(function(b){ return '<button type="button" class="t3idea t3chip'+(C.body.indexOf(b)>=0?' on':'')+'" data-c6b="'+b+'"><span>'+esc(t('c6.b.'+b))+'</span></button>'; }).join('')+'</div></div>'+
        '<button class="btn btn-primary btn-block" id="c6Next">'+esc(t('c6.next'))+'</button>' : '');
  }
  else if(C.step==='name'){
    html=c6Head(1)+'<p class="gm-q">'+esc(t('c6.name.q'))+'</p>'+
      '<div class="pz-chips c6-chips">'+C6_FEELS.map(function(k){ var f=pzF(k), lab=pzLabel(k);
        return '<button type="button" class="t3idea t3chip'+(C.feel===lab?' on':'')+'" data-c6f="'+esc(lab)+'"><span>'+(f?f.e+' ':'')+esc(lab)+'</span></button>'; }).join('')+'</div>'+
      '<input type="text" id="c6Own" class="c6-own" maxlength="40" placeholder="'+esc(t('c6.name.ph'))+'" value="'+esc(C.own||'')+'">'+
      '<p class="c6-tipw">💡 '+esc(t('c6.name.w'))+'</p>'+
      '<button class="btn btn-primary btn-block" id="c6Next">'+esc(t(C.feel?'c6.next':'c6.skip'))+'</button>';
  }
  else if(C.step==='card'){
    var order=C6.slice().sort(function(a,b){ var x=st.cards[a.id], y=st.cards[b.id];
      var sx=x&&x[1]>0 ? x[1]/x[0] : 0, sy=y&&y[1]>0 ? y[1]/y[0] : 0; return sy-sx; });
    html=c6Head(2)+'<p class="gm-q">'+esc(t('c6.pick.q'))+'</p><p class="gm-ask">'+esc(t('c6.pick.s'))+'</p>'+
      '<button class="btn btn-ghost btn-block c6-rand" id="c6Rand">'+esc(t('c6.rand'))+'</button>'+
      '<div class="c6-grid">'+order.map(function(c){ var m=st.cards[c.id], best=m&&m[1]>0, isNew=st.seen.indexOf(c.id)<0, tried=C.tried.indexOf(c.id)>=0;
        return '<button type="button" class="c6-card'+(best?' best':'')+(tried?' tried':'')+'" data-c6c="'+c.id+'"'+(tried?' disabled':'')+'>'+
          '<span class="c6-ce" aria-hidden="true">'+c.e+'</span><b>'+esc(t('c6.'+c.id+'.t'))+'</b><small>'+esc(t('c6.s.'+c.s))+'</small>'+
          (tried ? '<em>'+esc(t('c6.tried'))+'</em>' : best ? '<em>'+esc(t('c6.best'))+'</em>' : isNew ? '<em class="nw">'+esc(t('c6.newc'))+'</em>' : '')+'</button>'; }).join('')+'</div>'+
      '<p class="c6-found">'+esc(t('c6.found',{n:st.seen.length, t:C6.length}))+'</p>';
  }
  else if(C.step==='ready'){
    var c=c6Card(C.card);
    html=c6Head(3)+'<div class="c6-ready"><span class="c6-big" aria-hidden="true">'+c.e+'</span><h3>'+esc(t('c6.'+c.id+'.t'))+'</h3><small class="c6-sense">'+esc(t('c6.s.'+c.s))+'</small>'+
      '<p class="c6-why"><b>'+esc(t('c6.why'))+'</b> '+esc(t('c6.'+c.id+'.w'))+'</p>'+srcLine('c6.'+c.id+'.src')+'</div>'+
      (tbVoice() ? '<label class="c6-vt"><input type="checkbox" id="c6Voice"'+(c6Voice()?' checked':'')+'> 🔊 '+esc(t('c6.voice'))+'</label>' : '')+
      '<button class="btn btn-primary btn-block" id="c6Go">'+esc(t('c6.start'))+'</button>'+
      '<button class="btn btn-quiet btn-block" id="c6Other">'+esc(t('c6.other'))+'</button>';
  }
  else if(C.step==='do'){ c6Do(box); return; }
  else if(C.step==='t2'){
    var d=C.t2 ? C.from-C.t2 : null, msg='';
    if(d!=null) msg='<div class="gm-fb '+(d>0?'good':'soft')+'"><p>'+esc(d>=2 ? t('c6.down',{n:d}) : d===1 ? t('c6.down1') : d===0 ? t('c6.same') : t('c6.up'))+'</p>'+
      (C.t2>=4 ? '<p class="c6-help">💛 '+esc(t('c6.help'))+'</p>' : '')+
      '<div class="row-btns">'+(C.tried.length<C6.length ? '<button class="btn '+(d>0?'btn-ghost':'btn-primary')+'" id="c6Again">'+esc(t('c6.another'))+'</button>' : '')+
      '<button class="btn '+(d>0?'btn-primary':'btn-ghost')+'" id="c6Fin">'+esc(t('c6.finish'))+'</button></div></div>';
    html=c6Head(4)+'<p class="gm-q">'+esc(t('c6.t2.q'))+'</p>'+c6Therm(C.t2, C.from)+msg;
  }
  else if(C.step==='keep'){ c6End(box); return; }
  box.innerHTML='<div class="gm-play c6">'+html+c6Quit()+(C.step==='t1'?srcLine('gm.c60.src'):'')+'</div>';
  c6Bind(box);
}
function c6Bind(box){
  var R=gmRun, C=R.c6, st=c6St();
  box.querySelector('#gmQuit').addEventListener('click',function(){ gmStop(); c6Hush(); gmRun=null; renderGames(); });
  box.querySelectorAll('[data-c6t]').forEach(function(b){ b.addEventListener('click',function(){
    var n=Number(b.dataset.c6t);
    if(C.step==='t1'){ C.t1=n; C.from=n; renderGames(); return; }
    if(C.step==='t2' && C.t2==null){
      C.t2=n; var d=C.from-n, m=st.cards[C.card]||[0,0];
      st.cards[C.card]=[m[0]+1, m[1]+Math.max(0,d)]; C.hist.push({id:C.card, a:C.from, b:n});
      if(d>0) celebrate();
      save(); renderGames();
    }
  }); });
  box.querySelectorAll('[data-c6b]').forEach(function(b){ b.addEventListener('click',function(){ var k=b.dataset.c6b, i=C.body.indexOf(k);
    if(i<0) C.body.push(k); else C.body.splice(i,1); b.classList.toggle('on', i<0); }); });
  box.querySelectorAll('[data-c6f]').forEach(function(b){ b.addEventListener('click',function(){
    C.feel = C.feel===b.dataset.c6f ? null : b.dataset.c6f; C.own=''; renderGames(); }); });
  var own=box.querySelector('#c6Own');
  if(own) own.addEventListener('input',function(){ C.own=own.value; var v=own.value.trim(); C.feel=v||null;
    box.querySelectorAll('[data-c6f]').forEach(function(b){ b.classList.remove('on'); });
    var nx=box.querySelector('#c6Next'); if(nx) nx.textContent=t(v?'c6.next':'c6.skip'); });
  var nx=box.querySelector('#c6Next');
  if(nx) nx.addEventListener('click',function(){ C.step = C.step==='t1' ? 'name' : 'card'; C.hist=C.hist||[]; renderGames(); });
  box.querySelectorAll('[data-c6c]').forEach(function(b){ b.addEventListener('click',function(){ C.card=b.dataset.c6c; C.step='ready'; renderGames(); }); });
  var rd=box.querySelector('#c6Rand');
  if(rd) rd.addEventListener('click',function(){
    var left=C6.filter(function(c){ return C.tried.indexOf(c.id)<0; }), fresh=left.filter(function(c){ return st.seen.indexOf(c.id)<0; });
    var pool=fresh.length ? fresh : left; C.card=pool[Math.floor(Math.random()*pool.length)].id; C.step='ready'; renderGames(); });
  var vt=box.querySelector('#c6Voice');
  if(vt) vt.addEventListener('change',function(){ if(!S.pref) S.pref={}; S.pref.c6v=vt.checked; save(); });
  var go=box.querySelector('#c6Go');
  if(go) go.addEventListener('click',function(){
    if(st.seen.indexOf(C.card)<0) st.seen.push(C.card);
    if(C.tried.indexOf(C.card)<0) C.tried.push(C.card);
    save(); C.step='do'; C.ph=-1; C.tap=0; renderGames(); });
  var ot=box.querySelector('#c6Other'); if(ot) ot.addEventListener('click',function(){ C.step='card'; renderGames(); });
  var ag=box.querySelector('#c6Again');
  if(ag) ag.addEventListener('click',function(){ C.from=C.t2; C.t2=null; C.step='card'; renderGames(); });
  var fn=box.querySelector('#c6Fin'); if(fn) fn.addEventListener('click',function(){ C.step='keep'; renderGames(); });
}
/* the guide: one phase at a time, the circle grows and shrinks with the
   breath, a bar shows the time left; the five senses count taps instead */
function c6Do(box){
  var R=gmRun, C=R.c6, c=c6Card(C.card);
  function toT2(){ gmStop(); c6Hush(); C.step='t2'; C.t2=null; renderGames(); }
  var head=c6Head(3)+'<div class="c6-dohd"><span aria-hidden="true">'+c.e+'</span><b>'+esc(t('c6.'+c.id+'.t'))+'</b></div>';
  if(c.taps){
    var i=C.ph<0 ? 0 : C.ph; if(C.ph<0){ C.ph=0; c6Say(c6Txt(c,'1')); }
    var need=c.taps[i];
    box.innerHTML='<div class="gm-play c6">'+head+
      '<ol class="c6-steps">'+c.taps.map(function(n,j){ return '<li class="'+(j<i?'done':j===i?'on':'')+'"><span class="numf">'+n+'</span></li>'; }).join('')+'</ol>'+
      '<p class="c6-prompt" aria-live="polite">'+esc(c6Txt(c,String(i+1)))+'</p>'+
      '<div class="c6-dots">'+Array.apply(null,Array(need)).map(function(_,k){ return '<i class="'+(k<C.tap?'on':'')+'"></i>'; }).join('')+'</div>'+
      '<button class="btn btn-primary btn-block c6-tapb" id="c6Tap">'+esc(t('c6.tap'))+'</button>'+
      '<button class="btn btn-quiet btn-block" id="c6Early">'+esc(t('c6.early'))+'</button>'+c6Quit()+'</div>';
    box.querySelector('#c6Tap').addEventListener('click',function(){
      C.tap++;
      if(C.tap>=need){ C.tap=0; C.ph++; if(C.ph>=c.taps.length){ toT2(); return; } c6Say(c6Txt(c,String(C.ph+1))); }
      renderGames(); });
    box.querySelector('#c6Early').addEventListener('click',toT2);
    box.querySelector('#gmQuit').addEventListener('click',function(){ gmStop(); c6Hush(); gmRun=null; renderGames(); });
    return;
  }
  var seq=c6Seq(c), total=seq.reduce(function(a,p){ return a+p.s; },0);
  box.innerHTML='<div class="gm-play c6">'+head+
    (c.scene ? c6Scene() : '<div class="c6-orbw"><div class="c6-orb" id="c6Orb"></div></div>')+
    '<p class="c6-prompt" id="c6Prompt" aria-live="polite"></p>'+
    '<div class="gm-tbar c6-bar"><i id="c6Bar" style="width:100%"></i></div><p class="c6-left numf" id="c6Left"></p>'+
    '<button class="btn btn-quiet btn-block" id="c6Early">'+esc(t('c6.early'))+'</button>'+c6Quit()+'</div>';
  box.querySelector('#c6Early').addEventListener('click',toT2);
  box.querySelector('#gmQuit').addEventListener('click',function(){ gmStop(); c6Hush(); gmRun=null; renderGames(); });
  if(!C.t0){ C.t0=Date.now(); }
  gmStop();
  var shown=-1;
  function tick(){
    if(gmRun!==R || C.step!=='do'){ gmStop(); return; }
    var el=(Date.now()-C.t0)/1000, acc=0, idx=seq.length;
    for(var j=0;j<seq.length;j++){ if(el<acc+seq[j].s){ idx=j; break; } acc+=seq[j].s; }
    if(idx>=seq.length){ C.t0=0; toT2(); return; }
    var left=Math.max(0,Math.ceil(total-el)), bar=document.getElementById('c6Bar'), lf=document.getElementById('c6Left');
    if(bar) bar.style.width=((total-el)/total*100)+'%';
    if(lf) lf.textContent=t('c6.left',{n:left});
    if(idx!==shown){
      shown=idx; var p=seq[idx], txt=c6Txt(c,p.k), pr=document.getElementById('c6Prompt'), orb=document.getElementById('c6Orb');
      if(pr) pr.textContent=txt;
      if(orb){ orb.style.transitionDuration=p.s+'s'; orb.className='c6-orb '+(p.a||'still'); }
      /* a breath phase that repeats is said once, in the first round only */
      if(!c.r || idx<c.g.length) c6Say(txt);
    }
  }
  tick(); gmTick=setInterval(tick,250);
}
function c6End(box){
  var R=gmRun, C=R.c6, st=gmState(), today=dayKey();
  var last=C.hist.length ? C.hist[C.hist.length-1].b : C.t1, first=C.t1, drop=first-last;
  if(!R.paid){
    R.paid=true; R.before=levelInfo(); R.gain=10+Math.max(0,drop)*3; R.bonus=0;
    st.played.c60=(st.played.c60||0)+1; st.lastDay=today; if(typeof markUsed==='function') markUsed('game:c60');
    R.mine=gmIsMe();
    if(R.mine){ if(gmDaily()==='c60' && st.daily!==today){ st.daily=today; R.bonus=15; } addPts(R.gain+R.bonus); markActiveToday(); }
    save(); if(drop>0) celebrate(); renderGameRow(); renderPath();
  }
  var helped=C.hist.filter(function(h){ return h.a>h.b; }), box2=S.calmbox||[];
  var rows=C.hist.map(function(h){ var c=c6Card(h.id), lab=c.e+' '+t('c6.'+c.id+'.t'), kept=box2.indexOf(lab)>=0;
    return '<li class="c6-hrow"><span>'+esc(lab)+'</span><span class="numf c6-d'+(h.a>h.b?' ok':'')+'">'+h.a+' '+c6Arr()+' '+h.b+'</span>'+
      (R.mine && h.a>h.b ? (kept ? '<small class="c6-kept">'+esc(t('c6.kept'))+'</small>' : '<button type="button" class="btn btn-ghost c6-keepb" data-c6keep="'+esc(lab)+'">'+esc(t('c6.keep'))+'</button>') : '')+'</li>'; }).join('');
  var after=levelInfo();
  box.innerHTML='<div class="gm-play c6">'+c6Head(5)+'<div class="c6-endb">'+
    '<p class="c6-from"><span>'+C6_FACES[first-1]+' <b class="numf">'+first+'</b></span><span aria-hidden="true">'+c6Arr()+'</span><span>'+C6_FACES[last-1]+' <b class="numf">'+last+'</b></span></p>'+
    '<p class="ps-rmsg">'+esc(t('c6.end',{a:first, b:last}))+'</p><p>'+esc(t(drop>0?'c6.end.ok':'c6.end.x'))+'</p>'+
    (rows ? '<p class="c6-sub"><b>'+esc(t('c6.end.s'))+'</b></p><ul class="c6-hist">'+rows+'</ul>' : '')+
    (helped.length ? '<p class="hint">'+esc(t('c6.end.w'))+'</p>' : '')+
    '<p class="c6-found">'+esc(t('c6.found',{n:c6St().seen.length, t:C6.length}))+'</p>'+
    (R.mine ? '<p class="ps-rxp">'+esc(t('ps.rxp',{n:R.gain}))+'</p>'+(R.bonus?'<p class="ps-rxp">'+esc(t('gm.bonus',{n:R.bonus}))+'</p>':'')+
      '<div class="xp big"><i style="width:'+after.pct+'%"></i></div>' : (gmKidP() ? '<p>'+esc(t('kid.cheer',{n:gmKidP().name}))+'</p>' : ''))+'</div>'+
    '<div class="row-btns"><button class="btn btn-primary" id="gmAgain">'+ic('refresh')+'<span>'+esc(t('gm.again'))+'</span></button>'+
    '<button class="btn btn-ghost" id="gmBack">'+esc(t('gm.done'))+'</button></div></div>';
  box.querySelectorAll('[data-c6keep]').forEach(function(b){ b.addEventListener('click',function(){
    if(!S.calmbox) S.calmbox=[]; if(S.calmbox.indexOf(b.dataset.c6keep)<0) S.calmbox.push(b.dataset.c6keep); save(); toast(t('c6.kept')); c6End(box); }); });
  box.querySelector('#gmAgain').addEventListener('click',function(){ gmStart('c60'); });
  box.querySelector('#gmBack').addEventListener('click',function(){ gmRun=null; renderGames(); });
}
"""
