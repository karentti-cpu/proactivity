# Builds the kit page from kit2's head and styles + this kit's script: index.html (preview, #he/#fr/#en) and site/kit/meaning/{,fr/,en/}index.html
import json, os, html, re, sys
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D)
from data import SIT, PATHS, INDIRECT
from texts import T
import texts2   # worked examples and the new rules
sys.path.insert(0,D+'/../mean2'); from ex import EX
k2=open(D+'/../kit2/src.html').read()
head=k2[:k2.index('<div class="pages" id="pages"></div>')]
head=head.replace('</style>',open(D+'/extra.css').read()+'</style>').replace('מה עוצר אותי? ערכה להדפסה','בשביל מה? ערכה להדפסה')
sit={a:[[r[0],r[1],r[2],r[3]] for r in v] for a,v in SIT.items()}
# in the kit: he, fr, en (the texts of data.py are he, fr, en, ru, ar)
paths=[[p[0],p[1],p[2],[p[3][0],p[3][1],p[3][2]],[p[4][0],p[4][1],p[4][2]],[p[5][0],p[5][1],p[5][2]]] for p in PATHS]
js=open(D+'/script.js').read()
for k,v in (('QR_JSON',open(D+'/qr.json').read()),('T_JSON',json.dumps(T,ensure_ascii=False)),('SIT_JSON',json.dumps(sit,ensure_ascii=False)),('PATHS_JSON',json.dumps(paths,ensure_ascii=False)),('IND_JSON',json.dumps(sorted('%s:%d'%x for x in INDIRECT))),('EX_JSON',json.dumps({v:[[x[0],x[1],x[2],x[3]] for x in L] for v,L in EX.items()},ensure_ascii=False))):
    js=js.replace(k,v,1)
s=head+js
open(D+'/src.html','w').write(s)
open(D+'/index.html','w').write(s.replace('  <div class="acts" id="acts" hidden><a class="btn" id="dl" download></a><button type="button" class="btn alt" id="pr"></button></div>\n','').replace("document.getElementById('pr').addEventListener","document.getElementById('pr')?.addEventListener").replace('__ATTR__','').replace('__HEAD__','<title>בשביל מה? ערכה להדפסה</title>\n<meta name="claude:search" content="A printable card game about meaning based on Viktor Frankl\'s three paths (giving, experiencing and loving, choosing an attitude), in Hebrew, French and English: a game board with a meaning tree, path cards, compass cards, 75 situation cards in five versions (adults included), rules and a guide for parents and therapists.">\n<meta name="claude:viewport-fit-sides" content="cover">\n'))
B='https://www.karenmor.com'; BASE='/kit/meaning/'
P={'he':BASE,'fr':BASE+'fr/','en':BASE+'en/'}
H={'he':('בשביל מה? ערכה להדפסה | קארן מור','משחק קלפים להדפסה על משמעות, לפי שלוש הדרכים של ויקטור פרנקל: לתת, לחוות ולאהוב, ולבחור עמדה. 75 מצבים בחמש גרסאות (גם למבוגרים), ומשחק כולם ביחד, בתחרות או בזוגות.','he_IL','rtl'),
   'fr':('Qu’est-ce qui donne du sens ? Kit à imprimer | Karen Mor','Un jeu de cartes à imprimer sur le sens, d’après les trois chemins de Viktor Frankl : donner, vivre et aimer, choisir son attitude. 75 situations en cinq versions (adultes compris), à jouer tous ensemble, en compétition ou en binômes.','fr_FR','ltr'),
   'en':('What gives it meaning? Printable kit | Karen Mor','A printable card game about meaning, based on Viktor Frankl’s three paths: giving, experiencing and loving, choosing an attitude. 75 situations in five versions (adults included), to play all together, competitively or in pairs.','en_GB','ltr')}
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
