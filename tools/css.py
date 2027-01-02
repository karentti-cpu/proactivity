# -*- coding: utf-8 -*-
CSS = r"""
/* ============ TOKENS ============ */
/* base -> surfaces (dark/light) -> accent (flame/bloom/mint).
   The head script writes data-theme and data-accent before first paint. */
:root{
  --s1:4px; --s2:8px; --s3:12px; --s4:16px; --s5:24px; --s6:32px; --s7:48px; --s8:64px;
  --r-ctl:8px; --r-card:16px; --r-pill:999px;
  /* one notch larger than before - this is a reading surface */
  --t-display:clamp(38px,8.5vw,68px); --t-h1:clamp(26px,4.5vw,34px); --t-h2:22px;
  --t-h3:17px; --t-body:16px; --t-sm:14px; --t-xs:12px;
  --f-display:'Rubik','Secular-fallback','Noto Sans Arabic',sans-serif;
  --f-ui:'Rubik','Heebo-fallback','Noto Sans Arabic',system-ui,sans-serif;
}

/* fallback for the instant before the head script runs, and if JS is off */
:root{
  --ink-0:#FDFCFA; --ink-1:#FFFFFF; --ink-2:#F4F6F2; --ink-3:#E2DED6; --ink-4:#CFCABF;
  --fg:#1C1D22; --fg-2:#4A4F5C; --fg-3:#646A79;
  --bar-bg:rgba(253,252,250,.88); --scrim:rgba(28,29,34,.55); color-scheme:light; --num-dim:#948C7A;
  --arrow-img:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23646A79' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='m6 9 6 6 6-6'/%3E%3C/svg%3E");
  --acc:#3D7B5E; --acc-hi:#2E5F49; --on-acc:#FFFFFF; --acc-dim:rgba(61,123,94,.10);
  --ok:#1F7A45;
}

/* ---- dark surfaces ---- */
:root[data-theme="dark"]{
  --ink-0:#14161C; --ink-1:#1B1E26; --ink-2:#242833; --ink-3:#333947; --ink-4:#454C5E;
  --fg:#E8EAF0; --fg-2:#A7AEBF; --fg-3:#8C94AA;
  --bar-bg:rgba(20,22,28,.88); --scrim:rgba(9,10,14,.88); color-scheme:dark; --num-dim:#626A80;
  --ok:#4ADE80;
  --arrow-img:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%238C94AA' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='m6 9 6 6 6-6'/%3E%3C/svg%3E");
}
:root[data-theme="dark"][data-accent="sage"]{
  --acc:#76B296; --acc-hi:#9BD4BA; --on-acc:#0A1410; --acc-dim:rgba(118,178,150,.15);
}
:root[data-theme="dark"][data-accent="flame"]{
  --acc:#FF7A47; --acc-hi:#FF9670; --on-acc:#0A0A0B; --acc-dim:rgba(255,122,71,.16);
}
:root[data-theme="dark"][data-accent="bloom"]{
  --acc:#FF7FB0; --acc-hi:#FF9BC3; --on-acc:#16050C; --acc-dim:rgba(255,127,176,.16);
}
:root[data-theme="dark"][data-accent="ocean"]{
  --acc:#6AA8F0; --acc-hi:#8DBDF5; --on-acc:#06101C; --acc-dim:rgba(106,168,240,.16);
}
:root[data-theme="dark"][data-accent="plum"]{
  --acc:#B98BEA; --acc-hi:#CDA8F2; --on-acc:#12081C; --acc-dim:rgba(185,139,234,.16);
}
:root[data-theme="dark"][data-accent="mint"]{
  --acc:#3DDCA8; --acc-hi:#63E8BC; --on-acc:#05130E; --acc-dim:rgba(61,220,168,.16);
}

/* ---- light surfaces ---- */
:root[data-theme="light"]{
  --ink-0:#FDFCFA; --ink-1:#FFFFFF; --ink-2:#F4F6F2; --ink-3:#E2DED6; --ink-4:#CFCABF;
  --fg:#1C1D22; --fg-2:#4A4F5C; --fg-3:#646A79;
  --bar-bg:rgba(253,252,250,.88); --scrim:rgba(28,29,34,.55); color-scheme:light; --num-dim:#948C7A;
  --ok:#1F7A45;
  --arrow-img:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23646A79' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='m6 9 6 6 6-6'/%3E%3C/svg%3E");
}
:root[data-theme="light"][data-accent="sage"]{
  --acc:#3D7B5E; --acc-hi:#2E5F49; --on-acc:#FFFFFF; --acc-dim:rgba(61,123,94,.10);
}
:root[data-theme="light"][data-accent="flame"]{
  --acc:#C2410C; --acc-hi:#9A3412; --on-acc:#FFFFFF; --acc-dim:rgba(194,65,12,.12);
}
:root[data-theme="light"][data-accent="bloom"]{
  --acc:#BE1D67; --acc-hi:#9D1050; --on-acc:#FFFFFF; --acc-dim:rgba(190,29,103,.12);
}
:root[data-theme="light"][data-accent="ocean"]{
  --acc:#2563A8; --acc-hi:#1B4C82; --on-acc:#FFFFFF; --acc-dim:rgba(37,99,168,.11);
}
:root[data-theme="light"][data-accent="plum"]{
  --acc:#7A4FB0; --acc-hi:#5F3B8C; --on-acc:#FFFFFF; --acc-dim:rgba(122,79,176,.11);
}
:root[data-theme="light"][data-accent="mint"]{
  --acc:#0F7A5C; --acc-hi:#0B6249; --on-acc:#FFFFFF; --acc-dim:rgba(15,122,92,.12);
}

@font-face{font-family:'Secular-fallback';src:local('Arial Bold'),local('Arial'),local('Liberation Sans');
  font-weight:700;size-adjust:93.2%;ascent-override:90%;descent-override:22%;line-gap-override:0%;}
@font-face{font-family:'Heebo-fallback';src:local('Arial'),local('Liberation Sans');
  size-adjust:101.2%;ascent-override:90%;descent-override:22%;line-gap-override:0%;}

*{box-sizing:border-box;margin:0;padding:0;}
html{-webkit-text-size-adjust:100%;}
body{background:var(--ink-0);color:var(--fg);font-family:var(--f-ui);font-size:var(--t-body);
  line-height:1.65;min-height:100vh;min-height:100dvh;-webkit-font-smoothing:antialiased;
  -webkit-tap-highlight-color:transparent;overscroll-behavior-y:contain;
  text-size-adjust:100%;-webkit-text-size-adjust:100%;}

/* iOS zooms the page when it focuses anything under 16px. Nothing else about
   the layout matters as much as this on a phone. */
input,select,textarea{font-size:max(16px,1rem);}
/* A tap should feel pressed, since the grey flash is gone. */
@media (hover:none){
  .btn:active,.opt:active,.tab:active,.qz-opt:active,.cb:active{transform:scale(.985);}
}
h1,h2,h3,.display{font-family:var(--f-display);font-weight:700;line-height:1.12;letter-spacing:-.01em;}
::selection{background:var(--acc);color:var(--on-acc);}
:focus-visible{outline:2px solid var(--acc);outline-offset:2px;border-radius:4px;}
.tab:focus-visible{outline-offset:-3px;}
.wrap{max-width:1080px;margin:0 auto;padding:0 var(--s4);}
.narrow{max-width:720px;}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap;}
svg.ic{width:1.25em;height:1.25em;flex:none;vertical-align:-.22em;}
[dir=rtl] .flip{transform:scaleX(-1);}
[dir=rtl] .tmr svg{transform:scaleX(-1);}
/* numeric fractions must not be reordered by the bidi algorithm in he/ar */
.numf{direction:ltr;unicode-bidi:isolate;display:inline-block;}

/* ============ BUTTONS ============ */
.btn{display:inline-flex;align-items:center;justify-content:center;gap:var(--s2);
  min-height:44px;padding:0 var(--s5);border:0;border-radius:var(--r-pill);
  font-family:var(--f-ui);font-weight:700;font-size:var(--t-sm);letter-spacing:.01em;
  cursor:pointer;transition:background .14s,color .14s,border-color .14s,transform .08s;
  text-decoration:none;white-space:nowrap;}
.btn:active{transform:scale(.975);}
.btn-primary{background:var(--acc);color:var(--on-acc);}
.btn-primary:hover{background:var(--acc-hi);}
.btn-primary:disabled{background:var(--ink-3);color:var(--fg-2);cursor:not-allowed;transform:none;}
.btn-ghost{background:transparent;color:var(--fg);border:1px solid var(--ink-3);}
.btn-ghost:hover{border-color:var(--ink-4);background:var(--ink-1);}
.btn-quiet{background:transparent;color:var(--fg-2);padding:0 var(--s3);}
.btn-quiet:hover{color:var(--fg);}
.btn-sm{min-height:34px;padding:0 var(--s4);font-size:var(--t-xs);}
.btn-block{width:100%;}
.icon-btn{display:inline-flex;align-items:center;justify-content:center;width:32px;height:32px;
  border:0;background:transparent;color:var(--fg-3);border-radius:var(--r-ctl);cursor:pointer;flex:none;}
.icon-btn:hover{color:var(--acc);background:var(--ink-2);}

/* ============ FIELDS ============ */
input[type=text],input[type=email],input[type=number],input[type=url],select,textarea{
  width:100%;background:var(--ink-2);border:1px solid var(--ink-3);border-radius:var(--r-ctl);
  color:var(--fg);padding:11px var(--s3);font-size:var(--t-body);font-family:var(--f-ui);
  min-height:44px;transition:border-color .14s;}
input:focus,select:focus,textarea:focus{border-color:var(--acc);outline:none;}
::placeholder{color:var(--fg-3);}
select{appearance:none;padding-inline-end:var(--s6);background-repeat:no-repeat;background-size:14px;
  background-position:calc(100% - 14px) center;background-image:var(--arrow-img);}
[dir=rtl] select{background-position:14px center;}
select option{background:var(--ink-2);color:var(--fg);}
.field{margin-bottom:var(--s3);}
.field>label{display:block;font-size:var(--t-sm);font-weight:600;color:var(--fg-2);margin-bottom:var(--s2);}

/* ============ LANG BAR ============ */
.langbar{position:fixed;inset-block-start:0;inset-inline:0;z-index:300;height:40px;
  background:var(--bar-bg);backdrop-filter:blur(12px);border-bottom:1px solid var(--ink-2);
  display:flex;align-items:center;justify-content:center;gap:var(--s1);padding:0 var(--s3);}
.langbtn{background:none;border:0;color:var(--fg-3);font-family:var(--f-ui);font-size:var(--t-xs);
  font-weight:600;padding:6px 10px;border-radius:var(--r-pill);cursor:pointer;
  min-height:32px;display:inline-flex;align-items:center;}
.langbtn:hover{color:var(--fg-2);}
.langbtn.on{color:var(--on-acc);background:var(--acc);}
.accdot{width:30px;height:30px;border-radius:50%;border:2px solid transparent;cursor:pointer;
  padding:0;flex:none;position:relative;background:transparent;}
.accdot::after{content:"";position:absolute;inset:4px;border-radius:50%;}
.accdot[data-set-accent="sage"]::after{background:#3D7B5E;}
.accdot[data-set-accent="flame"]::after{background:#FF7A47;}
.accdot[data-set-accent="bloom"]::after{background:#FF7FB0;}
.accdot[data-set-accent="mint"]::after{background:#3DDCA8;}
.accdot:hover{border-color:var(--ink-4);}
.accdot.on{border-color:var(--fg);}
.modebtn{display:inline-grid;place-items:center;width:30px;height:30px;border:0;background:transparent;
  color:var(--fg-3);border-radius:50%;cursor:pointer;flex:none;margin-inline-start:var(--s1);}
.modebtn:hover{color:var(--fg);background:var(--ink-2);}
.modebtn svg{width:17px;height:17px;grid-area:1/1;}
.modebtn .ic-sun{display:none;}
.modebtn.is-light .ic-sun{display:block;}
.modebtn.is-light .ic-moon{display:none;}
@media(max-width:640px){
  .langbar{gap:2px;padding-inline:var(--s2);}
  .langbtn{padding:6px 6px;font-size:11px;}
  .accdot{width:26px;height:26px;}
}
/* Below this the five full language names no longer fit across a phone, and a
   fixed bar that overflows drags the whole page sideways. Short codes fit. */
@media(max-width:560px){
  .langbtn{font-size:0;padding:6px 8px;}
  .langbtn::after{content:attr(data-short);font-size:12px;font-weight:700;}
}

/* ============ LANDING ============ */
.landing{padding-block-start:40px;}
.hero{padding:var(--s7) 0 var(--s7);}
.hero-brand{display:flex;align-items:center;gap:var(--s2);font-weight:700;color:var(--fg-2);
  margin-bottom:var(--s6);}
.hero-brand img{border-radius:10px;}
.wordmark{display:inline-flex;align-items:flex-end;font:800 30px/1 Inter,sans-serif;letter-spacing:-.04em;color:var(--fg);}
.wm-y{width:.62em;height:.97em;margin-bottom:-.22em;margin-inline-start:.14em;overflow:visible;}
.hero-lead{font-size:clamp(34px,8vw,64px);line-height:1.05;letter-spacing:-.02em;color:var(--acc);
  max-width:16ch;margin-bottom:var(--s3);}
.hero-sub{font-family:var(--f-display);font-size:clamp(20px,3.6vw,28px);line-height:1.3;color:var(--fg);
  max-width:28ch;margin-bottom:var(--s4);}
.hero-who{color:var(--fg-2);font-size:var(--t-md,17px);margin-bottom:var(--s5);}
.hero-steps{list-style:none;display:grid;gap:var(--s3);margin-bottom:var(--s6);}
.hero-steps li{display:flex;align-items:center;gap:var(--s3);font-weight:600;color:var(--fg);}
.hero-steps svg{width:22px;height:22px;color:var(--acc);flex:none;}
.hero .fineprint{font-size:var(--t-xs);color:var(--fg-3);margin-top:var(--s3);display:flex;gap:var(--s2);align-items:center;}
.hero .fineprint svg{width:14px;height:14px;flex:none;}
/* Ben's sentence and the definition, now in the explainer section */
.pullquote{margin:var(--s5) 0;padding-inline-start:var(--s4);border-inline-start:3px solid var(--acc);max-width:60ch;}
.pullquote p{font-family:var(--f-display);font-size:clamp(19px,3.4vw,28px);line-height:1.3;color:var(--fg);
  min-height:2.6em;}
.pullquote q{quotes:"\201C" "\201D";color:var(--acc);}
.pullquote q::before{content:open-quote;} .pullquote q::after{content:close-quote;}
[dir=rtl] .pullquote q{quotes:"\201D" "\201C";}
@media(max-width:520px){.pullquote p{font-size:19px;}}
.finale .fineprint{font-size:var(--t-xs);color:var(--fg-3);margin-top:var(--s4);}
section.blk{padding:var(--s8) 0;}
section.blk + section.blk{border-top:1px solid var(--ink-2);}
section.blk>h2{font-size:var(--t-h1);margin-bottom:var(--s5);max-width:18ch;}
.lede{font-size:clamp(16px,2.4vw,21px);color:var(--fg-2);max-width:56ch;line-height:1.6;}
.lede b{color:var(--fg);font-weight:600;}
.bengrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:1px;background:var(--ink-2);
  border:1px solid var(--ink-2);border-radius:var(--r-card);overflow:hidden;}
.ben{background:var(--ink-0);padding:var(--s4);display:flex;gap:var(--s3);align-items:flex-start;font-size:var(--t-sm);}
.ben svg{color:var(--acc);margin-top:1px;}
.steps{display:grid;gap:var(--s5);}
.stp{display:grid;grid-template-columns:auto 1fr;gap:var(--s4);align-items:start;}
.stp .num{font-family:var(--f-display);font-size:44px;line-height:.9;color:var(--num-dim);width:1.6em;}
.stp h3{font-size:var(--t-h2);margin-bottom:var(--s2);}
.stp p{color:var(--fg-2);max-width:52ch;}

/* pricing */
.plans{display:grid;grid-template-columns:repeat(auto-fit,minmax(270px,1fr));gap:var(--s3);}
.plan{background:var(--ink-1);border-radius:var(--r-card);padding:var(--s5);display:flex;flex-direction:column;
  border:1px solid transparent;}
.plan.feature{border-color:var(--acc);}
.plan .tag{align-self:flex-start;display:inline-flex;align-items:center;gap:6px;font-size:11px;font-weight:700;
  letter-spacing:.08em;text-transform:uppercase;color:var(--fg);background:var(--acc-dim);
  padding:5px 11px;border-radius:var(--r-pill);margin-bottom:var(--s3);}
.plan .tag .dot{width:3px;height:3px;border-radius:50%;background:currentColor;opacity:.6;}
.plan:not(.feature) .amt{color:var(--fg-2);}
.plan h3{font-size:var(--t-h3);font-family:var(--f-ui);font-weight:700;letter-spacing:0;color:var(--fg-2);margin-bottom:var(--s2);}
.plan .price{display:flex;align-items:baseline;gap:var(--s2);margin-bottom:var(--s1);}
.plan .amt{font-family:var(--f-display);font-size:46px;line-height:1;}
.plan .per{font-size:var(--t-sm);color:var(--fg-3);}
.plan .bill{font-size:var(--t-xs);color:var(--fg-3);margin-bottom:var(--s4);}
.plan ul{list-style:none;display:grid;gap:var(--s2);margin-bottom:var(--s5);}
.plan li{display:flex;gap:var(--s2);font-size:var(--t-sm);color:var(--fg-2);align-items:flex-start;}
.plan li svg{color:var(--acc);margin-top:2px;}
.plan .btn{margin-top:auto;}
.trust{font-size:var(--t-xs);color:var(--fg-3);margin-top:var(--s4);text-align:center;}

/* faq */
.faq{border-top:1px solid var(--ink-2);}
.faq details{border-bottom:1px solid var(--ink-2);}
.faq summary{list-style:none;cursor:pointer;padding:var(--s4) 0;font-weight:600;
  display:flex;justify-content:space-between;align-items:center;gap:var(--s4);}
.faq summary::-webkit-details-marker{display:none;}
.faq summary svg{color:var(--fg-3);transition:transform .18s;flex:none;transform:rotate(90deg);}
.faq details[open] summary svg{transform:rotate(-90deg);color:var(--acc);}
.faq p{color:var(--fg-2);font-size:var(--t-sm);padding-bottom:var(--s4);max-width:64ch;}
.finale{text-align:center;padding:var(--s8) 0;border-top:1px solid var(--ink-2);}
.finale h2{font-size:var(--t-h1);margin-bottom:var(--s2);}
.finale p{color:var(--fg-2);margin-bottom:var(--s5);}
footer{text-align:center;color:var(--fg-3);font-size:var(--t-xs);padding:var(--s5) 0 var(--s7);border-top:1px solid var(--ink-2);}
.sticky-cta{position:fixed;inset-block-end:0;inset-inline:0;z-index:120;display:none;
  padding:var(--s3) var(--s4) calc(var(--s3) + env(safe-area-inset-bottom));
  background:var(--bar-bg);backdrop-filter:blur(12px);border-top:1px solid var(--ink-2);}

/* ============ ONBOARDING ============ */
.onb{display:none;position:fixed;inset:0;z-index:200;background:var(--ink-0);overflow-y:auto;
  padding:56px var(--s4) var(--s7);}
.onb-inner{max-width:560px;margin:0 auto;}
.onb-top{display:flex;align-items:center;justify-content:space-between;gap:var(--s3);margin-bottom:var(--s3);}
.onb-top .mark{display:flex;align-items:center;gap:var(--s2);font-weight:700;font-size:var(--t-sm);}
.onb-top .mark img{width:28px;height:28px;border-radius:7px;}
.onb-top .count{font-size:var(--t-xs);color:var(--fg-3);}
.bar{height:3px;border-radius:var(--r-pill);background:var(--ink-2);overflow:hidden;margin-bottom:var(--s6);}
.bar>i{display:block;height:100%;background:var(--acc);border-radius:var(--r-pill);transition:width .3s ease;}
.step{display:none;}
.step.on{display:block;animation:rise .28s ease both;}
@keyframes rise{from{opacity:0;transform:translateY(10px);}to{opacity:1;transform:none;}}
.step>h2{font-size:var(--t-h1);margin-bottom:var(--s2);}
.step>p.sub{color:var(--fg-2);font-size:var(--t-sm);margin-bottom:var(--s5);}
.qlabel{font-size:var(--t-sm);font-weight:600;color:var(--fg-2);margin:var(--s5) 0 var(--s3);}
.qlabel:first-child{margin-top:0;}
.opts{display:grid;grid-template-columns:repeat(auto-fit,minmax(104px,1fr));gap:var(--s2);}
.opt{background:var(--ink-1);border:1px solid var(--ink-3);border-radius:var(--r-ctl);padding:var(--s3) var(--s2);
  text-align:center;cursor:pointer;font-size:var(--t-sm);font-weight:600;user-select:none;
  transition:border-color .12s,background .12s,color .12s;display:flex;flex-direction:column;align-items:center;gap:var(--s2);
  min-height:74px;justify-content:center;}
.opt svg{color:var(--fg-3);width:20px;height:20px;transition:color .12s;}
.opt:hover{border-color:var(--ink-4);}
.opt.on{border-color:var(--acc);background:var(--acc-dim);color:var(--fg);}
.opt.on svg{color:var(--acc);}
.chips{display:flex;flex-wrap:wrap;gap:var(--s2);}
.chip{background:var(--ink-1);border:1px solid var(--ink-3);border-radius:var(--r-pill);padding:8px 14px;
  font-size:var(--t-sm);cursor:pointer;user-select:none;transition:border-color .12s,background .12s;}
.chip:hover{border-color:var(--ink-4);}
.chip.on{border-color:var(--acc);background:var(--acc-dim);color:var(--acc);}
.nav{display:flex;gap:var(--s2);margin-top:var(--s6);}
.nav .btn-primary{flex:1;}
.note{background:var(--ink-1);border-inline-start:2px solid var(--acc);border-radius:var(--r-ctl);
  padding:var(--s3) var(--s4);font-size:var(--t-sm);color:var(--fg-2);margin-top:var(--s4);
  display:flex;gap:var(--s2);align-items:center;}
.note svg{color:var(--acc);}
.built{display:grid;gap:var(--s2);margin-bottom:var(--s5);}
.built div{display:flex;gap:var(--s2);align-items:center;font-size:var(--t-sm);color:var(--fg-2);}
.built svg{color:var(--acc);}

/* ============ APP ============ */
#app{display:none;padding-block:40px var(--s8);}
.trialbar{display:none;align-items:center;justify-content:center;gap:var(--s3);flex-wrap:wrap;
  background:var(--acc-dim);border-radius:var(--r-pill);padding:var(--s2) var(--s4);
  font-size:var(--t-xs);color:var(--acc);font-weight:600;margin:var(--s4) 0;}
.trialbar.on{display:flex;}
.trialbar button{background:var(--acc);color:var(--on-acc);border:0;border-radius:var(--r-pill);
  padding:5px 12px;font-family:var(--f-ui);font-weight:700;font-size:var(--t-xs);cursor:pointer;}
.apphead{display:flex;flex-direction:column;align-items:flex-start;gap:var(--s3);
  padding:var(--s4) 0 var(--s4);}
.app-brand{display:flex;align-items:center;gap:var(--s2);}
.app-brand .wordmark{font-size:22px;}
.brand-tag{font-size:var(--t-xs);color:var(--fg-3);font-weight:500;margin-top:6px;letter-spacing:.01em;}
.apphead .who{display:flex;align-items:center;gap:var(--s3);min-width:0;}
.apphead img{width:32px;height:32px;border-radius:8px;flex:none;}
.apphead .greet{font-family:var(--f-display);font-weight:700;letter-spacing:-.01em;line-height:1.15;font-size:var(--t-h2);}
.xp-n{font-size:var(--t-xs);color:var(--fg-3);margin-top:4px;font-variant-numeric:tabular-nums;}
.xp{height:3px;border-radius:var(--r-pill);background:var(--ink-2);overflow:hidden;}
.xp>i{display:block;height:100%;background:var(--acc);transition:width .35s ease;}
.tabs{display:flex;gap:var(--s5);border-bottom:1px solid var(--ink-2);margin-bottom:var(--s5);
  overflow-x:auto;scrollbar-width:none;}
.tabs::-webkit-scrollbar{display:none;}
.tab{border:0;background:none;color:var(--fg-3);font-family:var(--f-ui);font-weight:700;font-size:var(--t-sm);
  padding:var(--s3) 0;cursor:pointer;white-space:nowrap;position:relative;display:inline-flex;align-items:center;gap:var(--s2);}
.tab:hover{color:var(--fg-2);}
.tab.on{color:var(--fg);}
.tab.on::after{content:"";position:absolute;inset-inline:0;inset-block-end:-1px;height:2px;background:var(--acc);}
.page{display:none;}
.page.on{display:block;animation:rise .2s ease both;}
.ptitle{font-size:var(--t-h1);margin-bottom:var(--s2);}
.psub{color:var(--fg-2);font-size:var(--t-sm);margin-bottom:var(--s5);max-width:60ch;}
.card{background:var(--ink-1);border-radius:var(--r-card);padding:var(--s4);}

/* home: insight */
.insight{display:flex;gap:var(--s3);background:var(--ink-1);border-radius:var(--r-card);
  padding:var(--s4);margin-bottom:var(--s3);align-items:flex-start;}
.insight svg{color:var(--acc);flex:none;margin-top:2px;}
.insight .lab{font-size:10px;letter-spacing:.1em;text-transform:uppercase;color:var(--fg-3);font-weight:700;}
.insight .txt{font-size:var(--t-sm);margin-top:2px;}
.insight .src{font-size:var(--t-xs);color:var(--fg-3);margin-top:var(--s1);}

/* home: ring */
.ringbox{display:flex;gap:var(--s5);align-items:center;flex-wrap:wrap;background:var(--ink-1);
  border-radius:var(--r-card);padding:var(--s5);margin-bottom:var(--s3);}
.ringwrap{position:relative;width:132px;height:132px;flex:none;}
.ringwrap svg{width:100%;height:100%;transform:rotate(-90deg);}
[dir=rtl] .ringwrap svg{transform:rotate(-90deg) scaleY(-1);}
.ringmid{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;}
.ringmid .pct{font-family:var(--f-display);font-size:30px;line-height:1;}
.ringmid .cap{font-size:10px;color:var(--fg-3);letter-spacing:.08em;text-transform:uppercase;margin-top:2px;}
.ringtxt{flex:1;min-width:200px;}
.ringtxt h2{font-size:var(--t-h2);margin-bottom:var(--s2);}
.ringtxt p{color:var(--fg-2);font-size:var(--t-sm);margin-bottom:var(--s4);max-width:44ch;}
.stats{display:flex;gap:var(--s5);flex-wrap:wrap;}
.stat .v{font-family:var(--f-display);font-size:var(--t-h2);line-height:1;display:flex;align-items:center;gap:6px;}
.stat .v svg{width:16px;height:16px;color:var(--acc);}
.stat .k{font-size:var(--t-xs);color:var(--fg-3);margin-top:2px;}

/* home: challenge */
.chal{display:flex;align-items:center;justify-content:space-between;gap:var(--s4);flex-wrap:wrap;
  background:var(--ink-1);border-radius:var(--r-card);padding:var(--s4);margin-bottom:var(--s5);}
.chal .lab{font-size:10px;letter-spacing:.1em;text-transform:uppercase;color:var(--acc);font-weight:700;}
.chal .txt{font-size:var(--t-body);font-weight:600;margin-top:2px;}
.chal .theme{font-size:var(--t-xs);color:var(--fg-3);font-weight:400;}

/* home: category cards */
.catgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(290px,1fr));gap:var(--s3);}
.cat{background:var(--ink-1);border-radius:var(--r-card);padding:var(--s4);}
.cathead{display:flex;align-items:center;justify-content:space-between;gap:var(--s3);
  padding-bottom:var(--s3);border-bottom:1px solid var(--ink-2);margin-bottom:var(--s2);}
.cathead .nm{display:flex;align-items:center;gap:var(--s2);font-weight:700;font-size:var(--t-h3);}
.cathead .nm svg{color:var(--fg-3);}
.cathead .ct{font-size:var(--t-xs);color:var(--fg-3);font-variant-numeric:tabular-nums;}
.cathead .ct b{color:var(--acc);}
.task{display:flex;align-items:center;gap:var(--s3);padding:var(--s2) 0;}
.task+.task{border-top:1px solid var(--ink-2);}
.cb{appearance:none;width:20px;height:20px;flex:none;border-radius:6px;border:1.5px solid var(--ink-4);
  cursor:pointer;display:grid;place-items:center;transition:background .12s,border-color .12s;}
.cb:hover{border-color:var(--acc);}
.cb:checked{background:var(--acc);border-color:var(--acc);}
.cb:checked::after{content:"";width:11px;height:6px;border-inline-start:2px solid var(--on-acc);
  border-bottom:2px solid var(--on-acc);transform:rotate(-45deg) translate(1px,-2px);}
.task .body{flex:1;min-width:0;}
.task .ttl{font-size:var(--t-body);}
.task .ttl.done{color:var(--fg-3);text-decoration:line-through;}
.task .meta{display:flex;align-items:center;gap:var(--s2);font-size:var(--t-xs);color:var(--fg-3);margin-top:2px;}
.task .meta svg{width:13px;height:13px;}
.task .thumb{width:32px;height:32px;border-radius:6px;object-fit:cover;flex:none;}
.tmr{display:inline-flex;align-items:center;justify-content:center;min-width:30px;height:26px;
  background:var(--ink-2);border:1px solid var(--ink-3);color:var(--fg-2);border-radius:var(--r-pill);
  font-size:11px;padding:0 8px;cursor:pointer;font-family:var(--f-ui);font-variant-numeric:tabular-nums;flex:none;}
.tmr:hover{border-color:var(--acc);color:var(--acc);}
.tmr svg{width:13px;height:13px;}
.tmr.run{background:var(--acc);border-color:var(--acc);color:var(--on-acc);}
.empty{font-size:var(--t-sm);color:var(--fg-3);padding:var(--s3) 0;}
.sugs{display:flex;flex-wrap:wrap;gap:var(--s1);margin:var(--s3) 0;}
.sug{background:transparent;border:1px dashed var(--ink-3);color:var(--fg-3);border-radius:var(--r-pill);
  padding:4px 10px;font-size:var(--t-xs);cursor:pointer;font-family:var(--f-ui);}
.sug:hover{border-color:var(--acc);color:var(--acc);border-style:solid;}
.addrow{display:flex;gap:var(--s2);margin-top:var(--s3);}
.addrow input[type=text]{flex:1;min-width:0;min-height:40px;}
.addrow input[type=number]{width:70px;min-height:40px;text-align:center;}
.addrow .btn{min-height:38px;padding:0 var(--s4);}

/* goals */
.goal{background:var(--ink-1);border-radius:var(--r-card);padding:var(--s4);margin-bottom:var(--s3);}
.goal>h3{display:flex;align-items:center;gap:var(--s2);font-family:var(--f-display);font-weight:700;
  font-size:var(--t-h2);line-height:1.2;letter-spacing:-.01em;margin-bottom:var(--s3);}
.goal>h3 svg{color:var(--acc);flex:none;}
.goal>h3 .icon-btn{margin-inline-start:auto;}
.acts{display:grid;}
.acts label{display:flex;align-items:center;gap:var(--s3);padding:var(--s2) 0;cursor:pointer;font-size:var(--t-sm);}
.acts label+label{border-top:1px solid var(--ink-2);}
.acts .done{color:var(--fg-3);text-decoration:line-through;}
.gmeta{display:flex;align-items:center;justify-content:space-between;font-size:var(--t-xs);
  color:var(--fg-3);margin-top:var(--s3);font-variant-numeric:tabular-nums;}
.gbar{height:3px;border-radius:var(--r-pill);background:var(--ink-2);overflow:hidden;margin-top:var(--s2);}
.gbar>i{display:block;height:100%;background:var(--acc);transition:width .3s;}
.newrow{display:flex;gap:var(--s2);margin-top:var(--s4);}
.newrow input{flex:1;min-width:0;}

/* week */
.wkbar{display:flex;align-items:center;justify-content:space-between;gap:var(--s3);flex-wrap:wrap;
  background:var(--ink-1);border-radius:var(--r-card);padding:var(--s3) var(--s4);margin-bottom:var(--s3);font-size:var(--t-sm);}
.wkbar b{font-family:var(--f-display);font-size:var(--t-h3);color:var(--acc);}
.scroller{overflow-x:auto;border-radius:var(--r-card);background:var(--ink-1);}
table.grid{border-collapse:collapse;width:100%;min-width:560px;}
table.grid th,table.grid td{padding:0;text-align:center;}
table.grid thead th{font-size:var(--t-xs);color:var(--fg-3);font-weight:600;padding:var(--s3) var(--s1);
  border-bottom:1px solid var(--ink-2);}
table.grid thead th.today{color:var(--acc);}
table.grid th.mcol,table.grid td.mcol{text-align:start;padding:var(--s2) var(--s4);min-width:180px;
  position:sticky;inset-inline-start:0;background:var(--ink-1);border-inline-end:1px solid var(--ink-2);z-index:1;}
table.grid tbody tr+tr td{border-top:1px solid var(--ink-2);}
.mrow{display:flex;align-items:center;gap:var(--s2);}
.mrow svg{color:var(--fg-3);flex:none;width:16px;height:16px;}
.mrow .mt{font-size:var(--t-sm);}
.mrow .mm{font-size:var(--t-xs);color:var(--fg-3);}
.mrow .icon-btn{margin-inline-start:auto;}
td.dcell{cursor:pointer;height:42px;transition:background .1s;}
td.dcell:hover{background:var(--ink-2);}
td.dcell .mk{display:inline-grid;place-items:center;width:22px;height:22px;border-radius:6px;
  border:1.5px solid var(--ink-3);color:transparent;}
td.dcell.on .mk{background:var(--acc);border-color:var(--acc);color:var(--on-acc);}
td.dcell .mk svg{width:13px;height:13px;}
td.scell{font-size:var(--t-xs);font-weight:700;min-width:96px;padding-inline:var(--s3);}
td.scell.win{color:var(--acc);}
td.scell.mid{color:var(--fg-2);}
td.scell.none{color:var(--fg-3);}
.review{background:var(--ink-1);border-radius:var(--r-card);padding:var(--s5);margin-top:var(--s3);text-align:center;}
.review h3{font-size:var(--t-h2);margin-bottom:var(--s2);}
.review p{color:var(--fg-2);font-size:var(--t-sm);margin-bottom:var(--s4);}
.rvout{display:none;margin-top:var(--s4);padding-top:var(--s4);border-top:1px solid var(--ink-2);}
.rvout.on{display:block;}
.rvout .big{font-family:var(--f-display);font-size:44px;line-height:1;}
.rvout .msg{color:var(--fg-2);font-size:var(--t-sm);margin:var(--s2) 0;}
.rvout .pts{color:var(--acc);font-weight:700;}

/* body plans */
.plangrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:var(--s3);}
.pcard{background:var(--ink-1);border-radius:var(--r-card);padding:var(--s4);}
.pcard h3{font-family:var(--f-ui);font-weight:700;font-size:var(--t-h3);letter-spacing:0;
  display:flex;align-items:baseline;gap:var(--s2);}
.pcard h3 .dnum{font-size:var(--t-xs);color:var(--fg-3);font-weight:600;}
.pcard .psub2{font-size:var(--t-xs);color:var(--fg-3);margin:var(--s1) 0 var(--s3);}
.pitem{display:flex;align-items:flex-start;gap:var(--s3);padding:var(--s2) 0;font-size:var(--t-sm);}
.pitem+.pitem{border-top:1px solid var(--ink-2);}
.pitem .cb{margin-top:1px;}
.pitem .pb{flex:1;min-width:0;}
.pitem .pd{font-size:var(--t-xs);color:var(--fg-3);margin-top:1px;}
.pitem .pr{font-size:var(--t-xs);color:var(--fg-2);white-space:nowrap;font-variant-numeric:tabular-nums;
  display:flex;align-items:center;gap:4px;margin-inline-start:auto;}
.pitem .pr svg{width:13px;height:13px;color:var(--fg-3);}
.pitem .done{color:var(--fg-3);text-decoration:line-through;}
.infoline{display:flex;gap:var(--s2);align-items:center;background:var(--ink-1);border-radius:var(--r-card);
  padding:var(--s3) var(--s4);margin-bottom:var(--s3);font-size:var(--t-sm);color:var(--fg-2);}
.infoline svg{color:var(--acc);flex:none;}
.sechead{font-size:var(--t-h2);margin:var(--s7) 0 var(--s2);}
.sechead:first-child{margin-top:0;}

/* why it works */
.thgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:var(--s3);}
.th{background:var(--ink-1);border-radius:var(--r-card);padding:var(--s5);position:relative;}
.th .n{color:var(--num-dim);position:absolute;inset-block-start:var(--s4);inset-inline-end:var(--s4);
  font-family:var(--f-display);font-size:34px;line-height:1;}
.th>svg{color:var(--acc);width:22px;height:22px;margin-bottom:var(--s3);}
.th h4{font-family:var(--f-ui);font-weight:700;font-size:var(--t-h3);letter-spacing:0;padding-inline-end:var(--s6);}
.th .au{font-size:var(--t-xs);color:var(--fg-3);margin-bottom:var(--s3);}
.th .pr2{font-size:var(--t-sm);margin-bottom:var(--s2);}
.th .hw{font-size:var(--t-sm);color:var(--fg-2);margin-bottom:var(--s4);}
.th dl{border-top:1px solid var(--ink-2);padding-top:var(--s3);}
.th dt{font-size:10px;letter-spacing:.08em;text-transform:uppercase;color:var(--fg-3);font-weight:700;}
.th dd{font-size:var(--t-xs);color:var(--fg-2);margin-bottom:var(--s2);}

/* ============ OVERLAYS ============ */
.toast{position:fixed;inset-block-end:var(--s5);inset-inline:0;margin-inline:auto;width:max-content;max-width:88%;
  background:var(--fg);color:var(--ink-0);padding:10px 18px;border-radius:var(--r-pill);
  font-weight:700;font-size:var(--t-sm);z-index:400;opacity:0;transform:translateY(12px);
  transition:opacity .25s,transform .25s;pointer-events:none;text-align:center;}
.toast.on{opacity:1;transform:none;}
.modal-bg{position:fixed;inset:0;background:var(--scrim);backdrop-filter:blur(6px);
  display:none;align-items:center;justify-content:center;z-index:350;padding:var(--s4);}
.modal-bg.on{display:flex;}
.modal{background:var(--ink-1);border-radius:var(--r-card);padding:var(--s5);max-width:380px;width:100%;margin:auto 0;}
/* a long window scrolls with its backdrop, so its bottom is always reachable, whatever the phone's bars do */
.modal-bg{overflow-y:auto;overscroll-behavior:contain;align-items:flex-start;padding-bottom:calc(var(--s5) + env(safe-area-inset-bottom));}
.modal h3{font-size:var(--t-h2);margin-bottom:var(--s2);}
.modal p{color:var(--fg-2);font-size:var(--t-sm);margin-bottom:var(--s4);}
.cam-v,.cam-p{width:100%;border-radius:var(--r-ctl);background:#000;aspect-ratio:4/3;object-fit:cover;margin-bottom:var(--s4);}
.cam-p{display:none;}
.modal-btns{display:flex;gap:var(--s2);flex-wrap:wrap;}
.modal-btns .btn{flex:1;}
.hidden-file{display:none;}
body.no-scroll{overflow:hidden;}

/* ---- the card form ----
   Paddle's frame needs 312px of width to lay out its fields, so the dialog is
   wider than the others and scrolls inside itself on a short phone screen
   rather than pushing the Pay button off the bottom. */
.modal.pay{max-width:460px;max-height:92dvh;overflow-y:auto;-webkit-overflow-scrolling:touch;}
.pay-top{display:flex;align-items:center;gap:var(--s3);margin-bottom:var(--s2);}
.pay-top h3{margin:0;flex:1;}
.pay-x{min-height:36px;padding:0 var(--s2);flex:none;}
.pay-plan{font-weight:700;color:var(--fg);font-size:var(--t-sm);margin-bottom:var(--s3);}
.pay-box{min-height:0;min-width:312px;}
.pay-box:not(:empty){margin-bottom:var(--s3);}
.pay-sec{display:flex;gap:var(--s2);align-items:flex-start;margin:0;}
.pay-sec svg{width:14px;height:14px;color:var(--acc);flex:none;margin-top:2px;}
.pay-thanks{text-align:center;padding:var(--s4) 0 var(--s3);}
.pay-thanks svg{width:34px;height:34px;color:var(--ok);}
.pay-thanks h4{font-size:var(--t-h2);margin:var(--s2) 0;}
.pay-thanks p{color:var(--fg-2);font-size:var(--t-sm);margin-bottom:var(--s4);}
@media(max-width:380px){
  .modal-bg{padding:var(--s2);}
  .pay-box{min-width:0;}
}

/* ============ NEW: LANDING EXPLAINER ============ */
.btn-lg{min-height:52px;padding:0 var(--s6);font-size:var(--t-body);}
.finale .fineprint{display:inline-flex;align-items:center;gap:var(--s2);}
.finale .fineprint svg{width:15px;height:15px;color:var(--acc);flex:none;}
.sc-hint{font-size:var(--t-sm);color:var(--fg-3);margin:var(--s5) 0 var(--s3);}

.scgrid{list-style:none;display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:var(--s4);}
.sc{background:var(--ink-1);border:1px solid var(--ink-2);border-radius:var(--r-card);
  padding:var(--s4);display:flex;flex-direction:column;gap:var(--s3);
  transition:border-color .16s,transform .16s;}
.sc:hover{border-color:var(--ink-4);transform:translateY(-2px);}
.sc-h{display:flex;align-items:center;gap:var(--s2);font-weight:700;font-size:var(--t-sm);
  padding-bottom:var(--s3);border-bottom:1px solid var(--ink-2);}
.sc-h svg{color:var(--fg-3);width:16px;height:16px;}
.sc-tag{display:inline-flex;align-items:center;gap:5px;font-size:10px;font-weight:700;
  letter-spacing:.08em;text-transform:uppercase;margin-bottom:var(--s1);}
.sc-tag svg{width:13px;height:13px;}
.sc-r .sc-tag{color:var(--fg-3);}
.sc-p .sc-tag{color:var(--acc);}
.sc p{font-size:var(--t-sm);line-height:1.5;}
.sc-r p{color:var(--fg-3);}
.sc-p p{color:var(--fg);font-weight:600;}
.sc-p{border-inline-start:2px solid var(--acc);padding-inline-start:var(--s3);}
.sc-r{border-inline-start:2px solid var(--ink-3);padding-inline-start:var(--s3);}
.sc-close{display:flex;align-items:center;gap:var(--s2);margin-top:var(--s4);
  font-size:var(--t-sm);color:var(--fg-2);}
.sc-close svg{color:var(--acc);flex:none;}
.steps{list-style:none;}

/* ============ NEW: ONBOARDING ============ */
.welc{list-style:none;display:grid;gap:var(--s3);margin-bottom:var(--s4);}
.welc li{display:flex;gap:var(--s3);align-items:flex-start;font-size:var(--t-sm);color:var(--fg-2);}
.welc svg{color:var(--acc);flex:none;margin-top:2px;}
.agehint{min-height:1.2em;color:var(--acc);font-weight:600;}
#oAge{max-width:140px;}
.swatch .sw{width:22px;height:22px;border-radius:50%;display:block;border:2px solid var(--ink-3);}
.sw-sage{background:#3D7B5E;} .sw-flame{background:#FF7A47;}
.sw-bloom{background:#FF7FB0;} .sw-mint{background:#3DDCA8;}
.swatch.on .sw{border-color:var(--fg);}

/* ---- the check-in ---- */
.qz-h{font-size:var(--t-h2)!important;}
.qz-meta{display:flex;align-items:baseline;justify-content:space-between;gap:var(--s3);
  margin-top:var(--s5);margin-bottom:var(--s2);}
.qz-count{font-size:var(--t-sm);font-weight:700;color:var(--acc);font-variant-numeric:tabular-nums;}
.qz-dim{font-size:var(--t-xs);color:var(--fg-3);text-transform:uppercase;letter-spacing:.08em;font-weight:700;}
.bar.qz-bar{height:6px;margin-bottom:var(--s5);}
.qz-q{font-family:var(--f-display);font-size:clamp(21px,4.4vw,30px);line-height:1.18;
  margin-bottom:var(--s4);min-height:2.2em;}
.qz-opts{display:grid;gap:var(--s2);}
.qz-opt{display:flex;align-items:center;gap:var(--s3);width:100%;text-align:start;
  background:var(--ink-1);border:1px solid var(--ink-3);border-radius:var(--r-ctl);
  padding:var(--s3) var(--s4);min-height:56px;cursor:pointer;color:var(--fg);
  font-family:var(--f-ui);font-size:var(--t-body);line-height:1.35;
  transition:border-color .14s,background .14s,transform .08s;}
.qz-opt:hover{border-color:var(--acc);background:var(--ink-2);}
.qz-opt:active{transform:scale(.99);}
.qz-opt.on{border-color:var(--acc);background:var(--acc-dim);}
.qz-let{display:grid;place-items:center;width:26px;height:26px;flex:none;border-radius:8px;
  background:var(--ink-2);color:var(--fg-2);font-size:var(--t-xs);font-weight:700;}
.qz-opt.on .qz-let{background:var(--acc);color:var(--on-acc);}
.qz-tx{flex:1;min-width:0;}
.qz-tick{opacity:0;color:var(--acc);flex:none;transition:opacity .14s;}
.qz-opt.on .qz-tick{opacity:1;}
.qz-foot{display:flex;justify-content:flex-start;margin-top:var(--s4);}

/* ============ NEW: PROFILE ============ */
.profile{display:grid;gap:var(--s4);}
.pro-score{display:flex;align-items:center;gap:var(--s4);background:var(--acc-dim);
  border-radius:var(--r-card);padding:var(--s4) var(--s5);}
.pro-num{font-family:var(--f-display);font-size:52px;line-height:1;color:var(--acc);}
.pro-num span{font-size:24px;font-weight:600;}
.pro-lab{font-size:var(--t-xs);color:var(--fg-2);text-transform:uppercase;letter-spacing:.08em;font-weight:700;}
.pro-band{font-family:var(--f-display);font-size:var(--t-h2);margin-top:2px;}
.meters{display:grid;gap:var(--s3);}
.mtr-top{display:flex;align-items:center;justify-content:space-between;gap:var(--s3);margin-bottom:6px;}
.mtr-n{display:inline-flex;align-items:center;gap:var(--s2);font-size:var(--t-sm);font-weight:600;}
.mtr-n svg{color:var(--acc);width:16px;height:16px;}
.mtr-v{font-size:var(--t-sm);color:var(--fg-2);font-variant-numeric:tabular-nums;}
.mtr-bar{height:8px;border-radius:var(--r-pill);background:var(--ink-2);overflow:hidden;}
.mtr-bar>i{display:block;height:100%;border-radius:var(--r-pill);background:var(--acc);
  transition:width .5s cubic-bezier(.2,.8,.3,1);}
.pro-blk{background:var(--ink-1);border-radius:var(--r-card);padding:var(--s4);}
.pro-blk h3{font-family:var(--f-ui);font-weight:700;font-size:var(--t-h3);letter-spacing:0;margin-bottom:var(--s2);}
.pro-blk p{color:var(--fg-2);font-size:var(--t-sm);}
.pro-acts{margin:0;padding-inline-start:var(--s5);display:grid;gap:var(--s2);}
.pro-acts li{font-size:var(--t-sm);color:var(--fg-2);}
.pro-acts li::marker{color:var(--acc);font-weight:700;}

/* ============ NEW: DASHBOARD ============ */
.dstrip{margin-bottom:var(--s4);padding-inline:var(--s1);}
.dstrip-row{display:flex;flex-wrap:wrap;gap:var(--s2) var(--s4);margin-bottom:var(--s2);}
.dchip{display:flex;align-items:center;gap:6px;font-size:var(--t-sm);color:var(--fg-3);}
.dchip svg{width:16px;height:16px;color:var(--acc);}
.dchip b{color:var(--fg);font-weight:700;}
.t3row{display:flex;align-items:center;gap:var(--s2);margin-top:var(--s2);}
.t3row input{flex:1;min-width:0;}
.t3chk{width:36px;height:36px;flex:none;border-radius:50%;border:2px solid var(--ink-3);background:transparent;
  display:grid;place-items:center;cursor:pointer;color:transparent;}
.t3chk svg{width:18px;height:18px;}
.t3chk:disabled{opacity:.4;cursor:default;}
.t3row.done .t3chk{background:var(--acc);border-color:var(--acc);color:var(--on-acc);}
.t3row.done input{text-decoration:line-through;color:var(--fg-3);}
.mg-areas{display:flex;flex-wrap:wrap;gap:var(--s2);}
.mg-areas .opt{flex-direction:row;gap:6px;min-height:0;padding:7px 12px;border-radius:var(--r-pill);
  font-size:var(--t-sm);width:auto;}
.mg-areas .opt svg{width:15px;height:15px;margin:0;}
.mg-free{margin-top:var(--s3);}
.gedit{display:grid;gap:var(--s1);}
.gedit .row-btns{margin-top:var(--s2);}
.t3goal{width:36px;height:36px;flex:none;border-radius:50%;border:1px solid var(--ink-3);background:transparent;
  display:grid;place-items:center;cursor:pointer;color:var(--fg-3);}
.t3goal svg{width:17px;height:17px;}
.t3goal.on{background:var(--acc-dim);border-color:var(--acc);color:var(--acc);}
.t3tag{display:flex;align-items:center;gap:6px;font-size:var(--t-xs);color:var(--acc);font-weight:600;
  margin-top:4px;padding-inline-start:44px;}
.t3tag svg{width:13px;height:13px;}
.t3hint{margin-top:var(--s3);}
.wk-nav{display:flex;align-items:center;justify-content:space-between;gap:var(--s2);margin:var(--s2) 0 var(--s3);font-weight:700;color:var(--fg-2);font-size:var(--t-sm);}
.wk-nav .t3act:disabled{opacity:.3;}
.wk-nav [data-wk-nav="-1"] svg,[dir=rtl] .wk-nav [data-wk-nav="1"] svg{transform:scaleX(-1);}
[dir=rtl] .wk-nav [data-wk-nav="-1"] svg{transform:none;}
.wk-tiles{display:flex;gap:var(--s2);margin-bottom:var(--s4);}
.wk-tile{flex:1;min-width:0;padding:var(--s3) var(--s2);border-radius:var(--r-ctl);background:var(--acc-dim);text-align:center;}
.wk-tile b{display:block;font-size:26px;line-height:1.1;color:var(--acc);}
.wk-tile span{display:block;font-size:var(--t-xs);color:var(--fg-2);margin-top:2px;}
.wk-grid{display:grid;gap:var(--s3);}
.wk-cells{display:grid;grid-template-columns:repeat(7,1fr);gap:4px;justify-items:center;}
.wk-day{display:flex;flex-direction:column;align-items:center;gap:1px;width:100%;max-width:44px;padding:4px 0;border:0;border-radius:12px;background:none;color:var(--fg-2);font:inherit;cursor:pointer;}
.wk-day span{font-size:var(--t-xs);}
.wk-day b{font-size:var(--t-sm);}
.wk-day.today b{color:var(--acc);}
.wk-day.on{background:var(--acc);color:#fff;}
.wk-day.on b{color:#fff;}
.wk-day:disabled{opacity:.4;cursor:default;}
.wk-row{display:grid;gap:6px;}
.wk-name{display:flex;align-items:center;gap:6px;font-size:var(--t-sm);font-weight:700;color:var(--fg);min-width:0;}
.wk-name>span{overflow:hidden;text-overflow:ellipsis;white-space:nowrap;}
.wk-name svg{width:15px;height:15px;color:var(--acc);flex:none;}
.wk-n{display:inline-flex;align-items:center;gap:2px;margin-inline-start:auto;color:var(--acc);font-size:var(--t-xs);}
.wk-n svg{width:13px;height:13px;}
.wk-dot{display:flex;align-items:center;justify-content:center;width:30px;height:30px;border-radius:50%;border:2px solid var(--ink-2);color:#fff;font-size:15px;}
.wk-dot svg{width:16px;height:16px;}
.wk-dot.on{background:var(--acc);border-color:var(--acc);}
.wk-dot.num{background:var(--acc-dim);border-color:var(--acc-dim);color:var(--acc);}
.wk-dot.num b{font-size:var(--t-xs);}
.wk-dot.emo{border-color:transparent;}
.wk-dot.fut{border-style:dashed;opacity:.45;}
.wk-dot.sel:not(.on){border-color:var(--acc);}
.wk-tap{margin-top:var(--s3);}
.wk-panel{margin-top:var(--s2);padding:var(--s3);border-radius:var(--r-ctl);background:var(--ink-0);border:1px solid var(--ink-2);}
.wk-panel h4{margin-bottom:var(--s2);}
.wk-list{list-style:none;margin:0 0 var(--s2);padding:0;display:grid;gap:6px;font-size:var(--t-sm);}
.wk-list li{display:flex;gap:6px;align-items:flex-start;}
.wk-list svg{width:15px;height:15px;color:var(--acc);flex:none;margin-top:3px;}
.gwhy{display:flex;gap:6px;align-items:flex-start;margin:4px 0 var(--s2);font-size:var(--t-sm);color:var(--fg-2);}
.gwhy svg,.t3g-why svg{width:15px;height:15px;color:var(--acc);flex:none;margin-top:3px;}
.gwhy b{color:var(--acc);}
.gwhy-add{margin:2px 0 var(--s2);}
.why-f label{display:flex;align-items:center;gap:6px;}
.why-f label svg{width:16px;height:16px;color:var(--acc);}
.why-f .mg-picks{margin-top:var(--s2);}
.t3g-why{display:flex;gap:6px;align-items:flex-start;margin:-4px 0 var(--s2);font-size:var(--t-xs);color:var(--fg-2);}
.wk-dot.rested{background:var(--acc-dim);border-color:var(--acc-dim);font-size:14px;}
.wk-li-e{flex:none;font-size:13px;}
.fg-picks{margin-top:var(--s3);}
.fg-picks .t3idea.on{border-style:solid;border-color:var(--acc);background:var(--acc-dim);color:var(--acc);font-weight:700;}
.vision:empty{display:none;}
.vision-line{display:flex;gap:var(--s2);align-items:flex-start;width:100%;margin:0 0 var(--s3);padding:var(--s3) var(--s4);border:0;border-radius:var(--r-card);
  background:var(--acc-dim);color:var(--fg);font:inherit;text-align:start;cursor:pointer;}
.vision-line svg{width:18px;height:18px;color:var(--acc);flex:none;margin-top:3px;}
.vision-line small{display:block;font-size:var(--t-xs);color:var(--acc);font-weight:700;}
.vision-line>span{flex:1;min-width:0;}
.vision-line .vis-edit{width:16px;height:16px;color:var(--fg-3);flex:none;margin-top:3px;}
.vision-line b{display:block;font-size:var(--t-body);line-height:1.4;}
.vision .row-btns{margin-top:var(--s3);}
.vision .mg-picks .t3idea.on,.cir-item .opt.on{border-style:solid;border-color:var(--acc);background:var(--acc-dim);color:var(--acc);font-weight:700;}
.wk-vision{display:flex;gap:6px;align-items:flex-start;margin:0 0 var(--s3);font-size:var(--t-sm);color:var(--fg);}
.wk-vision svg{width:16px;height:16px;color:var(--acc);flex:none;margin-top:3px;}
.wk-vision small{color:var(--acc);font-weight:700;font-size:var(--t-sm);}
.eve-choice,.wk-feel{display:flex;gap:6px;align-items:flex-start;}
.eve-choice{font-size:var(--t-sm);color:var(--fg-2);margin-top:var(--s2);}
.eve-choice svg,.wk-feel svg{width:15px;height:15px;color:var(--acc);flex:none;margin-top:3px;}
#eveBox .field label{display:flex;align-items:center;gap:6px;}
#eveBox .field label svg{width:16px;height:16px;color:var(--acc);flex:none;}
.splash{position:fixed;inset:0;z-index:10000;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:var(--s3);
  padding:var(--s5);background:var(--ink-0);text-align:center;transition:opacity .35s ease;}
.splash[hidden]{display:none;}
.splash.out{opacity:0;pointer-events:none;}
.splash img{width:96px;height:96px;border-radius:24px;box-shadow:0 8px 30px rgba(0,0,0,.08);animation:rise .5s ease both;}
.splash-name .wordmark{font-size:40px;}
.splash-tag{font-size:var(--t-body);color:var(--fg-2);animation:rise .5s .1s ease both;}
.splash-line{font-size:var(--t-sm);font-weight:700;color:var(--acc);max-width:280px;line-height:1.5;animation:rise .5s .2s ease both;}
@media (prefers-reduced-motion:reduce){.splash img,.splash-tag,.splash-line{animation:none;}}
.home-game{display:flex;align-items:center;gap:12px;width:100%;margin:0 0 var(--s3);padding:14px 16px;border-radius:var(--r-card);border:0;
  background:linear-gradient(135deg,var(--acc),var(--acc-hi));color:#fff;font:inherit;text-align:start;cursor:pointer;box-shadow:0 6px 18px rgba(46,95,73,.22);}
.home-game[hidden]{display:none;}
.hg-ic{display:grid;place-items:center;width:46px;height:46px;border-radius:14px;background:rgba(255,255,255,.18);flex:none;}
.hg-ic svg{width:24px;height:24px;color:#fff;}
.hg-t{flex:1;display:grid;gap:1px;min-width:0;}
.hg-t small{font-size:var(--t-xs);font-weight:700;opacity:.85;}
.hg-t b{font-size:17px;}
.hg-t em{font-style:normal;font-size:var(--t-xs);opacity:.85;}
.hg-go{flex:none;padding:8px 16px;border-radius:var(--r-pill);background:#fff;color:var(--acc-hi);font-weight:800;font-size:var(--t-sm);}
.home-game.done{background:var(--ink-1);color:var(--fg);box-shadow:none;border:1px solid var(--ink-2);}
.home-game.done .hg-ic{background:var(--acc-dim);}
.home-game.done .hg-ic svg{color:var(--acc);}
.home-game.done .hg-go{background:var(--acc-dim);color:var(--acc);}
.t3open{display:flex;align-items:center;gap:8px;width:100%;margin-top:var(--s3);padding:12px 4px;border:0;border-top:1px solid var(--ink-2);
  background:none;color:var(--acc);font:inherit;font-weight:700;cursor:pointer;text-align:start;}
.t3open>svg:first-child{width:18px;height:18px;}
.t3open span{flex:1;}
.t3open .t3open-c{width:16px;height:16px;transform:rotate(90deg);transition:transform .2s;}
.t3open.on .t3open-c{transform:rotate(-90deg);}
.t3add{padding-top:var(--s2);animation:rise .25s ease both;}
.t3chip.on{border-style:solid;border-color:var(--acc);background:var(--acc-dim);color:var(--acc);font-weight:700;}
.t3chip:disabled{opacity:.6;}
.gm-list{display:grid;gap:10px;}
.gm-card{display:flex;align-items:center;gap:12px;padding:14px;border-radius:var(--r-card);border:1px solid var(--ink-2);background:var(--ink-0);font:inherit;color:var(--fg);text-align:start;cursor:pointer;}
.gm-card.daily{border-color:var(--acc);box-shadow:0 0 0 1px var(--acc);}
.gm-ic{display:grid;place-items:center;width:44px;height:44px;border-radius:12px;background:var(--acc-dim);color:var(--acc);flex:none;}
.gm-ic svg{width:22px;height:22px;}
.gm-txt{flex:1;display:grid;gap:2px;}
.gm-txt small{color:var(--fg-2);font-size:var(--t-xs);}
.gm-txt em{font-style:normal;font-size:var(--t-xs);color:var(--acc);font-weight:700;}
.gm-n{color:var(--acc);font-weight:700;font-size:var(--t-sm);}
.gm-head{display:flex;justify-content:space-between;align-items:center;gap:10px;margin-bottom:var(--s4);}
.gm-dots{display:flex;gap:5px;}
.gm-dots i{width:9px;height:9px;border-radius:50%;background:var(--ink-3);}
.gm-dots i.on{background:var(--acc);}
.gm-dots i.cur{background:var(--acc);box-shadow:0 0 0 3px var(--acc-dim);}
.gm-q{font-size:20px;font-weight:800;line-height:1.4;margin:0 0 6px;text-align:center;}
.gm-ask{text-align:center;color:var(--fg-2);margin:0 0 var(--s4);}
.gm-opts{display:grid;gap:10px;}
.gm-opts.two{grid-template-columns:1fr 1fr;}
.gm-opt{display:flex;align-items:center;justify-content:center;gap:8px;min-height:54px;padding:12px;border-radius:var(--r-ctl);border:1.5px solid var(--ink-3);
  background:var(--ink-0);color:var(--fg);font:inherit;font-weight:600;cursor:pointer;text-align:center;line-height:1.4;}
.gm-opt svg{width:18px;height:18px;color:var(--acc);}
.gm-opt.best{border-color:var(--acc);background:var(--acc-dim);}
.gm-opt.picked:not(.best){border-color:#D99A26;}
.gm-opt:disabled{cursor:default;}
.gm-fb{margin-top:var(--s4);padding:var(--s3) var(--s4);border-radius:var(--r-card);animation:rise .3s ease both;}
.gm-fb.good{background:var(--acc-dim);}
.gm-fb.soft{background:rgba(217,154,38,.12);}
.gm-fb p{margin:0 0 var(--s3);font-weight:600;line-height:1.5;}
.gm-best{padding:8px 12px;border-radius:10px;background:var(--ink-0);border-inline-start:3px solid var(--acc);font-weight:700;}
.gm-opts.three{grid-template-columns:1fr 1fr 1fr;}
.gm-opts.three .gm-opt{flex-direction:column;gap:4px;font-size:var(--t-sm);}
.gm-lv{display:inline-block;margin-inline-start:6px;padding:1px 8px;border-radius:var(--r-pill);font-size:var(--t-xs);font-weight:700;vertical-align:middle;}
.gm-lv.l1{background:var(--acc-dim);color:var(--acc);}
.gm-lv.l2{background:rgba(217,154,38,.15);color:#B57A10;}
.gm-lv.l3{background:rgba(194,71,127,.13);color:#B23C70;}
.gm-up{text-align:center;font-weight:800;color:var(--acc);margin:-6px 0 var(--s3);animation:rise .4s ease both;}
.gm-lv.l4{background:rgba(91,77,184,.14);color:#5B4DB8;}
.gm-up.down{color:var(--fg-2);}
.gm-back{text-align:center;font-size:var(--t-sm);color:#B57A10;margin:-6px 0 var(--s3);}
.gm-newb{display:inline-block;margin-inline-start:6px;padding:1px 8px;border-radius:var(--r-pill);background:#D99A26;color:#fff;font-size:var(--t-xs);font-weight:800;vertical-align:middle;}
.gm-learn{display:flex;gap:8px;align-items:flex-start;margin:var(--s3) 0;padding:12px 14px;border-radius:var(--r-ctl);background:var(--acc-dim);color:var(--fg);font-size:var(--t-sm);line-height:1.5;}
.gm-learn svg{flex:none;width:18px;height:18px;color:var(--acc);margin-top:2px;}
.gm-sp-intro{display:flex;flex-direction:column;align-items:center;gap:8px;text-align:center;margin:var(--s3) 0 var(--s4);}
.gm-sp-intro svg{width:42px;height:42px;color:#D99A26;}
.gm-sp .gm-head{gap:10px;}
.gm-sp-score{margin-inline-start:auto;color:var(--acc);font-weight:800;}
.gm-timer{font-weight:800;min-width:44px;text-align:end;}
.gm-tbar{height:6px;border-radius:3px;background:var(--ink-2);overflow:hidden;margin:0 0 var(--s4);}
.gm-tbar i{display:block;height:100%;background:linear-gradient(90deg,#D99A26,var(--acc));transition:width .25s linear;}
.gm-flash{min-height:26px;text-align:center;font-weight:800;margin:var(--s3) 0 0;}
.gm-flash.good{color:var(--acc);}
.gm-flash.soft{color:#B57A10;}
.help-steps{list-style:none;margin:0;padding:0;display:grid;gap:14px;counter-reset:hs;}
.help-steps li{display:flex;gap:12px;align-items:flex-start;}
.hp-ic{display:grid;place-items:center;flex:none;width:40px;height:40px;border-radius:12px;background:var(--acc-dim);}
.hp-ic svg{width:20px;height:20px;color:var(--acc);}
.help-steps b{display:block;font-size:16px;margin-bottom:2px;}
.help-steps small{display:block;font-size:var(--t-sm);color:var(--fg-2);line-height:1.55;}
.help-tips-t{display:flex;align-items:center;gap:8px;font-size:16px;margin:var(--s5) 0 var(--s2);}
.help-tips-t svg{width:18px;height:18px;color:#D99A26;}
.help-tips{margin:0;padding-inline-start:20px;display:grid;gap:6px;font-size:var(--t-sm);color:var(--fg-2);line-height:1.55;}
#howto .help-steps{max-width:560px;margin:var(--s4) auto 0;text-align:start;}
#howto .help-tips-t,#howto .help-tips{max-width:560px;margin-inline:auto;text-align:start;}
.pause-btn{display:flex;align-items:center;gap:12px;width:100%;margin:0 0 var(--s3);padding:12px 14px;border-radius:var(--r-card);
  border:1px solid var(--ink-2);background:var(--ink-0);color:var(--fg);font:inherit;text-align:start;cursor:pointer;}
.pause-btn>span:nth-child(2){flex:1;display:grid;gap:1px;}
.pause-btn b{font-size:16px;}
.pause-btn small{font-size:var(--t-xs);color:var(--fg-2);}
.pause-btn>svg{width:16px;height:16px;color:var(--fg-2);}
[dir=rtl] .pause-btn>svg{transform:scaleX(-1);}
.pz-ic{display:grid;place-items:center;width:42px;height:42px;border-radius:50%;background:linear-gradient(135deg,#DCEEF2,#E6F1EA);flex:none;}
.pz-ic svg{width:22px;height:22px;color:#3B7F8C;}
.pz-modal{max-width:420px;}
.pz-top{display:flex;align-items:center;justify-content:space-between;margin-bottom:var(--s2);
  position:sticky;top:0;z-index:2;background:var(--ink-1);margin-top:calc(-1 * var(--s5));padding-top:var(--s5);padding-bottom:6px;border-radius:var(--r-card) var(--r-card) 0 0;}
.pz-top h3{display:flex;align-items:center;gap:8px;margin:0;}
.pz-top h3 svg{width:20px;height:20px;color:#3B7F8C;}
.pz-dots{display:flex;gap:5px;justify-content:center;margin:0 0 var(--s4);}
.pz-dots i{width:24px;height:5px;border-radius:3px;background:var(--ink-3);}
.pz-dots i.on,.pz-dots i.cur{background:#3B7F8C;}
.modal .pz-big,.pz-big{color:var(--fg);font-size:19px;font-weight:800;line-height:1.45;text-align:center;margin:0 0 6px;}
.modal .pz-sub,.pz-sub{text-align:center;color:var(--fg-2);font-size:var(--t-sm);line-height:1.55;margin:0 0 var(--s4);}
.pz-breath{display:grid;place-items:center;height:220px;position:relative;}
.pz-in{position:absolute;display:grid;justify-items:center;gap:2px;text-align:center;max-width:180px;}
.pz-in b{font-size:16px;color:#2E6570;line-height:1.3;}
.pz-in span{font-size:26px;font-weight:800;color:#2E6570;}
.pz-how{margin-bottom:0;}
.pz-circle{width:90px;height:90px;border-radius:50%;background:radial-gradient(circle,#BFE3E9,#8CC7D1);transition:transform 4s ease-in-out;transform:scale(1);opacity:.9;}
.pz-circle.in,.pz-circle.hold{transform:scale(2.1);}
.pz-circle.hold{box-shadow:0 0 0 6px rgba(140,199,209,.35);}
.pz-circle.out{transform:scale(1);transition:transform 7s ease-in-out;}
.pz-feels{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;}
.pz-feel{display:flex;flex-direction:column;align-items:center;gap:2px;padding:10px 4px;border-radius:var(--r-ctl);border:1.5px solid var(--ink-3);background:var(--ink-0);
  font:inherit;font-size:var(--t-sm);color:var(--fg);cursor:pointer;}
.pz-feel span{font-size:26px;line-height:1.2;}
.pz-feel.pos{background:rgba(217,154,38,.07);}
.pz-first{margin:0 auto var(--s3);display:flex;}
.pause-btn.done{opacity:.85;}
.pause-btn.done .pz-ic{background:var(--acc-dim);}
.pause-btn.done .pz-ic svg{color:var(--acc);}
.feel-btn .pz-ic{background:linear-gradient(135deg,#FBEFD9,#F3E6F0);}
.feel-btn .pz-ic svg{color:#B57A10;}
.pz-feel:active{border-color:#3B7F8C;}
.pz-felt{text-align:center;font-weight:700;color:#2E6570;margin:0 0 var(--s2);}
.pz-acts{display:grid;gap:8px;margin-bottom:var(--s3);}
.pz-act{padding:12px;border-radius:var(--r-ctl);border:1.5px solid var(--ink-3);background:var(--ink-0);font:inherit;color:var(--fg);text-align:start;cursor:pointer;line-height:1.4;}
.pz-act:hover{border-color:#3B7F8C;}
.pz-end{text-align:center;}
.pz-endic{display:inline-grid;place-items:center;width:56px;height:56px;border-radius:50%;background:var(--acc-dim);margin-bottom:var(--s3);}
.pz-endic svg{width:28px;height:28px;color:var(--acc);}
.pz-chosen{font-weight:700;color:var(--acc);margin:0 0 6px;}
.wk-pzf{display:flex;flex-wrap:wrap;gap:6px;align-items:center;margin:0 0 var(--s3);font-size:var(--t-sm);color:var(--fg-2);}
.wk-pzf b{padding:2px 10px;border-radius:var(--r-pill);background:#E6F1F3;color:#2E6570;font-weight:700;}
.gm-feel{text-align:center;margin:0 0 6px;}
.gm-feel{font-weight:700;color:#2E6570;}
.fl-opts{grid-template-columns:1fr 1fr;}
.fl-opts .gm-opt{flex-direction:column;gap:2px;}
.fl-e{font-size:24px;line-height:1.2;}
.fl-dict{margin-top:var(--s4);border:1px solid var(--ink-2);border-radius:var(--r-card);background:var(--ink-0);}
.fl-dict summary{display:flex;align-items:center;gap:10px;padding:12px 14px;cursor:pointer;list-style:none;}
.fl-dict summary::-webkit-details-marker{display:none;}
.fl-dict summary>svg:first-child{width:20px;height:20px;color:var(--acc);}
.fl-dict summary>span{flex:1;display:grid;}
.fl-dict summary small{font-size:var(--t-xs);color:var(--fg-2);}
.fl-dict .fl-c{width:16px;height:16px;transform:rotate(90deg);transition:transform .2s;color:var(--fg-2);}
.fl-dict[open] .fl-c{transform:rotate(-90deg);}
.fl-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px;padding:0 12px 12px;}
.fl-item{display:flex;gap:8px;align-items:flex-start;padding:8px;border-radius:var(--r-ctl);background:var(--ink-1);}
.fl-item b{display:block;font-size:var(--t-sm);}
.fl-item small{display:block;font-size:var(--t-xs);color:var(--fg-2);line-height:1.4;}
.tl-box{border:1.5px solid rgba(217,154,38,.45);background:linear-gradient(180deg,rgba(217,154,38,.08),transparent 70%);}
.tl-head{display:flex;align-items:center;gap:6px;font-size:var(--t-xs);font-weight:800;color:#B57A10;margin-bottom:8px;}
.tl-head svg{width:16px;height:16px;}
.tl-main{display:flex;align-items:center;gap:10px;margin-bottom:6px;}
.tl-main b{font-size:16px;line-height:1.4;}
.tl-ic{display:grid;place-items:center;flex:none;width:38px;height:38px;border-radius:12px;background:rgba(217,154,38,.15);}
.tl-ic svg{width:20px;height:20px;color:#B57A10;}
.tl-why{font-size:var(--t-sm);color:var(--fg-2);line-height:1.55;margin:0 0 var(--s3);}
.tl-why span{font-weight:700;color:var(--fg);}
.ln-list{list-style:none;margin:0;padding:0;display:grid;gap:10px;}
.ln-list li{display:flex;gap:10px;align-items:flex-start;line-height:1.5;}
.ln-list svg{flex:none;width:18px;height:18px;color:var(--acc);margin-top:3px;}
.pz-types{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-bottom:var(--s4);}
.pz-type{display:grid;gap:2px;padding:10px;border-radius:var(--r-ctl);border:1.5px solid var(--ink-3);background:var(--ink-0);font:inherit;color:var(--fg);text-align:start;cursor:pointer;}
.pz-type small{font-size:var(--t-xs);color:var(--fg-2);}
.pz-type.on{border-color:#3B7F8C;background:#E6F1F3;}
.pz-circle.hold2{transform:scale(1);}
.sc-step{text-align:center;min-height:200px;display:grid;align-content:center;gap:6px;margin-bottom:var(--s4);}
.sc-heart{font-size:44px;text-align:center;margin-bottom:6px;}
.modal .sc-say,.sc-say{font-size:21px;font-weight:800;line-height:1.45;color:#8A5A12;margin:0;}
.wl-card .boxh{display:flex;align-items:center;gap:8px;}
.gr-row{display:flex;gap:10px;align-items:flex-start;margin-bottom:10px;}
.gr-n{display:grid;place-items:center;flex:none;width:28px;height:28px;border-radius:50%;background:rgba(217,154,38,.15);color:#B57A10;font-weight:800;margin-top:8px;}
.gr-in{flex:1;display:grid;gap:4px;}
.gr-in input{width:100%;}
.gr-in .gr-why{font-size:var(--t-sm);padding-block:6px;}
.wl-done{align-self:center;font-size:var(--t-sm);color:var(--acc);font-weight:700;}
.gr-hist{margin-top:var(--s3);}
.gr-hist summary{display:flex;gap:8px;align-items:center;cursor:pointer;font-weight:700;color:var(--acc);}
.gr-hist summary svg{width:18px;height:18px;}
.gr-day{margin-top:10px;}
.gr-day ul{margin:4px 0 0;padding-inline-start:20px;}
.gr-day small{color:var(--fg-2);}
.wl-pick{font-weight:800;font-size:16px;margin:0 0 6px;}
.wl-idea{margin:0 0 var(--s3);color:var(--fg-2);}
.path-box{margin:0 0 var(--s3);padding:14px 16px 12px;border-radius:var(--r-card);background:linear-gradient(135deg,#F3F8F4,#FBF5EA);border:1px solid var(--ink-2);}
.path-box.full{background:linear-gradient(135deg,#E3F2E8,#FCEFD5);border-color:rgba(61,123,94,.35);}
.path-box.pop{animation:pathpop .6s ease;}
@keyframes pathpop{0%{transform:scale(1)}40%{transform:scale(1.03)}100%{transform:scale(1)}}
.path-top{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:10px;}
.path-top b{font-size:16px;}
.path-top span{font-size:var(--t-sm);color:var(--fg-2);font-weight:700;}
.path-steps{display:flex;align-items:flex-start;}
.path-line{flex:1;height:3px;border-radius:2px;background:var(--ink-3);margin-top:21px;}
.path-line.on{background:var(--acc);}
.path-step{display:grid;justify-items:center;gap:4px;padding:0;border:0;background:none;font:inherit;color:var(--fg-2);cursor:pointer;min-width:58px;}
.path-dot{display:grid;place-items:center;width:44px;height:44px;border-radius:50%;background:#fff;border:2px solid var(--ink-3);transition:all .25s;}
.path-dot svg{width:20px;height:20px;color:var(--fg-2);}
.path-step small{font-size:var(--t-xs);font-weight:700;}
.path-step.is-next .path-dot{border-color:#D99A26;box-shadow:0 0 0 4px rgba(217,154,38,.18);animation:pathnext 1.8s ease-in-out infinite;}
.path-step.is-next small{color:#B57A10;}
@keyframes pathnext{0%,100%{box-shadow:0 0 0 4px rgba(217,154,38,.18)}50%{box-shadow:0 0 0 7px rgba(217,154,38,.08)}}
.path-step.on .path-dot{background:var(--acc);border-color:var(--acc);}
.path-step.on .path-dot svg{color:#fff;}
.path-step.on small{color:var(--acc);}
.path-msg{margin:10px 0 0;font-size:var(--t-sm);font-weight:700;color:var(--fg);text-align:center;}
.path-streak{display:inline-block;margin-inline-start:6px;padding:1px 8px;border-radius:var(--r-pill);background:rgba(217,154,38,.15);color:#B57A10;}
@media (prefers-reduced-motion: reduce){ .path-step.is-next .path-dot,.path-box.pop{animation:none;} }
.path-note{display:flex;gap:6px;align-items:center;justify-content:center;margin:6px 0 0;font-size:var(--t-sm);color:var(--acc);font-weight:700;}
.path-note svg{width:15px;height:15px;flex:none;}
.path-note.pn-plan{color:#2E6570;font-weight:600;}
.path-bonus{display:flex;gap:6px;align-items:center;justify-content:center;margin-top:10px;padding-top:10px;border-top:1px dashed var(--ink-3);font-size:var(--t-xs);color:var(--fg-2);}
.pb{display:inline-flex;align-items:center;gap:4px;padding:4px 10px;border-radius:var(--r-pill);border:1px solid var(--ink-3);background:#fff;font:inherit;font-size:var(--t-xs);color:var(--fg-2);cursor:pointer;}
.pb svg{width:13px;height:13px;}
.pb.on{background:var(--acc-dim);border-color:var(--acc);color:var(--acc);font-weight:700;}
.pz-chips{margin-bottom:var(--s3);justify-content:center;}
.pz-in1{width:100%;margin-bottom:var(--s3);}
.modal .pz-q2{font-size:16px;margin-top:var(--s2);}
.pz-rt{margin:var(--s3) 0 var(--s2);text-align:start;}
.it-row{display:flex;align-items:center;gap:6px;padding:8px 10px;border-radius:var(--r-ctl);border:1px solid var(--ink-2);background:var(--ink-0);}
.it-row span{flex:1;font-size:var(--t-sm);line-height:1.4;}
.it-row .btn{flex:none;}
.t3tag{display:grid;place-items:center;flex:none;width:28px;color:#B57A10;}
.t3tag svg{width:16px;height:16px;}
.t3tag.rt{color:#3B7F8C;}
.trk-init{margin-top:-6px;color:#B57A10;font-weight:600;}
.it-sel{display:grid;gap:6px;margin-bottom:var(--s3);}
.it-selrow{display:flex;align-items:center;gap:6px;}
.it-selrow>svg{flex:none;width:16px;height:16px;color:#B57A10;}
.it-selrow input{flex:1;min-width:0;}
.it-btns{justify-content:center;}
.it-room{color:#B57A10;font-weight:700;}
.pz-chips .t3chip:disabled{opacity:.4;cursor:default;}
.trk-who{display:flex;flex-wrap:wrap;align-items:center;gap:6px;margin-bottom:var(--s3);}
.trk-who-l{font-size:var(--t-sm);font-weight:700;color:var(--fg-2);margin-inline-end:4px;}
.trk-wb{display:inline-flex;align-items:center;gap:6px;padding:7px 14px;border-radius:var(--r-pill);border:1.5px solid var(--ink-3);background:var(--ink-0);font:inherit;font-weight:700;color:var(--fg);cursor:pointer;}
.trk-wb svg{width:16px;height:16px;}
.trk-wb.on{border-color:var(--acc);background:var(--acc);color:#fff;}
.trk-wb.kid.on{border-color:#D9792B;background:#D9792B;}
.trk-wb.add{border-style:dashed;color:var(--fg-2);}
.trk-kidform{display:grid;gap:8px;padding:12px;margin-bottom:var(--s3);border-radius:var(--r-card);background:#FDF3EA;border:1px solid #f1d9c2;}
.t3seg.trk-ages{grid-template-columns:repeat(4,1fr);margin:0;}
.t3seg.trk-ages button{direction:ltr;unicode-bidi:isolate;padding:8px 2px;min-width:0;}
.t3seg.trk-tabs{display:flex;flex-wrap:wrap;gap:2px;margin-bottom:var(--s3);padding:3px;}
.t3seg.trk-tabs button{flex:1 1 0;}
.t3seg.trk-tabs{border-radius:18px;}
.t3seg.trk-tabs button{padding:8px 4px;font-size:var(--t-sm);min-width:min-content;white-space:normal;line-height:1.2;text-wrap:balance;border-radius:14px;}

.trk-main{padding:16px;border-radius:var(--r-card);background:var(--ink-0);border:1px solid var(--ink-2);box-shadow:0 4px 16px rgba(0,0,0,.05);border-top:5px solid var(--sc);margin-bottom:var(--s3);}
.trk-main.kid{background:linear-gradient(180deg,#FFF8EF,var(--ink-0) 40%);}
.trk-head{display:flex;justify-content:space-between;align-items:baseline;gap:8px;margin-bottom:8px;flex-wrap:wrap;}
.trk-head h3{margin:0;font-size:20px;color:var(--sc);}
.trk-head span{font-size:var(--t-sm);color:var(--fg-2);}
.trk-main .ps-week{margin-bottom:var(--s3);}
.trk-rname{display:inline-flex;align-items:center;gap:6px;padding:0;border:0;background:none;font:inherit;font-weight:700;color:var(--fg);text-align:start;cursor:text;}
.trk-remo{font-size:16px;}
.trk-rin{width:100%;min-width:90px;padding:4px 8px;font-size:var(--t-sm);}
.trk-rdel{display:none;}
.trk-grid th.mcol:hover .trk-rdel,.trk-grid th.mcol:focus-within .trk-rdel{display:inline-grid;}
.trk-rdel{place-items:center;width:22px;height:22px;border-radius:50%;border:0;background:var(--ink-2);color:var(--fg-2);cursor:pointer;margin-inline-start:4px;vertical-align:middle;}
.trk-rdel svg{width:12px;height:12px;}
.trk-edith{font-size:var(--t-xs);color:var(--fg-3);margin:6px 0 0;}
.trk-emptymsg{font-weight:700;color:var(--fg-2);margin:8px 0;}
.trk-c30goal{display:flex;align-items:center;gap:8px;margin-bottom:8px;font-size:17px;}
.trk-addrow{margin-top:var(--s3);}
.trk-ideas{margin-top:6px;align-items:center;}
.trk-ideas-l{font-size:var(--t-xs);font-weight:700;color:var(--fg-2);}
.trk-prize{margin-top:var(--s3);}
.trk-prize label{font-weight:700;color:#B5651D;}
.trk-kidnote{font-size:var(--t-xs);color:var(--fg-2);margin:8px 0 0;}
.trk-actions{display:flex;flex-wrap:wrap;gap:8px;margin-top:var(--s4);}
.trk-actions .btn-primary{flex:1;}
.trk-actions .btn.on{border-color:var(--acc);color:var(--acc);}
.trk-cam{display:inline-grid;place-items:center;width:48px;padding:0;cursor:pointer;}
.trk-cam svg{width:20px;height:20px;}
.sheet-prize b{color:var(--sc);}
.gm-who{margin-bottom:var(--s2);}
.t3seg.gm-bands{grid-template-columns:repeat(3,1fr);margin:0 0 var(--s2);}
.gm-forp{font-size:var(--t-sm);color:#B57A10;font-weight:600;margin:0 0 var(--s3);}
.kid-agerow{display:grid;gap:6px;padding:10px 12px;margin:0 0 var(--s3);border-radius:var(--r-ctl);background:#FDF3EA;}
.kid-agerow>span{font-weight:700;color:#B5651D;font-size:var(--t-sm);}
.gm-forwho{display:inline-block;margin:0 0 8px;padding:3px 12px;border-radius:var(--r-pill);background:#FDF3EA;color:#B5651D;font-weight:700;font-size:var(--t-sm);}
.kid-agerow{display:flex !important;align-items:center;justify-content:space-between;gap:10px;}
.kid-agerow label{font-weight:700;color:#B5651D;font-size:var(--t-sm);}
.kid-agerow.plain{padding:0;background:none;margin:0;}
.kid-ageset{display:flex;align-items:center;gap:6px;}
.kid-ageset input{width:64px;text-align:center;font-size:18px;font-weight:800;padding:6px;}
.kid-ageset .t3act{font-size:20px;font-weight:800;}
.trk-hrow th{padding:12px 6px 4px !important;text-align:start;background:none;border:0;}
.trk-hrow .trk-rname{font-size:17px;color:var(--sc);font-weight:800;}
.trk-subbtn{display:inline-flex;align-items:center;gap:4px;margin-inline-start:10px;padding:3px 10px;border-radius:var(--r-pill);border:1px dashed var(--ink-3);background:none;font:inherit;font-size:var(--t-xs);color:var(--fg-2);cursor:pointer;vertical-align:middle;}
.trk-subbtn svg{width:12px;height:12px;}
.trk-sub th.mcol{padding-inline-start:18px !important;}
.trk-sub th.mcol .trk-rname{font-weight:600;}
.trk-subrow td{padding:4px 0 8px !important;}
.trk-conc{display:flex;gap:8px;align-items:flex-start;font-size:var(--t-sm);color:var(--fg-2);margin:var(--s3) 0 6px;line-height:1.5;}
.trk-conc svg{flex:none;width:16px;height:16px;color:var(--sc);margin-top:3px;}
.trk-addrow{flex-wrap:wrap;}
.trk-addrow input{flex:1 1 100%;}
.sheet-grid tr.sg-hrow td{background:var(--sb);color:var(--sc);font-weight:800;font-size:15px;padding:6px 10px;text-align:start;}
.sheet-grid tr.sg-sub td.sg-goal{padding-inline-start:18px;}
.trk-grid th.mcol{min-width:150px;width:150px;max-width:170px;}
.trk-grid .mcol .trk-rname{display:flex;align-items:flex-start;max-width:100%;line-height:1.3;}
.trk-grid .mcol .trk-rname span{white-space:normal;overflow:visible;text-overflow:clip;display:inline;}
.trk-grid .mcol .trk-rname .trk-remo{flex:none;}
.trk-hp{display:flex;flex-wrap:wrap;align-items:center;gap:6px 8px;margin-top:6px;max-width:calc(100vw - 90px);position:sticky;inset-inline-start:6px;}
.trk-hrow th{white-space:normal;}
.trk-hpbar{flex:0 0 120px;height:8px;border-radius:4px;background:var(--ink-2);overflow:hidden;}
.trk-hpbar i{display:block;height:100%;background:var(--sc);border-radius:4px;transition:width .4s;}
.trk-hp b{font-size:var(--t-xs);color:var(--fg-2);font-weight:700;}
.trk-hp.full b{color:var(--sc);}
#fbText{width:100%;margin:var(--s2) 0;resize:vertical;}
.fb-consent{display:flex;gap:8px;align-items:flex-start;font-size:var(--t-sm);color:var(--fg-2);margin:6px 0;cursor:pointer;}
.fb-consent input{margin-top:3px;flex:none;}
.fb-statlist{font-size:var(--t-xs);color:var(--fg-2);background:var(--ink-1);border-radius:var(--r-ctl);padding:8px 12px;margin-bottom:var(--s3);}
.fb-statlist ul{margin:4px 0 0;padding-inline-start:18px;}
.fb-item>svg:first-child{color:#B57A10;}
.fb-ask{border:1px dashed rgba(217,154,38,.6);}
.fb-ask-in{display:flex;gap:12px;align-items:flex-start;}
.fb-ask-in p{margin:2px 0 var(--s2);font-size:var(--t-sm);color:var(--fg-2);}
.vl-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;}
.vl-chip{display:flex;flex-direction:column;align-items:center;gap:2px;padding:10px 4px;border-radius:var(--r-ctl);border:1.5px solid var(--ink-3);background:var(--ink-0);font:inherit;font-size:var(--t-sm);font-weight:700;color:var(--fg);cursor:pointer;}
.vl-chip span{font-size:24px;line-height:1.2;}
.vl-chip b{font-size:var(--t-sm);}
.vl-group .vl-grid{grid-template-columns:repeat(2,minmax(0,1fr));gap:6px;}
.vl-group .vl-chip{flex-direction:row;align-items:center;gap:8px;padding:8px 10px;text-align:start;}
.vl-group .vl-chip span{font-size:22px;flex:none;}
.vl-group .vl-chip b{display:block;}
.vl-group .vl-chip small{display:block;text-align:start;}
.vl-group .vl-chip>i{display:grid;gap:1px;font-style:normal;}
.vl-chip small{font-size:11px;font-weight:500;color:var(--fg-2);line-height:1.3;text-align:center;}
.vl-chip.on small{color:var(--acc);}
.vl-src{font-size:var(--t-xs);color:var(--fg-3);margin:0 0 var(--s2);}
.vl-group{margin-bottom:var(--s3);}
.vl-old{display:inline-flex;margin:4px;}
.vl-mean{margin:-4px 0 6px;font-size:var(--t-sm);color:var(--fg-2);}
.vl-chip.on{border-color:var(--acc);background:var(--acc-dim);color:var(--acc);}
.vl-chip:disabled{opacity:.4;cursor:default;}
.vl-card .vl-name{display:flex;align-items:center;gap:8px;margin:0 0 6px;font-size:19px;}
.vl-card .vl-name span{font-size:26px;}
.vl-card input{width:100%;}
.vl-card .mg-lab{margin-top:10px;display:block;}
.vl-row{display:grid;gap:4px;padding:8px 0;border-bottom:1px solid var(--ink-2);}
.vl-row:last-child{border-bottom:0;}
.vl-rn{font-weight:700;}
.vl-dots{display:flex;align-items:center;gap:6px;}
.vl-dots small{font-size:var(--t-xs);color:var(--fg-2);}
.vl-dot{width:30px;height:30px;border-radius:50%;border:2px solid var(--ink-3);background:var(--ink-0);cursor:pointer;}
.vl-dot.on{background:var(--acc);border-color:var(--acc);}
.vl-last{font-size:var(--t-xs);color:var(--fg-3);}
.vis-vals{display:flex;flex-wrap:wrap;gap:6px;width:100%;margin-top:8px;padding:0;border:0;background:none;cursor:pointer;}
.vis-vals span{padding:3px 10px;border-radius:var(--r-pill);background:rgba(255,255,255,.7);font-size:var(--t-xs);font-weight:700;color:var(--acc);}
.vl-ichip{border-style:solid;}
.gm-val{color:var(--acc);}
.mn-card input{width:100%;}
.mn-card .mg-lab{display:block;margin-top:10px;}
.mn-kinds{display:flex;flex-wrap:wrap;gap:6px;}
.mn-kinds span{padding:3px 10px;border-radius:var(--r-pill);background:var(--ink-1);font-size:var(--t-xs);color:var(--fg-2);}
.mn-kinds span.on{background:var(--acc-dim);color:var(--acc);font-weight:700;}
.vis-why{display:block;width:100%;margin-top:8px;padding:0;border:0;background:none;font:inherit;font-size:var(--t-sm);color:var(--fg);text-align:start;cursor:pointer;}
.vis-why small{color:var(--fg-2);}
.pz-standd{margin-top:var(--s3);border-top:1px dashed var(--ink-3);padding-top:var(--s2);}
.pz-standd summary{cursor:pointer;font-weight:700;color:var(--acc);}
.t3time{flex:none;padding:2px 8px;border-radius:var(--r-pill);background:#E6F1F3;color:#2E6570;font-weight:800;font-size:var(--t-sm);}
.t3flag{flex:none;font-size:15px;}
.t3row.imp input{font-weight:700;}
.t3more{font-size:20px;font-weight:800;line-height:1;}
.t3more.on{background:var(--acc-dim);color:var(--acc);}
.t3opts{display:flex;flex-wrap:wrap;gap:6px;margin:6px 0 4px;padding:8px;border-radius:var(--r-ctl);background:var(--ink-1);}
.t3o{display:inline-flex;align-items:center;gap:4px;padding:6px 10px;border-radius:var(--r-pill);border:1px solid var(--ink-3);background:var(--ink-0);font:inherit;font-size:var(--t-sm);color:var(--fg);cursor:pointer;}
.t3o svg{width:15px;height:15px;}
.t3o.on{border-color:var(--acc);background:var(--acc-dim);color:var(--acc);font-weight:700;}
.t3o.del{color:var(--fg-2);}
.t3otime input{border:0;background:none;padding:0;font:inherit;width:90px;min-height:0;}
.t3grp{display:flex;align-items:center;gap:6px;margin:12px 0 0;font-size:var(--t-xs);font-weight:800;color:var(--fg-2);}
.t3grp svg{width:14px;height:14px;}
.t3q2{margin:10px 0 0;padding:8px 12px;border-radius:var(--r-ctl);background:rgba(217,154,38,.1);color:#8A5A12;font-size:var(--t-sm);line-height:1.5;}
.t3q2.soft{background:var(--ink-1);color:var(--fg-2);}
.tm-tom{margin:var(--s3) 0;padding-top:var(--s2);border-top:1px dashed var(--ink-3);}
.tm-addrow{display:flex;gap:6px;align-items:center;margin-top:6px;}
.tm-addrow #tmTomT{flex:1;min-width:0;}
.tm-addrow #tmTomH{width:100px;flex:none;}
.tm-addrow .t3o{flex:none;}
.tm-tom .mg-lab{display:block;margin-top:10px;}
#settingsBox{scroll-margin-top:72px;}
.it-ok{display:grid;place-items:center;flex:none;width:26px;height:26px;border-radius:50%;background:var(--acc);}
.it-ok svg{width:15px;height:15px;color:#fff;}
/* the action buttons stay at the bottom of the window while choosing */
.it-bar{position:sticky;bottom:0;z-index:2;background:var(--ink-1);margin:var(--s3) calc(-1 * var(--s5)) calc(-1 * var(--s5));
  padding:12px var(--s5) calc(12px + env(safe-area-inset-bottom));border-top:1px solid var(--ink-2);border-radius:0 0 var(--r-card) var(--r-card);box-shadow:0 -6px 14px rgba(0,0,0,.06);}
.t3row.flash input{animation:t3flash 1.6s ease;}
@keyframes t3flash{0%,40%{background:rgba(217,154,38,.25);}100%{background:transparent;}}
.gm-harder{font-weight:700;color:#B23C70;margin:4px 0 8px;}
.gm-quit{margin-top:var(--s3);}
.trk-marks{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:var(--s3);}
.trk-mk{width:40px;height:40px;border-radius:10px;border:1.5px solid var(--ink-3);background:var(--ink-0);font-size:18px;cursor:pointer;display:grid;place-items:center;padding:0;color:var(--acc);}
.trk-mk svg{width:18px;height:18px;}
.trk-mk.on{border-color:var(--acc);background:var(--acc-dim);box-shadow:0 0 0 2px var(--acc);}
.trk-c .trk-m{font-size:18px;opacity:0;line-height:1;}
.trk-c.on .trk-m{opacity:1;}
.trk-emomark .trk-c.on{background:var(--acc-dim);border-color:var(--acc);}
.trk-grid.month .trk-c .trk-m{font-size:14px;}
.sg-faint{opacity:.13;font-size:22px;filter:grayscale(1);}
.c30-box{position:relative;}
.c30-box .sg-faint{position:absolute;inset:0;display:grid;place-items:center;font-size:30px;}
.updbar{position:fixed;left:12px;right:12px;bottom:84px;z-index:600;display:flex;align-items:center;gap:10px;padding:12px 14px;border-radius:var(--r-card);
  background:var(--fg);color:var(--ink-0);box-shadow:0 8px 30px rgba(0,0,0,.2);animation:rise .3s ease both;}
.updbar[hidden]{display:none;}
.updbar>svg{width:18px;height:18px;flex:none;color:var(--acc-dim);}
.updbar>span{flex:1;font-weight:600;font-size:var(--t-sm);}
.trk-types{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-bottom:var(--s3);}
.trk-type{display:grid;gap:2px;justify-items:start;padding:10px 12px;border-radius:var(--r-ctl);border:1.5px solid var(--ink-2);background:var(--ink-0);
  color:var(--fg);font:inherit;text-align:start;cursor:pointer;}
.trk-type svg{width:18px;height:18px;color:var(--acc);}
.trk-type small{font-size:var(--t-xs);color:var(--fg-3);}
.trk-type.on{border-color:var(--acc);background:var(--acc-dim);}
.trk-sec{margin-top:var(--s4);padding-top:var(--s4);border-top:1px solid var(--ink-2);}
.trk-types+.trk-sec{border-top:0;padding-top:0;margin-top:var(--s2);}
.trk-period{display:flex;align-items:center;gap:8px;flex-wrap:wrap;font-size:var(--t-sm);color:var(--fg-2);margin-top:var(--s2);}
.trk-grid{border-collapse:separate;border-spacing:3px;}
.trk-grid th{font-size:var(--t-xs);color:var(--fg-3);font-weight:600;padding:2px;}
.trk-grid thead th span{display:block;}
.trk-grid thead th b{display:block;color:var(--fg-2);}
.trk-grid thead th.today b{color:var(--acc);}
.trk-grid .mcol{position:sticky;inset-inline-start:0;z-index:1;background:var(--ink-1);text-align:start;min-width:96px;max-width:130px;padding:4px 6px;font-size:var(--t-sm);color:var(--fg);}
.trk-grid .mcol span{display:block;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;}
.trk-grid .mcol b{font-size:var(--t-xs);color:var(--acc);}
.trk-grid td{padding:0;}
.trk-c{display:grid;place-items:center;width:34px;height:34px;border-radius:9px;border:1.5px solid var(--ink-3);background:var(--ink-0);color:transparent;cursor:pointer;padding:0;position:relative;}
.trk-grid.month .trk-c{width:28px;height:28px;border-radius:7px;}
.trk-c svg{width:16px;height:16px;}
.trk-c.on{background:var(--acc);border-color:var(--acc);color:var(--on-acc,#fff);}
.trk-c.today:not(.on){border-color:var(--acc);}
.trk-c.fut{opacity:.35;}
.trk-c30{display:grid;grid-template-columns:repeat(6,1fr);gap:6px;}
.trk-c30 .trk-c{width:100%;height:46px;}
.trk-c30 .trk-c .c30-n{position:absolute;top:3px;inset-inline-start:6px;font-size:10px;color:var(--fg-3);}
.trk-c30 .trk-c.on .c30-n{color:var(--on-acc,#fff);}
.trk-count{margin-top:var(--s2);font-weight:700;color:var(--acc);}
.sheet-c30goal{display:flex;align-items:center;gap:8px;font-size:20px;margin:10px 0 0;}
.sheet-c30goal svg{width:22px;height:22px;color:var(--sc);}
.sheet-c30{display:grid;grid-template-columns:repeat(6,1fr);gap:8px;margin-top:12px;}
.c30-box{height:64px;border:1.5px solid var(--sl);border-radius:8px;display:flex;justify-content:space-between;align-items:flex-start;padding:4px 6px;}
.c30-box .c30-n{font-weight:800;color:var(--sc);}
.c30-box .c30-d{font-size:11px;color:#55635a;}
.sheet-grid.month th{font-size:9px;padding:3px 0;}
.sheet-grid.month th b{font-size:11px;}
.sheet-grid.month .sg-goal{width:16%;font-size:12px;}
.sheet-grid.month .sg-sum{width:5%;}
.sheet.portrait{min-width:420px;}
.sheet-daycols{display:grid;grid-template-columns:1.4fr 1fr;gap:20px;margin-top:12px;}
.sheet-daycols h4{margin:0 0 8px;color:var(--sc);}
.sheet-todo{list-style:none;margin:0;padding:0;display:grid;gap:4px;}
.sheet-todo li{display:flex;align-items:flex-end;gap:10px;min-height:46px;border-bottom:1.5px solid var(--sl2);font-size:14px;padding-bottom:4px;}
.todo-box{width:18px;height:18px;border:1.5px solid var(--sl);border-radius:4px;flex:none;}
.sheet-feels{font-size:24px;letter-spacing:8px;margin:0 0 10px;}
.trk-design{margin-top:var(--s3);border:1px solid var(--ink-2);border-radius:var(--r-ctl);padding:10px 12px;}
.trk-design>summary{cursor:pointer;font-weight:700;list-style:none;display:flex;align-items:center;gap:8px;}
.trk-design>summary::-webkit-details-marker{display:none;}
.trk-design[open]>summary{margin-bottom:var(--s3);}
.trk-swatches{display:flex;gap:10px;flex-wrap:wrap;margin-bottom:var(--s3);}
.trk-sw{width:34px;height:34px;border-radius:50%;border:3px solid transparent;box-shadow:0 0 0 1px var(--ink-3);cursor:pointer;padding:0;}
.trk-sw.on{border-color:var(--ink-0);box-shadow:0 0 0 2px var(--fg);}
.trk-sw.ink{background:linear-gradient(135deg,#222 50%,#fff 50%);}
.trk-looks{margin:0 0 var(--s3);}
.ps-row .trk-emo{width:30px;height:30px;border-radius:8px;border:1px dashed var(--ink-3);background:transparent;font-size:16px;cursor:pointer;padding:0;}
.ps-week{margin-top:0;}
.ps-rows{display:grid;gap:6px;margin-bottom:var(--s3);}
.ps-row{display:flex;align-items:center;gap:10px;padding:8px 12px;border-radius:var(--r-ctl);border:1px solid var(--ink-2);background:var(--ink-0);}
.ps-row>.numf{width:22px;height:22px;border-radius:50%;background:var(--acc-dim);color:var(--acc);display:grid;place-items:center;font-size:var(--t-xs);font-weight:700;flex:none;}
.ps-row-t{flex:1;font-weight:600;}
.ps-prevlab{margin-top:var(--s4);}
.sheet-wrap{overflow-x:auto;margin-bottom:var(--s3);border:1px solid var(--ink-2);border-radius:var(--r-ctl);background:#fff;}
.sheet{--sc:#3D7B5E;--sl:#9fb3a6;--sb:#f1f6f2;--sl2:#c9d6cd;min-width:640px;padding:18px 20px;background:#fff;color:#1d2a22;font-family:var(--f-ui);}
/* looks: fun - colour band, rounded boxes, an emoji per row; minimal - hairlines only */
.sheet[data-look=fun] .sheet-top{padding:10px 14px;border-radius:14px;background:var(--sb);}
.sheet[data-look=fun] .sheet-top h3::after{content:" ✨";}
.sheet[data-look=fun] .sheet-grid{border-collapse:separate;border-spacing:4px;}
.sheet[data-look=fun] .sheet-grid th,.sheet[data-look=fun] .sheet-grid td{border-radius:9px;border:2px solid var(--sl);}
.sheet[data-look=fun] .sheet-grid thead th{background:var(--sc);border-color:var(--sc);color:#fff;}
.sheet[data-look=fun] .sheet-grid thead th b{color:#fff;}
.sheet[data-look=fun] .c30-box{border-width:2px;border-radius:14px;background:var(--sb);}
.sheet[data-look=fun] .sheet-foot::before{content:"🌱 ";}
.sheet[data-look=mini] .sheet-grid th,.sheet[data-look=mini] .sheet-grid td{border:1px solid var(--sl2);}
.sheet[data-look=mini] .sheet-grid thead th{background:transparent;border-bottom:2px solid var(--sc);}
.sheet[data-look=mini] .c30-box{border:1px solid var(--sl2);}
.sheet[data-look=mini] .sheet-brand{font-size:14px;}
.sg-emo{margin-inline-end:6px;}
.sheet-top{display:flex;justify-content:space-between;align-items:flex-start;gap:12px;}
.sheet-top h3{font-size:22px;margin:0;color:#1d2a22;}
.sheet-top p{margin:2px 0 0;color:#55635a;font-size:13px;}
.sheet-brand{font:800 18px Inter,sans-serif;color:var(--sc);}
.sheet-vis{margin:8px 0 0;font-size:13px;color:#55635a;}
.sheet-grid{width:100%;border-collapse:collapse;margin-top:12px;table-layout:fixed;}
.sheet-grid th,.sheet-grid td{border:1.5px solid var(--sl);text-align:center;}
.sheet-grid th{padding:6px 2px;font-size:12px;color:var(--sc);background:var(--sb);}
.sheet-grid th span{display:block;font-weight:600;}
.sheet-grid th b{display:block;font-size:15px;color:#1d2a22;}
.sheet-grid .sg-goal{width:26%;text-align:start;padding:6px 8px;font-weight:700;font-size:14px;}
.sheet-grid .sg-sum{width:9%;}
.sheet-lines{margin-top:14px;display:grid;gap:14px;}
.sheet-lines p{margin:0;padding-bottom:22px;border-bottom:1.5px solid var(--sl2);font-size:13px;color:#55635a;}
.sheet-foot{margin-top:10px;text-align:center;font-size:12px;color:var(--sc);font-weight:700;}
.ps-cam{position:relative;cursor:pointer;}
.ps-photo{width:100%;max-height:320px;object-fit:contain;border-radius:var(--r-ctl);background:var(--ink-1);margin-bottom:var(--s3);}
.ps-mark td.fut{opacity:.4;}
.ps-past{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;}
.ps-pastc{display:grid;gap:2px;justify-items:center;padding:6px;border-radius:var(--r-ctl);background:var(--ink-1);font-size:var(--t-xs);}
.ps-pastc img{width:100%;height:70px;object-fit:cover;border-radius:6px;}
.ps-pastc b{color:var(--acc);}
.ps-reward{display:flex;gap:var(--s3);align-items:center;margin-bottom:var(--s4);padding:var(--s4);border-radius:var(--r-card);background:var(--acc-dim);animation:rise .4s ease both;}
.ps-reward .av-big{width:90px;flex:none;}
.ps-reward>div:last-child{flex:1;min-width:0;}
.ps-rmsg{font-weight:800;font-size:var(--t-body);margin:0 0 4px;}
.ps-rxp{color:var(--acc);font-weight:700;margin:0 0 8px;}
.ps-rlvl{font-size:var(--t-xs);color:var(--fg-2);margin-top:6px;}
#printRoot{display:none;}
@media print{
  @page{size:A4 landscape;margin:10mm;}
  @page portrait{size:A4 portrait;margin:12mm;}
  #printRoot .sheet.portrait{page:portrait;}
  body.printing-sheet>*:not(#printRoot){display:none !important;}
  body.printing-sheet{background:#fff !important;padding:0 !important;margin:0 !important;}
  body.printing-sheet #printRoot{display:block;}
  #printRoot .sheet{min-width:0;width:100%;padding:0;}
  #printRoot .sheet-grid th,#printRoot .sheet-grid td{-webkit-print-color-adjust:exact;print-color-adjust:exact;}
}
.share-prev{display:flex;align-items:center;gap:10px;margin:var(--s2) 0 var(--s3);padding:10px;border-radius:var(--r-ctl);background:var(--ink-1);font-weight:600;}
.share-prev img{width:96px;height:54px;object-fit:cover;border-radius:8px;flex:none;}
.share-prev svg{width:20px;height:20px;color:var(--acc);flex:none;}
.share-prev span{min-width:0;overflow:hidden;text-overflow:ellipsis;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;}
.share-today{margin-top:var(--s3);}
.share-modal{max-height:85vh;overflow-y:auto;}
.wk-sum:empty{display:none;}
.wk-sum{margin:var(--s3) 0;padding:var(--s3) var(--s4);border-radius:var(--r-card);background:var(--acc-dim);}
.wk-sum h3{display:flex;align-items:center;gap:8px;font-size:var(--t-body);margin-bottom:var(--s2);}
.wk-sum h3 svg{width:17px;height:17px;color:var(--acc);}
.wk-sum ul{list-style:none;margin:0;padding:0;display:grid;gap:6px;font-size:var(--t-sm);color:var(--fg);}
.wk-sum li{display:flex;gap:8px;align-items:flex-start;line-height:1.45;}
.ws-e{flex:none;width:20px;text-align:center;}
.t3help{font-size:var(--t-sm);color:var(--fg-2);line-height:1.5;margin:0 0 var(--s3);}
.t3row.blank .t3chk{opacity:.45;cursor:default;}
.t3fromgoals{margin-top:var(--s3);}
.t3seg{display:grid;grid-template-columns:1fr 1fr;gap:4px;padding:4px;margin:var(--s3) 0 var(--s4);border-radius:var(--r-pill);background:var(--ink-2);}
.t3seg button{display:flex;align-items:center;justify-content:center;gap:6px;padding:10px 8px;border:0;border-radius:var(--r-pill);
  background:transparent;color:var(--fg-2);font:inherit;font-weight:700;cursor:pointer;}
.t3seg button svg{width:16px;height:16px;}
.t3seg button b{min-width:20px;padding:0 6px;border-radius:10px;background:var(--acc);color:var(--on-acc,#fff);font-size:var(--t-xs);line-height:20px;}
.t3seg button.on{background:var(--ink-0);color:var(--fg);box-shadow:0 1px 4px rgba(0,0,0,.08);}
.t3pane{display:none;}
.t3panes[data-tab=today] .t3pane.today,.t3panes[data-tab=pick] .t3pane.pick{display:block;}
.t3pane-h{display:none;}
.t3empty{text-align:center;padding:var(--s4) 0;color:var(--fg-2);}
.t3empty p{margin-bottom:var(--s3);}
@media(min-width:760px){
  .t3panes{display:grid;grid-template-columns:1fr 1fr;gap:var(--s5);align-items:start;}
  .t3pane{display:block !important;}
  .t3pane.pick{padding-inline-start:var(--s5);border-inline-start:1px solid var(--ink-2);}
  .t3pane-h{display:flex;align-items:center;gap:8px;font-size:var(--t-body);margin-bottom:var(--s3);}
  .t3pane-h svg{width:18px;height:18px;color:var(--acc);}
}
.t3list{display:grid;gap:8px;}
.t3opt{display:flex;align-items:center;gap:12px;width:100%;padding:12px 14px;border-radius:var(--r-ctl);border:1px solid var(--ink-2);
  background:var(--ink-0);color:var(--fg);font:inherit;text-align:start;cursor:pointer;}
.t3opt-i{display:grid;place-items:center;width:32px;height:32px;border-radius:50%;background:var(--acc-dim);color:var(--acc);flex:none;}
.t3opt-i svg{width:16px;height:16px;}
.t3opt-t{flex:1;min-width:0;font-weight:600;}
.t3opt-a{display:grid;place-items:center;width:28px;height:28px;border-radius:50%;border:1.5px solid var(--ink-3);color:var(--fg-3);flex:none;}
.t3opt-a svg{width:15px;height:15px;}
.t3opt.idea{background:transparent;border-style:dashed;}
.t3opt.idea .t3opt-t{font-weight:500;color:var(--fg-2);}
.t3opt.idea .t3opt-i{background:transparent;color:var(--fg-3);}
.t3opt.on{border-color:var(--acc);background:var(--acc-dim);}
.t3opt.on .t3opt-a{background:var(--acc);border-color:var(--acc);color:var(--on-acc,#fff);}
.t3opt:disabled{cursor:default;}
.t3lab2{margin-top:var(--s4);}
.t3moreideas{margin-top:6px;}
#todayBox .t3own{margin-top:var(--s3);}
.t3srch{margin-top:var(--s2);}
.srch-modal #srchQ{width:100%;margin:var(--s2) 0 var(--s3);}
.srch-ways{display:grid;grid-template-columns:1fr 1fr;gap:var(--s2);}
.srch-way{display:flex;align-items:center;gap:8px;padding:12px;border-radius:var(--r-ctl);border:1px solid var(--ink-3);background:var(--ink-0);
  color:var(--fg);font:inherit;font-weight:700;cursor:pointer;text-align:start;}
.srch-way svg{width:18px;height:18px;color:var(--acc);flex:none;}
.srch-save{margin-top:var(--s4);}
.srch-modal .hint{word-break:break-all;}
a.t3act{display:inline-grid;place-items:center;color:var(--acc);}
.rg-cats{display:flex;gap:6px;overflow-x:auto;margin:0 -4px var(--s3);padding:2px 4px 6px;scrollbar-width:none;}
.rg-cats::-webkit-scrollbar{display:none;}
.rg-cat{flex:none;display:inline-flex;align-items:center;gap:5px;padding:7px 12px;border-radius:var(--r-pill);border:1px solid var(--ink-3);
  background:transparent;color:var(--fg-2);font:inherit;font-size:var(--t-sm);cursor:pointer;white-space:nowrap;}
.rg-cat svg{width:15px;height:15px;}
.rg-cat.on{background:var(--acc);border-color:var(--acc);color:var(--on-acc,#fff);font-weight:700;}
.rg-why{font-size:var(--t-xs);color:var(--fg-3);margin:-4px 0 var(--s3);}
.t3goals .t3gpick.on{border-style:solid;border-color:var(--acc);background:var(--acc);color:var(--on-acc,#fff);font-weight:700;}
.t3goals .t3gpick.on svg{color:inherit;}
.t3goals .t3gpick:disabled{opacity:1;cursor:default;}
#todayBox .mg-picks{margin-bottom:var(--s3);}
.t3own{margin-top:var(--s2);}
.t3pick{margin-top:var(--s4);border-top:1px solid var(--ink-2);padding-top:var(--s3);}
.t3pick>summary{display:flex;align-items:center;gap:6px;cursor:pointer;font-weight:700;color:var(--acc);list-style:none;}
.t3pick>summary::-webkit-details-marker{display:none;}
.t3pick>summary svg{width:16px;height:16px;}
.t3pick[open]>summary{margin-bottom:var(--s3);}
.vis-chk{margin:-4px 0 var(--s3);padding:var(--s3) var(--s4);border-radius:var(--r-card);border:1px dashed var(--acc);font-size:var(--t-sm);}
.vis-chk p{margin-bottom:var(--s2);color:var(--fg);}
.cir-sug{margin-top:var(--s3);}
#cirBox .t3idea.on,#eveBox .t3idea.on{border-style:solid;border-color:var(--acc);background:var(--acc-dim);color:var(--acc);font-weight:700;}
#eveBox .mg-picks{margin-top:var(--s2);}
.bk-last{font-size:var(--t-xs);color:var(--fg-3);margin-top:var(--s2);}
.cir-item{padding:var(--s3);border-radius:var(--r-ctl);border:1px solid var(--ink-2);background:var(--ink-0);margin-top:var(--s3);}
.cir-item.ask{border-style:dashed;border-color:var(--ink-3);background:var(--ink-0);}
.cir-top{display:flex;align-items:flex-start;gap:var(--s2);}
.cir-top .cir-t{flex:1;}
.cir-t{font-weight:700;color:var(--fg);margin-bottom:var(--s2);}
.cir-opts{display:grid;gap:var(--s2);}
.cir-ring{margin-top:var(--s5);padding:var(--s3);border-radius:var(--r-card);}
.cir-ring h3{display:flex;align-items:center;gap:var(--s2);font-size:var(--t-body);}
.cir-ring h3 svg{width:18px;height:18px;color:var(--acc);}
.cir-ring.in{background:var(--acc-dim);}
.cir-ring.out{border:2px dashed var(--ink-2);}
.cir-ring.out .cir-item{background:transparent;}
.cir-step{display:flex;gap:6px;align-items:flex-start;color:var(--fg);margin-bottom:var(--s2);}
.cir-step svg{width:15px;height:15px;color:var(--acc);flex:none;margin-top:3px;}
.cir-in-day{display:inline-flex;align-items:center;gap:4px;font-size:var(--t-xs);font-weight:700;color:var(--acc);}
.cir-in-day svg{width:14px;height:14px;}
.cir-note{font-size:var(--t-sm);color:var(--fg-2);margin-bottom:var(--s2);}
.wk-feel{font-size:var(--t-sm);color:var(--fg-2);}
.wk3read{display:grid;gap:var(--s2);margin-top:var(--s3);font-size:var(--t-sm);color:var(--fg-2);}
.wk3read .btn{justify-self:start;}
.wk3idea{display:flex;gap:var(--s2);align-items:flex-start;color:var(--fg);}
.wk3idea svg{width:16px;height:16px;color:var(--acc);flex:none;margin-top:2px;}
.eve .boxh svg{color:var(--acc);}
.eve-feels{display:grid;grid-template-columns:repeat(4,1fr);gap:var(--s2);margin-bottom:var(--s3);}
.eve-feels .opt{min-height:64px;padding:var(--s2);font-size:var(--t-xs);}
.eve-e{font-size:20px;line-height:1;}
.eve-saved{font-weight:600;color:var(--fg);display:flex;flex-wrap:wrap;align-items:center;gap:6px;}
.eve-saved q{font-weight:400;color:var(--fg-2);}
.eve-week{display:flex;align-items:center;flex-wrap:wrap;gap:var(--s2);margin-top:var(--s3);padding:var(--s3);
  border-radius:var(--r-card);background:var(--acc-dim);font-size:var(--t-sm);color:var(--fg);}
.eve-week svg{width:18px;height:18px;color:var(--acc);flex:none;}
.eve-week span{flex:1;min-width:150px;}
.wk3refl{margin-top:var(--s5);padding-top:var(--s4);border-top:1px solid var(--ink-2);}
.wk3refl h4{display:flex;align-items:center;gap:var(--s2);margin-bottom:var(--s3);}
.wk3refl h4 svg{width:18px;height:18px;color:var(--acc);}
.wk3refl textarea{width:100%;resize:vertical;font:inherit;}
.wr-past{margin-top:var(--s4);font-size:var(--t-sm);}
.wr-past summary{cursor:pointer;color:var(--acc);font-weight:600;}
.wr-item{padding:var(--s3) 0;border-bottom:1px solid var(--ink-2);}
.wr-item p{color:var(--fg-2);margin-top:4px;}
.wr-item p span{color:var(--fg-3);}
.mg-goal{padding-bottom:var(--s4);margin-bottom:var(--s4);border-bottom:1px solid var(--ink-2);}
.mg-goal .mg-tools{margin-top:var(--s2);}
.mg-back{margin-top:var(--s2);}
.gndask{border:1px solid var(--acc);}
#oGender.nudge{animation:nudge .45s ease;}
@keyframes nudge{20%,60%{transform:translateX(-6px)}40%,80%{transform:translateX(6px)}}
.confetti{position:fixed;inset:0;pointer-events:none;z-index:500;overflow:hidden;}
.confetti i{position:absolute;top:-12px;width:9px;height:14px;border-radius:2px;opacity:.95;
  animation:fall 1.6s cubic-bezier(.2,.6,.4,1) forwards;}
@keyframes fall{to{transform:translate(var(--dx),105vh) rotate(var(--r));opacity:.9}}
.wk3share{justify-self:start;margin-top:var(--s3);}
.t3ideas{margin-top:var(--s4);display:flex;flex-wrap:wrap;gap:var(--s2);align-items:center;}
.t3ideas .mg-lab{flex:0 0 100%;}
.t3idea{display:inline-flex;align-items:center;gap:6px;padding:7px 12px;border-radius:var(--r-pill);
  border:1px dashed var(--ink-3);background:transparent;color:var(--fg-2);font:inherit;font-size:var(--t-sm);cursor:pointer;}
.t3idea svg{width:14px;height:14px;color:var(--acc);}
.t3idea.goal{border-style:solid;border-color:var(--acc);color:var(--acc);font-weight:600;}
.t3quiz{flex:0 0 100%;justify-content:flex-start;}
.rg-list{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:var(--s2);margin:var(--s2) 0 var(--s4);}
.rg{display:flex;align-items:center;gap:var(--s2);text-align:start;padding:var(--s3);border-radius:var(--r-ctl);
  border:1px solid var(--ink-3);background:var(--ink-0);cursor:pointer;font:inherit;color:var(--fg);}
.rg svg{width:20px;height:20px;color:var(--acc);flex:none;}
.rg b{display:block;font-size:var(--t-sm);}
.rg small{display:block;font-size:var(--t-xs);color:var(--fg-3);}
.mg-lab2{margin-top:var(--s2);margin-bottom:var(--s2);}
.more-list{display:grid;gap:var(--s2);}
.more-item{display:flex;align-items:center;gap:var(--s3);padding:var(--s4);border-radius:var(--r-card);border:0;
  background:var(--ink-1);cursor:pointer;font:inherit;color:var(--fg);text-align:start;}
.more-item>svg:first-child{width:24px;height:24px;color:var(--acc);flex:none;}
.more-item span{flex:1;}
.more-item b{display:block;font-size:var(--t-h3);}
.more-item small{display:block;color:var(--fg-3);font-size:var(--t-sm);margin-top:2px;}
.more-item>svg:last-child{width:18px;height:18px;color:var(--fg-3);}
[dir=rtl] .more-item>svg:last-child{transform:scaleX(-1);}
.ge-merge{margin-top:var(--s4);padding-top:var(--s3);border-top:1px solid var(--ink-2);}
.ge-merge label{display:block;font-size:var(--t-sm);font-weight:600;color:var(--fg-2);margin-bottom:var(--s2);}
.ge-merge select{flex:1;min-width:0;}
.ge-del{margin-top:var(--s3);color:var(--fg-3);}
.mg-sim{display:grid;gap:var(--s2);padding:var(--s3);margin-bottom:var(--s4);border-radius:var(--r-card);
  background:var(--acc-dim);font-size:var(--t-sm);color:var(--fg);}
.mg-sim>svg{width:18px;height:18px;color:var(--acc);}
.res{margin-top:var(--s3);font-size:var(--t-sm);}
.res summary{display:flex;align-items:center;gap:var(--s2);cursor:pointer;color:var(--acc);font-weight:600;list-style:none;}
.res summary::-webkit-details-marker{display:none;}
.res summary svg{width:16px;height:16px;}
.res-list{display:grid;gap:var(--s2);margin:var(--s3) 0;}
.res-item{display:flex;align-items:center;gap:var(--s2);}
.res-open{flex:1;min-width:0;display:flex;align-items:center;gap:var(--s3);padding:var(--s2);border-radius:var(--r-ctl);
  border:1px solid var(--ink-2);background:var(--ink-0);cursor:pointer;font:inherit;color:var(--fg);text-align:start;}
.res-open img{width:96px;height:54px;object-fit:cover;border-radius:6px;flex:none;}
.res-open svg{width:20px;height:20px;color:var(--acc);flex:none;margin:0 var(--s2);}
.res-open span{overflow:hidden;text-overflow:ellipsis;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;}
.res-add{display:grid;gap:var(--s2);margin-top:var(--s3);}
.res-yt{margin-top:var(--s2);}
.vid-modal{max-width:720px;}
.vid-wrap{position:relative;padding-top:56.25%;border-radius:var(--r-ctl);overflow:hidden;background:#000;margin-bottom:var(--s3);}
.vid-wrap iframe{position:absolute;inset:0;width:100%;height:100%;border:0;}
.mg-ask label{display:block;font-size:var(--t-sm);font-weight:700;color:var(--acc);margin-bottom:var(--s2);}
.mg-picks{display:flex;flex-wrap:wrap;gap:var(--s2);margin-top:var(--s3);}
.t3g{align-items:flex-start;}
.t3g.ask{display:block;padding:var(--s3);margin-top:var(--s2);border-radius:var(--r-ctl);background:var(--ink-0);border:1px dashed var(--ink-3);}
.t3g-name{display:flex;align-items:center;gap:6px;margin-bottom:var(--s2);color:var(--fg);}
.t3g-name svg,.t3g-goal svg{width:15px;height:15px;color:var(--acc);flex:none;}
.t3g-body{flex:1;min-width:0;padding:4px 0;}
.t3g-goal{display:flex;align-items:center;gap:6px;font-size:var(--t-xs);font-weight:700;color:var(--acc);}
.t3g-step{font-size:var(--t-body);color:var(--fg);margin-top:2px;}
.t3row.done .t3g-step{text-decoration:line-through;color:var(--fg-3);}
.t3g-run{font-size:var(--t-xs);color:var(--acc);font-weight:700;margin-top:2px;}
.t3act{width:34px;height:34px;flex:none;border-radius:50%;border:1px solid var(--ink-3);background:transparent;
  display:grid;place-items:center;cursor:pointer;color:var(--fg-2);}
.t3act svg{width:16px;height:16px;}
.t3act:disabled{opacity:.4;}
.t3more{margin-top:var(--s4);}
.t3nogoal{margin-top:var(--s2);}
.rg-box .mg-lab{margin-bottom:var(--s2);}
.lookrow{display:flex;align-items:center;gap:var(--s2);}

.mg-title{font-family:var(--f-display);font-weight:700;font-size:var(--t-h2);line-height:1.2;color:var(--fg);
  margin-bottom:var(--s3);display:flex;flex-wrap:wrap;align-items:baseline;gap:var(--s2);}
.mg-freq{font-family:var(--f-ui);font-size:var(--t-xs);font-weight:600;color:var(--fg-3);
  background:var(--ink-2);padding:2px 10px;border-radius:var(--r-pill);}
.ch-name input{font-size:var(--t-h3);font-weight:700;}
.mg-lab{font-size:10px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--acc);}
.mg-done{display:flex;align-items:center;gap:var(--s2);margin-top:var(--s4);font-weight:600;color:var(--acc);}
.mg-done svg{width:22px;height:22px;}
.mg-tools{margin-top:var(--s4);}
.next-tx{font-family:var(--f-display);font-size:clamp(19px,3.4vw,26px);line-height:1.2;margin-top:var(--s1);}
.next-sub{font-size:var(--t-xs);color:var(--fg-3);margin-top:var(--s2);}
.next-btns{display:flex;gap:var(--s2);flex-wrap:wrap;margin-top:var(--s4);}
.next-btns .btn{flex:1;min-width:150px;}

.dash-box{background:var(--ink-1);border-radius:var(--r-card);padding:var(--s4);margin-bottom:var(--s3);}
.boxh{display:flex;align-items:center;gap:var(--s2);font-family:var(--f-ui);font-weight:700;
  font-size:var(--t-h3);letter-spacing:0;margin-bottom:var(--s3);}
.boxh svg{color:var(--acc);}
.boxh-row{display:flex;align-items:center;justify-content:space-between;gap:var(--s3);}
.boxh-row .boxh{margin-bottom:var(--s3);}
.boxh-n{white-space:nowrap;font-size:var(--t-xs);color:var(--fg-3);font-variant-numeric:tabular-nums;}
.dash-box .profile{gap:var(--s3);}
.dash-box .pro-blk{background:var(--ink-2);}
.fchips{display:flex;flex-wrap:wrap;gap:var(--s1);margin:var(--s3) 0;}
.fchip{display:inline-flex;align-items:center;gap:6px;background:var(--ink-2);border-radius:var(--r-pill);
  padding:5px 11px;font-size:var(--t-xs);color:var(--fg-2);}
.fchip svg{width:13px;height:13px;color:var(--fg-3);}
.mini-ladder{display:grid;gap:var(--s2);}
.mini-ladder div{display:flex;gap:var(--s3);align-items:baseline;font-size:var(--t-sm);}
.mini-ladder span{color:var(--fg-3);font-size:var(--t-xs);min-width:70px;flex:none;}
.mini-ladder b{color:var(--fg);font-weight:600;}

/* ============ NEW: GOAL CHAIN ============ */
.chain{margin-bottom:var(--s4);}
.ch-head{display:flex;align-items:center;justify-content:space-between;gap:var(--s3);margin-bottom:var(--s2);min-height:34px;}
.ch-count{font-size:var(--t-xs);color:var(--fg-3);font-weight:700;}
.bar.ch-bar{height:4px;margin-bottom:var(--s4);}
.ch-q{font-family:var(--f-display);font-size:clamp(20px,4vw,26px);line-height:1.2;margin-bottom:var(--s1);}
.ch-areas{grid-template-columns:repeat(3,1fr);}
.ch-freq,.ch-obst{grid-template-columns:repeat(auto-fit,minmax(130px,1fr));}
.ch-other.hidden{display:none;}
.ch-other{margin-top:var(--s3);}
.ch-ladder{margin-top:var(--s3);}
.ch-nav{margin-top:var(--s4);}
.ch-nav .btn{flex:1;}
.ch-plan{display:flex;align-items:center;gap:var(--s2);flex-wrap:wrap;margin-top:var(--s4);
  padding-top:var(--s3);border-top:1px solid var(--ink-2);font-size:var(--t-sm);color:var(--fg-2);}
.ch-free{margin:var(--s3) 0 var(--s4);}
.ch-free summary{list-style:none;cursor:pointer;display:flex;align-items:center;gap:var(--s2);
  font-size:var(--t-sm);color:var(--fg-2);padding:var(--s2) 0;}
.ch-free summary::-webkit-details-marker{display:none;}
.ch-free summary svg{transition:transform .18s;transform:rotate(90deg);color:var(--fg-3);}
.ch-free[open] summary svg{transform:rotate(-90deg);}
#newGoalBtn{margin-bottom:var(--s3);}
.pf-grid{display:grid;grid-template-columns:1fr 1fr;gap:var(--s3);}
@media(max-width:520px){.pf-grid{grid-template-columns:1fr;}}
.gstate{display:inline-flex;align-items:center;gap:6px;font-size:var(--t-xs);font-weight:700;
  color:var(--fg-3);margin-bottom:var(--s3);}
.gstate svg{width:13px;height:13px;}
.gstate.on{color:var(--acc);}
.goal.unstarted{border:1px dashed var(--ink-3);}
.gstart-n{margin:0 0 var(--s3);}

/* the micro-tip: a short line that slides up, not a modal, not a lecture */
.tipcard{position:fixed;inset-inline:var(--s4);inset-block-end:calc(var(--s5) + 52px);z-index:390;
  margin-inline:auto;max-width:480px;background:var(--ink-1);border:1px solid var(--acc);
  border-radius:var(--r-card);padding:var(--s3) var(--s4);display:flex;flex-direction:column;gap:3px;
  box-shadow:0 8px 30px rgba(0,0,0,.25);opacity:0;transform:translateY(14px);pointer-events:none;
  transition:opacity .25s,transform .25s;}
.tipcard.on{opacity:1;transform:none;}
.tip-lab{display:inline-flex;align-items:center;gap:6px;font-size:10px;font-weight:700;letter-spacing:.1em;
  text-transform:uppercase;color:var(--acc);}
.tip-lab svg{width:13px;height:13px;}
.tip-tx{font-size:var(--t-sm);color:var(--fg);}

/* ============ NEW: GOAL LADDER ============ */
.ladder{display:grid;gap:0;margin-bottom:var(--s4);border-inline-start:2px solid var(--ink-3);
  padding-inline-start:var(--s4);}
.rung{position:relative;padding:var(--s2) 0;display:flex;align-items:center;gap:var(--s3);flex-wrap:wrap;}
.rung::before{content:"";position:absolute;inset-inline-start:calc(var(--s4) * -1 - 6px);top:50%;
  width:10px;height:10px;border-radius:50%;background:var(--ink-3);transform:translateY(-50%);}
.rung.now::before{background:var(--acc);}
.rung-k{font-size:10px;letter-spacing:.08em;text-transform:uppercase;font-weight:700;
  color:var(--fg-3);min-width:64px;flex:none;}
.rung-v{font-size:var(--t-sm);}
.rung-v.strong{font-weight:700;}
.rung-in{flex:1;min-width:140px;min-height:38px;font-size:var(--t-sm);background:var(--ink-2);}
.acts-h{font-size:10px;letter-spacing:.08em;text-transform:uppercase;font-weight:700;
  color:var(--fg-3);margin-bottom:var(--s1);}
.empty-state{text-align:center;padding:var(--s7) var(--s4);background:var(--ink-1);border-radius:var(--r-card);}
.empty-state svg{width:34px;height:34px;color:var(--ink-4);margin-bottom:var(--s3);}
.empty-state p{color:var(--fg-3);font-size:var(--t-sm);max-width:34ch;margin-inline:auto;}

/* ============ NEW: LESSONS ============ */
.lsgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:var(--s3);
  align-items:start;}
.lsn{background:var(--ink-1);border:1px solid var(--ink-2);border-radius:var(--r-card);overflow:hidden;
  transition:border-color .16s;}
.lsn:hover{border-color:var(--ink-4);}
.lsn[open]{border-color:var(--acc);}
.lsn summary{list-style:none;cursor:pointer;display:flex;align-items:center;gap:var(--s3);
  padding:var(--s4);font-weight:700;font-size:var(--t-sm);}
.lsn summary::-webkit-details-marker{display:none;}
.lsn-i{display:grid;place-items:center;width:32px;height:32px;border-radius:9px;flex:none;
  background:var(--acc-dim);color:var(--acc);}
.lsn-i svg{width:17px;height:17px;}
.lsn-t{flex:1;min-width:0;}
.lsn-m{font-size:var(--t-xs);color:var(--fg-3);font-weight:600;flex:none;}
.lsn-c{color:var(--fg-3);transition:transform .18s;flex:none;transform:rotate(90deg);}
.lsn[open] .lsn-c{transform:rotate(-90deg);color:var(--acc);}
.lsn.read .lsn-i{background:var(--acc);color:var(--on-acc);}
.lsn-b{padding:0 var(--s4) var(--s4);}
.lsn-b>p{font-size:var(--t-sm);color:var(--fg-2);line-height:1.6;}
.lsn-ex,.lsn-do{margin-top:var(--s3);padding:var(--s3);border-radius:var(--r-ctl);background:var(--ink-2);}
.lsn-do{background:var(--acc-dim);}
.lsn-ex .lab,.lsn-do .lab{display:flex;align-items:center;gap:6px;font-size:10px;font-weight:700;
  letter-spacing:.08em;text-transform:uppercase;color:var(--fg-2);margin-bottom:var(--s1);}
.lsn-do .lab{color:var(--acc);}
.lsn-do .lab svg{width:13px;height:13px;}
.lsn-ex p,.lsn-do p{font-size:var(--t-sm);color:var(--fg-2);line-height:1.5;}
.lsn-do p{color:var(--fg);}
.lsn-b .btn{margin-top:var(--s3);}

/* ============ NEW: ACHIEVEMENTS ============ */
.achgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:var(--s2);}
.ach{display:flex;gap:var(--s3);align-items:center;background:var(--ink-2);border-radius:var(--r-ctl);
  padding:var(--s3);opacity:.78;}
.ach.on{opacity:1;background:var(--acc-dim);}
.ach-i{display:grid;place-items:center;width:34px;height:34px;border-radius:10px;flex:none;
  background:var(--ink-3);color:var(--fg-3);}
.ach.on .ach-i{background:var(--acc);color:var(--on-acc);}
.ach-i svg{width:17px;height:17px;}
.ach-t{font-size:var(--t-sm);font-weight:700;}
.ach-d{font-size:var(--t-xs);color:var(--fg-2);margin-top:1px;}

/* ============ RESPONSIVE ============ */
/* ============ MINI-APPS ============ */
.page.wide{max-width:1180px;margin-inline:auto;}
.mini-view{display:none;}
.mini-view.on{display:block;animation:rise .22s ease both;}
.mini-top{display:flex;align-items:center;gap:var(--s4);margin-bottom:var(--s5);}
.mini-top h2{font-size:var(--t-h1);}

.mini-hub{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:var(--s3);margin-bottom:var(--s6);}
.mini-card{display:grid;gap:var(--s2);text-align:start;background:var(--ink-1);border:1px solid transparent;
  border-radius:var(--r-card);padding:var(--s5);cursor:pointer;font-family:var(--f-ui);color:var(--fg);
  transition:border-color .14s,transform .1s;}
.mini-card:hover{border-color:var(--acc);}
.mini-card:active{transform:scale(.99);}
.mini-card .mc-ic{display:grid;place-items:center;width:48px;height:48px;border-radius:var(--r-ctl);
  background:var(--acc-dim);color:var(--acc);margin-bottom:var(--s2);}
.mini-card .mc-ic svg{width:24px;height:24px;}
.mini-card .mc-n{font-family:var(--f-display);font-size:var(--t-h2);}
.mini-card .mc-d{font-size:var(--t-sm);color:var(--fg-2);}
.mini-card .mc-s{font-size:var(--t-xs);color:var(--acc);font-weight:700;}
.mini-card .mc-go{display:flex;align-items:center;gap:var(--s2);font-size:var(--t-sm);font-weight:700;
  color:var(--fg-3);margin-top:var(--s2);}
.mini-card:hover .mc-go{color:var(--acc);}

.big-btn{display:flex;align-items:center;justify-content:center;gap:var(--s2);width:100%;min-height:56px;
  border:0;border-radius:var(--r-pill);background:var(--acc);color:var(--on-acc);
  font-family:var(--f-ui);font-weight:700;font-size:var(--t-h3);cursor:pointer;margin:var(--s4) 0;
  transition:background .14s,transform .08s;}
.big-btn:hover{background:var(--acc-hi);}
.big-btn:active{transform:scale(.985);}
.big-btn svg{width:20px;height:20px;}
.row-btns{display:flex;gap:var(--s2);flex-wrap:wrap;}
.sub-h{font-size:var(--t-h2);margin:var(--s6) 0 var(--s2);}
.mini-h{display:flex;align-items:center;gap:var(--s2);font-family:var(--f-ui);font-weight:700;
  font-size:var(--t-sm);letter-spacing:.06em;text-transform:uppercase;color:var(--fg-3);
  margin:var(--s5) 0 var(--s3);}
.mini-h svg{width:15px;height:15px;color:var(--acc);}
.hint{display:flex;gap:var(--s2);align-items:flex-start;font-size:var(--t-sm);color:var(--fg-2);
  background:var(--ink-1);border-radius:var(--r-card);padding:var(--s3) var(--s4);margin:var(--s4) 0;}
.hint[hidden]{display:none;}   /* .hint is flex, which would otherwise beat the hidden attribute */
.hint svg{color:var(--acc);flex:none;margin-top:2px;}
.hint.safe{background:transparent;padding-inline:0;}

.stat-row{display:grid;grid-template-columns:repeat(auto-fit,minmax(96px,1fr));gap:var(--s2);margin-bottom:var(--s3);}
.stat-box{background:var(--ink-1);border-radius:var(--r-card);padding:var(--s4);text-align:center;}
.stat-box .v{font-family:var(--f-display);font-size:30px;line-height:1;}
.stat-box .k{font-size:var(--t-xs);color:var(--fg-3);margin-top:var(--s1);}

.sp-screen,.sn-screen,.fr-screen{display:none;}
.sp-screen.on,.sn-screen.on,.fr-screen.on{display:block;animation:rise .2s ease both;}

.pick-grid{display:grid;gap:var(--s2);}
.pick-card{display:flex;align-items:center;gap:var(--s3);background:var(--ink-1);border:1px solid transparent;
  border-radius:var(--r-card);padding:var(--s4) var(--s5);cursor:pointer;font-family:var(--f-ui);
  color:var(--fg);text-align:start;min-height:64px;transition:border-color .14s;}
.pick-card:hover{border-color:var(--acc);}
.pick-card .pk-n{font-size:var(--t-h3);font-weight:700;}
.pick-card .pk-m{font-size:var(--t-xs);color:var(--fg-3);}
.pick-card svg{margin-inline-start:auto;color:var(--fg-3);}
.pick-card:hover svg{color:var(--acc);}

.dots{display:flex;gap:6px;justify-content:center;margin-bottom:var(--s4);}
.dots .dot{width:8px;height:8px;border-radius:50%;background:var(--ink-3);transition:background .2s,transform .2s;}
.dots .dot.done{background:var(--acc);}
.dots .dot.now{background:var(--acc);transform:scale(1.5);}

.ex-card{background:var(--ink-1);border-radius:var(--r-card);padding:var(--s6) var(--s5);text-align:center;
  transition:opacity .2s;}
.ex-card.resting{opacity:.35;pointer-events:none;}
.ex-card .ex-of{font-size:var(--t-xs);letter-spacing:.08em;text-transform:uppercase;color:var(--fg-3);font-weight:700;}
.ex-card .ex-n{font-family:var(--f-display);font-size:clamp(26px,5vw,38px);margin:var(--s2) 0;}
.ex-card .ex-r{font-size:var(--t-h2);color:var(--acc);font-weight:700;font-variant-numeric:tabular-nums;}
.ex-card .ex-c{font-size:var(--t-sm);color:var(--fg-2);margin-top:var(--s3);max-width:38ch;margin-inline:auto;}

.rest{display:none;background:var(--ink-1);border-radius:var(--r-card);padding:var(--s5);text-align:center;margin-top:var(--s3);}
.rest.on{display:block;animation:rise .2s ease both;}
.rest .rest-l{font-size:var(--t-xs);letter-spacing:.08em;text-transform:uppercase;color:var(--fg-3);font-weight:700;}
.rest .rest-n{font-family:var(--f-display);font-size:54px;line-height:1;color:var(--acc);font-variant-numeric:tabular-nums;}
.rest .rest-x{font-size:var(--t-sm);color:var(--fg-2);margin:var(--s2) 0 var(--s3);}

.done-card{background:var(--ink-1);border-radius:var(--r-card);padding:var(--s7) var(--s5);text-align:center;}
.done-card .big-check{width:44px;height:44px;color:var(--acc);margin-bottom:var(--s3);}
.done-card h3{font-size:var(--t-h1);}
.done-card .done-m{font-size:var(--t-h3);color:var(--acc);font-weight:700;margin-top:var(--s2);}
.done-card .done-msg{color:var(--fg-2);font-size:var(--t-sm);margin-top:var(--s3);}

.wk-board{display:grid;grid-template-columns:repeat(7,1fr);gap:var(--s1);}
.wk-cell{background:var(--ink-1);border-radius:var(--r-ctl);padding:var(--s2) 2px;text-align:center;min-height:56px;
  display:flex;flex-direction:column;align-items:center;justify-content:center;gap:var(--s1);}
.wk-cell.today{outline:1px solid var(--ink-4);}
.wk-cell.on{background:var(--acc);color:var(--on-acc);}
.wk-cell.half{background:var(--acc-dim);color:var(--acc);}
.wk-cell .wk-d{font-size:10px;opacity:.8;}
.wk-cell .wk-m{height:16px;}
.wk-cell .wk-m svg{width:16px;height:16px;}

.hist{display:grid;}
.hist-row{display:flex;align-items:baseline;gap:var(--s3);padding:var(--s3) 0;font-size:var(--t-sm);}
.hist-row+.hist-row{border-top:1px solid var(--ink-2);}
.hist-row .hr-n{font-weight:600;}
.hist-row .hr-m{color:var(--fg-2);font-size:var(--t-xs);}
.hist-row .hr-d{margin-inline-start:auto;color:var(--fg-3);font-size:var(--t-xs);font-variant-numeric:tabular-nums;}

.do-row{display:grid;grid-template-columns:1fr 1fr;gap:var(--s2);margin:var(--s4) 0;}
.do-btn{display:flex;align-items:center;justify-content:center;gap:var(--s2);min-height:60px;
  background:var(--ink-1);border:1px solid var(--ink-3);border-radius:var(--r-card);color:var(--fg);
  font-family:var(--f-ui);font-weight:700;font-size:var(--t-sm);cursor:pointer;padding:var(--s3);
  transition:background .14s,border-color .14s,color .14s;}
.do-btn:hover{border-color:var(--acc);}
.do-btn svg{width:18px;height:18px;color:var(--fg-3);}
.do-btn.done{background:var(--acc);border-color:var(--acc);color:var(--on-acc);}
.do-btn.done svg{color:var(--on-acc);}

.sn-list{display:grid;}
.sn-step{display:flex;gap:var(--s3);padding:var(--s3) 0;}
.sn-step+.sn-step{border-top:1px solid var(--ink-2);}
.sn-step .sn-num{display:grid;place-items:center;width:26px;height:26px;flex:none;border-radius:50%;
  background:var(--ink-2);color:var(--fg-2);font-size:var(--t-xs);font-weight:700;}
.sn-step .sn-body{flex:1;min-width:0;}
.sn-step .sn-n{font-size:var(--t-body);font-weight:600;}
.sn-step .sn-d{font-size:var(--t-xs);color:var(--fg-3);margin-top:2px;}
.sn-step .sn-p{margin-top:var(--s2);min-height:38px;font-size:var(--t-sm);}

.entry-row{display:grid;grid-template-columns:1fr 1fr;gap:var(--s3);margin:var(--s5) 0;}
.entry-btn{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:var(--s3);
  min-height:130px;background:var(--ink-1);border:1px solid var(--ink-3);border-radius:var(--r-card);
  color:var(--fg);font-family:var(--f-ui);font-weight:700;font-size:var(--t-h3);cursor:pointer;
  padding:var(--s4);text-align:center;transition:border-color .14s;}
.entry-btn:hover{border-color:var(--acc);}
.entry-btn svg{width:28px;height:28px;color:var(--acc);}

.fr-photo{width:100%;max-height:260px;object-fit:cover;border-radius:var(--r-card);margin-bottom:var(--s2);}
.ing-group{margin-bottom:var(--s4);}
.ing-group .ing-h{font-size:var(--t-xs);letter-spacing:.06em;text-transform:uppercase;color:var(--fg-3);
  font-weight:700;margin-bottom:var(--s2);}
.fr-bar{display:flex;align-items:center;justify-content:space-between;gap:var(--s3);
  font-size:var(--t-sm);color:var(--fg-2);margin-top:var(--s4);}

.fr-tabs{display:flex;gap:var(--s4);border-bottom:1px solid var(--ink-2);margin-bottom:var(--s4);}
.fr-tab{border:0;background:none;color:var(--fg-3);font-family:var(--f-ui);font-weight:700;
  font-size:var(--t-sm);padding:var(--s3) 0;cursor:pointer;position:relative;}
.fr-tab.on{color:var(--fg);}
.fr-tab.on::after{content:"";position:absolute;inset-inline:0;inset-block-end:-1px;height:2px;background:var(--acc);}

.rec{background:var(--ink-1);border-radius:var(--r-card);padding:var(--s5);margin-bottom:var(--s3);}
.rec-h{display:flex;align-items:flex-start;gap:var(--s3);margin-bottom:var(--s3);}
.rec-n{font-family:var(--f-display);font-size:var(--t-h2);}
.rec-m{display:flex;align-items:center;gap:6px;font-size:var(--t-xs);color:var(--fg-3);margin-top:var(--s1);}
.rec-m svg{width:13px;height:13px;}
.rec-m b{color:var(--acc);}
.rec-h .fav{margin-inline-start:auto;}
.rec-h .fav.on{color:var(--acc);}
.rec-i{display:flex;flex-wrap:wrap;gap:6px;align-items:center;margin-bottom:var(--s2);}
.rec-i .ri-h{font-size:var(--t-xs);letter-spacing:.06em;text-transform:uppercase;color:var(--fg-3);
  font-weight:700;margin-inline-end:var(--s1);}
.ri{display:inline-flex;align-items:center;gap:4px;font-size:var(--t-xs);border-radius:var(--r-pill);padding:3px 10px;}
.ri.ok{background:var(--acc-dim);color:var(--acc);}
.ri.ok svg{width:12px;height:12px;}
.ri.no{background:var(--ink-2);color:var(--fg-3);}
.rec-s{border-top:1px solid var(--ink-2);padding-top:var(--s3);margin-top:var(--s3);}
.rec-s .rs-h{font-size:var(--t-xs);letter-spacing:.06em;text-transform:uppercase;color:var(--fg-3);
  font-weight:700;margin-bottom:var(--s2);}
.rec-s ol{padding-inline-start:1.2em;display:grid;gap:var(--s2);}
.rec-s li{font-size:var(--t-sm);color:var(--fg-2);}

/* suggested-recipe library, always present at the bottom of the fridge app */
.sug{border-top:1px solid var(--ink-2);margin-top:var(--s6);padding-top:var(--s2);}
.sug-filters{display:flex;gap:var(--s2);flex-wrap:wrap;margin-bottom:var(--s4);}
.sug-f{background:var(--ink-1);border:1px solid var(--ink-3);border-radius:var(--r-pill);
  color:var(--fg-2);font-family:var(--f-ui);font-weight:600;font-size:var(--t-sm);
  padding:9px 16px;cursor:pointer;min-height:38px;transition:border-color .14s,background .14s,color .14s;}
.sug-f:hover{border-color:var(--ink-4);color:var(--fg);}
.sug-f.on{background:var(--acc);border-color:var(--acc);color:var(--on-acc);}

@media(max-width:720px){
  .mini-top h2{font-size:var(--t-h2);}
  .entry-row{grid-template-columns:1fr;}
  .do-row{grid-template-columns:1fr;}
  .ex-card{padding:var(--s5) var(--s4);}
  .wk-cell{min-height:50px;}
  .hero{padding:var(--s6) 0 var(--s5);}
  section.blk{padding:var(--s6) 0;}
  .stp{grid-template-columns:1fr;gap:var(--s2);}
  .stp .num{font-size:32px;}
  .ringbox{padding:var(--s4);}
  .apphead{padding-block:var(--s4) var(--s3);}
  .apphead .who{flex:1;}
  .tabs{gap:var(--s4);}
  body.past-hero .sticky-cta{display:block;}
  body.has-sticky .landing{padding-bottom:76px;}
}
/* ---- phone: the tab strip becomes a bottom bar ---- */
@media(max-width:760px){
  .tabs{position:fixed;inset-inline:0;inset-block-end:0;z-index:150;margin:0;gap:0;
    display:grid;grid-auto-flow:column;grid-auto-columns:minmax(0,1fr);overflow:visible;   /* as many equal cells as tabs shown */
    background:var(--bar-bg);backdrop-filter:blur(14px);
    border-top:1px solid var(--ink-2);border-bottom:0;
    padding-bottom:env(safe-area-inset-bottom);}
  .tab{flex-direction:column;gap:3px;justify-content:center;min-height:56px;
    padding:8px 2px 7px;font-size:10px;letter-spacing:-.01em;overflow:hidden;}
  .tab span{max-width:100%;overflow:hidden;text-overflow:ellipsis;}
  .tab svg{width:20px;height:20px;}
  .tab.on{color:var(--acc);}
  .tab.on::after{inset-block-start:0;inset-block-end:auto;inset-inline:14%;height:2px;border-radius:0 0 3px 3px;}
  #app{padding-block-end:calc(78px + env(safe-area-inset-bottom));}
  .toast{inset-block-end:calc(74px + env(safe-area-inset-bottom));}
  .tipcard{inset-block-end:calc(120px + env(safe-area-inset-bottom));}
  .ch-areas{grid-template-columns:repeat(2,1fr);}
  body.in-app .sticky-cta{display:none;}
}
@media(max-width:360px){
  .tab{font-size:11px;}
  .tab svg{width:18px;height:18px;}
}

/* ---- phone: the rest ---- */
@media(max-width:520px){
  .scgrid{grid-template-columns:1fr;}
  .lsgrid{grid-template-columns:1fr;}
  .achgrid{grid-template-columns:1fr;}
  .next{padding:var(--s4);}
  .next-btns .btn{min-width:100%;}
  .pro-num{font-size:42px;}
  .pro-score{padding:var(--s4);}
  .rung{gap:var(--s2);}
  .rung-k{min-width:100%;}
  .rung-in{min-width:100%;}
  .qz-q{min-height:0;}
  .qz-opt{padding:var(--s3);font-size:var(--t-sm);}
  /* the weekly-mission composer has four controls; stacked they stay tappable */
  #wkBoard .addrow{flex-wrap:wrap;}
  #wkBoard .addrow input[type=text]{flex:1 1 100%;}
  #wkBoard .addrow select{max-width:none!important;flex:1;}
  .mini-ladder div{flex-direction:column;gap:2px;}
  .mini-ladder span{min-width:0;}
}

@media(prefers-reduced-motion:reduce){
  *,*::before,*::after{animation-duration:.001ms!important;transition-duration:.001ms!important;}
}

/* ============ CHECK-IN: AGE + MULTI ============ */
.qz-agefield{margin-top:var(--s4);}
.qz-agefield input{width:100%;font-size:var(--t-h2);text-align:center;font-variant-numeric:tabular-nums;}
.qz-multi{display:flex;align-items:center;gap:var(--s2);margin:calc(var(--s2) * -1) 0 var(--s3);color:var(--acc);}
.qz-multi .ic{width:15px;height:15px;flex:0 0 auto;}
/* a multi option stays lit and reads as a checkbox, so two taps look deliberate */
.qz-opt.multi .qz-let{border-radius:var(--r-ctl);}
.qz-opt.multi .qz-tick{opacity:.25;}
.qz-opt.multi.on .qz-tick{opacity:1;}
.qz-foot{display:flex;align-items:center;gap:var(--s2);}
.qz-foot #qzNext{margin-inline-start:auto;width:auto;flex:0 0 auto;}
/* what the check-in already told us, offered rather than imposed */
.opt.sug{border-color:var(--acc);}
.sug-dot{width:6px;height:6px;border-radius:var(--r-pill);background:var(--acc);
  flex:0 0 auto;margin-inline-start:auto;}
.sr-only{position:absolute;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;
  clip:rect(0 0 0 0);white-space:nowrap;border:0;}

/* ============ THE SHORT LINE ============ */
.punchline{font-family:var(--f-display);font-size:clamp(20px,4.4vw,28px);line-height:1.25;
  color:var(--acc);margin:var(--s4) 0 var(--s2);letter-spacing:-.01em;min-height:1.25em;}

.contact-line a{color:var(--acc);text-decoration:underline;text-underline-offset:2px;
  word-break:break-all;}

/* ============ PRO LOCKS ============ */
.lockwrap{padding:var(--s4) 0;}
.lockcard{background:var(--ink-1);border:1px solid var(--ink-3);border-radius:var(--r-card);
  padding:var(--s6) var(--s4);text-align:center;display:flex;flex-direction:column;
  align-items:center;gap:var(--s3);}
.lockcard .ic{width:28px;height:28px;color:var(--acc);}
.lockcard h3{font-size:var(--t-h3);}
.lockcard p{color:var(--fg-2);font-size:var(--t-sm);max-width:34ch;line-height:1.55;}
.lockcard .btn{width:auto;min-width:180px;}
.ic.mini{width:14px;height:14px;opacity:.7;margin-inline-start:var(--s1);}

/* ============ LICENCE ============ */
.lic{margin-top:var(--s3);text-align:start;background:var(--ink-2);
  border:1px solid var(--ink-3);border-radius:var(--r-ctl);padding:var(--s3);}
.lic>summary{cursor:pointer;font-size:var(--t-sm);color:var(--fg-2);}
.lic-row{display:flex;gap:var(--s2);margin-top:var(--s2);}
.lic-row input{flex:1;min-width:0;background:var(--ink-1);border:1px solid var(--ink-3);
  color:var(--fg);border-radius:var(--r-ctl);padding:10px var(--s3);font:inherit;}
.lic-row .btn{width:auto;flex:0 0 auto;}
.lic-state{font-size:var(--t-sm);color:var(--fg-2);margin-top:var(--s2);text-align:center;}
.lic-state.pro,.lic-state.founder{color:var(--acc);}

/* ============ BACKUP ============ */
.bk-row{display:flex;gap:var(--s2);flex-wrap:wrap;}
.bk-row .btn{width:auto;flex:1 1 auto;min-width:140px;cursor:pointer;}

/* ============ INSTALL STRIP ============ */
.installbar{display:none;align-items:center;gap:var(--s2);background:var(--acc-dim);
  border:1px solid var(--acc);border-radius:var(--r-ctl);padding:10px var(--s3);
  margin-bottom:var(--s3);font-size:var(--t-sm);}
.installbar.on{display:flex;}
.installbar .ic{width:18px;height:18px;color:var(--acc);flex:0 0 auto;}
.installbar span{flex:1;min-width:0;}
.installbar button{background:var(--acc);color:var(--on-acc);border:0;border-radius:var(--r-pill);
  padding:6px 14px;font:inherit;font-size:var(--t-xs);font-weight:700;cursor:pointer;flex:0 0 auto;}
.installbar button.x{background:transparent;color:var(--fg-3);padding:6px 8px;font-weight:500;}

/* ============ GOAL LIFECYCLE ============ */
.gtools{display:flex;gap:var(--s2);flex-wrap:wrap;margin-top:var(--s3);}
.gtools .btn{width:auto;flex:0 1 auto;}
.goal.paused{opacity:.72;}
.goal.archived{opacity:.8;}
.goal.archived h3 .ic{color:var(--ok);}
.gstate.off{color:var(--fg-3);}
.gstate.done{color:var(--ok);}

/* ============ TREND ============
   One series, so no legend: the heading names it. Grid and axis stay recessive,
   the numbers wear text tokens, and only the two end points are labelled. */
.trendbox{position:relative;}
.trend-head{display:flex;align-items:baseline;gap:var(--s2);font-size:var(--t-sm);
  color:var(--fg-2);margin-bottom:var(--s2);}
.trend-delta{font-weight:800;font-size:var(--t-h3);color:var(--fg-3);font-variant-numeric:tabular-nums;}
.trend-delta.up{color:var(--ok);} .trend-delta.down{color:var(--fg-3);}
svg.trend{width:100%;height:auto;display:block;overflow:visible;}
svg.trend .tg{stroke:var(--ink-3);stroke-width:1;}
svg.trend .tl{fill:var(--fg-3);font-size:9px;font-family:var(--f-ui);}
svg.trend .tv{fill:var(--fg-2);font-size:11px;font-weight:700;font-family:var(--f-ui);}
svg.trend .tline{fill:none;stroke:var(--acc);stroke-width:2;stroke-linecap:round;stroke-linejoin:round;}
svg.trend .td{fill:var(--ink-1);stroke:var(--acc);stroke-width:2;}
svg.trend .td.edge{fill:var(--acc);}
svg.trend .td.hot{fill:var(--acc-hi);stroke:var(--acc-hi);r:5.5;}
.trend-tip{position:absolute;top:0;transform:translateX(-50%);background:var(--ink-0);
  border:1px solid var(--ink-3);border-radius:var(--r-ctl);padding:4px 8px;
  font-size:var(--t-xs);color:var(--fg);white-space:nowrap;pointer-events:none;}
.dimdelta{display:grid;grid-template-columns:repeat(auto-fit,minmax(92px,1fr));
  gap:var(--s2);margin:var(--s3) 0 var(--s2);}
.dd{background:var(--ink-2);border-radius:var(--r-ctl);padding:var(--s2);text-align:center;}
.dd-k{display:block;font-size:var(--t-xs);color:var(--fg-3);margin-bottom:2px;}
.dd-v{font-weight:800;font-variant-numeric:tabular-nums;color:var(--fg-3);}
.dd-v.up{color:var(--ok);} .dd-v.down{color:var(--fg-2);}

@media (max-width:380px){
  .bk-row .btn{min-width:100%;}
  .lic-row{flex-direction:column;}
  .lic-row .btn{width:100%;}
}

/* ============ AVATAR ============
   One figure drawn four ways; the fills are classes so it follows the theme
   and the accent. The aura is the only thing that moves. */
:root{--av-skin:#D9B48F;--av-leather:#8B5E3C;}
:root[data-theme="light"]{--av-skin:#C99A72;--av-leather:#7A4F31;}
.av{display:block;width:100%;height:100%;overflow:visible;}
.av .sk{fill:var(--av-skin);} .av .sks{stroke:var(--av-skin);fill:none;stroke-linecap:round;}
.av .cl{fill:var(--ink-4);} .av .le{fill:var(--av-leather);} .av .les{stroke:var(--av-leather);fill:none;stroke-linecap:round;}
.av .mt{fill:url(#av-metal);} .av .ac{fill:var(--acc);} .av .acs{stroke:var(--acc);fill:none;stroke-linecap:round;}
.av .aura{fill:url(#av-aura);transform-origin:50px 62px;animation:avPulse 2.8s ease-in-out infinite;}
@keyframes avPulse{0%,100%{opacity:.6;transform:scale(.94);}50%{opacity:1;transform:scale(1.06);}}
.av-hero{display:flex;gap:var(--s4);align-items:center;margin-bottom:var(--s4);}
.av-big{width:110px;height:132px;flex:none;filter:drop-shadow(0 6px 14px rgba(0,0,0,.28));}
.av-big.t4{width:132px;height:156px;}
.av-meta{flex:1;min-width:0;}
.av-rank{font-family:var(--f-display);font-size:var(--t-h1);line-height:1.05;color:var(--acc);}
.av-lvl{font-size:var(--t-sm);color:var(--fg-2);margin:var(--s1) 0 var(--s2);}
.xp.big{height:8px;}
.av-next{font-size:var(--t-xs);color:var(--fg-3);margin-top:var(--s2);font-variant-numeric:tabular-nums;}
.av-tier-next{font-size:var(--t-xs);color:var(--fg-2);font-weight:600;margin-top:2px;}
.av-ladder{list-style:none;display:grid;gap:var(--s1);}
.av-step{display:flex;gap:var(--s3);align-items:center;padding:var(--s2) var(--s3);border-radius:var(--r-ctl);
  background:var(--ink-2);opacity:.55;}
.av-step.on{opacity:1;} .av-step.now{outline:1px solid var(--acc);}
.av-step-fig{width:30px;height:36px;flex:none;}
.av-step div{display:grid;line-height:1.3;flex:1;min-width:0;}
.av-step b{font-size:var(--t-sm);}
.av-step span{font-size:var(--t-xs);color:var(--fg-3);}
.av-step em{font-style:normal;font-size:var(--t-xs);color:var(--fg-2);}
.av-step-ok{color:var(--acc);flex:none;}

/* ============ WEEKLY BOARD ON HOME ============ */
.wkboard{border:1px solid var(--acc);}
.wkboard .boxh{margin-bottom:var(--s2);}
.wkboard .psub{margin-bottom:var(--s3);}

/* ============ FRIENDS BRING FRIENDS ============ */
.inv-link{display:flex;align-items:center;gap:var(--s2);background:var(--ink-2);border:1px dashed var(--ink-4);
  border-radius:var(--r-ctl);padding:var(--s2) var(--s3);margin:var(--s3) 0 var(--s2);}
.inv-link svg{color:var(--acc);flex:none;}
.inv-url{font-size:var(--t-xs);color:var(--fg-2);word-break:break-all;direction:ltr;unicode-bidi:isolate;
  font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;}
.inv-btns{display:flex;gap:var(--s2);flex-wrap:wrap;}
.inv-how{margin:var(--s3) 0 0;}
.inv-how .hint{margin:0 0 var(--s2);}
.inv-redeem{margin-top:var(--s3);}
.inv-count{display:flex;align-items:center;gap:var(--s2);font-size:var(--t-xs);color:var(--fg-3);margin-top:var(--s3);}
.inv-count svg{color:var(--acc);}
.inv-from{display:flex;gap:var(--s3);background:var(--acc-dim);border:1px solid var(--acc);border-radius:var(--r-card);
  padding:var(--s3) var(--s4);margin-bottom:var(--s3);}
.inv-from>svg{color:var(--acc);flex:none;margin-top:2px;width:20px;height:20px;}
.inv-from-t{font-weight:700;font-size:var(--t-sm);}
.inv-from p{font-size:var(--t-xs);color:var(--fg-2);margin:2px 0 var(--s2);}
.inv-code{font-family:var(--f-display);font-size:26px;letter-spacing:.14em;margin-bottom:var(--s2);}
@media(max-width:520px){
  .av-hero{flex-direction:column;align-items:flex-start;}
}

/* ---- a tidier app: next step, grouped More, extras in one card, welcome tour ---- */
.nx-card{display:flex;align-items:center;gap:12px;flex-wrap:wrap;margin:-2px -4px 14px;padding:14px;border-radius:calc(var(--r-card) - 4px);
  background:var(--ink-1);border:1.5px solid var(--acc);box-shadow:0 6px 18px rgba(46,95,73,.14);}
.nx-ic{display:grid;place-items:center;flex:none;width:46px;height:46px;border-radius:14px;background:var(--acc-dim);}
.nx-ic svg{width:24px;height:24px;color:var(--acc);}
.nx-t{flex:1;min-width:160px;display:grid;gap:2px;}
.nx-t small{font-size:var(--t-xs);font-weight:800;color:var(--acc);}
.nx-t b{font-size:19px;line-height:1.3;}
.nx-t span{font-size:var(--t-sm);color:var(--fg-2);line-height:1.5;}
.nx-go{flex:1 0 100%;justify-content:center;}
.nx-go svg{width:18px;height:18px;}
[dir=rtl] .nx-go svg{transform:scaleX(-1);}
.nx-done{border-color:rgba(61,123,94,.35);box-shadow:none;}
.pause-btn[hidden]{display:none;}
.extra-box .tl-box{border:1.5px solid rgba(217,154,38,.45);border-radius:var(--r-card);padding:14px;margin:0 0 var(--s3);
  background:linear-gradient(180deg,rgba(217,154,38,.08),transparent 70%);}
.extra-box .home-game{margin:0;box-shadow:none;background:var(--ink-1);color:var(--fg);border:1px solid var(--ink-2);padding:12px 14px;}
.extra-box .home-game .hg-ic{background:var(--acc-dim);width:40px;height:40px;}
.extra-box .home-game .hg-ic svg{color:var(--acc);}
.extra-box .home-game .hg-go{background:var(--acc);color:#fff;}
.extra-box .home-game.done .hg-go{background:var(--acc-dim);color:var(--acc);}
.vis-ask{margin:0 0 var(--s3);}
.extra-box:not(:has(.tl-box:not([hidden]))):not(:has(.home-game:not([hidden]))){display:none;}
.tour{text-align:center;padding:var(--s5) var(--s5) var(--s4);}
.tour-ic{display:grid;place-items:center;width:64px;height:64px;margin:4px auto 12px;border-radius:20px;background:var(--acc-dim);}
.tour-ic svg{width:32px;height:32px;color:var(--acc);}
.tour h2{font-size:21px;margin:0 0 8px;}
.tour p{color:var(--fg-2);line-height:1.6;margin:0 0 14px;}
.tour-dots{display:flex;justify-content:center;gap:6px;margin-bottom:14px;}
.tour-dots i{width:8px;height:8px;border-radius:50%;background:var(--ink-2);}
.tour-dots i.on{background:var(--acc);width:22px;border-radius:4px;}
.tour-btns{justify-content:center;}
.tour-btns svg{width:18px;height:18px;}
[dir=rtl] .tour-btns svg{transform:scaleX(-1);}
.tour-bg{align-items:center;}
#tourAgain{margin-top:var(--s4);}
/* the site's "rate" pill steps aside while a window or the update bar is open */
body:has(.modal-bg.on) .kmr-pill, body:has(#updBar:not([hidden])) .kmr-pill{display:none!important;}

/* ---- the four verbs: one colour and one icon each, everywhere ---- */
.v-pause,[data-path=pause],[data-path-k=pause]{--vc:#2A8C8C;}
.v-choose,[data-path=choose],[data-path-k=choose]{--vc:#3D7B5E;}
.v-init,[data-path=init],[data-path-k=init]{--vc:#C9781E;}
.v-ahead,[data-path=ahead],[data-path-k=ahead]{--vc:#6C5BA6;}
.v-today,[data-path=today],[data-path-k=today]{--vc:var(--acc);}
.v-other{--vc:var(--fg-2);}
.path-step .path-dot svg{color:var(--vc,var(--fg-2));}
.path-step.on .path-dot{background:var(--vc,var(--acc));border-color:var(--vc,var(--acc));}
.path-step.on small{color:var(--vc,var(--acc));}
.path-step.is-next .path-dot{border-color:var(--vc);box-shadow:0 0 0 4px color-mix(in srgb,var(--vc) 18%,transparent);}
.path-step.is-next small{color:var(--vc);}
.nx-card[class*=" v-"]{border-color:var(--vc);}
.nx-card[class*=" v-"] .nx-ic{background:color-mix(in srgb,var(--vc) 13%,transparent);}
.nx-card[class*=" v-"] .nx-ic svg,.nx-card[class*=" v-"] .nx-t small{color:var(--vc);}
.nx-card[class*=" v-"] .nx-go{background:var(--vc);border-color:var(--vc);}
/* ---- Practice ---- */
.pr-verb{margin:0 0 var(--s4);padding:14px 14px 12px;border-radius:var(--r-card);background:var(--ink-1);border:1px solid var(--ink-2);
  border-inline-start:4px solid var(--vc);}
.pr-h{display:flex;align-items:center;gap:10px;margin:0 0 4px;font-size:19px;}
.pr-ic{display:grid;place-items:center;width:36px;height:36px;border-radius:11px;background:color-mix(in srgb,var(--vc) 13%,transparent);flex:none;}
.pr-ic svg{width:20px;height:20px;color:var(--vc);}
.pr-s{color:var(--fg-2);font-size:var(--t-sm);line-height:1.55;margin:0 0 10px;}
.pr-list{display:grid;gap:6px;}
.pr-item{display:flex;align-items:center;gap:10px;width:100%;padding:10px 12px;border-radius:12px;border:1px solid var(--ink-2);background:var(--ink-0);
  color:var(--fg);font:inherit;text-align:start;cursor:pointer;}
.pr-item>svg:first-child{width:20px;height:20px;color:var(--vc);flex:none;}
.pr-item span{flex:1;display:grid;gap:1px;}
.pr-item b{font-size:15px;}
.pr-item small{color:var(--fg-3);font-size:var(--t-xs);}
.pr-item>svg:last-child{width:16px;height:16px;color:var(--fg-3);flex:none;}
[dir=rtl] .pr-item>svg:last-child{transform:scaleX(-1);}
.pr-games{display:flex;flex-wrap:wrap;align-items:center;gap:6px;margin-top:10px;}
.pr-gl{font-size:var(--t-xs);font-weight:800;color:var(--fg-2);margin-inline-end:2px;}
.pr-game{display:inline-flex;align-items:center;gap:5px;padding:6px 11px;border-radius:var(--r-pill);border:1px solid color-mix(in srgb,var(--vc) 35%,transparent);
  background:color-mix(in srgb,var(--vc) 7%,transparent);color:var(--fg);font:inherit;font-size:13px;cursor:pointer;}
.pr-game svg{width:14px;height:14px;color:var(--vc);}
.pr-back{display:inline-flex;align-items:center;gap:4px;margin:0 0 var(--s2);padding:6px 10px 6px 4px;border:0;background:none;color:var(--acc);font:inherit;font-weight:700;font-size:var(--t-sm);cursor:pointer;}
.pr-back svg{width:16px;height:16px;transform:scaleX(-1);}
[dir=rtl] .pr-back{padding:6px 4px 6px 10px;}
[dir=rtl] .pr-back svg{transform:none;}
/* ---- header: help and settings ---- */
.apphead{position:relative;}
.head-acts{position:absolute;top:0;inset-inline-end:0;display:flex;gap:6px;}
.head-btn{display:grid;place-items:center;width:38px;height:38px;border-radius:50%;border:1px solid var(--ink-2);background:var(--ink-1);color:var(--fg-2);cursor:pointer;}
.head-btn svg{width:20px;height:20px;}

/* ---- what is hard for me now ---- */
.pr-hard{margin:0 0 var(--s4);padding:14px;border-radius:var(--r-card);background:linear-gradient(135deg,#F3F8F4,#FBF5EA);border:1px solid var(--ink-2);}
.pr-hard .pr-h{font-size:18px;}
.pr-hard .t3chip.on{background:var(--acc);color:#fff;border-color:var(--acc);}
#hardBox{margin-top:10px;--vc:var(--acc);}
#hardBox[hidden]{display:none;}
.pr-more{margin-top:6px;}
.pr-more summary{display:flex;align-items:center;gap:6px;cursor:pointer;list-style:none;padding:8px 4px;color:var(--vc);font-weight:700;font-size:var(--t-sm);}
.pr-more summary::-webkit-details-marker{display:none;}
.pr-more summary svg{width:16px;height:16px;transform:rotate(90deg);transition:transform .2s;}
.pr-more[open] summary svg{transform:rotate(-90deg);}
/* ---- the tool window ---- */
.tl2-modal .pz-top h3 svg{color:var(--vc,var(--acc));}
.tl2-sub{color:var(--fg-2);font-size:var(--t-sm);margin:0 0 10px;}
.tl2-min{display:inline-flex;align-items:center;gap:3px;font-weight:700;color:var(--vc,var(--acc));}
.tl2-min svg{width:14px;height:14px;}
.tl2-why{padding:10px 12px;border-radius:12px;background:color-mix(in srgb,var(--vc,var(--acc)) 8%,transparent);font-size:var(--t-sm);line-height:1.6;margin:0 0 10px;}
.tl2-why b{color:var(--vc,var(--acc));}
.tl2-steps{margin:0 0 10px;padding-inline-start:20px;display:grid;gap:4px;font-size:var(--t-sm);line-height:1.55;}
.tl2-steps li::marker{color:var(--vc,var(--acc));font-weight:800;}
.tl2-ex{font-size:var(--t-sm);color:var(--fg-2);margin:0 0 12px;line-height:1.55;}
.tl2-in{width:100%;margin:0 0 8px;}
.tl2-clock{display:grid;justify-items:center;margin:10px 0 6px;padding:16px;border-radius:20px;background:color-mix(in srgb,var(--vc,var(--acc)) 9%,transparent);}
.tl2-clock b{font-size:48px;font-weight:800;color:var(--vc,var(--acc));letter-spacing:.02em;direction:ltr;}
.tl2-clock small{font-weight:800;color:var(--fg-2);}
.tl2-clock.brk{background:rgba(217,154,38,.12);}
.tl2-clock.brk b{color:#B57A10;}
.tl2-tb{justify-content:center;}
.tl2-n{text-align:center;color:var(--fg-2);font-size:var(--t-sm);margin:6px 0 0;}
.tl2-q{font-weight:700;margin:10px 0 6px;}
.tl2-fb{justify-content:center;}
.tl2-pick{display:grid;gap:6px;}
.tl2-opt{padding:10px 12px;border-radius:12px;border:1px solid var(--ink-2);background:var(--ink-0);color:var(--fg);font:inherit;text-align:start;cursor:pointer;}
.tl2-opt.on{border-color:var(--vc);background:color-mix(in srgb,var(--vc) 9%,transparent);}
.tl2-tip{display:flex;gap:8px;align-items:flex-start;margin:10px 0;padding:10px 12px;border-radius:12px;background:rgba(217,154,38,.1);}
.tl2-tip svg{width:18px;height:18px;flex:none;color:#B57A10;margin-top:3px;}
.tl2-tip p{margin:0;line-height:1.6;font-size:var(--t-sm);}
.tl2-row{display:flex;flex-wrap:wrap;align-items:center;gap:6px;padding:8px 0;border-bottom:1px solid var(--ink-2);}
.tl2-row>span{flex:1 1 100%;font-weight:600;}
.tl2-row input[type=time]{margin-inline-start:auto;}
.tl2-qn{color:var(--fg-2);font-weight:700;margin-inline-start:auto;}
.tl2-if label{display:flex;align-items:center;gap:8px;margin:0 0 8px;font-weight:700;}
.tl2-rock{display:flex;gap:6px;align-items:flex-start;}
.tl2-rock .tl2-in{flex:1;}
.tl2-modal .btn-block{margin-top:4px;}
/* ---- notes ---- */
.nt-tabs{display:flex;flex-wrap:wrap;gap:4px;padding:4px;border-radius:14px;background:var(--ink-0);border:1px solid var(--ink-2);margin:0 0 12px;}
.nt-tab{flex:1 1 0;min-width:min-content;line-height:1.25;text-wrap:balance;padding:9px 4px;border:0;border-radius:10px;background:none;font:inherit;font-weight:700;font-size:var(--t-sm);color:var(--fg-2);cursor:pointer;}
.nt-tab.on{background:var(--ink-1);color:var(--fg);box-shadow:0 1px 4px rgba(0,0,0,.1);}
.nt-tab span{color:var(--acc);}
.nt-add{margin-bottom:8px;}
.nt-when{display:flex;flex-wrap:wrap;align-items:center;gap:6px;margin:0 0 10px;font-size:var(--t-sm);}
.nt-when>span{font-weight:700;color:var(--fg-2);}
.nt-when select{font:inherit;font-size:var(--t-sm);width:auto;}
.nt-sg{display:flex;flex-wrap:wrap;align-items:center;gap:6px;margin:0 0 12px;}
.nt-sg>span{font-size:var(--t-xs);font-weight:800;color:var(--fg-2);}
.nt-list{display:grid;gap:6px;}
.nt-item{display:flex;align-items:center;gap:8px;padding:10px 12px;border-radius:12px;border:1px solid var(--ink-2);background:var(--ink-0);}
.nt-t{flex:1;display:grid;gap:1px;line-height:1.45;}
.nt-t small{color:var(--fg-3);font-size:var(--t-xs);}
.nt-item.nt-in{flex-wrap:wrap;}
.nt-sort{flex-basis:100%;display:flex;flex-wrap:wrap;align-items:center;gap:6px;font-size:var(--t-xs);color:var(--fg-3);}
.nt-sb{width:36px;height:36px;display:inline-grid;place-items:center;padding:0;border-radius:50%;border:1.5px solid var(--ink-3);background:var(--ink-1);font-size:17px;line-height:1;cursor:pointer;}
.nt-sb.on{border-color:var(--acc);background:color-mix(in srgb,var(--acc) 12%,transparent);}
.nt-sort .btn{margin-inline-start:auto;}
.nt-tab i{display:block;font-style:normal;font-size:18px;line-height:1.2;}
.nt-tab b{display:block;font-weight:inherit;}
.nt-in .nt-when{flex-basis:100%;margin:2px 0 0;}
.nt-empty{margin:4px 0 0;}
/* ---- Today: don't forget ---- */
.note-strip{display:grid;gap:8px;margin:0 0 var(--s3);}

.ns-rem{display:flex;flex-wrap:wrap;align-items:center;gap:6px;padding:10px 12px;border-radius:var(--r-card);background:rgba(217,154,38,.1);border:1px solid rgba(217,154,38,.35);}
.ns-rem b{font-size:var(--t-sm);}
.ns-chip{display:inline-flex;align-items:center;gap:4px;padding:6px 11px;border-radius:var(--r-pill);border:1px solid rgba(217,154,38,.45);background:var(--ink-1);color:var(--fg);font:inherit;font-size:13px;cursor:pointer;}
.ns-chip svg{width:14px;height:14px;color:var(--acc);}
.ns-chip.on{opacity:.6;text-decoration:line-through;}
.ns-open{display:flex;align-items:center;gap:10px;width:100%;padding:10px 14px;border-radius:var(--r-card);border:1px solid var(--ink-2);background:var(--ink-1);color:var(--fg);font:inherit;font-weight:600;text-align:start;cursor:pointer;}
.ns-open>svg:first-child{width:18px;height:18px;color:#6C5BA6;}
.ns-open span{flex:1;display:grid;gap:1px;}
.ns-open small{font-weight:400;font-size:var(--t-xs);color:var(--fg-2);}
.ns-open>svg:last-child{width:16px;height:16px;color:var(--fg-3);}
[dir=rtl] .ns-open>svg:last-child{transform:scaleX(-1);}

/* ---- difficulties by step; deciding ---- */
.hd-g{display:flex;flex-wrap:wrap;align-items:center;gap:6px;margin:0 0 8px;padding-inline-start:8px;border-inline-start:3px solid var(--vc);}
.hd-gl{flex:0 0 100%;font-size:var(--t-xs);font-weight:800;color:var(--vc);}
.hd-g .t3chip{border-color:color-mix(in srgb,var(--vc) 35%,transparent);}
.pr-hard .hd-g .t3chip.on{background:var(--vc);border-color:var(--vc);}
.dc-ab{display:grid;grid-template-columns:1fr 1fr;gap:6px;}
.dc-opt{margin:6px 0 10px;padding:10px;border-radius:12px;border:1px solid var(--ink-2);background:var(--ink-0);}
.dc-opt>b{display:flex;justify-content:space-between;margin-bottom:6px;}
.dc-sc{color:var(--vc,var(--acc));direction:ltr;unicode-bidi:isolate;}
.dc-it{display:flex;align-items:center;gap:6px;padding:4px 0;font-size:var(--t-sm);}
.dc-it span{flex:1;}
.dc-it.pro span{color:#2F6B4F;}
.dc-it.con span{color:#A4483A;}
.dc-w{min-width:38px;padding:3px 8px;border-radius:var(--r-pill);border:1px solid var(--ink-3);background:var(--ink-1);font:inherit;font-weight:800;font-size:12px;cursor:pointer;}
.dc-add{display:grid;grid-template-columns:1fr 1fr;gap:6px;margin-top:6px;}
.dc-add input{min-width:0;}
.dc-lean{text-align:center;font-weight:800;color:var(--vc,var(--acc));margin:6px 0 10px;}
.dc-lab{display:block;font-weight:700;font-size:var(--t-sm);margin:4px 0;}
.dc-v{display:flex;flex-wrap:wrap;align-items:center;gap:6px;padding:6px 0;border-bottom:1px solid var(--ink-2);}
.dc-v span{flex:1 1 100%;font-weight:600;}
.dc-coin{display:grid;justify-items:center;gap:6px;margin:10px 0;}
.dc-c{font-size:54px;line-height:1;}
.dc-coin.on .dc-c{animation:dcflip .6s ease;}
@keyframes dcflip{0%{transform:rotateY(0) translateY(0);}50%{transform:rotateY(540deg) translateY(-20px);}100%{transform:rotateY(1080deg) translateY(0);}}
@media (prefers-reduced-motion:reduce){.dc-coin.on .dc-c{animation:none;}}
.dc-coin b{font-size:18px;}
.tl2-fb .btn.on{border-color:var(--vc,var(--acc));background:color-mix(in srgb,var(--vc,var(--acc)) 10%,transparent);}
.dc-foot{margin-top:8px;padding-top:10px;border-top:1px dashed var(--ink-3);}

/* ---- regulation tools ---- */
.rg-card{display:grid;justify-items:center;gap:6px;text-align:center;margin:8px 0 12px;padding:18px 14px;border-radius:20px;background:color-mix(in srgb,var(--vc,var(--acc)) 9%,transparent);}
.rg-n{display:grid;place-items:center;width:64px;height:64px;border-radius:50%;background:var(--vc,var(--acc));color:#fff;font-size:30px;font-weight:800;}
.rg-card b{font-size:19px;line-height:1.4;}
.rg-card small{color:var(--fg-2);line-height:1.55;font-size:var(--t-sm);}
.rg-card .tour-dots{margin:6px 0 0;}
.rg-say p{font-size:16px;font-weight:600;}
#rgNext svg{width:18px;height:18px;}
[dir=rtl] #rgNext svg{transform:scaleX(-1);}
.rg-therm{display:grid;gap:6px;margin:8px 0;}
.rg-t{display:flex;align-items:center;gap:12px;padding:10px 14px;border-radius:12px;border:1.5px solid transparent;font:inherit;text-align:start;cursor:pointer;color:#1F2B2A;}
.rg-t b{font-size:20px;width:26px;text-align:center;}
.rg-t.t1{background:#DDF0E4;}.rg-t.t2{background:#EAF2D6;}.rg-t.t3{background:#FBF0D2;}.rg-t.t4{background:#FBE0CC;}.rg-t.t5{background:#F7D3D0;}
.rg-t.on{border-color:#1F2B2A;box-shadow:0 2px 8px rgba(0,0,0,.12);}
.rg-box{margin:10px 0;padding:12px;border-radius:12px;border:1px dashed var(--ink-3);}
.rg-items{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px;}
.rg-x{display:inline-grid;place-items:center;border:0;background:none;padding:0 0 0 2px;cursor:pointer;color:var(--fg-3);}
.rg-x svg{width:13px;height:13px;}
.nt-sg .t3idea.on{border-style:solid;border-color:var(--vc,var(--acc));background:color-mix(in srgb,var(--vc,var(--acc)) 9%,transparent);}

/* ---- Today: the four steps explained ---- */
.path-intro{font-size:var(--t-sm);color:var(--fg-2);line-height:1.55;margin:-4px 0 12px;}
.path-step em{font-style:normal;font-size:10.5px;color:var(--fg-3);line-height:1.25;text-align:center;max-width:76px;}
.path-step.open .path-dot{box-shadow:0 0 0 4px color-mix(in srgb,var(--vc) 22%,transparent);}
.path-info{margin:12px 0 4px;padding:12px 14px;border-radius:14px;background:var(--ink-1);border:1.5px solid var(--vc);}
.path-info>b{display:flex;align-items:center;gap:8px;color:var(--vc);font-size:16px;margin-bottom:6px;}
.path-info>b svg{width:20px;height:20px;}
.path-info ul{margin:0 0 10px;padding-inline-start:20px;display:grid;gap:4px;font-size:var(--t-sm);line-height:1.55;}
.path-info li::marker{color:var(--vc);}
.path-info .btn-primary{background:var(--vc);border-color:var(--vc);}
.path-box .nx-card{margin:14px -4px 6px;}

/* ---- the direction card on Today: who I want to be, what for, my values ---- */
.vis-card{margin:0 0 var(--s3);padding:var(--s3) var(--s4);border-radius:var(--r-card);background:var(--acc-dim);}
.vis-fold{display:flex;align-items:center;justify-content:space-between;gap:8px;width:100%;margin:0 0 10px;padding:0 0 8px;border:0;border-bottom:1px solid rgba(61,123,94,.15);background:none;font:inherit;font-weight:700;font-size:var(--t-sm);color:var(--acc);cursor:pointer;text-align:start;}
.vis-fold .vis-c{width:16px;height:16px;transform:rotate(-90deg);color:var(--acc);}
.vis-closed>svg.vis-c{transform:rotate(90deg);}
[dir=rtl] .vis-closed>svg.vis-c{transform:rotate(90deg);}
.vis-closed small{white-space:nowrap;overflow:hidden;text-overflow:ellipsis;}
.vis-card .vision-line{margin:0;padding:0;background:none;border-radius:0;}
.vis-card .vis-why,.vis-card .vis-vals{margin-top:10px;padding-top:10px;border-top:1px solid rgba(61,123,94,.15);}
.vis-card .vis-vals{display:flex;flex-wrap:wrap;align-items:center;gap:6px;text-align:start;font:inherit;background:none;border-radius:0;width:100%;}
.vis-vl{flex:0 0 100%;display:flex;align-items:center;gap:6px;font-size:var(--t-xs);font-weight:700;color:var(--acc);}
.vis-vl svg{width:14px;height:14px;}
.vis-card .vis-vals .vis-chips{flex:1;display:flex;flex-wrap:wrap;gap:6px;padding:0;background:none;border-radius:0;}
.vis-card .vis-vals .vis-chips span{padding:3px 10px;border-radius:var(--r-pill);background:rgba(255,255,255,.75);font-size:var(--t-xs);font-weight:700;color:var(--fg);}
.vis-go{width:16px;height:16px;color:var(--fg-3);flex:none;}
[dir=rtl] .vis-go{transform:scaleX(-1);}

.vis-vl .vis-chg{margin-inline-start:auto;}
.vis-chg{display:inline-flex;align-items:center;gap:4px;padding:3px 10px;border-radius:var(--r-pill);border:1px solid rgba(61,123,94,.35);background:rgba(255,255,255,.75);
  font-style:normal;font-size:var(--t-xs);font-weight:700;color:var(--acc);}
.vis-chg svg{width:12px;height:12px;}
.vis-hint{flex:0 0 100%;font-size:var(--t-xs);color:var(--fg-2);}
.vis-none{align-items:center;}
.vis-none .vis-hint{flex:1;}
.vis-card .vis-vals .vis-hint{padding:0;background:none;border-radius:0;font-weight:400;color:var(--fg-2);}
.vl-pickbox{scroll-margin-top:70px;}
.vl-choice{margin:4px 0 8px;padding:8px 12px;border-radius:12px;background:var(--acc-dim);font-size:var(--t-sm);font-weight:600;line-height:1.5;}
.vl-pickbox.flash{animation:vlflash 1.6s ease;}
@keyframes vlflash{0%,40%{box-shadow:0 0 0 3px var(--acc);}100%{box-shadow:none;}}

/* ---- a page for each step ---- */
.st-head{display:flex;align-items:center;gap:10px;margin:4px 0 6px;}
.st-head .pr-ic{width:44px;height:44px;border-radius:14px;}
.st-head .pr-ic svg{width:24px;height:24px;}
.st-head .ptitle{margin:0;color:var(--vc);}
.st-long{line-height:1.65;margin:0 0 12px;}
.st-task{display:flex;align-items:center;gap:10px;flex-wrap:wrap;padding:12px 14px;border-radius:var(--r-card);background:color-mix(in srgb,var(--vc) 10%,transparent);border:1.5px solid var(--vc);margin:0 0 16px;}
.st-task>div{flex:1;min-width:180px;display:grid;gap:2px;}
.st-task small{font-size:var(--t-xs);font-weight:800;color:var(--vc);}
.st-task b{line-height:1.45;}
.st-task em{font-style:normal;font-weight:800;color:var(--vc);}
.st-task .btn-primary{background:var(--vc);border-color:var(--vc);}
[dir=rtl] .st-task .btn svg{transform:scaleX(-1);}
.st-task .btn svg{width:16px;height:16px;}
.st-h3{display:flex;align-items:center;gap:8px;font-size:18px;margin:18px 0 4px;}
.st-h3 svg{width:18px;height:18px;color:var(--vc);}
.st-count{font-size:var(--t-sm);font-weight:700;color:var(--vc);margin:0 0 8px;}
.st-count:empty{display:none;}
.st-list{display:grid;gap:10px;}
.st-card{padding:12px 14px;border-radius:var(--r-card);background:var(--ink-1);border:1px solid var(--ink-2);border-inline-start:4px solid var(--vc);}
.st-card.used{background:color-mix(in srgb,var(--vc) 6%,var(--ink-1));}
.st-ch{display:flex;align-items:center;gap:8px;}
.st-ch>svg{width:20px;height:20px;color:var(--vc);flex:none;}
.st-ch b{flex:1;font-size:16px;}
.st-badge{display:none;font-size:var(--t-xs);font-weight:800;color:var(--vc);}
.st-card.used .st-badge{display:inline;}
.st-what{margin:4px 0 0;color:var(--fg-2);font-size:var(--t-sm);}
.st-why{margin:6px 0 0;font-size:var(--t-sm);line-height:1.6;}
.st-why b{color:var(--vc);}
.st-acts{display:flex;align-items:center;flex-wrap:wrap;gap:8px;margin-top:10px;}
.st-acts .btn-primary{background:var(--vc);border-color:var(--vc);}
.st-mark svg{width:15px;height:15px;opacity:.35;}
.st-mark.on{border-color:var(--vc);background:color-mix(in srgb,var(--vc) 12%,transparent);color:var(--vc);}
.st-mark.on svg{opacity:1;}
.st-n{color:var(--fg-3);font-size:var(--t-xs);}
.pr-page{display:inline-flex;align-items:center;gap:4px;margin:0 0 10px;padding:6px 12px;border-radius:var(--r-pill);border:1px solid var(--vc);background:color-mix(in srgb,var(--vc) 8%,transparent);
  color:var(--vc);font:inherit;font-size:var(--t-sm);font-weight:700;cursor:pointer;}
.pr-page svg{width:14px;height:14px;}
[dir=rtl] .pr-page svg{transform:scaleX(-1);}
.pr-item.used>svg:last-child,.pr-game.used{position:relative;}
.pr-item.used b::after,.pr-game.used span::after{content:" ✓";color:var(--vc);font-weight:800;}

.st-trkbox{margin:-4px 0 14px;padding:12px 14px;border-radius:var(--r-card);background:var(--ink-1);border:1px dashed var(--vc);}
.st-trkbox>b{display:flex;align-items:center;gap:8px;margin-bottom:6px;font-size:var(--t-sm);color:var(--vc);}
.st-trkbox>b svg{width:18px;height:18px;}
.st-trkbox .it-row{display:flex;align-items:center;gap:8px;padding:6px 0;border-bottom:1px solid var(--ink-2);}
.st-trkbox .it-row span{flex:1;}
.st-trkbox .it-row.done span{text-decoration:line-through;color:var(--fg-3);}
.st-trkbox .it-row em{font-style:normal;font-weight:800;color:var(--vc);}

/* ---- what the app is for ---- */
.apphead .brand-tag{font-weight:700;color:var(--acc);font-size:13.5px;line-height:1.4;max-width:250px;}
.purpose-how{margin:-6px 0 12px;font-size:var(--t-sm);color:var(--fg-2);line-height:1.5;}
/* ---- tools as tiles, with minutes ---- */
.pr-verb .pr-list,#hardBox,#timeBox{grid-template-columns:1fr 1fr;}
.pr-verb .pr-item,#hardBox .pr-item,#timeBox .pr-item{position:relative;flex-direction:column;align-items:flex-start;gap:6px;padding:12px;min-height:118px;
  border-radius:16px;background:linear-gradient(160deg,color-mix(in srgb,var(--vc) 10%,var(--ink-0)),var(--ink-0) 70%);border-color:color-mix(in srgb,var(--vc) 25%,var(--ink-2));}
.pr-verb .pr-item>svg:first-child,#hardBox .pr-item>svg:first-child,#timeBox .pr-item>svg:first-child{width:34px;height:34px;padding:7px;border-radius:11px;background:color-mix(in srgb,var(--vc) 14%,transparent);box-sizing:border-box;}
.pr-verb .pr-item>svg:last-of-type,#hardBox .pr-item>svg:last-of-type,#timeBox .pr-item>svg:last-of-type{display:none;}
.pr-verb .pr-item b,#hardBox .pr-item b,#timeBox .pr-item b{font-size:14.5px;line-height:1.3;}
.pr-verb .pr-item small,#hardBox .pr-item small,#timeBox .pr-item small{line-height:1.4;}
.pr-min{font-style:normal;font-size:11px;font-weight:800;color:var(--vc,var(--acc));white-space:nowrap;}
.pr-item .pr-min{position:absolute;top:12px;inset-inline-end:12px;}
.pr-game .pr-min{margin-inline-start:4px;opacity:.8;}
.st-ch .pr-min{margin-inline-start:6px;}
.tm-have{display:flex;flex-wrap:wrap;align-items:center;gap:6px;margin:0 0 10px;}
.tm-l{font-weight:800;font-size:var(--t-sm);}
.tm-have .t3chip.on{background:var(--acc);border-color:var(--acc);color:#fff;}
#timeBox{margin:0 0 14px;}
#timeBox[hidden]{display:none;}
.tm-res{grid-column:1/-1;margin:0;font-weight:700;font-size:var(--t-sm);}
/* ---- the tool of the day ---- */
.tod-box{margin:0 0 var(--s3);padding:14px;border-radius:var(--r-card);color:var(--fg);
  background:linear-gradient(150deg,color-mix(in srgb,var(--vc) 20%,var(--ink-1)),var(--ink-1) 75%);border:1.5px solid color-mix(in srgb,var(--vc) 45%,transparent);}
.tod-top{display:flex;align-items:center;justify-content:space-between;margin-bottom:8px;}
.tod-lab{display:inline-flex;align-items:center;gap:6px;font-size:var(--t-xs);font-weight:800;color:var(--vc);text-transform:uppercase;letter-spacing:.03em;}
.tod-lab svg{width:15px;height:15px;}
.tod-main{display:flex;align-items:center;gap:12px;}
.tod-ic{display:grid;place-items:center;flex:none;width:54px;height:54px;border-radius:17px;background:var(--vc);}
.tod-ic svg{width:28px;height:28px;color:#fff;}
.tod-main>div{display:grid;gap:2px;}
.tod-main b{font-size:19px;line-height:1.3;}
.tod-main span{color:var(--fg-2);font-size:var(--t-sm);}
.tod-liked{font-size:var(--t-xs);font-weight:700;color:var(--vc);}
.tod-why{font-size:var(--t-sm);line-height:1.6;margin:10px 0 12px;color:var(--fg);}
.tod-box .btn-primary{background:var(--vc);border-color:var(--vc);}
.tod-box .btn svg{width:16px;height:16px;}
[dir=rtl] .tod-box .btn-primary svg{transform:scaleX(-1);}

/* ---- tools first, games apart ---- */
.pr-lab{font-size:var(--t-xs);font-weight:800;color:var(--fg-2);margin:2px 0 6px;letter-spacing:.02em;}
.pr-gmhero{display:flex;align-items:center;gap:12px;width:100%;margin:0 0 14px;padding:14px 16px;border-radius:18px;text-align:start;cursor:pointer;background:linear-gradient(135deg,#EEE9FA,#FBF1E2);border:1.5px solid #B8A8E0;color:var(--fg);box-shadow:0 2px 8px rgba(91,74,153,.14);}
.pr-gmhero .pr-gmic{font-size:30px;line-height:1;}
.pr-gmhero>span:nth-child(2){flex:1;display:flex;flex-direction:column;gap:2px;}
.pr-gmhero b{font-size:calc(var(--t-body)*1.15);font-weight:800;color:#5B4A99;}
.pr-gmhero small{font-size:var(--t-sm);color:var(--fg-2);font-weight:500;}
.pr-gmhero>svg{color:#6C5BA6;flex:none;}
[dir=rtl] .pr-gmhero>svg{transform:scaleX(-1);}
:root[data-theme="dark"] .pr-gmhero{background:linear-gradient(135deg,#2C2640,#2F2A22);border-color:#5B4A99;}
:root[data-theme="dark"] .pr-gmhero b{color:#C9BDF2;}
.pr-gamebox{margin-top:12px;padding:10px 12px;border-radius:16px;background:linear-gradient(135deg,#EEE9FA,#FBF1E2);border:1px dashed #B8A8E0;}
.pr-gamebox .pr-gl{display:flex;flex-wrap:wrap;align-items:baseline;gap:6px;font-size:var(--t-sm);font-weight:800;color:#5B4A99;margin:0 0 8px;}
.pr-gamebox .pr-gl small{font-weight:500;color:var(--fg-2);font-size:var(--t-xs);}
.pr-gamebox .pr-games{margin:0;}
.pr-gamebox .pr-game{background:rgba(255,255,255,.85);border:1px solid #CFC3EE;border-radius:12px;padding:7px 11px;font-weight:600;box-shadow:0 1px 3px rgba(91,74,153,.12);}
.pr-gamebox .pr-game svg{color:#6C5BA6;}
.st-gamebox{margin-top:20px;padding:12px;border-radius:18px;background:linear-gradient(135deg,#EEE9FA,#FBF1E2);border:1px dashed #B8A8E0;}
.st-gamebox .st-h3{margin-top:2px;color:#5B4A99;}
.st-gcard{border-inline-start-color:#8A74D0;background:rgba(255,255,255,.9);}
.st-gtag{font-size:11px;font-weight:800;color:#5B4A99;background:#E6DEFA;border-radius:var(--r-pill);padding:2px 8px;white-space:nowrap;}
.st-gcard .st-acts .btn-primary{background:#6C5BA6;border-color:#6C5BA6;}
:root[data-theme="dark"] .pr-gamebox,:root[data-theme="dark"] .st-gamebox{background:linear-gradient(135deg,#2C2640,#2F2A22);border-color:#5B4A99;}
:root[data-theme="dark"] .pr-gamebox .pr-game,:root[data-theme="dark"] .st-gcard{background:rgba(255,255,255,.06);}

/* Rubik: the display texts that had a single-weight font get a real weight */
.hero-sub,.pullquote p{font-weight:600;}
.stp .num,.plan .amt,.ringmid .pct,.stat .v{font-weight:700;}

/* ---- step page: tools and games as two groups that open on a tap ---- */
.st-cats{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:6px 0 12px;scroll-margin-top:12px;}
.st-cat{position:relative;display:grid;justify-items:start;gap:3px;padding:14px;border-radius:18px;text-align:start;cursor:pointer;font:inherit;color:var(--fg);
  border:1.5px solid color-mix(in srgb,var(--vc) 40%,transparent);background:linear-gradient(160deg,color-mix(in srgb,var(--vc) 14%,var(--ink-1)),var(--ink-1) 75%);scroll-margin-top:12px;}
.st-cat-g{border-color:#B8A8E0;background:linear-gradient(160deg,#EEE9FA,#FBF1E2);}
.st-cat-ic{font-size:28px;line-height:1;}
.st-cat b{font-size:17px;display:inline-flex;align-items:center;gap:6px;}
.st-cat-n{display:inline-grid;place-items:center;min-width:22px;height:22px;padding:0 6px;border-radius:var(--r-pill);background:var(--vc);color:#fff;font-size:12px;font-weight:800;}
.st-cat-g .st-cat-n{background:#6C5BA6;}
.st-cat small{font-size:var(--t-xs);color:var(--fg-2);line-height:1.35;}
.st-cat-chev{position:absolute;top:14px;inset-inline-end:12px;width:18px;height:18px;color:var(--fg-3);transform:rotate(90deg);transition:transform .2s;}
.st-cat.on .st-cat-chev{transform:rotate(-90deg);}
.st-cat.on{box-shadow:0 4px 14px rgba(0,0,0,.08);}
.st-catbody{margin:0 0 14px;}
.st-catbody[hidden]{display:none;}
.st-catbody.st-gamebox{margin-top:0;}
:root[data-theme="dark"] .st-cat-g{background:linear-gradient(160deg,#2C2640,#2F2A22);}

/* ---- tables: building mode ---- */
.trk-mode{margin:4px 0 12px;}
.trk-mode button[disabled]{opacity:.45;}
.trk-outline{padding:12px 14px;border-radius:14px;background:var(--ink-0);border:1px solid var(--ink-2);margin:0 0 12px;}
.to-title{display:flex;align-items:center;gap:6px;font-size:var(--t-xs);font-weight:800;color:var(--fg-2);margin-bottom:8px;}
.to-title svg{width:15px;height:15px;}
.to-h,.to-r{display:flex;align-items:center;gap:8px;padding:6px 0;}
.to-h{margin-top:6px;padding:8px 10px;border-radius:10px;background:color-mix(in srgb,var(--sc,var(--acc)) 12%,transparent);}
.to-h .trk-rname{font-size:17px;font-weight:800;color:var(--sc,var(--acc));}
.to-r{padding-inline-start:12px;border-bottom:1px dashed var(--ink-2);}
.to-r .trk-rname{font-size:15.5px;}
.to-dot{width:8px;height:8px;border-radius:50%;background:var(--sc,var(--acc));flex:none;}
.to-h .trk-rname,.to-r .trk-rname{flex:1;text-align:start;}
.to-h input,.to-r input{flex:1;font-size:16px;}
.trk-outline .trk-rdel{position:static;opacity:.6;}
.to-empty{margin:4px 0;}
.trk-build{display:grid;gap:6px;margin:0 0 12px;}
.trk-build .mg-lab{margin:6px 0 0;font-size:var(--t-sm);font-weight:800;}
.trk-build .addrow input{font-size:16px;}
.trk-bdone{margin-top:8px;}
.trk-bedit{margin:10px 0 4px;}

/* ---- tables: a small live preview while building ---- */
.trk-prev{padding:10px 12px;border-radius:14px;background:var(--ink-1);border:1px dashed color-mix(in srgb,var(--sc,var(--acc)) 50%,var(--ink-2));margin:0 0 12px;}
.tp-grid{border-collapse:separate;border-spacing:3px;font-size:11px;min-width:100%;}
.tp-grid thead th{font-weight:600;color:var(--fg-3);text-align:center;line-height:1.2;padding:0 1px;}
.tp-grid thead th b{color:var(--fg-2);}
.tp-grid .tp-h th{text-align:start;font-weight:800;font-size:12.5px;color:var(--sc,var(--acc));padding:6px 4px 2px;}
.tp-grid .tp-n{text-align:start;font-weight:600;font-size:12px;max-width:120px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;padding-inline-end:4px;}
.tp-grid td{padding:0;}
.tp-grid td i{display:block;width:18px;height:18px;border-radius:5px;border:1.5px solid color-mix(in srgb,var(--sc,var(--acc)) 45%,var(--ink-2));background:var(--ink-0);}
.tp-grid.month td i{width:12px;height:12px;border-radius:3px;}

.pr-liked{font-style:normal;font-size:11px;font-weight:800;color:#2F6B4F;background:#DDF0E4;border-radius:var(--r-pill);padding:1px 7px;white-space:nowrap;}
.pr-item .pr-liked{align-self:flex-start;}
.st-ch .pr-liked{margin-inline-start:4px;}

/* the site's rate pill, moved into the header: a round star button like help and settings */
.head-acts .kmr-pill{position:static!important;display:grid!important;place-items:center;width:38px;height:38px;padding:0!important;border-radius:50%!important;
  font-size:0!important;background:var(--ink-1)!important;border:1px solid var(--ink-2)!important;box-shadow:none!important;}
.head-acts .kmr-pill span{font-size:19px!important;line-height:1;}

/* ---- the app's colours ---- */
.col-sw{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;margin:4px 0 10px;}
.colsw{display:flex;align-items:center;gap:8px;padding:10px;min-width:0;border-radius:14px;border:2px solid var(--ink-2);background:var(--ink-1);font:inherit;font-weight:700;color:var(--fg);cursor:pointer;}
.colsw i{width:26px;height:26px;border-radius:50%;flex:none;}
.colsw[data-set-accent="sage"] i{background:#3D7B5E;}.colsw[data-set-accent="ocean"] i{background:#2563A8;}.colsw[data-set-accent="plum"] i{background:#7A4FB0;}
.colsw[data-set-accent="bloom"] i{background:#BE1D67;}.colsw[data-set-accent="flame"] i{background:#C2410C;}.colsw[data-set-accent="mint"] i{background:#0F7A5C;}
.colsw.on{border-color:var(--acc);box-shadow:0 0 0 3px var(--acc-dim);}
.col-mode{margin:0;}
.col-mode button.on{background:var(--acc);color:var(--on-acc);}
/* ---- a back button that is easy to see ---- */
.pr-back{display:inline-flex;align-items:center;gap:6px;margin:0 0 var(--s3);padding:9px 16px 9px 12px;border-radius:var(--r-pill);
  border:1.5px solid var(--acc);background:var(--acc-dim);color:var(--acc);font:inherit;font-weight:800;font-size:15px;cursor:pointer;}
[dir=rtl] .pr-back{padding:9px 12px 9px 16px;}
.pr-back svg{width:18px;height:18px;}
/* ---- a tool's explanation stands out ---- */
.tl2-why{font-size:15.5px;line-height:1.65;padding:12px 14px;border-inline-start:4px solid var(--vc,var(--acc));background:color-mix(in srgb,var(--vc,var(--acc)) 12%,transparent);color:var(--fg);}
.tl2-why b{display:block;font-size:var(--t-sm);margin-bottom:2px;}
.tl2-src{display:flex;gap:6px;align-items:flex-start;margin-top:8px;font-size:var(--t-xs);line-height:1.5;color:var(--fg-3);}
.tl2-src .ic{width:14px;height:14px;flex:none;margin-top:2px;}
.wl-card .tl2-src{margin:-4px 0 10px;}
.pz-types + .tl2-src{margin:4px 0 16px;}
.gm-play > .tl2-src{margin-top:14px;}
.path-info .tl2-src{margin:4px 0 10px;}
.st-src .tl2-src{margin:-4px 0 12px;}
.trk-src .tl2-src{margin:var(--s3) 4px 0;}
.tl2-steps{font-size:15px;font-weight:600;}
.tl2-sub{font-size:15px;color:var(--fg);font-weight:600;}
/* ---- what is hard for me: groups that open, the difficulty in front ---- */
.hd-g{display:block;border-inline-start:0;padding:0;margin:0 0 8px;border-radius:14px;background:var(--ink-1);border:1px solid color-mix(in srgb,var(--vc) 30%,var(--ink-2));}
.hd-g>summary{display:flex;align-items:center;gap:8px;padding:11px 14px;cursor:pointer;list-style:none;font-weight:800;color:var(--vc);font-size:16px;}
.hd-g>summary::-webkit-details-marker{display:none;}
.hd-g>summary .hd-n{margin-inline-start:auto;font-size:var(--t-xs);color:var(--fg-3);font-weight:700;}
.hd-g>summary svg{width:16px;height:16px;color:var(--fg-3);transform:rotate(90deg);transition:transform .2s;}
.hd-g[open]>summary svg{transform:rotate(-90deg);}
.hd-chips{display:flex;flex-wrap:wrap;gap:8px;padding:0 12px 12px;}
.hd-g .t3chip{font-size:15.5px;font-weight:700;padding:9px 14px;border-style:solid;border-width:1.5px;background:color-mix(in srgb,var(--vc) 7%,var(--ink-1));}
.pr-hard .hd-g .t3chip.on{background:var(--vc);border-color:var(--vc);color:#fff;}
.hd-for{grid-column:1/-1;margin:0;font-weight:800;font-size:var(--t-sm);}
#hardBox{margin:0 12px 12px;}
/* ---- Today: with a step open, the next-step card steps back ---- */
.nx-card.nx-quiet{padding:10px 12px;box-shadow:none;border-width:1px;opacity:.92;}
.nx-card.nx-quiet .nx-ic{width:34px;height:34px;border-radius:10px;}
.nx-card.nx-quiet .nx-ic svg{width:18px;height:18px;}
.nx-card.nx-quiet .nx-t b{font-size:15px;}
.nx-card.nx-quiet .nx-t span{display:none;}
.nx-card.nx-quiet .nx-go{flex:0 0 auto;padding:7px 14px;font-size:var(--t-sm);}
/* the home screen in my own order */
.home-ord{margin:0 0 var(--s4);}
.ho-open{display:flex;align-items:center;justify-content:center;gap:8px;width:100%;padding:10px;border:1px dashed var(--ink-2);border-radius:var(--r-card);background:none;color:var(--fg-2);font:inherit;font-size:var(--t-sm);font-weight:600;cursor:pointer;}
.ho-open svg{width:16px;height:16px;color:var(--acc);}
.ho-card{padding:var(--s4);border-radius:var(--r-card);background:var(--ink-1);border:1px solid var(--ink-2);}
.ho-t{display:flex;align-items:center;gap:8px;font-size:16px;}
.ho-t svg{width:18px;height:18px;color:var(--acc);}
.ho-s{margin:6px 0 10px;font-size:var(--t-sm);color:var(--fg-2);}
.ho-list{list-style:none;margin:0 0 12px;padding:0;display:grid;gap:6px;}
.ho-list li{display:flex;align-items:center;gap:8px;padding:6px 8px;border-radius:12px;background:var(--bg);}
.ho-n{width:24px;height:24px;flex:none;display:grid;place-items:center;border-radius:50%;background:var(--acc-dim);color:var(--acc);font-weight:700;font-size:var(--t-xs);}
.ho-name{flex:1;font-weight:600;}
.ho-mv{width:40px;height:40px;flex:none;display:grid;place-items:center;border:1px solid var(--ink-2);border-radius:50%;background:var(--ink-1);color:var(--acc);cursor:pointer;}
.ho-mv svg{width:16px;height:16px;}
.ho-up svg{transform:rotate(-90deg);}
.ho-dn svg{transform:rotate(90deg);}
.ho-mv:disabled{opacity:.3;cursor:default;}
/* long words (Любознательность, Menthe next to its swatch) stay inside their grid cell */
.fl-item,.vl-chip,.colsw{min-width:0;}
.fl-item b,.fl-item span,.vl-chip b,.vl-chip i{min-width:0;overflow-wrap:break-word;}
.col-sw .colsw{flex-direction:column;justify-content:center;gap:6px;padding:10px 4px;text-align:center;}
@media (max-width:420px){ html:lang(ru) .vl-group .vl-grid{grid-template-columns:minmax(0,1fr);} }

/* ---- simple first: what is not open yet is not shown (js_simple) ---- */
html.lv-set:not(.lv-day) #noteStrip, html.lv-set:not(.lv-day) #todayBox,
html.lv-set:not(.lv-goals) .tab[data-page="goals"], html.lv-set:not(.lv-trk) .tab[data-page="sheet"],
html.lv-set:not(.lv-all) #visionBox, html.lv-set:not(.lv-tod) #todBox, html.lv-set:not(.lv-all) #dashStats,
html.lv-set:not(.lv-all) #homeOrd, html.lv-set:not(.lv-all) #feelBtn, html.lv-set:not(.lv-all) #eveBox{display:none!important;}
.lv-new:not([hidden]){display:flex;}
.lv-new{gap:12px;align-items:flex-start;margin:0 0 var(--s3);padding:14px 16px;border-radius:var(--r-card);background:var(--ink-1);border:1px solid var(--acc);}
.lv-new .lv-ic{flex:none;display:grid;place-items:center;width:36px;height:36px;border-radius:50%;background:var(--acc);color:var(--on-acc);}
.lv-new .lv-ic svg{width:18px;height:18px;}
.lv-new b{display:block;font-size:var(--t-body);line-height:1.3;}
.lv-new p{margin:4px 0 10px;color:var(--fg-2);font-size:var(--t-sm);line-height:1.45;}
.lv-foot{margin:var(--s5) 0 var(--s3);padding:0 4px;text-align:center;}
.lv-foot p{margin:0 0 8px;color:var(--fg-3);font-size:var(--t-sm);line-height:1.5;text-wrap:balance;}
.lv-all{min-height:44px;padding:0 16px;border:1px solid var(--ink-2);border-radius:999px;background:transparent;color:var(--fg-2);font:inherit;font-size:var(--t-sm);font-weight:600;cursor:pointer;}
.lv-all:focus-visible{outline:2px solid var(--acc);outline-offset:2px;}
.tod-done{display:flex;align-items:center;gap:6px;margin:0 0 10px;color:var(--acc);font-weight:700;font-size:var(--t-sm);}
.tod-done svg{width:16px;height:16px;flex:none;}
/* ---- my practice this week ---- */
.px-box{margin:0 0 var(--s3);padding:14px 16px 16px;border-radius:var(--r-card);background:var(--ink-1);border:2px solid var(--acc);}
.px-top{display:flex;align-items:center;justify-content:space-between;gap:8px;}
.px-lab{display:inline-flex;align-items:center;gap:6px;color:var(--acc);font-weight:700;font-size:var(--t-sm);}
.px-lab svg{width:16px;height:16px;}
.px-x{flex:none;display:grid;place-items:center;width:36px;height:36px;margin:-6px -8px -6px 0;border:0;border-radius:50%;background:transparent;color:var(--fg-3);cursor:pointer;}
[dir="rtl"] .px-x{margin:-6px 0 -6px -8px;}
.px-x svg{width:16px;height:16px;}
.px-name{display:block;margin-top:6px;font-size:1.2rem;line-height:1.25;}
.px-sub{margin:4px 0 0;color:var(--fg-2);font-size:var(--t-sm);line-height:1.45;}
.px-row{display:flex;flex-wrap:wrap;align-items:center;gap:8px 14px;margin-top:12px;}
.px-n{color:var(--fg-3);font-size:var(--t-xs);}
.need-row:not([hidden]){display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin:0 0 var(--s3);}
.need-t{flex:1 0 100%;color:var(--fg-2);font-size:var(--t-sm);}
.need-chip{min-height:44px;padding:8px 14px;border:1px solid var(--ink-3);border-radius:999px;background:var(--ink-1);color:var(--fg);font:inherit;font-size:var(--t-sm);cursor:pointer;}
.need-chip:hover{border-color:var(--acc);}
/* table games: several players on one phone (js_table.py) */
.tb-box{margin-bottom:var(--s4);}
.tb-head{display:grid;gap:2px;margin-bottom:var(--s3);}
.tb-head b{display:flex;align-items:center;gap:8px;font-size:var(--t-h3);}
.tb-head b svg{width:20px;height:20px;color:var(--acc);}
.tb-head small{color:var(--fg-2);font-size:var(--t-sm);}
.tb-games{display:grid;gap:10px;}
.tb-game{display:grid;gap:2px;}
.tb-gic{font-size:24px;}
.tb-kit{display:inline-flex;align-items:center;gap:6px;min-height:44px;padding:0 4px;color:var(--acc);font-size:var(--t-sm);font-weight:600;text-decoration:none;justify-self:start;}
.tb-kit svg{width:16px;height:16px;}
.tb-top{display:flex;align-items:center;justify-content:space-between;gap:10px;margin-bottom:var(--s3);font-size:var(--t-h3);}
.tb-lab{margin:var(--s3) 0 0;font-weight:700;font-size:var(--t-sm);color:var(--fg-2);}
.tb-seg{margin-top:6px;margin-bottom:0;}
.tb-seg.four{grid-template-columns:1fr 1fr;border-radius:22px;}
.tb-seg.four button{border-radius:18px;}
.tb-path.tb-ex b{font-size:var(--t-body);}.tb-path.tb-ex p{font-weight:500;font-size:var(--t-body);}
.tb-mnp .tb-step>span:last-child b,.tb-mnp .tb-step>span:last-child small{display:block;}.tb-mnp .tb-step small{font-weight:400;color:var(--fg-2);font-size:var(--t-sm);margin-top:2px;}
.tb-mnbar{align-items:center;justify-content:space-between;}
.tb-lt{font-size:1.02rem;margin:.9rem 0 .4rem}.tb-case{font-weight:600;line-height:1.5;margin:.2rem 0 .5rem}.tb-defs p{margin-bottom:.45rem}
.tb-about{margin:var(--s3) 0 0;padding:10px 12px;border-radius:var(--r-ctl);background:var(--ink-2);display:grid;gap:6px;font-size:var(--t-sm);line-height:1.45;color:var(--fg-2);}
.tb-about p{margin:0;}
.tb-about b{color:var(--fg);font-weight:700;}
.tb-aboutd{margin-top:var(--s3);}
.tb-aboutd summary{min-height:44px;display:flex;align-items:center;cursor:pointer;font-weight:600;color:var(--fg-2);}
.tb-aboutd .tb-about{margin-top:0;}
.tb-seg.five{grid-template-columns:1fr 1fr;border-radius:22px;}
.tb-seg.five button{border-radius:18px;}
.tb-seg.five button:last-child{grid-column:1/-1;}
.tb-mine{list-style:none;padding:0;margin:0 0 var(--s3);display:grid;gap:6px;}
.tb-mine li{display:grid;grid-template-columns:auto 1fr auto auto;align-items:center;gap:8px;padding:6px 10px;border-radius:var(--r-ctl);background:var(--ink-2);}

.tb-min{display:block;text-align:center;font-size:28px;margin:var(--s2) 0;}
.tb-seg.three{grid-template-columns:repeat(3,1fr);}
.tb-seg button{min-height:44px;font:inherit;font-size:var(--t-sm);font-weight:600;color:var(--fg-2);background:none;cursor:pointer;line-height:1.25;}
.tb-desc{margin:6px 0 0;color:var(--fg-2);font-size:var(--t-sm);}
.tb-desc.bad{color:#B5523B;font-weight:600;}
.tb-pls{display:grid;gap:8px;margin:8px 0;}
.tb-pl{display:flex;align-items:center;gap:8px;}
.tb-pl input{flex:1;min-height:44px;padding:0 12px;border:1.5px solid var(--ink-3);border-radius:var(--r-ctl);background:var(--ink-0);color:var(--fg);font:inherit;}
.tb-team{display:grid;place-items:center;width:28px;height:28px;border-radius:50%;font-weight:800;font-size:var(--t-sm);color:#fff;flex:none;}
.tb-team.t0{background:var(--acc);}.tb-team.t1{background:#B5523B;}
.tb-x{display:grid;place-items:center;width:44px;height:44px;border:0;border-radius:var(--r-ctl);background:var(--ink-2);color:var(--fg-2);cursor:pointer;flex:none;}
.tb-x svg{width:18px;height:18px;}
.tb-add{margin-bottom:var(--s4);min-height:44px;}
.tb-quit{display:block;margin:var(--s4) auto 0;min-height:44px;}
.tb-board{display:flex;flex-wrap:wrap;gap:6px;justify-content:center;margin-bottom:var(--s4);}
.tb-sc,.tb-goal,.tb-clock{padding:6px 12px;border-radius:var(--r-pill);background:var(--ink-2);font-size:var(--t-sm);font-weight:600;}
.tb-sc.on{background:var(--acc-dim);box-shadow:0 0 0 1.5px var(--acc);}
.tb-sc b{margin-inline-start:4px;color:var(--acc);}
.tb-clock{background:var(--acc);color:var(--on-acc);min-width:64px;text-align:center;}
.tb-rhy{display:flex;justify-content:center;gap:4px;list-style:none;margin:0 0 var(--s3);padding:0;}
.tb-rhy li{display:flex;flex-direction:column;align-items:center;gap:1px;min-width:62px;padding:5px 6px;border-radius:12px;opacity:.45;font-size:20px;line-height:1.1;}
.tb-rhy li small{font-size:var(--t-xs);font-weight:700;color:var(--fg-2);}
.tb-rhy li.done{opacity:.75;}
.tb-rhy li.on{opacity:1;background:var(--acc-dim);box-shadow:inset 0 0 0 2px var(--acc);}
.tb-rhy li.on small{color:var(--acc);}
.tb-role{display:flex;align-items:flex-start;gap:10px;margin:0 0 var(--s3);padding:10px 12px;border-radius:14px;background:#FFF4DC;border:1.5px solid #E9C77A;font-size:calc(var(--t-body)*1.08);line-height:1.4;text-align:start;}
.tb-role.all{background:#EAF1FB;border-color:#A9C1E6;}
.tb-role .tb-rw{font-size:22px;line-height:1.1;}
.tb-role b{font-weight:800;}
.tb-card{position:relative;}
.tb-card.sm{flex-direction:row;gap:12px;padding:10px 56px 10px 14px;max-width:none;}
[dir=rtl] .tb-card.sm{padding:10px 14px 10px 56px;}
.tb-card.sm .tb-emo{font-size:36px;}
.tb-card.sm .tb-txt{font-size:17px;text-align:start;}
.tb-card.sm .tb-say{top:50%;transform:translateY(-50%);}
.tb-ansl{display:flex;justify-content:center;align-items:center;gap:8px;margin:0 0 var(--s2);font-size:calc(var(--t-body)*1.15);font-weight:800;}
.tb-ansl span{font-size:26px;}
.tb-say{position:absolute;top:8px;inset-inline-end:8px;width:44px;height:44px;border-radius:50%;border:1.5px solid var(--ink-4);background:var(--ink-0,#fff);font-size:20px;cursor:pointer;}
.tb-bigq{text-align:center;font-size:calc(var(--t-body)*1.35);font-weight:800;margin:var(--s2) 0 0;}
.tb-mid{text-align:center;margin:2px 0 var(--s3);}
.tb-tip{margin:0 0 var(--s2);padding:8px 12px;border-radius:12px;background:#FFF0F3;border:1.5px dashed #E58AA3;color:#8A2947;font-weight:700;text-align:center;animation:tbTip 1.6s ease-in-out infinite;}
@keyframes tbTip{0%,100%{transform:translateY(0)}50%{transform:translateY(3px)}}
@media (prefers-reduced-motion:reduce){.tb-tip{animation:none;}}
.tb-prac{display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap;margin:0 0 var(--s3);padding:8px 12px;border-radius:12px;background:#F1ECFB;border:1.5px solid #C6B7EC;color:#4B3C8A;}
.tb-prac .btn{min-height:44px;}
.tb-pt{text-align:center;font-size:calc(var(--t-body)*1.25);font-weight:800;margin:var(--s3) 0;overflow-wrap:anywhere;}
.tb-ptbox{padding:var(--s4) 0 var(--s2);}
.tb-ptbox .tb-pt{margin:0 0 var(--s2);}
.tb-steps3{list-style:none;margin:0;padding:0;display:grid;gap:6px;}
.tb-steps3 li{display:flex;gap:10px;align-items:center;font-size:var(--t-body);color:var(--fg);}
.tb-steps3 li>span:first-child{flex:none;width:34px;height:34px;border-radius:50%;display:grid;place-items:center;background:var(--ink-0,#fff);font-size:18px;}
.tb-what .tb-role{margin-top:var(--s2);}
:root[data-theme="dark"] .tb-role{background:#3A3322;border-color:#7A6530;}
:root[data-theme="dark"] .tb-role.all{background:#22303F;border-color:#3F5C80;}
:root[data-theme="dark"] .tb-tip{background:#3A2229;border-color:#8A3F55;color:#F2B6C6;}
:root[data-theme="dark"] .tb-prac{background:#2C2640;border-color:#5B4A99;color:#D6CCF5;}
.tb-pass{text-align:center;padding:var(--s4) 0;}
.tb-who{font-size:var(--t-h1);font-weight:800;margin:0 0 var(--s2);line-height:1.2;overflow-wrap:anywhere;}
.tb-pass .btn{margin-top:var(--s4);}
.tb-card{display:flex;flex-direction:column;align-items:center;gap:8px;margin:0 auto var(--s3);padding:var(--s5) var(--s4);max-width:340px;border-radius:var(--r-card);border:1.5px dashed var(--ink-4);background:var(--ink-0);text-align:center;}
.tb-emo{font-size:64px;line-height:1;font-family:"Noto Color Emoji",sans-serif;}
.tb-txt{margin:0;font-size:20px;font-weight:800;line-height:1.35;}
.tb-circ .gm-opt{flex-direction:column;gap:2px;min-height:72px;}
.tb-circ .gm-opt span:first-child{font-size:26px;}
.tb-small{font-weight:500!important;font-size:var(--t-sm);margin:0!important;}
.tb-what{margin-top:var(--s4);}
.tb-q{font-weight:800;font-size:var(--t-h3);text-align:center;margin:var(--s3) 0 var(--s2);}
.tb-hint{margin:0 0 var(--s3);padding:8px 12px;border-radius:var(--r-ctl);background:var(--ink-2);}
.tb-hint summary{cursor:pointer;font-weight:700;color:var(--acc);min-height:32px;display:flex;align-items:center;}
.tb-hint p{margin:6px 0 0;}
.tb-row{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin-top:var(--s3);}
.tb-row .btn{flex:1 1 140px;min-height:44px;}
.tb-row input{flex:1 1 180px;min-height:44px;}
.tb-link{display:block;margin:0 auto var(--s2);min-height:44px;padding:0 12px;border:0;background:none;color:var(--acc);font:inherit;font-weight:600;cursor:pointer;}
.tb-blocks,.tb-steps{display:grid;grid-template-columns:1fr 1fr;gap:8px;}
.tb-block,.tb-step{--c:#888;display:flex;align-items:center;justify-content:center;gap:8px;min-height:60px;padding:10px;border-radius:var(--r-ctl);border:2px solid var(--c);background:color-mix(in srgb,var(--c) 12%,var(--ink-0));color:var(--fg);font:inherit;font-weight:700;line-height:1.3;text-align:center;cursor:pointer;}
.tb-steps{grid-template-columns:1fr;}
.tb-step{justify-content:flex-start;text-align:start;}
.tb-se{font-size:26px;font-family:"Noto Color Emoji",sans-serif;}
.b-bore{--c:#C9821F}.b-fear{--c:#8C5A9E}.b-unclear{--c:#2A8C8C}.b-big{--c:#3B5BA5}.b-tired{--c:#3D7B5E}.b-perfect{--c:#B5523B}
.tb-picked,.tb-pickstep{text-align:center;font-weight:700;margin:0 0 var(--s2);}
.tb-whos{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin:var(--s2) 0 var(--s3);}
.tb-chip{min-height:44px;padding:0 16px;border-radius:var(--r-pill);border:1.5px solid var(--ink-3);background:var(--ink-0);color:var(--fg);font:inherit;font-weight:600;cursor:pointer;}
.tb-chip.on{border-color:var(--acc);background:var(--acc-dim);}
.tb-end{text-align:center;}
.tb-title{font-size:var(--t-h2);font-weight:800;margin:var(--s2) 0 var(--s3);overflow-wrap:anywhere;}
.tb-scores{list-style:none;margin:6px auto var(--s3);padding:0;max-width:320px;display:grid;gap:6px;}
.tb-scores li{display:flex;justify-content:space-between;gap:10px;padding:8px 14px;border-radius:var(--r-ctl);background:var(--ink-2);font-weight:600;}
.tb-scores li:first-child{background:var(--acc-dim);}
.tb-close{color:var(--fg-2);margin:0 0 var(--s4);}
.tb-go{margin:0 0 var(--s4);padding:var(--s4);border-radius:var(--r-card);border:1.5px solid #B5523B;text-align:start;}
.tb-go .tb-q{text-align:start;margin-top:0;color:#B5523B;}
.tb-go input{width:100%;min-height:44px;margin:var(--s3) 0 0;}
.tb-go .tb-whos{justify-content:flex-start;}
.tb-done{font-weight:700;color:var(--ok);margin:var(--s2) 0 0;}
.tb-path{--c:#888;margin:var(--s2) 0 var(--s3);padding:var(--s3) var(--s4);border-radius:var(--r-card);border:2px solid var(--c);background:color-mix(in srgb,var(--c) 10%,var(--ink-0));text-align:center;}
.tb-path b{display:block;color:var(--c);font-size:var(--t-h3);}
.tb-path p{margin:6px 0 0;font-weight:700;font-size:var(--t-h3);line-height:1.4;}
.tb-lenses .gm-opt{--c:var(--ink-4);}
.tb-lenses .gm-opt.best{border-color:var(--c);background:color-mix(in srgb,var(--c) 14%,var(--ink-0));color:var(--ink-9,inherit);opacity:1;}
.tb-three{list-style:none;padding:0;margin:0 0 var(--s3);display:grid;gap:6px;}
.tb-three li{display:flex;align-items:center;gap:10px;padding:10px 12px;border-radius:var(--r-ctl);background:var(--ink-2);font-weight:700;}
.tb-three li span:first-child{font-size:22px;}
.tb-str{text-align:start;}
.tb-str b{display:block;}
.tb-str small{display:block;font-weight:500;color:var(--ink-6,inherit);margin-top:2px;}
.tb-str.on{border-color:var(--acc);background:var(--acc-dim);}
.tb-sent{margin:0 0 var(--s2);padding:var(--s3);border-radius:var(--r-ctl);background:var(--ink-2);font-weight:700;line-height:1.5;}
.tb-wall{list-style:none;padding:0;margin:0 0 var(--s3);display:grid;gap:8px;}
.tb-wall li{display:grid;gap:4px;}
.tb-wall li>span{display:flex;flex-wrap:wrap;gap:6px;}
.tb-wall .tb-chip{min-height:0;padding:4px 10px;font-size:var(--t-sm);cursor:default;}
.tb-quad .gm-opt{flex-direction:column;gap:2px;text-align:center;}
.tb-quad .gm-opt b{display:block;}
.tb-quad .gm-opt small{display:block;font-weight:500;font-size:var(--t-sm);color:var(--ink-6,inherit);}
.tb-quadb{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin:0 0 var(--s3);}
.tb-quadb>div{--c:#888;border:2px solid var(--c);border-radius:var(--r-ctl);padding:8px 10px;background:color-mix(in srgb,var(--c) 8%,var(--ink-0));}
.tb-quadb b{display:block;font-size:var(--t-sm);margin-bottom:4px;}
.tb-quadb ul{margin:0;padding-inline-start:18px;font-size:var(--t-sm);line-height:1.4;}
.tb-quadb small{color:var(--ink-6,inherit);}
.tb-cmp{letter-spacing:2px;font-family:"Noto Color Emoji",var(--f-ui);}
.tb-dot{font-style:normal;color:var(--fg-3);display:inline-block;width:1.1em;text-align:center;}

/* ---- 60 seconds of calm ---- */
.c6-rhy li{min-width:0;flex:1;padding:4px 2px;font-size:18px;}
.c6-rhy li small{font-size:11px;}
.c6-therm{display:flex;gap:6px;justify-content:center;margin:0 0 var(--s3);}
.c6-tv{flex:1;display:flex;flex-direction:column;align-items:center;gap:2px;padding:10px 2px;border-radius:14px;border:2px solid var(--ink-2);background:var(--ink-1);cursor:pointer;font:inherit;color:var(--fg);}
.c6-tv .c6-face{font-size:28px;line-height:1.1;}
.c6-tv b{font-size:18px;}
.c6-tv small{font-size:11.5px;font-weight:700;color:var(--fg-2);text-align:center;line-height:1.2;}
.c6-tv.l1{--c6c:#5BAE7A;} .c6-tv.l2{--c6c:#9BBF4E;} .c6-tv.l3{--c6c:#E0B23A;} .c6-tv.l4{--c6c:#E08A3A;} .c6-tv.l5{--c6c:#D9534F;}
.c6-tv{border-color:color-mix(in srgb,var(--c6c) 40%,transparent);}
.c6-tv.on{background:color-mix(in srgb,var(--c6c) 22%,var(--ink-1));border-color:var(--c6c);transform:scale(1.05);}
.c6-was{text-align:center;color:var(--fg-2);font-weight:700;margin:0 0 var(--s3);}
.c6-sub{margin:var(--s3) 0 var(--s2);}
.c6-sub small{color:var(--fg-2);}
.c6-chips{display:flex;flex-wrap:wrap;gap:6px;justify-content:center;}
.c6 .t3chip,.c6 .gm-quit{min-height:44px;}
.c6 .t3chip{padding:8px 14px;font-size:15px;}
.c6-own{width:100%;margin:0 0 var(--s3);}
.c6-tipw{background:#EAF1FB;border-radius:12px;padding:10px 12px;line-height:1.45;margin:0 0 var(--s3);}
.c6-rand{margin-bottom:var(--s3);}
.c6-grid{display:grid;grid-template-columns:repeat(2,1fr);gap:8px;}
.c6-card{display:flex;flex-direction:column;align-items:center;gap:2px;padding:12px 6px 10px;border-radius:16px;border:2px solid var(--ink-2);background:var(--ink-1);font:inherit;color:var(--fg);cursor:pointer;text-align:center;}
.c6-card .c6-ce{font-size:30px;line-height:1.15;}
.c6-card b{font-size:15px;line-height:1.25;}
.c6-card small{font-size:12px;color:var(--fg-2);}
.c6-card em{font-style:normal;font-size:11.5px;font-weight:800;color:var(--acc);}
.c6-card em.nw{color:#B7791F;}
.c6-card.best{border-color:var(--acc);background:var(--acc-dim);}
.c6-card.tried{opacity:.45;cursor:default;}
.c6-found{text-align:center;color:var(--fg-2);font-size:var(--t-sm);margin:var(--s3) 0 0;}
.c6-ready{text-align:center;padding:var(--s3) var(--s2);border-radius:18px;background:var(--ink-1);border:2px dashed var(--ink-2);margin:0 0 var(--s3);}
.c6-big{font-size:56px;line-height:1.1;display:block;}
.c6-ready h3{margin:6px 0 0;font-size:calc(var(--t-body)*1.3);}
.c6-sense{color:var(--fg-2);font-weight:700;}
.c6-why{text-align:start;line-height:1.5;margin:var(--s3) 0 var(--s2);}
.c6-vt{display:flex;align-items:center;justify-content:center;gap:8px;min-height:44px;margin:0 0 var(--s3);font-weight:700;}
.c6-dohd{display:flex;align-items:center;justify-content:center;gap:8px;font-size:calc(var(--t-body)*1.1);margin:0 0 var(--s2);}
.c6-dohd span{font-size:26px;}
.c6-orbw{height:210px;display:flex;align-items:center;justify-content:center;}
.c6-orb{width:80px;height:80px;border-radius:50%;background:radial-gradient(circle at 40% 35%,#D6F0F4,#7FC1CD);box-shadow:0 0 0 10px rgba(127,193,205,.18);transform:scale(1);transition-property:transform,box-shadow;transition-timing-function:ease-in-out;}
.c6-orb.in{transform:scale(1.9);}
.c6-orb.in2{transform:scale(2.2);box-shadow:0 0 0 14px rgba(127,193,205,.25);}
.c6-orb.out{transform:scale(1);}
.c6-orb.sq{transform:scale(.7);background:radial-gradient(circle at 40% 35%,#FBD9C2,#E59A6B);transition-duration:.6s!important;}
.c6-orb.rel{transform:scale(1.6);}
.c6-orb.still{transform:scale(1.4);animation:c6pulse 4s ease-in-out infinite;}
@keyframes c6pulse{50%{transform:scale(1.55);}}
.c6-prompt{font-size:calc(var(--t-body)*1.25);font-weight:800;text-align:center;line-height:1.4;min-height:3em;margin:var(--s2) 0 var(--s3);}
.c6-left{text-align:center;color:var(--fg-2);font-size:var(--t-sm);margin:-8px 0 var(--s3);}
.c6-scene{display:block;width:100%;height:auto;border-radius:16px;margin:0 0 var(--s2);}
.c6-cl{animation:c6drift 24s ease-in-out infinite alternate;}
.c6-cl.b{animation-duration:32s;}
@keyframes c6drift{to{transform:translateX(60px);}}
.c6-bird{animation:c6fly 18s linear infinite;}
@keyframes c6fly{from{transform:translate(-160px,10px);}to{transform:translate(220px,-10px);}}
.c6-sun{animation:c6pulse2 6s ease-in-out infinite;transform-origin:250px 42px;}
@keyframes c6pulse2{50%{transform:scale(1.08);}}
.c6-steps{display:flex;justify-content:center;gap:8px;list-style:none;padding:0;margin:var(--s2) 0;}
.c6-steps li{width:34px;height:34px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-weight:800;background:var(--ink-2);opacity:.5;}
.c6-steps li.done{opacity:.8;background:var(--acc-dim);}
.c6-steps li.on{opacity:1;background:var(--acc);color:#fff;}
.c6-dots{display:flex;justify-content:center;gap:10px;margin:0 0 var(--s3);}
.c6-dots i{width:22px;height:22px;border-radius:50%;border:2.5px solid var(--acc);}
.c6-dots i.on{background:var(--acc);}
.c6-tapb{font-size:calc(var(--t-body)*1.15);padding:16px;}
.c6-help{background:#FFF4DC;border-radius:12px;padding:8px 10px;}
.c6-endb{text-align:center;}
.c6-from{display:flex;align-items:center;justify-content:center;gap:14px;font-size:30px;margin:var(--s2) 0;}
.c6-from b{font-size:24px;}
.c6-hist{list-style:none;padding:0;margin:0 0 var(--s3);display:flex;flex-direction:column;gap:6px;}
.c6-hrow{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:6px;padding:8px 10px;border-radius:12px;background:var(--ink-1);text-align:start;}
.c6-d{font-weight:800;color:var(--fg-2);}
.c6-d.ok{color:var(--acc);}
.c6-kept{color:var(--acc);font-weight:700;}
.c6-keepb{white-space:normal;max-width:100%;min-height:44px;}
:root[data-theme="dark"] .c6-tipw{background:#1E2A3A;}
:root[data-theme="dark"] .c6-help{background:#3A3120;}
@media (prefers-reduced-motion:reduce){.c6-cl,.c6-bird,.c6-sun,.c6-orb.still{animation:none;}.c6-tv.on{transform:none;}}
"""
