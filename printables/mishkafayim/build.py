# Builds the kit page from kit2's head and styles + this kit's script: index.html (preview, #he/#fr/#en) and site/kit/meaning/{,fr/,en/}index.html
import json, os, html, re, sys
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D)
from data import SIT, GL, Q
from texts import T
k2=open(D+'/../kit2/src.html').read()
head=k2[:k2.index('<div class="pages" id="pages"></div>')]
head=head.replace('</style>',open(D+'/extra.css').read()+'</style>').replace('מה עוצר אותי? ערכה להדפסה','המשקפיים הטובים: ערכה להדפסה')
sit={a:[[r[0],r[1],r[2],r[3]] for r in v] for a,v in SIT.items()}
# in the kit: he, fr, en (the texts of data.py are he, fr, en, ru, ar)
gl=[[g[0],g[1],g[2]]+[[g[i][0],g[i][1],g[i][2]] for i in (3,4,5)] for g in GL]
q=[[x[0],x[1],x[2],x[3]] for x in Q]
js=open(D+'/script.js').read()
for k,v in (('QR_JSON',open(D+'/qr.json').read()),('T_JSON',json.dumps(T,ensure_ascii=False)),('SIT_JSON',json.dumps(sit,ensure_ascii=False)),('GL_JSON',json.dumps(gl,ensure_ascii=False)),('Q_JSON',json.dumps(q,ensure_ascii=False))):
    js=js.replace(k,v,1)
s=head+js
open(D+'/src.html','w').write(s)
open(D+'/index.html','w').write(s.replace('  <div class="acts" id="acts" hidden><a class="btn" id="dl" download></a><button type="button" class="btn alt" id="pr"></button></div>\n','').replace("document.getElementById('pr').addEventListener","document.getElementById('pr')?.addEventListener").replace('__ATTR__','').replace('__HEAD__','<title>המשקפיים הטובים: ערכה להדפסה</title>\n<meta name="claude:search" content="A printable card game about balanced thinking based on Martin Seligman\'s explanatory style, in Hebrew, French and English: a game board with four pairs of glasses and three questions, glasses cards, my-view cards, 75 situation cards in five versions (adults included), rules and a guide for parents and therapists.">\n<meta name="claude:viewport-fit-sides" content="cover">\n'))
B='https://www.karenmor.com'; BASE='/kit/glasses/'
P={'he':BASE,'fr':BASE+'fr/','en':BASE+'en/'}
H={'he':('המשקפיים הטובים: ערכה להדפסה | קארן מור','משחק קלפים להדפסה על חשיבה מאוזנת, לפי מרטין סליגמן: מנחשים דרך אילו משקפיים מסתכלים על תקלה, ואז רואים אותה באיזון. 75 מצבים בחמש גרסאות (גם למבוגרים), ומשחק כולם ביחד, בתחרות או בזוגות.','he_IL','rtl'),
   'fr':('Le regard équilibré : kit à imprimer | Karen Mor','Un jeu de cartes à imprimer sur la pensée équilibrée, d’après Martin Seligman : on devine avec quel regard on voit un contretemps, puis on le voit avec équilibre. 75 situations en cinq versions (adultes compris), à jouer tous ensemble, en compétition ou en binômes.','fr_FR','ltr'),
   'en':('Balanced thinking: printable kit | Karen Mor','A printable card game about balanced thinking, based on Martin Seligman: guess which glasses someone sees a setback through, then see it in balance. 75 situations in five versions (adults included), to play all together, competitively or in pairs.','en_GB','ltr')}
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
