# -*- coding: utf-8 -*-
JS_SIMPLE = r"""
/* ================= simple first =================
   Patients said the app holds too much and its direction is unclear. So a
   new user sees the daily path, Practice and Progress, and days on which a
   path step was done open the rest: after LV_DAY of them the notes and My
   day, after LV_ALL goals, trackers and the rest of Home. Something already
   in use is never hidden (a note, today's list, a goal, a tracker), and the
   foot of Home or Settings shows everything at once. The root carries one
   class per open part and the CSS hides the others, so no screen needs to
   know about any of this. */
var LV_DAY=3, LV_ALL=7;
function pathDays(){
  var n=0, L=S.log||{};
  Object.keys(L).forEach(function(k){ var x=L[k]||{}; if(x.breath || x.intent || (x.inits&&x.inits.length) || x.ahead) n++; });
  return n;
}
function lvStage(){ if(S.view==='all') return 3; var d=pathDays(); return d>=LV_ALL ? 3 : d>=LV_DAY ? 2 : 1; }
function lvParts(){
  var s=lvStage(), td=(S.today3 && S.today3.day===dayKey()) ? (S.today3.items||[]) : [];
  return {
    day:   s>=2 || (S.notes||[]).length>0 || td.some(function(x){ return x.t && x.t.trim(); }),
    goals: s>=3 || (S.goals||[]).length>0,
    trk:   s>=3 || ((S.trk||{}).list||[]).length>0,
    tod:   s>=3 || !!(S.full||{})[dayKey()],   // the tool of the day comes after today's path, as a bonus
    all:   s>=3
  };
}
function lvOn(k){ return !!lvParts()[k]; }
function renderLv(){
  var p=lvParts(), s=lvStage(), r=document.documentElement;
  ['day','goals','trk','tod','all'].forEach(function(k){ r.classList.toggle('lv-'+k, !!p[k]); });
  r.classList.add('lv-set');
  if(S.lvSeen==null){ S.lvSeen=s; save(); }      // first run, or a user from before this: no news
  var box=document.getElementById('lvNew');
  if(box){
    var n=(s>S.lvSeen && S.view!=='all') ? s : 0;
    box.hidden=!n;
    if(n){
      box.innerHTML='<span class="lv-ic">'+ic('sparkles')+'</span><div><b>'+esc(t('lv.new'+n+'.t'))+'</b><p>'+esc(t('lv.new'+n+'.s'))+'</p>'+
        '<button type="button" class="btn btn-ghost btn-sm" data-lvok>'+esc(t('lv.ok'))+'</button></div>';
      box.querySelector('[data-lvok]').onclick=function(){ S.lvSeen=s; save(); box.hidden=true; };
    }
  }
  var foot=document.getElementById('lvFoot');
  if(foot){
    foot.hidden=s>=3;
    if(s<3){
      foot.innerHTML='<p>'+esc(t('lv.foot'))+'</p><button type="button" class="lv-all" data-lvall>'+esc(t('lv.all'))+'</button>';
      foot.querySelector('[data-lvall]').onclick=function(){ lvSetView('all'); };
    }
  }
  document.querySelectorAll('[data-set-view]').forEach(function(b){ b.classList.toggle('on', b.dataset.setView===(S.view==='all'?'all':'auto')); });
}
function lvSetView(v){
  S.view = v==='all' ? 'all' : 'auto';
  S.lvSeen=lvStage();                              // what is open now is not news
  save(); renderDash(); toast(t('lv.ok.'+S.view));
}
document.querySelectorAll('[data-set-view]').forEach(function(b){ b.addEventListener('click',function(){ lvSetView(b.dataset.setView); }); });

/* ================= a practice sent by the therapist =================
   A link with ?ex=friend (a tool), or ?ex=pz-day, ?ex=game-calm,
   ?ex=well-grat, names one practice from the Practice page. It becomes "My
   practice this week" at the top of Home until another link replaces it or
   it is removed, and it opens at once for someone already using the app (a
   new user meets it on Home after the welcome tour). The parameter leaves the
   address at once, so a reload or a bookmark does not open it again. Only a
   practice that is on the Practice page is accepted. */
function exEl(a){ return a ? document.querySelector('#page-more [data-prac="'+a+'"]') : null; }
function exAct(v){
  v=String(v||'').trim().replace(/[^a-z0-9:-]/gi,'');
  if(!v) return null;
  var c=[v, v.replace('-',':'), 'tool:'+v];
  for(var i=0;i<c.length;i++) if(exEl(c[i])) return c[i];
  return null;
}
function captureExParam(){
  try{
    var p=new URLSearchParams(location.search); if(!p.has('ex')) return;
    var a=exAct(p.get('ex')); if(a) localStorage.setItem('proactive_ex', a);
    /* pv=1: the therapist previews the practice before sending it - open it, keep nothing */
    if(a && p.get('pv')==='1') localStorage.setItem('proactive_expv','1'); else localStorage.removeItem('proactive_expv');
    p.delete('ex'); p.delete('pv'); var q=p.toString();
    history.replaceState(null, '', location.pathname+(q?'?'+q:'')+location.hash);
  }catch(e){}
}
function takeEx(){
  var a=null, pv=false;
  try{ a=localStorage.getItem('proactive_ex'); pv=localStorage.getItem('proactive_expv')==='1';
    localStorage.removeItem('proactive_ex'); localStorage.removeItem('proactive_expv'); }catch(e){}
  if(!exEl(a)) return null;
  if(pv) return {a:a, pv:true};
  if(!S.ex || S.ex.a!==a) S.ex={a:a, days:[]};
  save(); return {a:a, pv:false};
}
/* every opening of the practice, from the card or from Practice, counts its day */
function exNote(a){
  if(!S.ex || S.ex.a!==a) return;
  var d=dayKey(); if(S.ex.days.indexOf(d)<0){ S.ex.days.push(d); S.ex.days=S.ex.days.slice(-30); save(); }
}
function exWeek(){ var d=dayKey(); return ((S.ex&&S.ex.days)||[]).filter(function(x){ var g=daysBetween(x,d); return g>=0 && g<7; }).length; }
function exName(a){
  var el=exEl(a), b=el && (el.querySelector('b[data-i18n]')||el.querySelector('[data-i18n]')), s=el && el.querySelector('small[data-i18n]');
  return {t: b ? t(b.getAttribute('data-i18n')) : '', s: s ? t(s.getAttribute('data-i18n')) : ''};
}
function renderEx(){
  var box=document.getElementById('exBox'); if(!box) return;
  var a=S.ex && S.ex.a;
  box.hidden=!exEl(a); if(box.hidden) return;
  var nm=exName(a);
  box.innerHTML='<div class="px-top"><span class="px-lab">'+ic('star')+'<span>'+esc(t('px.t'))+'</span></span>'+
    '<button type="button" class="px-x" data-exx aria-label="'+esc(t('px.x'))+'" title="'+esc(t('px.x'))+'">'+ic('x')+'</button></div>'+
    '<b class="px-name">'+esc(nm.t)+'</b>'+(nm.s ? '<p class="px-sub">'+esc(nm.s)+'</p>' : '')+
    '<div class="px-row"><button type="button" class="btn btn-primary" data-exgo>'+esc(t('px.go'))+' '+ic('arrow')+'</button>'+
    '<small class="px-n">'+esc(t('px.n',{n:exWeek()}))+'</small></div>';
  box.querySelector('[data-exgo]').onclick=function(){ pracRun(a); };
  box.querySelector('[data-exx]').onclick=function(){ S.ex=null; save(); renderEx(); toast(t('px.gone')); };
}

/* "Need something else now?" — two quick doors under the daily path */
function renderNeed(){
  var box=document.getElementById('needRow'); if(!box) return;
  box.innerHTML='<span class="need-t">'+esc(t('need.t'))+'</span>'+
    '<button type="button" class="need-chip" data-prac="page:notes"><span aria-hidden="true">🧠</span> '+esc(t('need.notes'))+'</button>'+
    '<button type="button" class="need-chip" data-prac="tool:stuck"><span aria-hidden="true">🧱</span> '+esc(t('tl2.stuck.t'))+'</button>';
  box.querySelectorAll('[data-prac]').forEach(pracBind);
  box.hidden=false;
}
"""
