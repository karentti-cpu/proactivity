import sys; sys.path.insert(0,'.'); from data import ST, YOUNG, MOM, N
T='/home/user/proactivity/tools/i18n_table.py'
out={}
def row(k,he,en,fr,ru,ar): out[k]=(he,en,fr,ru,ar)
for s in ST: row('tb.sp.s.'+s[0], s[2], s[4], s[3], s[5], s[6])
for k,(nm,ln) in YOUNG.items():
    row('tb.sp.s.%s.y'%k, nm[0], nm[2], nm[1], nm[3], nm[4]); row('tb.sp.s.%s.yl'%k, ln[0], ln[2], ln[1], ln[3], ln[4])
for a,v in MOM.items():
    for i,r in enumerate(v): row('tb.sp.m.%s.%d'%(a,i+1), r[1], r[3], r[2], r[4], r[5])
U=[
('tb.sp.t','ראיתי בך חוזקה','I spotted a strength in you','J’ai vu une force en toi','Я вижу твою сильную сторону','رأيتُ فيك نقطة قوّة'),
('tb.sp.sub','מזהים חוזקות אחד אצל השני, ואומרים אותן בקול','Spot strengths in each other, and say them out loud','Repérer les forces des uns et des autres, et les dire à voix haute','Замечать сильные стороны друг друга и говорить о них вслух','نكتشف نقاط القوّة لدى بعضنا، ونقولها بصوت عالٍ'),
('tb.sp.for','חוזקה בשביל {r}','A strength for {r}','Une force pour {r}','Сильная сторона для: {r}','نقطة قوّة لـ{r}'),
('tb.sp.peek','הטלפון אצל {n}: שאר השחקנים לא מסתכלים 🙈','{n} holds the phone: everyone else looks away 🙈','Le téléphone est à {n}'+N+': les autres ne regardent pas 🙈','Телефон у {n}: остальные не смотрят 🙈','الهاتف مع {n}: الباقون لا ينظرون 🙈'),
('tb.sp.pick','איזו מהחוזקות האלה ראית באמת אצל {r}?','Which of these strengths have you really seen in {r}?','Laquelle de ces forces as-tu vraiment vue chez {r}'+N+'?','{r}: какую из этих сильных сторон ты правда видишь?','أيّ نقطة قوّة من هذه رأيتها فعلًا عند {r}؟'),
('tb.sp.other','3 אחרות','3 others','3 autres','Другие 3','3 أخرى'),
('tb.sp.moment','💡 אין דוגמה? איפה לחפש','💡 No example? Where to look','💡 Pas d’exemple'+N+'? Où chercher','💡 Нет примера? Где искать','💡 لا مثال؟ أين نبحث'),
('tb.sp.tell','עכשיו מספרים את הרגע, בלי לומר את שם החוזקה: „אני זוכר/ת כש...”','Now tell the moment, without naming the strength: “I remember when you…”','Maintenant, raconte le moment sans nommer la force'+N+': «'+N+'Je me souviens quand tu…'+N+'»','Теперь расскажи о моменте, не называя сильную сторону: «Я помню, как ты…»','الآن نروي اللحظة دون ذكر اسم نقطة القوّة: «أتذكّر عندما…»'),
('tb.sp.hide','🙈 להסתיר, ולספר','🙈 Hide it, then tell','🙈 Cacher, puis raconter','🙈 Спрятать и рассказать','🙈 إخفاء، ثم الرواية'),
('tb.sp.guess','כולם מנחשים: איזו חוזקה? בספירה עד שלוש, מצביעים על המסך.','Everyone guesses: which strength? On three, point at the screen.','Tout le monde devine'+N+': quelle force'+N+'? À trois, on montre l’écran du doigt.','Все угадывают: какая сильная сторона? На счёт три показываем на экран.','الجميع يخمّنون: أيّ نقطة قوّة؟ عند العدّ إلى ثلاثة، نشير إلى الشاشة.'),
('tb.sp.say','עכשיו המשפט המלא:','Now the full sentence:','Maintenant, la phrase entière'+N+':','Теперь вся фраза:','الآن الجملة كاملة:'),
('tb.sp.sent','„החוזקה שלך: {s}. ראיתי אותה כש___, וזה חשוב לי כי ___.”','“Your strength: {s}. I saw it when ___, and it matters to me because ___.”','«'+N+'Ta force'+N+': {s}. Je l’ai vue quand ___, et ça compte pour moi parce que ___.'+N+'»','«Твоя сильная сторона — {s}. Это было видно, когда ___, и для меня это важно, потому что ___.»','«نقطة قوّتك: {s}. رأيتها عندما ___، وهذا يهمّني لأنّ ___.»'),
('tb.sp.thanks','ו{r} עונה רק: „תודה” 🙏','And {r} just answers: “Thank you” 🙏','Et {r} répond simplement'+N+': «'+N+'Merci'+N+'» 🙏','А {r} отвечает просто: «Спасибо» 🙏','والردّ من {r}: «شكرًا» فقط 🙏'),
('tb.sp.given','💪 החוזקה נמסרה','💪 Strength given','💪 Force offerte','💪 Подарено','💪 تمّ الإهداء'),
('tb.sp.board','💪 קיר החוזקות: {n} מתוך {g}','💪 Strengths wall: {n} of {g}','💪 Le mur des forces'+N+': {n} sur {g}','💪 Стена сильных сторон: {n} из {g}','💪 جدار نقاط القوّة: {n} من {g}'),
('tb.sp.co.d','קבוצה אחת ממלאת קיר חוזקות: {k} חוזקות לכל שחקן. בלי שעון.','One team fills a strengths wall: {k} strengths for each player. No timer.','Une seule équipe remplit le mur des forces'+N+': {k} forces pour chaque joueur. Sans minuteur.','Одна команда заполняет стену: по {k} сильные стороны каждому. Без таймера.','فريق واحد يملأ جدار نقاط القوّة: {k} لكلّ لاعب. بلا مؤقّت.'),
('tb.sp.solo.d','ניחוש נכון שווה נקודה, וגם מי שסיפר מקבל נקודה אם מישהו ניחש. כולם מקבלים אותו מספר חוזקות. הראשון ל־7 מנצח.','A right guess scores a point, and so does the teller if someone guessed it. Everyone receives the same number of strengths. First to 7 wins.','Une bonne réponse rapporte un point, et celui qui a raconté en gagne un si quelqu’un a deviné. Chacun reçoit autant de forces. Le premier à 7 gagne.','Верная догадка приносит очко, и рассказчику тоже, если кто-то угадал. Все получают поровну. Побеждает первый, кто наберёт 7.','التخمين الصحيح يعطي نقطة، ومن روى يأخذ نقطة أيضًا إذا خمّن أحدهم. الجميع يحصلون على العدد نفسه من نقاط القوّة. يفوز أول من يصل إلى 7.'),
('tb.sp.pair.d','זוג מול זוג. ניחוש נכון של השותף שווה 2. צריך 4 או 6 שחקנים.','Pair against pair. A right guess by the partner is worth 2. You need 4 or 6 players.','Binôme contre binôme. La bonne réponse du partenaire vaut 2. Il faut 4 ou 6 joueurs.','Пара против пары. Верная догадка напарника — 2 очка. Нужно 4 или 6 игроков.','زوج ضدّ زوج. تخمين الشريك الصحيح يساوي 2. نحتاج 4 أو 6 لاعبين.'),
('tb.sp.end','חוזקה שרואים ואומרים בקול, גדלה. אפשר לחפש אותה גם מחר, בבית.','A strength that is seen and said out loud grows. Look for it tomorrow too, at home.','Une force qu’on remarque et qu’on dit à voix haute grandit. On peut la chercher aussi demain, à la maison.','Сильная сторона, которую заметили и назвали вслух, растёт. Её можно искать и завтра, дома.','نقطة القوّة التي نلاحظها ونقولها بصوت عالٍ تكبر. يمكن البحث عنها غدًا أيضًا، في البيت.'),
('tb.sp.wall','קיר החוזקות','The strengths wall','Le mur des forces','Стена сильных сторон','جدار نقاط القوّة'),
('tb.sp.go.t','💪 החוזקה שלי לשבוע','💪 My strength for this week','💪 Ma force pour la semaine','💪 Моя сильная сторона на неделю','💪 نقطة قوّتي لهذا الأسبوع'),
('tb.sp.go.s','בוחרים אחת מהחוזקות של {n}, ודרך קטנה להשתמש בה, ישר להיום שלי.','Pick one of {n}’s strengths and a small way to use it, straight into My day.','Choisir une des forces de {n} et une petite façon de l’utiliser, directement dans Ma journée.','Выбери одну из сильных сторон ({n}) и маленький способ её проявить — сразу в «Мой день».','نختار إحدى نقاط قوّة {n} وطريقة صغيرة لاستخدامها، مباشرة إلى «يومي».'),
('tb.sp.go.ph','איך אשתמש בה?','How will I use it?','Comment vais-je l’utiliser'+N+'?','Как я её проявлю?','كيف سأستخدمها؟'),
]
for r in U: row(*r)
for k,v in out.items(): assert len(v)==5 and all(x and x.strip() for x in v),k
s=open(T).read(); assert s.rstrip().endswith('}')
s='\n'.join(l for l in s.split('\n') if not l.startswith("'tb.sp."))
add=''.join('%r: (%s),\n'%(k,', '.join(repr(x) for x in v)) for k,v in out.items())
s=s.rstrip()[:-1]+add+'}\n'
s=s.replace('and "Balanced thinking" (Seligman) for several players','"Balanced thinking" (Seligman) and "I spotted a strength in you" (VIA strengths) for several players',1)
open(T,'w').write(s); print(len(out),'keys added')
