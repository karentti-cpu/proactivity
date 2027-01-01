import sys; sys.path.insert(0,'.'); from data import SIT, GL, Q, N
T='/home/user/proactivity/tools/i18n_table.py'
out={}
def row(k,he,en,fr,ru,ar): out[k]=(he,en,fr,ru,ar)
for a,v in SIT.items():
    for i,r in enumerate(v): row('tb.gl.%s.%d'%(a,i+1), r[1], r[3], r[2], r[4], r[5])
for key,emo,col,name,d,ex in GL:
    for suf,x in (('',name),('.d',d),('.ex',ex)): row('tb.gl.g.'+key+suf, x[0], x[2], x[1], x[3], x[4])
for j,q in enumerate(Q): row('tb.gl.q.%d'%(j+1), q[1], q[3], q[2], q[4], q[5])
U=[
('tb.gl.s','מנחשים דרך אילו משקפיים, ואז רואים את המצב באיזון','Guess the glasses, then see it in balance','Deviner le regard, puis voir la situation avec équilibre','Угадать очки, а потом увидеть всё взвешенно','نخمّن النظارة، ثم نرى الموقف بتوازن'),
('tb.gl.peek','המשקפיים של {n}: שאר השחקנים לא מסתכלים 🙈','{n}’s glasses: everyone else looks away 🙈','Le regard de {n}'+N+': les autres ne regardent pas 🙈','Очки для {n}: остальные не смотрят 🙈','نظارة {n}: الباقون لا ينظرون 🙈'),
('tb.gl.peekb','👀 להציץ','👀 Peek','👀 Regarder en secret','👀 Подсмотреть','👀 إلقاء نظرة'),
('tb.gl.say','מה המחשבה על המצב דרך המשקפיים האלה? אומרים אותה בקול, והאחרים ינחשו.','What’s the thought about this through these glasses? Say it out loud, and the others guess.','Quelle pensée sur cette situation, avec ce regard'+N+'? On la dit à voix haute, et les autres devinent.','Какая мысль об этом — через эти очки? Скажи её вслух, а остальные угадают.','ما الفكرة عن هذا الموقف من خلال هذه النظارة؟ نقولها بصوت عالٍ، والآخرون يخمّنون.'),
('tb.gl.hide','🙈 להסתיר, ולהגיד בקול','🙈 Hide it, then say it','🙈 Cacher, puis le dire','🙈 Спрятать и сказать','🙈 إخفاء، ثم القول بصوت عالٍ'),
('tb.gl.guess','כולם מנחשים: אילו משקפיים? בספירה עד שלוש, מצביעים על המסך.','Everyone guesses: which glasses? On three, point at the screen.','Tout le monde devine'+N+': quel regard'+N+'? À trois, on montre l’écran du doigt.','Все угадывают: какие очки? На счёт три показываем на экран.','الجميع يخمّنون: أيّ نظارة؟ عند العدّ إلى ثلاثة، نشير إلى الشاشة.'),
('tb.gl.reveal','לגלות','Reveal','Révéler','Открыть','كشف'),
('tb.gl.good','ועכשיו כולם יחד, דרך המשקפיים הטובים:','Now everyone together, with balanced thinking:','Et maintenant tous ensemble, avec un regard équilibré'+N+':','А теперь все вместе — взвешенным взглядом:','والآن جميعًا معًا، بنظرة متوازنة:'),
('tb.gl.good2','אלה כבר היו המשקפיים הטובים 👓 מה עוד אפשר להוסיף?','That was already balanced thinking 👓 What else could we add?','C’était déjà le regard équilibré 👓 Qu’est-ce qu’on peut ajouter'+N+'?','Это и был взвешенный взгляд 👓 Что ещё можно добавить?','كانت هذه هي النظرة المتوازنة 👓 ماذا يمكن أن نضيف؟'),
('tb.gl.said','👓 אמרנו','👓 We said it','👓 C’est dit','👓 Сказали','👓 قلناها'),
('tb.gl.edit','✏️ משהו שקרה לנו באמת','✏️ Something that really happened to us','✏️ Une situation vécue','✏️ То, что было с нами на самом деле','✏️ شيء حدث لنا فعلًا'),
('tb.gl.editph','מה קרה?','What happened?','Que s’est-il passé'+N+'?','Что случилось?','ماذا حدث؟'),
('tb.gl.board','👓 {n} מתוך {g} מחשבות מאוזנות','👓 {n} of {g} balanced thoughts','👓 {n} pensées équilibrées sur {g}','👓 {n} из {g} взвешенных мыслей','👓 {n} من {g} أفكار متوازنة'),
('tb.gl.co.d','קבוצה אחת אוספת {g} מחשבות מאוזנות. בלי שעון.','One team collects {g} balanced thoughts. No timer.','Une seule équipe rassemble {g} pensées équilibrées. Sans minuteur.','Одна команда собирает {g} взвешенных мыслей. Без таймера.','فريق واحد يجمع {g} أفكار متوازنة. بلا مؤقّت.'),
('tb.gl.solo.d','ניחוש נכון שווה נקודה, וגם מי שאמר מקבל נקודה אם מישהו ניחש. הראשון ל־7 מנצח.','A right guess scores a point, and so does the speaker if someone guessed it. First to 7 wins.','Une bonne réponse rapporte un point, et celui qui a parlé en gagne un si quelqu’un a deviné. Le premier à 7 gagne.','Верная догадка приносит очко, и говорящему тоже, если кто-то угадал. Побеждает первый, кто наберёт 7.','التخمين الصحيح يعطي نقطة، ومن تكلّم يأخذ نقطة أيضًا إذا خمّن أحدهم. يفوز أول من يصل إلى 7.'),
('tb.gl.pair.d','זוג מול זוג. ניחוש נכון של השותף שווה 2. צריך 4 או 6 שחקנים.','Pair against pair. A right guess by the partner is worth 2. You need 4 or 6 players.','Binôme contre binôme. La bonne réponse du partenaire vaut 2. Il faut 4 ou 6 joueurs.','Пара против пары. Верная догадка напарника — 2 очка. Нужно 4 или 6 игроков.','زوج ضدّ زوج. تخمين الشريك الصحيح يساوي 2. نحتاج 4 أو 6 لاعبين.'),
('tb.gl.end','בחיים לא צריך לנחש: אפשר לעצור ולשאול מה קשה, מה בכל זאת טוב, ומה אפשר לעשות.','In real life there’s no guessing: we can stop and ask what’s hard, what’s still good, and what we can do.','Dans la vraie vie, pas besoin de deviner'+N+': on peut s’arrêter et se demander ce qui est difficile, ce qui va quand même bien, et ce qu’on peut faire.','В жизни угадывать не нужно: можно остановиться и спросить, что трудно, что всё-таки хорошо и что можно сделать.','في الحياة لا حاجة للتخمين: يمكن أن نتوقّف ونسأل ما الصعب، وما الجيد رغم ذلك، وماذا يمكن أن نفعل.'),
('tb.gl.go.t','👣 צעד קטן, דרך המשקפיים הטובים','👣 One small step, with balanced thinking','👣 Un petit pas, avec un regard équilibré','👣 Маленький шаг — взвешенным взглядом','👣 خطوة صغيرة، بنظرة متوازنة'),
('tb.gl.go.s','משהו שקרה באמת, ומה אפשר לעשות, ישר להיום שלי.','Something that really happened, and what I can do about it, straight into My day.','Une situation vécue, et ce que je peux faire, directement dans Ma journée.','Что-то, что случилось на самом деле, и что можно сделать, — сразу в «Мой день».','شيء حدث فعلًا، وما يمكنني فعله، مباشرة إلى «يومي».'),
('tb.gl.go.ph','מה אפשר לעשות?','What can I do?','Qu’est-ce que je peux faire'+N+'?','Что я могу сделать?','ماذا يمكنني أن أفعل؟'),
]
for r in U: row(*r)
for k,v in out.items(): assert len(v)==5 and all(x and x.strip() for x in v),k
s=open(T).read(); assert s.rstrip().endswith('}')
s='\n'.join(l for l in s.split('\n') if not l.startswith("'tb.gl."))
add=''.join('%r: (%s),\n'%(k,', '.join(repr(x) for x in v)) for k,v in out.items())
s=s.rstrip()[:-1]+add+'}\n'
s=s.replace('and "What gives it meaning?" (Frankl) for several players','"What gives it meaning?" (Frankl) and "Balanced thinking" (Seligman) for several players',1)
open(T,'w').write(s); print(len(out),'keys added')
