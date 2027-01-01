# Builds the kit page twice from src.html: index.html (the preview page, #he/#fr/#en) and site/kit/stuck/{,fr/,en/}index.html
import json, os, html
D=os.path.dirname(os.path.abspath(__file__))
s=open(D+'/src.html').read().replace('QR_JSON',open(D+'/qr.json').read())
open(D+'/index.html','w').write(s.replace('  <div class="acts" id="acts" hidden><a class="btn" id="dl" download></a><button type="button" class="btn alt" id="pr"></button></div>\n','').replace("document.getElementById('pr').addEventListener","document.getElementById('pr')?.addEventListener").replace('__ATTR__','').replace('__HEAD__','<title>מה עוצר אותי? ערכה להדפסה</title>\n<meta name="claude:search" content="A printable card game about procrastination, in Hebrew, French and English: a game board with six common blocks, fold-over secret cards where each player writes real tasks and what really stops them, 18 small-step cards, 75 task idea cards in five versions (ages 4 to 7, 8 to 12, teens, adults, parent and child), start cards, rules for cooperative, competitive and pairs play, and a guide for parents and therapists.">\n<meta name="claude:viewport-fit-sides" content="cover">\n'))
B='https://www.karenmor.com'; BASE='/kit/stuck/'
P={'he':BASE,'fr':BASE+'fr/','en':BASE+'en/'}
H={'he':('מה עוצר אותי? ערכה להדפסה | קארן מור','משחק קלפים להדפסה על דחיינות: כל אחד כותב בסוד מה באמת עוצר אותו מלהתחיל, השאר מנחשים, ובוחרים צעד קטן שמתאים. פתקים סודיים, 75 רעיונות למשימות בחמש גרסאות (גם למבוגרים), 18 צעדים קטנים, ומשחק כולם ביחד, בתחרות או בזוגות.','he_IL','rtl'),
   'fr':('Qu’est-ce qui me bloque ? Kit à imprimer | Karen Mor','Un jeu de cartes à imprimer sur la procrastination : chacun écrit en secret ce qui l’empêche vraiment de commencer, les autres devinent, et l’on choisit un petit pas adapté. Fiches secrètes, 75 idées de tâches en cinq versions (adultes compris), 18 petits pas, à jouer tous ensemble, en compétition ou en binômes.','fr_FR','ltr'),
   'en':('What’s stopping me? Printable kit | Karen Mor','A printable card game about procrastination: everyone writes in secret what really keeps them from starting, the others guess, and you pick a small step that fits. Secret cards, 75 task ideas in five versions (adults included), 18 small steps, to play all together, competitively or in pairs.','en_GB','ltr')}
for l,(title,desc,loc,d) in H.items():
    a=html.escape
    head=('<title>%s</title>\n<meta name="description" content="%s">\n<link rel="canonical" href="%s%s">\n'%(a(title),a(desc),B,P[l])+
      ''.join('<link rel="alternate" hreflang="%s" href="%s%s">'%(k,B,P[k]) for k in P)+'<link rel="alternate" hreflang="x-default" href="%s%s">\n'%(B,BASE)+
      '<meta property="og:type" content="website"><meta property="og:locale" content="%s"><meta property="og:url" content="%s%s">\n'%(loc,B,P[l])+
      '<meta property="og:title" content="%s"><meta property="og:description" content="%s">\n'%(a(title.split(' | ')[0]),a(desc))+
      '<meta property="og:image" content="%s%sog-%s.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">\n'%(B,BASE,l)+
      '<link rel="icon" href="/proacty/icon-192.png">\n<script src="/analytics.js" data-ga="G-N9T6Z0713F" defer></script>\n')
    t=s.replace('<html lang="he" dir="rtl"__ATTR__>','<html lang="%s" dir="%s" data-def="%s" data-base="%s">'%(l,d,l,BASE)).replace('__HEAD__',head)
    o=D+'/site'+P[l]; os.makedirs(o,exist_ok=True); open(o+'index.html','w').write(t)
print('built')
