# Builds the kit page from kit2's head and styles + this kit's script: index.html (preview, #he/#fr/#en) and site/kit/meaning/{,fr/,en/}index.html
import json, os, html, re, sys
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D)
from data import ST, NAMES, YOUNG, MOM
from texts import T
k2=open(D+'/../kit2/src.html').read()
head=k2[:k2.index('<div class="pages" id="pages"></div>')]
head=head.replace('</style>',open(D+'/extra.css').read()+'</style>').replace('מה עוצר אותי? ערכה להדפסה','ראיתי בך חוזקה: ערכה להדפסה')
# in the kit: he, fr, en (the texts of data.py are he, fr, en, ru, ar)
st=[[s[0],s[1],list(NAMES[s[0]][:3]),[s[2],s[3],s[4]],([list(YOUNG[s[0]][0][:3]),list(YOUNG[s[0]][1][:3])] if s[0] in YOUNG else None)] for s in ST]
mom={a:[[r[0],r[1],r[2],r[3]] for r in v] for a,v in MOM.items()}
js=open(D+'/script.js').read()
for k,v in (('QR_JSON',open(D+'/qr.json').read()),('T_JSON',json.dumps(T,ensure_ascii=False)),('ST_JSON',json.dumps(st,ensure_ascii=False)),('MOM_JSON',json.dumps(mom,ensure_ascii=False))):
    js=js.replace(k,v,1)
s=head+js
open(D+'/src.html','w').write(s)
open(D+'/index.html','w').write(s.replace('  <div class="acts" id="acts" hidden><a class="btn" id="dl" download></a><button type="button" class="btn alt" id="pr"></button></div>\n','').replace("document.getElementById('pr').addEventListener","document.getElementById('pr')?.addEventListener").replace('__ATTR__','').replace('__HEAD__','<title>ראיתי בך חוזקה: ערכה להדפסה</title>\n<meta name="claude:search" content="A printable card game about spotting strengths in each other, based on the 24 character strengths (Peterson and Seligman), in Hebrew, French and English: a strengths wall board, 24 strength cards, my-strengths cards, 75 moment cards in five versions (adults included), rules and a guide for parents and therapists.">\n<meta name="claude:viewport-fit-sides" content="cover">\n'))
B='https://www.karenmor.com'; BASE='/kit/strengths/'
P={'he':BASE,'fr':BASE+'fr/','en':BASE+'en/'}
H={'he':('ראיתי בך חוזקה: ערכה להדפסה | קארן מור','משחק קלפים להדפסה על זיהוי חוזקות, לפי 24 חוזקות האופי של פיטרסון וסליגמן: מחפשים חוזקה אמיתית אצל מי שמולנו, מספרים את הרגע ואומרים אותה בקול. חמש גרסאות (גם למבוגרים), ומשחק כולם ביחד, בתחרות או בזוגות.','he_IL','rtl'),
   'fr':('J’ai vu une force en toi : kit à imprimer | Karen Mor','Un jeu de cartes à imprimer pour repérer les forces, d’après les 24 forces de caractère de Peterson et Seligman : on cherche une vraie force chez la personne en face, on raconte le moment et on la dit à voix haute. Cinq versions, adultes compris, à jouer tous ensemble, en compétition ou en binômes.','fr_FR','ltr'),
   'en':('I spotted a strength in you: printable kit | Karen Mor','A printable card game about spotting strengths, based on Peterson and Seligman’s 24 character strengths: look for a real strength in the person across from you, tell the moment and say it out loud. Five versions (adults included), to play all together, competitively or in pairs.','en_GB','ltr')}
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
