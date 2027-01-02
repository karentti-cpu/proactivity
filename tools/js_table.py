# -*- coding: utf-8 -*-
"""Table games: the printable kits played by several players on one phone."""
JS_TABLE = r'''
/* ================= table games: several players on one phone =================
   "In my control?" and "What's stopping me?", the two printable kits
   (printables/), played around one phone: the players are named, the phone
   passes from hand to hand each turn, and the phone keeps the score and the
   clock. Nothing of the game is kept, except the small step that can be
   added to My day at the end. The cards and the rules are the kits' own. */
var TB_C={"a1":["🧸","🪥","🤗","😮‍💨","🙋","🎨","🍪","🙏","🌧️","🌙","🐕","🎂","🚗","🤒","🙅"],"a2":["📚","💬","🙋","📱","🔁","🪑","😮‍💨","📝","👀","⚽","🌧️","🔢","🧑‍🏫","👦","📅"],"a4":["📱","💬","🛌","🙅","🧑‍🤝‍🧑","🔄","🎸","❤️","⌛","🏫","👥","📰","🏠","🌱","🎭"],"a3":["🗣️","📺","💛","🤗","🎈","🛏️","🧩","🚗","🛒","🧱","📰","👵","⏳","💼","🤧"]};
var TB_T={"a1":["🧸","👕","🥦","🧼","🛏️","👟","🎨","🧺","🛝","👋","🍽️","🪥","🎒","🧩","🛁"],"a2":["📒","📚","🧹","📖","🎹","✍️","📞","🙋","🥋","🎒","⏰","🧽","✖️","🎤","💌"],"a4":["🗂️","📝","💬","🧹","💼","🏃","🧑‍🏫","🤝","🩺","📵","📄","🙏","☕","🎨","👵"],"a3":["👔","🧾","🩺","🚶","🥗","🗣️","📧","🗺️","📒","🚗","📞","🛏️","📸","🎁","🌱"]};
var TB_S=[["bore","🎵"],["bore","👯"],["bore","🎁"],["fear","🌬️"],["fear","📝"],["fear","🗣️"],["unclear","✏️"],["unclear","🙋"],["unclear","🔎"],["big","⏱️"],["big","✂️"],["big","✅"],["tired","5️⃣"],["tired","💧"],["tired","🕐"],["perfect","👍"],["perfect","⏲️"],["perfect","🐢"]];
var TB_MN={"a1": ["🍦", "🌧️", "👶", "🧸", "🏗️", "🛏️", "🎂", "🌱", "🐕", "🚗", "🖍️", "🏠", "🤧", "🥕", "🌙"], "a2": ["📝", "⚽", "🧹", "👋", "🎹", "👵", "🛋️", "🎒", "🐱", "🧳", "🥵", "🧒", "🎈", "🪙", "🏖️"], "a4": ["📚", "💬", "🧑‍🍳", "🏠", "🎭", "🤝", "🕯️", "👴", "📵", "🩹", "🎓", "🧍", "🌍", "🎸", "✈️"], "a3": ["⏳", "🍽️", "📦", "👵", "💼", "🌿", "🐾", "🤒", "🎉", "🚙", "📞", "🧩", "💸", "🏘️", "🌦️"]};
var TB_MNX={"a1": ["stance", "live", "give", "give", "stance", "live", "give", "live", "give", "live", "stance", "live", "stance", "give", "stance"], "a2": ["stance", "live", "give", "give", "live", "live", "stance", "stance", "live", "give", "stance", "give", "stance", "give", "live"], "a4": ["stance", "give", "give", "stance", "stance", "give", "live", "give", "live", "stance", "live", "give", "stance", "live", "give"], "a3": ["live", "give", "stance", "live", "give", "live", "live", "stance", "give", "stance", "give", "live", "stance", "give", "stance"], "a5": ["give", "live", "stance", "give", "live", "stance", "live", "give", "live", "stance", "give", "stance", "live", "stance", "give"]};   /* the path of each card's worked example */
var TB_MNP=[["give", "🎁", "#C9821F"], ["live", "❤️", "#B5523B"], ["stance", "🧭", "#3B5BA5"]];   /* Frankl's three paths to meaning: give, experience and love, choose an attitude */
var TB_IN={a1:8, a2:7, a4:7, a3:7};   /* the first n situations are in my control, the rest are not (the kit's order) */
var TB_BLOCKS=['bore','fear','unclear','big','tired','perfect'];   /* as in the app's "What's stopping me?" tool (tl2.r.*) */
var TB_GL={"a1": ["🧃", "🎈", "🧩", "🛝", "🍪", "🖍️", "👟", "🌧️", "🏆", "🏰", "📺", "🤝", "🦷", "🎨", "🍝"], "a2": ["📝", "⚽", "🎤", "🚲", "📱", "🧪", "🏊", "🎮", "👕", "🎂", "🧮", "🐶", "🎹", "🍕", "🤒"], "a4": ["📉", "💬", "📸", "🚌", "🧑‍🏫", "💼", "📱", "🗓️", "🧍", "🏀", "🎸", "🏠", "🏃", "🤐", "💸"], "a3": ["🚗", "🎂", "⛺", "🔑", "🧺", "🎟️", "📶", "🧳", "🍳", "🏖️", "🪴", "🎲", "⏰", "🛒", "🧹"]};
var TB_GLG=[["black", "🕶️", "#4A4F5C"], ["rose", "🌸", "#C2477A"], ["blame", "👉", "#B5523B"], ["good", "👓", "#3D7B5E"]];   /* the glasses of "Balanced thinking" (Seligman's explanatory style: always and everything, all fine, all my fault; and balanced) */
var TB_SP=[["creat", "🎨"], ["curio", "🔍"], ["judg", "⚖️"], ["lovel", "📚"], ["persp", "🦉"], ["brave", "🦁"], ["perse", "🧗"], ["honest", "🤝"], ["zest", "⚡"], ["lovea", "❤️"], ["kind", "💛"], ["socint", "🫶"], ["team", "👥"], ["fair", "🤲"], ["lead", "🧭"], ["forg", "🕊️"], ["humil", "🌾"], ["prud", "🛡️"], ["selfr", "🧘"], ["beauty", "🌅"], ["grat", "🙏"], ["hope", "🌈"], ["humor", "😄"], ["spirit", "✨"]];
var TB_SPY=["creat", "curio", "brave", "perse", "honest", "lovea", "kind", "team", "fair", "selfr", "grat", "humor"];
var TB_SPM={"a1": ["🏠", "🧸", "🍽️", "🌙", "🏫", "🛝", "🎨", "🤝", "😢", "🆕", "🧩", "🎁", "🚗", "🐶", "👵"], "a2": ["🏫", "📝", "⚽", "🤝", "🏠", "😬", "🆕", "🙋", "😂", "🎮", "🎂", "🧑‍🤝‍🧑", "🗣️", "🎨", "🚶"], "a4": ["📚", "💬", "🤝", "🏃", "💼", "🏠", "😬", "⚖️", "🗣️", "🙋", "🆕", "🎧", "🌍", "😂", "📅"], "a3": ["🍳", "🧺", "🚗", "🛒", "🌙", "☀️", "🎲", "🏖️", "😬", "🗣️", "🙋", "🎂", "📝", "😂", "💛"]};   /* "I spotted a strength in you": the 24 VIA strengths (names are the app's v.*), the twelve for ages 4-7, and the moment cards */
var TB_URQ=[["now", "⭐", "#C2473D"], ["plan", "📅", "#3D7B5E"], ["short", "⏰", "#C9821F"], ["later", "💨", "#5B6B8C"]];
var TB_UR={a1:["🧸","🦷","🎨","📺","🚽","🎒","🐟","🧩","🌧️","🤕","🥣","🌱","🎈","🛁","🎵"],a2:["📝","💬","📚","🎮","⚽","🎁","🐶","🎹","🧹","📖","🤝","📱","🧪","💧","😴"],a4:["📲","🧮","💼","🏃","🔔","🗓️","🗣️","🎧","🧺","🫂","📸","🌙","📄","🦷","💰"],a3:["🛒","🧾","🎲","📞","👟","🩺","🧹","🧒","🏖️","📧","📺","🚲","🍝","☎️","🧘"]};   /* "Important or urgent?": Covey's four squares and the task cards */
/* the adult version (a5) of every game */
TB_C.a5=["📧","🛌","🙅","📱","🤝","🚶","🙏","🏢","🚆","💸","🧓","🗞️","💬","🤒","🌦️"]; TB_IN.a5=7; TB_T.a5=["📧","🩺","🧾","🏃","📞","💼","🗣️","📦","💰","📚","🔧","✍️","🧘","🌙","🎁"]; TB_MN.a5=["⏳","🍼","🏥","🤲","📦","💼","🌅","🧓","🎓","🚑","🍲","💔","🎶","🩺","🧑‍💼"]; TB_GL.a5=["📉","📵","🍝","🅿️","🏋️","💼","😳","🧾","⏰","🗯️","💻","🎒","✈️","📊","🎉"]; TB_SPM.a5=["💼","🗓️","🤝","😬","🍽️","📱","🆕","😂","🧩","🏠","🎉","🗣️","🚶","🫶","🎯"]; TB_UR.a5=["📧","🩺","🔔","🏃","🧾","📞","🫂","📈","🧺","🎂","💻","🌙","🚰","📚","💑"];
var TB_EMO={circle:'✋', stuck:'🧱', mean:'🧭', gl:'👓', sp:'💪', ur:'⏳'};
var tb=null, tbTick=null;
var tbSet={ver:null, mode:'solo', names:null, pracDone:{}};   /* pracDone: games whose guided practice turn was played this session */
function tbDefVer(){ var a=gmAge(); return a==='k' ? 'a2' : a==='t' ? 'a4' : 'a5'; }
function tbKit(g){ var l=cur==='he' ? '' : cur==='fr' ? 'fr/' : 'en/'; return 'https://www.karenmor.com/kit/'+(g==='stuck'?'stuck/':g==='mean'?'meaning/':g==='gl'?'glasses/':g==='sp'?'strengths/':g==='ur'?'urgent/':'')+l; }
function bdi(n){ return '<bdi>'+esc(n)+'</bdi>'; }
function tbT(k,n,v){ var o=Object.assign({},v||{}); o.n='\u0001'; return esc(t(k,o)).split('\u0001').join(bdi(n)); }
function tbName(g){ return t(g==='circle' ? 'gm.circle' : g==='mean' ? 'tb.mn.t' : g==='gl' ? 'gm.opt' : g==='sp' ? 'tb.sp.t' : g==='ur' ? 'tb.ur.t' : 'tl2.stuck.t'); }
function tbSub(g){ return t(g==='mean' ? 'tb.mn.s' : g==='gl' ? 'tb.gl.s' : g==='sp' ? 'tb.sp.sub' : 'tb.'+g+'.s'); }
var tbMinT=null;
function tbStop(){ if(tbTick){ clearInterval(tbTick); tbTick=null; } if(tbMinT){ clearInterval(tbMinT); tbMinT=null; } }
function tbPairOk(){ var n=tbSet.names.length; return n===4 || n===6; }
function tbOpen(g){
  if(!tbSet.ver) tbSet.ver=tbDefVer();
  if(!tbSet.names){ tbSet.names=[(P.name||'').trim()].concat((S.kids||[]).map(function(k){ return k.name; })).slice(0,6); if(tbSet.names.length<2) tbSet.names.push(''); }
  tb={g:g, step:'setup'}; renderTable();
}
function tbGoal(g,v,n){ return g==='circle' ? (v==='a1'?6:10) : g==='mean' ? 12 : g==='gl' ? (v==='a1'?6:8) : g==='sp' ? (n||2)*tbSpEach(v) : g==='ur' ? (v==='a1'?6:8) : 6; }
function tbSpEach(v){ return v==='a1' ? 2 : 3; }
/* the "in short" box: the game, the goal and how it ends, for the chosen mode */
function tbAbK(g,m,w,v){
  var pts=g==='circle' || g==='mean' || g==='gl' || g==='sp' || g==='ur';
  if(w==='e' && pts && m!=='co') return m==='solo' ? 'tb.ab.first7' : 'tb.ab.pair7';
  if(w==='e' && g==='circle' && m==='co' && v==='a1') return 'tb.ab.circle.co.e0';
  if(w==='g' && m==='pair' && g!=='circle' && g!=='mean') return 'tb.ab.pair.g2';
  return 'tb.ab.'+g+'.'+m+'.'+w;
}
var TB_HOW={circle:[['🃏','tb.c.h1'],['✋','tb.c.h2'],['💡','tb.c.h3']], stuck:[['🤫','tb.h.stuck.1'],['🎭','tb.h.stuck.2'],['👣','tb.h.stuck.3']],
  mean:[['🃏','tb.h.mean.1'],['🧭','tb.h.mean.2'],['🙋','tb.h.mean.3']], gl:[['🤫','tb.h.gl.1'],['🗣️','tb.h.gl.2'],['👓','tb.h.gl.3']],
  sp:[['🤫','tb.h.sp.1'],['🗣️','tb.h.sp.2'],['💛','tb.h.sp.3']], ur:[['🃏','tb.h.ur.1'],['🤫','tb.h.ur.2'],['📅','tb.h.ur.3']]};
function tbAbout(g,m,v,n){
  var o={g:tbGoal(g,v,n), k:tbSpEach(v)}, row=function(l,k){ return '<p><b>'+esc(t('tb.ab.'+l))+'</b> '+esc(t(k,o))+'</p>'; };
  var H=TB_HOW[g], game=H ? '<p><b>'+esc(t('tb.how'))+'</b></p><ol class="tb-steps3">'+H.map(function(x){ return '<li><span aria-hidden="true">'+x[0]+'</span><span>'+esc(t(x[1]))+'</span></li>'; }).join('')+'</ol>' : row('game','tb.ab.'+g);
  return '<div class="tb-about" role="note" aria-label="'+esc(t('tb.ab.t'))+'">'+game+row('goal',tbAbK(g,m,'g',v))+row('end',tbAbK(g,m,'e',v))+'</div>';
}
function tbStart(){
  tbStop();
  var co=tbSet.mode==='co', young=tbSet.ver==='a1';
  var pl=tbSet.names.map(function(n,i){ return {n:String(n||'').trim() || t('tb.pl',{n:i+1}), pts:0, team:i%2}; });
  tb={g:tb.g, ver:tbSet.ver, mode:tbSet.mode, pl:pl, deck:[], cur:0, done:0, step:'pass', hist:[],
      goal: tbGoal(tb.g, tbSet.ver, pl.length),
      end: co && !young && tb.g!=='mean' && tb.g!=='gl' && tb.g!=='sp' && tb.g!=='ur' && tb.g!=='stuck' ? Date.now()+(tb.g==='circle'?5:10)*60000 : 0};   /* meaning, and a balanced thought, are not found against the clock */
  pl.forEach(function(p){ p.paths={}; p.got=[]; p.tasks=[]; });
  tb.prac=!tbSet.pracDone[tb.g];   /* the first game of a session starts with a guided practice turn, no points */
  if(tb.g==='ur'){ tb.step='learn'; tb.urL=null; }
  if(tb.g==='stuck'){ tb.step='prep'; tb.prepI=0; tb.prepPeek=false; tb.prepTask=null; tb.prepIdeas=null; }
  if(tb.end) tbTick=setInterval(tbClock,1000);
  renderTable();
  var b=document.getElementById('tbBox'); if(b) b.scrollIntoView({block:'start'});
}
function tbDraw(){
  if(!tb.deck.length) tb.deck=gmShuffle([0,1,2,3,4,5,6,7,8,9,10,11,12,13,14]);
  tb.turn0={pts:tb.pl.map(function(x){ return x.pts; }), done:tb.done};
  tb.card=tb.deck.pop(); tb.ans=null; tb.real=null; tb.block=null; tb.got={}; tb.step=tb.g==='circle' ? 'card' : tb.g==='mean' ? 'mean' : tb.g==='gl' || tb.g==='sp' || tb.g==='ur' ? 'secret' : 'guess';
  if(tb.g==='mean') tbMnRound();
  if(tb.g==='ur'){ tb.qk=null; tb.peek=false; tb.urW=null; tb.urWhere=''; }
  if(tb.g==='sp'){ tb.rec=tbSpRecip(); tb.opts=tbSpDeal([]); tb.pick=null; tb.peek=false; tb.mom=null; }
  if(tb.g==='gl'){ if(!tb.lensDeck || !tb.lensDeck.length) tb.lensDeck=gmShuffle(tbGlKeys().concat(tbGlKeys())); tb.lens=tb.lensDeck.pop(); tb.peek=false; }
  if(tb.g==='stuck'){
    /* the player's own secret tasks, in random order; three small steps come once the block is known */
    var mine=tb.pl[tb.cur].tasks.filter(function(x){ return !x.played; });
    tb.task=gmShuffle(mine)[0]; tb.task.played=true; tb.real=tb.task.t; tb.opts=null; tb.step='guess'; tb.minEnd=0;
  }
}
/* "What gives it meaning?": the path card. In a compass game it comes from the paths this player (or pair) still needs. */
function tbPathOf(k){ return TB_MNP.filter(function(x){ return x[0]===k; })[0]; }
/* "Balanced thinking": the glasses. Ages 4-7 play without "all my fault". */
function tbGlKeys(){ return tb.ver==='a1' ? ['black','rose','good'] : ['black','rose','blame','good']; }
function tbGlOf(k){ return TB_GLG.filter(function(x){ return x[0]===k; })[0]; }
/* "I spotted a strength in you": the one who receives is always whoever has received the fewest (then the next seat),
   so everyone gets the same number of strengths; three strengths are dealt that the receiver does not have yet */
function tbSpKeys(){ return tb.ver==='a1' ? TB_SPY : TB_SP.map(function(x){ return x[0]; }); }
function tbSpEmo(k){ return (TB_SP.filter(function(x){ return x[0]===k; })[0]||['','💪'])[1]; }
function tbSpName(k){ return t(tb.ver==='a1' ? 'tb.sp.s.'+k+'.y' : 'v.'+k); }
function tbSpLine(k){ return t(tb.ver==='a1' ? 'tb.sp.s.'+k+'.yl' : 'tb.sp.s.'+k); }
function tbSpRecip(){
  var n=tb.pl.length, best=-1;
  for(var d=1; d<n; d++){ var j=(tb.cur+d)%n; if(best<0 || tb.pl[j].got.length<tb.pl[best].got.length) best=j; }
  return best;
}
function tbSpDeal(not){
  var has=tb.pl[tb.rec].got, pool=tbSpKeys().filter(function(k){ return has.indexOf(k)<0 && not.indexOf(k)<0; });
  if(pool.length<3) pool=tbSpKeys().filter(function(k){ return not.indexOf(k)<0; });
  return gmShuffle(pool).slice(0,3);
}
/* "Important or urgent?": the squares (ages 4-7 get their own simple names) */
function tbUrName(k){ return t('tb.ur.q.'+k+(tb.ver==='a1' ? '.y' : '')); }
function tbUrOf(k){ return TB_URQ.filter(function(x){ return x[0]===k; })[0]; }
function tbUrTask(){ return tb.real!=null ? tb.real : t('tb.ur.'+tb.ver+'.'+(tb.card+1)); }
function tbUrWhen(w,where){ return [w ? t(w==='next' ? 'tb.ur.w.next' : 'tb.w.'+w) : '', (where||'').trim()].filter(Boolean).join(', '); }
function tbUrChips(attr,on){ return '<div class="tb-whos">'+['today','tom','week','next'].map(function(w){
  return '<button type="button" class="tb-chip'+(on===w?' on':'')+'" '+attr+'="'+w+'" aria-pressed="'+(on===w)+'">'+esc(t(w==='next' ? 'tb.ur.w.next' : 'tb.w.'+w))+'</button>'; }).join('')+'</div>'; }
function tbT2(k,n,r,v){ var o=Object.assign({},v||{}); o.n='\u0001'; o.r='\u0002'; return esc(t(k,o)).split('\u0001').join(bdi(n)).split('\u0002').join(bdi(r)); }
function tbLeft(){ return Math.max(0, Math.ceil((tb.end-Date.now())/1000)); }
function tbClock(){
  if(!tb || !tb.end || tb.step==='end'){ tbStop(); return; }
  var s=tbLeft(), el=document.getElementById('tbClock');
  if(el) el.textContent=Math.floor(s/60)+':'+('0'+s%60).slice(-2);
  if(!s){ tb.step='end'; tb.lost=true; tbStop(); renderTable(); }
}
function tbScore(i,n){
  if(tb.mode==='co' || tb.prac) return;
  tb.pl[i].pts+=n;
}
function tbTeamPts(k){ return tb.pl.filter(function(p){ return p.team===k; }).reduce(function(s,p){ return s+p.pts; },0); }
function tbStLeft(){ return tb.pl.reduce(function(s,p){ return s+p.tasks.filter(function(x){ return !x.played; }).length; },0); }
function tbWinner(){
  if(tb.prac) return null;
  if(tb.g==='stuck'){   /* played until every secret card is played: together wins, otherwise most points (or a tie) */
    if(tbStLeft()) return null;
    if(tb.mode==='co') return true;
    if(tb.mode==='pair'){ var a=tbTeamPts(0), b=tbTeamPts(1); return a===b ? {tie:true} : {team:a>b?0:1}; }
    var top=Math.max.apply(null,tb.pl.map(function(p){ return p.pts; })), best=tb.pl.filter(function(p){ return p.pts===top; });
    return best.length>1 ? {tie:true} : {p:best[0]};
  }
  if(tb.mode==='co') return tb.done>=tb.goal ? true : null;
  if(tb.mode==='pair'){ for(var k=0;k<2;k++) if(tbTeamPts(k)>=7) return {team:k}; return null; }
  var w=tb.pl.filter(function(p){ return p.pts>=7; })[0]; return w ? {p:w} : null;
}
function tbNext(){
  if(tb.prac){ tbPracEnd(); tb.step='ready'; renderTable(); return; }
  if(tbWinner()){ tb.step='end'; tbStop(); }
  else { tb.cur=(tb.cur+1)%tb.pl.length;
    if(tb.g==='stuck') while(!tb.pl[tb.cur].tasks.some(function(x){ return !x.played; })) tb.cur=(tb.cur+1)%tb.pl.length;   /* someone with no card left is skipped */
    tb.step='pass'; }
  if(tbMinT){ clearInterval(tbMinT); tbMinT=null; }
  renderTable();
  var b=document.getElementById('tbBox'); if(b) b.scrollIntoView({block:'start'});
}
function tbPairLabel(k){ return esc(t('tb.pair',{n:k+1}))+': '+bdi(tb.pl.filter(function(p){ return p.team===k; }).map(function(p){ return p.n; }).join(' + ')); }
function tbBoard(){
  if(tb.mode==='co'){
    return '<div class="tb-board"><span class="tb-goal">'+esc(t(tb.g==='stuck'?'tb.path':tb.g==='mean'?'tb.mn.tree':tb.g==='gl'?'tb.gl.board':tb.g==='sp'?'tb.sp.board':tb.g==='ur'?'tb.ur.board':'tb.goal',{n:tb.done, g:tb.goal}))+'</span>'+
      (tb.end ? '<span class="tb-clock numf" id="tbClock" role="timer">'+Math.floor(tbLeft()/60)+':'+('0'+tbLeft()%60).slice(-2)+'</span>' : '')+'</div>';
  }
  if(tb.mode==='pair') return '<div class="tb-board">'+[0,1].map(function(k){ return '<span class="tb-sc'+(tb.pl[tb.cur].team===k?' on':'')+'">'+tbPairLabel(k)+' <b class="numf">'+tbTeamPts(k)+'</b></span>'; }).join('')+'</div>';
  return '<div class="tb-board">'+tb.pl.map(function(p,i){ return '<span class="tb-sc'+(i===tb.cur?' on':'')+'">'+bdi(p.n)+' <b class="numf">'+p.pts+'</b></span>'; }).join('')+'</div>';
}
/* clarity: the turn's four steps, who does what now, read aloud, and the practice turn's pointer */
var TB_RHY=[['card','🃏'],['think','💭'],['show','👀'],['pt','⭐']];
function tbRhythm(n){ return '<ol class="tb-rhy" aria-label="'+esc(t('tb.rhy'))+'">'+TB_RHY.map(function(r,i){
  return '<li class="'+(i<n?'done':i===n?'on':'')+'"'+(i===n?' aria-current="step"':'')+'><span aria-hidden="true">'+r[1]+'</span><small>'+esc(t('tb.rhy.'+r[0]))+'</small></li>'; }).join('')+'</ol>'; }
function tbRole(who,txt){ var c=cur==='fr' ? '\u00a0:' : ':';
  return '<p class="tb-role'+(who==null?' all':'')+'"><span class="tb-rw" aria-hidden="true">'+(who==null?'👥':'👤')+'</span><span><b>'+(who==null?esc(t('tb.all')):bdi(who))+c+'</b> '+esc(txt)+'</span></p>'; }
var TB_LANG={he:'he-IL', en:'en-GB', fr:'fr-FR', ru:'ru-RU', ar:'ar'};
function tbVoice(){ if(!('speechSynthesis' in window) || typeof SpeechSynthesisUtterance==='undefined') return false;
  var vs=speechSynthesis.getVoices(); if(!vs.length) return true;   /* voices load late: offer the button, the phone picks a voice */
  return vs.filter(function(v){ return (v.lang||'').toLowerCase().indexOf(cur)===0; })[0] || false; }
function tbSay(txt){ return tbVoice() ? '<button type="button" class="tb-say" data-tbsay="'+esc(txt)+'" aria-label="'+esc(t('tb.say'))+'" title="'+esc(t('tb.say'))+'">🔊</button>' : ''; }
function tbSpeak(txt){ try{ var v=tbVoice(), u=new SpeechSynthesisUtterance(txt); speechSynthesis.cancel(); u.lang=TB_LANG[cur]||cur; if(v && v!==true) u.voice=v; u.rate=.9; speechSynthesis.speak(u); }catch(e){} }
function tbTip(k){ return tb.prac ? '<p class="tb-tip" role="note"><span aria-hidden="true">👇</span> '+esc(t(k))+'</p>' : ''; }
function tbPracEnd(){   /* the practice turn counts for nothing: back to a clean board (a played secret card stays played) */
  tb.prac=false; tbSet.pracDone[tb.g]=true; tb.done=0; tb.hist=[];
  tb.pl.forEach(function(p){ p.pts=0; p.paths={}; p.got=[]; });
  if(tb.g==='stuck') tb.goal=tbStLeft();
  if(tbMinT){ clearInterval(tbMinT); tbMinT=null; }
}
function tbNextIdx(){ var n=tb.pl.length, j=(tb.cur+1)%n;
  if(tb.g==='stuck') for(var k=0;k<n && !tb.pl[j].tasks.some(function(x){ return !x.played; });k++) j=(j+1)%n;
  return j; }
function tbNextBtn(){
  var lab=tb.prac ? t('tb.next') : tbWinner() ? t('tb.toend') : null, nx=tb.pl[tbNextIdx()].n;
  return '<button class="btn btn-primary btn-block" id="tbNext">'+(lab ? esc(lab) : tbT('tb.nextto',nx))+'</button>'; }
function tbCardHtml(emo,txt){ return '<div class="tb-card">'+tbSay(txt)+'<span class="tb-emo" aria-hidden="true">'+emo+'</span><p class="tb-txt">'+esc(txt)+'</p></div>'; }
function tbTurnEnd(){ if(tbMinT){ clearInterval(tbMinT); tbMinT=null; } if(tb.prac){ tbNext(); return; } tb.step='pt'; renderTable(); var b=document.getElementById('tbBox'); if(b) b.scrollIntoView({block:'start'}); }
function tbPtHtml(){
  var T=tb.turn0||{pts:[],done:0}, rows=[];
  if(tb.mode==='co') rows.push(esc(t(tb.done>T.done ? 'tb.pt.co' : 'tb.pt.none')));
  else tb.pl.forEach(function(p,i){ var d=p.pts-(T.pts[i]||0); if(d>0) rows.push(d===1 ? tbT('tb.pt.one',p.n) : d===2 ? tbT('tb.pt.two',p.n) : tbT('tb.pt.n',p.n,{k:d})); });
  if(!rows.length) rows.push(esc(t('tb.pt.none')));
  return tbRhythm(3)+'<div class="tb-ptbox" role="status">'+rows.map(function(r){ return '<p class="tb-pt">'+r+'</p>'; }).join('')+'</div>'+tbNextBtn();
}
/* who does what now, for the five games built on secret, guess and reveal */
function tbGuide(p){
  var g=tb.g, s=tb.step, G=function(n,me,all,tip,x){ return {n:n, me:me, all:all, tip:tip, x:x}; }, away=t('tb.r.away'), guess=t('tb.r.guess');
  if((g==='gl' || g==='sp' || g==='ur') && s==='secret' && !tb.peek) return G(0,t('tb.r.peek'),away,'tb.pr.peek');
  if(s==='who') return G(2,t('tb.r.mark'),null,'tb.pr.who');
  if(g==='gl'){ if(s==='secret') return G(1,t('tb.gl.r.say'),away,'tb.pr.hide'); if(s==='guess') return G(1,t('tb.gl.r.tell'),guess,'tb.pr.reveal'); return G(2,null,t('tb.gl.r.good'),'tb.pr.said'); }
  if(g==='sp'){ if(s==='secret') return G(1,t('tb.sp.r.pick'),away,'tb.pr.pick2'); if(s==='tell') return G(1,t('tb.sp.r.tell'),away,'tb.pr.hide'); if(s==='guess') return G(1,t('tb.sp.r.tell'),guess,'tb.pr.reveal');
    return G(2,t('tb.sp.r.say'),null,'tb.pr.said',{n:tb.pl[tb.rec].n, txt:t('tb.sp.r.thx')}); }
  if(g==='ur'){ if(s==='secret') return G(1,t('tb.ur.r.place'),away,'tb.pr.pick'); if(s==='guess') return G(1,t('tb.r.wait'),guess,'tb.pr.reveal'); return G(2,t('tb.ur.r.why'),null,'tb.pr.cont'); }
  if(g==='stuck'){ if(s==='guess') return G(1,t('tb.st.r.mime'),guess,'tb.pr.reveal'); if(s==='steps') return G(2,t('tb.st.r.step'),t('tb.st.r.help'),'tb.pr.step');
    if(s==='when') return G(2,t('tb.st.r.when'),null,'tb.pr.when'); return G(3,t('tb.st.r.min'),t('tb.st.r.cheer'),'tb.pr.min'); }
  return G(1,null,t('tb.mn.r.all'),'tb.pr.mean',{n:tbMnWho().n, txt:t('tb.mn.r.add')});
}
function tbGuideHtml(p){
  var G=tbGuide(p);
  return tbRhythm(G.n)+(G.me ? tbRole(p.n,G.me) : '')+(G.x ? tbRole(G.x.n,G.x.txt) : '')+(G.all ? tbRole(null,G.all) : '')+tbTip(G.tip);
}
function renderTable(){
  var box=document.getElementById('tbBox'); if(!box) return;
  var gb=document.getElementById('gmBox'); if(gb) gb.hidden=!!tb;
  if(!tb){
    tbStop();
    box.innerHTML='<div class="tb-head"><b>'+ic('users')+esc(t('tb.t'))+'</b><small>'+esc(t('tb.s'))+'</small></div><div class="tb-games">'+
      ['circle','stuck','mean','gl','sp','ur'].map(function(g){
        return '<div class="tb-game"><button type="button" class="gm-card" data-tbg="'+g+'"><span class="gm-ic tb-gic" aria-hidden="true">'+TB_EMO[g]+'</span>'+
          '<span class="gm-txt"><b>'+esc(tbName(g))+'</b><small>'+esc(tbSub(g))+'</small></span></button>'+
          '<a class="tb-kit" href="'+tbKit(g)+'" target="_blank" rel="noopener">'+ic('book')+'<span>'+esc(t('tb.print'))+'</span></a></div>'; }).join('')+'</div>';
    box.querySelectorAll('[data-tbg]').forEach(function(b){ b.addEventListener('click',function(){ tbOpen(b.dataset.tbg); }); });
    return;
  }
  var h='<div class="tb-top"><b><span aria-hidden="true">'+TB_EMO[tb.g]+'</span> '+esc(tbName(tb.g))+'</b></div>';
  if(tb.step==='setup'){
    var pairBad=tbSet.mode==='pair' && !tbPairOk(), young=tbSet.ver==='a1';
    h+='<p class="tb-lab">'+esc(t('tb.ver'))+'</p><div class="t3seg tb-seg five">'+['a1','a2','a4','a5','a3'].map(function(v){
        return '<button type="button" data-tbv="'+v+'" class="'+(tbSet.ver===v?'on':'')+'" aria-pressed="'+(tbSet.ver===v)+'">'+esc(t('tb.v.'+v))+'</button>'; }).join('')+'</div>'+
      '<p class="tb-lab">'+esc(t('tb.players'))+'</p><div class="tb-pls">'+tbSet.names.map(function(n,i){
        var ph=t('tb.pl',{n:i+1});
        return '<div class="tb-pl">'+(tbSet.mode==='pair' ? '<span class="tb-team t'+(i%2)+'">'+(i%2+1)+'</span>' : '')+
          '<input type="text" maxlength="20" data-tbn="'+i+'" value="'+esc(n)+'" placeholder="'+esc(ph)+'" aria-label="'+esc(ph)+'">'+
          (tbSet.names.length>2 ? '<button type="button" class="tb-x" data-tbx="'+i+'" aria-label="'+esc(t('tb.rm',{n:n||ph}))+'">'+ic('x')+'</button>' : '')+'</div>'; }).join('')+'</div>'+
      (tbSet.names.length<6 ? '<button type="button" class="btn btn-quiet btn-sm tb-add" id="tbAdd">'+ic('plus')+'<span>'+esc(t('tb.add'))+'</span></button>' : '')+
      '<p class="tb-lab">'+esc(t('tb.mode'))+'</p><div class="t3seg tb-seg three">'+['co','solo','pair'].map(function(m){
        return '<button type="button" data-tbm="'+m+'" class="'+(tbSet.mode===m?'on':'')+'" aria-pressed="'+(tbSet.mode===m)+'">'+esc(t('tb.m.'+m))+'</button>'; }).join('')+'</div>'+
      tbAbout(tb.g, tbSet.mode, tbSet.ver, tbSet.names.length)+(pairBad ? '<p class="tb-desc bad">'+esc(t('tb.ab.need'))+'</p>' : '')+
      '<button class="btn btn-primary btn-block" id="tbGo"'+(pairBad?' disabled':'')+'>'+esc(t('tb.start'))+'</button>'+
      '<button class="btn btn-quiet btn-sm tb-quit" id="tbQuit">'+esc(t('gm.done'))+'</button>';
    box.innerHTML=h;
    box.querySelectorAll('[data-tbv]').forEach(function(b){ b.addEventListener('click',function(){ tbSet.ver=b.dataset.tbv; renderTable(); }); });
    box.querySelectorAll('[data-tbm]').forEach(function(b){ b.addEventListener('click',function(){ tbSet.mode=b.dataset.tbm; renderTable(); }); });
    box.querySelectorAll('[data-tbn]').forEach(function(inp){ inp.addEventListener('input',function(){ tbSet.names[+inp.dataset.tbn]=inp.value; }); });
    box.querySelectorAll('[data-tbx]').forEach(function(b){ b.addEventListener('click',function(){ tbSet.names.splice(+b.dataset.tbx,1); renderTable(); }); });
    var ad=box.querySelector('#tbAdd'); if(ad) ad.addEventListener('click',function(){ tbSet.names.push(''); renderTable(); var ins=box.querySelectorAll('[data-tbn]'); ins[ins.length-1].focus(); });
    box.querySelector('#tbGo').addEventListener('click',tbStart);
    box.querySelector('#tbQuit').addEventListener('click',function(){ tb=null; renderTable(); });
    return;
  }
  if(tb.step==='learn'){ box.innerHTML=h+tbUrLearn()+'<button class="btn btn-quiet btn-sm tb-quit" id="tbQuit">'+esc(t('gm.done'))+'</button>'; tbBindLearn(box); return; }
  if(tb.step==='prep'){ box.innerHTML=h+tbPrep()+'<button class="btn btn-quiet btn-sm tb-quit" id="tbQuit">'+esc(t('gm.done'))+'</button>'; tbBindPrep(box); return; }
  var p=tb.pl[tb.cur], pn=p.n;
  if(tb.step==='end'){ tbEnd(box,h); return; }
  if(tb.prac) h+='<div class="tb-prac" role="note"><b>'+esc(t('tb.pr.t'))+'</b><button type="button" class="btn btn-quiet btn-sm" id="tbPracSkip">'+esc(t('tb.pr.skip'))+'</button></div>';
  h+=tbBoard();
  if(tb.step==='ready') h+='<div class="tb-pass"><p class="tb-who">'+esc(t('tb.pr.done'))+'</p><button class="btn btn-primary btn-block" id="tbReady">'+esc(t('tb.pr.go'))+'</button></div>';
  else if(tb.step==='pass'){
    var sec=tb.g==='gl' || tb.g==='sp' || tb.g==='ur';
    h+=tbRhythm(0)+'<div class="tb-pass"><p class="tb-who">'+tbT('tb.turn',pn)+'</p>'+(tb.mode==='pair' ? '<p class="tb-desc">'+esc(t('tb.pair',{n:p.team+1}))+'</p>' : '')+
      (tb.g==='sp' ? '<p class="tb-desc">'+tbT2('tb.sp.for',pn,tb.pl[tbSpRecip()].n)+'</p>' : '')+tbRole(null,sec ? t('tb.r.pass.sec',{n:pn}) : t('tb.c.r.pass'))+tbTip('tb.pr.pass')+'<button class="btn btn-primary btn-block" id="tbDraw"><span aria-hidden="true">🃏</span> '+esc(t('tb.go'))+'</button></div>'+
      '<details class="tb-aboutd"><summary>'+esc(t('tb.ab.t'))+'</summary>'+tbAbout(tb.g, tb.mode, tb.ver, tb.pl.length)+'</details>'+
      (tb.g==='ur' ? '<details class="tb-aboutd"><summary>'+esc(t('tb.ur.l.det'))+'</summary>'+tbUrDefs()+'</details>' : '');
  }
  else if(tb.step==='pt') h+=tbPtHtml();
  else if(tb.g==='circle') h+=tbCircle(p);
  else if(tb.g==='mean') h+=tbGuideHtml(p)+tbMean(p);
  else if(tb.g==='gl') h+=tbGuideHtml(p)+tbGl(p);
  else if(tb.g==='sp') h+=tbGuideHtml(p)+tbSp(p);
  else if(tb.g==='ur') h+=tbGuideHtml(p)+tbUr(p);
  else h+=tbGuideHtml(p)+tbStuck(p);
  h+='<button class="btn btn-quiet btn-sm tb-quit" id="tbQuit">'+esc(t('tb.quit'))+'</button>';
  box.innerHTML=h;
  var dr=box.querySelector('#tbDraw'); if(dr) dr.addEventListener('click',function(){ tbDraw(); renderTable(); });
  box.querySelector('#tbQuit').addEventListener('click',function(){ tb.step='end'; tb.quit=true; tbStop(); renderTable(); });
  tbBind(box);
}
/* "In my control?": sort, explain, and for a card in the cloud find what is in my control */
function tbCircle(p){
  var v=tb.ver, i=tb.card, truth=i<TB_IN[v] ? 'in' : 'out', key='tb.c.'+v+'.'+(i+1), txt=t(key), pn=p.n;
  var card='<div class="tb-card'+(tb.ans?' sm':'')+'">'+tbSay(txt+'. '+t('tb.c.q'))+'<span class="tb-emo" aria-hidden="true">'+TB_C[v][i]+'</span><p class="tb-txt">'+esc(txt)+'</p></div>';
  var opt=function(a,on){ return '<button type="button" class="gm-opt'+(on?'':(a===truth?' best':'')+(a===tb.ans?' picked':''))+'"'+(on?' data-tba="'+a+'"':' disabled')+'><span aria-hidden="true">'+(a==='in'?'✋':'☁️')+'</span><span>'+esc(t('tb.'+a))+'</span></button>'; };
  if(!tb.ans){
    return tbRhythm(1)+tbRole(pn,t('tb.c.r.card'))+card+'<p class="tb-bigq">'+esc(t('tb.c.q'))+'</p><p class="tb-small tb-mid">'+esc(t('tb.c.why'))+'</p>'+tbTip('tb.pr.card')+
      '<div class="gm-opts two tb-circ">'+opt('in',1)+opt('out',1)+'</div>'+tbRole(null,t('tb.c.r.listen'));
  }
  var ok=tb.ans===truth, open=truth==='out' && !tb.what;
  /* after the answer: the card shrinks and one line shows the circle it belongs in, so the next step stays in view */
  var h=tbRhythm(open?2:3)+card+'<p class="tb-ansl"><span aria-hidden="true">'+(truth==='in'?'✋':'☁️')+'</span> '+esc(t('tb.'+truth))+'</p>'+
    '<div class="gm-fb '+(ok?'good':'soft')+'" role="status"><p>'+esc(ok ? t('tb.ok') : '💡 '+t('tb.'+truth+'.x'))+'</p>'+(ok?'':'<p class="tb-small">'+esc(t('tb.talk'))+'</p>')+'</div>';
  if(open){
    var hint=t(key+'.h'); if(hint===key+'.h') hint=t('tb.hint0');
    return h+'<div class="tb-what">'+tbRole(null,t('tb.c.r.what'))+'<p class="tb-q">'+esc(t('tb.what'))+'</p><details class="tb-hint"><summary>'+esc(t('tb.hint'))+'</summary><p>'+esc(hint)+'</p></details>'+tbTip('tb.pr.what')+
      '<div class="tb-row"><button class="btn btn-primary" data-tbw="1">'+esc(t('tb.found'))+(tb.mode==='co'||tb.prac?'':' <bdi dir="ltr">+1</bdi>')+'</button><button class="btn btn-quiet" data-tbw="0">'+esc(t('tb.skip'))+'</button></div></div>';
  }
  var got=(ok?1:0)+(tb.whatOk?1:0);
  var pt=tb.prac ? '' : tb.mode==='co' ? esc(t(tb.coStep ? 'tb.pt.co' : 'tb.pt.none')) : got ? tbT(got>1 ? 'tb.pt.two' : 'tb.pt.one', pn) : esc(t('tb.pt.none'));
  return h+(pt ? '<p class="tb-pt" role="status">'+pt+'</p>' : '')+tbTip('tb.pr.next')+tbNextBtn();
}
/* "What gives it meaning?": a situation and a path; the player answers first, then everyone adds one idea */
/* "What gives it meaning?": the card brings a worked example (a meaning and its why), then, around the
   table from the player whose turn it is, everyone adds as many meanings as they can, each with its
   "because", tagged with its path. Whoever has no more ideas passes; the card ends when all have passed. */
function tbMnRound(){
  var ex=tb.real==null ? TB_MNX[tb.ver][tb.card] : null, u={}; if(ex) u[ex]=1;
  tb.mr={i:tb.cur, out:{}, n:0, used:u};
}
function tbMnWho(){ return tb.pl[tb.mr.i]; }
function tbMean(p){
  var v=tb.ver, i=tb.card, R=tb.mr, W=tbMnWho();
  var h=tbCardHtml(tb.real!=null ? '✏️' : TB_MN[v][i], tb.real!=null ? tb.real : t('tb.mn.'+v+'.'+(i+1)));
  if(tb.real==null){ var P=tbPathOf(TB_MNX[v][i]);
    h+='<div class="tb-path tb-ex" style="--c:'+P[2]+'"><b>'+esc(t('tb.mn.exl'))+' · <span aria-hidden="true">'+P[1]+'</span> '+esc(t('tb.mn.p.'+P[0]))+'</b><p>'+esc(t('tb.mn.x.'+v+'.'+(i+1)))+'</p></div>'; }
  else h+='<p class="tb-desc">'+esc(t('tb.mn.own'))+'</p>';
  if(!R.n) h+=(tb.realEdit ? '<div class="tb-row"><input type="text" class="tl2-in" id="tbRealIn" maxlength="80" placeholder="'+esc(t('tb.mn.editph'))+'"><button class="btn btn-primary" id="tbRealOk">'+ic('check')+'</button></div>'
      : '<button type="button" class="tb-link" id="tbReal">'+esc(t('tb.mn.edit'))+'</button>');
  h+='<p class="tb-desc">'+esc(t('tb.mn.rule'))+(tb.mode==='co' ? '' : ' '+esc(t('tb.mn.bonus')))+'</p>';
  h+='<div class="tb-row tb-mnbar"><span class="tb-goal" role="status">'+esc(t('tb.mn.count',{n:R.n}))+'</span>'+
    (R.end ? '<span class="tb-clock numf" id="tbMnClock" role="timer">'+tbMnLeft()+'</span>' : '<button type="button" class="btn btn-quiet btn-sm" id="tbMnTime" title="'+esc(t('tb.mn.clock.s'))+'">'+esc(t('tb.mn.clock'))+'</button>')+'</div>';
  h+='<p class="gm-ask">'+tbT('tb.mn.more',W.n)+'</p><div class="tb-steps tb-mnp">'+TB_MNP.map(function(x){
    return '<button type="button" class="tb-step" style="--c:'+x[2]+'" data-tbmp="'+x[0]+'"><span class="tb-se" aria-hidden="true">'+x[1]+'</span><span><b>'+esc(t('tb.mn.p.'+x[0]))+(tb.mode!=='co' && !R.used[x[0]] ? ' <bdi dir="ltr">+1</bdi>' : '')+'</b><small>'+esc(t('tb.mn.p.'+x[0]+(v==='a1'?'.qy':'.q')))+'</small></span></button>'; }).join('')+'</div>'+
    '<div class="tb-row"><button class="btn btn-quiet" id="tbMnPass">'+esc(t('tb.mn.pass'))+'</button>'+(R.n ? '' : '<button class="btn btn-quiet" id="tbMnOther">'+esc(t('tb.mn.other'))+'</button>')+'</div>'+
    '<details class="tb-hint"><summary>'+esc(t('tb.mn.ideas'))+'</summary>'+TB_MNP.map(function(x){ return '<p>'+x[1]+' '+esc(t('tb.mn.p.'+x[0]+'.ex'))+'</p>'; }).join('')+'</details>';
  return h;
}
function tbMnLeft(){ var s=Math.max(0,Math.round((tb.mr.end-Date.now())/1000)); return Math.floor(s/60)+':'+('0'+s%60).slice(-2); }
/* the next player in the round who still has ideas; null when everyone has passed */
function tbMnStep(){
  var R=tb.mr, n=tb.pl.length;
  for(var k=1;k<=n;k++){ var j=(R.i+k)%n; if(!R.out[j]){ R.i=j; return true; } }
  return false;
}
function tbMnCardEnd(){ if(tbMinT){ clearInterval(tbMinT); tbMinT=null; } tb.realEdit=false; tbTurnEnd(); }
function tbMnAdd(k){
  var R=tb.mr, W=tbMnWho();
  R.n++; tb.hist.push({path:k, who:R.i});
  if(tb.mode==='co') tb.done++;
  else { W.pts+=R.used[k] ? 1 : 2; }
  W.paths[k]=1; R.used[k]=1;
  if(tbWinner()){ tbMnCardEnd(); return; }
  if(!tbMnStep()) tbMnCardEnd(); else renderTable();
}
function tbMnPass(){ var R=tb.mr; R.out[R.i]=1; if(!tbMnStep()) tbMnCardEnd(); else renderTable(); }
/* "Balanced thinking": the player looks at secret glasses and says a thought through them, everyone
   guesses which glasses, and then everyone says it together with balanced thinking */
function tbGl(p){
  var v=tb.ver, i=tb.card, G=tbGlOf(tb.lens), gk='tb.gl.g.'+tb.lens;
  var h=tbCardHtml(tb.real!=null ? '✏️' : TB_GL[v][i], tb.real!=null ? tb.real : t('tb.gl.'+v+'.'+(i+1)));
  var lenses=function(rev){ return '<div class="gm-opts two tb-circ tb-lenses">'+tbGlKeys().map(function(k){ var x=tbGlOf(k);
    return '<button type="button" class="gm-opt'+(rev && k===tb.lens ? ' best' : '')+'" style="--c:'+x[2]+'" disabled><span aria-hidden="true">'+x[1]+'</span><span>'+esc(t('tb.gl.g.'+k))+'</span></button>'; }).join('')+'</div>'; };
  if(tb.step==='secret'){
    if(!tb.peek){
      h+=(tb.realEdit ? '<div class="tb-row"><input type="text" class="tl2-in" id="tbRealIn" maxlength="80" placeholder="'+esc(t('tb.gl.editph'))+'"><button class="btn btn-primary" id="tbRealOk">'+ic('check')+'</button></div>'
          : '<button type="button" class="tb-link" id="tbReal">'+esc(t('tb.gl.edit'))+'</button>');
      return h+'<p class="gm-ask">'+tbT('tb.gl.peek',p.n)+'</p><button class="btn btn-primary btn-block" id="tbPeek">'+esc(t('tb.gl.peekb'))+'</button>';
    }
    return h+'<div class="tb-path" style="--c:'+G[2]+'"><b><span aria-hidden="true">'+G[1]+'</span> '+esc(t(gk))+'</b><p>'+esc(t(gk+'.d'))+'</p><p class="tb-small">'+esc(t(gk+'.ex'))+'</p></div>'+
      '<p class="tb-q">'+esc(t('tb.gl.say'))+'</p><button class="btn btn-primary btn-block" id="tbHide">'+esc(t('tb.gl.hide'))+'</button>';
  }
  if(tb.step==='guess') return h+'<p class="gm-ask">'+esc(t('tb.gl.guess'))+'</p>'+lenses(false)+'<button class="btn btn-primary btn-block" id="tbReveal">'+esc(t('tb.gl.reveal'))+'</button>';
  if(tb.step==='who'){
    var others=tb.pl.map(function(x,j){ return {x:x,j:j}; }).filter(function(o){ return o.j!==tb.cur; });
    return h+lenses(true)+'<p class="tb-q">'+esc(t('tb.who'))+'</p>'+(tb.mode==='pair'?'<p class="tb-desc">'+esc(t('tb.who.p'))+'</p>':'')+
      '<div class="tb-whos">'+others.map(function(o){ var two=tb.mode==='pair' && o.x.team===p.team;
        return '<button type="button" class="tb-chip'+(tb.got[o.j]?' on':'')+'" data-tbgot="'+o.j+'" aria-pressed="'+!!tb.got[o.j]+'">'+(tb.got[o.j]?'✓ ':'')+bdi(o.x.n)+(two?' <bdi dir="ltr">×2</bdi>':'')+'</button>'; }).join('')+'</div>'+
      '<button class="btn btn-primary btn-block" id="tbGlWho">'+esc(t('tb.cont'))+'</button>';
  }
  return h+lenses(true)+'<p class="tb-q">'+esc(t(tb.lens==='good' ? 'tb.gl.good2' : 'tb.gl.good'))+'</p><ul class="tb-three">'+
    ['😕','🌱','👣'].map(function(e,j){ return '<li><span aria-hidden="true">'+e+'</span><span>'+esc(t('tb.gl.q.'+(j+1)))+'</span></li>'; }).join('')+'</ul>'+
    '<button class="btn btn-primary btn-block" id="tbGlOk">'+esc(t('tb.gl.said'))+'</button>';
}
/* "Important or urgent?": the task is open to all, the square is chosen in secret, everyone guesses,
   one sentence why, and an important task with no deadline gets a day, a time and a place */
function tbUr(p){
  var h=tbCardHtml(tb.real!=null ? '✏️' : TB_UR[tb.ver][tb.card], tbUrTask());
  var squares=function(pick,rev){ return '<div class="gm-opts two tb-circ tb-lenses tb-quad">'+TB_URQ.map(function(x){
    return '<button type="button" class="gm-opt'+(rev && x[0]===tb.qk ? ' best' : '')+'" style="--c:'+x[2]+'" '+(pick ? 'data-tbur="'+x[0]+'"' : 'disabled')+'><span aria-hidden="true">'+x[1]+'</span><span><b>'+esc(tbUrName(x[0]))+'</b><small>'+esc(t('tb.ur.q.'+x[0]+'.d'))+'</small></span></button>'; }).join('')+'</div>'; };
  if(tb.step==='secret'){
    if(!tb.peek){
      h+=(tb.realEdit ? '<div class="tb-row"><input type="text" class="tl2-in" id="tbRealIn" maxlength="80" placeholder="'+esc(t('tb.ur.editph'))+'"><button class="btn btn-primary" id="tbRealOk">'+ic('check')+'</button></div>'
          : '<button type="button" class="tb-link" id="tbReal">'+esc(t('tb.ur.edit'))+'</button>');
      return h+'<p class="gm-ask">'+tbT('tb.sp.peek',p.n)+'</p><button class="btn btn-primary btn-block" id="tbPeek">'+esc(t('tb.gl.peekb'))+'</button>';
    }
    return h+'<p class="tb-q">'+esc(t('tb.ur.place'))+'</p>'+squares(true,false);
  }
  if(tb.step==='guess') return h+'<p class="gm-ask">'+tbT('tb.ur.guess',p.n)+'</p>'+squares(false,false)+'<button class="btn btn-primary btn-block" id="tbReveal">'+esc(t('tb.gl.reveal'))+'</button>';
  if(tb.step==='who'){
    var others=tb.pl.map(function(x,j){ return {x:x,j:j}; }).filter(function(o){ return o.j!==tb.cur; });
    return h+squares(false,true)+'<p class="tb-q">'+esc(t('tb.who'))+'</p>'+(tb.mode==='pair'?'<p class="tb-desc">'+esc(t('tb.who.p'))+'</p>':'')+
      '<div class="tb-whos">'+others.map(function(o){ var two=tb.mode==='pair' && o.x.team===p.team;
        return '<button type="button" class="tb-chip'+(tb.got[o.j]?' on':'')+'" data-tbgot="'+o.j+'" aria-pressed="'+!!tb.got[o.j]+'">'+(tb.got[o.j]?'✓ ':'')+bdi(o.x.n)+(two?' <bdi dir="ltr">×2</bdi>':'')+'</button>'; }).join('')+'</div>'+
      '<button class="btn btn-primary btn-block" id="tbGlWho">'+esc(t('tb.cont'))+'</button>';
  }
  h+=squares(false,true)+'<p class="tb-q">'+tbT('tb.ur.why',p.n)+'</p>';
  if(tb.qk==='plan') return h+'<div class="tb-go"><p class="tb-q">'+esc(t('tb.ur.when.t'))+'</p><p class="tb-desc">'+esc(t('tb.ur.when.s'))+'</p>'+tbUrChips('data-tburw',tb.urW)+
    '<input type="text" class="tl2-in" id="tbUrWhere" maxlength="60" placeholder="'+esc(t('tb.ur.when.ph'))+'" value="'+esc(tb.urWhere||'')+'"></div>'+
    '<button class="btn btn-primary btn-block" id="tbUrOk">'+esc(t('tb.ur.planned'))+'</button>';
  return h+'<p class="tb-pickstep">'+tbUrOf(tb.qk)[1]+' '+esc(t('tb.ur.q.'+tb.qk+'.tip'))+'</p><button class="btn btn-primary btn-block" id="tbUrOk">'+esc(t('tb.cont'))+'</button>';
}
/* "Important or urgent?" opens by defining the two words, each with examples, then a practice case
   answered together, so that the first turns are about the person and not about the words */
function tbUrDefs(){
  return '<div class="tb-about tb-defs"><p><b>'+esc(t('tb.ur.l.imp'))+'</b> '+esc(t('tb.ur.l.imp.ex'))+'</p><p><b>'+esc(t('tb.ur.l.urg'))+'</b> '+esc(t('tb.ur.l.urg.ex'))+'</p><p>'+esc(t('tb.ur.l.both'))+'</p></div>';
}
function tbUrLearn(){
  var h='<h3 class="tb-lt">'+esc(t('tb.ur.l.t'))+'</h3>'+tbUrDefs()+'<h3 class="tb-lt">'+esc(t('tb.ur.l.pt'))+'</h3><p class="tb-case">'+esc(t('tb.ur.l.case'))+'</p>';
  h+=(tb.urL ? '' : '<p class="tb-desc">'+esc(t('tb.ur.l.ask'))+'</p>')+'<div class="gm-opts two tb-circ tb-lenses tb-quad">'+TB_URQ.map(function(x){
    return '<button type="button" class="gm-opt'+(tb.urL && x[0]==='now' ? ' best' : '')+(tb.urL===x[0] && x[0]!=='now' ? ' on' : '')+'" style="--c:'+x[2]+'" data-tbul="'+x[0]+'" aria-pressed="'+(tb.urL===x[0])+'"><span aria-hidden="true">'+x[1]+'</span><span><b>'+esc(tbUrName(x[0]))+'</b><small>'+esc(t('tb.ur.q.'+x[0]+'.d'))+'</small></span></button>'; }).join('')+'</div>';
  if(tb.urL) h+='<div class="tb-about" role="status"><p>'+esc(t('tb.ur.l.ans'))+'</p><p>'+esc(t('tb.ur.l.if1'))+'</p><p>'+esc(t('tb.ur.l.if2'))+'</p></div>';
  return h+'<button class="btn btn-primary btn-block" id="tbLearnGo">'+esc(t('tb.ur.l.go'))+'</button>';
}
function tbBindLearn(box){
  box.querySelectorAll('[data-tbul]').forEach(function(b){ b.addEventListener('click',function(){ tb.urL=b.dataset.tbul; renderTable(); var a=box.querySelector('[role=status]'); if(a) a.scrollIntoView({block:'nearest'}); }); });
  box.querySelector('#tbLearnGo').addEventListener('click',function(){ tb.step='pass'; renderTable(); });
  box.querySelector('#tbQuit').addEventListener('click',function(){ tbStop(); tb=null; renderTable(); });
}
/* "I spotted a strength in you": pick in secret the strength really seen in the receiver, tell the moment
   without naming it, everyone guesses, then the full sentence, and the receiver only says thank you */
function tbSp(p){
  var R=tb.pl[tb.rec], rn=R.n, h='<p class="tb-picked">'+tbT2('tb.sp.for',p.n,rn)+'</p>';
  var card=function(k,cls,attr){ return '<button type="button" class="tb-step tb-str'+(cls||'')+'" '+(attr||'disabled')+'><span class="tb-se" aria-hidden="true">'+tbSpEmo(k)+'</span><span><b>'+esc(tbSpName(k))+'</b><small>'+esc(tbSpLine(k))+'</small></span></button>'; };
  var opts=function(rev){ return '<div class="gm-opts two tb-circ tb-lenses">'+tb.guessOrder.map(function(k){
    return '<button type="button" class="gm-opt'+(rev && k===tb.pick ? ' best' : '')+'" style="--c:var(--acc)" disabled><span aria-hidden="true">'+tbSpEmo(k)+'</span><span>'+esc(tbSpName(k))+'</span></button>'; }).join('')+'</div>'; };
  if(tb.step==='secret'){
    if(!tb.peek) return h+'<p class="gm-ask">'+tbT('tb.sp.peek',p.n)+'</p><button class="btn btn-primary btn-block" id="tbPeek">'+esc(t('tb.gl.peekb'))+'</button>';
    h+='<p class="tb-q">'+tbT2('tb.sp.pick',p.n,rn)+'</p><div class="tb-steps">'+tb.opts.map(function(k){ return card(k,'','data-tbsp="'+k+'"'); }).join('')+'</div>'+
      '<div class="tb-row"><button class="btn btn-quiet" id="tbSpOther">'+esc(t('tb.sp.other'))+'</button><button class="btn btn-quiet" id="tbSpMom">'+esc(t('tb.sp.moment'))+'</button></div>';
    if(tb.mom!=null) h+=tbCardHtml(TB_SPM[tb.ver][tb.mom], t('tb.sp.m.'+tb.ver+'.'+(tb.mom+1)));
    return h;
  }
  if(tb.step==='tell') return h+card(tb.pick)+'<p class="tb-q">'+esc(t('tb.sp.tell'))+'</p><button class="btn btn-primary btn-block" id="tbHide">'+esc(t('tb.sp.hide'))+'</button>';
  if(tb.step==='guess') return h+'<p class="gm-ask">'+esc(t('tb.sp.guess'))+'</p>'+opts(false)+'<button class="btn btn-primary btn-block" id="tbReveal">'+esc(t('tb.gl.reveal'))+'</button>';
  if(tb.step==='who'){
    var others=tb.pl.map(function(x,j){ return {x:x,j:j}; }).filter(function(o){ return o.j!==tb.cur; });
    return h+opts(true)+'<p class="tb-q">'+esc(t('tb.who'))+'</p>'+(tb.mode==='pair'?'<p class="tb-desc">'+esc(t('tb.who.p'))+'</p>':'')+
      '<div class="tb-whos">'+others.map(function(o){ var two=tb.mode==='pair' && o.x.team===p.team;
        return '<button type="button" class="tb-chip'+(tb.got[o.j]?' on':'')+'" data-tbgot="'+o.j+'" aria-pressed="'+!!tb.got[o.j]+'">'+(tb.got[o.j]?'✓ ':'')+bdi(o.x.n)+(two?' <bdi dir="ltr">×2</bdi>':'')+'</button>'; }).join('')+'</div>'+
      '<button class="btn btn-primary btn-block" id="tbGlWho">'+esc(t('tb.cont'))+'</button>';
  }
  return h+card(tb.pick,' on')+'<p class="tb-q">'+esc(t('tb.sp.say'))+'</p><p class="tb-sent">'+esc(t('tb.sp.sent',{s:tbSpName(tb.pick)}))+'</p>'+
    '<p class="tb-desc">'+tbT2('tb.sp.thanks',p.n,rn)+'</p><button class="btn btn-primary btn-block" id="tbSpOk">'+esc(t('tb.sp.given'))+'</button>';
}
/* "What's stopping me?": everyone guesses the block, the player reveals it, a small step, and when */
/* "What's stopping me?": before the game every player, alone with the phone, picks 2-3 real things they put off
   (their own words, or an idea card that is really true for them) and marks in secret what really stops them */
function tbPrep(){
  var P=tb.pl[tb.prepI], v=tb.ver;
  if(!tb.prepPeek) return tbRole(null,t('tb.r.pass.sec',{n:P.n}))+'<div class="tb-pass"><p class="tb-who">'+tbT('tb.st.prep.t',P.n)+'</p><p class="tb-desc">'+esc(t('tb.st.prep.s'))+'</p><p class="tb-desc">'+esc(t('tb.st.prep.help'))+'</p>'+
    '<button class="btn btn-primary btn-block" id="tbPrepGo">'+esc(t('tb.gl.peekb'))+'</button></div>';
  if(tb.prepTask) return tbCardHtml(tb.prepTask.emo, tb.prepTask.t)+'<p class="tb-q">'+esc(t('tb.st.block'))+'</p><div class="tb-blocks">'+
    TB_BLOCKS.map(function(k){ return '<button type="button" class="tb-block b-'+k+'" data-tbpb="'+k+'">'+esc(t('tl2.r.'+k))+'</button>'; }).join('')+'</div>';
  if(!tb.prepIdeas) tb.prepIdeas=gmShuffle(TB_T[v].map(function(e,i){ return i; }));
  var has=P.tasks.map(function(x){ return x.t; }), ideas=tb.prepIdeas.filter(function(i){ return has.indexOf(t('tb.t.'+v+'.'+(i+1)))<0; }).slice(0,6);
  var h=tbRole(P.n,t('tb.st.r.prep'))+tbRole(null,t('tb.r.away'))+'<p class="tb-q">'+tbT('tb.st.prep.t',P.n)+'</p>';
  if(P.tasks.length) h+='<p class="tb-lab">'+esc(t('tb.st.mine'))+'</p><ul class="tb-mine">'+P.tasks.map(function(x,i){
    return '<li><span aria-hidden="true">'+x.emo+'</span><span>'+esc(x.t)+'</span><span aria-hidden="true">🔒</span><button type="button" class="tb-x" data-tbpx="'+i+'" aria-label="'+esc(t('tb.st.rm',{n:x.t}))+'">'+ic('x')+'</button></li>'; }).join('')+'</ul>';
  if(P.tasks.length<3) h+='<div class="tb-row"><input type="text" class="tl2-in" id="tbPrepIn" maxlength="60" placeholder="'+esc(t('tb.st.addph'))+'"><button class="btn btn-primary" id="tbPrepAdd" aria-label="'+esc(t('tb.st.addph'))+'">'+ic('plus')+'</button></div>'+
    '<p class="tb-desc">'+esc(t('tb.st.ideas'))+'</p><div class="tb-whos">'+ideas.map(function(i){ return '<button type="button" class="tb-chip" data-tbpi="'+i+'">'+TB_T[v][i]+' '+esc(t('tb.t.'+v+'.'+(i+1)))+'</button>'; }).join('')+'</div>'+
    '<button type="button" class="tb-link" id="tbPrepMore">'+esc(t('tb.st.more'))+'</button>';
  else h+='<p class="tb-desc">'+esc(t('tb.st.max'))+'</p>';
  return h+'<button class="btn btn-primary btn-block" id="tbPrepDone"'+(P.tasks.length?'':' disabled')+'>'+esc(t('tb.st.done'))+'</button>';
}
function tbBindPrep(box){
  var P=tb.pl[tb.prepI], v=tb.ver, q=function(id){ return box.querySelector(id); };
  q('#tbQuit').addEventListener('click',function(){ tb=null; renderTable(); });
  if(q('#tbPrepGo')) q('#tbPrepGo').addEventListener('click',function(){ tb.prepPeek=true; renderTable(); });
  var add=function(){ var i=q('#tbPrepIn'), x=(i.value||'').trim(); if(!x){ i.focus(); return; } tb.prepTask={t:x, emo:'✏️'}; renderTable(); };
  if(q('#tbPrepAdd')){ q('#tbPrepAdd').addEventListener('click',add); q('#tbPrepIn').addEventListener('keydown',function(e){ if(e.key==='Enter') add(); }); }
  box.querySelectorAll('[data-tbpi]').forEach(function(b){ b.addEventListener('click',function(){ var i=+b.dataset.tbpi; tb.prepTask={t:t('tb.t.'+v+'.'+(i+1)), emo:TB_T[v][i]}; renderTable(); }); });
  box.querySelectorAll('[data-tbpb]').forEach(function(b){ b.addEventListener('click',function(){ P.tasks.push({t:tb.prepTask.t, emo:tb.prepTask.emo, block:b.dataset.tbpb}); tb.prepTask=null; renderTable(); }); });
  box.querySelectorAll('[data-tbpx]').forEach(function(b){ b.addEventListener('click',function(){ P.tasks.splice(+b.dataset.tbpx,1); renderTable(); }); });
  if(q('#tbPrepMore')) q('#tbPrepMore').addEventListener('click',function(){ tb.prepIdeas=null; renderTable(); });
  if(q('#tbPrepDone')) q('#tbPrepDone').addEventListener('click',function(){
    tb.prepI++; tb.prepPeek=false; tb.prepIdeas=null; tb.prepTask=null;
    if(tb.prepI>=tb.pl.length){ tb.goal=tbStLeft(); tb.cur=0; tb.step='pass'; }
    renderTable(); var bx=document.getElementById('tbBox'); if(bx) bx.scrollIntoView({block:'start'}); });
}
function tbStuck(p){
  var pn=p.n, h=tbCardHtml(tb.task.emo, tb.task.t);
  if(tb.step==='guess'){
    return h+'<p class="tb-desc">'+esc(t('tb.st.mime'))+'</p><p class="gm-ask">'+tbT('tb.guess',pn)+'</p>'+
      '<div class="tb-blocks">'+TB_BLOCKS.map(function(k){ return '<button type="button" class="tb-block b-'+k+'" disabled>'+esc(t('tl2.r.'+k))+'</button>'; }).join('')+'</div>'+
      '<button class="btn btn-primary btn-block" id="tbStOpen">'+esc(t('tb.st.open'))+'</button><button type="button" class="tb-link" id="tbStSkip">'+esc(t('tb.st.skip'))+'</button>';
  }
  if(tb.step==='min'){
    var left=tb.minEnd ? Math.max(0,Math.ceil((tb.minEnd-Date.now())/1000)) : 60;
    return h+'<div class="tb-go"><p class="tb-q">'+esc(t('tb.st.min.t'))+'</p><p class="tb-desc">'+esc(t('tb.st.min.s'))+'</p><p class="tb-pickstep">'+(tb.stepEmo||'👣')+' '+esc(tb.stepTxt)+'</p>'+
      (tb.minEnd ? '<p class="tb-clock numf tb-min" id="tbMin" role="timer">'+Math.floor(left/60)+':'+('0'+left%60).slice(-2)+'</p>' : '<button class="btn btn-quiet btn-block" id="tbMinGo">'+esc(t('tb.st.min.go'))+'</button>')+'</div>'+
      '<div class="tb-row"><button class="btn btn-primary" id="tbMinOk">'+esc(t('tb.st.min.ok'))+'</button><button class="btn btn-quiet" id="tbMinNo">'+esc(t('tb.st.min.no'))+'</button></div>';
  }
  h+='<p class="tb-picked">🔓 '+esc(t('tl2.r.'+tb.block))+'</p>';
  if(tb.step==='who' || (tb.step==='steps' && tb.mode==='co')) h+='<p class="tb-q">'+tbT('tb.st.why',pn)+'</p>';
  if(tb.step==='who'){
    var others=tb.pl.map(function(x,j){ return {x:x,j:j}; }).filter(function(o){ return o.j!==tb.cur; });
    return h+'<p class="tb-q">'+esc(t('tb.who'))+'</p>'+(tb.mode==='pair'?'<p class="tb-desc">'+esc(t('tb.who.p'))+'</p>':'')+
      '<div class="tb-whos">'+others.map(function(o){ var two=tb.mode==='pair' && o.x.team===p.team;
        return '<button type="button" class="tb-chip'+(tb.got[o.j]?' on':'')+'" data-tbgot="'+o.j+'" aria-pressed="'+!!tb.got[o.j]+'">'+(tb.got[o.j]?'✓ ':'')+bdi(o.x.n)+(two?' <bdi dir="ltr">×2</bdi>':'')+'</button>'; }).join('')+'</div>'+
      '<button class="btn btn-primary btn-block" id="tbWho">'+esc(t('tb.cont'))+'</button>';
  }
  if(tb.step==='steps'){
    if(!tb.opts){
      var mine=gmShuffle(TB_S.map(function(s,j){ return j; }).filter(function(j){ return TB_S[j][0]===tb.block; })).slice(0,2),
          other=gmShuffle(TB_S.map(function(s,j){ return j; }).filter(function(j){ return TB_S[j][0]!==tb.block; }))[0];
      tb.opts=gmShuffle(mine.concat([other]));
    }
    return h+'<p class="tb-q">'+tbT('tb.steps',pn)+'</p><div class="tb-steps">'+tb.opts.map(function(j){
        return '<button type="button" class="tb-step b-'+TB_S[j][0]+'" data-tbs="'+j+'"><span class="tb-se" aria-hidden="true">'+TB_S[j][1]+'</span><span>'+esc(t('tb.s.'+(j+1)))+'</span></button>'; }).join('')+'</div>'+
      (tb.ownEdit ? '<div class="tb-row"><input type="text" class="tl2-in" id="tbOwnIn" maxlength="60" placeholder="'+esc(t('tb.ownph'))+'"><button class="btn btn-primary" id="tbOwnOk">'+ic('check')+'</button></div>'
        : '<button type="button" class="tb-link" id="tbOwn">'+esc(t('tb.own'))+'</button>');
  }
  /* when */
  return h+'<p class="tb-pickstep">👣 '+esc(tb.stepTxt)+'</p><p class="tb-q">'+esc(t('tb.when'))+'</p><div class="tb-whos">'+['now','today','tom','week'].map(function(w){
      return '<button type="button" class="tb-chip" data-tbwhen="'+w+'">'+esc(t('tb.w.'+w))+'</button>'; }).join('')+'</div>';
}
function tbBind(box){
  box.querySelectorAll('[data-tba]').forEach(function(b){ b.addEventListener('click',function(){
    var v=tb.ver, truth=tb.card<TB_IN[v] ? 'in' : 'out'; tb.ans=b.dataset.tba; tb.what=false; tb.whatOk=false; tb.coStep=false;
    var ok=tb.ans===truth;
    if(ok) tbScore(tb.cur,1);
    if(tb.mode==='co' && ok && truth==='in' && !tb.prac){ tb.done++; tb.coStep=true; }
    tb.okCard=ok; renderTable(); }); });
  box.querySelectorAll('[data-tbw]').forEach(function(b){ b.addEventListener('click',function(){
    tb.what=true;
    if(b.dataset.tbw==='1'){ tbScore(tb.cur,1); tb.whatOk=true; if(tb.mode==='co' && tb.okCard && !tb.prac){ tb.done++; tb.coStep=true; } }
    renderTable(); }); });   /* the point is shown before the next turn */
  box.querySelectorAll('[data-tbsay]').forEach(function(b){ b.addEventListener('click',function(){ tbSpeak(b.dataset.tbsay); }); });
  var rd=box.querySelector('#tbReady'); if(rd) rd.addEventListener('click',function(){ tb.step='pass'; renderTable(); });
  var ps=box.querySelector('#tbPracSkip'); if(ps) ps.addEventListener('click',function(){ tbPracEnd(); tb.step='pass'; tb.ans=null; tb.what=false; tb.peek=false; tb.realEdit=false; renderTable(); });
  var nx=box.querySelector('#tbNext'); if(nx) nx.addEventListener('click',tbNext);
  box.querySelectorAll('[data-tbmp]').forEach(function(b){ b.addEventListener('click',function(){ tbMnAdd(b.dataset.tbmp); }); });
  var mp=box.querySelector('#tbMnPass'); if(mp) mp.addEventListener('click',tbMnPass);
  var mx=box.querySelector('#tbMnOther'); if(mx) mx.addEventListener('click',function(){ tbDraw(); tb.realEdit=false; renderTable(); });
  var mt=box.querySelector('#tbMnTime'); if(mt) mt.addEventListener('click',function(){
    tb.mr.end=Date.now()+120000; renderTable();
    tbMinT=setInterval(function(){ var c=document.getElementById('tbMnClock'); if(!tb || !tb.mr || !tb.mr.end){ clearInterval(tbMinT); tbMinT=null; return; }
      if(Date.now()>=tb.mr.end){ tbMnCardEnd(); return; } if(c) c.textContent=tbMnLeft(); },1000); });
  box.querySelectorAll('[data-tbsp]').forEach(function(b){ b.addEventListener('click',function(){ tb.pick=b.dataset.tbsp; tb.guessOrder=gmShuffle(tb.opts.slice()); tb.step='tell'; renderTable(); }); });
  var so=box.querySelector('#tbSpOther'); if(so) so.addEventListener('click',function(){ tb.opts=tbSpDeal(tb.opts); renderTable(); });
  var sm=box.querySelector('#tbSpMom'); if(sm) sm.addEventListener('click',function(){ var m; do{ m=Math.floor(Math.random()*15); } while(m===tb.mom); tb.mom=m; renderTable(); });
  var sk=box.querySelector('#tbSpOk'); if(sk) sk.addEventListener('click',function(){
    tb.pl[tb.rec].got.push(tb.pick); if(tb.mode==='co') tb.done++;
    tb.hist.push({str:tb.pick, to:tb.rec}); tbTurnEnd(); });
  box.querySelectorAll('[data-tbur]').forEach(function(b){ b.addEventListener('click',function(){ tb.qk=b.dataset.tbur; tb.step='guess'; renderTable(); }); });
  var uw=box.querySelector('#tbUrWhere'); if(uw) uw.addEventListener('input',function(){ tb.urWhere=uw.value; });
  box.querySelectorAll('[data-tburw]').forEach(function(b){ b.addEventListener('click',function(){ tb.urW=tb.urW===b.dataset.tburw ? null : b.dataset.tburw; renderTable(); }); });
  var uo=box.querySelector('#tbUrOk'); if(uo) uo.addEventListener('click',function(){
    if(tb.mode==='co') tb.done++;
    tb.hist.push({q:tb.qk, task:tbUrTask(), emo:tb.real!=null ? '✏️' : TB_UR[tb.ver][tb.card], when:tb.qk==='plan' ? tbUrWhen(tb.urW,tb.urWhere) : ''}); tbTurnEnd(); });
  var pk=box.querySelector('#tbPeek'); if(pk) pk.addEventListener('click',function(){ tb.peek=true; tb.realEdit=false; renderTable(); });
  var hd=box.querySelector('#tbHide'); if(hd) hd.addEventListener('click',function(){ tb.step='guess'; renderTable(); });
  var rv=box.querySelector('#tbReveal'); if(rv) rv.addEventListener('click',function(){ tb.step=tb.mode==='co' ? 'good' : 'who'; renderTable(); });
  var gw=box.querySelector('#tbGlWho'); if(gw) gw.addEventListener('click',function(){
    var me=tb.pl[tb.cur], any=false;
    Object.keys(tb.got).forEach(function(j){ if(tb.got[j]){ any=true; tbScore(+j, tb.mode==='pair' && tb.pl[j].team===me.team ? 2 : 1); } });
    if(any) tbScore(tb.cur,1);
    tb.step='good'; renderTable(); });
  var go=box.querySelector('#tbGlOk'); if(go) go.addEventListener('click',function(){
    if(tb.mode==='co') tb.done++;
    tb.hist.push({lens:tb.lens, real:tb.real}); tbTurnEnd(); });
  var rl=box.querySelector('#tbReal'); if(rl) rl.addEventListener('click',function(){ tb.realEdit=true; renderTable(); var i=document.getElementById('tbRealIn'); if(i) i.focus(); });
  var ro=box.querySelector('#tbRealOk'); if(ro) ro.addEventListener('click',function(){ var v=document.getElementById('tbRealIn').value.trim(); tb.realEdit=false; if(v) tb.real=v; if(tb.g==='mean' && !tb.mr.n) tbMnRound(); renderTable(); });
  box.querySelectorAll('[data-tbb]').forEach(function(b){ b.addEventListener('click',function(){ tb.block=b.dataset.tbb; tb.step=tb.mode==='co' ? 'steps' : 'who'; renderTable(); }); });
  box.querySelectorAll('[data-tbgot]').forEach(function(b){ b.addEventListener('click',function(){ var j=+b.dataset.tbgot; tb.got[j]=!tb.got[j]; renderTable(); }); });
  var wh=box.querySelector('#tbWho'); if(wh) wh.addEventListener('click',function(){
    var me=tb.pl[tb.cur];
    Object.keys(tb.got).forEach(function(j){ if(tb.got[j]) tbScore(+j, tb.mode==='pair' && tb.pl[j].team===me.team ? 2 : 1); });
    tb.step='steps'; renderTable(); });
  box.querySelectorAll('[data-tbs]').forEach(function(b){ b.addEventListener('click',function(){ var j=+b.dataset.tbs; tb.stepTxt=t('tb.s.'+(j+1)); tb.stepEmo=TB_S[j][1]; tb.step='when'; renderTable(); }); });
  var ow=box.querySelector('#tbOwn'); if(ow) ow.addEventListener('click',function(){ tb.ownEdit=true; renderTable(); var i=document.getElementById('tbOwnIn'); if(i) i.focus(); });
  var oo=box.querySelector('#tbOwnOk'); if(oo) oo.addEventListener('click',function(){ var v=document.getElementById('tbOwnIn').value.trim(); tb.ownEdit=false; if(v){ tb.stepTxt=v; tb.stepEmo='👣'; tb.step='when'; } renderTable(); });
  box.querySelectorAll('[data-tbwhen]').forEach(function(b){ b.addEventListener('click',function(){
    tb.hist.push({step:tb.stepTxt, emo:tb.stepEmo||'👣', task:tb.real, real:true, when:b.dataset.tbwhen});
    tbScore(tb.cur,1); if(tb.mode==='co') tb.done++;
    tb.ownEdit=false; tb.step='min'; renderTable(); }); });
  var so2=box.querySelector('#tbStOpen'); if(so2) so2.addEventListener('click',function(){ tb.block=tb.task.block; tb.step=tb.mode==='co' ? 'steps' : 'who'; renderTable(); });
  var sk2=box.querySelector('#tbStSkip'); if(sk2) sk2.addEventListener('click',function(){ if(tb.mode==='co') tb.goal--; tbNext(); });
  var mg=box.querySelector('#tbMinGo'); if(mg) mg.addEventListener('click',function(){ tb.minEnd=Date.now()+60000; renderTable();
    tbMinT=setInterval(function(){ var el=document.getElementById('tbMin'); if(!el || !tb || tb.step!=='min'){ clearInterval(tbMinT); tbMinT=null; return; }
      var s2=Math.max(0,Math.ceil((tb.minEnd-Date.now())/1000)); el.textContent=Math.floor(s2/60)+':'+('0'+s2%60).slice(-2); if(!s2){ el.textContent='🎉'; clearInterval(tbMinT); tbMinT=null; } },1000); });
  var mk=box.querySelector('#tbMinOk'); if(mk) mk.addEventListener('click',function(){ tbScore(tb.cur,1); tb.hist[tb.hist.length-1].tried=true; tbTurnEnd(); });
  var mn=box.querySelector('#tbMinNo'); if(mn) mn.addEventListener('click',tbTurnEnd);
}
function tbEnd(box,h){
  var w=tbWinner(), title;
  if(tb.mode==='co') title=esc(w===true ? t('tb.co.win') : t('tb.co.lose',{n:tb.done}));
  else if(w && w.tie) title=esc(t('tb.tie'));
  else if(w && w.team!=null) title=esc(t('tb.win',{n:'\u0001'})).split('\u0001').join(tbPairLabel(w.team));
  else if(w) title=tbT('tb.win',w.p.n);
  else title='';
  var rows=tb.mode==='co' ? '' : tb.mode==='pair'
    ? [0,1].map(function(k){ return '<li><span>'+tbPairLabel(k)+'</span><b class="numf">'+tbTeamPts(k)+'</b></li>'; }).join('')
    : tb.pl.slice().sort(function(a,b){ return b.pts-a.pts; }).map(function(p){ return '<li><span>'+bdi(p.n)+'</span><b class="numf">'+p.pts+'</b></li>'; }).join('');
  h+='<div class="tb-end">'+(title?'<p class="tb-title">'+title+'</p>':'')+(rows?'<p class="tb-lab">'+esc(t('tb.score'))+'</p><ol class="tb-scores">'+rows+'</ol>':'')+
    '<p class="tb-close">'+esc(t(tb.g==='circle'?'tb.end.circle':tb.g==='mean'?'tb.mn.end':tb.g==='gl'?'tb.gl.end':tb.g==='sp'?'tb.sp.end':tb.g==='ur'?'tb.ur.end':'tb.end.stuck'))+'</p>';
  if(tb.g==='mean'){
    if(!tb.goPath) tb.goPath=(tb.hist[tb.hist.length-1]||{path:'give'}).path;
    h+='<div class="tb-go"><p class="tb-q">'+esc(t('tb.mn.go.t'))+'</p><p class="tb-desc">'+esc(t('tb.mn.go.s'))+'</p><div class="tb-whos">'+TB_MNP.map(function(x){ return '<button type="button" class="tb-chip'+(tb.goPath===x[0]?' on':'')+'" data-tbgp="'+x[0]+'" aria-pressed="'+(tb.goPath===x[0])+'">'+x[1]+' '+esc(t('tb.mn.p.'+x[0]))+'</button>'; }).join('')+'</div>'+
      '<input type="text" class="tl2-in" id="tbGoTask" maxlength="80" placeholder="'+esc(t('tb.mn.go.ph'))+'" value="'+esc(tb.goTask||'')+'">'+
      (tb.goDone ? '<p class="tb-done" role="status">'+esc(t('tb.go.done'))+'</p>' : '<button class="btn btn-primary btn-block" id="tbGoAdd">'+esc(t('tb.go.add'))+'</button>')+'</div>';
  }
  if(tb.g==='ur'){
    h+='<p class="tb-lab">'+esc(t('tb.ur.ours'))+'</p><div class="tb-quadb">'+TB_URQ.map(function(x){ var its=tb.hist.filter(function(y){ return y.q===x[0]; });
      return '<div style="--c:'+x[2]+'"><b>'+x[1]+' '+esc(tbUrName(x[0]))+'</b>'+(its.length ? '<ul>'+its.map(function(y){ return '<li>'+esc(y.task)+(y.when ? ' <small>· '+esc(y.when)+'</small>' : '')+'</li>'; }).join('')+'</ul>' : '<span>–</span>')+'</div>'; }).join('')+'</div>';
    h+='<div class="tb-go"><p class="tb-q">'+esc(t('tb.ur.go.t'))+'</p><p class="tb-desc">'+esc(t('tb.ur.go.s'))+'</p>'+
      '<input type="text" class="tl2-in" id="tbGoTask" maxlength="70" placeholder="'+esc(t('tb.ur.go.ph'))+'" value="'+esc(tb.goTask||'')+'">'+tbUrChips('data-tbgw',tb.goW)+
      '<input type="text" class="tl2-in" id="tbGoWhere" maxlength="60" placeholder="'+esc(t('tb.ur.when.ph'))+'" value="'+esc(tb.goWhere||'')+'">'+
      (tb.goDone ? '<p class="tb-done" role="status">'+esc(t('tb.go.done'))+'</p>' : '<button class="btn btn-primary btn-block" id="tbGoAdd">'+esc(t('tb.go.add'))+'</button>')+'</div>';
  }
  if(tb.g==='sp'){
    h+='<p class="tb-lab">'+esc(t('tb.sp.wall'))+'</p><ul class="tb-wall">'+tb.pl.map(function(p){
      return '<li><b>'+bdi(p.n)+'</b><span>'+(p.got.length ? p.got.map(function(k){ return '<span class="tb-chip on" aria-disabled="true">'+tbSpEmo(k)+' '+esc(tbSpName(k))+'</span>'; }).join('') : '–')+'</span></li>'; }).join('')+'</ul>';
    var mine=tb.pl[0].got.filter(function(k,i,a){ return a.indexOf(k)===i; });
    if(!tb.goK && mine.length) tb.goK=mine[mine.length-1];
    h+='<div class="tb-go"><p class="tb-q">'+esc(t('tb.sp.go.t'))+'</p><p class="tb-desc">'+tbT('tb.sp.go.s',tb.pl[0].n)+'</p>'+
      (mine.length ? '<div class="tb-whos">'+mine.map(function(k){ return '<button type="button" class="tb-chip'+(tb.goK===k?' on':'')+'" data-tbgk="'+k+'" aria-pressed="'+(tb.goK===k)+'">'+tbSpEmo(k)+' '+esc(tbSpName(k))+'</button>'; }).join('')+'</div>' : '')+
      '<input type="text" class="tl2-in" id="tbGoTask" maxlength="90" placeholder="'+esc(t('tb.sp.go.ph'))+'" value="'+esc(tb.goTask!=null ? tb.goTask : (tb.goK ? viaIdea(tb.goK) : ''))+'">'+
      (tb.goDone ? '<p class="tb-done" role="status">'+esc(t('tb.go.done'))+'</p>' : '<button class="btn btn-primary btn-block" id="tbGoAdd">'+esc(t('tb.go.add'))+'</button>')+'</div>';
  }
  if(tb.g==='gl'){
    var lastReal=tb.hist.filter(function(x){ return x.real!=null; }).pop();
    h+='<div class="tb-go"><p class="tb-q">'+esc(t('tb.gl.go.t'))+'</p><p class="tb-desc">'+esc(t('tb.gl.go.s'))+'</p>'+
      (lastReal ? '<p class="tb-pickstep">✏️ '+esc(lastReal.real)+'</p>' : '')+
      '<input type="text" class="tl2-in" id="tbGoTask" maxlength="80" placeholder="'+esc(t('tb.gl.go.ph'))+'" value="'+esc(tb.goTask||'')+'">'+
      (tb.goDone ? '<p class="tb-done" role="status">'+esc(t('tb.go.done'))+'</p>' : '<button class="btn btn-primary btn-block" id="tbGoAdd">'+esc(t('tb.go.add'))+'</button>')+'</div>';
  }
  if(tb.g==='stuck'){
    var last=tb.hist.filter(function(x){ return x.real; }).pop()||{}, steps=[], seen={};
    tb.hist.slice().reverse().forEach(function(x){ if(!seen[x.step] && steps.length<4){ seen[x.step]=1; steps.unshift(x); } });
    if(!tb.goStep && steps.length) tb.goStep=steps[steps.length-1].step;
    h+='<div class="tb-go"><p class="tb-q">'+esc(t('tb.go.t'))+'</p><p class="tb-desc">'+esc(t('tb.go.s'))+'</p>'+
      '<input type="text" class="tl2-in" id="tbGoTask" maxlength="60" placeholder="'+esc(t('tb.go.task'))+'" value="'+esc(tb.goTask!=null?tb.goTask:(last.task||''))+'">'+
      (steps.length ? '<div class="tb-whos">'+steps.map(function(x,j){ return '<button type="button" class="tb-chip'+(tb.goStep===x.step?' on':'')+'" data-tbgs="'+j+'" aria-pressed="'+(tb.goStep===x.step)+'">'+x.emo+' '+esc(x.step)+'</button>'; }).join('')+'</div>' : '')+
      (tb.goDone ? '<p class="tb-done" role="status">'+esc(t('tb.go.done'))+'</p>' : '<button class="btn btn-primary btn-block" id="tbGoAdd">'+esc(t('tb.go.add'))+'</button>')+'</div>';
    tb.steps=steps;
  }
  h+='<div class="tb-row"><button class="btn btn-primary" id="tbAgain">'+esc(t('tb.again'))+'</button><button class="btn btn-quiet" id="tbSetup">'+esc(t('tb.setup'))+'</button></div>'+
    '<button class="btn btn-quiet btn-sm tb-quit" id="tbQuit">'+esc(t('gm.done'))+'</button></div>';
  box.innerHTML=h;
  var gt=box.querySelector('#tbGoTask'); if(gt) gt.addEventListener('input',function(){ tb.goTask=gt.value; });
  var gwh=box.querySelector('#tbGoWhere'); if(gwh) gwh.addEventListener('input',function(){ tb.goWhere=gwh.value; });
  box.querySelectorAll('[data-tbgw]').forEach(function(b){ b.addEventListener('click',function(){ tb.goW=tb.goW===b.dataset.tbgw ? null : b.dataset.tbgw; renderTable(); }); });
  box.querySelectorAll('[data-tbgk]').forEach(function(b){ b.addEventListener('click',function(){ tb.goK=b.dataset.tbgk; tb.goTask=null; renderTable(); }); });
  box.querySelectorAll('[data-tbgp]').forEach(function(b){ b.addEventListener('click',function(){ tb.goPath=b.dataset.tbgp; renderTable(); }); });
  box.querySelectorAll('[data-tbgs]').forEach(function(b){ b.addEventListener('click',function(){ tb.goStep=tb.steps[+b.dataset.tbgs].step; renderTable(); }); });
  var ga=box.querySelector('#tbGoAdd'); if(ga) ga.addEventListener('click',function(){
    var task=(document.getElementById('tbGoTask').value||'').trim(); if(!task){ document.getElementById('tbGoTask').focus(); return; }
    if(addDayItem(tb.g==='mean' ? tbPathOf(tb.goPath)[1]+' '+task : tb.g==='gl' ? '👓 '+task : tb.g==='ur' ? '📅 '+task+(tbUrWhen(tb.goW,tb.goWhere) ? ' · '+tbUrWhen(tb.goW,tb.goWhere) : '') : tb.g==='sp' ? (tb.goK ? tbSpEmo(tb.goK)+' '+tbSpName(tb.goK)+': ' : '💪 ')+task : tb.goStep ? task+' · 👣 '+tb.goStep : task)){ tb.goDone=true; tb.goTask=task; renderTable(); } });
  box.querySelector('#tbAgain').addEventListener('click',function(){ tbStart(); });
  box.querySelector('#tbSetup').addEventListener('click',function(){ tb={g:tb.g, step:'setup'}; renderTable(); });
  box.querySelector('#tbQuit').addEventListener('click',function(){ tb=null; renderTable(); });
}
'''
