# Builds the kit page from kit2's head and styles + this kit's script: index.html (preview, #he/#fr/#en) and site/kit/meaning/{,fr/,en/}index.html
import json, os, html, re, sys
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D)
from data import QT, TASK
from texts import T
import texts2   # the page before the rules
k2=open(D+'/../kit2/src.html').read()
head=k2[:k2.index('<div class="pages" id="pages"></div>')]
head=head.replace('</style>',open(D+'/extra.css').read()+'</style>').replace('מה עוצר אותי? ערכה להדפסה','חשוב או דחוף? ערכה להדפסה')
# in the kit: he, fr, en (the texts of data.py are he, fr, en, ru, ar)
q={k:[list(x[:3]) for x in v] for k,v in QT.items()}
task={a:[[r[0],r[1],r[2],r[3]] for r in v] for a,v in TASK.items()}
js=open(D+'/script.js').read()
for k,v in (('QR_JSON',open(D+'/qr.json').read()),('T_JSON',json.dumps(T,ensure_ascii=False)),('Q_JSON',json.dumps(q,ensure_ascii=False)),('TASK_JSON',json.dumps(task,ensure_ascii=False))):
    js=js.replace(k,v,1)
s=head+js
open(D+'/src.html','w').write(s)
open(D+'/index.html','w').write(s.replace('  <div class="acts" id="acts" hidden><a class="btn" id="dl" download></a><button type="button" class="btn alt" id="pr"></button></div>\n','').replace("document.getElementById('pr').addEventListener","document.getElementById('pr')?.addEventListener").replace('__ATTR__','').replace('__HEAD__','<title>חשוב או דחוף? ערכה להדפסה</title>\n<meta name="claude:search" content="A printable card game about planning based on Stephen Covey\'s time-management matrix, in Hebrew, French and English: a board with four squares, 75 task cards in five versions (adults included), square cards for guessing, when-exactly cards, rules and a guide for parents and therapists.">\n<meta name="claude:viewport-fit-sides" content="cover">\n'))
B='https://www.karenmor.com'; BASE='/kit/urgent/'
P={'he':BASE,'fr':BASE+'fr/','en':BASE+'en/'}
H={'he':('חשוב או דחוף? ערכה להדפסה | קארן מור','משחק קלפים להדפסה על תכנון, לפי מטריצת הזמן של סטיבן קובי: מבחינים בין חשוב לדחוף, מנחשים מה חשוב לכל אחד, ומחליטים מתי בדיוק. חמש גרסאות (גם למבוגרים), ומשחק כולם ביחד, בתחרות או בזוגות.','he_IL','rtl'),
   'fr':('Important ou urgent ? Kit à imprimer | Karen Mor','Un jeu de cartes à imprimer pour apprendre à planifier, d’après la matrice du temps de Stephen Covey : distinguer l’important de l’urgent, deviner ce qui compte pour chacun et décider quand exactement. Cinq versions, adultes compris, à jouer tous ensemble, en compétition ou en binômes.','fr_FR','ltr'),
   'en':('Important or urgent? Printable kit | Karen Mor','A printable card game about planning, based on Stephen Covey’s time-management matrix: tell important from urgent, guess what matters to each player and decide exactly when. Five versions (adults included), to play all together, competitively or in pairs.','en_GB','ltr')}
for l,(title,desc,loc,d) in H.items():
    a=html.escape
    hd=('<title>%s</title>\n<meta name="description" content="%s">\n<link rel="canonical" href="%s%s">\n'%(a(title),a(desc),B,P[l])+
      ''.join('<link rel="alternate" hreflang="%s" href="%s%s">'%(k,B,P[k]) for k in P)+'<link rel="alternate" hreflang="x-default" href="%s%s">\n'%(B,BASE)+
      '<meta property="og:type" content="website"><meta property="og:locale" content="%s"><meta property="og:url" content="%s%s">\n'%(loc,B,P[l])+
      '<meta property="og:title" content="%s"><meta property="og:description" content="%s">\n'%(a(title.split(' | ')[0]),a(desc))+
      '<meta property="og:image" content="%s%sog-%s.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">\n'%(B,BASE,l)+
      '<link rel="icon" href="/proacty/icon-192.png">\n<script src="/analytics.js" data-ga="G-N9T6Z0713F" defer></script>\n')
    t=s.replace('<html lang="he" dir="rtl"__ATTR__>','<html lang="%s" dir="%s" data-def="%s" data-base="%s">'%(l,d,l,BASE)).replace('__HEAD__',hd).replace('<a class="btn" id="dl" download></a>','<a class="btn" id="dl"></a>')
    o=D+'/site'+P[l]; os.makedirs(o,exist_ok=True); open(o+'index.html','w').write(t)
print('built')
