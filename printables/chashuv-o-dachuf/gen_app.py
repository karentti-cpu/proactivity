import sys; sys.path.insert(0,'.'); from data import Q, QT, TASK, N
T='/home/user/proactivity/tools/i18n_table.py'
out={}
def row(k,he,en,fr,ru,ar): out[k]=(he,en,fr,ru,ar)
for k,(nm,d,y,tip) in QT.items():
    for suf,x in (('',nm),('.d',d),('.y',y),('.tip',tip)): row('tb.ur.q.'+k+suf, x[0], x[2], x[1], x[3], x[4])
for a,v in TASK.items():
    for i,r in enumerate(v): row('tb.ur.%s.%d'%(a,i+1), r[1], r[3], r[2], r[4], r[5])
U=[
('tb.ur.t','חשוב או דחוף?','Important or urgent?','Important ou urgent'+N+'?','Важно или срочно?','مهمّ أم عاجل؟'),
('tb.ur.s','מחליטים מה קודם, ומתכננים מתי','Decide what comes first, and plan when','Décider ce qui passe en premier, et planifier quand','Решаем, что сначала, и планируем когда','نقرّر ما يأتي أولًا، ونخطّط متى'),
('tb.ur.place','איפה המשימה הזאת אצלך? בוחרים בסוד.','Where does this task sit for you? Choose in secret.','Où se place cette tâche pour toi'+N+'? Choisis en secret.','Куда эта задача попадает у тебя? Выбери тайно.','أين تقع هذه المهمّة عندك؟ اختر سرًّا.'),
('tb.ur.guess','כולם מנחשים: איפה המשימה אצל {n}? בספירה עד שלוש, מצביעים על המסך.','Everyone guesses: where does it sit for {n}? On three, point at the screen.','Tout le monde devine'+N+': où se place-t-elle pour {n}'+N+'? À trois, on montre l’écran du doigt.','Все угадывают: куда эта задача попала у игрока {n}? На счёт три показываем на экран.','الجميع يخمّنون: أين تقع عند {n}؟ عند العدّ إلى ثلاثة، نشير إلى الشاشة.'),
('tb.ur.why','במשפט אחד, {n}: למה דווקא שם?','In one sentence, {n}: why there?','En une phrase, {n}'+N+': pourquoi là'+N+'?','{n}, одной фразой: почему именно туда?','بجملة واحدة يا {n}: لماذا هناك بالذات؟'),
('tb.ur.edit','✏️ לכתוב משימה אמיתית שלי','✏️ Write a real task of mine','✏️ Écrire une vraie tâche à moi','✏️ Написать свою настоящую задачу','✏️ أكتب مهمّة حقيقية لي'),
('tb.ur.editph','המשימה שלי','My task','Ma tâche','Моя задача','مهمّتي'),
('tb.ur.when.t','📅 מתי בדיוק?','📅 When exactly?','📅 Quand exactement'+N+'?','📅 Когда именно?','📅 متى بالضبط؟'),
('tb.ur.when.s','יום, שעה ומקום. כשמחליטים מראש מתי ואיפה, הרבה יותר קל להתחיל.','A day, a time and a place. Deciding when and where in advance makes starting much easier.','Un jour, une heure et un lieu. Décider à l’avance quand et où rend le début bien plus facile.','День, время и место. Когда заранее решаешь, когда и где, начать гораздо легче.','يوم وساعة ومكان. عندما نقرّر مسبقًا متى وأين، يصبح البدء أسهل بكثير.'),
('tb.ur.when.ph','למשל: ביום שלישי בחמש, ליד השולחן','e.g. Tuesday at five, at my desk','par ex. mardi à 17'+N+'h, à mon bureau','например: во вторник в пять, за столом','مثلًا: يوم الثلاثاء في الخامسة، على مكتبي'),
('tb.ur.w.next','בשבוع הבא'.replace('ع','ו'),'Next week','La semaine prochaine','На следующей неделе','الأسبوع القادم'),
('tb.ur.planned','📅 מתוכנן','📅 Planned','📅 C’est planifié','📅 Запланировано','📅 تمّ التخطيط'),
('tb.ur.board','🗂️ הלוח: {n} מתוך {g}','🗂️ The board: {n} of {g}','🗂️ Le tableau'+N+': {n} sur {g}','🗂️ Доска: {n} из {g}','🗂️ اللوح: {n} من {g}'),
('tb.ur.co.d','קבוצה אחת ממלאת את הלוח ב־{g} משימות, ולכל משימה חשובה ולא דחופה מחליטים מתי. בלי שעון.','One team fills the board with {g} tasks, and decides when for every important, not urgent one. No timer.','Une seule équipe remplit le tableau avec {g} tâches, et pour chaque tâche importante mais pas urgente, on décide quand. Sans minuteur.','Одна команда заполняет доску: {g} задач, и для каждой важной, но не срочной решаем, когда. Без таймера.','فريق واحد يملأ اللوح بـ{g} مهامّ، ولكلّ مهمّة غير عاجلة لكنّها مهمّة نحدّد متى. بلا مؤقّت.'),
('tb.ur.solo.d','ניחוש נכון שווה נקודה, ומי שבתור מקבל נקודה אם מישהו ניחש. הראשון ל־7 מנצח.','A right guess scores a point, and the player whose turn it is scores one if someone guessed. First to 7 wins.','Une bonne réponse rapporte un point, et le joueur dont c’est le tour en gagne un si quelqu’un a deviné. Le premier à 7 gagne.','Верная догадка приносит очко, и игроку, чей ход, тоже, если кто-то угадал. Побеждает первый, кто наберёт 7.','التخمين الصحيح يعطي نقطة، ومن عليه الدور يأخذ نقطة إذا خمّن أحدهم. يفوز أول من يصل إلى 7.'),
('tb.ur.pair.d','זוג מול זוג. ניחוש נכון של השותף שווה 2. צריך 4 או 6 שחקנים.','Pair against pair. A right guess by the partner is worth 2. You need 4 or 6 players.','Binôme contre binôme. La bonne réponse du partenaire vaut 2. Il faut 4 ou 6 joueurs.','Пара против пары. Верная догадка напарника — 2 очка. Нужно 4 или 6 игроков.','زوج ضدّ زوج. تخمين الشريك الصحيح يساوي 2. نحتاج 4 أو 6 لاعبين.'),
('tb.ur.end','אין ריבוע נכון: יש מה שחשוב לך. את החשוב שלא דחוף כדאי לשים ביומן, לפני שהדחוף תופס את המקום.','There’s no right square: there’s what matters to you. Put the important, not urgent things in your diary before the urgent ones take their place.','Il n’y a pas de bonne case'+N+': il y a ce qui compte pour toi. L’important qui n’est pas urgent, on le met dans l’agenda avant que l’urgent prenne sa place.','Правильного квадрата нет: есть то, что важно тебе. Важное, но не срочное, стоит вписать в календарь, пока срочное не заняло его место.','لا يوجد مربّع صحيح: هناك ما يهمّك. المهمّ غير العاجل نضعه في المفكّرة قبل أن يأخذ العاجل مكانه.'),
('tb.ur.ours','הלוח שלנו','Our board','Notre tableau','Наша доска','لوحنا'),
('tb.ur.go.t','📅 משהו חשוב שלי, שלא דחוף','📅 Something important of mine, not urgent','📅 Quelque chose d’important pour moi, sans urgence','📅 Моё важное, но не срочное','📅 شيء مهمّ لي، غير عاجل'),
('tb.ur.go.s','דבר אחד שחשוב לך ואין לו דדליין, ומתי בדיוק, ישר להיום שלי.','One thing that matters to you and has no deadline, and exactly when, straight into My day.','Une chose qui compte pour toi et qui n’a pas d’échéance, et quand exactement, directement dans Ma journée.','Одно дело, которое важно тебе и у которого нет срока, и когда именно — сразу в «Мой день».','شيء واحد يهمّك وليس له موعد نهائي، ومتى بالضبط، مباشرة إلى «يومي».'),
('tb.ur.go.ph','מה חשוב לי?','What matters to me?','Qu’est-ce qui compte pour moi'+N+'?','Что для меня важно?','ما الذي يهمّني؟'),
]
for r in U: row(*r)
for k,v in out.items(): assert len(v)==5 and all(x and x.strip() for x in v),k
s=open(T).read(); assert s.rstrip().endswith('}')
s='\n'.join(l for l in s.split('\n') if not l.startswith("'tb.ur."))
add=''.join('%r: (%s),\n'%(k,', '.join(repr(x) for x in v)) for k,v in out.items())
s=s.rstrip()[:-1]+add+'}\n'
s=s.replace('and "I spotted a strength in you" (VIA strengths) for several players','"I spotted a strength in you" (VIA strengths) and "Important or urgent?" (Covey) for several players',1)
open(T,'w').write(s); print(len(out),'keys added')
open('js_data.txt','w').write("var TB_URQ="+repr([[k,e,c] for k,e,c in Q]).replace("'",'"')+";\nvar TB_UR={"+",".join('%s:[%s]'%(a,",".join('"%s"'%r[0] for r in v)) for a,v in TASK.items())+"};\n")
